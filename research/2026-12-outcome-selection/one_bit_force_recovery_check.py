"""Check the one-bit force recovery frontier using full accepted Choi maps."""

from math import cos, pi, sqrt

import cvxpy as cp
import numpy as np


IDENTITY = np.eye(2)
HADAMARD = np.array([[1, 1], [1, -1]]) / sqrt(2)
BELL = np.array([1, 0, 0, 1]) / sqrt(2)
BELL_DENSITY = np.outer(BELL, BELL)


def schmidt_filter(overlap, accept):
    small = (1 - overlap) / 2
    retained_small = min(small, accept / 2)
    retained_large = accept - retained_small
    return np.array([retained_large, retained_small])


def fidelity(overlap, accept, coherence):
    large, small = schmidt_filter(overlap, accept)
    return (1 + coherence) / 2 * (0.5 + sqrt(large * small) / accept)


def solve_choi(overlap, accept, coherence):
    """Optimize without imposing the analytic solution's diagonal Kraus operators."""
    large, small = (1 + overlap) / 2, (1 - overlap) / 2
    a, b = sqrt(large), sqrt(small)
    p = (1 + coherence) / 2
    even = np.array([a, 0, 0, b])
    odd = np.array([0, a, b, 0])
    bell_score = (p * np.outer(even, even) + (1 - p) * np.outer(odd, odd)) / 2
    success = np.diag([large, large, small, small])
    # All data are real, so averaging a feasible Choi matrix with its conjugate is lossless.
    choi = cp.Variable((4, 4), symmetric=True)
    trace_output = cp.vstack([
        cp.hstack([choi[2 * i, 2 * j] + choi[2 * i + 1, 2 * j + 1] for j in range(2)])
        for i in range(2)
    ])
    problem = cp.Problem(
        cp.Maximize(cp.trace(bell_score @ choi)),
        [choi >> 0, IDENTITY - trace_output >> 0, cp.trace(success @ choi) == accept],
    )
    value = problem.solve(solver='CLARABEL')
    assert problem.status == cp.OPTIMAL, problem.status
    return value / accept


def check_channels():
    rng = np.random.default_rng(519)
    parameters = [tuple(row) for row in rng.uniform([0, 0.04, 0], [0.98, 0.99, 1], size=(40, 3))]
    parameters.extend(((0.0, 0.9, 1), (1.0, 0.3, 1), (0.72, 0.32, 0), (0.4, 1.0, 0.71)))
    for overlap, accept, coherence in parameters:
        expected = fidelity(overlap, accept, coherence)
        calculated = solve_choi(overlap, accept, coherence)
        np.testing.assert_allclose(calculated, expected, atol=4e-7)
    return len(parameters)


def correct_with_bit(overlap, accept, bit_error, which_path_factor):
    """Propagate the complementary outcome and noisy classical bit explicitly."""
    strengths = np.array([(1 + overlap) / 2, (1 - overlap) / 2])
    probe = sqrt(2) * np.diag(np.sqrt(strengths)) @ HADAMARD
    filter_weights = schmidt_filter(overlap, accept)
    transmission = np.divide(filter_weights, strengths, out=np.zeros(2), where=strengths > 0)
    accepted_filter = np.diag(np.sqrt(transmission))
    prior_state = which_path_factor * BELL_DENSITY + (1 - which_path_factor) * np.diag(np.diag(BELL_DENSITY))
    output = np.zeros((4, 4))
    acceptance_effect = np.zeros((2, 2))
    for sent in (0, 1):
        uncorrected = probe @ np.diag([1, (-1) ** sent]) / sqrt(2)
        for bit_flip, probability in enumerate((1 - bit_error, bit_error)):
            received = sent ^ bit_flip
            correction = np.diag([1, (-1) ** received]) @ HADAMARD
            transfer = sqrt(probability) * correction @ accepted_filter @ uncorrected
            acceptance_effect += transfer.T @ transfer
            operation = np.kron(IDENTITY, transfer)
            output += operation @ prior_state @ operation.T
    np.testing.assert_allclose(acceptance_effect, accept * IDENTITY, atol=1e-13)
    return BELL @ output @ BELL / accept, np.diag(output)


def check_classical_bit():
    for overlap in (0, 0.22, 0.72, 1):
        for accept in (0.08, 0.3, 0.8):
            for bit_error, which_path_factor in ((0, 1), (0.03, 0.8), (0.5, 1), (0, 0)):
                recovered, diagonal = correct_with_bit(overlap, accept, bit_error, which_path_factor)
                prediction = fidelity(overlap, accept, (1 - 2 * bit_error) * which_path_factor)
                np.testing.assert_allclose(recovered, prediction, atol=1e-13)
                np.testing.assert_allclose(np.sum(diagonal), accept, atol=1e-13)
                if which_path_factor == 1:
                    # Objective path projection only changes input cross terms, not these calibration probabilities.
                    _, diag_projection = correct_with_bit(overlap, accept, bit_error, 0)
                    np.testing.assert_allclose(diagonal, diag_projection, atol=1e-13)


if __name__ == '__main__':
    solved = check_channels()
    check_classical_bit()
    overlap, accepted, loss_overlap, bit_error = cos(pi / 6), 0.30, 0.92, 0.02
    classical, _ = correct_with_bit(overlap, accepted, bit_error, 0)
    coherent, _ = correct_with_bit(overlap, accepted, bit_error, loss_overlap)
    early_ceiling = 1 - (2 * 0.83 / fidelity(overlap, accepted, 1) - 1) / (loss_overlap * (1 - 2 * bit_error))
    print(f'no-early-choice fidelity={coherent:.9f}; compulsory-early-choice fidelity={classical:.9f}')
    print(f'early-choice ceiling for 0.83 fidelity={early_ceiling:.9f}')
    print(f'Checked {solved} optimized Choi channels and 48 explicit classical-bit arms.')
