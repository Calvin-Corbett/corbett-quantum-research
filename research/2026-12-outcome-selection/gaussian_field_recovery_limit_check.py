"""Check the Gaussian recovery limit using a Fock-space loss channel."""

from math import comb, cos, exp, sin, sqrt

import numpy as np
from numpy.testing import assert_allclose
from scipy.linalg import expm

from warm_meter_double_echo_check import base_loop


def vacuum_tap(operator, efficiency):
    dimension = operator.shape[0]
    result = np.zeros_like(operator)
    for lost in range(dimension):
        count = dimension - lost
        coefficients = np.sqrt([comb(kept + lost, lost) for kept in range(count)],
                               dtype=float)
        coefficients *= efficiency**(np.arange(count) / 2) * (1 - efficiency)**(lost / 2)
        result[:count, :count] += coefficients[:, None] * operator[lost:, lost:] * coefficients
    return result


def best_phase_from_measurement(positions, momenta, weight, cross_block):
    generator = weight[0] * positions + weight[1] * momenta
    eigenvalues, basis = np.linalg.eigh(generator)
    diagonal = np.diag(basis.conj().T @ cross_block @ basis)
    optimum = sum(abs(diagonal))
    known_phase = np.dot(np.exp(2j * eigenvalues), diagonal)
    return optimum, known_phase


def check_loss_tap(mean, squeezing, angle, efficiency, strength, show=False):
    dimension = 54
    lower = np.diag(np.sqrt(np.arange(1, dimension)), 1)
    positions = (lower + lower.T) / sqrt(2)
    momenta = -1j * (lower - lower.T) / sqrt(2)
    tilt = np.diag(np.exp(1j * angle * np.arange(dimension)))
    squeeze = expm(squeezing * (lower @ lower - lower.T @ lower.T) / 2)
    prepare = tilt @ squeeze
    populations = (mean / (1 + mean))**np.arange(dimension)
    state = (prepare * (populations / populations.sum())) @ prepare.conj().T
    vacuum_cov = np.eye(2) / 2
    rotation = np.array([[cos(angle), -sin(angle)], [sin(angle), cos(angle)]])
    input_cov = (mean + 0.5) * rotation @ np.diag([exp(-2 * squeezing), exp(2 * squeezing)]) @ rotation.T
    assert_allclose(np.trace(state @ positions @ positions), input_cov[0, 0], atol=2e-10)
    assert_allclose(np.trace(state @ momenta @ momenta), input_cov[1, 1], atol=2e-10)
    assert_allclose(np.trace(state @ (positions @ momenta + momenta @ positions)) / 2,
                    input_cov[0, 1], atol=2e-10)

    kept_cov = efficiency * input_cov + (1 - efficiency) * vacuum_cov
    lost_cov = (1 - efficiency) * input_cov + efficiency * vacuum_cov
    cross_cov = sqrt(efficiency * (1 - efficiency)) * (input_cov - vacuum_cov)
    generator = np.array([0, sqrt(2) * strength])
    signal_kept, signal_lost = sqrt(efficiency) * generator, sqrt(1 - efficiency) * generator
    inferred = np.linalg.solve(kept_cov, cross_cov @ signal_lost)
    residual = signal_lost @ (lost_cov @ signal_lost - cross_cov.T @ inferred)
    visibility = exp(-2 * residual)
    weight = signal_kept + inferred

    push = expm(-1j * generator[1] * momenta)
    actual = vacuum_tap(push @ state @ push, efficiency)
    kept_state = vacuum_tap(state, efficiency)
    eraser = expm(-1j * (weight[0] * positions + weight[1] * momenta))
    expected = visibility * eraser @ kept_state @ eraser
    assert np.linalg.norm(actual - expected) < 2e-7
    trace_norm = np.linalg.svd(actual, compute_uv=False).sum()
    found, fixed_phase = best_phase_from_measurement(positions, momenta, weight, actual)
    assert_allclose([trace_norm, found, fixed_phase], visibility, atol=2e-8)

    # Compare with the best phase when measuring only the unrotated P axis.
    unrotated, _ = best_phase_from_measurement(positions, momenta, [0, 1], actual)
    prior_variance = generator @ input_cov @ generator
    cross_with_p = sqrt(efficiency) * (input_cov @ generator)[1]
    p_only_visibility = exp(-2 * (prior_variance - cross_with_p**2 / kept_cov[1, 1]))
    assert_allclose(unrotated, p_only_visibility, atol=2e-8)
    assert unrotated <= trace_norm + 1e-12
    if show:
        print(f"tilted squeezed example optimal quadrature: ({weight[0]:.9f}, {weight[1]:.9f})")
        print(f"tilted squeezed example optimal Bell fidelity: {(1 + found) / 2:.9f}")
        print(f"tilted squeezed example unrotated Bell fidelity: {(1 + unrotated) / 2:.9f}")


def recap_warm_meter():
    damping, occupation = 0.1, 20
    write, erase, integral, base_component = base_loop(1.0, damping, 1.0)
    length = write + erase
    beta = exp(-damping * length / 2)
    thermal_mode_norm = 1 - exp(-2 * damping * length)
    thermal_variance = 0.5 + occupation * thermal_mode_norm
    total_weight = 2 * damping * (1 + beta**2) * integral
    parallel = 2 * (2 * beta * base_component)**2 / thermal_mode_norm
    eta = 0.6

    def lost_variance(variance):
        return (1 - eta) * variance / (1 - eta + 2 * eta * variance)

    residual = parallel * lost_variance(thermal_variance)
    residual += (total_weight - parallel) * lost_variance(0.5)
    print(f"warm double loop at 60% collection, optimal fidelity: {(1 + exp(-2 * residual)) / 2:.9f}")


if __name__ == "__main__":
    check_loss_tap(0.25, 0.42, 0.63, 0.57, 0.65, show=True)
    check_loss_tap(0.40, 0.24, -0.45, 0.29, 0.30)
    check_loss_tap(0.25, 0, 0, 1.0, 0.73)
    check_loss_tap(0.15, 0, 0, 0.0, 0.51)
    recap_warm_meter()
    print("All Gaussian field recovery limit checks passed.")
