"""Verify the optimum repeatable energy-conserving readout on a finite ladder."""

from itertools import product
from math import comb

import numpy as np
from scipy.optimize import linprog


RNG = np.random.default_rng(532)


def coefficients(k, d):
    retained = np.arange(k, d-k)
    return np.array([[comb(k, m-r)/2**k if 0 <= m-r <= k else 0
                      for r in retained] for m in range(k, d)])


def optimize(k, d, reference=None):
    gain = coefficients(k, d)
    if reference is not None:
        bottleneck = [min(reference[m-k:m+1]) for m in range(k, d)]
        fit = linprog(-np.ones(gain.shape[1]), A_ub=gain,
                      b_ub=bottleneck, bounds=(0, None))
        assert fit.success
        return -fit.fun, reference, fit.x

    rows = []
    for index, m in enumerate(range(k, d)):
        for n in range(m-k, m+1):
            row = np.r_[np.zeros(d), gain[index]]
            row[n] = -1
            rows.append(row)
    objective = np.r_[np.zeros(d), -np.ones(gain.shape[1])]
    equal = np.r_[np.ones(d), np.zeros(gain.shape[1])]
    fit = linprog(objective, A_ub=rows, b_ub=np.zeros(len(rows)),
                  A_eq=[equal], b_eq=[1], bounds=(0, None))
    assert fit.success
    return -fit.fun, fit.x[:d], fit.x[d:]


def explicit_contraction(k, d, p, rest):
    words = np.array(list(product((0, 1), repeat=k)))
    size = 2**k
    transform = (-1.0)**(words @ words.T)/np.sqrt(size)
    populations = coefficients(k, d) @ rest
    for m, weight in zip(range(k, d), populations):
        coeff = np.sqrt(p[m - words.sum(axis=1)])
        # Random coherent input phases are absorbed into the reciprocal basis.
        amplitudes = coeff * np.exp(1j*RNG.uniform(-np.pi, np.pi, size))
        inputs = np.diag(amplitudes) @ transform
        if weight <= 1e-11:
            continue
        assert np.min(coeff) > 0
        inverse = np.linalg.inv(inputs)
        outputs = np.sqrt(weight) * inverse
        assert np.linalg.norm(outputs, ord=2) <= 1 + 2e-8
        assert np.allclose(outputs @ inputs, np.sqrt(weight)*np.eye(size))


def verify():
    checks = 0
    for k in range(1, 9):
        d = 2*k+1
        probability, p, rest = optimize(k, d)
        best_binomial = max(comb(k, r) for r in range(k+1))/2**k
        assert np.isclose(probability, 1/(1+k*best_binomial))
        uniform, _, _ = optimize(k, d, np.full(d, 1/d))
        assert np.isclose(uniform, 1/(d*best_binomial))
        weights = coefficients(k, d) @ rest
        envelope = np.array([max(weights[max(0, n-k):min(n+1, k+1)])
                             for n in range(d)])
        assert np.allclose(p, envelope)
        checks += 3

    for d in range(3, 31):
        probability, p, rest = optimize(1, d)
        odd = d if d % 2 else d-1
        assert np.isclose(probability, (odd-1)/odd)
        explicit_contraction(1, d, p, rest)
        checks += 2

    for k in range(1, 7):
        for d in range(2*k+1, 2*k+14):
            probability, p, rest = optimize(k, d)
            assert probability <= (d-k)/d + 1e-10
            assert probability >= (d-2*k)/(d-k) - 1e-10
            assert np.isclose(np.sum(rest), probability)
            checks += 3
            if k <= 3:
                explicit_contraction(k, d, p, rest)
                checks += 1

    for d in range(3, 16, 2):
        success, p, rest = optimize(1, d)
        q = np.r_[0, coefficients(1, d) @ rest, 0]
        conditional0 = (p - q[:-1])/(1-success)
        conditional1 = (p - q[1:])/(1-success)
        assert np.allclose(conditional0, np.eye(d)[0])
        assert np.allclose(conditional1, np.eye(d)[-1])
        checks += 2

    for k, d in ((1, 5), (2, 9), (3, 12)):
        for gamma in (0.2, 0.4, 0.8):
            success, p, rest = optimize(k, d)
            success *= gamma
            q = np.r_[np.zeros(k), coefficients(k, d) @ (gamma*rest), 0]
            r0 = np.maximum(0, (p-q[:-1])/(1-success))
            r1 = np.maximum(0, (p-q[1:])/(1-success))
            distance = np.sum(np.abs(r0-r1))/2
            assert distance + 1e-10 >= success/((d-k)*(1-success))
            assert np.sum(np.sqrt(r0*r1)) <= np.sqrt(max(0, 1-distance**2)) + 1e-10
            checks += 2

    for k, d in ((1, 7), (2, 8), (3, 11)):
        for _ in range(15):
            p = RNG.dirichlet(np.ones(d))
            probability, _, rest = optimize(k, d, p)
            explicit_contraction(k, d, p, rest)
            assert 0 <= probability <= sum(min(p[m-k:m+1]) for m in range(k, d))
            checks += 2

    print("Two qubits, five levels: 40% with a uniform reference, "
          "50% with optimized populations.")
    print(f"{checks} cases passed (linear programs, analytic limits, "
          "and explicit conserving block contractions).")


if __name__ == "__main__":
    verify()
