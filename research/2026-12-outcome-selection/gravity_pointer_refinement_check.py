#!/usr/bin/env python3
"""Check exact-label probabilities as the spacing of held pointer paths shrinks."""

from math import comb, exp, expm1, factorial, pi, sqrt

import numpy as np
from numpy.testing import assert_allclose
from scipy.linalg import eigvalsh, toeplitz
from scipy.optimize import brentq

from three_path_gravity_record_check import fourier_rate


def gram(size, theta):
    return toeplitz(np.exp(-theta * np.arange(size)**2))


def stable_flat_minimum(size, theta):
    """Use the rescaled inverse Vandermonde to avoid cancellation in tiny eigenvalues."""
    indexes = np.arange(size)
    nodes = np.exp(2 * theta * indexes)
    columns = []
    for j in indexes:
        others = indexes[indexes != j]
        numerator = np.polynomial.polynomial.polyfromroots(nodes[others])
        scaled_differences = nodes[others] * np.expm1(2 * theta * (j - others)) / (2 * theta)
        columns.append(numerator / np.prod(scaled_differences))
    inverse_v = np.column_stack(columns)
    inverse_d = np.exp(theta * indexes**2)
    scaled_inverse = inverse_d[:, None] * inverse_v * inverse_d[None, :]
    assert_allclose(scaled_inverse, scaled_inverse.T, rtol=2e-12, atol=0)
    return (2 * theta)**(size - 1) / eigvalsh(scaled_inverse)[-1]


def infinite_minimum(theta):
    # Poisson summation at frequency pi. Every summand is positive.
    odd = np.arange(-23, 24, 2)
    return sqrt(pi / theta) * float(np.sum(np.exp(-(odd * pi)**2 / (4 * theta))))


def check_fixed_span():
    for size in (3, 5, 9, 17):
        order = size - 1
        theta = 0.4 / order**2
        exact = stable_flat_minimum(size, theta)
        moment_bound = factorial(order) * theta**order
        binomial = np.array([(-1)**j * comb(order, j) for j in range(size)])
        leading = factorial(order) * (2 * theta)**order / comb(2 * order, order)
        assert 0 < exact <= moment_bound
        assert abs(np.linalg.norm(binomial)**2 / comb(2 * order, order) - 1) < 2e-15
        if size <= 5:
            assert_allclose(exact, eigvalsh(gram(size, theta))[0], rtol=1e-8, atol=0)
        small_theta = 1e-5
        flat_limit = factorial(order) * (2 * small_theta)**order / comb(2 * order, order)
        assert_allclose(stable_flat_minimum(size, small_theta), flat_limit, rtol=0.003, atol=0)
        print(f"Fixed span gHL^2=0.4, N={size:2d}: eta={exact:.9e}, "
              f"upper={moment_bound:.9e}, exact/leading={exact/leading:.8f}")


def check_resolution_time():
    for theta in (0.3, 1.0, 3.0):
        lower = infinite_minimum(theta)
        size = 128
        matrix = gram(size, theta)
        alternating = (-1.0)**np.arange(size) / sqrt(size)
        eta = eigvalsh(matrix)[0]
        rayleigh = alternating @ matrix @ alternating
        assert lower < eta <= rayleigh + 1e-14
        assert eta <= -expm1(-theta)
        direct = np.sum((-1.0)**np.arange(-60, 61) * np.exp(-theta * np.arange(-60, 61)**2))
        assert_allclose(lower, direct, atol=5e-15)
        print(f"theta={theta:.1f}: N=128 eta={eta:.9f}, many-path limit={lower:.9f}")
    theta_90 = brentq(lambda theta: infinite_minimum(theta) - 0.9, 0.1, 10)
    assert_allclose(infinite_minimum(theta_90), 0.9, atol=1e-13)
    # The nearest-neighbor tangent coefficient at q=0, estimated with a small shift.
    shift = 2.5e-9
    slope = fourier_rate(-shift, shift) / (2 * shift)**2
    print(f"90% limiting theta={theta_90:.9f}, illustrative g={slope:.9e} 1/(m^2 s)")
    for spacing in (100e-9, 10e-9):
        print(f"  spacing={spacing*1e9:.0f} nm, affine uniform sufficient H="
              f"{theta_90/(slope*spacing**2):.6f} s")
    return slope


def check_mirror(slope):
    span = 0.2e-6
    hold = 0.4 / (slope * span**2)
    for size in (3, 5):
        grid = np.linspace(-span / 2, span / 2, size)
        overlap = np.eye(size)
        for j, x in enumerate(grid):
            for k, y in enumerate(grid[:j]):
                overlap[j, k] = overlap[k, j] = exp(-hold * fourier_rate(x, y))

        coefficients = np.array([(-1)**j * comb(size - 1, j) for j in range(size)], dtype=float)
        coefficients /= np.linalg.norm(coefficients)
        witness = coefficients @ overlap @ coefficients / size
        eta = eigvalsh(overlap)[0]
        assert eta > 0
        assert size * witness >= eta
        # A uniform jump fraction greater than the witness permits would
        # leave a negative expectation in the residual reference state.
        excessive = 1.01 * size * witness
        residual = (overlap - excessive * np.eye(size)) / size
        assert coefficients @ residual @ coefficients < 0
        print(f"Full recoil model, H={hold:.6f} s, N={size}: eta={eta:.9e}, "
              f"reference dark probability={witness:.9e}")


if __name__ == "__main__":
    check_fixed_span()
    calibration = check_resolution_time()
    check_mirror(calibration)
    print("All grid refinement, large-grid and protected-reference checks passed.")
