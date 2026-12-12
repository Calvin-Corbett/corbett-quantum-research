"""Check broadband exact-label capacity and the repeatable detector control."""

import argparse
import hashlib
import re
from pathlib import Path

import fitz
import numpy as np
from scipy.integrate import quad, trapezoid
from scipy.optimize import linprog


PDF_SHA256 = "756a1af38612815cc4fb289e066b04518f962ce211b1bee1522a92f5d3295260"


def average_bound(mean, bandwidth):
    if 2 * mean <= bandwidth:
        return mean / bandwidth
    return 1 - bandwidth / (4 * mean)


def check_broadband_bound():
    for mean in (.07, .5, .79, 2.2):
        for bandwidth in (.21, 1., 2.6):
            oracle = quad(lambda gap: max(0, 1 - gap / (2 * mean)), 0, bandwidth,
                          points=[min(2 * mean, bandwidth)])[0] / bandwidth
            np.testing.assert_allclose(oracle, average_bound(mean, bandwidth), atol=1e-14)

    # Translation overlaps of piecewise-constant densities are linear between
    # integer bin shifts, so their energy-band integrals are exact by trapezoids.
    rng = np.random.default_rng(10)
    for count in (8, 15, 40):
        for _ in range(8):
            p = rng.random(count)
            p /= p.sum()
            mean = (np.arange(count) + .5) @ p
            overlap = np.array([sum(np.minimum(p[shift:], p[:count - shift]))
                                for shift in range(count + 1)])
            for width in (3, count / 2, count + .25):
                edges = np.r_[np.arange(int(width) + 1), width]
                integral = trapezoid(np.interp(edges, np.arange(count + 1), overlap, right=0), edges)
                assert integral / width <= average_bound(mean, width) + 1e-13
            assert trapezoid(overlap) <= mean + 1e-13
    print("Verified the sharp broadband mean-energy formula by integration of flat and varied spectra.")


def flat_repeatable(width, gap):
    complete, remainder = divmod(width, gap)
    if complete < 1:
        return 0.
    return 2 / width * (remainder * (complete // 2) + (gap - remainder) * ((complete - 1) // 2))


def check_repeatability():
    for count in (21, 32, 45):
        p = np.full(count, 1 / count)
        for gap in (1, 3, 8, 12, 19, 27):
            matrix = np.eye(count + gap, count) + np.eye(count + gap, count, k=-gap)
            cap = np.minimum(np.r_[p, np.zeros(gap)], np.r_[np.zeros(gap), p])
            solution = linprog(-np.ones(count), A_ub=matrix / 2, b_ub=cap, method="highs")
            assert solution.success
            np.testing.assert_allclose(-solution.fun, flat_repeatable(count, gap), atol=1e-13)

            # Build the successful output block-by-block, preserving the label.
            rest = np.zeros(count)
            for residue in range(min(gap, count)):
                ladder = np.arange(residue, count, gap)
                rest[ladder[1:-1:2]] = 2 / count
            success = matrix @ rest / 2
            np.testing.assert_allclose(sum(rest), -solution.fun, atol=1e-13)
            for a, b, keep in zip(np.r_[p, np.zeros(gap)], np.r_[np.zeros(gap), p], success):
                input_gram = np.array([[a + b, a - b], [a - b, a + b]]) / 2
                assert np.linalg.eigvalsh(input_gram - keep * np.eye(2))[0] >= -1e-14
    print("Checked the alternating-energy repeatable construction against 18 linear programs.")


def check_phase_jitter():
    for frequency in (1e9, 2.5e9, 5e9, 10e9):
        for delay_rms in (1e-12, 10e-12):
            averaged_phase = np.exp(-.5 * (2 * np.pi * frequency * delay_rms)**2)
            plus = np.array([[1, averaged_phase], [averaged_phase, 1]]) / 2
            assert np.linalg.eigvalsh(plus)[0] > 0
            wrong = np.array([1, -1]) / np.sqrt(2)
            np.testing.assert_allclose(wrong @ plus @ wrong, (1 - averaged_phase) / 2, atol=1e-15)
    print("Timing jitter fills the dark output while leaving the reference energy density intact.")


def observed_scale(pdf):
    data = pdf.read_bytes()
    assert hashlib.sha256(data).hexdigest() == PDF_SHA256
    with fitz.open(stream=data, filetype="pdf") as paper:
        source = " ".join(" ".join(page.get_text().split()) for page in paper)
    bandwidth_ghz = float(re.search(r"qubit gap between zero and more than ([\d.]+) GHz", source)[1])
    mean_ghz = bandwidth_ghz / 2
    width_ghz = 2 * mean_ghz
    print(f"Published gap tuning exceeds {bandwidth_ghz:g} GHz; choose a 0–{bandwidth_ghz:g} GHz scan.")
    print(f"At an illustrative mean reference energy/h = {mean_ghz:g} GHz: average exact yield "
          f"{average_bound(mean_ghz, bandwidth_ghz):.1%}.")
    for gap in (2.5, width_ghz / 3, 5.):
        error = -np.expm1(-.5 * (2 * np.pi * gap * 1e9 * 1e-12)**2) / 2
        print(f"Gap/h {gap:.5g} GHz: exact yield {1 - gap / width_ghz:.7f},"
              f" repeatable yield {flat_repeatable(width_ghz, gap):.7f},"
              f" accepted error for 1 ps jitter {error:.7g}.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("flux_qubit_pdf", type=Path)
    inputs = parser.parse_args()
    check_broadband_bound()
    check_repeatability()
    check_phase_jitter()
    observed_scale(inputs.flux_qubit_pdf)
