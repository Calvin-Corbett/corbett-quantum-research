"""Weighted current and first-count convergence with a genuine Coulomb pole."""

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.sparse import diags, kronsum
from scipy.sparse.linalg import expm_multiply


HORIZON = 0.035


def smooth_step(value):
    clipped = np.clip(value, 1e-12, 1.0 - 1e-12)
    return np.exp(-1 / clipped) / (np.exp(-1 / clipped) + np.exp(-1 / (1 - clipped)))


def coulomb(radius):
    return -(1 - smooth_step((radius - 0.23) / 0.14)) / radius


def cell_potential(coordinates, spacing):
    nodes, weights = leggauss(6)
    values = np.zeros(coordinates[0].shape)
    for i, x in enumerate(nodes):
        for j, y in enumerate(nodes):
            for k, z in enumerate(nodes):
                shifts = (x, y, z)
                radius = np.sqrt(sum(
                    (((grid + spacing * shift / 2 + 0.5) % 1) - 0.5) ** 2
                    for grid, shift in zip(coordinates, shifts)
                ))
                values += weights[i] * weights[j] * weights[k] * coulomb(radius) / 8

    # Split the central cube by its six faces and integrate the radial scale
    # analytically. Its mean is 3/a times the integral on the unit square.
    nodes, weights = leggauss(24)
    points = (nodes + 1) / 2
    face = np.sqrt(1 + points[:, None] ** 2 + points[None, :] ** 2)
    central = 3 * np.sum(weights[:, None] * weights[None, :] / face) / 4
    values[0, 0, 0] = -central / spacing
    return values


def create_grid(size):
    spacing = 1 / size
    axis = (np.arange(size) / size + 0.5) % 1 - 0.5
    grids = np.meshgrid(axis, axis, axis, indexing="ij")
    x, y, z = grids
    radius = np.sqrt(x**2 + y**2 + z**2)
    potential = cell_potential(grids, spacing)
    bump = smooth_step((radius - 0.05) / 0.20)
    rates = np.stack((
        (0.6 + 0.5 * bump * np.sin(2 * np.pi * x)) ** 2,
        (0.7 - 0.4 * bump * np.cos(2 * np.pi * y)) ** 2,
    )).reshape(2, -1)
    wave = bump * (1 + 0.25 * np.cos(2 * np.pi * y)) * np.exp(2j * np.pi * x)
    wave = wave.ravel()
    wave /= np.sqrt(spacing**3 * np.vdot(wave, wave).real)

    second = (diags([1., -2., 1.], [-1, 0, 1], shape=(size, size), format="csr")
              + diags([1., 1.], [1 - size, size - 1], shape=(size, size), format="csr"))
    laplacian = kronsum(second, kronsum(second, second, format="csr"), format="csr")
    hamiltonian = -laplacian / (2 * spacing**2) + diags(potential.ravel(), format="csr")
    return hamiltonian, rates, wave, potential


def cell_record(hamiltonian, rates, wave, spacing, cells):
    step = HORIZON / cells
    unitary_generator = -1j * step * hamiltonian
    trace = unitary_generator.diagonal().sum()
    no_count = np.sqrt(1 - step * rates.sum(axis=0))
    totals = np.zeros(len(rates))
    for _ in range(cells):
        before = expm_multiply(unitary_generator, wave, traceA=trace)
        totals += step * spacing**3 * (rates @ np.abs(before) ** 2)
        wave = no_count * before
    survival = spacing**3 * np.vdot(wave, wave).real
    np.testing.assert_allclose(survival + totals.sum(), 1, atol=5e-12)
    return totals, wave


def continuous_grid_record(hamiltonian, rates, wave, spacing):
    generator = -1j * hamiltonian - diags(rates.sum(axis=0) / 2, format="csr")
    history = expm_multiply(generator, wave, start=0, stop=HORIZON, num=41)
    intensities = spacing**3 * (np.abs(history) ** 2 @ rates.T)
    totals = HORIZON / 120 * (intensities[0] + intensities[-1]
                             + 4 * intensities[1:-1:2].sum(axis=0)
                             + 2 * intensities[2:-1:2].sum(axis=0))
    return totals, history[-1]


