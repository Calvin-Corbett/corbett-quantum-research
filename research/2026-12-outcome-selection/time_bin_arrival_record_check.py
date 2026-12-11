"""Verify the time-bin fringe and a photon-number-isolated first-trigger witness."""

import argparse
from hashlib import sha256
from math import exp, expm1, factorial, pi, sqrt
from pathlib import Path

import fitz
import numpy as np


PAPER_HASH = "be5959f658764e01870d927a54a5103574857b9766cc03f1ad1708e9b32faf4c"


def read_figure(path):
    assert sha256(path.read_bytes()).hexdigest() == PAPER_HASH
    with fitz.open(path) as manuscript:
        paths = manuscript[3].get_drawings()
    phase_points, phase_bars, erasure_points = [], [], []
    for drawing in paths:
        rect = drawing["rect"]
        x, y = (rect.x0 + rect.x1) / 2, (rect.y0 + rect.y1) / 2
        phase_region = 154 < x < 291 and 183 < y < 279
        erasure_region = 346 < x < 480 and 151 < y < 229
        if phase_region and drawing["type"] == "s" and drawing["color"][0] > 0.9:
            if rect.width < 0.001:
                phase_bars.append((x, y, rect.height))
        if drawing["type"] != "fs" or len(drawing["items"]) != 8:
            continue
        red, green, _ = drawing["fill"]
        if red < 0.93 or green > 0.35:
            continue
        if phase_region:
            phase_points.append((x, y))
        if erasure_region:
            erasure_points.append((x, y))

    phase_points = np.array(sorted(phase_points))
    phase_bars = np.array(sorted(phase_bars))
    erasure_points = np.array(sorted(erasure_points))
    assert len(phase_points) == len(phase_bars) == 45 and len(erasure_points) == 41
    np.testing.assert_allclose(phase_points, phase_bars[:, :2], atol=0.001, rtol=0)

    x, y = phase_points.T
    # Tick locations 0 and 0.2 on the published vertical axis.
    vertical_scale = (229.600 - 190.743) / 0.2
    values = (229.600 - y) / vertical_scale
    phase = 2 * pi * (x - x[0]) / (x[-1] - x[0])
    design = np.column_stack([np.ones_like(phase), np.cos(phase), np.sin(phase)])
    ordinary = np.linalg.lstsq(design, values, rcond=None)[0]
    errs = phase_bars[:, 2] / (2 * vertical_scale)
    weighted = np.linalg.lstsq(design / errs[:, None], values / errs, rcond=None)[0]
    assert round(np.linalg.norm(ordinary[1:]), 3) == 0.162
    assert round(np.linalg.norm(weighted[1:]), 3) == 0.163

    # Reference amplitudes 0 and 0.5, with erasure probability ticks 0 and 0.3.
    x, y = erasure_points.T
    reference = (x - 349.600) * 0.5 / (384.500 - 349.600)
    success = (227.111 - y) * 0.3 / (227.111 - 192.285)
    erasure = np.interp(0.45, reference, success)
    assert round(erasure, 3) == 0.053
    print(
        f"Fringe amplitudes {np.linalg.norm(ordinary[1:]):.4f} ordinary, "
        f"{np.linalg.norm(weighted[1:]):.4f} weighted"
    )
    print(f"Erasure success at reference amplitude 0.45: {erasure:.4f}")
    return erasure, weighted


def check_two_photon_example(erasure, fit):
    sector_probability = exp(-1) / 2
    fraction = erasure / sector_probability
    assert 0 < fraction < 1
    bias, cosine, sine = fit
    visibility = sqrt(cosine**2 + sine**2)
    origin = np.arctan2(sine, cosine)
    jx = np.array([[0, 1, 0], [1, 0, 1], [0, 1, 0]]) / sqrt(2)
    signed = fraction * (bias * np.eye(3) + visibility * jx)
    yes = (fraction * np.eye(3) + signed) / 2
    no = (fraction * np.eye(3) - signed) / 2
    assert min(np.linalg.eigvalsh(yes)) >= 0 and min(np.linalg.eigvalsh(no)) >= 0
    for phase in np.linspace(0, 2 * pi, 41):
        amplitude = np.exp(1j * (phase - origin))
        state = np.array([1, sqrt(2) * amplitude, amplitude**2]) / 2
        accepted = sector_probability * np.vdot(state, (yes + no) @ state).real
        answer = sector_probability * np.vdot(state, (yes - no) @ state).real
        np.testing.assert_allclose(accepted, erasure, rtol=0, atol=1e-13)
        np.testing.assert_allclose(
            answer / accepted, bias + cosine * np.cos(phase) + sine * np.sin(phase), atol=1e-13
        )
    print(f"Two-photon-only alternative accepts {fraction:.1%} of that sector")


def decoy_remainder(weak, strong):
    scaled_weak = (expm1(weak) - weak) / weak
    scaled_strong = (expm1(strong) - strong) / strong
    return (weak * scaled_strong - strong * scaled_weak) / (strong - weak) * 2 / pi


def check_decoys():
    for weak, strong in ((0.05, 0.15), (0.10, 0.30)):
        direct = sum(
            (weak * strong**(n - 1) - strong * weak**(n - 1)) / ((strong - weak) * factorial(n))
            for n in range(3, 30)
        ) * 2 / pi
        np.testing.assert_allclose(direct, decoy_remainder(weak, strong), atol=1e-15)

        def decoy_estimate(coefficients):
            def intensity_series(mean):
                return sum(
                    mean**(n - 1) * value / factorial(n) for n, value in enumerate(coefficients, 1)
                )

            return (strong * intensity_series(weak) - weak * intensity_series(strong)) / (strong - weak)

        base = np.array([0.01, 0.31] + [2 / pi] * 27)
        np.testing.assert_allclose(base[0] - decoy_estimate(base), direct, atol=1e-15)
        base[1] = 0
        np.testing.assert_allclose(base[0] - decoy_estimate(base), direct, atol=1e-15)
        print(f"Decoy pair {weak:.2f}, {strong:.2f}: sector remainder {direct:.9f}")


def check_single_photon_bound():
    acceptance = 0.12
    phases = np.arange(32) * 2 * pi / 32
    phase_states = np.column_stack([np.ones(32), np.exp(1j * phases)]) / sqrt(2)
    for sharp_fraction in (0.0, 0.2, 0.7, 1.0):
        signed_effect = acceptance * (1 - sharp_fraction) * np.array([[0, 1], [1, 0]])
        signed = np.einsum("ni,ij,nj->n", phase_states.conjugate(), signed_effect, phase_states)
        harmonic = np.mean(signed * np.exp(-1j * phases))
        np.testing.assert_allclose(1 - 2 * abs(harmonic) / acceptance, sharp_fraction, atol=1e-13)
    print("Verified equality cases for a complete early-versus-late record")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paper_pdf", type=Path)
    args = parser.parse_args()
    erasure, fringe = read_figure(args.paper_pdf)
    check_two_photon_example(erasure, fringe)
    check_decoys()
    check_single_photon_bound()
