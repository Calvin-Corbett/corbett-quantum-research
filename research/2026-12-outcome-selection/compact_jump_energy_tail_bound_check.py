"""Check the concentration calculation for the compact relative latch."""

from math import pi, sqrt

import numpy as np
from scipy.special import roots_legendre


def concentration(c, nodes=72):
    points, weights = roots_legendre(nodes)
    roots = np.sqrt(weights)
    difference = points[:, None] - points
    kernel = c / pi * np.sinc(c * difference / pi)
    weighted = roots[:, None] * kernel * roots
    return np.linalg.eigvalsh(weighted)[-1]


def concentration_from_fourier(c):
    position, position_weights = roots_legendre(48)
    momentum, momentum_weights = roots_legendre(55)
    fourier = np.exp(1j * c * momentum[:, None] * position)
    quadrature = sqrt(c / (2 * pi)) * np.sqrt(momentum_weights[:, None] * position_weights)
    singular_values = np.linalg.svd(quadrature * fourier, compute_uv=False)
    return singular_values[0] ** 2


def check_approximate_outputs(largest, rng):
    # Test the inequalities in independent principal-angle blocks with
    # overlap norm equal to the computed concentration norm.
    position = np.zeros((8, 8))
    momentum = np.zeros_like(position)
    angles_squared = [largest, largest / 3, largest / 5, largest / 12]
    for index, overlap in enumerate(angles_squared):
        first = 2 * index
        region = slice(first, first + 2)
        direction = np.array([sqrt(overlap), sqrt(1 - overlap)])
        position[first, first] = 1
        momentum[region, region] = np.outer(direction, direction)
    np.testing.assert_allclose(np.linalg.norm(momentum @ position, 2) ** 2, largest)
    for _ in range(64):
        state = rng.normal(size=8) + 1j * rng.normal(size=8)
        state /= np.linalg.norm(state)
        occupation = np.linalg.norm(position @ state) ** 2
        high_momentum = np.linalg.norm(state - momentum @ state) ** 2
        finite_precision_minimum = max(0.0, sqrt(occupation) - sqrt(largest)) ** 2
        assert high_momentum >= finite_precision_minimum

        compact = position @ state
        compact /= np.linalg.norm(compact)
        compact_tail = np.linalg.norm(compact - momentum @ compact) ** 2
        assert compact_tail >= 1 - largest - 5e-15


def main():
    coefficients = [0.0001, 0.5, 1, 2, 3, 4, 6]
    eigenvalues = [concentration(c) for c in coefficients]
    for c, largest in zip(coefficients, eigenvalues, strict=True):
        np.testing.assert_allclose(largest, concentration_from_fourier(c), rtol=3e-13)
        assert 0 < largest < 1
    np.testing.assert_allclose(eigenvalues[0], 2 * coefficients[0] / pi, rtol=2e-8)
    assert np.all(np.diff(eigenvalues) > 0)

    one, two = eigenvalues[2:4]
    np.testing.assert_allclose([one, two], [0.5725817806379, 0.8805599223173], rtol=2e-13)
    rates = 0.01 / (1 - np.array([one, two]))
    np.testing.assert_allclose(rates, [0.0233962885694, 0.0837239910926], rtol=2e-12)
    for largest in (one, two):
        check_approximate_outputs(largest, np.random.default_rng(20261216))

    print(f"Largest concentration at c=1 and c=2: {one:.10f}, {two:.10f}")
    print(f"Exact click ceilings with a 1% energy tail: {rates[0]:.8%}, {rates[1]:.8%}")
    print("Checked seven cutoffs by two methods and 128 finite-precision states.")


if __name__ == "__main__":
    main()
