"""Verify measured ion parity and closed oscillator record calculations.

Usage: python closed_mediator_record_check.py PATH_TO_FIG3_WORKBOOK
Workbook: Nature Physics s41567-023-02102-7, Source Data Fig. 3.
"""

import argparse
import hashlib
import math
from pathlib import Path

import numpy as np
import openpyxl
from scipy.optimize import brentq


FIGURE_SHA256 = "cec7f142ee8928d478a181d18b0303a88db1f3cb4de8f278a3197c11df5838f2"


def replay_parity(workbook_path):
    assert hashlib.sha256(workbook_path.read_bytes()).hexdigest() == FIGURE_SHA256
    workbook = openpyxl.load_workbook(workbook_path, read_only=True, data_only=True)
    rows = list(workbook["Fig3b"].values)
    workbook.close()
    for start, label, expected in [(1, "top", 0.93202), (7, "bottom", 0.92683)]:
        angle, parity, error = [np.array([v for v in row[1:] if v is not None], dtype=float)
                                for row in rows[start:start + 3]]
        assert len(angle) == 21
        design = np.column_stack((np.ones(len(angle)), np.cos(angle), np.sin(angle),
                                  np.cos(3 * angle), np.sin(3 * angle)))
        weighted = design / error[:, None]
        coefficients = np.linalg.lstsq(weighted, parity / error, rcond=None)[0]
        covariance = np.linalg.inv(weighted.T @ weighted)
        contrast = np.linalg.norm(coefficients[-2:])
        direction = coefficients[-2:] / contrast
        uncertainty = math.sqrt(direction @ covariance[-2:, -2:] @ direction)
        assert abs(contrast - expected) < 1e-5
        print(f"Fig. 3b {label}: {len(angle)} points; third harmonic={contrast:.6f} +/- {uncertainty:.6f}")


def highest_closed_loop_frequency(bandwidth):
    harmonics = np.arange(-bandwidth, bandwidth + 1)
    root = brentq(lambda frequency: np.sum(1 / (harmonics - frequency)),
                  bandwidth - 1 + 1e-10, bandwidth - 1e-10)
    optimal = 1 / (harmonics - root)
    optimal /= np.linalg.norm(optimal)
    assert abs(optimal.sum()) < 1e-11
    assert np.isclose(harmonics @ (optimal**2), root)
    return harmonics, root, optimal


def verify_bandwidth_limit():
    rng = np.random.default_rng(670)
    for bandwidth in (1, 2, 4, 8):
        harmonics, root, optimal = highest_closed_loop_frequency(bandwidth)
        vector = np.exp(2j * np.pi * np.outer(np.linspace(0, 1, 501), harmonics))
        loop = vector @ optimal
        velocity = vector @ (2j * np.pi * harmonics * optimal)
        assert np.isclose(np.trapezoid(abs(loop)**2, dx=1/500), 1)
        assert np.isclose(np.trapezoid(np.imag(loop.conj() * velocity), dx=1/500), 2 * np.pi * root)
        for _ in range(100):
            candidate = rng.normal(size=len(harmonics)) + 1j * rng.normal(size=len(harmonics))
            candidate -= candidate.mean()
            assert abs(harmonics @ (abs(candidate)**2)) <= root * (abs(candidate)**2).sum() + 1e-10
        print(f"Harmonics +/-{bandwidth}: optimal frequency={root:.6f} cycles/gate; "
              f"leakage / shifted top-harmonic circle={bandwidth / (2 * root):.6f}")


def two_turn_path(amplitudes, sample_count):
    angle = np.linspace(0, 2 * np.pi, sample_count)
    template = np.exp(1j * angle) - 1
    return np.r_[amplitudes[0] * template[:-1], amplitudes[1] * template]


def cavity_output(path, damping, time_step):
    # Independently realize the conditional path with a sequence of
    # displacements and passive mixing with fresh vacuum modes.
    survival_amplitude = math.exp(-damping * time_step / 2)
    fresh_mode_amplitude = math.sqrt(-math.expm1(-damping * time_step))
    cavity = 0.0j
    phase = 0.0
    output_power = 0.0
    for target in path[1:]:
        increment = target / survival_amplitude - cavity
        phase += (cavity.conjugate() * increment).imag
        cavity += increment
        output_power += abs(cavity * fresh_mode_amplitude)**2
        cavity *= survival_amplitude
    assert abs(cavity) < 1e-12
    return phase, output_power


