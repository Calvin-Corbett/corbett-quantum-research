#!/usr/bin/env python3
"""Check which translating position flashes can share a Gaussian DP channel."""

from math import erf, exp, log, pi, sqrt

import numpy as np
from numpy.testing import assert_allclose
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import exp1, ndtr, roots_laguerre
from scipy.stats import poisson

from mirror_dp_hold_selector_check import G, HBAR

LAGUERRE_NODES, LAGUERRE_WEIGHTS = roots_laguerre(32)


def scaled_exp1(u):
    if u < 100:
        return exp(u) * exp1(u)
    return np.dot(LAGUERRE_WEIGHTS, 1 / (u + LAGUERRE_NODES))


def axial_kick_density(k):
    return exp1(k * k) / (2 * sqrt(pi))


def spherical_radial_density(k):
    return 2 * exp(-k * k) / sqrt(pi)


def gaussian_kick_density(k, width, dimensions):
    return (sqrt(2 / pi) * width)**dimensions * exp(-2 * width**2 * k**2)


def axial_limit(width):
    if width <= 1 / sqrt(2):
        return 0
    gap = 2 * width**2 - 1
    u = brentq(lambda u: u * scaled_exp1(u) - 1 / (1 + gap), 1e-12, 2 / gap)
    return exp(gap * u) * scaled_exp1(u) / (2 * sqrt(2) * width)


def spatial_limit(width):
    if width <= 1 / sqrt(2):
        return 0
    gap = 2 * width**2 - 1
    return exp(1) * gap / (2**2.5 * width**3)


def check_spectra():
    assert_allclose(2 * quad(axial_kick_density, 0, np.inf)[0], 1, atol=2e-11)
    assert_allclose(quad(spherical_radial_density, 0, np.inf)[0], 1, atol=2e-11)
    for displacement in (0.2, 1.0, 2.0, 4.0, 8.0):
        expected = 1 - sqrt(pi) * erf(displacement / 2) / displacement
        axial = 2 * quad(
            lambda k: axial_kick_density(k) * 2 * np.sin(k * displacement / 2)**2, 0, 12
        )[0]
        spatial = quad(
            lambda k: spherical_radial_density(k) * (1 - np.sinc(k * displacement / pi)),
            0, 12,
        )[0]
        assert_allclose([axial, spatial], expected, atol=3e-11, rtol=1e-9)
    print("Axial and spherical spectra integrate to the same Gaussian DP displacement law.")


def check_flash_rates():
    cutoff = 1 / sqrt(2)
    assert axial_limit(cutoff) == spatial_limit(cutoff) == 0
    axial_best_u = brentq(lambda u: scaled_exp1(u) - 2, 1e-5, 5)
    axial_best = 1 / (2 * sqrt(axial_best_u))
    spatial_best = sqrt(1.5)
    ratios = []
    for width in (0.7, 0.71, 0.8, 1.0, spatial_best, axial_best, 2.0, 4.0):
        axial, spatial = axial_limit(width), spatial_limit(width)
        assert -1e-15 <= spatial <= axial + 1e-12 <= 1 + 1e-12
        ratios.append((width, axial, spatial))
    assert max(ratios, key=lambda row: row[1])[0] == axial_best
    assert max(ratios, key=lambda row: row[2])[0] == spatial_best
    # Near the minimum width, compare with the proven upper and lower limits.
    gap = 1e-4
    near = sqrt((1 + gap) / 2)
    ratio = axial_limit(near) * 2 * sqrt(2) * near
    assert exp(1 - gap) * gap <= ratio <= exp(1) * gap
    print(f"Gaussian mark cutoff s/sigma={cutoff:.9f}, zero feasible rate at cutoff.")
    for width, axial, spatial in ratios:
        print(f"s/sigma={width:.9f}: axial kappa/C={axial:.9f}, 3D kappa/C={spatial:.9f}")
    for dimensions, width, limit in ((1, axial_best, axial_limit), (3, spatial_best, spatial_limit)):
        rate = limit(width)
        for k in np.geomspace(0.02, 8, 300):
            dp = axial_kick_density(k) if dimensions == 1 else exp(-k*k) / (2 * pi**1.5 * k*k)
            assert rate * gaussian_kick_density(k, width, dimensions) <= dp * (1 + 1e-12)
    assert_allclose(spatial_limit(spatial_best), exp(1) / (3 * sqrt(3)), rtol=2e-15)
    # The maximizer saturates the residual spectrum at one finite momentum.
    k = 1 / sqrt(2 * spatial_best**2 - 1)
    dp = exp(-k*k) / (2 * pi**1.5 * k*k)
    assert_allclose(dp, spatial_limit(spatial_best) * gaussian_kick_density(k, spatial_best, 3))


def check_echo():
    width = sqrt(1.5)
    displacement = 4
    mark_overlap = exp(-displacement**2 / (8 * width**2))
    normalized_peak = 1 / (sqrt(2 * pi) * width)
    overlap_integral = quad(
        lambda y: normalized_peak * exp(
            -((y - displacement / 2)**2 + (y + displacement / 2)**2) / (4 * width**2)
        ),
        -np.inf, np.inf,
    )[0]
    assert_allclose(overlap_integral, mark_overlap, atol=1e-13)
    flash_rate_fraction = spatial_limit(width)
    mass, sigma = 1e-14, 1e-6
    total_rate = G * mass**2 / (sqrt(pi) * HBAR * sigma)
    kappa = total_rate * flash_rate_fraction
    mean_events = 1
    counts = np.arange(32)
    corrected = (1 + exp(-mean_events * (1 - mark_overlap))) / 2
    summed = poisson.pmf(counts, mean_events) @ ((1 + mark_overlap**counts) / 2)
    assert_allclose(summed, corrected, atol=1e-14)
    dp_rate = total_rate * (1 - sqrt(pi) * erf(displacement / 2) / displacement)
    unread = (1 + exp(-dp_rate * mean_events / kappa)) / 2
    assert 0.5 < unread < corrected < 1
    print(f"3D example: C={total_rate:.9f}/s, kappa={kappa:.9f}/s, "
          f"median first mark={1e3*log(2)/kappa:.6f} ms")
    print(f"d/sigma={displacement}, single-mark wrong-side rate={ndtr(-displacement/(2*width)):.9f}, "
          f"H={1e3/kappa:.6f} ms, F_unread={unread:.9f}, F_flash_corrected={corrected:.9f}, "
          "F_phase_only_corrected=1.000000000")


if __name__ == "__main__":
    check_spectra()
    check_flash_rates()
    check_echo()
    print("All spectral dominance, Gaussian flash and reference return checks passed.")
