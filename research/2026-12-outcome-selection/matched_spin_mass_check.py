"""Verify the separated-spin bound and optionally extract the public parity scan."""

from argparse import ArgumentParser
from hashlib import sha256
from math import erf, pi, sin, sqrt
from pathlib import Path

import numpy as np
from scipy.constants import G, c, h, hbar
from scipy.linalg import expm, sqrtm
from scipy.ndimage import label
from scipy.optimize import curve_fit
from scipy.stats import norm


def verify_spin_spectator():
    rng = np.random.default_rng(4)
    spin = np.array([1, 1j]) / sqrt(2)
    motion = np.array([1, 2j, -1j]) / sqrt(6)
    prepared = np.kron(spin, motion)
    for _ in range(25):
        raw = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
        coefficient = raw / (2 * np.linalg.norm(raw, ord=2))
        remainder = sqrtm(np.eye(3) - coefficient.conj().T @ coefficient)
        total_probability = 0.0
        for result in (coefficient, remainder):
            conditioned = (np.kron(np.eye(2), result) @ prepared).reshape(2, 3)
            spin_density = conditioned @ conditioned.conj().T
            probability = np.trace(spin_density).real
            total_probability += probability
            np.testing.assert_allclose(spin_density / probability, np.outer(spin, spin.conj()))
        np.testing.assert_allclose(total_probability, 1)


def verify_rebuilding_bound():
    rng = np.random.default_rng(98)
    pauli_x = np.array([[0, 1], [1, 0]])
    pauli_y = np.array([[0, -1j], [1j, 0]])
    pauli_z = np.diag([1, -1])
    for _ in range(25):
        state = np.array([1, 0], dtype=complex)
        angle_budget = 0.0
        for dt in (0.013, 0.033, 0.072, 0.039):
            x, y, z = rng.normal(size=3)
            state = expm(-0.5j * dt * (x * pauli_x + y * pauli_y + 4 * z * pauli_z)) @ state
            angle_budget += dt * np.hypot(x, y)
        assert 2 * abs(state[0] * state[1].conjugate()) <= sin(min(angle_budget, pi / 2)) + 1e-13


def benchmarks():
    contrast, separation_success = 0.49, 0.69
    central = 1 - contrast / (2 * separation_success)
    conservative_quantile = norm.ppf(0.975)
    contrast_low = contrast - conservative_quantile * 0.04
    success_high = separation_success + conservative_quantile * 0.02
    conservative = 1 - contrast_low / (2 * success_high)
    with_exchange = central / (1 - sin(2 * pi * 0.010))
    np.testing.assert_allclose(
        [central, conservative, with_exchange],
        [0.64493, 0.71777, 0.68814],
        atol=1e-5,
    )
    print(f"Early sharp-choice bound: {central:.3f} central, {conservative:.3f} approximate upper limit")
    print(f"Illustrative bound with 1 Hz residual exchange over 10 ms: {with_exchange:.3f}")

    mass_defect = h * 6_834_682_610.9043126 / c**2
    spacing = 1.57e-6
    width = 4.5e-10
    rate = G * mass_defect**2 / hbar * (1 / (sqrt(pi) * width) - erf(spacing / (2 * width)) / spacing)
    np.testing.assert_allclose([mass_defect, rate], [5.03886793e-41, 2.01366570e-48], rtol=1e-7, atol=0)
    print(f"Hyperfine mass-equivalent contrast: {mass_defect:.4g} kg; DP rate {rate:.4g}/s")


def read_parity_figure(pdf):
    import fitz

    expected_pdf = "28dd2781ca52342642a62bfb94c8b79e9ccb49c64254b583383ffc5102b451da"
    assert sha256(pdf.read_bytes()).hexdigest() == expected_pdf, "Use the linked Kaufman arXiv v2 PDF."
    with fitz.open(pdf) as document:
        assert any(item[0] == 1663 for item in document[3].get_images())
        pixels = fitz.Pixmap(fitz.csRGB, fitz.Pixmap(document, 1663))
    rgb = np.frombuffer(pixels.samples, dtype=np.uint8).reshape(pixels.height, pixels.width, 3)
    red = np.all(rgb == [169, 30, 34], axis=2)

    # Figure 3c uses 25 evenly spaced gradient times. Detect the marker's
    # thickest contiguous vertical section at each x grid point, excluding caps.
    columns = np.arange(178, 1038, 35)
    centers = []
    for column in columns:
        width_per_row = red[452:981, column - 11:column + 12].sum(axis=1)
        labeled, total = label(width_per_row >= 14)
        components = [np.flatnonzero(labeled == index) for index in range(1, total + 1)]
        rows = max(components, key=len)
        assert 8 <= len(rows) <= 21
        centers.append(452 + rows.mean())
    times = 10 * (columns - 169.5) / (1044.5 - 169.5)
    parity = 0.4 - 0.8 * (np.array(centers) - 448) / (988.5 - 448)

    def sinusoid(time, offset, amplitude, period, phase):
        return offset + amplitude * np.sin(2 * pi * time / period + phase)

    parameters, _ = curve_fit(sinusoid, times, parity, p0=(0, 0.24, 3.8, 0.1))
    _, amplitude, period, _ = parameters
    np.testing.assert_allclose([2 * amplitude, period], [0.491, 3.81], atol=0.008)
    print(f"Fig. 3c, {len(times)} markers: contrast {2 * amplitude:.3f}, period {period:.3f} ms")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("kaufman_pdf", type=Path, nargs="?")
    args = parser.parse_args()
    verify_spin_spectator()
    verify_rebuilding_bound()
    print("Checked the spin spectator and the bound on coherent rebuilding.")
    benchmarks()
    if args.kaufman_pdf:
        read_parity_figure(args.kaufman_pdf)
