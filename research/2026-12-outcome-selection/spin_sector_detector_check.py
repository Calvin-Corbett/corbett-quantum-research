"""Check a Pauli-blockade readout and bounds on concealed triplet selection."""

import argparse
import csv
import hashlib
from pathlib import Path

import numpy as np
from scipy.optimize import linprog


FIGURE_HASHES = (
    "d32324ad42703fde11aff115e33f7587f3812f88c4bed02dcba6c5feb691f625",
    "5db2441a425a1e9823991e3ded4b20720170f0115fdd64dda71658aa53419d72",
)


def replay_charge_signature(paths):
    traces = []
    for index, (path, digest) in enumerate(zip(paths, FIGURE_HASHES, strict=True)):
        raw = path.read_bytes()
        assert hashlib.sha256(raw).hexdigest() == digest
        rows = list(csv.reader(raw.decode('utf-8-sig').splitlines(), delimiter=';'))
        voltage, *trace = np.array([[float(cell) for cell in row[2:]] for row in rows[1:] if row])
        window = (voltage >= 610.45) & (voltage <= 611.30)
        assert window.sum() == 24
        means = np.mean(np.array(trace)[:, window], axis=1)
        expected_end = (0.75778750, 0.74813966)[index]
        np.testing.assert_allclose(means[[0, -1]], [0.15038755, expected_end], atol=1e-8)
        assert np.all(np.diff(means) > 0)
        axis = ('z', 'y')[index]
        print(f"Field along {axis}, normalized phase in gap window: {means[0]:.6f} at 0 T, {means[-1]:.6f} at 0.7 T")
        traces.append(trace[0])
    np.testing.assert_allclose(*traces)


def verify_blockade():
    singlet = np.array([0, 1, -1, 0]) / np.sqrt(2)
    singlet_projector = np.outer(singlet, singlet)
    triplet_projector = np.eye(4) - singlet_projector
    pulse = 0.57
    bright = -1j * np.sin(pulse) * singlet_projector
    blocked = np.cos(pulse) * singlet_projector + triplet_projector
    np.testing.assert_allclose(bright @ triplet_projector, 0, atol=1e-12)
    np.testing.assert_allclose(blocked @ triplet_projector, triplet_projector)
    np.testing.assert_allclose(bright.conj().T @ bright + blocked.conj().T @ blocked, np.eye(4), atol=1e-12)

    # Spin and orbital charge are written jointly, with charge initially in |1,1>.
    charge_transfer = np.array([[np.cos(pulse), -1j * np.sin(pulse)],
                                [-1j * np.sin(pulse), np.cos(pulse)]])
    transfer = np.kron(singlet_projector, charge_transfer) + np.kron(triplet_projector, np.eye(2))
    triplet = np.array([1, 0, 0, 0])
    initial = np.kron((singlet + triplet) / np.sqrt(2), [1, 0])
    transferred = transfer @ initial
    np.testing.assert_allclose(transfer.conj().T @ transferred, initial, atol=1e-12)
    coarse_sectors = [np.kron(projector, np.eye(2)) @ transferred
                      for projector in (singlet_projector, triplet_projector)]
    projected_return = sum(abs(np.vdot(initial, transfer.conj().T @ branch))**2 for branch in coarse_sectors)
    assert np.isclose(projected_return, 0.5)


def invariant_projectors():
    scalar = np.eye(3).ravel() / np.sqrt(3)
    singlet = np.outer(scalar, scalar)
    identity = np.eye(9)
    swap = np.eye(9).reshape(3, 3, 9).swapaxes(0, 1).reshape(9, 9)
    antisymmetric = (identity - swap) / 2
    return np.array([singlet, antisymmetric, identity - singlet - antisymmetric])


def sector_weights(projectors, state):
    return np.array([np.vdot(state, sector @ state).real for sector in projectors])


