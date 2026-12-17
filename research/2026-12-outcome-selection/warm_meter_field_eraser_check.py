"""Check field-quadrature recovery with a warm meter and partial collection."""

from math import exp, pi, sqrt

import numpy as np
from numpy.testing import assert_allclose
from scipy.integrate import quad
from scipy.linalg import expm

from warm_meter_double_echo_check import base_loop, propagate


def output_covariance(rotations, bath_noise, meter_noise):
    count = len(rotations)
    meter = np.eye(1, count + 1).ravel()
    output = np.zeros((count, count + 1))
    for index, (transmission, reflection) in enumerate(rotations):
        output[index] = -reflection * meter
        output[index, index + 1] += transmission
        meter *= transmission
        meter[index + 1] += reflection
    bath_inputs = np.r_[meter_noise, np.full(count, bath_noise)]
    found = (output * bath_inputs) @ output.T
    thermal_shape = output[:, 0]
    expected = (bath_noise * np.eye(count)
                + (meter_noise - bath_noise) * np.outer(thermal_shape, thermal_shape))
    assert_allclose(found, expected, atol=1e-13)
    return found, thermal_shape


def residual(weight, field_noise, efficiency):
    return weight * field_noise * (1 - efficiency) / (1 - efficiency + 2 * efficiency * field_noise)


def benchmark(preliminary_sign, show=True):
    damping = 0.1
    bath_noise = 0.5
    meter_noise = 20.5
    write, erase, single_occupation, initial_mode = base_loop(1.0, damping, 1.0)
    duration = write + erase
    beta = exp(-damping * duration / 2)
    initial_push = preliminary_sign * beta
    pulses = [(write, initial_push), (erase, -initial_push), (write, 1), (erase, -1)]
    last_meter, amplitudes, rotations = propagate(pulses, damping, 180)
    covariance, shape = output_covariance(rotations, bath_noise, meter_noise)
    assert_allclose(last_meter, 0, atol=1e-7)
    weight = sqrt(2) * amplitudes
    warm_mode_norm = 1 - exp(-damping * 2 * duration)
    assert_allclose(np.dot(shape, shape), warm_mode_norm, atol=1e-13)
    exact_total = 2 * damping * (1 + beta**2) * single_occupation
    exact_parallel = 2 * ((1 + preliminary_sign) * beta * initial_mode)**2 / warm_mode_norm
    assert_allclose(np.dot(weight, weight), exact_total, atol=3e-6)
    assert_allclose(np.dot(weight, shape)**2 / warm_mode_norm, exact_parallel, atol=3e-6)
    warm_noise = bath_noise + (meter_noise - bath_noise) * warm_mode_norm

    for efficiency in (0, 0.3, 0.6, 1):
        received = efficiency * covariance + (1 - efficiency) * np.eye(len(weight)) / 2
        correlations = sqrt(efficiency) * covariance @ weight
        coefficient = np.linalg.solve(received, correlations)
        unconditional_variance = weight @ covariance @ weight
        found = unconditional_variance - correlations @ coefficient
        exact = (residual(exact_total - exact_parallel, bath_noise, efficiency)
                 + residual(exact_parallel, warm_noise, efficiency))
        assert_allclose(found, exact, atol=5e-6)
        naive = residual(
            exact_total,
            ((exact_total - exact_parallel) * bath_noise + exact_parallel * warm_noise) / exact_total,
            efficiency,
        )
        assert exact <= naive + 1e-13
        averaged = quad(lambda value: exp(-value**2 / 2) * np.cos(2 * sqrt(exact) * value),
                        -10, 10)[0] / sqrt(2 * pi)
        assert_allclose(averaged, exp(-2 * exact), atol=1e-13)
        if show:
            print(f"first loop sign={preliminary_sign:+d}, efficiency={efficiency:.1f}: "
                  f"ordinary fidelity={(1 + averaged) / 2:.9f}, "
                  f"vacuum-filter fidelity={(1 + exp(-2 * naive)) / 2:.9f}")

    mark_time = duration + write
    meter_capture = exp(-damping * mark_time)
    vacuum_displacement_squared = meter_capture * 20 / (1 + (1 - meter_capture) * 20)
    label_probability = 1 - exp(-2 * vacuum_displacement_squared)
    return 1 - label_probability / 2


def check_full_access_for_mixed_field():
    rng = np.random.default_rng(7103)
    dimension = 10
    lower = np.diag(np.sqrt(np.arange(1, dimension)), 1)
    generator = -1j * 0.47 * (lower - lower.T) / sqrt(2)
    eigenvalues, vectors = np.linalg.eigh(generator)
    mixing = rng.normal(size=(dimension, 3)) + 1j * rng.normal(size=(dimension, 3))
    state = mixing @ mixing.conj().T
    state /= np.trace(state)
    plus = expm(-1j * generator)
    minus = plus.conj().T
    for branch in (plus, minus):
        assert_allclose(np.diag(vectors.conj().T @ branch @ state @ branch.conj().T @ vectors),
                        np.diag(vectors.conj().T @ state @ vectors), atol=1e-13)
    contributions = np.diag(vectors.conj().T @ plus @ state @ minus.conj().T @ vectors)
    assert_allclose(np.exp(2j * eigenvalues) @ contributions, 1, atol=1e-13)
    print("Full quadrature access reverses the phase on an arbitrary tested mixed state.")


if __name__ == "__main__":
    ceiling = benchmark(1)
    benchmark(-1)
    print(f"projection-at-mark ceiling at every efficiency: {ceiling:.9f}")
    check_full_access_for_mixed_field()
    print("All warm-meter field-eraser checks passed.")
