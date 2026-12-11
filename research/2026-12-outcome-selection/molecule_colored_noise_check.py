"""Solve weak-drive microwave capture under finite-correlation Gaussian phase noise."""

import argparse
from math import atan, exp, pi, sqrt
from pathlib import Path

import numpy as np
from numpy.polynomial.hermite import hermgauss
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.sparse import csc_matrix, diags, kron
from scipy.sparse.linalg import spsolve

from molecule_capture_after_dephasing_check import read_efficiencies


TAU = 2 * pi
RETURN_RATE = TAU * 7.26
FLAG_RATE = TAU * 1.32
PUMP = TAU * 2.17
CORRELATION_RATE = TAU * 0.9
BRIGHT_SCALE = 0.837 / 0.868
READOUT_EFFICIENCY = 0.11
DEPHASING_ANGLE = atan(0.868 / 1.8)


def noise_standard_deviation(photons):
    return 2 * sqrt(photons) * DEPHASING_ANGLE * CORRELATION_RATE


def calibration(measurement_rate):
    argument = CORRELATION_RATE * 5
    phase_variance_half = 4 * DEPHASING_ANGLE**2 * (argument - 1 + exp(-argument))
    return TAU * measurement_rate * 5 / (READOUT_EFFICIENCY * phase_variance_half)


def reference_half_width(photons):
    def spectrum(frequency):
        def integrand(time):
            argument = CORRELATION_RATE * time
            decay = TAU * 0.33 * time + 4 * photons * DEPHASING_ANGLE**2 * (
                argument + np.expm1(-argument)
            )
            return exp(-decay)

        return quad(integrand, 0, np.inf, weight="cos", wvar=TAU * frequency)[0]

    half_height = spectrum(0) / 2
    return brentq(lambda frequency: spectrum(frequency) - half_height, 0, 15)


def gaussian_basis(order, dimensions):
    indices = (
        [(degree,) for degree in range(order + 1)]
        if dimensions == 1
        else [(degree - second, second) for degree in range(order + 1) for second in range(degree + 1)]
    )
    lookup = {index: row for row, index in enumerate(indices)}
    multiplication = []
    for axis in range(dimensions):
        rows, cols, weights = [], [], []
        for row, index in enumerate(indices):
            raised = list(index)
            raised[axis] += 1
            column = lookup.get(tuple(raised))
            if column is None:
                continue
            rows.extend((row, column))
            cols.extend((column, row))
            weights.extend((sqrt(raised[axis]), sqrt(raised[axis])))
        multiplication.append(csc_matrix((weights, (rows, cols)), shape=(len(indices), len(indices))))
    return np.array([sum(index) for index in indices]), multiplication


def block_equation(base, perturbations, decay, multiplication):
    shape = decay.shape
    identity = diags(np.ones(shape[0]), format="csc")
    operator = kron(identity, base, format="csc") + kron(
        decay, np.eye(base.shape[0]), format="csc"
    )
    for coordinate, perturbation in zip(multiplication, perturbations, strict=True):
        operator += kron(coordinate, perturbation, format="csc")
    return operator


def colored_capture(bright_noise, pumped_noise, correlation, rate, order):
    shifts = [np.diag([bright_noise, pumped_noise * correlation])]
    if abs(correlation) < 1:
        shifts.append(np.diag([0, pumped_noise * sqrt(1 - correlation**2)]))
    degrees, multiplication = gaussian_basis(order, len(shifts))
    decay = diags(-rate * degrees, format="csc")

    m = -np.diag([RETURN_RATE, FLAG_RATE]) / 2 - 1j * np.array([[0, PUMP], [PUMP, 0]])
    perturbations = [-1j * shift for shift in shifts]
    source = np.zeros((len(degrees), 2), dtype=complex)
    source[0, 0] = 1j
    means = spsolve(
        block_equation(m, perturbations, decay, multiplication), source.ravel()
    ).reshape(-1, 2)

    def density_generator(matrix):
        return np.kron(matrix, np.eye(2)) + np.kron(np.eye(2), matrix.conjugate())

    bright = np.array([1, 0])
    excitation_source = 1j * (
        bright[None, :, None] * means[:, None, :].conjugate()
        - means[:, :, None] * bright[None, None, :]
    )
    density = spsolve(
        block_equation(
            density_generator(m),
            [density_generator(perturbation) for perturbation in perturbations],
            decay,
            multiplication,
        ),
        excitation_source.ravel(),
    )[:4].reshape(2, 2)
    flagged = RETURN_RATE * FLAG_RATE * density[1, 1].real
    coherent_reflection = abs(1 - 1j * RETURN_RATE * means[0, 0]) ** 2
    incoherent_reflection = RETURN_RATE**2 * (density[0, 0].real - abs(means[0, 0]) ** 2)
    assert abs(flagged + coherent_reflection + incoherent_reflection - 1) < 1e-9
    return np.array([flagged, coherent_reflection, incoherent_reflection])


