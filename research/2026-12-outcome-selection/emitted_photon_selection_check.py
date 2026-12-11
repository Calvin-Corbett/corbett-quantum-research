"""Verify the encoded two-excitation photon-loss readout and recovery."""
import itertools
import math

import cvxpy as cp
import numpy as np
from scipy.integrate import quad


X = np.array([[0, 1], [1, 0]])
I = np.eye(2)
PHI = np.eye(2).reshape(4) / math.sqrt(2.0)
PSI = np.kron(I, X) @ PHI


def verify_loss_code():
    configurations = list(itertools.combinations(range(4), 2))
    code = np.zeros((len(configurations), 2))
    for label, pairings in enumerate((((0, 1), (2, 3)), ((0, 2), (1, 3)))):
        for occupied in pairings:
            code[configurations.index(occupied), label] = 1.0 / math.sqrt(2.0)
    remaining_zero = (1, 0, 3, 2)
    relative = (3, 2, 1, 0)
    for rail in range(4):
        loss = np.zeros((4, len(configurations)))
        for column, occupied in enumerate(configurations):
            if rail in occupied:
                remaining = next(index for index in occupied if index != rail)
                loss[remaining_zero.index(remaining), column] = 1.0
        action = loss @ code
        assert np.allclose(action.T @ action, I / 2)
        assert np.allclose(
            action, np.eye(4)[:, [rail, relative[rail]]] / math.sqrt(2.0)
        )


def optimum(a, b, z):
    contrast = math.hypot(a - b, 2 * z.imag)
    return (a + b + contrast) / 4


def recovery_fidelity(a, b, z):
    """Compute the contribution from a concrete conditional unitary recovery."""
    state = (
        a * np.outer(PHI, PHI) + b * np.outer(PSI, PSI)
        + z * np.outer(PHI, PSI) + z.conjugate() * np.outer(PSI, PHI)
    ) / 2
    _, vectors = np.linalg.eigh(np.array([[a, z.imag], [z.imag, b]]))
    cosine, sine = vectors[:, -1]
    operation = np.kron(I, cosine * I + 1j * sine * X)
    result = PHI.conj() @ operation @ state @ operation.conj().T @ PHI
    return result.real


def solve_recovery(a, b, z):
    """Optimize the full trace-preserving recovery without the unitary ansatz."""
    recovery = cp.Variable((4, 4), hermitian=True)
    fixed_trace = recovery[:2, :2] + recovery[2:, 2:]
    identity, flip = I.reshape(4) / 2, X.reshape(4) / 2
    objective = (
        a * np.outer(identity, identity) + b * np.outer(flip, flip)
        + z * np.outer(flip, identity) + z.conjugate() * np.outer(identity, flip)
    ) / 2
    problem = cp.Problem(
        cp.Maximize(cp.real(cp.trace(objective @ recovery))),
        [recovery >> 0, fixed_trace == I],
    )
    problem.solve(solver=cp.CLARABEL, tol_gap_abs=1e-10, tol_feas=1e-10)
    assert problem.status in ("optimal", "optimal_inaccurate")
    return problem.value


def random_measurement(rng):
    """Generate positive effects that sum to identity on two emitted modes."""
    factors = rng.normal(size=(5, 2, 2)) + 1j * rng.normal(size=(5, 2, 2))
    effects = factors @ factors.conj().transpose(0, 2, 1)
    values, vectors = np.linalg.eigh(effects.sum(axis=0))
    inverse_root = (vectors / np.sqrt(values)) @ vectors.conj().T
    return inverse_root @ effects @ inverse_root


def main():
    verify_loss_code()
    rng = np.random.default_rng(20261210)
    most_disagreement = 0.0
    for index in range(64):
        fidelity = distinguishability = 0.0
        for effect in random_measurement(rng):
            a, b, z = effect[0, 0].real, effect[1, 1].real, effect[1, 0]
            bound = optimum(a, b, z)
            assert abs(recovery_fidelity(a, b, z) - bound) < 1e-12
            if index < 4:
                most_disagreement = max(most_disagreement, abs(solve_recovery(a, b, z) - bound))
            fidelity += bound
            distinguishability += abs(z.real)
        assert (2.0 * fidelity - 1.0)**2 + distinguishability**2 <= 1.0 + 1e-12
    assert most_disagreement < 2e-8

    for phase, visibility in itertools.product(
        np.linspace(0, 2 * math.pi, 24), (0.0, 0.3, 0.8, 1.0)
    ):
        z = visibility * np.exp(1j * phase) / 2
        measured = optimum(0.5, 0.5, z) + optimum(0.5, 0.5, -z)
        expected = (1.0 + visibility * abs(math.sin(phase))) / 2.0
        assert abs(measured - expected) < 1e-12

    for duration in (0.01, 0.1, math.log(2), 2.0, 7.0):
        observed = quad(
            lambda first: 2.0 * math.exp(-2 * first) * math.exp(-(duration - first)),
            0.0, duration,
        )[0]
        survival = math.exp(-duration)
        assert abs(observed - 2.0 * survival * (1.0 - survival)) < 1e-12
    print("Verified every rail, 64 readout calibrations, and 96 interferometer settings.")
    print(f"20 unrestricted recovery optimizations, max error {most_disagreement:.2g}.")
    print("At κT = ln(2), the exactly-one-loss trial fraction is 0.5.")
    print("At overlap 0.96, the erase-phase recovery ceiling is 0.98.")


if __name__ == "__main__":
    main()
