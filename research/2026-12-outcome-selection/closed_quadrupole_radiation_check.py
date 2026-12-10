"""Check the radiation cost of an axial quadrupole pulse."""

import numpy as np
from scipy.constants import G, c, hbar
from scipy.integrate import quad
from scipy.special import beta, gamma, jv


def integral_weight(power):
    return beta(0.5, power + 1)


def fourier_pulse(omega, power):
    if omega == 0:
        return integral_weight(power)
    order = power + 0.5
    return np.sqrt(np.pi) * gamma(power + 1) * (2 / omega)**order * jv(order, omega)


def bessel_coefficient(power):
    order = power + 0.5
    exponent = 2 * power - 4
    moment = (gamma(exponent) * gamma(order + (1 - exponent) / 2)
              / (2**exponent * gamma((exponent + 1) / 2)**2
                 * gamma(order + (1 + exponent) / 2)))
    return np.pi * gamma(power + 1)**2 * 2**(2 * order) * moment


def check():
    checks = 0
    for power in (2.5, 3, 3.5, 4):
        area = quad(lambda x: (1-x*x)**power, -1, 1)[0]
        assert np.isclose(area, integral_weight(power))
        checks += 1
        for omega in (0, 0.2, 1, 3, 7):
            direct = quad(lambda x: np.cos(omega*x) * (1-x*x)**power, -1, 1)[0]
            assert np.isclose(direct, fourier_pulse(omega, power), atol=2e-10)
            checks += 1
        cutoff = 1600
        integral = quad(lambda w: w**5 * fourier_pulse(w, power)**2, 0, cutoff,
                        limit=1600, epsabs=1e-5)[0]
        exponent = 2 * power - 4
        asymptotic_tail = (gamma(power + 1)**2 * 2**(2 * power + 1)
                           / (exponent * cutoff**exponent))
        assert np.isclose(integral + asymptotic_tail, bessel_coefficient(power), rtol=2e-6)
        checks += 1

    for power, coefficient in ((2.5, 24576), (3, 29400)):
        normalized = 2**6 * bessel_coefficient(power) / integral_weight(power)**2
        assert np.isclose(normalized, coefficient)
        checks += 1

    # Verify stationarity of the compact-support minimizer independently
    # against smoother test shapes that do not vanish identically.
    for power in (3, 4, 5):
        cutoff = 2200
        actual = quad(lambda w: w**5 * fourier_pulse(w, 2.5) * fourier_pulse(w, power),
                      0, cutoff, limit=2200, epsabs=2e-6)[0]
        numerator = (gamma(3.5) * gamma(power + 1) * 2**(power + 3.5)
                     * np.cos(np.pi * (power - 2.5) / 2))
        exponent = power - 1.5
        tail = numerator / (exponent * cutoff**exponent)
        assert np.isclose(actual + tail, 120*np.pi*integral_weight(power), rtol=1e-6)
        checks += 1

    for duration in (0.3, 1, 3.7):
        for impulse in (-0.3, 0.4, 2):
            amplitude = 35 * impulse / (16 * duration)
            scaled_second = quad(lambda x: amplitude**2 * (1-x*x)**6,
                                 -1, 1)[0] * duration / 2
            scaled_third = quad(lambda x: (72*x - 120*x**3)**2, -1, 1)[0]
            scaled_third *= amplitude**2 * (2/duration)**5
            assert np.isclose(scaled_second, (4900/3003) * impulse**2 / duration)
            assert np.isclose(scaled_third, 100800 * impulse**2 / duration**7)
            checks += 2

    mass, arm, motion, duration, radius = 1e-14, 5e-5, 5e-6, 1e-3, 5e-4
    peak = 8*mass*arm*motion
    impulse = peak * duration * 16/35
    radiation_norm = 29400 * impulse**2 / duration**6
    occupation = 2*G*radiation_norm / (15*np.pi*hbar*c**5)
    conclusive = -np.expm1(-occupation / 2)
    axial_kick = 3*G*impulse / radius**4
    assert 1e-51 < conclusive < 1e-49
    checks += 1
    print(f"Example full-capture conclusive probability: {conclusive:.6e}.")
    print(f"Example unamplified axial velocity impulse: {axial_kick:.6e} m/s.")
    print(f"{checks} cases passed (radiation norms, optimality, and physical scales).")


if __name__ == "__main__":
    check()
