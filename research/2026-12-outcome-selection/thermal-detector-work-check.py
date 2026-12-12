"""Check the relative-work bounds and closed-equilibrium detector controls."""

import argparse
import hashlib
import re
from pathlib import Path

import fitz
import numpy as np
from scipy.linalg import expm
from scipy.optimize import brentq
from scipy.special import xlogy
from scipy.stats import norm


AN_SHA256 = "9613c5c84ac0d140944a039934af46cbc9ac7c001fca24f8602180fb3ffe8251"
X = np.array([[0., 1.], [1., 0.]])
Z = np.diag([1., -1.])
I = np.eye(2)


def product(operators):
    result = np.ones((1, 1))
    for operator in operators:
        result = np.kron(result, operator)
    return result


def site(count, index, operator):
    return product([operator if position == index else I for position in range(count)])


def thermal(hamiltonian, beta):
    energy, basis = np.linalg.eigh(hamiltonian)
    log_populations = -beta * (energy - energy[0])
    log_populations -= np.log(np.exp(log_populations).sum())
    return ((basis * np.exp(log_populations)) @ basis.conj().T,
            (basis * log_populations) @ basis.conj().T)


def binary_entropy_cost(error):
    return (1 - 2 * error) * np.log((1 - error) / error)


def error_floor(mean_entropy):
    if mean_entropy == 0:
        return .5
    return brentq(lambda error: binary_entropy_cost(error) - mean_entropy, 1e-14, .5)


def distinguishability_check(hamiltonian, beta, unitaries):
    rho, logarithm = thermal(hamiltonian, beta)
    states = [unitary @ rho @ unitary.conj().T for unitary in unitaries]
    logs = [unitary @ logarithm @ unitary.conj().T for unitary in unitaries]
    entropies = []
    for j, k in ((0, 1), (1, 0)):
        relative_unitary = unitaries[k].conj().T @ unitaries[j]
        work = np.trace(rho @ (relative_unitary.conj().T @ hamiltonian @ relative_unitary - hamiltonian)).real
        entropy = np.trace(states[j] @ (logs[j] - logs[k])).real
        np.testing.assert_allclose(entropy, beta * work, atol=3e-13)
        entropies.append(entropy)

    values, basis = np.linalg.eigh(states[1] - states[0])
    error = .5 - np.abs(values).sum() / 4
    assert binary_entropy_cost(error) <= np.mean(entropies) + 1e-12
    flag = basis[:, -1]
    true, false = [np.vdot(flag, state @ flag).real for state in (states[1], states[0])]
    entropy_h = -xlogy(true, true) - xlogy(1 - true, 1 - true)
    assert false >= np.exp(-(entropies[1] + entropy_h) / true) - 1e-13
    return error, np.mean(entropies), rho


def spin_controls():
    for beta in (.15, .8, 2.):
        error, cost, _ = distinguishability_check(Z / 2, beta, (I, X))
        np.testing.assert_allclose(error, error_floor(cost), atol=2e-13)

    for count in (2, 3, 4, 5):
        xx = [site(count, index, X) for index in range(count)]
        zz = [site(count, index, Z) for index in range(count)]
        classical = -sum(zz[index] @ zz[index + 1] for index in range(count - 1))
        hamiltonian = classical - .6 * sum(xx)
        perturbations = (.27 * zz[0], -.38 * zz[0])
        for time in (.15, .75, 1.6):
            unitaries = tuple(expm(-1j * time * (hamiltonian + perturbation)) for perturbation in perturbations)
            error, cost, _ = distinguishability_check(hamiltonian, .91, unitaries)
            work_commutator = time * sum(np.linalg.norm(hamiltonian @ v - v @ hamiltonian, 2) for v in perturbations)
            work_switching = 2 * sum(np.linalg.norm(v, 2) for v in perturbations)
            assert cost <= .91 * min(work_commutator, work_switching) + 1e-13
            assert error >= error_floor(.91 * min(work_commutator, work_switching)) - 2e-13

        # Both branch unitaries commute with the same spin-flip-symmetric Gibbs state.
        rho, _ = thermal(classical, 1.3)
        phase_seed = expm(-1j * np.pi * zz[0] / 2)
        np.testing.assert_allclose(np.trace(rho @ phase_seed), 0, atol=1e-14)
        np.testing.assert_allclose(phase_seed @ rho @ phase_seed.conj().T, rho, atol=1e-14)
    print("Checked the sharp relative-work error bound, local work ceilings and a zero-fringe/no-record control.")


def ion_scale(pdf):
    data = pdf.read_bytes()
    assert hashlib.sha256(data).hexdigest() == AN_SHA256
    with fitz.open(stream=data, filetype="pdf") as document:
        source = " ".join(" ".join(page.get_text().split()) for page in document)
    mean = float(re.search(r"which yields ⟨n⟩\s*=\s*([\d.]+)\(±6\)", source)[1])
    beta = np.log1p(1 / mean)  # Unit oscillator level spacing.
    dimension = 24
    energy = np.diag(np.arange(dimension, dtype=float))
    lowering = np.diag(np.sqrt(np.arange(1, dimension)), 1)
    rho, _ = thermal(energy, beta)
    for displacement in (.5, 1.):
        driven = expm(displacement * (lowering.T - lowering))
        error, budget, _ = distinguishability_check(energy, beta, (np.eye(dimension), driven))
        np.testing.assert_allclose(budget, beta * displacement**2, atol=2e-12)
        visibility = np.exp(-(mean + .5) * displacement**2)
        quadrature_error = norm.cdf(-displacement / np.sqrt(1 + 2 * mean))
        np.testing.assert_allclose(np.trace(rho @ driven), visibility, atol=2e-12)
        print(f"Published thermal mean {mean:g}, chosen displacement {displacement:g}:"
              f" error floor {error_floor(budget):.5f}, quantum optimum {error:.5f},"
              f" quadrature error {quadrature_error:.5f}, unreversed visibility {visibility:.5f}.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ion_pdf", type=Path)
    inputs = parser.parse_args()
    spin_controls()
    ion_scale(inputs.ion_pdf)
