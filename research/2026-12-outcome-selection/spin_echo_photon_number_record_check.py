"""Reconstruct the spin-echo covariance and verify the early number-record bound."""

import argparse
from hashlib import sha256
from io import BytesIO
from math import sqrt
from pathlib import Path

import fitz
import numpy as np
from PIL import Image


PAPER_HASH = "94cc00ebf93f1fb8580d4e3dfcf9072a2ccea9b9906c7920ad74318c5e74d473"


def read_plot(path):
    assert sha256(path.read_bytes()).hexdigest() == PAPER_HASH
    with fitz.open(path) as paper:
        images = paper[9].get_images()
        assert len(images) == 1
        data = paper.extract_image(images[0][0])["image"]
    with Image.open(BytesIO(data)) as plot:
        assert plot.size == (1017, 738)
        return np.array(plot.convert("RGB"))


def fit_measured_line(plot, red_threshold):
    red, green, blue = plot.transpose(2, 0, 1)
    measured_blue = (
        (red < red_threshold) & (60 < green) & (green < 92) & (115 < blue) & (blue < 151)
    )
    points = []
    for column in range(140, 986):
        pixels = np.flatnonzero(measured_blue[:, column])
        # Exclude the inset in the upper left and the legend in the lower right.
        inset_limit = 370 if column < 695 else 5
        legend_limit = 477 if column >= 625 else 565
        curve = pixels[(inset_limit < pixels) & (pixels < legend_limit)]
        if curve.size:
            points.append((column, np.median(curve)))
    assert len(points) > 550
    x, y = np.array(points).T
    # Main panel ticks at horizontal weights 0 and 1 and vertical values 2 and 5.5.
    early_weight = (x - 133) / (991 - 133)
    value = 2 + (531.5 - y) * 3.5 / (531.5 - 46.5)
    design = np.column_stack([
        early_weight,
        1 - early_weight,
        -8 * np.sqrt(early_weight * (1 - early_weight)),
    ])
    coefficients = np.linalg.lstsq(design, value, rcond=None)[0]
    assert np.sqrt(np.mean((design @ coefficients - value)**2)) < 0.02
    return coefficients


def largest_record_fraction(early, echo, correlation):
    return 1 - max(abs(correlation)**2 / echo - early, abs(correlation)**2 / early - echo)


def check_curve(plot):
    fractions = []
    for red_threshold in (10, 20, 35):
        early_trace, echo_trace, correlation = fit_measured_line(plot, red_threshold)
        early, echo = (early_trace - 2) / 4, (echo_trace - 2) / 4
        q = largest_record_fraction(early, echo, correlation)
        fractions.append(q)
    assert max(fractions) - min(fractions) < 0.01

    early_trace, echo_trace, correlation = fit_measured_line(plot, 20)
    early, echo = (early_trace - 2) / 4, (echo_trace - 2) / 4
    witness = np.array([[early_trace, -4 * correlation], [-4 * correlation, echo_trace]])
    eigenvalues, eigenvectors = np.linalg.eigh(witness)
    assert abs(eigenvalues[0] - 1.81) < 0.015
    assert abs(eigenvectors[0, 0]**2 - 0.17) < 0.015
    q = largest_record_fraction(early, echo, correlation)
    optimum_weight = echo**2 / (echo**2 + correlation**2)
    direction = np.sqrt([optimum_weight, 1 - optimum_weight])
    value = direction @ witness @ direction
    commutator_floor = 2 * abs(2 * optimum_weight - 1)
    q_at_optimal_weight = (value - commutator_floor) / (2 - commutator_floor)
    np.testing.assert_allclose(q_at_optimal_weight, q, atol=1e-12)
    quoted_floor = 2 * abs(2 * 0.17 - 1)
    quoted_bound = (1.81 - quoted_floor) / (2 - quoted_floor)
    print(f"Detected moments: n_a {early:.3f}, n_b {echo:.3f}, Re k {correlation:.3f}")
    print(f"Minimum lambda {eigenvalues[0]:.3f} at w {eigenvectors[0, 0]**2:.3f}")
    print(f"Central number-record bound {q:.3f}, optimal weight {optimum_weight:.3f}")
    print(f"Bound from the published lambda point alone: {quoted_bound:.3f}")


def check_mixtures():
    rng = np.random.default_rng(20261211)
    for _ in range(100):
        sharp_fraction, survival = rng.uniform(0.02, 0.98, 2)
        residual_weight = 1 - sharp_fraction
        pairs = rng.uniform(0.01, 3)
        pure_correlation = sqrt(pairs * (pairs + 1) * survival)
        bright_early = rng.integers(2) == 1
        early, echo = (pairs, survival * pairs) if bright_early else (survival * pairs, pairs)
        np.testing.assert_allclose(
            largest_record_fraction(
                residual_weight * early, residual_weight * echo, residual_weight * pure_correlation
            ),
            sharp_fraction,
            atol=1e-12,
        )

        mean_difference = rng.normal(size=2) + 1j * rng.normal(size=2)
        between = sharp_fraction * residual_weight
        means_energy = between * np.abs(mean_difference)**2
        means_cross = between * np.prod(mean_difference)
        sharp_occupation = rng.uniform(0.01, 3, 2)
        energies = residual_weight * np.array([early, echo]) + sharp_fraction * sharp_occupation
        energies += means_energy
        cross = residual_weight * pure_correlation + means_cross
        assert largest_record_fraction(*energies, cross) >= sharp_fraction - 1e-12
    print("Checked 100 saturating cases and 100 mixtures with different coherent means")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("aps_pdf", type=Path)
    args = parser.parse_args()
    check_curve(read_plot(args.aps_pdf))
    check_mixtures()
