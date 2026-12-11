"""Check the transient, balancing, and readout of a shared mechanical pointer."""

from itertools import product

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
from scipy.special import factorial, ndtr
from scipy.stats import norm


RNG = np.random.default_rng(312)


def error(exposure, r):
    amplitude = np.sqrt(exposure)
    return (ndtr(-(1 + r) * amplitude) + ndtr(-(1 - r) * amplitude)) / 2


def verify():
    checks = 0
    settings = list(product((-1, 1), repeat=2))
    for _ in range(15):
        k, friction = RNG.uniform(0.3, 4, size=2)
        kappa = RNG.uniform(0.05, 0.92) * k
        eta = RNG.uniform(0.01, 0.9)
        r0, r1 = (k - kappa) / friction, (k + kappa) / friction
        integral = quad(lambda t: (np.exp(-r0 * t) - np.exp(-r1 * t))**2,
                        0, np.inf)[0]
        expected = friction * kappa**2 / (k * (k**2 - kappa**2))
        assert np.isclose(integral * eta**2, expected * eta**2)
        checks += 1
        imbalance = RNG.uniform(-0.1, 0.1) * kappa
        alpha = RNG.uniform(-0.15, 0.15)
        for s1, s2 in settings:
            x = RNG.uniform(-1, 1)
            left, right = k + imbalance + kappa * s2, k - imbalance - kappa * s2
            value = (left * (x - alpha * s1)**2 + right * (x + alpha * s1)**2) / 2
            expected = k * (x*x + alpha*alpha) - 2 * alpha * x * s1 * (imbalance + kappa*s2)
            assert np.isclose(value, expected)
            assert min(left, right) > 0
            checks += 1

    for k, mass, force in ((0.9, 0.5, 1), (1.2, 1, 0.2), (9, 3.7, 0.05)):
        omega = np.sqrt(2 * k / mass)
        deadline = 2 * np.pi / omega
        equilibrium = force / (2 * k)
        for parity in (-1, 1):
            def drift(_, state):
                x, velocity = state
                return [velocity, (parity * force - 2 * k * x) / mass]

            trajectory = solve_ivp(drift, (0, deadline), (0, 0), rtol=1e-10, atol=1e-12,
                                   dense_output=True)
            assert trajectory.success
            assert np.allclose(trajectory.y[:, -1], 0, rtol=0, atol=1e-9)
            integrated = quad(lambda t: trajectory.sol(t)[0]**2, 0, deadline)[0]
            assert np.isclose(integrated, 1.5 * equilibrium**2 * deadline)
            checks += 2

    for r in (-0.8, -0.1, 0.0, 0.2, 0.9):
        for exposure in (0.04, 0.4, 2, 12):
            scale = np.sqrt(exposure)

            def pdf(y, q):
                return (norm.pdf(y - scale * (q + r)) + norm.pdf(y - scale * (q - r))) / 2

            direct = quad(lambda y: min(pdf(y, -1), pdf(y, 1)) / 2, -np.inf, np.inf)[0]
            assert np.isclose(error(exposure, r), direct)
            affinity = quad(lambda y: np.sqrt(norm.pdf(y - scale * (1 - r)) *
                                              norm.pdf(y - scale * (1 + r))),
                            -np.inf, np.inf)[0]
            assert np.isclose(affinity, np.exp(-exposure * r**2 / 2))
            checks += 2

    # Coherent record readout. One displaced arm is vacuum for either
    # input, so conditional counts cannot identify the wrong parity.
    counts = np.arange(50)
    for amplitude in (0.01, 0.17, 0.58, 1, 1.6):
        vacuum = np.zeros_like(counts, dtype=complex)
        vacuum[0] = 1
        bright = (np.exp(-amplitude**2) * (np.sqrt(2) * amplitude)**counts
                  / np.sqrt(factorial(counts)))
        positive = np.outer(bright, vacuum)
        negative = np.outer(vacuum, bright * (-1.0)**counts)
        assert np.isclose(np.vdot(positive, negative), np.exp(-2 * amplitude**2))
        assert np.isclose(np.sum(np.abs(positive[1:, :])**2),
                          -np.expm1(-2 * amplitude**2))
        assert np.all(negative[1:, :] == 0)
        checks += 3

    visibility, target = 0.99, 0.01
    allowed = -2 * np.log(visibility)
    threshold = brentq(lambda r: error(allowed / r**2, r) - target, 0.001, 0.999)
    assert error(allowed / 0.06**2, 0.06) < target
    assert error(allowed / 0.062**2, 0.062) > target
    checks += 2
    print(f"With V >= 0.99 and error <= 1%, |imbalance/stiffness_modulation| "
          f"must be <= {threshold:.7f}.")
    print(f"{checks} cases passed (transient leakage, static and dynamic balance, "
          "and record discrimination).")


if __name__ == "__main__":
    verify()
