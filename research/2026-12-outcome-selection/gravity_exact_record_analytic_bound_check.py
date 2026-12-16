"""Check finite-record bounds and the held Gaussian channel representation."""

from math import comb, erf, exp, sqrt, pi

import numpy as np
from scipy.integrate import quad


def multiplier(spacing, hold):
    if spacing == 0:
        return 1.0
    return exp(-hold * (1 - sqrt(pi) * erf(spacing / 2) / spacing))


def gram_matrix(positions, hold):
    return np.array([[multiplier(x - y, hold) for y in positions] for x in positions])


def check_characteristic_function(rng):
    shots = 350_000
    for hold in (0.35, 1.0, 3.0):
        counts = rng.poisson(hold, shots)
        labels = np.repeat(np.arange(shots), counts)
        jumps = rng.uniform(size=labels.size) * rng.normal(size=labels.size) / sqrt(2)
        draws = np.bincount(labels, weights=jumps, minlength=shots)
        for spacing in (0.2, 1.3, 3.4):
            one_jump = quad(lambda u: exp(-(spacing * u / 2) ** 2), 0, 1)[0]
            expected = multiplier(spacing, hold)
            np.testing.assert_allclose(exp(hold * (one_jump - 1)), expected, atol=2e-15)
            sample = np.cos(spacing * draws)
            uncertainty = sample.std(ddof=1) / sqrt(shots)
            assert abs(sample.mean() - expected) <= 6 * uncertainty


def optimal_record(gram):
    # One explicit environmental representation with the required overlaps.
    states = np.linalg.cholesky(gram).T
    target, excluded = states[:, 0], states[:, 1:]
    basis, _ = np.linalg.qr(excluded, mode="reduced")
    residual = target - basis @ (basis.T @ target)
    click = residual / np.linalg.norm(residual)
    outcomes = click @ states
    np.testing.assert_allclose(outcomes[1:], 0, atol=3e-14)
    optimum = 1 - gram[0, 1:] @ np.linalg.solve(gram[1:, 1:], gram[1:, 0])
    np.testing.assert_allclose(outcomes[0] ** 2, optimum, rtol=5e-8, atol=1e-14)
    return optimum, states


def check_inexact_effects(states, rng):
    size = states.shape[0]
    for _ in range(64):
        k = rng.normal(size=(size, size)) + 1j * rng.normal(size=(size, size))
        contraction = rng.uniform(0.1, 1) * k / np.linalg.norm(k, 2)
        amplitudes = contraction @ states
        acceptance = np.linalg.norm(amplitudes, axis=0)
        coefficients = rng.normal(size=size - 1)
        residual = np.linalg.norm(states[:, 0] - states[:, 1:] @ coefficients)
        bound = residual + np.dot(abs(coefficients), acceptance[1:])
        assert acceptance[0] <= bound
        event_gram = amplitudes.conj().T @ amplitudes
        complement_gram = states.T @ states - event_gram
        assert np.linalg.eigvalsh(complement_gram).min() >= -3e-13


def main():
    rng = np.random.default_rng(202612161531)
    check_characteristic_function(rng)

    ceilings = []
    for excluded_count in (1, 2, 3):
        gram = gram_matrix(np.arange(excluded_count + 1) * 0.2, hold=1)
        optimum, states = optimal_record(gram)
        ceilings.append(optimum)

    n = 3
    stencil = np.array([(-1) ** j * comb(n, j) for j in range(n + 1)])
    exact_stencil = stencil @ gram @ stencil
    noisy_stencil = (sqrt(exact_stencil) + (2**n - 1) * sqrt(1e-8)) ** 2
    np.testing.assert_allclose(ceilings, [0.006624673648, 0.0003179121902, 0.00002269879706], rtol=2e-8)
    np.testing.assert_allclose(exact_stencil, 0.00004329011364, rtol=2e-8)
    np.testing.assert_allclose(noisy_stencil, 0.0000529917, rtol=5e-5)
    check_inexact_effects(states, rng)

    print("Exact mark ceilings with one, two and three excluded positions:")
    print(", ".join(f"{value:.8%}" for value in ceilings))
    print(f"Three-exclusion stencil with perfect and imperfect rejection: {exact_stencil:.8%}, {noisy_stencil:.8%}")
    print("Checked nine characteristic-function comparisons and 64 record effects.")


if __name__ == "__main__":
    main()
