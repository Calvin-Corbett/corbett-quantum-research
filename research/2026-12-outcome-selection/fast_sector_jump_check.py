"""Verify elimination of a fast level in a rank-one Bell jump model.

Run with NumPy and SciPy. Hamiltonians are in angular-frequency units (H/hbar).
"""

from math import sqrt

import numpy as np
from scipy.linalg import expm


def model(epsilon, scale, chirality=1):
    bright = np.array([epsilon, epsilon, 1.0])
    state = np.array([1, chirality * 1j, -epsilon * (1 + chirality * 1j)])
    state /= np.linalg.norm(state)
    return scale * np.outer(bright, bright) / epsilon**2, state


def jump_generator(operator, state):
    current = 2 * np.imag(state.conj()[:, None] * operator * state[None, :])
    rates = np.maximum(current.T, 0) / np.abs(state[:, None])**2
    return rates - np.diag(rates.sum(axis=1))


def marked_probability(operator, state, rate, time):
    generator = -1j * operator - np.diag([0, 0, rate / 2])
    surviving = expm(generator * time) @ state
    return 1 - np.vdot(surviving, surviving).real


def limiting_probability(strength, scale, time):
    decay = 2 * scale**2 * strength / (scale**2 + (strength / 2)**2)
    return -0.5 * np.expm1(-decay * time)


def readout_cost(operator, state, pointer_rows):
    # Partial trace of a controlled pointer write over the pointer space.
    gram = pointer_rows @ pointer_rows.conj().T
    reduced = np.outer(state, state.conj()) * gram
    return np.trace(operator @ reduced).real


def check_identities():
    rng = np.random.default_rng(20261212)
    record_a, record_b = np.eye(2, dtype=complex)
    optimal_pointer = np.vstack([record_a, record_b, (record_a + record_b) / sqrt(2)])
    for _ in range(500):
        epsilon, scale, time = rng.uniform([0.05, 0.2, 0.05], [0.9, 2.0, 2.0])
        operator, state = model(epsilon, scale)
        np.testing.assert_allclose(operator @ state, 0, atol=2e-13)
        coarse = operator[:2, :2] - np.outer(operator[:2, 2], operator[2, :2]) / operator[2, 2]
        np.testing.assert_allclose(coarse, 0, atol=2e-14)
        fast = scale / epsilon**2
        expected = [[-2 * scale, 0, 2 * scale], [2 * scale, -2 * scale, 0], [0, fast, -fast]]
        np.testing.assert_allclose(jump_generator(operator, state), expected, rtol=1e-13, atol=1e-13)
        np.testing.assert_allclose(np.abs(state)**2 @ jump_generator(operator, state), 0, atol=2e-13)

        omega = scale * (2 + epsilon**-2)
        read = abs(expm(-1j * operator * time)[1, 0])**2
        prediction = abs(np.expm1(-1j * omega * time) / (2 + epsilon**-2))**2
        np.testing.assert_allclose(read, prediction, rtol=0, atol=3e-14)

        candidate = rng.normal(size=2) + 1j * rng.normal(size=2)
        candidate /= np.linalg.norm(candidate)
        arbitrary_pointer = np.vstack([record_a, record_b, candidate])
        minimax = scale * (2 - sqrt(2)) / (1 + epsilon**2)
        costs = []
        for chirality in (1, -1):
            _, initial = model(epsilon, scale, chirality)
            costs.append(readout_cost(operator, initial, arbitrary_pointer))
            np.testing.assert_allclose(readout_cost(operator, initial, optimal_pointer), minimax, atol=2e-14)
            protected_x = (record_a + chirality * 1j * record_b) / (1 + chirality * 1j)
            calibrated = np.vstack([record_a, record_b, protected_x])
            np.testing.assert_allclose(readout_cost(operator, initial, calibrated), 0, atol=2e-14)
        assert max(costs) >= minimax - 1e-14


def main():
    check_identities()
    scale, time = 1, 0.5
    hidden_limit = -0.5 * np.expm1(-4 * scale * time)
    print(f"Last-visible switch limit after A: {hidden_limit:.8f}")
    for epsilon in (0.2, 0.1, 0.05, 0.02, 0.01):
        operator, state = model(epsilon, scale)
        passive = expm(time * jump_generator(operator, state))[0, 1]
        actual_read = abs(expm(-1j * operator * time)[1, 0])**2
        cap = 4 * epsilon**4 / (1 + 2 * epsilon**2)**2
        print(f"epsilon={epsilon:.2f}: hidden switch={passive:.8f}, "
              f"two-read switch={actual_read:.8g}, two-read cap={cap:.8g}")
        assert actual_read <= cap + 1e-12
    np.testing.assert_allclose(passive, hidden_limit, atol=6e-5, rtol=0)

    print("Auxiliary monitor, T=1/scale; s is rate times epsilon squared:")
    for strength in (0, 0.1, 0.5, 2, 8, 50):
        target = limiting_probability(strength, scale, 1 / scale)
        finite = []
        for epsilon in (0.15, 0.05, 0.01):
            operator, state = model(epsilon, scale)
            finite.append(marked_probability(operator, state, strength / epsilon**2, 1 / scale))
        print(f"s={strength:5.1f}: finite {np.array(finite)}, limit {target:.8f}")
        np.testing.assert_allclose(finite[-1], target, atol=4e-4, rtol=0)

    operator, state = model(0.01, scale)
    for fixed_rate in (1, 5):
        measured = marked_probability(operator, state, fixed_rate, 1 / scale)
        assert 0 <= measured < 6e-4
        print(f"Fixed auxiliary rate {fixed_rate}: mark probability {measured:.8g}")
    print("500 seeded current, Schur-complement, two-read and energy checks passed.")


if __name__ == "__main__":
    main()
