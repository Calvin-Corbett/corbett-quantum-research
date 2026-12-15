"""Check the causal threshold receiver and its projected detector alternative."""

import numpy as np
from scipy.integrate import quad
from scipy.linalg import solve_banded
from scipy.special import ndtr


def check_gaussian_memory():
    rng = np.random.default_rng(20261215)
    for _ in range(32):
        rho, sigma, amplitude = np.exp(rng.uniform(-2, 2, size=3))
        increments = rng.uniform(.001, .2, size=50)
        rotation = np.array([[1, np.sqrt(rho)], [np.sqrt(rho), -1]]) / np.sqrt(1 + rho)
        np.testing.assert_allclose(rotation @ rotation.T, np.eye(2), atol=1e-14)
        elapsed = 0.
        hidden_mean = 0.
        accumulated_overlap = 1.
        for increment in increments:
            means = rotation @ np.array([amplitude * np.sqrt(increment) / (2 * sigma), 0])
            elapsed_after = elapsed + increment
            mixer = np.sqrt([elapsed, increment]) / np.sqrt(elapsed_after)
            np.testing.assert_allclose(np.array([mixer[1], -mixer[0]]) @
                                       [hidden_mean, means[1]], 0, atol=1e-14)
            hidden_mean = mixer @ [hidden_mean, means[1]]
            accumulated_overlap *= np.exp(-means[1]**2 / 2)
            clock = amplitude**2 * elapsed_after / (2 * sigma**2 * (1 + rho))
            np.testing.assert_allclose(np.exp(-hidden_mean**2 / 2), np.exp(-rho * clock / 4),
                                       atol=1e-14)
            np.testing.assert_allclose(np.exp(-hidden_mean**2 / 2), accumulated_overlap,
                                       atol=1e-14)
            elapsed = elapsed_after
    print("Checked independent Gaussian split and single-mode accumulation in 32 schedules.")


def check_conclusive_effects():
    for overlap in (.01, .2, .35, .62, .83, .98):
        # Columns encode the two incoming hidden pointer states in an orthonormal basis.
        states = np.array([[1, overlap], [0, np.sqrt(1 - overlap**2)]])
        amplitude = np.sqrt(1 - overlap)
        failure = np.sqrt(overlap)
        target_states = np.array([[amplitude, 0], [0, amplitude], [failure, failure]])
        dilation = target_states @ np.linalg.inv(states)
        np.testing.assert_allclose(dilation.T @ dilation, np.eye(2), atol=1e-13)
        for prior in (.1, .25, .67, .9):
            weights = np.sqrt([prior, 1 - prior])
            state = states * weights
            after = dilation @ state
            np.testing.assert_allclose(after.T @ after, state.T @ state, atol=1e-13)
            np.testing.assert_allclose(np.sum(after[:2]**2, axis=1),
                                       np.array([prior, 1 - prior]) * (1 - overlap), atol=1e-13)
            np.testing.assert_allclose(after[[0, 1], [1, 0]], [0, 0], atol=1e-14)
            np.testing.assert_allclose(after[2, 0] * after[2, 1],
                                       (state.T @ state)[0, 1], atol=1e-13)
    print("Checked 24 exact-label instruments and their unchanged source marginals.")


def absorbing_spectrum(threshold):
    n = np.arange(180)
    k = np.pi * (n + .5) / threshold
    rates = k**2 + 1 / 4
    return rates, 2 * np.cosh(threshold / 2) / threshold * (-1.)**n * k / rates


def discounted_exit(threshold, discount):
    grid = np.linspace(-threshold, threshold, 4001)
    step = grid[1] - grid[0]
    left = 1 / step**2 - 1 / (2 * step)
    right = 1 / step**2 + 1 / (2 * step)
    bands = np.zeros((3, grid.size - 2))
    bands[0, 1:] = right
    bands[1] = -2 / step**2 - discount
    bands[2, :-1] = left
    boundary = np.zeros(grid.size - 2)
    boundary[0] = -left
    boundary[-1] = -right
    return solve_banded((1, 1), bands, boundary)[boundary.size // 2]


def check_threshold_and_echo():
    for confidence in (.9, .99):
        threshold = np.log(confidence / (1 - confidence))
        rates, weights = absorbing_spectrum(threshold)
        for rho in (.02, .25, 1, 3):
            discount = rho / 4
            laplace = np.cosh(threshold / 2) / np.cosh(threshold * np.sqrt(1 / 4 + discount))
            np.testing.assert_allclose(laplace, discounted_exit(threshold, discount),
                                       atol=2e-7, rtol=0)
            x = 3.8 / (1 + rho)
            flags = 1 - weights @ np.exp(-rates * x)
            cutoff = .02
            # The reflection bound controls the omitted short-time exit probability.
            assert 4 * ndtr(-(threshold - cutoff) / np.sqrt(2 * cutoff)) < 1e-20
            attempts = quad(lambda t: -np.expm1(-discount * t)
                            * ((rates * weights) @ np.exp(-rates * t)), cutoff, x,
                            epsabs=1e-12)[0]
            tail = (weights * rates / (rates + discount)) @ np.exp(-(rates + discount) * x)
            np.testing.assert_allclose(attempts, flags - laplace + tail, atol=1e-11)
            assert 0 < attempts <= flags * -np.expm1(-discount * x)
            if confidence == .99 and rho in (.02, 1):
                print(f"rho={rho}: flags {flags:.8f}, exact marks {attempts:.8f}, "
                      f"held-open yield {1 - laplace:.8f}, "
                      f"ready echo {(1 - attempts)**2:.8f} vs {(1 - flags)**2:.8f}")


if __name__ == "__main__":
    check_gaussian_memory()
    check_conclusive_effects()
    check_threshold_and_echo()
