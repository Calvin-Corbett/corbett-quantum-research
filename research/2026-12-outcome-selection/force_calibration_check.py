"""Verify the force calibration and first-event response calculations."""

from math import exp, expm1, sqrt

import numpy as np
from scipy.integrate import quad


def verify_visibility_tradeoff():
    rng = np.random.default_rng(261210)
    checks = 0
    for count in (2, 3, 6, 19):
        for _ in range(40):
            plus, minus = rng.dirichlet(np.ones(count), size=2)
            mixture = (plus + minus) / 2
            posterior = (plus - minus) / (plus + minus)
            variance_of_posterior = mixture @ posterior**2
            visible = np.sqrt(plus * minus).sum()
            force = posterior / variance_of_posterior
            deviation = rng.normal(size=count)
            deviation -= mixture @ deviation
            deviation -= (mixture @ (deviation * posterior)) * force
            force += deviation
            assert np.allclose([plus @ force, minus @ force], [1, -1])
            eigenstate_noise = (plus @ (force - 1)**2 + minus @ (force + 1)**2) / 2
            assert eigenstate_noise + 1e-10 >= visible**2 / (1 - visible**2)
            checks += 1

    for visibility in (0, 0.01, 0.1, 0.3, 0.7, 0.9, 0.99, 0.9999):
        bias = sqrt(1 - visibility**2)
        forces = np.array([1, -1]) / bias
        plus = np.array([1 + bias, 1 - bias]) / 2
        minus = plus[::-1]
        assert np.allclose([plus @ forces, minus @ forces], [1, -1])
        assert np.isclose(np.sqrt(plus * minus).sum(), visibility)
        eigenstate_noise = (plus @ (forces - 1)**2 + minus @ (forces + 1)**2) / 2
        assert np.isclose(eigenstate_noise, visibility**2 / (1 - visibility**2))
        assert np.isclose(1 / bias, sqrt(1 + eigenstate_noise))
        checks += 1
    print(f"{checks} visibility, noise and equality cases passed")


def verify_posterior_preparation():
    for likelihood_ratio_bias in (0.1, 0.25, 0.6, 0.8, 0.98):
        plus = np.array([1 + likelihood_ratio_bias, 1 - likelihood_ratio_bias]) / 2
        minus = plus[::-1]
        for prior in (0.05, 0.25, 0.5, 0.75, 0.95):
            mixture = prior * plus + (1 - prior) * minus
            posterior = (prior * plus - (1 - prior) * minus) / mixture
            affine_expectation = prior * 1 + (1 - prior) * -1
            assert np.isclose(mixture @ posterior, affine_expectation)
            assert mixture @ posterior**2 < 1
            assert np.isclose(np.sqrt(plus * minus).sum(), sqrt(1-likelihood_ratio_bias**2))
    print("25 posterior versus affine preparation cases passed")


def verify_first_event_response():
    hold_times = (0.001, 0.01, 0.025, 0.1, 0.3, 1, 2, 10)
    rates = (0.03, 0.3, 1, 3, 10, 25)
    count = 0
    for x in hold_times:
        event_probability = -expm1(-x)
        raw_mean = quad(lambda u: exp(-u) * (x - u + 1) / x, 0, x)[0]
        raw_square = quad(lambda u: exp(-u) * ((x - u + 1) / x)**2, 0, x)[0]
        absolute_bound = 1 / expm1(2 * x)
        event_bound = exp(-x) / event_probability
        assert np.isclose(raw_mean, 1)
        assert np.isclose(raw_square - 1, event_probability / x**2)
        assert event_probability / x**2 >= event_bound >= absolute_bound
        assert 1 / (2 * x) >= absolute_bound
        count += 1
        for beta_over_gamma in rates:
            ratio = beta_over_gamma
            def emitted_force(age):
                return -expm1(-ratio * age) + ratio * exp(-ratio * age)
            mean = quad(lambda u: exp(-u) * emitted_force(x - u), 0, x)[0]
            mean_square = quad(lambda u: exp(-u) * emitted_force(x - u)**2, 0, x)[0]
            target = -expm1(-ratio * x)
            assert np.isclose(mean, target)
            assert mean_square >= target**2 / event_probability - 1e-13
            assert np.isclose(emitted_force(0), ratio)
            count += 1
    print(f"{count} causal first-event response cases passed")
    x = 0.025
    print(f"example: visibility={exp(-x):.8f}, noise bound={1/expm1(2*x):.8f}, "
          f"Gaussian noise={1/(2*x):.8f}, event noise={-expm1(-x)/x**2:.8f}")


if __name__ == "__main__":
    verify_visibility_tradeoff()
    verify_posterior_preparation()
    verify_first_event_response()
