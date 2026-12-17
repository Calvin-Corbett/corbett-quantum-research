"""Check the calibrated ordinary reversal and its hidden-tag ambiguity."""

from math import pi, sqrt

import numpy as np
from numpy.testing import assert_allclose

from tidal_emission_symmetry_echo_check import predicted_port_probability


def normalized(array):
    return array / np.linalg.norm(array)


def positive_square_root(matrix):
    eigenvalues, eigenvectors = np.linalg.eigh(matrix)
    return (eigenvectors * np.sqrt(np.maximum(eigenvalues, 0))) @ eigenvectors.conj().T


def reduced_output(amplitudes):
    return amplitudes.T @ amplitudes.conj()


def root_fidelity(first, second):
    return np.linalg.svd(
        positive_square_root(first) @ positive_square_root(second), compute_uv=False
    ).sum()


def swap_expectation(first, second):
    dim = first.shape[0]
    reshaped = np.kron(first, second).reshape((dim, dim, dim, dim))
    return np.einsum("ijji->", reshaped).real


def check_conditioned_reversal():
    rng = np.random.default_rng(61873)
    # Unequal count probabilities in the two held paths.
    histories = ((0.36, 0.75, 0.40), (0.64, 0.25, 0.0))
    total_fidelity = 0.0
    prediction = 0.5
    for p_plus, p_minus, alpha in histories:
        plus, minus = [normalized(rng.normal(size=(3, 4)) + 1j * rng.normal(size=(3, 4)))
                       for _ in range(2)]
        first, second = reduced_output(plus), reduced_output(minus)
        overlap = root_fidelity(first, second)
        visibility = swap_expectation(first, second)
        assert_allclose(visibility, np.trace(first @ second).real, atol=1e-13)
        assert overlap >= sqrt(visibility) - 1e-12
        cross_block = plus @ minus.conj().T
        left, singular, right = np.linalg.svd(cross_block)
        eraser = right.conj().T @ left.conj().T
        assert_allclose(overlap, singular.sum(), atol=2e-8)
        assert_allclose(np.trace(eraser @ cross_block), singular.sum(), atol=1e-13)

        # Source and reference span the correlated states |00> and |11>.
        written = np.stack((sqrt(p_plus) * (eraser @ plus), sqrt(p_minus) * minus)) / sqrt(2)
        reduced = written.reshape((2, -1)) @ written.reshape((2, -1)).conj().T
        reduced *= np.array([[1, 1 - alpha], [1 - alpha, 1]])
        bell = np.ones(2) / sqrt(2)
        total_fidelity += np.real(bell @ reduced @ bell)
        prediction += sqrt(p_plus * p_minus) * (1 - alpha) * overlap / 2
    assert_allclose(total_fidelity, prediction, atol=2e-8)
    print(f"unequal-rate source and reference fidelity: {total_fidelity:.9f}")


def check_exact_imitation():
    rng = np.random.default_rng(8173)
    # An arbitrary pure state including a passive reference and accessible outputs.
    input_vector = normalized(rng.normal(size=(2, 9)) + 1j * rng.normal(size=(2, 9)))
    for alpha in (0.0, 0.17, 0.6, 1.0):
        coherence = 1 - alpha
        hidden = np.array([[1, 0], [coherence, sqrt(1 - coherence**2)]])
        joint = np.einsum("sj,sk->sjk", input_vector, hidden)
        visibility_after_trace = joint.reshape((18, 2)) @ joint.reshape((18, 2)).conj().T
        projected = np.outer(input_vector.flatten(), input_vector.flatten().conj())
        factor = np.kron([[1, coherence], [coherence, 1]], np.ones((9, 9)))
        assert_allclose(visibility_after_trace, projected * factor, atol=1e-14)
    print("Hidden tag reproduces the projected instrument for all accessible blocks.")


def check_collection_lower_bound():
    for eta_plus, eta_minus, visibility in ((0.95, 0.95, 0.96), (0.82, 0.9, 0.7),
                                             (0.3, 0.5, 1.0), (1.0, 1.0, 0.8)):
        collected = sqrt(eta_plus * eta_minus * visibility)
        missed = sqrt((1 - eta_plus) * (1 - eta_minus))
        lower_bound = max(0, collected - missed)
        # Choose an ordinary missed mode attaining the worst possible overlap.
        opposite = min(1, collected / missed) if missed else 0
        plus = np.array([sqrt(eta_plus), 0, sqrt(1 - eta_plus), 0])
        minus = np.array([
            sqrt(eta_minus * visibility), sqrt(eta_minus * (1 - visibility)),
            -sqrt(1 - eta_minus) * opposite,
            sqrt((1 - eta_minus) * (1 - opposite**2)),
        ])
        assert_allclose(np.linalg.norm(plus), 1)
        assert_allclose(np.linalg.norm(minus), 1)
        assert_allclose(np.linalg.norm(plus[:2])**2, eta_plus)
        assert_allclose(np.linalg.norm(minus[:2])**2, eta_minus)
        left = normalized(plus[:2])
        right = normalized(minus[:2])
        assert_allclose(swap_expectation(np.outer(left, left), np.outer(right, right)), visibility)
        assert_allclose(abs(np.vdot(plus, minus)), lower_bound, atol=1e-14)
        print(f"eta+={eta_plus:g}, eta-={eta_minus:g}, visibility={visibility:g}: "
              f"sharp overlap lower bound={lower_bound:.9f}")


def report_first_emission_example():
    q = predicted_port_probability(pi / 4, 1.0, 4.0, 0.0, "a")
    lower_bound = 0.95 * sqrt(0.96) - 0.05
    ordinary_lower = 1 - q * (1 - lower_bound) / 2
    projected_upper = 1 - q / 2
    assert ordinary_lower > 0.96
    assert projected_upper < 0.74
    assert_allclose(ordinary_lower - projected_upper, q * lower_bound / 2)
    print(f"all-trial fidelity lower bound from ordinary loss: {ordinary_lower:.9f}")
    print(f"all-trial fidelity ceiling if every emission projects: {projected_upper:.9f}")


if __name__ == "__main__":
    check_conditioned_reversal()
    check_exact_imitation()
    check_collection_lower_bound()
    report_first_emission_example()
    print("All first-emission leakage calibration checks passed.")
