"""Verify the mirror source, radiative occupations and event comparison."""

from math import exp, expm1, factorial, pi, sqrt

import numpy as np
from numpy.testing import assert_allclose
from scipy.integrate import quad


G = 6.67430e-11
C = 299792458
HBAR = 1.054571817e-34


def check_recoil_moments():
    axis = np.array([0, 0, 1])
    identity = np.eye(3)
    stf2 = np.outer(axis, axis) - identity / 3
    stf3 = np.einsum("i,j,k->ijk", axis, axis, axis)
    stf3 = stf3 - (np.einsum("i,jk->ijk", axis, identity)
                   + np.einsum("j,ik->ijk", axis, identity)
                   + np.einsum("k,ij->ijk", axis, identity)) / 5
    assert_allclose(np.trace(stf2), 0, atol=1e-15)
    assert_allclose(np.einsum("iik->k", stf3), 0, atol=1e-15)
    assert_allclose([np.sum(stf2**2), np.sum(stf3**2)], [2 / 3, 2 / 5])
    for m, total, gap, x in ((0.42, 3, 4, 0.25), (1.0, 3.2, 4.7, 1.3)):
        masses = np.array([m, total / 2, total / 2])
        expected_second = total * gap**2 + m * (1 + m / total) * x**2
        expected_third = m * (1 - (m / total)**2) * x**3 - 3 * m * gap**2 * x
        for sign in (1, -1):
            positions = np.array([sign * x, gap - sign * m * x / total,
                                  -gap - sign * m * x / total])
            assert_allclose(masses @ positions, 0, atol=1e-13)
            assert_allclose(masses @ positions**2, expected_second)
            assert_allclose(masses @ positions**3, sign * expected_third)
    print("Mirroring preserves the recoil quadrupole and reverses the mass octupole.")


def verify_radiation_integrals():
    # Dimensionless frequency before restoring the powers of T.
    quadrupole = quad(lambda omega: omega**5 * exp(-omega**2 / 2), 0, np.inf)[0]
    assert_allclose(quadrupole, 8)
    for linear, cubic in ((1.0, 0), (0, 1.0), (-0.8, 0.54), (-1.0, 0.00013)):
        def spectrum(omega):
            field = (linear * exp(-omega**2 / 2)
                     + (cubic / sqrt(3)) * exp(-omega**2 / 6))
            return omega**7 * field**2

        integrated = quad(spectrum, 0, np.inf)[0]
        formula = 3 * (linear**2 + 81 * linear * cubic / (8 * sqrt(3)) + 27 * cubic**2)
        assert_allclose(integrated, formula, atol=1e-10)
    print("Flux spectra reproduce the quadrupole and octupole occupations.")


def direct_example():
    small_mass, recoil_mass, radius, motion, duration = 1e-14, 1e-12, 50e-6, 1e-6, 1e-3
    q = small_mass * (1 + small_mass / recoil_mass) * motion**2
    x = -3 * small_mass * radius**2 * motion
    y = small_mass * (1 - (small_mass / recoil_mass)**2) * motion**3
    shared = 16 * G * q**2 / (15 * HBAR * C**5 * duration**4)
    difference = (16 * G * (x**2 + 81 * x * y / (8 * sqrt(3)) + 27 * y**2)
                  / (315 * HBAR * C**7 * duration**6))
    unambiguous = -expm1(-difference / 2)
    print(f"direct common quadrupole occupation: {shared:.9g}")
    print(f"direct odd differential occupation: {difference:.9g}")
    print(f"direct maximum exact radiation label fraction: {unambiguous:.9g}")


def coherent_state(amplitude, dimension=40):
    return exp(-abs(amplitude)**2 / 2) * np.array(
        [amplitude**n / sqrt(factorial(n)) for n in range(dimension)]
    )


def check_event_test():
    differential = 0.08
    for shared_count in (0.0, 1.0, 2.0):
        even_field = coherent_state(sqrt(shared_count))
        odd_field = sqrt(differential) / 2
        plus = np.kron(even_field, coherent_state(odd_field))
        minus = np.kron(even_field, coherent_state(-odd_field))
        assert_allclose(np.vdot(plus, plus), 1, atol=1e-13)
        assert_allclose(abs(plus)**2, abs(minus)**2, atol=1e-14)

        # Source projection at a count kills coherences in each occupied
        # sector. The vacuum amplitude on each branch remains coherent.
        ordinary = (1 + np.vdot(minus, plus).real) / 2
        first_count = (1 + (plus[0] * minus[0].conjugate()).real) / 2
        assert_allclose(ordinary, (1 + exp(-differential / 2)) / 2, atol=1e-13)
        assert_allclose(first_count, (1 + exp(-shared_count - differential / 4)) / 2)
        print(f"shared occupation={shared_count:g}: ordinary fidelity={ordinary:.9f}, "
              f"first-count projection ceiling={first_count:.9f}")
    for efficiency in (0.0, 0.35, 1.0):
        # A passive loss splitter factorizes the collected and lost coherent
        # states. A number-parity phase flip aligns the collected part only.
        kept_plus = coherent_state(sqrt(efficiency) * odd_field)
        kept_minus = coherent_state(-sqrt(efficiency) * odd_field)
        lost_plus = coherent_state(sqrt(1 - efficiency) * odd_field)
        lost_minus = coherent_state(-sqrt(1 - efficiency) * odd_field)
        sign = (-1)**np.arange(len(kept_plus))
        restored = np.vdot(kept_minus, sign * kept_plus) * np.vdot(lost_minus, lost_plus)
        assert_allclose(restored, exp(-(1 - efficiency) * differential / 2), atol=1e-13)
    print("Odd-mode number parity recovers the collected field coherence.")


def check_fixed_ramps():
    # A linear difference moment with two opposite fixed Gaussian ramps.
    # Only their separation changes. Its derivative has spectral envelope
    # exp(-omega**2/2) times the interference factor.
    for power in (3, 5):
        def spectral_weight(omega):
            return omega**power * exp(-omega**2)

        single_ramp = quad(spectral_weight, 0, 12)[0]
        for separation in (2, 5, 12, 40):
            cross = quad(spectral_weight, 0, 12, weight="cos", wvar=separation)[0]
            closed = 2 * (single_ramp - cross)
            assert 0 <= closed <= 4 * single_ramp
        assert_allclose(closed / single_ramp, 2, atol=5e-5)
    print("Separating two fixed ramps keeps the total radiative occupation bounded.")


if __name__ == "__main__":
    check_recoil_moments()
    verify_radiation_integrals()
    direct_example()
    check_event_test()
    check_fixed_ramps()
    print("All mirror-graviton first-event checks passed.")
