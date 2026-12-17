"""Check equal-covariance field counterexamples and a variance-only echo bound."""

from math import acos, cos, exp, pi, sqrt

import numpy as np
from numpy.testing import assert_allclose
from scipy.integrate import quad
from scipy.linalg import expm

from gaussian_field_recovery_limit_check import best_phase_from_measurement, vacuum_tap
from warm_meter_double_echo_check import base_loop


def one_quantum_visibility(efficiency, amplitude):
    lost = 1 - efficiency
    x = 4 * lost * amplitude**2
    return exp(-x / 2) * sqrt(1 + 2 * lost * (2 * efficiency - 1) * x + (lost * x)**2)


def one_quantum_homodyne(efficiency, amplitude):
    lost = 1 - efficiency
    x = 4 * lost * amplitude**2
    b = sqrt(x / 2)

    def integrand(momentum):
        characteristic = (2 * efficiency * momentum**2 + lost * (1 - x)
                          - 4j * sqrt(efficiency * lost) * b * momentum)
        return exp(-momentum**2) * abs(characteristic) / sqrt(pi)

    return exp(-b**2) * quad(integrand, -12, 12, points=[0], epsabs=1e-12)[0]


def check_bath_pair():
    dimension = 66
    lower = np.diag(np.sqrt(np.arange(1, dimension)), 1)
    positions = (lower + lower.T) / sqrt(2)
    momenta = -1j * (lower - lower.T) / sqrt(2)
    number_state = np.zeros((dimension, dimension), dtype=complex)
    number_state[1, 1] = 1
    thermal = 0.5**np.arange(dimension)
    thermal_state = np.diag(thermal / thermal.sum()).astype(complex)
    for state in (number_state, thermal_state):
        assert_allclose(np.trace(state @ positions), 0, atol=1e-14)
        assert_allclose(np.trace(state @ momenta), 0, atol=1e-14)
        assert_allclose(np.trace(state @ positions @ positions), 1.5)
        assert_allclose(np.trace(state @ momenta @ momenta), 1.5)
        assert_allclose(np.trace(state @ (positions @ momenta + momenta @ positions)), 0, atol=1e-14)

    amplitude = 0.5
    push = expm(-1j * sqrt(2) * amplitude * momenta)
    for efficiency in (0.0, 0.01, 0.6, 1.0):
        cross_number = vacuum_tap(push @ number_state @ push, efficiency)
        cross_thermal = vacuum_tap(push @ thermal_state @ push, efficiency)
        exact_number = np.linalg.svd(cross_number, compute_uv=False).sum()
        exact_thermal = np.linalg.svd(cross_thermal, compute_uv=False).sum()
        assert_allclose(exact_number, one_quantum_visibility(efficiency, amplitude), atol=1e-12)
        x = 4 * (1 - efficiency) * amplitude**2
        assert_allclose(exact_thermal, exp(-1.5 * x / (1 + 2 * efficiency)), atol=1e-12)
        print(f"collection={efficiency:.2f}: one-quantum optimum={(1 + exact_number) / 2:.9f}, "
              f"thermal optimum={(1 + exact_thermal) / 2:.9f}")
        if efficiency == 0.6:
            found, _ = best_phase_from_measurement(positions, momenta, [0, 1], cross_number)
            predicted = one_quantum_homodyne(efficiency, amplitude)
            # A finite oscillator gives a quadrature grid, so the integral
            # converges more slowly than the operator's trace norm.
            coarse, _ = best_phase_from_measurement(
                positions[:48, :48], momenta[:48, :48], [0, 1], cross_number[:48, :48]
            )
            assert abs(found - predicted) < abs(coarse - predicted)
            assert_allclose(found, predicted, atol=1e-4)
            assert found < exact_number
            print(f"one-quantum homodyne return at 60% collection: {(1 + predicted) / 2:.9f}")


def check_phase_variance():
    rng = np.random.default_rng(92127)
    for sigma in (0.01, 0.24, 0.55, 0.78, 1.2):
        for _ in range(100):
            nodes = rng.normal(size=7)
            probabilities = rng.dirichlet(np.ones(len(nodes)))
            nodes -= probabilities @ nodes
            nodes *= sigma / sqrt(probabilities @ nodes**2)
            real_visibility = probabilities @ np.cos(2 * nodes)
            assert real_visibility >= cos(2 * sigma) - 1e-13
        equality = np.mean(np.cos(2 * np.array([-sigma, sigma])))
        assert_allclose(equality, cos(2 * sigma), atol=1e-13)
    print("Variance lower bound checked on finite phase distributions and the saturating pair.")


def warm_benchmark():
    damping, occupation, efficiency = 0.1, 20, 0.6
    write, erase, integral, initial = base_loop(1, damping, 1)
    loop = write + erase
    beta = exp(-damping * loop / 2)
    transient_weight = 1 - exp(-2 * damping * loop)
    warm_variance = 0.5 + occupation * transient_weight
    total = 2 * damping * (1 + beta**2) * integral
    parallel = 2 * (2 * beta * initial)**2 / transient_weight
    remaining = (1 - efficiency) * (
        parallel * warm_variance / (1 - efficiency + 2 * efficiency * warm_variance)
        + (total - parallel) / 2
    )
    eta_mark = exp(-damping * (loop + write))
    exact_fraction = 1 - exp(-2 * eta_mark * occupation / (1 + (1 - eta_mark) * occupation))
    ceiling = 1 - exact_fraction / 2
    robust = (1 + cos(2 * sqrt(remaining))) / 2
    gaussian = (1 + exp(-2 * remaining)) / 2
    assert remaining < (acos(1 - exact_fraction) / 2)**2
    assert ceiling < robust < gaussian
    print(f"warm example calibrated residual phase variance: {remaining:.9f}")
    print(f"warm example variance-only fidelity lower bound: {robust:.9f}")
    print(f"warm example Gaussian optimum: {gaussian:.9f}")
    print(f"warm example projection-at-mark fidelity ceiling: {ceiling:.9f}")


if __name__ == "__main__":
    check_bath_pair()
    check_phase_variance()
    warm_benchmark()
    print("All non-Gaussian field echo checks passed.")
