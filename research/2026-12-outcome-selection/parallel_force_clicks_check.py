"""Verify spacelike flag bounds and protected recovery after two successes."""

from itertools import product
from math import sqrt

import numpy as np
from scipy.optimize import linprog


FLAGS = tuple(product((0, 1), repeat=2))
IDENTITY = np.eye(2)
HADAMARD = np.array([[1, 1], [1, -1]]) / sqrt(2)
BELL = np.array([1, 0, 0, 1]) / sqrt(2)


def product_flags(state, effects):
    measurements = [[np.eye(effect.shape[0]) - effect, effect] for effect in effects]
    return np.array([
        np.vdot(state, np.kron(measurements[0][a], measurements[1][b]) @ state).real
        for a, b in FLAGS
    ])


def flag_table(capacity):
    """Each column gives the success distribution for one armed subset."""
    table = np.zeros((4, 4))
    for column, armed in enumerate(FLAGS):
        yes = [probability * allowed for probability, allowed in zip(capacity, armed)]
        for row, (a, b) in enumerate(FLAGS):
            table[row, column] = (yes[0] if a else 1 - yes[0]) * (yes[1] if b else 1 - yes[1])
    return table


def check_entangled_programs():
    rng = np.random.default_rng(713)
    cases = 64
    for _ in range(cases):
        dimensions = (2, 3)
        amplitudes = rng.normal(size=6) + 1j * rng.normal(size=6)
        amplitudes /= np.linalg.norm(amplitudes)
        armed_effects = []
        for dimension in dimensions:
            basis, _ = np.linalg.qr(rng.normal(size=(dimension, dimension)) + 1j * rng.normal(size=(dimension, dimension)))
            strengths = rng.uniform(0, 1, dimension)
            armed_effects.append((basis * strengths) @ basis.conj().T)
        capacity = rng.uniform(0.05, 0.95, 2)
        observed = product_flags(amplitudes, [c * e for c, e in zip(capacity, armed_effects)])
        armed_outcomes = product_flags(amplitudes, armed_effects)
        np.testing.assert_allclose(observed, flag_table(capacity) @ armed_outcomes, atol=1e-13)
        np.testing.assert_allclose(observed.sum(), 1, atol=1e-13)
        p_a, p_b, both = observed[2] + observed[3], observed[1] + observed[3], observed[3]
        c_a, c_b = capacity
        assert max(0, c_b * p_a + c_a * p_b - c_a * c_b) <= both + 1e-13
        assert both <= min(c_b * p_a, c_a * p_b) + 1e-13
    return cases


def check_yield():
    rng = np.random.default_rng(730)
    cases = 48
    for _ in range(cases):
        capacity = rng.uniform(0.03, 0.97, 2)
        table = flag_table(capacity)
        full_collision = np.prod(capacity)
        collision = rng.uniform(0, 1.2) * full_collision
        either = 1 - table[0]
        result = linprog(-either, A_ub=table[3:4], b_ub=[collision], A_eq=[[1] * 4], b_eq=[1])
        assert result.success
        best = max(capacity)
        expected = best + (1 - best) * min(collision, full_collision) / best
        np.testing.assert_allclose(-result.fun, expected, atol=1e-10)
    return cases


def local_mark(overlap, path):
    return np.array([sqrt((1 + overlap) / 2), (-1) ** path * sqrt((1 - overlap) / 2)])


def local_filter(overlap):
    return HADAMARD @ np.diag([sqrt((1 - overlap) / (1 + overlap)), 1])


def check_relaxed_overlap():
    for source_overlap in (0.0, 0.15, 0.67, 0.96, 1.0):
        for output_limit in (0, 0.18, 0.74):
            success = min(1, (1 - source_overlap) / (1 - output_limit))
            retained_overlap = min(output_limit, source_overlap)
            on_path = [
                np.r_[sqrt(success) * local_mark(retained_overlap, path), sqrt(1 - success)]
                for path in (0, 1)
            ]
            np.testing.assert_allclose(on_path[0] @ on_path[1], source_overlap, atol=1e-13)
            np.testing.assert_allclose([vector @ vector for vector in on_path], 1, atol=1e-13)


def recovered_output(state, chosen, deliver_bit):
    if chosen == 1:
        state = state.reshape(2, 2, 2, 2, 2, 2).transpose(0, 2, 1, 3, 5, 4).reshape(8, 8)
    restored = np.zeros((4, 4))
    for outcome in (0, 1):
        erase = np.kron(np.eye(4), HADAMARD[outcome])
        sign = (-1) ** outcome if deliver_bit else 1
        correct = np.kron(IDENTITY, np.diag([1, sign]))
        action = correct @ erase
        restored += action @ state @ action.T
    return restored


def check_double_flag():
    s_a, s_b = 0.60, 0.80
    first = np.kron([1, 0], np.kron(local_mark(s_a, 0), local_mark(s_b, 0)))
    second = np.kron([0, 1], np.kron(local_mark(s_a, 1), local_mark(s_b, 1)))
    amplitudes = np.kron(IDENTITY, np.kron(local_filter(s_a), local_filter(s_b))) @ (first + second) / sqrt(2)
    coherent = np.outer(amplitudes, amplitudes)
    projected = np.diag(np.diag(coherent))
    both = (1 - s_a) * (1 - s_b)
    np.testing.assert_allclose(np.trace(coherent), both)
    np.testing.assert_allclose(np.trace(projected), both)
    for chosen in (0, 1):
        outcomes = []
        for state, bit in ((coherent, True), (coherent, False), (projected, True)):
            recovered = recovered_output(state, chosen, bit)
            outcomes.append(BELL @ recovered @ BELL / both)
            np.testing.assert_allclose(np.trace(recovered), both, atol=1e-13)
        np.testing.assert_allclose(outcomes, [1, 0.5, 0.5], atol=1e-13)
    print(f'both flags={both:.6f}; any flag={1 - s_a * s_b:.6f}; exclusive early ceiling={max(1 - s_a, 1 - s_b):.6f}')
    print('double-flag Bell overlaps with full help, a withheld bit, and objective projection: 1, 0.5, 0.5')


if __name__ == '__main__':
    programs = check_entangled_programs()
    yields = check_yield()
    check_relaxed_overlap()
    check_double_flag()
    print(f'Checked {programs} entangled programs and {yields} independent coincidence-yield optima.')
