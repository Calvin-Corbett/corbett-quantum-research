"""Verify a calibrated analog reporter bound and read a published histogram."""

import argparse
import hashlib
from io import BytesIO
from pathlib import Path

import fitz
import numpy as np
from PIL import Image
from scipy.integrate import quad
from scipy.optimize import brentq, least_squares, linprog, minimize_scalar
from scipy.special import ndtr
from scipy.spatial import cKDTree
from scipy.stats import norm


HIDDEN_Z = 25 / 27
PUBLISHED_PDF = "272f64d0c38cd38f5af8161572720b26df606d982549dc1937b8d40986919135"
SIGNS = np.array([1, -1])


def mirror_lower(p, q, u, tilt, h):
    x, z = np.sin(tilt), np.cos(tilt)
    baseline = p @ np.maximum((1 + z) * abs(q), x * u)
    return max(x * (p @ u) - 1, baseline + h - 2)


def linear_program_lower(p, q, u, tilt, h):
    """Optimize directly over the joint E, R, S table at Z and the tilt."""
    tables = np.arange(2 * len(p) * 8).reshape(2, len(p), 2, 2, 2)
    zeros = np.zeros(tables.size)
    rows, targets = [], []
    x, z = np.sin(tilt), np.cos(tilt)
    for meter, (weight, bias, transverse) in enumerate(zip(p, q, u)):
        for setting, (sz, gx) in enumerate(((bias, 0), (bias * z, transverse * x))):
            for r, marker in enumerate(SIGNS):
                for s, signal in enumerate(SIGNS):
                    row = zeros.copy()
                    row[tables[setting, meter, :, r, s]] = 1
                    rows.append(row)
                    targets.append(weight * (1 + signal * sz + marker * signal * gx) / 4)

            row = zeros.copy()
            row[tables[setting, meter, 0, 0, :]] = 1
            row[tables[setting, meter, 0, 1, :]] = -1
            rows.append(row)
            targets.append(0)

        row = zeros.copy()
        row[tables[0, meter, 0, :, :]] = 1
        row[tables[1, meter, 0, :, :]] = -1
        rows.append(row)
        targets.append(0)

    product = np.broadcast_to(SIGNS[:, None, None] * SIGNS[None, None, :], (len(p), 2, 2, 2))
    row, objective = zeros.copy(), zeros.copy()
    row[tables[0]] = product
    objective[tables[1]] = product
    result = linprog(objective, A_eq=[*rows, row], b_eq=[*targets, h], method="highs")
    if not result.success:
        raise ArithmeticError(result.message)
    return result.fun


def check_finite_bounds():
    rng = np.random.default_rng(4927)
    for _ in range(96):
        count = int(rng.integers(2, 8))
        q = rng.uniform(-1, 1, count)
        u = np.sqrt(1 - q**2) * rng.uniform(0, 1, count)
        p = rng.dirichlet(np.ones(count))
        tilt, h = rng.uniform(0, np.pi / 2), rng.uniform(0, 1)
        np.testing.assert_allclose(
            mirror_lower(p, q, u, tilt, h), linear_program_lower(p, q, u, tilt, h), atol=1e-8
        )
    print("Matched 96 independent joint-probability optimizations.")


def gaussian_baseline(mean, extra_visibility, tilt):
    x, z = np.sin(tilt), np.cos(tilt)
    transverse = x * extra_visibility * np.exp(-mean**2 / 2)
    if mean == 0:
        return transverse
    boundary = np.arcsinh(x * extra_visibility / (1 + z)) / mean
    return (1 + z) * (ndtr(mean - boundary) - ndtr(-mean - boundary)) + transverse * (2 * ndtr(boundary) - 1)


def original_response(tilt):
    return min(HIDDEN_Z * np.cos(tilt), 1 - np.sin(tilt))


def gap(mean, extra_visibility, tilt):
    baseline = gaussian_baseline(mean, extra_visibility, tilt)
    return baseline + HIDDEN_Z - 2 - original_response(tilt)


def best_gap(mean, extra_visibility):
    optimum = minimize_scalar(lambda tilt: -gap(mean, extra_visibility, tilt),
                              bounds=(0, np.pi / 2), method="bounded")
    if not optimum.success:
        raise ArithmeticError(optimum.message)
    return -optimum.fun, optimum.x


