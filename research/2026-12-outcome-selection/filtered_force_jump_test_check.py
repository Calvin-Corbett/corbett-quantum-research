"""Check the filtered force witness for a sharp projection and a matched diffusion."""

from itertools import product
from math import exp, expm1, pi, sqrt

import numpy as np
from scipy.integrate import quad
from scipy.special import roots_hermitenorm


NORMAL_NODES, NORMAL_WEIGHTS = roots_hermitenorm(512)
NORMAL_WEIGHTS /= sqrt(2 * pi)


def information(time, strength):
    scaled_time = time * strength
    scores = scaled_time + sqrt(scaled_time) * NORMAL_NODES
    return NORMAL_WEIGHTS @ np.tanh(scores) ** 2


def information_rate(time, strength):
    scaled_time = time * strength
    scores = scaled_time + sqrt(scaled_time) * NORMAL_NODES
    return strength * (NORMAL_WEIGHTS @ (1 - np.tanh(scores) ** 2) ** 2)


def sharp_moment(center, width, strength, power):
    return width * quad(
        lambda u: (1 - abs(u)) ** power * information_rate(center + u * width, strength),
        -1, 1, points=[0], epsabs=1e-12,
    )[0]


def second_from_covariance(center, width, strength):
    start, end = center - width, center + width
    early = quad(lambda t: (center - t) * information(t, strength), start, center)[0]
    late = quad(lambda t: (end - t) * information(t, strength), center, end)[0]
    cross = width * quad(lambda t: information(t, strength), start, center)[0]
    return 2 * (early + late - cross) / width ** 2


def check_response_and_noise():
    rng = np.random.default_rng(526)
    for _ in range(48):
        elapsed = rng.uniform(0.004, 1.0, 16)
        force = rng.uniform(-1, 1, 16)
        response_time = rng.uniform(0.003, 1.2)
        response = rng.uniform(-1, 1)
        initial = response
        area = 0.0
        for duration, target in zip(elapsed, force):
            accumulated_fraction = -expm1(-duration / response_time)
            area += duration * target + response_time * accumulated_fraction * (response - target)
            response += (target - response) * accumulated_fraction
        np.testing.assert_allclose(area + response_time * (response - initial), elapsed @ force, atol=1e-13)

    contrast = 0.17
    magnitudes = np.array([0.03, 0.17, 0.21, 0.07])
    for power in (2, 4):
        independent = [np.prod(contrast + magnitudes[:power] * signs) for signs in product((-1, 1), repeat=power)]
        np.testing.assert_allclose(np.mean(independent), contrast ** power)


def check_covariance_and_echo():
    for strength in (0.3, 1.0, 2.1):
        for center, width in ((0.15, 0.04), (0.5, 0.01), (1.3, 0.07)):
            rate = information_rate(center, strength)
            step = 0.00002
            finite_difference = (information(center + step, strength) - information(center - step, strength)) / (2 * step)
            np.testing.assert_allclose(rate, finite_difference, rtol=2e-8)
            assert 0 <= rate <= strength * (1 - information(center, strength))
            np.testing.assert_allclose(
                second_from_covariance(center, width, strength),
                sharp_moment(center, width, strength, 2), atol=4e-14,
            )
            absolute_time = center * strength
            echo = NORMAL_WEIGHTS @ np.sqrt(1 - np.tanh(absolute_time + sqrt(absolute_time) * NORMAL_NODES) ** 2)
            np.testing.assert_allclose(echo, exp(-absolute_time / 2), atol=3e-13)


def sample_diffusion(center, width, strength):
    """Use exact Gaussian readout increments and trapezoids on both windows."""
    generator = np.random.default_rng(2987)
    trials = 96_000
    bins = 96
    before = (center - width) * strength
    score = before + sqrt(before) * generator.standard_normal(trials)
    previous = np.tanh(score)
    contrast = np.zeros(trials)
    step = strength * width / bins
    for index in range(2 * bins):
        score += step + sqrt(step) * generator.standard_normal(trials)
        present = np.tanh(score)
        sign = -1 if index < bins else 1
        contrast += sign * (previous + present) / (2 * bins)
        previous = present
    return contrast


def main():
    check_response_and_noise()
    check_covariance_and_echo()
    center, width, strength = 0.5, 0.01, 1.0
    second = sharp_moment(center, width, strength, 2)
    fourth = sharp_moment(center, width, strength, 4)
    fourth_ceiling = (4 / 3) * strength ** 2 * width ** 2
    simulated = sample_diffusion(center, width, strength)
    for_power_two = simulated ** 2
    standard_error = for_power_two.std() / sqrt(len(simulated))
    assert abs(for_power_two.mean() - second) < 6 * standard_error
    assert np.mean(simulated ** 4) < fourth_ceiling < fourth
    np.testing.assert_allclose(second, 0.00337373289044)
    np.testing.assert_allclose(fourth, 0.00202423034423)
    print(f'matched variance={second:.10f}; sharp fourth={fourth:.10f}; diffusion ceiling={fourth_ceiling:.10f}')
    print(f'simulated diffusion fourth={np.mean(simulated ** 4):.10f}')
    print(f'sharp echo={1 - information(center, strength):.8f}; gradual echo={exp(-strength * center / 2):.8f}')
    print('Checked 48 filter histories, nine covariance and echo settings, and 96000 simulated diffusion records.')


if __name__ == '__main__':
    main()
