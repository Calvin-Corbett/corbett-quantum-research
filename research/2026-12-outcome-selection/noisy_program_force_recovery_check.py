"""Check accepted fidelity and the flag ceiling for an imbalanced program."""

from math import sqrt

import cvxpy as cp
import numpy as np
from scipy.optimize import linprog

from hidden_setting_force_click_check import BELL, IDENTITY, flag_state, launch, recover
from parallel_force_clicks_check import flag_table


def retained_weights(populations, q):
    smaller_path = np.argmin(populations)
    small = min(q / 2, populations[smaller_path])
    weights = np.full(2, q - small)
    weights[smaller_path] = small
    return weights


def fidelity_limit(eta, coherence, q):
    first, second = retained_weights((eta, 1 - eta), q)
    return 0.5 + coherence * sqrt(first * second) / q


def optimize_decoder(eta, coherence, q):
    """Optimize a trace-nonincreasing channel on the two-dimensional click code."""
    score = np.zeros((4, 4))
    score[0, 0], score[3, 3] = eta / 2, (1 - eta) / 2
    score[0, 3] = score[3, 0] = coherence * sqrt(eta * (1 - eta)) / 2
    accepted = np.diag([eta, eta, 1 - eta, 1 - eta])
    # The data are real, so conjugation averaging preserves the score and constraints.
    choi = cp.Variable((4, 4), symmetric=True)
    trace_output = cp.bmat([
        [choi[2 * a, 2 * b] + choi[2 * a + 1, 2 * b + 1] for b in (0, 1)] for a in (0, 1)
    ])
    problem = cp.Problem(cp.Maximize(cp.trace(choi @ score)), [
        choi >> 0, IDENTITY - trace_output >> 0, cp.trace(accepted @ choi) == q,
    ])
    score = problem.solve(solver='CLARABEL')
    assert problem.status == cp.OPTIMAL, problem.status
    return score / q


def check_decoders():
    rng = np.random.default_rng(668)
    cases = [tuple(row) for row in rng.uniform([0.02, 0.0, 0.04], [0.98, 1.0, 0.99], size=(40, 3))]
    cases += [(0, 0, 0.2), (0.5, 1, 1), (0.20, 0.90, 0.50)]
    for eta, coherence, q in cases:
        np.testing.assert_allclose(optimize_decoder(eta, coherence, q), fidelity_limit(eta, coherence, q), atol=5e-7)
    return len(cases)


def rebalance_program(state, eta):
    factor = np.kron(np.kron(IDENTITY, np.diag(np.sqrt(2 * np.array([eta, 1 - eta])))), np.eye(8))
    return factor @ state @ factor.T


def check_full_circuit():
    rng = np.random.default_rng(622)
    cases = [(0.8, 0.8, 0.2, 0.9, 1.0, 0.5)]
    cases.extend(tuple(row) for row in rng.uniform(0.05, 0.95, size=(20, 6)))
    for overlap_a, overlap_b, eta, coherence, source_factor, q in cases:
        rates = (1 - np.array([overlap_a, overlap_b]) ** 2) / 2
        for prior in (0.0, 0.5, 1.0):
            balanced = launch(overlap_a, overlap_b, coherence, prior, source_factor)
            raw_flags = np.zeros(4)
            decoded = np.zeros((2, 4, 4))
            for masked_eta in (eta, 1 - eta):
                state = rebalance_program(balanced, masked_eta)
                states = [flag_state(state, a, b) for a, b in ((0, 0), (0, 1), (1, 0), (1, 1))]
                raw_flags += np.array([np.trace(flag) for flag in states]) / 2
                for site, selection in ((0, 2), (1, 1)):
                    populations = np.array([masked_eta, 1 - masked_eta])
                    if site == 1:
                        populations = populations[::-1]
                    scaled = np.sqrt(retained_weights(populations, q) / populations)
                    accepted_filter = np.kron(IDENTITY, np.diag(scaled))
                    decoded[site] += accepted_filter @ recover(states[selection], site) @ accepted_filter.T / 2

            np.testing.assert_allclose(raw_flags, [1 - rates.sum(), rates[1], rates[0], 0], atol=1e-13)
            for site in (0, 1):
                np.testing.assert_allclose(np.trace(decoded[site]), q * rates[site], atol=1e-13)
                np.testing.assert_allclose(np.diag(decoded[site]), q * rates[site] * np.array([prior, 0, 0, 1 - prior]), atol=1e-13)
                if prior == 0.5:
                    recovered = BELL @ decoded[site] @ BELL / (q * rates[site])
                    np.testing.assert_allclose(recovered, fidelity_limit(eta, coherence * source_factor, q), atol=1e-13)
    return len(cases)


def check_yield():
    rng = np.random.default_rng(774)
    for _ in range(32):
        s = rng.uniform(0.04, 0.99)
        maximum = 1 - s ** 2
        table = flag_table((maximum, maximum))
        allowed_doubles = rng.uniform(0, maximum ** 2)
        result = linprog(-(1 - table[0]), A_ub=table[3:4], b_ub=[allowed_doubles], A_eq=[[1] * 4], b_eq=[1])
        assert result.success
        np.testing.assert_allclose(-result.fun, maximum + (1 - maximum) * allowed_doubles / maximum, atol=1e-10)


if __name__ == '__main__':
    decoders = check_decoders()
    circuits = check_full_circuit()
    check_yield()
    ceiling = fidelity_limit(0.20, 0.90, 0.50)
    share = 1 - (0.90 - 0.5) / (ceiling - 0.5)
    print(f'raw exclusive yield=0.36; calibrated accepted fidelity ceiling={ceiling:.9f}; objective share limit={share:.9f}')
    print(f'Checked {decoders} optimal decoders, {circuits} full program settings and 32 coincidence budgets.')
