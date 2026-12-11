"""Check duality of the Maxwell stress and gravitational polarization records."""

from itertools import product

import numpy as np
from scipy.linalg import expm


ATOL = 2e-12


def tensor_product(operators):
    result = np.ones((1, 1))
    for operator in operators:
        result = np.kron(result, operator)
    return result


def maxwell_modes(rng):
    """Create two wave vectors with both helicities and at most two photons per mode."""
    cutoff = 3
    dimension = cutoff**4
    lowering = np.diag(np.sqrt(np.arange(1, cutoff)), 1)
    electric = np.zeros((3, dimension, dimension), dtype=complex)
    magnetic = np.zeros_like(electric)
    charges = np.zeros(dimension)
    mode_signs = np.array([1, -1, 1, -1])
    for index, occupations in enumerate(product(range(cutoff), repeat=4)):
        charges[index] = np.dot(mode_signs, occupations)

    for direction_index in range(2):
        direction = rng.normal(size=3)
        direction /= np.linalg.norm(direction)
        first = np.cross(direction, [1, 0, 0])
        first /= np.linalg.norm(first)
        second = np.cross(direction, first)
        phase = np.exp(1j * rng.uniform(0, 2 * np.pi))
        for helicity_index, helicity in enumerate((1, -1)):
            operators = [np.eye(cutoff)] * 4
            operators[2 * direction_index + helicity_index] = lowering
            annihilator = tensor_product(operators)
            polarization = phase * (first + 1j * helicity * second) / np.sqrt(2)
            electric_part = polarization[:, None, None] * annihilator
            magnetic_part = -1j * helicity * electric_part
            electric += electric_part + electric_part.conj().transpose(0, 2, 1)
            magnetic += magnetic_part + magnetic_part.conj().transpose(0, 2, 1)

    return electric, magnetic, charges


def symmetric_product(first, second):
    product = first @ second
    return (product + product.conj().T) / 2


def stress_components(electric, magnetic):
    """Energy, three momentum densities and six stresses, in units with c=1."""
    densities = [
        symmetric_product(electric[i], electric[i])
        + symmetric_product(magnetic[i], magnetic[i])
        for i in range(3)
    ]
    energy = sum(densities) / 2
    yield energy
    for j, k in ((1, 2), (2, 0), (0, 1)):
        yield symmetric_product(electric[j], magnetic[k]) - symmetric_product(
            electric[k], magnetic[j]
        )
    for i in range(3):
        for j in range(i, 3):
            yield (
                energy * (i == j)
                - symmetric_product(electric[i], electric[j])
                - symmetric_product(magnetic[i], magnetic[j])
            )


def check_stress(rng):
    checks = 0
    for _ in range(8):
        electric, magnetic, charges = maxwell_modes(rng)
        angle = rng.uniform(-np.pi, np.pi)
        phase = np.exp(1j * angle * charges)
        cosine, sine = np.cos(angle), np.sin(angle)
        rotated_electric = electric * cosine + magnetic * sine
        rotated_magnetic = magnetic * cosine - electric * sine
        for stress, rotated_stress in zip(
            stress_components(electric, magnetic),
            stress_components(rotated_electric, rotated_magnetic),
            strict=True,
        ):
            np.testing.assert_allclose(stress, rotated_stress, atol=ATOL, rtol=0)
            np.testing.assert_allclose(
                stress, phase[:, None] * stress * phase.conj(), atol=ATOL, rtol=0
            )
            checks += 1
    return checks


def random_hermitian(rng, size):
    matrix = rng.normal(size=(size, size)) + 1j * rng.normal(size=(size, size))
    return (matrix + matrix.conj().T) / 2


def trace_distance(first, second):
    return np.sum(np.abs(np.linalg.eigvalsh(first - second))) / 2


