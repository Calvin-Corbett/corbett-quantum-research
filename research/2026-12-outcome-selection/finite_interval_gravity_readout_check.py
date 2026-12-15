"""Check finite-window formulas in units T = hbar = 1."""

import numpy as np
from scipy.fft import dst, rfft, rfftfreq
from scipy.integrate import quad, trapezoid
from scipy.special import eval_legendre, expit, ndtr


def modular_exponent(profile):
    samples = 2**19
    step = 512 / samples
    u = step * (np.arange(samples) - samples / 2)
    t = expit(u)
    news = expit(u) * expit(-u) * profile(t)
    frequencies = 2 * np.pi * rfftfreq(samples, step)
    transform = step * rfft(news)
    weight = np.full_like(frequencies, np.pi)
    weight[1:] = np.tanh(np.pi * frequencies[1:]) / frequencies[1:]
    return trapezoid(weight * np.abs(transform)**2, frequencies) / np.pi


def sine_exponent(profile):
    samples = 8191
    theta = np.pi * np.arange(1, samples + 1) / (samples + 1)
    t = (1 - np.cos(theta)) / 2
    news = np.sin(theta) * profile(t) / 2
    coefficients = np.sqrt(np.pi / (samples + 1)) * dst(news, type=1, norm="ortho")
    frequencies = np.arange(1, samples + 1)
    return np.sum(coefficients**2 / frequencies), np.sum(coefficients**2)


def reset(t):
    return 1 - 2 * t


def held(t):
    return np.abs(reset(t))


def record_limits(exponent):
    minimum_error = (1 - np.sqrt(-np.expm1(-exponent))) / 2
    quadrature_error = ndtr(-np.sqrt(exponent))
    yield_at_one_percent = -np.expm1(-exponent / 2) / (1 - 2 * np.sqrt(.01 * .99))
    return minimum_error, quadrature_error, yield_at_one_percent


def check_matched_pulses():
    for name, profile, exact in (("held", held, 1 / (4 * np.pi)),
                                 ("reset", reset, np.pi / 64)):
        energy = quad(lambda t: profile(t)**2, 0, 1)[0]
        entropy = 2 * np.pi * quad(lambda t: t * (1 - t) * profile(t)**2, 0, 1)[0]
        np.testing.assert_allclose(energy, 1 / 3, atol=1e-14)
        np.testing.assert_allclose(entropy, np.pi / 15, atol=1e-14)
        sine, weighted_energy = sine_exponent(profile)
        np.testing.assert_allclose(sine, exact, atol=1e-8, rtol=0)
        np.testing.assert_allclose(modular_exponent(profile), exact, atol=1e-8, rtol=0)
        if name == "reset":
            np.testing.assert_allclose(quad(reset, 0, 1)[0], 0, atol=1e-14)
            np.testing.assert_allclose(sine, weighted_energy / 2, atol=1e-14)
        lower, quadrature, yield_bound = record_limits(12 * exact)
        print(f"{name}: error >= {lower:.6f}, quadrature error {quadrature:.6f}, "
              f"1%-error yield <= {yield_bound:.6f} at ET/hbar=4")


def check_varied_pulses():
    rng = np.random.default_rng(20261215)
    maximum_difference = 0
    for _ in range(48):
        coefficients = rng.normal(size=6) / np.arange(1, 7)
        coefficients[0] = 0

        def profile(t):
            return sum(coefficient * eval_legendre(n, 2 * t - 1)
                       for n, coefficient in enumerate(coefficients))

        sine, weighted_energy = sine_exponent(profile)
        modular = modular_exponent(profile)
        maximum_difference = max(maximum_difference, abs(sine - modular))
        np.testing.assert_allclose(sine, modular, atol=1e-8, rtol=0)
        np.testing.assert_allclose(quad(profile, 0, 1)[0], 0, atol=1e-14)
        assert sine <= weighted_energy / 2 + 1e-12
    print(f"48 independent zero-memory pulse checks. Maximum transform discrepancy "
          f"{maximum_difference:.2e}.")


if __name__ == "__main__":
    check_matched_pulses()
    check_varied_pulses()
