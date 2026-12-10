"""Check matched heat records with distinguishable or erasable thermal labels."""

from math import cos, exp, log, pi, sin, sqrt

import numpy as np


def unitary(theta, label):
    # Pointer basis is ready, active. Cell basis is vacuum, tag 0, tag 1.
    ready = np.kron([1, 0], [1, 0, 0])
    active = np.kron([0, 1], label)
    projector = np.outer(ready, ready.conj()) + np.outer(active, active.conj())
    exchange = np.outer(ready, active.conj()) + np.outer(active, ready.conj())
    return np.eye(6) + (cos(theta)-1)*projector - 1j*sin(theta)*exchange


def matrix_from_unitaries(first, second, cell_populations):
    # Trace the cell on the off-diagonal source block, keeping pointer populations.
    a = first.reshape(2, 3, 2, 3)
    b = second.reshape(2, 3, 2, 3)
    return np.einsum("pfqi,pfqi,i->pq", a, b.conj(), cell_populations)


def verify_heat_histories_and_visibility():
    checks = 0
    for bias in (0.1, log(2), 1.4, 2.2, 4):
        population = np.array([1, exp(-bias), exp(-bias)])
        population /= sum(population)
        p_g, p_e = population[:2]
        thermal_pointer = np.array([exp(-bias), 1])
        thermal_pointer /= sum(thermal_pointer)
        initial_gibbs = np.diag(np.kron(thermal_pointer, population))
        for theta in (0.03, 0.22, 0.75, pi/4, 1.2):
            u, v = sin(theta)**2 * np.array([p_g, p_e])
            population_map = np.array([[1-u, v], [u, 1-v]])
            for overlap in (0, 0.2, 0.55, 0.9, 1):
                first = unitary(theta, np.array([0, 1, 0.]))
                second = unitary(theta, np.array([0, overlap, sqrt(1-overlap**2)]))
                for operation in (first, second):
                    assert np.allclose(operation.conj().T @ operation, np.eye(6))
                    energy = np.diag(np.add.outer([1, 0], [0, 1, 1]).ravel())
                    assert np.allclose(energy @ operation, operation @ energy)
                    assert np.allclose(operation @ initial_gibbs @ operation.conj().T,
                                       initial_gibbs)
                    assert np.allclose(matrix_from_unitaries(operation, operation, population),
                                       population_map)
                missing = p_e * (1-cos(theta))**2 * (1-overlap**2)
                expected = np.array([[1-u, v*overlap], [u*overlap, 1-v-missing]])
                actual = matrix_from_unitaries(first, second, population)
                assert np.allclose(actual, expected)
                for n in (1, 2, 6, 15):
                    denominator = np.linalg.matrix_power(population_map, n)[0, 0]
                    recovered = np.linalg.matrix_power(actual, n)[0, 0].real/denominator
                    assert (1-u)**n/denominator - 1e-13 <= recovered <= 1 + 1e-13
                    if overlap == 0:
                        assert np.isclose(recovered, (1-u)**n / denominator)
                    if overlap == 1:
                        assert np.isclose(recovered, 1)
                checks += 1
    print(f"{checks} energy conservation, identical heat and conditional echo cases passed")


def verify_forward_eraser():
    checks = 0
    for overlap in (0, 0.1, 0.43, 0.9, 0.99, 1):
        a = np.array([1, 0.])
        b = np.array([overlap, sqrt(1-overlap**2)])
        plus = (a+b)/np.linalg.norm(a+b)
        minus = (a-b)/np.linalg.norm(a-b) if overlap < 1 else np.array([0, 1.])
        for weight in (0.01, 0.17, 0.5, 0.88, 0.99):
            reference = np.array([sqrt(weight), 1j * sqrt(1-weight)])
            emitted = np.vstack([reference[0]*a, reference[1]*b])
            corrected = np.zeros((2, 2), dtype=complex)
            for marker, phase in ((plus, 1), (minus, -1)):
                projection = (emitted @ marker) * np.array([1, phase])
                corrected += np.outer(projection, projection.conj())
                assert np.isclose(np.linalg.norm(projection)**2, (1+phase*overlap)/2)
            assert np.allclose(corrected, np.outer(reference, reference.conj()))
            checks += 1
    print(f"{checks} energy-preserving marker erasure cases passed")


def rounded_example():
    u, v, steps = 0.25, 0.125, 6
    matrix = np.array([[1-u, v], [u, 1-v]])
    blank = np.linalg.matrix_power(matrix, steps)[0, 0]
    discarded_marker = (1-u)**steps/blank
    print(f"Example after {steps} collisions: ready={blank:.8f}, same heat law, "
          f"ready reference with discarded orthogonal tag={discarded_marker:.8f}")


if __name__ == "__main__":
    verify_heat_histories_and_visibility()
    verify_forward_eraser()
    rounded_example()
