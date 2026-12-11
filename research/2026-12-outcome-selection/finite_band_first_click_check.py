"""Check the finite-band detector's spectral and first-event formulas."""

from itertools import product
from math import factorial

import numpy as np
from scipy.integrate import cumulative_trapezoid, quad
from scipy.special import roots_legendre, zeta


def ready_log(times):
    times = np.asarray(times, dtype=float)
    result = np.empty_like(times)
    small = np.abs(times) < 0.03
    t = times[small]
    result[small] = np.log1p(-t**2 / 18 + t**4 / 720 - t**6 / 50400)
    t = times[~small]
    real = 4 * np.sin(t / 2) ** 2 / t**2
    imag = -2 * (t - np.sin(t)) / t**2
    result[~small] = np.log(real**2 + imag**2)
    return result


def ready_probability(times):
    return np.exp(ready_log(times))


def ready_derivative(times):
    times = np.asarray(times, dtype=float)
    result = np.empty_like(times)
    small = np.abs(times) < 0.03
    t = times[small]
    result[small] = -t / 9 + t**3 / 180 - t**5 / 8400
    t = times[~small]
    result[~small] = -16 * (t * np.cos(t / 2) - 2 * np.sin(t / 2)) ** 2 / t**5
    return result


def chain(last_site):
    sites = np.arange(last_site + 1, dtype=float)
    diag = 0.5 * (1 - 1 / ((2 * sites + 1) * (2 * sites + 3)))
    links = np.sqrt((sites[:-1] + 1) * (sites[:-1] + 2)) / (2 * (2 * sites[:-1] + 3))
    return np.diag(diag) + np.diag(links, 1) + np.diag(links, -1)


def check_spectrum():
    nodes, quadrature_weights = roots_legendre(256)
    energies = (nodes + 1) / 2
    probability_weights = (1 - energies) * quadrature_weights
    cases = 0
    for t in np.r_[0, np.geomspace(0.01, 120, 141)]:
        phase = np.exp(-1j * t * energies)
        amplitude = np.dot(probability_weights, phase)
        derivative = -1j * np.dot(energies * probability_weights, phase)
        np.testing.assert_allclose(abs(amplitude) ** 2, ready_probability(t), atol=3e-14)
        np.testing.assert_allclose(
            2 * np.real(amplitude.conj() * derivative), ready_derivative(t), atol=3e-14
        )
        cases += 1
    for last_site in (2, 4, 7, 11, 16):
        hamiltonian = chain(last_site)
        spectrum = np.linalg.eigvalsh(hamiltonian)
        assert spectrum.min() > 0 and spectrum.max() < 1
        state = np.eye(last_site + 1)[0]
        for order in range(2 * last_site + 2):
            np.testing.assert_allclose(state[0], 2 / ((order + 1) * (order + 2)), atol=3e-16)
            state = hamiltonian @ state
            cases += 1
    return cases


def tail_upper(start, y):
    assert y < start + 1
    return (y**start / factorial(start)) / (1 - y / (start + 1))


def check_finite_click():
    cases = 0
    for window, last_site in ((10, 11), (10, 15), (20, 21), (20, 25), (30, 30)):
        order = 2 * (last_site + 1)
        amplitude_error = 2 * tail_upper(order, window / 2)
        derivative_error = tail_upper(order - 1, window / 2)
        ready_minimum = ready_probability(window) - 2 * amplitude_error
        assert ready_minimum > 0
        upper_bound = (
            2 * amplitude_error
            + window * (2 * derivative_error + amplitude_error) / ready_minimum
        )
        energies, vectors = np.linalg.eigh(chain(last_site) - np.eye(last_site + 1) / 2)
        weights = vectors[0, :] ** 2
        times = np.linspace(0, window, 8001)
        phases = np.exp(-1j * np.outer(times, energies))
        amplitude = phases @ weights
        amplitude_derivative = -1j * phases @ (energies * weights)
        ready = abs(amplitude) ** 2
        ready_change = 2 * np.real(amplitude.conj() * amplitude_derivative)
        return_hazard = np.maximum(ready_change, 0) / ready
        first_survival = ready * np.exp(
            -cumulative_trapezoid(return_hazard, times, initial=0)
        )
        np.testing.assert_allclose(ready[0], 1, atol=2e-14)
        assert np.max(np.abs(ready - ready_probability(times))) <= 2 * amplitude_error + 2e-14
        assert np.max(np.abs(ready_change - ready_derivative(times))) <= (
            2 * derivative_error + amplitude_error + 2e-14
        )
        assert np.max(np.abs(first_survival - ready_probability(times))) <= upper_bound + 2e-14
        if last_site == 15:
            assert upper_bound < 3.4e-10
            print(
                f"15 sites beyond ready: survival error <= {upper_bound:.3e} through x=10; "
                f"click probability = {1-ready_probability(window):.6f}."
            )
        cases += 1
    return cases


def check_stretched_tail():
    cases = 0
    for p in (1.5, 2.0, 3.0):
        cutoff = 600 ** (-1 / p)
        def integrand(s):
            return float(-ready_log(s**-p))

        near_zero = cutoff * (2 * p * (1 - np.log(cutoff)) - np.log(4))
        # For y >= 600 the log tail differs from 2 log(y) - log(4) by at most 3/y.
        integral_upper = near_zero + 3 * cutoff ** (p + 1) / (p + 1)
        integral_upper += quad(integrand, cutoff, 1, limit=2000, epsabs=5e-7)[0]
        integral_upper += quad(integrand, 1, np.inf, epsabs=5e-7)[0]
        previous = 0
        for time in (90, 200, 500, 1500, 4000):
            scale = (time / zeta(p)) ** (1 / p)
            retained = int(np.ceil(scale * 50))
            arguments = (scale / np.arange(1, retained + 1)) ** p
            log_sum = -ready_log(arguments).sum()
            # For u <= 1, -log R(u) <= u^2/17 by the exact energy variance.
            tail = scale ** (2 * p) * retained ** (1 - 2 * p) / (17 * (2 * p - 1))
            assert log_sum > previous
            assert log_sum <= scale * (integral_upper + 3e-6)
            assert log_sum + tail >= scale * quad(
                integrand, 1 / scale, np.inf, limit=1500, epsabs=5e-7
            )[0] - scale * 3e-6
            previous = log_sum
            cases += 1
    return cases


def check_first_exit():
    cases = 0
    for weight, deadline in product((0, 0.07, 0.5, 0.81, 1), (0.2, 1, 3, 10, 21)):
        integrated = quad(lambda x: weight * float(-ready_derivative(x)), 0, deadline)[0]
        np.testing.assert_allclose(integrated, weight * (1 - ready_probability(deadline)), atol=2e-12)
        cases += 1
    return cases


def main():
    cases = check_spectrum() + check_finite_click() + check_stretched_tail() + check_first_exit()
    print(f"{cases} cases passed (spectral density, first click, finite chains, and late tails).")


if __name__ == "__main__":
    main()