def white_flag(bright_diffusion, pumped_diffusion, correlation):
    a = RETURN_RATE / 2 + bright_diffusion
    b = FLAG_RATE / 2 + pumped_diffusion
    d = a * b + PUMP**2
    interlevel_damping = (
        (RETURN_RATE + FLAG_RATE) / 2
        + bright_diffusion
        + pumped_diffusion
        - 2 * correlation * sqrt(bright_diffusion * pumped_diffusion)
    )
    return 2 * FLAG_RATE * PUMP**2 * (RETURN_RATE + 2 * b) / (
        d * (interlevel_damping * FLAG_RATE + 2 * PUMP**2 * (1 + FLAG_RATE / RETURN_RATE))
    )


def frozen_noise(bright_noise, pumped_noise):
    nodes, weights = hermgauss(100)
    noise = sqrt(2) * nodes
    weights = weights / sqrt(pi)
    a = RETURN_RATE / 2 + 1j * noise * bright_noise
    b = FLAG_RATE / 2 + 1j * noise * pumped_noise
    determinant = a * b + PUMP**2
    bright = -1j * b / determinant
    pumped = -PUMP / determinant
    average_bright = sum(weights * bright)
    return np.array([
        RETURN_RATE * FLAG_RATE * sum(weights * abs(pumped) ** 2),
        abs(1 - 1j * RETURN_RATE * average_bright) ** 2,
        RETURN_RATE**2 * (sum(weights * abs(bright) ** 2) - abs(average_bright) ** 2),
    ])


def check_limits():
    unbroadened = colored_capture(0, 0, 1, CORRELATION_RATE, 0)
    np.testing.assert_allclose(unbroadened[0], white_flag(0, 0, 1), atol=1e-12)
    np.testing.assert_allclose(unbroadened[2], 0, atol=1e-12)

    # Hold the integral of each noise autocovariance fixed in the fast limit.
    fast_rate, correlation = 1e7, -0.4
    bright_diffusion, pumped_diffusion = 2.5, 6.25
    fast_colored = colored_capture(
        sqrt(fast_rate * bright_diffusion),
        sqrt(fast_rate * pumped_diffusion),
        correlation,
        fast_rate,
        8,
    )
    np.testing.assert_allclose(
        fast_colored[0], white_flag(bright_diffusion, pumped_diffusion, correlation), atol=1e-6
    )

    slow_colored = colored_capture(3, 4, 1, 1e-5, 48)
    np.testing.assert_allclose(slow_colored, frozen_noise(3, 4), atol=1e-6, rtol=0)
    print("Checked the zero-noise, white-noise, and static-detuning limits")


def check_reporting_possibilities(points):
    for correlation in (0, 0.5, 1):
        report = []
        for measurement_rate, observed in points:
            photons = calibration(measurement_rate)
            sigma = noise_standard_deviation(photons)
            captures = [
                colored_capture(
                    BRIGHT_SCALE * sigma, 2 * sigma, correlation, CORRELATION_RATE, order
                )
                for order in (45, 55)
            ]
            np.testing.assert_allclose(*captures, atol=1e-7, rtol=0)
            flagged, coherent, incoherent = captures[-1]
            report.append(observed / flagged)
        assert np.all((0 < np.array(report)) & (np.array(report) < 1))
        increasing = np.all(np.diff(report) >= 0)
        assert increasing == (correlation < 1)
        print(f"r={correlation:g}: reporting factors " + ", ".join(f"{part:.4f}" for part in report))
        print(
            f"  high drive: flag {flagged:.4f}, "
            f"coherent reflected {coherent:.4f}, incoherent reflected {incoherent:.4f}"
        )

        time = 0.025
        argument = CORRELATION_RATE * time
        beta = sigma**2 / CORRELATION_RATE**2 * (argument + np.expm1(-argument))
        interlevel_variance = BRIGHT_SCALE**2 + 4 - 4 * BRIGHT_SCALE * correlation
        normalized_contrast = exp(-interlevel_variance * beta)
        contrast = normalized_contrast * exp(-(RETURN_RATE + FLAG_RATE) * time / 2)
        print(f"  25 ns coherence: normalized {normalized_contrast:.4f}, absolute {contrast:.4f}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manuscript_pdf", type=Path)
    args = parser.parse_args()
    measurements = read_efficiencies(args.manuscript_pdf)
    width = reference_half_width(20.5)
    np.testing.assert_allclose(width, 4.13, atol=0.01)
    print(f"Reference HWHM at 20.5 readout photons: {width:.3f} MHz")
    check_limits()
    check_reporting_possibilities(measurements)
