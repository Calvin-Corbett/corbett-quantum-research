"""Validate the smeared-mass heating bound and the two-mode phase/occupation test."""

from math import comb, factorial, pi

import numpy as np
from scipy.constants import G, electron_volt, hbar
from scipy.special import eval_laguerre, roots_laguerre


def test_spatial_kernel():
    cells, points = 4, 64
    stride = points // cells
    sigma = 0.23
    wave = 2 * pi / cells
    normalized_impulses = stride**3
    mass = np.zeros((points, points, points))
    mass[::stride, ::stride, ::stride] = normalized_impulses
    field = mass * np.sqrt(2) * np.cos(wave * np.arange(points)[:, None, None] / stride)
    k = 2 * pi * np.fft.fftfreq(points, d=1 / stride)
    wavevectors = np.meshgrid(k, k, k, indexing="ij", sparse=True)
    squared = sum(component**2 for component in wavevectors)
    smoothing = np.exp(-sigma**2 * squared / 2)
    density = np.fft.ifftn(np.fft.fftn(mass) * smoothing).real
    smoothed_field = np.fft.fftn(field) * smoothing / points**3
    reciprocal = np.arange(-6, 7)
    aliases = list(np.meshgrid(*[2*pi*reciprocal]*3, indexing="ij", sparse=True))
    aliases[0] = aliases[0] + wave
    alias_squared = sum(component**2 for component in aliases)
    assert abs(np.mean(field**2) / normalized_impulses - 1) < 1e-14
    results = []
    for direction in (0, 1):
        fraction = np.divide(wavevectors[direction]**2, squared,
                             out=np.zeros_like(squared), where=squared > 0)
        measured = np.sum(fraction * abs(smoothed_field)**2)
        expected = np.sum(aliases[direction]**2 / alias_squared * np.exp(-sigma**2 * alias_squared))
        assert abs(measured - expected) < 2e-13
        assert measured <= density.max()
        results.append(measured)
    print(f"Discrete lattice longitudinal/transverse factors: {results[0]:.8f}, {results[1]:.8f}")


def conditional_coherence(number, added_quanta):
    polynomial = sum(comb(number, j)**2 * added_quanta**(2*j) for j in range(number + 1))
    total = polynomial + added_quanta**(2 * number)
    cross = (1 + added_quanta)**(-2 * number - 2)
    return cross * total, 1 / total, cross


def test_rotating_diffusion():
    x, weight = roots_laguerre(28)
    for number in (1, 2, 4, 8):
        for added_quanta in (0.002, 0.08, 0.32, 1.27):
            inverse_scale = added_quanta / (1 + added_quanta)
            phase_polynomial = eval_laguerre(number, x * inverse_scale)
            vacuum = 1 / (1 + added_quanta)
            cross_factor = vacuum * (weight @ phase_polynomial)
            staying_excited = vacuum * (weight @ phase_polynomial**2)
            flipping = vacuum * (weight @ ((x * inverse_scale)**number / factorial(number)))
            acceptance = staying_excited * vacuum + flipping**2
            expected_acceptance, expected_conditional, expected_cross = conditional_coherence(number, added_quanta)
            assert abs(cross_factor**2 - expected_cross) < 2e-14
            assert abs(acceptance - expected_acceptance) < 2e-14
            assert abs(cross_factor**2 / acceptance - expected_conditional) < 2e-13
    small = 1e-5
    _, contrast, _ = conditional_coherence(2, small)
    assert abs((1 - contrast) / small**2 - 4) < 2e-6
    print("Two-mode contrast and count rates verified by direct Gaussian displacement averages")


def acoustic_scale():
    lattice_parameter = 5.431020511e-10
    smoothing = 4.5e-10
    silicon_density = 2329.0
    multiplier = 2 * pi**2 * (smoothing / lattice_parameter)**2
    # Bound all nonzero reciprocal terms by a geometric series in each coordinate.
    first = np.exp(-multiplier)
    density_ratio = (1 + 2 * first / (1 - first))**3
    density_limit = silicon_density * density_ratio
    mode_frequency = 3e9
    heating_limit = G * density_limit / mode_frequency
    hot_budget = 0.8 * electron_volt
    minimum_omega = 2 * pi * 1e9
    acoustic_decay_cap = 16 * pi * G * density_limit * hot_budget / (hbar * minimum_omega**2)
    print(f"Smoothed silicon density ratio bound: {density_ratio:.9f}")
    print(f"3 GHz single-mode heating ceiling: {heating_limit:.6e} phonons/s")
    print(f"2-phonon unconditioned coherence loss in 1 ns, leading term: {6*heating_limit*1e-9:.6e}")
    print(f"Classical strain dephasing rate bound, 0.8 eV with a 1 GHz floor: {acoustic_decay_cap:.6e} /s")
    print(f"Direct diffusion needed for 90% unconditioned two-phonon fringe loss: {10**(1/6)-1:.6f} phonons/mode")


if __name__ == "__main__":
    test_spatial_kernel()
    test_rotating_diffusion()
    acoustic_scale()
