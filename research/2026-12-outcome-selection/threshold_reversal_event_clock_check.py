"""Check the stopped Gaussian reversal and sharp-event comparison."""

from math import cosh, exp, log, sqrt

import numpy as np
from scipy.integrate import solve_bvp


def dephase(state, survival):
    """In the two supported Bell branches, preserve populations."""
    return state * np.array([[1.0, survival], [survival, 1.0]])


def check_history(rng, threshold=None):
    """Compare the instruments at the same realized sequence of settings."""
    eta = 0.8
    kappa = 0.09375
    event_fraction = 0.49142355234961066
    loss_rate = (1 / eta - 1) / 8
    equivalent_loss = ((1 / eta + 8 * kappa) - 1) / 8
    likelihood = np.ones(2)
    bell = np.ones((2, 2)) / 2
    ordinary = bell.copy()
    earlier = bell.copy()
    extra_loss = bell.copy()
    port_recovered = bell.copy()
    information = 0.0

    for index in range(5):
        means = rng.normal(0, 0.65, size=2)
        observation = rng.normal(0, 0.7)
        gap = means[1] - means[0]
        if threshold is not None and index == 4:
            # Force the endpoint used by the analytic continuous-crossing result.
            log_odds = np.log(likelihood[1] / likelihood[0])
            observation = means.mean() + (threshold - log_odds) / gap
        increment = gap * (observation - means.mean())
        # Divide out the same positive density from both branches.
        density = np.exp([min(0.0, -increment), min(0.0, increment)])
        likelihood *= density
        weight = np.sqrt(np.outer(density, density))
        step = gap**2
        information += step
        ordinary = dephase(ordinary * weight, exp(-loss_rate * step))
        earlier = dephase(earlier, exp(-kappa * step))
        earlier = dephase(earlier * weight, exp(-loss_rate * step))
        extra_loss = dephase(extra_loss * weight, exp(-equivalent_loss * step))
        port_recovered = dephase(port_recovered * weight, exp(-kappa * step))

    if threshold is not None:
        np.testing.assert_allclose(log(likelihood[1] / likelihood[0]), threshold)
    np.testing.assert_allclose(earlier, extra_loss, atol=0, rtol=2e-12)
    at_flag = dephase(ordinary, 1 - event_fraction)
    low = likelihood.min()
    inverse = np.sqrt(low / likelihood)
    np.testing.assert_allclose(np.diag(inverse**2 * likelihood), np.eye(2) * low)
    for state, expected in (
        (ordinary, exp(-loss_rate * information)),
        (earlier, exp(-(loss_rate + kappa) * information)),
        (at_flag, (1 - event_fraction) * exp(-loss_rate * information)),
        (port_recovered, exp(-kappa * information)),
    ):
        output = state * np.outer(inverse, inverse)
        np.testing.assert_allclose(np.trace(output), low, atol=0, rtol=2e-12)
        np.testing.assert_allclose(
            2 * output[0, 1] / np.trace(output), expected, atol=0, rtol=2e-12
        )


def crossing_transform(threshold, rate):
    return cosh(threshold / 2) / cosh(threshold * sqrt(0.25 + 2 * rate))


def check_crossing_transform(threshold, rate, branch):
    grid = np.linspace(-threshold, threshold, 61)

    def dynamics(_, values):
        return np.vstack((values[1], 2 * rate * values[0] - branch * values[1]))

    def endpoints(left, right):
        return np.array([left[0] - 1, right[0] - 1])

    initial = np.vstack((np.ones_like(grid), np.zeros_like(grid)))
    solution = solve_bvp(dynamics, endpoints, grid, initial, tol=1e-9, max_nodes=10000)
    assert solution.success, solution.message
    np.testing.assert_allclose(solution.sol(0)[0], crossing_transform(threshold, rate), rtol=3e-9)


def main():
    rng = np.random.default_rng(122016)
    for index in range(64):
        threshold = None if index % 2 == 0 else rng.uniform(-6, 6)
        check_history(rng, threshold)

    threshold = log(99)
    for trial_threshold in (0.8, threshold, 7.0):
        for rate in (0.0, 0.03125, 0.09375, 0.125, 0.4):
            for branch in (-1, 1):
                check_crossing_transform(trial_threshold, rate, branch)

    eta_80 = crossing_transform(threshold, 0.03125)
    eta_50 = crossing_transform(threshold, 0.125)
    recovered_clock = crossing_transform(threshold, 0.09375)
    fidelity = (1 + np.array([eta_80, eta_50, recovered_clock])) / 2
    np.testing.assert_allclose(fidelity, [0.8828384489, 0.6947026184, 0.7399771954], atol=1e-10)
    print(f"Filter pass rate: {2 / (1 + exp(threshold)):.2%}")
    print("Mean fidelity at 80% and 50% efficiency, then after recovering the clock's lost port:")
    print(", ".join(f"{value:.8f}" for value in fidelity))
    print(f"Threshold event fraction that matches the earlier clock on average: {1 - eta_50 / eta_80:.8f}")
    print("Checked 64 record instruments and 30 first-exit boundary-value problems.")


if __name__ == "__main__":
    main()
