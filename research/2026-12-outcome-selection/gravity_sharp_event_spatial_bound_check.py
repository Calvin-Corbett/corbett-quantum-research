"""Check sharp partition bounds for the pinned Gaussian gravity example."""

from itertools import product
from math import erf, pi, sqrt

import numpy as np
from numpy.polynomial.hermite import hermgauss
from scipy.integrate import quad


THREE_PATH = np.array([1, -2, 1])
FOUR_PATH = np.array([1, -3, 3, -1])


def partitions(size):
    """Yield one set of block labels per partition."""
    for labels in product(range(size), repeat=size):
        if tuple(dict.fromkeys(labels)) == tuple(range(1 + max(labels))):
            yield np.array(labels)


def witness(weights, rates):
    return -0.5 * weights @ rates @ weights


def check_partitions(weights, count, rng):
    size = len(weights)
    labels = list(partitions(size))
    assert len(labels) == count
    cuts = np.array([path[:, None] != path for path in labels], dtype=float)
    for path, cut in zip(labels, cuts, strict=True):
        totals = np.bincount(path, weights=weights)
        np.testing.assert_equal(2 * witness(weights, cut), np.sum(totals**2))
        assert witness(weights, cut) >= cut[0, -1]

    for _ in range(64):
        sharp = np.einsum("k,kij->ij", rng.exponential(size=count), cuts)
        phases = rng.normal(size=(size, 4))
        residual = 0.5 * np.sum((phases[:, None] - phases) ** 2, axis=-1)
        rates = sharp + residual
        assert witness(weights, rates) >= sharp[0, -1]

        delay = 1e-8 / rates.max()
        returned = np.exp(-delay * rates)
        assert np.linalg.eigvalsh(returned).min() >= -2e-15
        dark_probability = (weights @ np.expm1(-delay * rates) @ weights) / (
            size * (weights @ weights)
        )
        predicted_slope = 2 * witness(weights, rates) / (size * (weights @ weights))
        np.testing.assert_allclose(dark_probability / delay, predicted_slope, rtol=3e-8)


def dimensionless_rate(separation):
    if separation == 0:
        return 0.0
    return 1 - sqrt(pi) * erf(separation / 2) / separation


def dim_rate_integral(separation):
    integrand = lambda u: -np.expm1(-((separation * u / 2) ** 2))
    return quad(integrand, 0, 1, epsabs=1e-18)[0]


def stable_spatial_witness(step, order):
    # The normalized Newton covariance is a uniform scale mixture of
    # exp(-(u x / 2)**2). Its Fourier variable has variance u**2 / 2.
    nodes, weights = hermgauss(24)

    def integrand(u):
        difference = 2 * np.sin(nodes * u * step / 2)
        return np.dot(weights, difference ** (2 * order)) / (2 * sqrt(pi))

    return quad(integrand, 0, 1, epsabs=1e-22)[0]


def check_gaussian():
    span = 0.4
    outer = dimensionless_rate(span)
    for distance in (span / 3, span / 2, 2 * span / 3, span):
        np.testing.assert_allclose(dimensionless_rate(distance), dim_rate_integral(distance), rtol=2e-12)

    three = 4 * dimensionless_rate(span / 2) - outer
    four = 15 * dimensionless_rate(span / 3) - 6 * dimensionless_rate(2 * span / 3) + outer
    np.testing.assert_allclose(three, stable_spatial_witness(span / 2, 2), rtol=1e-9)
    np.testing.assert_allclose(four, stable_spatial_witness(span / 3, 3), rtol=1e-8)
    np.testing.assert_allclose([three / outer, four / outer], [0.00900071425, 0.0000564305171], rtol=2e-8)

    segments = np.array([1, 2, 4, 8, 16, 32])
    bounds = np.array([m * stable_spatial_witness(span / (3 * m), 3) for m in segments])
    np.testing.assert_allclose(bounds[-1] / bounds[-2], 2**-5, rtol=4e-5)
    return outer, three / outer, four / outer, bounds[2] / outer


def main():
    rng = np.random.default_rng(20261216)
    check_partitions(THREE_PATH, 5, rng)
    check_partitions(FOUR_PATH, 15, rng)
    outer, three, four, chained = check_gaussian()
    print(f"Outer dephasing in Gaussian rate units: {outer:.10f}")
    print(f"Three- and four-path sharp-event ceilings relative to outer dephasing: {three:.8%}, {four:.8%}")
    print(f"Four chained segments, ceiling relative to outer dephasing: {chained:.8%}")
    print("Checked all partitions, 128 rate mixtures, protected-reference slopes and Gaussian integrals.")


if __name__ == "__main__":
    main()
