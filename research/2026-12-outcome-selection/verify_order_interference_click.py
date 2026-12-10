"""Verify the accepted quantum-switch gate and the order-coherence frontier."""

import itertools
import math

import numpy as np


IDENTITY = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1, -1]).astype(complex)


def pair_operators(a_strength, b_strength, cosine, s, t):
    a_scalar = math.sqrt(0.5 - a_strength**2)
    b_scalar = math.sqrt(0.5 - b_strength**2)
    a_axis = Z
    b_axis = math.sqrt(1 - cosine**2) * X + cosine * Z
    return (a_scalar * IDENTITY + s * a_strength * a_axis,
            b_scalar * IDENTITY + t * b_strength * b_axis)


def weight(operator):
    return float(np.trace(operator.conj().T @ operator).real / 2)


def minimum_ratio(yield_ideal):
    if yield_ideal <= 1 / 9:
        u = math.sqrt(1 - 8 * yield_ideal)
        return (3 - u) / (1 + u)
    return 4 / math.sqrt(yield_ideal) - 1 - 1 / yield_ideal


def optimum_flags(yield_ideal):
    if yield_ideal <= 1 / 9:
        return math.sqrt(1 - 8 * yield_ideal), 0.0
    u = 1 - 2 * math.sqrt(yield_ideal)
    q_pair = (1 - u**2) / 16
    high_acceptance = (yield_ideal / q_pair - 2) / 2
    return u, high_acceptance


def check_marker_model():
    cases = 0
    correction = (1j * Y).conj().T
    for a, b, cosine, gamma in itertools.product(
        (0.13, 0.29, 0.5), (0.22, 0.47, 0.5), (-0.82, 0, 0.36, 0.92), (0, 0.3, 0.9, 1)
    ):
        for s, t in itertools.product((-1, 1), repeat=2):
            first, second = pair_operators(a, b, cosine, s, t)
            forward, reverse = first @ second, second @ first
            # Take the partial trace in an explicit orthonormal marker basis.
            operators = ((forward - gamma * reverse) / 2,
                         -math.sqrt(1 - gamma**2) * reverse / 2)
            symmetric = (forward + reverse) / 2
            difference = (forward - reverse) / 2

            click_probability = sum(weight(k) for k in operators)
            fidelity_mass = sum(abs(np.trace(correction @ k))**2 / 4 for k in operators)
            q = a**2 * b**2 * (1 - cosine**2)
            branch_ratio = weight(symmetric) / q
            prediction = q * ((1 + gamma) + (1 - gamma) * branch_ratio) / 2
            np.testing.assert_allclose(click_probability, prediction, atol=2e-14)
            np.testing.assert_allclose(fidelity_mass, q * (1 + gamma) / 2, atol=2e-14)
            np.testing.assert_allclose(difference.conj().T @ difference,
                                       q * IDENTITY, atol=2e-14)

            cx = s * t * cosine
            ratio_bound = (3 + cx) / (1 - cx)
            if branch_ratio < ratio_bound - 2e-12:
                raise AssertionError("A partially resolving filter beat the sharp ratio")
            cases += 1
    return cases


def ratio_at_angle(yield_ideal, u):
    capacities = (1 - u**2) / 8
    favorable = (3 - u) / (1 + u)
    unfavorable = (3 + u) / (1 - u)
    return np.where(yield_ideal <= capacities, favorable,
                    (capacities * favorable + (yield_ideal - capacities) * unfavorable)
                    / yield_ideal)


def check_frontier():
    cases = 0
    for q in np.linspace(0.001, 0.25, 120):
        angle_grid = np.linspace(0, math.sqrt(1 - 4 * q), 20_001)
        ratios = ratio_at_angle(q, angle_grid)
        theoretical = minimum_ratio(q)
        if not theoretical - 2e-11 <= float(np.min(ratios)) <= theoretical + 0.002:
            raise AssertionError("Numerical angle search disagreed with the optimum")

        u, high_acceptance = optimum_flags(q)
        total_q, total_symmetric = 0.0, 0.0
        for s, t in itertools.product((-1, 1), repeat=2):
            first, second = pair_operators(0.5, 0.5, u, s, t)
            gate_ab, gate_ba = first @ second, second @ first
            keep = 1.0 if s * t < 0 else high_acceptance
            if not 0 <= keep <= 1 + 1e-12:
                raise AssertionError("Infeasible acceptance probability")
            total_q += keep * weight((gate_ab - gate_ba) / 2)
            total_symmetric += keep * weight((gate_ab + gate_ba) / 2)
        np.testing.assert_allclose(total_q, q, atol=2e-14)
        np.testing.assert_allclose(total_symmetric / total_q, theoretical, atol=2e-12)
        cases += 1
    return cases


def main():
    cases = check_marker_model() + check_frontier()
    order_overlap = 0.9
    target_fidelity = 0.9
    ratio_limit = ((1 + order_overlap) * (1 - target_fidelity)
                   / ((1 - order_overlap) * target_fidelity))
    optimum_yield = 1 / (2 + math.sqrt(3 - ratio_limit))**2
    u, high_acceptance = optimum_flags(optimum_yield)
    actual_yield = optimum_yield * (1 + order_overlap) / (2 * target_fidelity)

    print(f"{cases} cases passed")
    print("Ideal all-flags yield with orthogonal projective axes: 0.250000")
    print(f"At 0.90 order overlap and 0.90 Bell fidelity: click yield {actual_yield:.6f}")
    print(f"Axes separation {math.degrees(math.acos(u)):.4f} degrees")
    print(f"Keep both favorable pairs and {high_acceptance * 100:.4f}% of the others")


if __name__ == "__main__":
    main()
