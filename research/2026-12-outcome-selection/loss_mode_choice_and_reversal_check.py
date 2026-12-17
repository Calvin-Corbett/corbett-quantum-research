"""Check exact labels and the protected echo for the emitted loss mode."""

from math import exp, expm1, sqrt

import numpy as np
from scipy.linalg import expm


def supports(distance, size=42):
    annihilation = np.diag(np.sqrt(np.arange(1, size)), 1)
    generator = annihilation.T - annihilation
    minus = expm(-distance / 2 * generator)[:, :2]
    plus = expm(distance / 2 * generator)[:, :2]
    return minus, plus


def one_sided_bound(loss, square):
    return -expm1(-square) - exp(-square) * ((1 - 2 * loss) * square + loss * square**2)


def check_receiver(loss):
    # The prepared force displacement difference is one oscillator unit.
    distance = sqrt(loss)
    minus, plus = supports(distance)
    overlap = minus.T @ plus
    expected = exp(-loss / 2) * np.array([[1, -distance], [distance, 1 - loss]])
    np.testing.assert_allclose(overlap, expected, atol=1e-13)
    minor, singular, major_transpose = np.linalg.svd(overlap)
    right_minus = minus @ minor
    right_plus = plus @ major_transpose.T
    np.testing.assert_allclose(right_minus.T @ right_plus, np.diag(singular), atol=1e-14)

    under_minus = (right_plus - right_minus * singular) / np.sqrt(1 - singular**2)
    under_plus = (right_minus - right_plus * singular) / np.sqrt(1 - singular**2)
    projector_plus = under_minus @ under_minus.T
    projector_minus = under_plus @ under_plus.T
    np.testing.assert_allclose(np.linalg.norm(projector_plus + projector_minus, 2), 1 + singular[0])

    occupations = np.array([1 - loss, loss])
    true_state = (plus * occupations) @ plus.T
    wrong_state = (minus * occupations) @ minus.T
    feasible = projector_plus / (1 + singular[0])
    np.testing.assert_allclose(np.trace(feasible @ wrong_state), 0, atol=3e-14)
    ceiling = one_sided_bound(loss, loss)
    np.testing.assert_allclose(np.trace(projector_plus @ true_state), ceiling, atol=2e-13)
    np.testing.assert_allclose(np.trace(feasible @ true_state), ceiling / (1 + singular[0]), atol=2e-13)

    if loss == 0.5:
        optimum_plus = (under_minus / (1 + singular)) @ under_minus.T
        optimum_minus = (under_plus / (1 + singular)) @ under_plus.T
        assert np.linalg.eigvalsh(np.eye(42) - optimum_plus - optimum_minus).min() >= -4e-13
        np.testing.assert_allclose(np.trace(optimum_plus @ wrong_state), 0, atol=2e-14)
        np.testing.assert_allclose(np.trace(optimum_minus @ true_state), 0, atol=2e-14)
        optimum = 1 - exp(-loss / 2) * sqrt(1 + loss**2 / 4)
        np.testing.assert_allclose(np.trace(optimum_plus @ true_state), optimum, atol=3e-14)
        np.testing.assert_allclose(np.trace(optimum_minus @ wrong_state), optimum, atol=3e-14)
        return optimum


def main():
    for loss in (0.02, 0.2, 0.35, 0.8):
        check_receiver(loss)
    optimum = check_receiver(0.5)
    small = 0.0001
    np.testing.assert_allclose(one_sided_bound(small, small) / small**2, 2.5, rtol=1.6e-4)

    fidelity = 1 - optimum / 2
    np.testing.assert_allclose([optimum, fidelity], [0.1972305275207, 0.9013847362396], atol=1e-13)
    print(f"Optimal exact bath labels at 50% transmission: {optimum:.8%}")
    print(f"Bell fidelity ceiling if that fraction selected at emission: {fidelity:.8%}")
    print("Checked five loss settings, conclusive projector supports and the small-loss scaling.")


if __name__ == "__main__":
    main()