def verify_extreme_channels(projectors):
    first, second, _ = np.eye(3)
    circular = (first + 1j * second) / np.sqrt(2)
    pairs = [(circular, circular), (first, first), (first, second), (circular, circular.conj())]
    expected = [[0, 0], [1/3, 0], [0, 1/2], [1/3, 1/2]]
    for pair, corner in zip(pairs, expected, strict=True):
        weights = sector_weights(projectors, np.kron(*pair))
        np.testing.assert_allclose(weights[:2], corner, atol=1e-12)

    rank_one = np.ones((3, 3)) / 3
    unitary = np.eye(3) + (1j - 1) * rank_one
    dephasing_weights = sum(sector_weights(projectors, np.kron(vector, vector.conj()))
                            for vector in unitary.T) / 3
    np.testing.assert_allclose(dephasing_weights, [1/3, 4/9, 2/9])

    spin_z = spin_matrix(np.array([0, 0, 1]))
    quadrupole = spin_z @ spin_z - 2 * np.eye(3) / 3
    p_plus, p_minus = spin_outcomes(np.array([0, 0, 1]))
    for sector, (projector, rank, target) in enumerate(
        zip(projectors, (1, 3, 5), ((1, 1), (0.5, -0.5), (-0.5, 0.1)), strict=True)
    ):
        superoperator = (3 * projector / rank).reshape(3, 3, 3, 3)
        for observable, gain in zip((spin_z, quadrupole), target, strict=True):
            np.testing.assert_allclose(np.einsum('abcd,bd->ac', superoperator, observable),
                                       gain * observable, atol=1e-12)
        output = np.einsum('abcd,bd->ac', superoperator, p_plus)
        assert np.isclose(np.trace(p_minus @ output).real, 0.6 if sector == 2 else 0)


def spin_matrix(direction):
    x, y, z = direction
    return 1j * np.array([[0, -z, y], [z, 0, -x], [-y, x, 0]])


def spin_outcomes(direction):
    spin = spin_matrix(direction)
    spin_squared = spin @ spin
    return (spin_squared + spin) / 2, (spin_squared - spin) / 2


def verify_twelve_directions(projectors):
    golden_ratio = (1 + np.sqrt(5)) / 2
    axes = []
    for sign_a in (-1, 1):
        for sign_b in (-1, 1):
            axis = np.array([0, sign_a, sign_b * golden_ratio]) / np.sqrt(1 + golden_ratio**2)
            axes.extend(np.roll(axis, offset) for offset in range(3))

    # Test a fixed channel deliberately lacking rotational symmetry.
    matrix = np.array([[1, 2j, 3], [2, 1j, 4], [3j, 1, 2j]])
    unitary = np.linalg.qr(matrix)[0]
    average = np.mean([np.trace(p_minus @ unitary @ p_plus @ unitary.conj().T).real
                       for p_plus, p_minus in (spin_outcomes(axis) for axis in axes)])
    rank_two_weight = sector_weights(projectors, unitary.ravel() / np.sqrt(3))[2]
    assert np.isclose(average, 3 * rank_two_weight / 5)


def verify_fraction_bounds():
    rng = np.random.default_rng(109)
    all_weights = np.vstack(([0.97, 0.029, 0.001], np.eye(3), rng.dirichlet([1, 1, 1], size=100)))
    total = np.ones(3)
    e0, e1, _ = np.eye(3)
    for index, p in enumerate(all_weights):
        measure_prepare = min(1, 6*p[2], 2*(p[0]+p[2]), 1.5*(p[1]+p[2]))
        exact_basis = min(1, 3*p[0], 4.5*p[2], 1.5*(p[1]+p[2]))
        bounds = list(zip(np.zeros(3), p, strict=True))
        broad = linprog(-total, A_ub=[e0-total/3, e1-total/2], b_ub=[0, 0], bounds=bounds)
        basis = linprog(-total, A_eq=[e0-total/3], b_eq=[0], A_ub=[e1-4*total/9], b_ub=[0], bounds=bounds)
        assert broad.success and basis.success
        assert np.isclose(-broad.fun, measure_prepare) and np.isclose(-basis.fun, exact_basis)
        if index == 0:
            print(f"Illustrative hidden-selection maximums: {measure_prepare:.3%} measure-prepare, "
                  f"{exact_basis:.3%} rank-one basis, {3 * min(p):.3%} spin-axis basis")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('fig5b_csv', type=Path)
    parser.add_argument('fig5c_csv', type=Path)
    arguments = parser.parse_args()
    replay_charge_signature((arguments.fig5b_csv, arguments.fig5c_csv))
    verify_blockade()
    projectors = invariant_projectors()
    verify_extreme_channels(projectors)
    verify_twelve_directions(projectors)
    verify_fraction_bounds()


if __name__ == '__main__':
    main()
