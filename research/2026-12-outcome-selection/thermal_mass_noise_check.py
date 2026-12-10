"""Check thermal Newtonian phase noise and the information in its source."""

from math import pi, sqrt

import numpy as np
from scipy.constants import G, Boltzmann, hbar
from scipy.integrate import quad
from scipy.linalg import expm


def check_thermal_modes(rng):
    # Direct number-basis matrices provide an independent check of the Gaussian
    # characteristic function and root fidelity.
    count, cutoff = 48, 52
    lower = np.diag(np.sqrt(np.arange(1, cutoff)), 1)
    for _ in range(count):
        beta_omega = rng.uniform(0.7, 5)
        delta = rng.uniform(0.01, 0.8) * np.exp(1j * rng.uniform(0, 2 * pi))
        rho = np.exp(-beta_omega * np.arange(cutoff))
        rho /= rho.sum()
        displacement = expm(delta * lower.T - delta.conjugate() * lower)
        characteristic = abs(rho @ np.diag(displacement))
        expected_characteristic = np.exp(-abs(delta)**2 / (2 * np.tanh(beta_omega / 2)))
        np.testing.assert_allclose(characteristic, expected_characteristic, atol=1e-12)
        weighted = np.sqrt(rho[:, None] * rho[None, :]) * displacement
        root_fidelity = np.linalg.svd(weighted, compute_uv=False).sum()
        expected_fidelity = np.exp(-abs(delta)**2 * np.tanh(beta_omega / 2) / 2)
        np.testing.assert_allclose(root_fidelity, expected_fidelity, atol=1e-12)
    return count


def absorptive_susceptibility(omega, mass, frequency, damping):
    return damping * omega / (
        mass * ((frequency**2 - omega**2)**2 + (damping * omega)**2)
    )


def check_slow_drives(rng):
    """Use hbar=1 and a unit branch-force difference in these controls."""
    count = 76
    for _ in range(count):
        mass, frequency, beta = rng.uniform(0.7, 2.0, 3)
        damping = rng.uniform(0.1, 0.5)
        tau = rng.uniform(80, 300)
        low_response = damping / (mass * frequency**4)

        def common(u):
            omega = u / tau
            chi_loss = absorptive_susceptibility(omega, mass, frequency, damping)
            return tau * chi_loss * np.exp(-u**2)

        decoherence = quad(lambda u: common(u) / np.tanh(beta * u / (2 * tau)), 0, 12)[0]
        information = quad(lambda u: common(u) * np.tanh(beta * u / (2 * tau)), 0, 12)[0]
        heat = quad(lambda u: common(u) * u / (2 * tau), 0, 12)[0]
        predicted_decoherence = low_response * tau * sqrt(pi) / beta
        predicted_information = low_response * beta * sqrt(pi) / (8 * tau)
        np.testing.assert_allclose(decoherence, predicted_decoherence, rtol=0.002)
        np.testing.assert_allclose(information, predicted_information, rtol=0.002)
        assert 0 <= information <= beta * heat
    return count


def check_hold_rate(rng):
    """Test a low-frequency Ohmic model with a Gaussian ramp."""
    count = 58
    for _ in range(count):
        response, inverse_temperature = rng.uniform(0.3, 2, size=2)
        ramp_width = rng.uniform(0.1, 0.8)
        hold = rng.uniform(120, 380)

        def record_weight(omega):
            if omega == 0:
                return response * inverse_temperature / 2
            return (
                response * np.tanh(inverse_temperature * omega / 2)
                / omega * np.exp(-(ramp_width * omega)**2)
            )

        plateau = quad(record_weight, 0, np.inf, epsabs=1e-10)[0] / pi
        oscillation = quad(
            record_weight,
            0,
            12 / ramp_width,
            weight="cos", wvar=hold, epsabs=1e-10,
        )[0] / pi
        np.testing.assert_allclose(plateau - oscillation, plateau, atol=1e-10)

        # Subtract the known white low-frequency term before integration.
        # The residual has a finite omega=0 limit.
        def residual(omega):
            if omega < 1e-4:
                return response * (inverse_temperature / 6 - 2 * ramp_width**2 / inverse_temperature)
            return response * (
                np.exp(-(ramp_width * omega)**2) * omega
                / np.tanh(inverse_temperature * omega / 2)
                - 2 / inverse_temperature
            ) / omega**2

        offset = quad(residual, 0, np.inf, epsabs=1e-7)[0] / pi
        residual_oscillation = quad(
            residual, 0, np.inf, weight="cos", wvar=hold, epsabs=1e-8
        )[0] / pi
        normalized_decoherence = response / inverse_temperature + (offset - residual_oscillation) / hold
        np.testing.assert_allclose(
            normalized_decoherence, response / inverse_temperature, rtol=0.02,
        )
    return count


def axial_force(r, a, delta, b, m, source_mass):
    outer, inner = a + delta / 2, a - delta / 2
    offsets = np.array([outer, -outer, inner, -inner])
    weights = np.array([1, 1, -1, -1])
    separation = r + np.array([-b, b])[None, :] - offsets[:, None]
    return G * m * source_mass * weights @ (1 / separation**2) @ np.array([1, -1])


def report_benchmark():
    test_bead, a, delta = 1e-14, 50e-6, 10e-6
    source_bead, b, r = 1e-7, 1e-3, 10e-3
    mass, frequency, damping, temperature = 2 * source_bead, 2 * pi, 0.1, 300
    force = axial_force(r, a, delta, b, test_bead, source_bead)
    approximate = 24 * G * (4 * test_bead * a * delta) * source_bead * b / r**5
    rate = force**2 * damping * Boltzmann * temperature / (mass * hbar**2 * frequency**4)
    displacement = force / (mass * frequency**2)
    rms = sqrt(Boltzmann * temperature / (mass * frequency**2))
    print(f"Axial differential force: {force:.4e} N (leading {approximate:.4e} N)")
    print(f"Static response {displacement:.4e} m; thermal rms {rms:.4e} m")
    print(f"Thermal dephasing rate: {rate:.4e} per second")


def main():
    rng = np.random.default_rng(903)
    count = check_thermal_modes(rng) + check_slow_drives(rng) + check_hold_rate(rng)
    print(f"{count} checks passed (thermal displacements, slow drives, and long holds).")
    report_benchmark()


if __name__ == "__main__":
    main()
