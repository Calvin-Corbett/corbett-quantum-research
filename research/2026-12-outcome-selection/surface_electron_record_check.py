"""Check the surface-conversion record model and the published neon comparator.

Usage: python surface_electron_record_check.py PATH_TO_JOURNAL_PDF
PDF: https://www.nature.com/articles/s41467-018-07882-8.pdf
"""

import argparse
import math
from pathlib import Path

import fitz
import numpy as np


def read_neon_figure(pdf_path):
    with fitz.open(pdf_path) as document:
        blue_paths = [
            drawing for drawing in document[3].get_drawings()
            if drawing["color"] is not None
            and np.allclose(drawing["color"], (0, 0, 0.6))
            and len(drawing["items"]) > 150
        ]
    assert len(blue_paths) == 2
    for label, drawing, expected_bins, sign in zip(
        ("direct", "indirect"), blue_paths, (99, 100), (-1, 1)
    ):
        left, right = drawing["rect"].x0, drawing["rect"].x1
        samples = []
        for operation, start, end in drawing["items"]:
            assert operation == "l"
            if math.isclose(start.y, end.y) and end.x > start.x:
                momentum = -2 + 4 * ((start.x + end.x) / 2 - left) / (right - left)
                height = (658.78 - start.y) / (658.78 - 531.125)
                samples.append((momentum, height))
        k, counts = np.array(samples).T
        assert len(k) == expected_bins
        center = counts[abs(k) <= 0.061].mean()
        for low, high in [(0.50, 0.62), (0.46, 0.66)]:
            left_shoulder = counts[(k >= -high) & (k <= -low)].mean()
            right_shoulder = counts[(k >= low) & (k <= high)].mean()
            shoulder = (left_shoulder + right_shoulder) / 2
            signed_contrast = (center - shoulder) / (center + shoulder)
            assert sign * signed_contrast > 0.2
            print(f"Neon {label} ({len(k)} bins) [{low:.2f}, {high:.2f}]: "
                  f"center={center:.5f}, shoulder={shoulder:.5f}, contrast={signed_contrast:+.5f}")


def positive_square_root(matrix):
    eigenvalues, eigenvectors = np.linalg.eigh(matrix)
    return (eigenvectors * np.sqrt(np.maximum(eigenvalues, 0))) @ eigenvectors.conj().T


def check_hole_recovery():
    rng = np.random.default_rng(81904)
    for _ in range(500):
        dims = (int(rng.integers(2, 9)), int(rng.integers(2, 9)))
        left = rng.normal(size=dims) + 1j * rng.normal(size=dims)
        right = rng.normal(size=dims) + 1j * rng.normal(size=dims)
        left /= np.linalg.norm(left)
        right /= np.linalg.norm(right)
        cross = left @ right.conj().T
        left_singular, singular_values, right_adjoint = np.linalg.svd(cross)
        recovery_limit = singular_values.sum()

        # Diagonalize the unitary that attains trace duality. Its spectral
        # projections describe a complete readout of the accessible modes.
        polar_inverse = right_adjoint.conj().T @ left_singular.conj().T
        eigenvalues, eigenvectors = np.linalg.eig(polar_inverse)
        assert np.allclose(abs(eigenvalues), 1)
        assert np.allclose(eigenvectors.conj().T @ eigenvectors, np.eye(dims[0]))
        cross_by_outcome = np.diag(eigenvectors.conj().T @ cross @ eigenvectors)
        assert np.isclose(np.sum(abs(cross_by_outcome)), recovery_limit)

        root_left = positive_square_root(left.T @ left.conj())
        root_right = positive_square_root(right.T @ right.conj())
        residual_fidelity = np.linalg.svd(root_left @ root_right, compute_uv=False).sum()
        assert np.isclose(recovery_limit, residual_fidelity, atol=1e-7)

        # Resolving residual states in any orthogonal readout can only
        # increase their apparent overlap. Here the readout is the basis of R.
        probability_left = np.sum(abs(left)**2, axis=0)
        probability_right = np.sum(abs(right)**2, axis=0)
        classical_overlap = np.sqrt(probability_left * probability_right).sum()
        assert recovery_limit <= classical_overlap + 1e-12

    hole_a = np.array([1, 0])
    hole_b = np.array([0, 1])
    measurement = np.array([[1, 1], [1, -1]]) / math.sqrt(2)
    signed_amplitudes = (measurement @ hole_a) * (measurement @ hole_b)
    assert np.allclose(signed_amplitudes, [0.5, -0.5])
    assert np.isclose(signed_amplitudes.sum(), 0)
    assert np.isclose(abs(signed_amplitudes).sum(), 1)


def check_helium_scales():
    hbar_si = 1.054571817e-34
    hbar_ev = 6.582119569e-16
    helium_mass = 4.00260325413 * 1.66053906892e-27
    wavelength = 1083.19e-9
    velocity_split = hbar_si * math.sqrt(2) * 2 * math.pi / (helium_mass * wavelength)
    gravity = 9.81
    drop = 0.848
    speeds = np.array([-0.2, 0.0, 0.2])
    early = speeds - velocity_split / 2
    late = speeds + velocity_split / 2
    times_early = (early + np.sqrt(early**2 + 2 * gravity * drop)) / gravity
    times_late = (late + np.sqrt(late**2 + 2 * gravity * drop)) / gravity
    delays = times_late - times_early
    assert np.isclose(delays[1], velocity_split / gravity)
    assert np.all((0.012 < delays) & (delays < 0.014))

    delay = delays[1]
    width_ev = 1.0
    phase_at_edge = width_ev * delay / (2 * hbar_ev)
    flat_band_cap = 1 / phase_at_edge
    assert abs(np.sinc(phase_at_edge / math.pi)) <= flat_band_cap
    for phase in (0.001, 0.1, 1, 3, 8, 20):
        energy = np.linspace(-0.5, 0.5, 20001)
        numeric = np.trapezoid(np.exp(-2j * phase * energy), energy)
        assert np.isclose(numeric, np.sinc(phase / math.pi), atol=1e-7)

    # A uniform spherical Fermi occupation projects onto the transfer axis
    # with density 3(1-u^2)/4. Check the spatial Fourier integral separately.
    axial_momentum = np.linspace(-1, 1, 20001)
    for x in (0.1, 0.5, 3, 8, 20):
        integrand = 0.75 * (1 - axial_momentum**2) * np.exp(1j * x * axial_momentum)
        expected = 3 * (math.sin(x) - x * math.cos(x)) / x**3
        assert np.isclose(np.trapezoid(integrand, axial_momentum), expected, atol=1e-7)
    x = 1e4
    spatial_cap = 3 * math.sqrt(1 + x**2) / x**3
    assert abs(3 * (math.sin(x) - x * math.cos(x)) / x**3) <= spatial_cap
    print(f"Helium vertical velocity split={velocity_split:.5f} m/s; flight delays={delays * 1e3} ms")
    print(f"1 eV flat hole band temporal cap={flat_band_cap:.3g}; illustrative bulk spatial cap={spatial_cap:.3g}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("journal_pdf", type=Path)
    read_neon_figure(parser.parse_args().journal_pdf)
    check_hole_recovery()
    check_helium_scales()
    print("Verified 500 assisted recovery cases, signed hole erasure, and numerical hole-overlap integrals.")


if __name__ == "__main__":
    main()
