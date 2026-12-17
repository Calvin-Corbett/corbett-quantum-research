"""Check the finite-pulse redshift receiver and its time-conditioned echo."""

from math import cos, exp, expm1, hypot, pi, sqrt

import numpy as np
from numpy.polynomial.legendre import leggauss
from numpy.testing import assert_allclose
from scipy.integrate import quad, solve_ivp


def evolve_survival(rate, length, initial):
    solution = solve_ivp(
        lambda time, survival: -rate(time) * survival,
        (0, length), [initial], rtol=1e-12, atol=1e-14, dense_output=True,
    )
    assert solution.success
    return lambda time: solution.sol(time)[0]


def wavepacket(rate, survival, left, right, omega, delay):
    points, weights = leggauss(24)
    times = left + (points + 1) * (right - left) / 2
    time_measure = weights * (right - left) / 2
    mass = rate(times) * survival(times) * time_measure
    phases = omega * (times + delay) / 2
    return np.sqrt(mass[:, None]) * np.exp(1j * phases[:, None] * np.array([-1, 1]))


def emission_gram(wave):
    return wave.conj().T @ wave


def exact_fraction(gram):
    return np.linalg.eigvalsh(gram)[0]


def corrected_block(wave):
    # In the correlated |00>, |11> basis of source and reference, trace
    # out the unresolved temporal modes, then remove the phase of the bin.
    state = wave.T @ wave.conj() / 2
    correction = np.diag([np.exp(-1j * np.angle(state[0, 1])), 1])
    return correction @ state @ correction.conj().T


def check_phase_arc():
    rng = np.random.default_rng(531702)
    for width in (0.09, pi / 2, pi):
        for _ in range(20):
            phases = rng.uniform(0.0, width, 64)
            weights = rng.random(phases.size)
            weights /= weights.sum()
            assert abs(weights @ np.exp(1j * phases)) >= cos(width / 2) - 1e-14
        endpoint_waves = np.exp(0.5j * np.outer([0, width], [-1, 1])) / sqrt(2)
        assert_allclose(exact_fraction(emission_gram(endpoint_waves)),
                        1 - cos(width / 2), atol=1e-14)


def check_bounded_release(omega, rate_limit, length, show=False):
    half_turn = pi / omega
    mass_factor = -expm1(-rate_limit * length)
    early_mass = mass_factor / (1 + mass_factor)

    def early_rate(t):
        value = (1 - early_mass) * np.exp(-rate_limit * t)
        return rate_limit * value / (early_mass + value)

    def late_rate(t):
        return rate_limit

    assert np.max(early_rate(np.linspace(0, length, 100))) <= rate_limit
    early_survival = evolve_survival(early_rate, length, 1)
    later_initial = early_survival(length)
    late_survival = evolve_survival(late_rate, length, later_initial)
    early = wavepacket(early_rate, early_survival, 0, length, omega, 0)
    late = wavepacket(late_rate, late_survival, 0, length, omega, half_turn)
    estimate = 2 * early_mass
    gram = emission_gram(np.vstack((early, late)))
    assert_allclose(gram, estimate * np.eye(2), atol=2e-12)
    assert_allclose(late_survival(length) + estimate, 1.0, atol=2e-12)
    assert_allclose(np.diag(emission_gram(early)), early_mass, atol=2e-12)
    assert_allclose(np.diag(emission_gram(late)), early_mass, atol=2e-12)
    coherent = exact_fraction(gram)
    tagged = exact_fraction(emission_gram(early)) + exact_fraction(emission_gram(late))
    assert tagged <= estimate * (1 - cos(omega * length / 2)) + 1e-12

    finer = 0
    for index in range(12):
        left, right = np.array([index, index + 1]) * length / 12
        for rate, survival, shift in ((early_rate, early_survival, 0),
                                      (late_rate, late_survival, half_turn)):
            gram_part = emission_gram(wavepacket(rate, survival, left, right, omega, shift))
            finer += exact_fraction(gram_part)
    assert 0 <= finer < tagged

    ready_phase = omega * (half_turn + length) / 2
    retained = sqrt(late_survival(length)) * np.exp(1j * ready_phase * np.array([[-1, 1]]))
    ordinary = corrected_block(retained) + corrected_block(early) + corrected_block(late)
    projected = (corrected_block(retained)
                 + np.diag(np.diag(corrected_block(early) + corrected_block(late))))
    bell = np.ones(2) / sqrt(2)
    fidelities = [float(np.real(bell @ state @ bell)) for state in (ordinary, projected)]
    assert_allclose(fidelities, [1 - tagged / 2, 1 - estimate / 2], atol=2e-12)

    if show:
        print(f"two-window all-trial emission probability: {estimate:.12f}")
        print(f"coherent exact-report probability: {coherent:.12f}")
        print(f"exact-report probability with window copied: {tagged:.12f}")
        print(f"exact-report probability after finer time reads: {finer:.12f}")
        print(f"ordinary time-conditioned Bell fidelity: {fidelities[0]:.12f}")
        print(f"first-emission selection Bell fidelity: {fidelities[1]:.12f}")


def check_constant_rate_and_gravity():
    omega = 0.73
    for rate in (0.35, 1, 4):
        real = quad(lambda t: rate * exp(-rate * t) * np.cos(omega * t), 0, np.inf)[0]
        imaginary = quad(lambda t: rate * exp(-rate * t) * np.sin(omega * t), 0, np.inf)[0]
        assert_allclose(abs(real + 1j * imaginary), rate / hypot(rate, omega), atol=1e-9)

    g = 6.67430e-11
    c = 299792458
    omega = 2 * pi * 5e14 * g * 90e-6 * abs(1 / 0.002 - 1 / 0.004) / c**2
    years_to_half_turn = pi / omega / (365.25 * 86400)
    # Algebraically equivalent to 1 - rate / hypot(rate, omega) without
    # catastrophic cancellation at tiny frequency differences.
    rate = 1e6
    norm = hypot(rate, omega)
    exact = omega**2 / (norm * (norm + rate))
    print(f"direct redshift splitting (radians per second): {omega:.9g}")
    print(f"direct redshift half-turn (years): {years_to_half_turn:.9g}")
    print(f"direct unshaped exact-report probability: {exact:.9g}")


if __name__ == "__main__":
    check_phase_arc()
    check_bounded_release(1, 4, 0.25, show=True)
    for parameters in ((0.6, 3, 0.32), (2, 0.4, 0.1), (1.3, 10, 0.5)):
        check_bounded_release(*parameters)
    check_constant_rate_and_gravity()
    print("All redshift emission-time checks passed.")
