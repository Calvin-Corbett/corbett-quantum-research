"""Verify the source/probe moment witness and optional optical figure readout."""

from argparse import ArgumentParser
from hashlib import sha256
from math import exp, expm1, log, log1p, sqrt
from pathlib import Path

import numpy as np
from scipy.constants import G, hbar
from scipy.linalg import expm
from scipy.spatial import cKDTree


def verify_quantum_moments():
    levels = 44
    lowering = np.diag(np.sqrt(np.arange(1, levels)), 1)
    position = lowering + lowering.T
    momentum = 1j * (lowering.T - lowering)
    unit = np.eye(levels)
    energy = position @ position + momentum @ momentum - 2 * unit
    for occupation in (0.0, 0.15, 0.5):
        weights = (occupation / (1 + occupation)) ** np.arange(levels)
        probe = np.diag(weights / weights.sum())
        variance = 2 * occupation + 1
        for impulse in (0.025, 0.3, 0.8):
            plus = expm(0.5j * impulse * position)
            minus = plus.conj().T
            right = plus @ probe @ plus.conj().T
            left = minus @ probe @ minus.conj().T
            for coherence in (0.0, 0.4, 1.0):
                cross = coherence * plus @ probe @ minus.conj().T
                visibility = np.trace(cross).real
                phase_position = -np.trace(position @ cross).imag
                path_momentum = np.trace(momentum @ (right - left)).real / 2
                probe_energy = np.trace(energy @ (right + left)).real / 2
                expected_c = coherence * exp(-variance * impulse**2 / 2)
                np.testing.assert_allclose(
                    [visibility, phase_position, path_momentum, probe_energy],
                    [expected_c, -variance * impulse * expected_c,
                     impulse, 2 * (variance - 1) + impulse**2],
                    atol=4e-10,
                )


def verify_separable_bound():
    rng = np.random.default_rng(53)
    for _ in range(100):
        weights = rng.dirichlet(np.ones(12))
        r = rng.normal(size=(12, 3))
        r *= (rng.uniform(size=12) / np.linalg.norm(r, axis=1))[:, None]
        means = rng.normal(size=(12, 2))
        squeezing = np.exp(rng.normal(size=12))
        centered_r = r - weights @ r
        centered_means = means - weights @ means
        cross = weights @ (centered_r[:, 1:] * centered_means)
        energy = weights @ ((centered_means**2).sum(axis=1) + squeezing + 1 / squeezing) - 2
        cap = sqrt((1 - np.linalg.norm(weights @ r)**2) * energy)
        assert abs(cross).sum() <= cap

    visibility, energy = 0.67, 0.43
    transverse = sqrt(1 - visibility**2)
    split = 0.31
    weights = np.array([split, split, 1 - split, 1 - split]) / 2
    axes = np.array([[1, 0], [-1, 0], [0, 1], [0, -1]])
    cross = weights @ ((transverse * axes) * (sqrt(energy) * axes))
    np.testing.assert_allclose(cross.sum(), sqrt((1 - visibility**2) * energy))


def gravity_benchmark():
    impulse = G * 1e-14 * 1e-20 * 1.2 * 0.5e-6 / (hbar * (2e-6)**2)
    dark = -expm1(-impulse**2 / 2) / 2
    minimum_n = log(1 - (1 - 2.87e-7 - 0.1)**2) / log1p(-dark)
    nominal_n = 25 * 6 / (2 * impulse)**2

    variance = 1.02
    scaled_energy = 1 + 2 * (variance - 1) / impulse**2
    # Solve (1 + v C)^2 = (1 - C^2) (E / kappa^2).
    boundary = (
        sqrt(scaled_energy * (scaled_energy + variance**2 - 1)) - variance
    ) / (scaled_energy + variance**2)
    np.testing.assert_allclose(
        [impulse, minimum_n, nominal_n, 1 - boundary],
        [9.49338e-6, 7.37084e10, 4.16092e11, 4.59679e-9],
        rtol=2e-6,
    )
    print(f"Gravity impulse: {impulse:.4g} vacuum momentum widths")
    print(f"Nominal five-standard-deviation scale: {nominal_n:.3g} trials")
    print(f"Any-measurement lower bound against the product null: {minimum_n:.3g} trials")
    print(f"Visibility loss at mean thermal occupation 0.01: < {1 - boundary:.3g}")


