"""Check the exact echo recoil for early and late pointer localization."""

from math import cos, pi, sin, tan

import numpy as np
from scipy.integrate import quad


def pulse_map(angle, area):
    a, b = area * cos(angle), area * sin(angle)
    matrix = np.eye(4)
    matrix[0, 3] = b
    matrix[1, 3] = -a
    matrix[2, :2] = a, b
    return matrix


def echo_kicks(half_width, net_area):
    area = net_area / (2 * sin(half_width))
    first = pulse_map(pi / 2 - half_width, area)
    second = pulse_map(pi / 2 + half_width, -area)
    correction = np.eye(4)
    correction[2, 3] = -area**2 * sin(2 * half_width)
    completed = correction @ second @ first
    kick = np.array([0, 0, 0, 1])
    early = np.linalg.solve(first, kick)
    late = np.linalg.solve(completed, kick)

    b = area * cos(half_width)
    np.testing.assert_allclose(early, [-b, net_area / 2, 0, 1], atol=1e-14)
    np.testing.assert_allclose(late, [0, net_area, 0, 1], atol=1e-14)
    return early, late


def check_cosine_profile():
    """Use units with support half-width and hbar equal to one."""
    edge = pi / 2
    cutoff = 160.0

    def momentum_density(momentum):
        even_transform = np.sinc((momentum + edge) / pi) + np.sinc((momentum - edge) / pi)
        return even_transform**2 / (2 * pi)

    norm = 2 * quad(momentum_density, 0, cutoff, limit=500)[0]
    finite_variance = 2 * quad(lambda q: q**2 * momentum_density(q), 0, cutoff, limit=500)[0]
    spectral_tail = 4 * edge**2 / (pi * cutoff * (1 - (edge / cutoff) ** 2) ** 2)
    derivative_variance = quad(lambda y: edge**2 * sin(edge * y) ** 2, -1, 1)[0]
    np.testing.assert_allclose(derivative_variance, edge**2)
    assert 0 <= 1 - norm <= spectral_tail / cutoff**2
    assert finite_variance <= derivative_variance <= finite_variance + spectral_tail


def check_moment_comparison():
    early, late = echo_kicks(0.1, 1.0)
    for angle in (0.04, 0.25, 0.6, 1.1):
        echo_kicks(angle, 0.8)

    displacements = np.array([early, -early, late, -late, np.zeros(4)])
    weights = np.array([0.1, 0.1, 0.15, 0.15, 0.5])
    np.testing.assert_allclose(weights @ displacements, np.zeros(4), atol=1e-15)
    covariance = (displacements.T * weights) @ displacements
    comparison = 0.5 * np.outer(late, late)
    subset = covariance[3, 3], covariance[0, 3], covariance[0, 0]
    np.testing.assert_allclose(subset, [0.5, -0.9966644423259, 4.9667000529842])
    np.testing.assert_allclose(comparison[3, 3], subset[0])
    np.testing.assert_allclose(comparison[0], np.zeros(4), atol=1e-14)
    return subset


def main():
    check_cosine_profile()
    variance, cross, source = check_moment_comparison()
    print(f"Matched pointer momentum variance in recoil units: {variance:.8f}")
    print(f"Mixed timing covariance and source variance: {cross:.8f}, {source:.8f}")
    print("Checked five pulse pairs, the compact cosine spectrum and the matched-noise echo.")


if __name__ == "__main__":
    main()
