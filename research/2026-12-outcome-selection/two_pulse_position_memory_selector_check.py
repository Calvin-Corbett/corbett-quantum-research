"""Verify the oscillator memory transform and its unavoidable pointer phase."""

from math import atan, cos, pi, sin, tan

import numpy as np
from scipy.integrate import quad


def pulse_map(angle, area):
    """Heisenberg map in units with oscillator M*omega equal to one."""
    source_q, source_p = area * cos(angle), area * sin(angle)
    transform = np.eye(4)
    transform[0, 3] = source_p
    transform[1, 3] = -source_q
    transform[2, :2] = source_q, source_p
    return transform


def phase_for_train(centered_angles, areas):
    offsets = centered_angles[:, None] - centered_angles[None, :]
    products = np.outer(areas, areas)
    return -0.5 * np.sum(np.tril(products * np.sin(offsets), k=-1))


def check_train(angles, areas, half_width):
    total = np.eye(4)
    for angle, area in zip(angles, areas, strict=True):
        total = pulse_map(pi / 2 + angle, area) @ total

    desired = -np.dot(areas, np.sin(angles))
    momentum_term = np.dot(areas, np.cos(angles))
    phase = phase_for_train(angles, areas)
    np.testing.assert_allclose(momentum_term, 0, atol=4e-15)
    expected = np.eye(4)
    expected[1, 3] = -desired
    expected[2, 0] = desired
    expected[2, 3] = 2 * phase
    np.testing.assert_allclose(total, expected, atol=1e-14)

    cumulative = np.cumsum(areas * np.cos(angles))[:-1]
    weights = np.diff(np.tan(angles))
    np.testing.assert_allclose(desired, weights @ cumulative, atol=5e-15)
    np.testing.assert_allclose(phase, 0.5 * weights @ cumulative**2, atol=1e-14)
    assert phase >= desired**2 / (4 * tan(half_width)) - 1e-13
    return desired, phase


def check_finite_envelope(half_width):
    def cumulative(angle):
        return 1 - (angle / half_width) ** 2

    def weight(angle):
        return -2 * angle / (half_width**2 * cos(angle))

    a = quad(lambda angle: -sin(angle) * weight(angle), -half_width, half_width)[0]
    b = quad(lambda angle: cos(angle) * weight(angle), -half_width, half_width)[0]
    np.testing.assert_allclose(b, 0, atol=1e-12)

    def ordered(angle):
        earlier = quad(lambda other: weight(other) * sin(angle - other), -half_width, angle)[0]
        return weight(angle) * earlier

    phase = -0.5 * quad(ordered, -half_width, half_width)[0]
    derived_a = quad(lambda angle: cumulative(angle) / cos(angle) ** 2, -half_width, half_width)[0]
    derived_phase = 0.5 * quad(
        lambda angle: (cumulative(angle) / cos(angle)) ** 2, -half_width, half_width
    )[0]
    np.testing.assert_allclose((a, phase), (derived_a, derived_phase), atol=2e-14)
    assert phase > a**2 / (4 * tan(half_width))


def main():
    rng = np.random.default_rng(202612161833)
    half_width = 0.1
    pulse_area = 0.5 / sin(half_width)
    a, phase = check_train(
        np.array([-half_width, half_width]), np.array([pulse_area, -pulse_area]), half_width
    )
    np.testing.assert_allclose(a, 1)
    np.testing.assert_allclose(phase, 1 / (4 * tan(half_width)))

    for _ in range(96):
        window = rng.uniform(0.025, 1.3)
        angles = np.sort(rng.uniform(-window, window, size=7))
        areas = rng.normal(size=7)
        areas[-1] = -np.dot(areas[:-1], np.cos(angles[:-1])) / cos(angles[-1])
        check_train(angles, areas, window)

    for window in (0.04, 0.1, 0.4, 0.9):
        check_finite_envelope(window)

    error = 0.01
    mismatch = -atan(error / ((2 + error) * tan(half_width)))
    mismatch_map = pulse_map(pi / 2 + half_width, -(1 + error) * pulse_area) @ pulse_map(
        pi / 2 - half_width, pulse_area
    )
    np.testing.assert_allclose(mismatch, atan(mismatch_map[2, 1] / mismatch_map[2, 0]))
    print(f"Minimum pointer phase in M*omega=1 units: {phase:.10f}")
    print(f"Quadrature error for a 1% pulse imbalance: {abs(mismatch):.10f} rad")
    print("Checked the saturating pair, 96 signed pulse trains and four finite envelopes.")


if __name__ == "__main__":
    main()
