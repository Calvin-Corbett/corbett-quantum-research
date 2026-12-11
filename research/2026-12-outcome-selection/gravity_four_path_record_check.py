"""Verify the weak four-path radiation witness and conclusive readout rates."""

import math

import mpmath as mp
import numpy as np
from scipy.integrate import quad


LABELS = np.array([0, 1, -1, 1j])
CLASSICAL_FACTOR = 160


def projectors():
    centered = np.eye(4) - np.ones((4, 4)) / 4
    direction = centered @ LABELS
    excluded = centered - np.outer(direction, direction.conj()) / np.vdot(direction, direction)
    return centered, excluded


def outer_kernel(amplitudes):
    squared_norms = np.sum(abs(amplitudes)**2, axis=1)
    return amplitudes @ amplitudes.conj().T - (squared_norms[:, None] + squared_norms[None, :]) / 2


def check_witness():
    centered, excluded = projectors()
    constraints = np.array([[-1, 0.5, 0.5, 0], [-1, -0.5j, 0.5j, 1]])
    np.testing.assert_allclose(constraints @ excluded, constraints, atol=1e-12)

    rng = np.random.default_rng(125)
    phases = rng.uniform(-np.pi, np.pi, (4, 20000))
    phases[:, :10000] *= 1e-8
    classical = np.exp(1j * phases)
    centered_power = np.sum(abs(centered @ classical)**2, axis=0)
    excluded_power = np.sum(abs(excluded @ classical)**2, axis=0)
    assert np.all(centered_power <= CLASSICAL_FACTOR * excluded_power)

    count = 0.0005
    kernel = outer_kernel(LABELS[:, None])
    # Both projectors annihilate the all-ones matrix.
    difference = np.expm1(count * kernel)
    score = np.trace((centered / CLASSICAL_FACTOR - excluded) @ difference).real / 4
    assert score > 0
    matched_gaussian = np.expm1(count * kernel.real)
    assert np.trace((centered / CLASSICAL_FACTOR - excluded) @ matched_gaussian).real < 0
    np.testing.assert_allclose(abs(1 + difference), 1 + matched_gaussian)
    print(f"At mean occupation {count:g}, quantum-only score={score:.7g}; matched phase noise obeys the bound")


def coherent_gram(count, eta, impurity):
    primary = mp.matrix([0, 1, -1, eta * mp.j])
    kernel = primary * primary.H
    kernel[3, 3] += impurity
    gram = mp.matrix(4)
    for j in range(4):
        for k in range(4):
            gram[j, k] = mp.exp(count * (kernel[j, k] - (kernel[j, j] + kernel[k, k]) / 2))
    return gram


def conclusive_bounds(gram):
    full_det = mp.re(mp.det(gram))
    single_label = []
    for label in range(4):
        remaining = [index for index in range(4) if index != label]
        minor = mp.matrix([[gram[j, k] for k in remaining] for j in remaining])
        single_label.append(full_det / mp.re(mp.det(minor)))
    eigenvalues, eigenvectors = mp.eighe(gram)
    uniform = eigenvalues[0]
    mean_bound = uniform / (4 * min(abs(eigenvectors[j, 0])**2 for j in range(4)))
    return uniform, single_label, mean_bound


def check_conclusive_rates():
    with mp.workdps(120):
        count = mp.mpf('1e-12')
        gram = coherent_gram(count, mp.mpf(1), mp.mpf(0))
        uniform, individual, mean_bound = conclusive_bounds(gram)
        assert mp.almosteq(uniform / count**3, mp.mpf(1) / 9, rel_eps=mp.mpf('1e-10'))
        for value, product_norm in zip(individual, [1, 8, 8, 4], strict=True):
            assert mp.almosteq(value / count**3, mp.mpf(product_norm) / 6, rel_eps=mp.mpf('1e-10'))
        assert mp.almosteq(mean_bound / count**3, mp.mpf(1) / 3, rel_eps=mp.mpf('1e-10'))
        print(f"Single-mode uniform success / occupation^3 = {mp.nstr(uniform / count**3, 10)}")


def radiation_benchmark():
    gravitational_constant = 6.67430e-11
    reduced_planck_constant = 1.054571817e-34
    light_speed = 299792458
    mass = 0.001
    lever = 0.01
    movement = 1e-9
    frequency = 1000
    carrier = 2 * math.pi * frequency
    dimensionless_carrier = 14
    envelope = dimensionless_carrier / carrier
    tensor_norm_squared = 8 / 3 * (mass * lever * movement)**2
    a = dimensionless_carrier
    positive = quad(lambda x: x**5 * math.exp(-(x-a)**2), 0, 50, epsabs=1e-12)[0]
    negative = math.exp(-a*a) * quad(lambda x: x**5 * math.exp(-x*x-2*a*x), 0, 3, epsabs=1e-14)[0]
    cross = math.exp(-a*a)
    impurity = 4 * (positive * negative - cross**2) / ((positive + negative)**2 - 4 * cross**2)
    integral = math.pi / (2 * envelope**4) * (positive + negative + 2 * cross)
    occupation = gravitational_constant * tensor_norm_squared * integral / (
        5 * math.pi * reduced_planck_constant * light_speed**5
    )
    assert 1e-32 < occupation < 1e-29
    assert 0 < impurity < occupation**2 * 1e-12
    with mp.workdps(260):
        count = mp.mpf(occupation)
        orthogonal_fraction = mp.mpf(impurity)
        eta = mp.sqrt(1 - orthogonal_fraction)
        gram = coherent_gram(count, eta, orthogonal_fraction)
        uniform, individual, mean_bound = conclusive_bounds(gram)
        assert mp.almosteq(uniform / count**3, mp.mpf(1) / 9, rel_eps=mp.mpf('1e-10'))
        assert mp.almosteq(mean_bound, max(individual) / 4, rel_eps=mp.mpf('1e-10'))
        print(f"Quadrupole benchmark: mean count={occupation:.5g}, orthogonal mode fraction={impurity:.5g}")
        print(f"Uniform conclusive probability={mp.nstr(uniform, 5)}, maximum mean <= {mp.nstr(mean_bound, 5)}")


def main():
    check_witness()
    check_conclusive_rates()
    radiation_benchmark()


if __name__ == '__main__':
    main()