def drift_current(wave, size):
    spacing = 1 / size
    wave = wave.reshape((size,) * 3)
    density = np.abs(wave) ** 2
    currents = []
    for axis in range(3):
        forward = (np.roll(wave, -1, axis=axis) - wave) / spacing
        backward = (wave - np.roll(wave, 1, axis=axis)) / spacing
        out = np.maximum((wave.conj() * forward).imag, 0)
        inward = np.maximum(-(wave.conj() * backward).imag, 0)
        current = out - inward
        squared_drift = np.divide(current**2, density, out=np.zeros_like(density), where=density > 0)
        assert squared_drift.sum() <= 2 * np.sum(np.abs(forward) ** 2) + 1e-10
        currents.append(current)
    return np.stack(currents)


def tagged_count_slope(wave, rate, size):
    spacing = 1 / size
    axis = np.arange(size) * spacing
    coordinates = np.meshgrid(axis, axis, axis, indexing="ij")
    center = (0.26, 0.80, 0.06)
    distance = np.sqrt(sum(
        (((grid - coordinate + 0.5) % 1) - 0.5) ** 2
        for grid, coordinate in zip(coordinates, center)
    ))
    patch = 1 - smooth_step((distance - 0.03) / 0.11)
    density = np.abs(wave.reshape((size,) * 3)) ** 2
    stream = patch * density**2 / 2
    rate = rate.reshape(density.shape)

    def derivative(field, direction):
        return (np.roll(field, -1, axis=direction) - np.roll(field, 1, axis=direction)) / (2 * spacing)

    current = (derivative(stream, 1), -derivative(stream, 0))
    difference = current[0] * derivative(rate, 0) + current[1] * derivative(rate, 1)
    passive_tag = (1 + np.tanh(difference)) / 2
    untagged = spacing**3 * difference.sum()
    tagged = spacing**3 * (passive_tag * difference).sum()
    # The centered differences commute and obey periodic summation by parts.
    assert abs(untagged) < 1e-13
    assert tagged > 0
    return untagged, tagged


def main():
    fine = 48
    hamiltonian, rates, wave, _ = create_grid(fine)
    untagged, tagged = tagged_count_slope(wave, rates[0], fine)
    print(f"first-count slope difference, untagged {untagged:.2e}, passive tag {tagged:.8f}")
    expected, final = continuous_grid_record(hamiltonian, rates, wave, 1 / fine)
    reference = drift_current(final, fine)
    print("fine-grid first count:", ", ".join(f"{value:.9f}" for value in expected))
    print("sites cells |V(0)| ||V||2 first-count-error current-L1-error")
    errors = []
    for size, cells in ((10, 9), (16, 16), (24, 35), (32, 52)):
        hamiltonian, rates, wave, potential = create_grid(size)
        actual, final = cell_record(hamiltonian, rates, wave, 1 / size, cells)
        current = drift_current(final, size)
        # Compare piecewise constant fields on the common refinement, with
        # each index assigned to its nearest grid center periodically.
        common = 2 * np.lcm(size, fine)
        axis = (np.arange(common) + 0.5) / common
        coarse_index = np.floor(axis * size + 0.5).astype(int) % size
        fine_index = np.floor(axis * fine + 0.5).astype(int) % fine
        difference = 0.0
        for a, b in zip(coarse_index, fine_index):
            coarse_slice = current[:, a][:, coarse_index][:, :, coarse_index]
            fine_slice = reference[:, b][:, fine_index][:, :, fine_index]
            difference += np.abs(coarse_slice - fine_slice).sum() / common**3
        first_error = np.abs(actual - expected).max()
        errors.append((first_error, difference))
        print(f"{size:5d} {cells:5d} {abs(potential[0,0,0]):7.2f} "
              f"{np.linalg.norm(potential) / size**1.5:7.4f} {first_error:17.8f} {difference:16.8f}")
    assert errors[-1][0] < errors[0][0] / 2
    assert errors[-1][1] < errors[0][1] / 2


if __name__ == "__main__":
    main()
