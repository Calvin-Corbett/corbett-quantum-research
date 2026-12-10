"""Check thermal-reference decoding and slow-force path readout."""

from math import pi, sqrt

import numpy as np
from scipy.integrate import quad


IDENTITY = np.eye(2)
SIGN = np.diag([1, -1])
J = np.array([[0, 1], [-1, 0]])
SYMPLECTIC_FORM = np.kron(np.eye(2), J)


def covariance(occupation, efficiency, added=0):
    signal = 1 + 2 * occupation
    idler = 1 + 2 * (efficiency * occupation + (1 - efficiency) * added)
    correlation = sqrt(efficiency * (signal**2 - 1))
    return np.block([
        [signal * IDENTITY, correlation * SIGN],
        [correlation * SIGN, idler * IDENTITY],
    ])


def check_decoding(rng):
    count = 90
    for _ in range(count):
        occupation = rng.uniform(0.01, 12)
        efficiency = rng.uniform(0.003, 0.997)
        matrix = covariance(occupation, efficiency)
        sinh_squared = efficiency * occupation / (1 + (1 - efficiency) * occupation)
        cosh, sinh = sqrt(1 + sinh_squared), sqrt(sinh_squared)
        decoder = np.block([[cosh * IDENTITY, -sinh * SIGN], [-sinh * SIGN, cosh * IDENTITY]])
        np.testing.assert_allclose(decoder @ SYMPLECTIC_FORM @ decoder.T, SYMPLECTIC_FORM, atol=1e-13)
        expected = np.diag([1 + 2 * (1 - efficiency) * occupation] * 2 + [1, 1])
        np.testing.assert_allclose(decoder @ matrix @ decoder.T, expected, atol=2e-13)
        v = 1 + 2 * occupation
        displacement_information = (efficiency * v + 1 - efficiency) / (
            (1 - efficiency) * v + efficiency
        )
        thermal_information = (1 + sinh_squared) / (1 + 2 * (1 - efficiency) * occupation)
        np.testing.assert_allclose(displacement_information, thermal_information + sinh_squared)
        np.testing.assert_allclose(np.linalg.inv(matrix)[0, 0], displacement_information)

        extra = rng.uniform(1e-4, 1)
        noisy = covariance(occupation, efficiency, added=extra)
        assert np.linalg.eigvalsh(noisy + 1j * SYMPLECTIC_FORM)[0] > 0
        assert abs(np.linalg.eigvalsh(matrix + 1j * SYMPLECTIC_FORM)[0]) < 1e-12
    return count


def soft_weights(u, beta_hbar, timescale, eta):
    # These expressions use exp(-beta*hbar*omega) and avoid a divergent n at u=0.
    x = beta_hbar * u / timescale
    boltzmann = np.exp(-x)
    one_minus_boltzmann = -np.expm1(-x)
    vacuum = eta * boltzmann / (1 - eta * boltzmann)
    total = (1 + (2 * eta - 1) * boltzmann) / (1 + (1 - 2 * eta) * boltzmann)
    thermal_only = one_minus_boltzmann / (1 + boltzmann)
    return vacuum, total, thermal_only


def check_slow_drive(rng):
    count = 72
    base_exponent = 0.5  # Integral of u*exp(-u**2) on the positive half line.
    for _ in range(count):
        beta_hbar = rng.uniform(0.1, 2)
        tau = rng.uniform(15_000, 30_000)
        eta = rng.uniform(0.05, 0.85)
        expected = eta / (1 - eta) * base_exponent
        results = [
            quad(
                lambda u: u * np.exp(-u**2) * soft_weights(u, beta_hbar, tau, eta)[i],
                0, 10,
            )[0]
            for i in range(3)
        ]
        pure_rate, total_rate, thermal_rate = results
        assert 0 < pure_rate <= total_rate
        np.testing.assert_allclose(pure_rate, expected, rtol=0.002)
        np.testing.assert_allclose(total_rate, expected, rtol=0.002)
        assert thermal_rate < 1e-4

        u = rng.uniform(0.4, 4)
        loss_scale = rng.uniform(0.05, 3)
        controlled_eta = 1 - loss_scale * beta_hbar / tau
        _, total, inverse_v = soft_weights(u, beta_hbar, tau, controlled_eta)
        np.testing.assert_allclose(total * inverse_v, u / (u + 2 * loss_scale), rtol=0.002)
    return count


def check_erasure(rng):
    count = 64
    nodes, weights = np.polynomial.hermite.hermgauss(90)
    for _ in range(count):
        phase_variance, meter_variance = rng.uniform(0.05, 9, size=2)
        gain = phase_variance / (phase_variance + meter_variance)
        phase = sqrt(2 * phase_variance) * nodes
        meter = sqrt(2 * meter_variance) * nodes
        residual_phase = (1 - gain) * phase[:, None] - gain * meter[None, :]
        recovered = abs(weights @ np.exp(1j * residual_phase) @ weights / pi)
        expected = np.exp(-phase_variance * meter_variance / (phase_variance + meter_variance) / 2)
        np.testing.assert_allclose(recovered, expected, atol=1e-13)
    return count


def main():
    rng = np.random.default_rng(423)
    total = check_decoding(rng) + check_slow_drive(rng) + check_erasure(rng)
    print(f"{total} checks passed (lossy decoding, slow-drive bounds, and phase erasure).")

    # Calibrated benchmark from the thermal mass calculation, Gaussian pulse shape.
    thermal_rate = 1.3560e-13
    beta_hbar = 2.5461e-14
    base_exponent = thermal_rate * beta_hbar / 2
    for efficiency in (0.9, 0.99):
        exponent = efficiency / (1 - efficiency) * base_exponent
        probability = -np.expm1(-exponent)
        print(f"eta={efficiency:.2f}: asymptotic exact-path probability {probability:.4e}")


if __name__ == "__main__":
    main()
