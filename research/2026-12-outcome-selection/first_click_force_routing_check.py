"""Check first-click routing, the subset budgets and the sharp-choice control."""

from itertools import combinations, product
from math import prod, sqrt

import numpy as np
from scipy.optimize import linprog


IDENTITY = np.eye(2)
HADAMARD = np.array([[1, 1], [1, -1]]) / sqrt(2)
BELL = np.array([1, 0, 0, 1]) / sqrt(2)
BELL_STATE = np.outer(BELL, BELL)


def tensor(factors):
    result = np.array([1.0])
    for factor in factors:
        result = np.kron(result, factor)
    return result


def routing_weights(overlaps, order):
    p = np.zeros(len(overlaps))
    survival = 1.0
    for site in order:
        p[site] = survival * (1 - overlaps[site])
        survival *= overlaps[site]
    return p


def check_region():
    rng = np.random.default_rng(271)
    checks = 64
    for _ in range(checks):
        overlaps = rng.uniform(0.02, 0.98, rng.integers(2, 7))
        weights = rng.uniform(-0.3, 1, len(overlaps))
        subsets = [g for size in range(1, len(overlaps) + 1) for g in combinations(range(len(overlaps)), size)]
        caps = np.array([1 - prod(overlaps[site] for site in group) for group in subsets])
        constraints = np.array([[site in group for site in range(len(overlaps))] for group in subsets], dtype=float)
        optimum = linprog(-weights, A_ub=constraints, b_ub=caps)
        assert optimum.success
        positive_order = [site for site in np.argsort(-weights) if weights[site] > 0]
        realized = routing_weights(overlaps, positive_order)
        assert np.all(constraints @ realized <= caps + 1e-13)
        np.testing.assert_allclose(weights @ realized, -optimum.fun, atol=1e-9)
    return checks


def local_filters(overlap):
    first = sqrt((1 - overlap) / (1 + overlap))
    success = HADAMARD @ np.diag([first, 1])
    failure = np.array([sqrt(1 - first ** 2), 0])
    np.testing.assert_allclose(success.T @ success + np.outer(failure, failure), IDENTITY, atol=1e-13)
    return success, failure


def write(overlaps):
    columns = []
    for label in (0, 1):
        columns.append(tensor(np.array([sqrt((1 + s) / 2), (-1) ** label * sqrt((1 - s) / 2)]) for s in overlaps))
    return np.stack(columns, axis=1)


def accepted_operations(code, filters, winner, earlier, helpers):
    for bits in product((0, 1), repeat=len(helpers)):
        outcomes = dict(zip(helpers, bits))
        local_operations = []
        for site, (success, failure) in enumerate(filters):
            if site == winner:
                local_operations.append(success)
            elif site in earlier:
                local_operations.append(failure)
            else:
                local_operations.append(IDENTITY[outcomes[site]])
        accepted_write = tensor(local_operations) @ code
        for source_bit in (0, 1):
            sign = np.diag([1, (-1) ** source_bit])
            correction = np.diag([1, (-1) ** (source_bit + sum(bits))])
            yield correction @ accepted_write @ sign / sqrt(2)


def check_protocol(overlaps, order):
    site_probabilities = routing_weights(overlaps, order)
    code = write(overlaps)
    filters = [local_filters(s) for s in overlaps]
    for index, winner in enumerate(order):
        earlier = set(order[:index])
        helpers = sorted(set(range(len(overlaps))) - earlier - {winner})
        accept_effect = np.zeros((2, 2))
        coherent, projected = np.zeros((4, 4)), np.zeros((4, 4))
        mark_rates = np.zeros(2)
        for operator in accepted_operations(code, filters, winner, earlier, helpers):
            accept_effect += operator.T @ operator
            joint = np.kron(IDENTITY, operator) @ BELL_STATE @ np.kron(IDENTITY, operator.T)
            coherent += joint
            for sign in (0, 1):
                selector = np.kron(IDENTITY, np.diag(IDENTITY[sign]))
                marked = selector @ joint @ selector
                mark_rates[sign] += np.trace(marked)
                projected += marked
        p = site_probabilities[winner]
        np.testing.assert_allclose(accept_effect, p * IDENTITY, atol=1e-13)
        np.testing.assert_allclose(coherent, p * BELL_STATE, atol=1e-13)
        np.testing.assert_allclose(mark_rates, [p / 2, p / 2], atol=1e-13)
        np.testing.assert_allclose(np.diag(projected), np.diag(coherent), atol=1e-13)
        np.testing.assert_allclose(BELL @ projected @ BELL, p / 2, atol=1e-13)
        # Mix an objective projection with independently calibrated ordinary phase loss.
        early_fraction, overlap = 0.3, 0.8
        remaining = (1 - early_fraction) * overlap
        with_loss = remaining * coherent + (1 - remaining) * projected
        np.testing.assert_allclose(np.trace(with_loss), p, atol=1e-13)
        np.testing.assert_allclose(BELL @ with_loss @ BELL, p * (1 + remaining) / 2, atol=1e-13)
    return site_probabilities


if __name__ == '__main__':
    optimized = check_region()
    rng = np.random.default_rng(771)
    for _ in range(32):
        overlaps = rng.uniform(0, 1, 4)
        order = rng.permutation(4)[:rng.integers(1, 5)]
        check_protocol(overlaps, order)
    overlaps = (0.8, 0.6, 0.5)
    rates = check_protocol(overlaps, (0, 1, 2))
    np.testing.assert_allclose(rates, [0.20, 0.32, 0.24], atol=1e-13)
    check_protocol((1.0, 0.0, 0.8), (0, 1, 2))
    print(f'worked receiver probabilities={rates}; total={rates.sum():.2f}')
    print('same first-click reports give Bell fidelity 1 under coherent routing and 0.5 after a sharp path choice')
    print(f'Checked {optimized} receiver allocation linear programs and 34 full routing schedules.')
