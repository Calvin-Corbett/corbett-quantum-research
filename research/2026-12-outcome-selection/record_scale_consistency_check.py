"""Check coarse Bell records and a detector reset at matched pooled timing."""

from math import exp, log, sqrt

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.linalg import expm


def bare_survival(time, scales):
    return np.exp(-scales * time**2)


def filtered_survival(scales, left_weight, reset, times):
    weights = np.array([left_weight, 1 - left_weight])

    def derivative(time, survivors):
        columns = survivors.reshape(2, 2)
        baseline = weights * bare_survival(time, scales)
        reference = baseline / baseline.sum()
        loss = 2 * time * scales[:, None] * columns
        return (-loss + reset * (reference[:, None] * columns.sum(axis=0) - columns)).ravel()

    solved = solve_ivp(derivative, (0, times[-1]), np.eye(2).ravel(), t_eval=times,
                       method="DOP853", rtol=2e-10, atol=1e-12)
    if not solved.success:
        raise RuntimeError(solved.message)
    populations = solved.y.reshape(2, 2, -1)
    return populations.sum(axis=0)


def survival_gap(scales, left_weight, reset, time):
    weights = np.array([left_weight, 1 - left_weight])

    def integrand(s):
        bare = bare_survival(s, scales)
        return exp(-reset * s) * 2 * s * (scales[1] - scales[0]) * bare.prod() / (weights @ bare)**2

    pooled = weights @ bare_survival(time, scales)
    return pooled * quad(integrand, 0, time, epsabs=1e-12)[0]


def verify_current_decomposition():
    # A stationary Bell cycle that moves across the two declared labels at every jump.
    operator = np.zeros((4, 4), dtype=complex)
    for source, target in ((0, 2), (2, 1), (1, 3), (3, 0)):
        operator[target, source] = 1j
        operator[source, target] = -1j
    state = np.ones(4) / 2
    current = 2 * np.imag(state[:, None] * operator * state[None, :])
    np.testing.assert_allclose(operator @ state, 0, atol=1e-14)
    np.testing.assert_allclose(current[2:, :2].sum(), 0, atol=1e-14)
    directed_current = np.maximum(current[2:, :2], 0).sum()
    np.testing.assert_allclose(directed_current, 1, atol=1e-14)
    rates = np.maximum(current.T, 0) / state[:, None]**2
    np.testing.assert_allclose(rates[:2, 2:].sum(axis=1), 2, atol=1e-14)
    np.testing.assert_allclose(rates[2:, :2].sum(axis=1), 2, atol=1e-14)
    generator = rates - np.diag(rates.sum(axis=1))
    target = np.array([[-2, 2], [2, -2]])
    for time in (0.1, 0.5, 1.0):
        np.testing.assert_allclose(expm(generator * time)[:2, 2:].sum(axis=1), expm(target * time)[0, 1])


def verify_bell_clock(scales):
    for scale in scales:
        for time in (0.02, 0.1, 0.5, 1.0):
            population = exp(-scale * time**2)
            theta_dot = scale * time / sqrt(np.expm1(scale * time**2))
            assert theta_dot <= sqrt(scale)
            current = 2 * theta_dot * sqrt(population * (1 - population))
            np.testing.assert_allclose(current / population, 2 * scale * time)


def main():
    verify_current_decomposition()
    rng = np.random.default_rng(20261212)
    for _ in range(100):
        scales = np.array(sorted(rng.uniform(0.3, 10, 2)))
        left_weight = rng.uniform(0.1, 0.9)
        reset = rng.uniform(0, 20)
        times = np.linspace(0, rng.uniform(0.1, 1.5), 8)
        actual = filtered_survival(scales, left_weight, reset, times)
        weights = np.array([left_weight, 1 - left_weight])
        pooled = weights @ bare_survival(times[None, :], scales[:, None])
        predicted_gap = [survival_gap(scales, left_weight, reset, time) for time in times]
        np.testing.assert_allclose(weights @ actual, pooled, atol=1e-9, rtol=0)
        np.testing.assert_allclose(actual[0] - actual[1], predicted_gap, atol=1e-9, rtol=0)

    scales = np.array([1.0, 9.0])
    verify_bell_clock(scales)
    deadline = sqrt(log(scales[1] / scales[0]) / (scales[1] - scales[0]))
    original = bare_survival(deadline, scales)
    print(f"Deadline {deadline:.7f}, survival by preparation {original}, pooled={original.mean():.8f}")
    print(f"Full timed-record TV from coarse rate model without reset: {(original[0] - original[1])/2:.8f}")
    for reset in (0, 1, 5, 20, 100):
        clock = filtered_survival(scales, 0.5, reset, np.array([deadline]))[:, 0]
        gap = survival_gap(scales, 0.5, reset, deadline)
        np.testing.assert_allclose(clock[0] - clock[1], gap, atol=1e-10, rtol=0)
        print(f"Reset={reset:3}: prep gap={gap:.8f}, pooled survival={clock.mean():.8f}")
    print("100 seeded reset integrations preserve the reference pooled clock.")


if __name__ == "__main__":
    main()