def check_gaussian():
    for mean in (0.1, 1.1, 1.9):
        for extra in (0.2, 0.9, 1.0):
            for tilt in (0.1, 0.7, 1.4):
                x, z = np.sin(tilt), np.cos(tilt)

                def integrand(y):
                    positive, negative = norm.pdf(y, mean), norm.pdf(y, -mean)
                    diagonal = (1 + z) * abs(positive - negative) / 2
                    transverse = x * extra * np.sqrt(positive * negative)
                    return max(diagonal, transverse)

                numeric = 2 * quad(integrand, 0, np.inf, epsabs=1e-10)[0]
                np.testing.assert_allclose(numeric, gaussian_baseline(mean, extra, tilt), atol=3e-9)
    radius = 3 - HIDDEN_Z
    threshold_bias = (radius**2 - 1) / (2 * radius)
    print(f"Phase-independent cutoff in midpoint bias: {threshold_bias:.8f}.")
    for extra in (0.0, 0.5, 1.0):
        limit = brentq(lambda mean: best_gap(mean, extra)[0], 0.8, 2)
        _, tilt = best_gap(limit, extra)
        grid = np.linspace(0, np.pi / 2, 4097)
        assert max(gap(limit, extra, point) for point in grid) < 1e-8
        assert gap(limit + 1e-4, extra, tilt) > 0
        if extra == 0:
            np.testing.assert_allclose(2 * ndtr(limit) - 1, threshold_bias, atol=1e-10)
        print(f"Gaussian cutoff, extra coherence={extra:.1f}: mean/sigma={limit:.8f}, tilt={np.rad2deg(tilt):.4f} deg.")
    sharp_limit = HIDDEN_Z + np.sqrt(2) - 2
    about_sharp, _ = best_gap(10, 1)
    np.testing.assert_allclose(about_sharp, sharp_limit, atol=1e-10)
    print(f"Sharp meter minimum change in the original response: {sharp_limit:.8f}.")


def extract_rgb(paper, ref):
    return np.array(Image.open(BytesIO(paper.extract_image(ref)["image"])).convert("RGB"))


def fit_histogram(paper, ref, symmetric_width):
    """Digitize the marginal of the I quadrature in Figure 3B."""
    histogram, strip = extract_rgb(paper, ref), extract_rgb(paper, 1138)
    assert histogram.shape == (174, 174, 3) and strip.shape == (33, 189, 3)
    ramp = strip[len(strip) // 2].astype(float)
    palette = cKDTree(ramp)
    distance, index = palette.query(histogram.reshape(-1, 3))
    pixel_mass = index.reshape(histogram.shape[:2]) / (len(ramp) - 1)
    distribution = pixel_mass.sum(axis=0)
    distribution /= distribution.sum()
    scale = (np.arange(len(distribution)) + 0.5) * 12 / len(distribution) - 6

    def model(values):
        left, right, sigma_left, weight = values[:4]
        sigma_right = sigma_left if symmetric_width else values[4]
        prediction = weight * norm.pdf(scale, left, sigma_left) + (1 - weight) * norm.pdf(scale, right, sigma_right)
        return prediction / prediction.sum()

    start, lower, upper = [-2, 2, 1, 0.5], [-4, 0.05, 0.3, 0.15], [-0.05, 4, 2.5, 0.85]
    if not symmetric_width:
        start.append(1)
        lower.append(0.3)
        upper.append(2.5)
    fit = least_squares(lambda values: (model(values) - distribution) * 1000,
                        start, bounds=(lower, upper))
    if not fit.success:
        raise ArithmeticError(fit.message)
    left, right, sigma_left, weight = fit.x[:4]
    sigma_right = sigma_left if symmetric_width else fit.x[4]
    midpoint = (left + right) / 2
    midpoint_bias = ndtr((midpoint - left) / sigma_left) - ndtr((midpoint - right) / sigma_right)
    residual = abs(model(fit.x) - distribution).sum() / 2
    print(f"Panel {ref}, means=({left:.3f},{right:.3f}), widths=({sigma_left:.3f},{sigma_right:.3f}),"
          f" weight={weight:.3f}, fitted midpoint bias={midpoint_bias:.4f},"
          f" fit TV={residual:.4f}, palette median residual={np.median(distance):.2f}.")
    return midpoint_bias


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    config = parser.parse_args()
    pdf = config.pdf.read_bytes()
    if hashlib.sha256(pdf).hexdigest() != PUBLISHED_PDF:
        parser.error("use the 2019 arXiv v1 PDF linked in the note")
    check_finite_bounds()
    check_gaussian()
    with fitz.open(stream=pdf, filetype="pdf") as paper:
        images = {image['xref'] for image in paper[15].get_image_info(xrefs=True)}
        assert {1105, 1138} <= images
        for symmetric in (True, False):
            bias = fit_histogram(paper, 1105, symmetric)
            tilt = np.arctan(1 / bias)
            conservative = (1 + np.cos(tilt)) * bias + HIDDEN_Z - 2 - original_response(tilt)
            print(f"Projected gap without transverse information: {conservative:.4f}.")


if __name__ == "__main__":
    main()
