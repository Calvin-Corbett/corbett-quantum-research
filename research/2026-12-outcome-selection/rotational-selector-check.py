"""Check the rotational channel bound and a two-spin relational pointer."""

from math import factorial

import numpy as np
from scipy.linalg import expm


def spin(j):
    m = np.arange(j, -j - 1, -1)
    raising = np.diag(np.sqrt(j * (j + 1) - m[1:] * (m[1:] + 1)), 1)
    return np.array([(raising + raising.T) / 2, (raising - raising.T) / (2j), np.diag(m)])


def projector(matrix, eigenvalue):
    values, basis = np.linalg.eigh(matrix)
    selected = basis[:, np.isclose(values, eigenvalue, atol=1e-10)]
    return selected @ selected.conj().T


def check_channels(j):
    generators = spin(j)
    dimension = int(2 * j + 1)
    identity = np.eye(dimension)
    # The Choi tensor product uses the dual representation on the input leg.
    joint = [np.kron(generator, identity) - np.kron(identity, generator.conj()) for generator in generators]
    casimir = sum(component @ component for component in joint)
    sectors = []
    for rank in range(dimension):
        sector = projector(casimir, rank * (rank + 1))
        choi = dimension / (2 * rank + 1) * sector
        marginal = np.trace(choi.reshape(dimension, dimension, dimension, dimension), axis1=0, axis2=2)
        np.testing.assert_allclose(marginal, identity, atol=3e-14)
        survival = float(choi[0, 0].real)
        coherence = float(choi[0, -1].real)
        expected = (dimension * factorial(dimension - 1)**2
                    / (factorial(dimension - 1 - rank) * factorial(dimension + rank)))
        np.testing.assert_allclose(survival, expected, rtol=0, atol=1e-14)
        np.testing.assert_allclose(coherence, (-1)**rank * expected, rtol=0, atol=1e-14)
        assert 1 - coherence <= dimension * (1 - survival) + 5e-14
        sectors.append((survival, coherence))

    np.testing.assert_allclose((1 - sectors[1][1]) / (1 - sectors[1][0]), dimension, atol=3e-14)
    if j == 2:
        print("Spin-2 (survival, coherence) vertices:", [(round(f, 7), round(c, 7)) for f, c in sectors])
        survival_twirled_dephase = sum(f for f, _ in sectors) / dimension
        np.testing.assert_allclose(survival_twirled_dephase, 128 / 315)
    print(f"Spin {j:g}: verified the sharp slope {dimension}.")


def check_relational_detector(j):
    source, qubit = spin(j), spin(.5)
    dimension = int(2 * j + 1)
    identity = np.eye(dimension * 4)
    pair = [np.kron(axis, np.eye(2)) + np.kron(np.eye(2), axis) for axis in qubit]
    total = [np.kron(axis, np.eye(4)) + np.kron(np.eye(dimension), both) for axis, both in zip(source, pair)]
    total_j = projector(sum(axis @ axis for axis in total), j * (j + 1))
    singlet = np.array([0., 1., -1., 0.]) / np.sqrt(2)
    singlet_sector = np.kron(np.eye(dimension), np.outer(singlet, singlet))
    triplet_sector = total_j - singlet_sector
    exchange = sum(np.kron(axis, np.kron(q, np.eye(2)) - np.kron(np.eye(2), q))
                   for axis, q in zip(source, qubit)) / np.sqrt(j * (j + 1))
    np.testing.assert_allclose(exchange @ exchange, total_j, atol=3e-14)

    # Choose the sign convention by preparing the ordered reference pair up/down.
    references = np.array([0., 1., 0., 0.])
    preparations = [np.kron(np.eye(dimension)[:, index], references) for index in (0, -1)]
    kappa = np.sqrt(j / (j + 1))
    plus = (kappa**2 * singlet_sector + triplet_sector + kappa * exchange) / 2
    minus = (kappa**2 * singlet_sector + triplet_sector - kappa * exchange) / 2
    effects = (plus, minus, identity - plus - minus)
    for effect in effects:
        assert np.min(np.linalg.eigvalsh(effect)) > -3e-14
        for axis in total:
            np.testing.assert_allclose(effect @ axis, axis @ effect, atol=3e-14)
    probabilities = np.array([[np.vdot(state, effect @ state).real for effect in effects] for state in preparations])
    success = j / (j + 1)
    expected = np.array([[success, 0., 1 - success], [0., success, 1 - success]])
    np.testing.assert_allclose(probabilities, expected, atol=3e-14)

    # Realize the effects by a coherent drive between ready and report sectors.
    size = len(identity)
    generator = np.zeros((4 * size, 4 * size), dtype=complex)
    for report, effect in enumerate(effects, start=1):
        eigenvalues, basis = np.linalg.eigh(effect)
        amplitude = (basis * np.sqrt(np.clip(eigenvalues, 0, None))) @ basis.conj().T
        sector = slice(report * size, (report + 1) * size)
        generator[sector, :size] = amplitude
        generator[:size, sector] = amplitude.conj().T
    driven = expm(-1j * np.pi / 2 * generator)
    np.testing.assert_allclose(driven[:size, :size], 0, atol=3e-14)
    returned_effects = []
    for report, effect in enumerate(effects, start=1):
        sector = slice(report * size, (report + 1) * size)
        block = driven[sector, :size]
        returned_effect = block.conj().T @ block
        np.testing.assert_allclose(returned_effect, effect, atol=4e-14)
        returned_effects.append(returned_effect)

    initial = np.outer(preparations[0], preparations[1].conj())
    returned = sum(effect @ initial @ effect for effect in returned_effects)
    coherence = np.vdot(preparations[0], returned @ preparations[1]).real
    np.testing.assert_allclose(coherence, (1 - success)**2, atol=3e-14)
    for branch, probabilities_for_branch in zip(preparations, probabilities):
        density = np.outer(branch, branch.conj())
        ready_survival = np.vdot(branch, sum(effect @ density @ effect for effect in returned_effects) @ branch).real
        np.testing.assert_allclose(ready_survival, np.sum(probabilities_for_branch**2), atol=3e-14)

    print(f"Spin {j:g} with ordered opposite spin halves: exact label yield {success:.7f},"
          f" ready-weighted echo after pointer dephasing {coherence:.7f}.")


if __name__ == "__main__":
    for spin_label in (.5, 1., 2., 3.):
        check_channels(spin_label)
        check_relational_detector(spin_label)
