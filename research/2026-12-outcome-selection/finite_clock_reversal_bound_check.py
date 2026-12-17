"""Check the finite-clock Bell-fidelity bound at a fixed return probability."""

from math import exp, sqrt

import numpy as np
from numpy.testing import assert_allclose
from scipy.integrate import quad
from scipy.optimize import minimize, minimize_scalar


def clock_bins(count, deadline=3.0, fast=1.2, slow=0.8, phase_rate=4.0):
    edges = np.linspace(0, deadline, count + 1)
    first = np.append(-np.diff(np.exp(-fast * edges)), exp(-fast * deadline))
    second = np.append(-np.diff(np.exp(-slow * edges)), exp(-slow * deadline))
    slope = -(fast + slow) / 2 + 1j * phase_rate
    coherence = np.append(
        sqrt(fast * slow) * np.diff(np.exp(slope * edges)) / slope,
        exp(-(fast + slow) * deadline / 2),
    )
    for index, (left, right) in enumerate(zip(edges[:-1], edges[1:], strict=True)):
        analytic = quad(lambda t: sqrt(fast * slow) * np.exp(slope * t),
                        left, right, complex_func=True)[0]
        assert_allclose(coherence[index], analytic, atol=1e-13)
    return first, second, coherence


def gain(mass, weak_cap, coherence_ratio):
    unbalanced = np.sqrt(weak_cap * (np.maximum(mass, 2 * weak_cap) - weak_cap))
    return coherence_ratio * np.where(mass <= 2 * weak_cap, mass / 2, unbalanced)


def gain_derivative(mass, weak_cap, coherence_ratio):
    unbalanced = np.sqrt(weak_cap / (np.maximum(mass, 2 * weak_cap) - weak_cap)) / 2
    return coherence_ratio * np.where(mass <= 2 * weak_cap, 0.5, unbalanced)


def optimal_fidelity(first, second, ratio, total):
    weak_cap = np.minimum(first, second) / 2
    capacities = (first + second) / 2
    result = minimize(
        lambda mass: -gain(mass, weak_cap, ratio).sum(), total * capacities,
        jac=lambda mass: -gain_derivative(mass, weak_cap, ratio),
        bounds=list(zip(np.zeros_like(capacities), capacities, strict=True)),
        constraints={"type": "eq", "fun": lambda mass: mass.sum() - total,
                     "jac": lambda mass: np.ones_like(capacities)},
        method="SLSQP", options={"ftol": 1e-13},
    )
    assert result.success, result.message
    assert_allclose(result.x.sum(), total, atol=1e-12)
    primal = -result.fun

    # Each multiplier gives an upper bound by maximizing the sum term by term.
    def upper(multiplier):
        if multiplier == 0:
            maxima = capacities
        else:
            unconstrained = weak_cap * (1 + (ratio / (2 * multiplier))**2)
            maxima = np.where(ratio > 2 * multiplier, np.minimum(capacities, unconstrained), 0)
        return multiplier * total + (gain(maxima, weak_cap, ratio) - multiplier * maxima).sum()

    best_upper = minimize_scalar(
        upper, bounds=(0, 0.5), method="bounded", options={"xatol": 1e-12}
    )
    assert best_upper.success
    bound = min(upper(0), best_upper.fun, upper(0.5))
    assert_allclose(primal, bound, atol=2e-10)
    return 0.5 + primal / total


def check_general_filters(first, second, coherence):
    rng = np.random.default_rng(622539)
    bell = np.array([1, 0, 0, 1]) / sqrt(2)
    record = np.zeros((4, 4), dtype=complex)
    record[0, 0], record[3, 3] = first / 2, second / 2
    record[0, 3], record[3, 0] = coherence / 2, coherence.conjugate() / 2
    ratio = abs(coherence) / sqrt(first * second)
    weak = min(first, second) / 2
    for _ in range(100):
        operators = rng.normal(size=(2, 2, 2)) + 1j * rng.normal(size=(2, 2, 2))
        effect = sum(matrix.conj().T @ matrix for matrix in operators)
        operators /= sqrt(np.linalg.eigvalsh(effect)[-1])
        expanded = [np.kron(matrix, np.eye(2)) for matrix in operators]
        output = sum(matrix @ record @ matrix.conj().T for matrix in expanded)
        success = np.trace(output).real
        overlap = np.vdot(bell, output @ bell).real
        assert overlap <= success / 2 + gain(success, weak, ratio) + 1e-13

        # Build an optimal diagonal filter at the same total success rate.
        smaller = min(weak, success / 2)
        correct = [smaller, success - smaller] if first <= second else [success - smaller, smaller]
        left = np.sqrt(2 * correct[0] / first) * np.exp(-1j * np.angle(coherence))
        right = np.sqrt(2 * correct[1] / second)
        diagonal = np.kron(np.diag([left, right]), np.eye(2))
        returned = diagonal @ record @ diagonal.conj().T
        assert_allclose(np.trace(returned), success, atol=1e-13)
        assert_allclose(np.vdot(bell, returned @ bell),
                        success / 2 + gain(success, weak, ratio), atol=1e-13)


def verify_small_bins():
    widths = np.array([0.02, 0.04])
    rate_a, rate_b, phase = 1.2, 0.8, 4.0
    ratios = (sqrt(rate_a * rate_b) * abs(np.expm1((-1 + 1j * phase) * widths))
              / (sqrt(1 + phase**2)
                 * np.sqrt(np.expm1(-rate_a * widths) * np.expm1(-rate_b * widths))))
    quadratic = 1 - (phase**2 + (rate_a - rate_b)**2 / 4) * widths**2 / 24
    residual = abs(ratios - quadratic)
    assert 15.5 < residual[1] / residual[0] < 16.5


if __name__ == "__main__":
    verify_small_bins()
    total = 0.8
    for bins in (15, 30, 6, 1):
        first, second, phase_data = clock_bins(bins)
        assert_allclose(first.sum(), 1)
        assert_allclose(second.sum(), 1)
        check_general_filters(first[0], second[0], phase_data[0])
        ratio = abs(phase_data) / np.sqrt(first * second)
        assert max(ratio[:-1]) < 1
        assert_allclose(ratio[-1], 1)
        assert_allclose(ratio[:-1], ratio[0], atol=1e-12)
        ordinary = optimal_fidelity(first, second, ratio, total)
        projected = optimal_fidelity(first, second, np.r_[np.zeros(bins), 1], total)
        assert_allclose(projected, 0.5 + exp(-3) / (2 * total), atol=1e-12)
        print(f"bins={bins:2d}, click overlap={ratio[0]:.9f}: "
              f"ordinary fidelity={ordinary:.9f}, projected fidelity={projected:.9f}")
    print(f"perfect-fidelity all-trial ceiling for either model: {min(first[-1], second[-1]):.9f}")
    print("All finite-clock reversal checks passed.")