def wigner_panel(document, page, panel_ref, bar_ref, value_per_point):
    import fitz

    def pixels(xref):
        pix = fitz.Pixmap(document, xref)
        return np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, pix.n)

    rgb = pixels(panel_ref)
    palette = pixels(bar_ref)[:, 3]
    # Row zero is the white border. The white row inside the bar is the zero level.
    zero = np.argmin(np.sum((255.0 - palette[1:-1])**2, axis=1)) + 1
    _, nearest = cKDTree(palette[1:]).query(rgb.reshape(-1, 3))
    bar_rect = page.get_image_rects(bar_ref)[0]
    value_per_row = value_per_point * bar_rect.height / len(palette)
    panel = (zero - (nearest + 1)).reshape(rgb.shape[:2]) * value_per_row

    panel_rect = page.get_image_rects(panel_ref)[0]
    rows, columns = panel.shape
    # Tick labels in the PDF give 14.1 PDF points per phase-space unit.
    width = panel_rect.width / 14.1
    height = panel_rect.height / 14.1
    x = ((np.arange(columns) + 0.5) / columns - 0.5)[None, :] * width
    p = (0.5 - (np.arange(rows) + 0.5) / rows)[:, None] * height
    return x, p, panel * width * height / (rows * columns)


def optical_benchmark(pdf):
    import fitz

    expected_pdf = "bc5ff13001d6ec85485d3bd9c64456a2d112303e8eba33a9e80e934f2197bde8"
    assert sha256(pdf.read_bytes()).hexdigest() == expected_pdf, "Use the linked arXiv v2 PDF."
    with fitz.open(pdf) as document:
        page = document[4]
        identity, z, x, y = [
            wigner_panel(document, page, panel, bar, scale)
            for panel, bar, scale in (
                (800, 858, 0.05 / 10.192),
                (815, 858, 0.05 / 10.192),
                (832, 859, 0.02 / 12.98),
                (847, 859, 0.02 / 12.98),
            )
        ]
    norm = identity[2].sum()
    assert 0.99 < norm < 1.02
    x_axis, p_axis, intensity = identity
    # The physical momentum kick is the displayed q axis. Rotate to [Q,P]=2i.
    p, q = sqrt(2) * x_axis, -sqrt(2) * p_axis
    p_bar, q_bar = (p * intensity).sum() / norm, (q * intensity).sum() / norm
    energy = (((p - p_bar)**2 + (q - q_bar)**2) * intensity).sum() / norm - 2
    x_bar, y_bar, z_bar = (panel[2].sum() / norm for panel in (x, y, z))
    cross_p = ((sqrt(2) * z[0] - p_bar) * z[2]).sum() / norm
    cross_q = ((-sqrt(2) * y[1] - q_bar) * y[2]).sum() / norm
    cap = sqrt((1 - x_bar**2 - y_bar**2 - z_bar**2) * energy)
    np.testing.assert_allclose([abs(cross_q) + abs(cross_p), cap], [1.98, 2.03], atol=0.02)
    print(f"Published optical raster: witness sum {abs(cross_q) + abs(cross_p):.3f}, bound {cap:.3f}")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("optical_pdf", type=Path, nargs="?")
    arguments = parser.parse_args()
    verify_quantum_moments()
    verify_separable_bound()
    print("Verified finite-oscillator moments and the separable bound and saturator.")
    gravity_benchmark()
    if arguments.optical_pdf:
        optical_benchmark(arguments.optical_pdf)
