"""Bound sharp time records using two quantum-memory experiments' count data."""

import argparse
import re
import zipfile
from pathlib import Path

import numpy as np
from scipy.optimize import minimize_scalar
from scipy.stats import beta


EXPOSURE_SECONDS = 40000.0  # Integration time per phase setting, in seconds.
STORAGE_NS = 1936.0
ACQUISITION_PHASES = np.arange(0, 360, 45)
# Supplementary Table 1 of Jiang et al., not the nominal file-name phases.
CALIBRATED_PHASES = np.array([0.4, 23.0, 70.5, 109.1, 179.0, 200.4, 225.9, 292.9])


def read_histograms(path):
    with zipfile.ZipFile(path) as archive:
        runs = {}
        for name in archive.namelist():
            match = re.search(r"/hh_storage_(\d+)", name)
            if match is None:
                continue
            phase = int(match[1])
            if phase in runs:
                raise ValueError(f"Duplicate phase setting: {phase}")
            data = archive.read(name).decode("utf-8").splitlines()
            duration = float(data[data.index("#histogram time/s") + 1])
            bin_width = float(data[data.index("#ns/bin") + 1])
            counts = np.loadtxt(data[data.index("#counts") + 1:], dtype=np.int64)
            if duration != EXPOSURE_SECONDS or bin_width != .128 or counts.shape != (65536, 2):
                raise ValueError(f"Unexpected histogram metadata at phase {phase}")
            runs[phase] = counts
    return np.stack([runs[phase] for phase in ACQUISITION_PHASES]), .128


def windows(counts, bin_width):
    times = bin_width * np.arange(counts.shape[1])
    other_phases = (ACQUISITION_PHASES != 0) & (ACQUISITION_PHASES != 180)
    source_reference = counts[other_phases].sum(axis=0)
    search = (times >= 419) & (times <= 438)
    candidates = np.flatnonzero(search)
    centers = []
    for curve in source_reference.T:
        smooth = np.convolve(curve, np.ones(31), mode="same")
        centers.append(float(times[candidates[np.argmax(smooth[candidates])]]))
    return times, centers


def count_window(counts, times, centers, shift, half_width=2.0):
    return np.column_stack([
        counts[:, np.abs(times - (center + shift)) <= half_width, port].sum(axis=1)
        for port, center in enumerate(centers)
    ])


def harmonic_visibilities(counts):
    phase = np.deg2rad(CALIBRATED_PHASES)
    design = np.column_stack([np.ones_like(phase), np.cos(phase), np.sin(phase)])
    coeff = np.linalg.lstsq(design, counts, rcond=None)[0]
    return np.hypot(coeff[1], coeff[2]) / coeff[0]


def limit_on_flat_fraction(low_count, high_count, low_exposure, high_exposure):
    q = low_count / (low_count + high_count)
    q_upper = beta.ppf(.99, low_count + 1, high_count)
    def to_fraction(prob):
        lo = prob / low_exposure
        hi = (1 - prob) / high_exposure
        return min(1.0, 2 * lo / (lo + hi))
    return to_fraction(q), to_fraction(q_upper)


def maximum_time_tag_weight(a, b, c):
    """Maximum trace of a diagonal conclusive subeffect under a 2-by-2 effect."""
    small = min(a, b)
    if c == 0 or small == 0:
        return a + b
    remaining = 2 * c if small >= c else small + c**2 / small
    return a + b - remaining


def math_checks():
    rng = np.random.default_rng(20261210)
    for _ in range(256):
        a, b = rng.uniform(.001, 1, 2)
        c = rng.uniform(.001, .999) * np.sqrt(a * b)
        optimum = minimize_scalar(
            lambda x: x + c**2 / x, bounds=(c**2 / b, a),
            method="bounded", options={"xatol": 1e-12},
        )
        assert abs(maximum_time_tag_weight(a, b, c) - (a + b - optimum.fun)) < 1e-7
    # Two sequential mode rotations, first swap the early photon into memory,
    # then rotate memory and the late mode by pi/4.
    early, late, memory = np.eye(3)
    swap = np.array([[0,0,-1], [0,1,0], [1,0,0]])
    late_mix = np.array([[1,0,0], [0,1/np.sqrt(2),-1/np.sqrt(2)],
                         [0,1/np.sqrt(2),1/np.sqrt(2)]])
    for phase in np.linspace(0, 2*np.pi, 129):
        state = (early + np.exp(1j*phase) * late) / np.sqrt(2)
        detected = abs(memory @ late_mix @ swap @ state)**2
        assert np.allclose(detected, (1 + np.cos(phase))/2)
        project = np.column_stack([late_mix @ swap @ early, late_mix @ swap @ late])
        timing_dephased = np.sum(abs(memory @ project)**2) / 2
        assert np.allclose(timing_dephased, .5)
    print("256 conclusive-subeffect checks and 129 sequential mode controls passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fig5", type=Path, help="Original Jiang et al. fig5.zip")
    args = parser.parse_args()
    counts, bin_width = read_histograms(args.fig5)
    times, centers = windows(counts, bin_width)
    print("Timing anchors (raw ns):", centers)
    for shift in (0, STORAGE_NS - 32, STORAGE_NS - 16, STORAGE_NS, STORAGE_NS + 16, STORAGE_NS + 32):
        y = count_window(counts, times, centers, shift)
        print(f"Lag {shift:.0f} ns: {y.tolist()}, calibrated harmonic {harmonic_visibilities(y)}")
    y = count_window(counts, times, centers, STORAGE_NS)
    low = y[4,0] + y[0,1]
    high = y[0,0] + y[4,1]
    estimate, upper = limit_on_flat_fraction(low, high, EXPOSURE_SECONDS, EXPOSURE_SECONDS)
    print(f"Primary opposite-phase low/high {low}/{high}, all-phase total {y.sum()}")
    print(f"Max tagged component: point {estimate:.8f}, 99% counting bound {upper:.8f}")
    for half_width in (3.0, 4.0):
        wide = count_window(counts, times, centers, STORAGE_NS, half_width)
        low = wide[4, 0] + wide[0, 1]
        high = wide[0, 0] + wide[4, 1]
        _, limit = limit_on_flat_fraction(low, high, EXPOSURE_SECONDS, EXPOSURE_SECONDS)
        print(f"Window {2*half_width:.0f} ns: low/high {low}/{high}, 99% bound {limit:.8f}")
    # Ortu et al., Supplementary Tables 4 and 6, pooled preselected X-basis modes.
    estimate, upper = limit_on_flat_fraction(25+19, 64+60, 39600, 19862)
    print(f"Ortu 20 ms weak-coherent control: point {estimate:.8f}, 99% bound {upper:.8f}")
    math_checks()


if __name__ == "__main__":
    main()
