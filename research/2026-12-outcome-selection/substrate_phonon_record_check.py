"""Check geometric acoustic decoherence and the fixed-spectrum counterexample."""

from math import exp, log, pi, sqrt

import numpy as np
from scipy.constants import electron_volt, hbar, k as boltzmann
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import j1, zeta


ZETA_THREE = zeta(3, 1)
MEAN_SPECTRAL_ENERGY = pi**4 / (30 * ZETA_THREE)


def lambertian_record_fraction(separation):
    """Calculate one minus the lateral translation overlap for a Planck number spectrum."""
    terms = np.arange(1, 8001, dtype=float)
    difference = -np.expm1(-1.5 * np.log1p((separation / terms)**2))
    result = np.sum(difference / terms**3) / ZETA_THREE
    tail = 3 * separation**2 / (8 * terms[-1]**4 * ZETA_THREE)
    return result, tail


def angular_quadrature(spatial_phase):
    return quad(lambda x: 2 * sqrt(1 - x*x) * np.cos(spatial_phase * x) / pi,
                -1, 1, epsabs=3e-13)[0]


def planck_quadrature(separation):
    def integral(x):
        angle = separation * x
        overlap = 2 * j1(angle) / angle if angle else 1
        return x*x * (1 - overlap) / np.expm1(x) / (2 * ZETA_THREE)

    return quad(integral, 0, 65, epsabs=2e-12, epsrel=2e-12, limit=500)[0]


def check_angular_spectrum():
    for phase in (0, 0.013, 0.74, 2.8, 7, 17):
        expected = 2 * j1(phase) / phase if phase else 1
        assert abs(angular_quadrature(phase) - expected) < 2e-12
    for separation in (0, 0.0003, 0.2, 1.7, 4.2, 10.9, 22.0):
        loss, tail = lambertian_record_fraction(separation)
        assert abs(loss - planck_quadrature(separation)) <= tail + 2e-11


def check_total_momentum():
    modes = np.arange(3)
    # Both states have two phonons and the same complete one-particle density matrix.
    balanced_pair = np.array([0.0, 1.0, 0.0])
    correlated_pair = np.array([1.0, 0.0, 1.0]) / sqrt(2)
    number_operator = np.diag(modes)
    mode_transfer = np.diag(np.sqrt(modes[1:] * (3 - modes[1:])), k=1)
    translation = np.diag(np.exp(1j * (2*modes - 2) * pi / 4))
    for state, expected in ((balanced_pair, 1), (correlated_pair, 0)):
        assert abs(np.vdot(state, state) - 1) < 1e-14
        assert abs(np.vdot(state, number_operator @ state) - 1) < 1e-14
        assert abs(np.vdot(state, mode_transfer @ state)) < 1e-14
        overlap = np.vdot(state, translation @ state)
        assert abs(overlap - expected) < 1e-14
        # Reading the momentum and correcting the corresponding phase restores all terms.
        conditional = state.conj() * (translation @ state)
        assert abs(np.sum(abs(conditional)) - 1) < 1e-14


def check_sharp_energy_bounds():
    root = brentq(lambda x: x * np.sin(x) - (1 - np.cos(x)), pi/2, pi)
    constant = (1 - np.cos(root)) / root
    test_points = np.linspace(1e-5, 12, 10_000)
    assert np.all((1 - np.cos(test_points)) / test_points <= constant + 1e-12)
    for budget in (0.001, 0.21, 0.82, 1 / constant):
        weight = budget / root
        assert abs((1 - weight) + weight * np.cos(root) - (1 - constant * budget)) < 1e-14
    print(f"Sharp mean-energy slope {constant:.9f}, tangent location {root:.9f}")


def print_hotspot_example():
    temperature, sound_speed = 10.0, 6000.0
    mean_energy = MEAN_SPECTRAL_ENERGY * boltzmann * temperature
    gaussian_budget = sqrt(2 * log(1/0.9)) * hbar / 50e-9
    print(f"Illustrative mean phonon energy {mean_energy/electron_volt*1e3:.6f} meV")
    print(f"At 50 nm, momentum error for 90% feed-forward visibility {gaussian_budget:.6e} kg m/s")
    print("Distance nm | single-phonon overlap loss | 90% loss energy meV | visibility at 10 meV")
    for distance in (1, 5, 10, 20, 50, 100):
        scale = distance * 1e-9 * boltzmann * temperature / (hbar * sound_speed)
        fraction, _ = lambertian_record_fraction(scale)
        threshold = log(10) * mean_energy / fraction
        visibility = exp(-0.010 * electron_volt * fraction / mean_energy)
        print(f"{distance:11d} | {fraction:26.9f} | {threshold/electron_volt*1e3:18.6f} | {visibility:.6f}")


if __name__ == "__main__":
    check_angular_spectrum()
    check_total_momentum()
    check_sharp_energy_bounds()
    print_hotspot_example()
