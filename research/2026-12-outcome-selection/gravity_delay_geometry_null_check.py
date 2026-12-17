"""Check a first-order gravity-delay null and its finite-pass benchmark."""

from math import pi, sqrt

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import roots_legendre


HALF_LENGTH = 100.0  # Lengths are scaled by the inner transverse offset.
BRANCH_OFFSET = 0.3


def response(rail, position):
    return np.arcsinh(HALF_LENGTH / (rail - position)) - np.arcsinh(HALF_LENGTH / (rail + position))


def first_derivative(rail, position):
    distances = np.array([rail - position, rail + position])
    return np.sum(HALF_LENGTH / (distances * np.hypot(distances, HALF_LENGTH)))


def second_derivative(rail, position):
    distances = np.array([rail - position, rail + position])
    curvature = HALF_LENGTH * (2 * distances**2 + HALF_LENGTH**2) / (
        distances**2 * np.hypot(distances, HALF_LENGTH) ** 3
    )
    return curvature[0] - curvature[1]


def independent_ray_integral(rail, position):
    inner = quad(lambda x: 1 / np.hypot(x, rail - position), 0, HALF_LENGTH)[0]
    outer = quad(lambda x: 1 / np.hypot(x, rail + position), 0, HALF_LENGTH)[0]
    return inner - outer


def moments(function, sigma):
    nodes, weights = roots_legendre(72)
    points = BRANCH_OFFSET + sqrt(3) * sigma * nodes
    values = function(points)
    average = 0.5 * weights @ values
    deviation = sqrt(0.5 * weights @ ((values - average) ** 2))
    return average, deviation, values, weights / 2


def main():
    central_slope = first_derivative(1, BRANCH_OFFSET)
    outer_rail = brentq(lambda radius: 2 * first_derivative(radius, BRANCH_OFFSET) - central_slope, 1, 4)
    np.testing.assert_allclose(outer_rail, 1.867954589633, rtol=1e-11)

    def tuned(position):
        return response(1, position) - 2 * response(outer_rail, position)

    for rail in (1, outer_rail):
        for position in (-0.42, 0.15, BRANCH_OFFSET):
            np.testing.assert_allclose(response(rail, position), independent_ray_integral(rail, position), atol=1e-12)
    delta = 1e-4
    for branch in (-BRANCH_OFFSET, BRANCH_OFFSET):
        slope = (tuned(branch + delta) - tuned(branch - delta)) / (2 * delta)
        assert abs(slope) < 2e-8

    curvature = second_derivative(1, BRANCH_OFFSET) - 2 * second_derivative(outer_rail, BRANCH_OFFSET)
    sigma = 0.01
    _, fluctuation, _, _ = moments(tuned, sigma / 8)
    predicted = abs(curvature) * (sigma / 8) ** 2 / sqrt(5)
    np.testing.assert_allclose(fluctuation, predicted, rtol=2e-4)

    baseline_average, baseline_jitter, _, _ = moments(lambda y: response(1, y), sigma)
    average, jitter, values, weights = moments(tuned, sigma)
    baseline_ratio = baseline_jitter / abs(2 * baseline_average)
    tuned_ratio = jitter / abs(2 * average)
    np.testing.assert_allclose([baseline_ratio, tuned_ratio], [0.0177514059523, 0.0008233460593], rtol=1e-9)

    gravitational_constant = 6.67430e-11
    lightspeed = 299_792_458
    mass, wavelength = 1e-14, 1064e-9
    time_unit = 4 * gravitational_constant * mass / lightspeed**3
    frequency = 2 * pi * lightspeed / wavelength
    mean_delay_difference = 2 * average * time_unit
    true_click = 0.5 * weights @ np.sin(0.5 * frequency * time_unit * (values + average)) ** 2
    weak_phase_click = frequency**2 * (mean_delay_difference**2 + (time_unit * jitter) ** 2) / 8
    np.testing.assert_allclose(true_click, weak_phase_click, atol=0, rtol=1e-12)
    np.testing.assert_allclose(abs(mean_delay_difference), 5.717152447618e-51, atol=0, rtol=1e-9)
    np.testing.assert_allclose(true_click, 1.280524050488e-71, atol=0, rtol=1e-9)

    print(f"Outer rail offset: {outer_rail:.9f} inner offsets")
    print(f"Relative jitter before and after tuning: {baseline_ratio:.8%}, {tuned_ratio:.8%}")
    print(f"Tuned gravity delay and true-port probability: {abs(mean_delay_difference):.8e} s, {true_click:.8e}")
    print("Checked direct propagation integrals, stationary slopes and quadratic motion noise.")


if __name__ == "__main__":
    main()
