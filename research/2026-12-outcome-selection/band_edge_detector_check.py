"""Check a threshold detector with an emitter coupled to a semi-infinite waveguide."""

import argparse
import csv
import hashlib
import math
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq


CLOCK_FIG3_SHA256 = "a4384040d5678893b4df15ea0be2980661023305f5009de876179fab1dea632f"


def replay_redshift(path):
    raw = path.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == CLOCK_FIG3_SHA256
    rows = list(csv.reader(raw.decode('utf-8-sig').splitlines()))[2:]
    runs = np.array([list(map(float, row[3:])) for row in rows if row[3]])
    assert len(runs) == 14
    weights = runs[:, 2]**-2
    gradient = np.average(runs[:, 1], weights=weights)
    stat = 1 / math.sqrt(weights.sum())
    assert np.isclose(gradient, -12.36240890) and np.isclose(stat, 0.68095905)
    theory_per_metre = 9.80665 / 299792458**2
    line_frequency = 299792458 / 698e-9
    for height in (0.01, 1e-6):
        angular_split = 2 * math.pi * line_frequency * theory_per_metre * height
        min_time = 2 * math.asin(0.98) / angular_split
        print(f"{height:g} m height change, optical 1%-error time lower bound={min_time:.6g} s")
    print(f"Archive Fig. 3a, inverse-variance slope={gradient:.6f} +/- {stat:.6f}, in 1e-19/cm")


def gap_distance(decay_length_inverse, coupling):
    return 4 * math.sinh(decay_length_inverse / 2)**2 - coupling**2 * math.expm1(-decay_length_inverse)


def dark_pole(detuning, coupling):
    threshold = -2 + coupling**2
    if detuning >= threshold:
        return 0, 0
    depth = threshold - detuning
    kappa = brentq(lambda k: gap_distance(k, coupling) - depth, 0, 100, xtol=1e-15)
    residue = 1 / (1 + coupling**2 / math.expm1(2 * kappa))
    return -2 * math.cosh(kappa), residue


def band_density(energy, detuning, coupling):
    factor = coupling**2 / 2
    real_offset = (1 - factor) * energy - detuning
    imaginary = factor * math.sqrt(max(0, 4 - energy**2))
    return imaginary / (math.pi * (real_offset**2 + imaginary**2))


def chain_modes(cells, detuning, coupling):
    sites = np.zeros(cells + 1)
    sites[0] = detuning
    steps = np.ones(cells)
    steps[0] = coupling
    return eigh_tridiagonal(sites, steps)


def evolved_state(modes, time):
    frequency, states = modes
    return states @ (states[0] * np.exp(-1j * time * frequency))


def check_threshold():
    coupling = 0.25
    threshold = -2 + coupling**2
    requested_error = 0.01
    kappa_minimum = math.log1p(coupling**2 * (1 - requested_error) / requested_error) / 2
    needed_shift = gap_distance(kappa_minimum, coupling)
    _, residue = dark_pole(threshold - needed_shift, coupling)
    assert np.isclose(1 - residue, requested_error, atol=1e-13)
    print(f"g/J={coupling}, 1% maximum dark leakage: need detuning split >= {needed_shift:.6g} J")

    depth = 1e-7
    near_frequency, near_residue = dark_pole(threshold - depth, coupling)
    assert np.isclose(-2 - near_frequency, depth**2 / coupling**4, rtol=0.003, atol=0)
    assert np.isclose(near_residue, 2 * depth / coupling**4, rtol=0.003, atol=0)

    detunings = [threshold - 0.2, threshold - 0.004, threshold + 0.05]
    for detuning in detunings:
        bound_energy, bound_weight = dark_pole(detuning, coupling)
        density = lambda energy: band_density(energy, detuning, coupling)
        escaping = quad(density, -2, 2, epsabs=1e-10)[0]
        assert np.isclose(escaping + bound_weight, 1, atol=1e-9)

        modes = chain_modes(1200, detuning, coupling)
        for time in (10, 60):
            phase = lambda energy: np.exp(-1j * time * energy) * density(energy)
            local = bound_weight * np.exp(-1j * time * bound_energy) + quad(
                phase, -2, 2, complex_func=True, epsabs=1e-10, limit=400
            )[0]
            assert abs(local - evolved_state(modes, time)[0]) < 1e-8
        amplitudes = evolved_state(modes, 200)
        outside = np.sum(abs(amplitudes[24:])**2)
        print(f"Bare detuning/J={detuning:.5f}, trapped eigenstate weight={bound_weight:.6f}, "
              f"asymptotic outward weight={escaping:.6f}, finite distant weight={outside:.6f}")


def check_speed_limit():
    coupling = 0.25
    threshold = -2 + coupling**2
    split = 0.08
    modes_low = chain_modes(160, threshold - split / 2, coupling)
    modes_high = chain_modes(160, threshold + split / 2, coupling)
    for time in (0.1, 1, 4, 20):
        state_low = evolved_state(modes_low, time)
        state_high = evolved_state(modes_high, time)
        overlap = abs(np.vdot(state_low, state_high))
        distance = math.sqrt(max(0, 1 - overlap**2))
        assert distance <= math.sin(split * time / 2) + 1e-12
        assert 1 - overlap <= 1 - math.cos(split * time / 2) + 1e-12
    # A free equal superposition of the two eigenvalues of the perturbation attains the bound.
    time = 4
    overlap = abs((1 + np.exp(-1j * split * time)) / 2)
    assert np.isclose(math.sqrt(1 - overlap**2), math.sin(split * time / 2))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('clock_fig3_csv', type=Path)
    replay_redshift(parser.parse_args().clock_fig3_csv)
    check_threshold()
    check_speed_limit()


if __name__ == '__main__':
    main()
