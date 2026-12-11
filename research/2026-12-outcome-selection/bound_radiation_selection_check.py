"""Check the spectrum and sharp-selection leakage for the emitter bound state."""

from itertools import product

import numpy as np
from numpy.polynomial.legendre import leggauss


def assert_close(actual, expected, tolerance=4e-12):
    np.testing.assert_allclose(actual, expected, rtol=tolerance, atol=tolerance)


def finite_model(hopping, coupling):
    sites = np.arange(-12, 16)
    count = len(sites)
    emitter = np.zeros(count + 1)
    emitter[-1] = 1
    matrix = np.zeros((count + 1, count + 1))
    neighbors = np.arange(count - 1)
    matrix[neighbors, neighbors + 1] = -hopping
    matrix[neighbors + 1, neighbors] = -hopping
    matrix[12, -1] = matrix[-1, 12] = coupling
    matrix[16, -1] = matrix[-1, 16] = -coupling
    bound = emitter.copy()
    bound[13] = coupling / hopping
    bound[15] = -coupling / hopping
    bound /= np.linalg.norm(bound)
    return matrix, bound, emitter


def spectrum(hopping, alpha, nodes, weights):
    angles = (nodes + 1) * np.pi / 2
    energy = -2 * hopping * np.cos(angles)
    density = (
        (2 * alpha / (np.pi * hopping))
        * np.sin(angles)
        / (1 + 4 * alpha**2 - 4 * alpha * np.cos(2 * angles))
    )
    jacobian = np.pi * hopping * np.sin(angles)
    return energy, density * weights * jacobian


def resolvent(z, hopping, alpha):
    root = np.sqrt(z - 2 * hopping) * np.sqrt(z + 2 * hopping)
    r = -2 * hopping / (z + root)
    return 1 / (z * (1 - 2 * alpha * r**2))


def check_model(hopping, alpha, nodes, weights):
    coupling = hopping * np.sqrt(alpha)
    z_weight = 1 / (1 + 2 * alpha)
    matrix, bound, emitter = finite_model(hopping, coupling)
    assert_close(matrix @ bound, 0)
    assert_close(bound[-1] ** 2, z_weight)
    energy, probabilities = spectrum(hopping, alpha, nodes, weights)
    assert_close(sum(probabilities), 1 - z_weight)
    assert_close(np.dot(energy**2, probabilities), 2 * coupling**2)
    checks = 4

    acted = emitter.copy()
    scaled_energy = energy / hopping
    for order in range(1, 9):
        acted = (matrix / hopping) @ acted
        assert_close(np.dot(scaled_energy**order, probabilities), acted[-1])
        checks += 1

    for frequency in (hopping * (0.2 + 0.7j), hopping * (-1.4 + 0.4j)):
        reconstructed = z_weight / frequency + np.dot(
            1 / (frequency - energy), probabilities
        )
        assert_close(reconstructed, resolvent(frequency, hopping, alpha))
        checks += 1

    bound_density = np.outer(bound, bound)
    atom_sector = bound[-1] * emitter
    wave_sector = bound - atom_sector
    split = np.outer(atom_sector, atom_sector) + np.outer(wave_sector, wave_sector)
    assert_close(1 - bound @ split @ bound, 2 * z_weight * (1 - z_weight))
    assert_close(np.trace((matrix @ matrix) @ split), 4 * z_weight * coupling**2)
    assert_close(np.trace(matrix @ split), 0)
    checks += 3

    projector = np.outer(emitter, emitter)
    drift = (
        np.outer(atom_sector, atom_sector)
        - (projector @ bound_density + bound_density @ projector) / 2
    )
    kick = np.eye(len(emitter)) - 2 * projector
    assert_close(4 * drift, kick @ bound_density @ kick - bound_density)
    assert_close(-bound @ drift @ bound, z_weight * (1 - z_weight))
    assert_close(np.trace((matrix @ matrix) @ drift), 2 * z_weight * coupling**2)
    assert_close(
        (matrix @ matrix) @ drift @ (matrix @ matrix),
        np.outer(matrix @ matrix @ atom_sector, matrix @ matrix @ atom_sector),
    )
    return checks + 4


def main():
    nodes, weights = leggauss(800)
    cases = sum(
        check_model(hopping, alpha, nodes, weights)
        for hopping, alpha in product(
            (0.5, 1.0, 1.4, 2.0), (0.01, 0.08, 0.16, 0.25, 0.37, 0.46, 0.49)
        )
    )
    assert_close(2 * (2 / 3) * (1 / 3), 4 / 9)
    print(f"{cases + 1} checks passed (bound state, spectrum, rates, and energy).")
    print("At g/J=0.5, one unread sharp event releases 4/9 of preparations.")


if __name__ == "__main__":
    main()