def verify_matched_loops():
    duration = 300e-6
    damping = 150
    phase = math.pi / 8
    samples = 20001
    spacing = duration / (2 * (samples - 1))
    amplitude = math.sqrt(phase / (4 * math.pi))
    distributed = two_turn_path([amplitude, amplitude], samples)
    concentrated = two_turn_path([math.sqrt(2) * amplitude, 0], samples)
    integrated = 4 * (duration / 2) * amplitude**2
    sampled_phase = phase * np.sinc(2 / (samples - 1)) * math.exp(damping * spacing / 2)
    sampled_power = integrated * math.expm1(damping * spacing) / spacing
    powers = []
    drive_exposures = []
    for loop in (distributed, concentrated):
        assert np.isclose(np.trapezoid(abs(loop)**2, dx=spacing), integrated, rtol=1e-10, atol=0)
        discrete_phase, power = cavity_output(loop, damping, spacing)
        assert np.isclose(discrete_phase, sampled_phase, rtol=1e-10, atol=0)
        assert np.isclose(power, sampled_power, rtol=1e-10, atol=0)
        powers.append(power)
        drive = np.diff(loop) / spacing + damping / 4 * (loop[1:] + loop[:-1])
        drive_exposures.append(np.sum(abs(drive)**2) * spacing)
    assert np.isclose(*powers, rtol=1e-10, atol=0)
    assert np.isclose(*drive_exposures, rtol=1e-10, atol=0)
    phase_reverse, power_reverse = cavity_output(concentrated[::-1], damping, spacing)
    assert np.isclose(phase_reverse, -sampled_phase, rtol=1e-10, atol=0)
    assert np.isclose(power_reverse, powers[1], rtol=1e-10, atol=0)

    delta_label = 2
    peak_distributed = delta_label * np.max(abs(distributed))
    peak_concentrated = delta_label * np.max(abs(concentrated))
    threshold = 0.85
    assert peak_distributed < threshold < peak_concentrated
    dwell = duration / 2 * (1 - 2 * math.asin(threshold / peak_concentrated) / math.pi)
    dwell_numeric = np.count_nonzero(delta_label * abs(concentrated) > threshold) * spacing
    assert np.isclose(dwell, dwell_numeric, atol=spacing)
    ordinary_visibility = math.exp(-0.5 * damping * delta_label**2 * integrated)
    added_hazard = 5000
    retention = math.exp(-added_hazard * dwell)
    print(f"Matched loops: phase={phase:.6f}, exposure={integrated:.8g} s, vacuum visibility={ordinary_visibility:.6f}")
    print(f"Peak separations={peak_distributed:.6f}, {peak_concentrated:.6f}; "
          f"threshold dwell={dwell * 1e6:.4f} us; hypothetical extra retention={retention:.6f}")
    return ordinary_visibility, retention


def verify_threshold_instrument(ordinary_visibility, retention):
    labels = np.array([-2, 0, 2])
    separation = abs(labels[:, None] - labels[None, :])
    # A short interval where only the extreme pair is past the pairwise cutoff.
    pair_rates = 150 * separation**2 + 5000 * (separation == 4)
    invalid = np.exp(-1e-6 * pair_rates)
    smallest_eigenvalue = np.linalg.eigvalsh(invalid)[0]
    assert smallest_eigenvalue < -1e-3

    click_amplitude = math.sqrt(1 - retention**2)
    outcomes = np.array([[retention, 1, retention], [click_amplitude, 0, 0], [0, 0, click_amplitude]])
    gram = outcomes.T @ outcomes
    np.testing.assert_allclose(gram.diagonal(), np.ones(3))
    assert np.linalg.eigvalsh(gram)[0] >= -1e-12
    ordinary = ordinary_visibility ** ((separation / 2)**2)
    assert np.isclose((ordinary * gram)[0, 1], ordinary_visibility * retention)
    assert np.isclose((ordinary * gram)[0, 2], ordinary_visibility**4 * retention**2)
    print(f"Pair threshold minimum eigenvalue={smallest_eigenvalue:.6f}; "
          f"bright-branch click probability={1-retention**2:.6f}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source_workbook", type=Path)
    replay_parity(parser.parse_args().source_workbook)
    verify_bandwidth_limit()
    verify_threshold_instrument(*verify_matched_loops())


if __name__ == "__main__":
    main()