def check_history(rng):
    checks = 0
    probe_size = 3
    for _ in range(24):
        # Order: vacuum, positive helicity, negative helicity.
        free_step = np.zeros((9, 9), dtype=complex)
        for i in range(3):
            sector = slice(i * probe_size, (i + 1) * probe_size)
            free_step[sector, sector] = expm(-1j * random_hermitian(rng, probe_size))
        probe = expm(-1j * random_hermitian(rng, probe_size))[:, 0]
        first_basis = expm(-1j * random_hermitian(rng, probe_size))
        x = np.array([0, 1, 1]) / np.sqrt(2)
        y = np.array([0, 1, -1]) / np.sqrt(2)
        heat = np.kron(np.diag([0, 1, 1]), np.eye(probe_size))
        histories = []
        # A common vacuum component lets both values of the energy bit occur.
        vacuum_weight = rng.uniform(0.1, 0.9)
        for tag in (np.array([1, 0, 0]), x, y):
            joint = free_step @ np.kron(tag, probe)
            probabilities = []
            for index, first_probe_outcome in enumerate(first_basis.T):
                effect = np.outer(first_probe_outcome, first_probe_outcome.conj())
                first_projection = np.kron(np.eye(3), effect)
                for heat_projection in (heat, np.eye(9) - heat):
                    later = free_step @ heat_projection @ first_projection @ joint
                    # The second setting depends on the first probe outcome.
                    late_basis = np.roll(first_basis, index, axis=0)
                    amplitudes = later.reshape(3, probe_size) @ late_basis.conj()
                    probabilities.extend(np.sum(np.abs(amplitudes) ** 2, axis=0))
            histories.append(probabilities)
        vacuum, x_history, y_history = np.array(histories).reshape(3, 3, 2, 3)
        x_mixture = vacuum_weight * vacuum + (1 - vacuum_weight) * x_history
        y_mixture = vacuum_weight * vacuum + (1 - vacuum_weight) * y_history
        np.testing.assert_allclose(x_mixture, y_mixture, atol=ATOL, rtol=0)
        np.testing.assert_allclose(
            x_mixture.sum(axis=(0, 2)), [1 - vacuum_weight, vacuum_weight], atol=ATOL, rtol=0
        )
        checks += 1
    return checks


def probe_state(joint, photon_size=2):
    amplitudes = joint.reshape(photon_size, -1)
    return amplitudes.T @ amplitudes.conj()


def check_breaking(rng):
    checks = 0
    x = np.array([1, 1]) / np.sqrt(2)
    y = np.array([1, -1]) / np.sqrt(2)
    duality = np.kron(np.diag([1j, -1j]), np.eye(2))
    for _ in range(48):
        hamiltonian = random_hermitian(rng, 4)
        hamiltonian /= np.linalg.norm(hamiltonian, ord=2)
        duration = rng.uniform(0, 1)
        unitary = expm(-1j * duration * hamiltonian)
        difference = hamiltonian - duality.conj().T @ hamiltonian @ duality
        bound = min(1, duration * np.linalg.norm(difference, ord=2))
        probe = expm(-1j * random_hermitian(rng, 2))[:, 0]
        states = [probe_state(unitary @ np.kron(tag, probe)) for tag in (x, y)]
        assert trace_distance(*states) <= bound + ATOL
        checks += 1

    coupling = np.kron(np.array([[0, 1], [1, 0]]), np.diag([1, -1])) / 2
    for angle in np.linspace(-2 * np.pi, 2 * np.pi, 49):
        unitary = expm(-1j * angle * coupling)
        probes = [tag.conj() @ (unitary @ np.kron(tag, x)).reshape(2, 2) for tag in (x, y)]
        overlap = abs(np.vdot(*probes))
        states = [np.outer(state, state.conj()) for state in probes]
        np.testing.assert_allclose(overlap, abs(np.cos(angle)), atol=ATOL, rtol=0)
        np.testing.assert_allclose(trace_distance(*states), abs(np.sin(angle)), atol=ATOL, rtol=0)
        checks += 1
    return checks


def main():
    rng = np.random.default_rng(1741)
    stress = check_stress(rng)
    history = check_history(rng)
    breaking = check_breaking(rng)
    print(f"{stress + history + breaking} checks passed ({stress} Maxwell stress, "
          f"{history} complete record, {breaking} duality breaking).")


if __name__ == "__main__":
    main()
