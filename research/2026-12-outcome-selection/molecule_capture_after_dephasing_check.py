"""Check the published detector curve and the matched-width capture model."""

import argparse
from hashlib import sha256
from math import atan, exp, isclose, pi, sqrt
from pathlib import Path

import fitz
import numpy as np


MANUSCRIPT_HASH = "7b0354f488bfe9cc5a42ec01e4fbb300f513e49e667c80b334274581cec6ad04"


def read_efficiencies(path):
    assert sha256(path.read_bytes()).hexdigest() == MANUSCRIPT_HASH
    with fitz.open(path) as document:
        drawings = document[4].get_drawings()

    # Fig. 3d vector tick coordinates, calibrated at 0 and 0.5 MHz and 0.2 and 0.3.
    x0, x_half = 466.6438, 494.4487
    y_point_two, y_point_three = 298.5902, 277.7923
    points = []
    for drawing in drawings:
        if drawing["type"] != "f":
            continue
        color = tuple(round(channel, 3) for channel in drawing["fill"])
        if color != (0.835, 0.369, 0.0) or len(drawing["items"]) != 4:
            continue
        marker = drawing["rect"]
        x, y = (marker.x0 + marker.x1) / 2, (marker.y0 + marker.y1) / 2
        if not (466 < x < 556 and 237 < y < 298 and abs(x - 526.365) > 0.01):
            continue  # The final condition removes the legend's data marker.
        rate = 0.5 * (x - x0) / (x_half - x0)
        efficiency = 0.2 + 0.1 * (y_point_two - y) / (y_point_two - y_point_three)
        points.append((rate, efficiency))
    points.sort()
    assert len(points) == 7
    for rate, efficiency in points:
        print(f"Fig. 3d: measurement rate {rate:.3f} MHz, efficiency {efficiency:.3f}")
    peak_rate, peak_efficiency = max(points, key=lambda point: point[1])
    assert isclose(peak_rate, 0.100, abs_tol=0.001)
    assert isclose(peak_efficiency, 0.470, abs_tol=0.001)
    assert isclose(points[-1][1], 0.231, abs_tol=0.001)
    return points


def calibrated_measurement_rate():
    readout_lifetime_rate = 2 * pi * 1.8  # Radians per microsecond.
    theta = atan(2 * 0.434 / 1.8)
    integration_time = 5.0
    argument = readout_lifetime_rate * integration_time / 2
    beta = 4 * 20.5 * theta**2 * (argument - 1 + exp(-argument))
    return 0.11 * beta / integration_time / (2 * pi)


def analytical_rates(return_rate, flag_rate, pump, width, correlation):
    ground_bright_width = return_rate / 2 + width / 4
    ground_pumped_width = flag_rate / 2 + width / 2
    determinant = ground_bright_width * ground_pumped_width + pump**2
    between_states = (return_rate + flag_rate) / 2 + (0.75 - correlation / sqrt(2)) * width
    conversion = return_rate * flag_rate * pump**2 / determinant**2
    flagged = 2 * flag_rate * pump**2 * (return_rate + 2 * ground_pumped_width) / (
        determinant * (between_states * flag_rate + 2 * pump**2 * (1 + flag_rate / return_rate))
    )
    coherent_return = (1 - return_rate * ground_pumped_width / determinant) ** 2
    return conversion, flagged, coherent_return


def explicit_density_matrix(return_rate, flag_rate, pump, width, correlation):
    ground, bright, pumped, flag = np.eye(4)
    flux = 1e-9 * min(return_rate, flag_rate)
    drive = sqrt(return_rate * flux)
    half_hamiltonian = drive * np.outer(bright, ground) + pump * np.outer(bright, pumped)
    hamiltonian = half_hamiltonian + half_hamiltonian.T
    dissipators = (
        sqrt(return_rate) * np.outer(ground, bright),
        sqrt(flag_rate) * np.outer(flag, pumped),
        sqrt(0.02) * np.outer(ground, flag),
        np.diag([0, sqrt(width / 2), correlation * sqrt(width), 0]),
        np.diag([0, 0, sqrt((1 - correlation**2) * width), 0]),
    )

    def evolve(rho):
        derivative = -1j * (hamiltonian @ rho - rho @ hamiltonian)
        for operator in dissipators:
            intensity = operator.T @ operator
            derivative += operator @ rho @ operator.T - (intensity @ rho + rho @ intensity) / 2
        return derivative.reshape(-1)

    generator = np.column_stack([evolve(basis) for basis in np.eye(16).reshape(16, 4, 4)])
    generator[0] = np.eye(4).reshape(-1)
    constraints = np.zeros(16)
    constraints[0] = 1
    rho = np.linalg.solve(generator, constraints).reshape(4, 4)
    excitation_flux = flag_rate * rho[2, 2].real
    reflected_field = 1 - 1j * sqrt(return_rate / flux) * rho[1, 0]
    reflected_flux = flux + 2 * drive * rho[1, 0].imag + return_rate * rho[1, 1].real
    return excitation_flux / flux, abs(reflected_field) ** 2, reflected_flux / flux


def check_models(observed):
    return_rate, flag_rate, pump = 7.26, 1.32, 2.17
    for width in (0, 0.12, 1, 3.77, 10):
        for correlation in (-1, -0.4, 0, 0.7, 1):
            amplitude, flagged, coherent_return = analytical_rates(
                return_rate, flag_rate, pump, width, correlation
            )
            flag_check, coherent_check, reflected = explicit_density_matrix(
                return_rate, flag_rate, pump, width, correlation
            )
            assert isclose(flagged, flag_check, abs_tol=1e-6)
            assert isclose(coherent_return, coherent_check, abs_tol=1e-6)
            assert isclose(flagged + reflected, 1, abs_tol=1e-6)
            assert amplitude <= flagged + 1e-12
    print("Verified 25 density matrices and input-count balance")

    width = 4.10 - 0.33
    zero_width_determinant = return_rate * flag_rate / 4 + pump**2
    linear_width = return_rate / 4 + flag_rate / 8
    needed = sqrt(return_rate * flag_rate * pump**2 / observed) - zero_width_determinant
    maximum_loss_width = 4 * (sqrt(linear_width**2 + needed / 2) - linear_width)
    assert isclose(maximum_loss_width, 2.93, abs_tol=0.01)
    print(f"Largest loss-only width at perfect flag reporting: {maximum_loss_width:.2f} MHz")
    for correlation in (-1, 0, 1):
        amplitude, flagged, coherent_return = analytical_rates(
            return_rate, flag_rate, pump, width, correlation
        )
        print(
            f"Correlation {correlation:+d}: squared amplitude {amplitude:.3f}, "
            f"flag {flagged:.3f}, incoherent reflection {1 - flagged - coherent_return:.3f}, "
            f"registered/flag {observed / flagged:.3f}"
        )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manuscript_pdf", type=Path)
    args = parser.parse_args()
    measurement_rate, observed_efficiency = read_efficiencies(args.manuscript_pdf)[-1]
    calibrated = calibrated_measurement_rate()
    assert isclose(measurement_rate, calibrated, abs_tol=0.002)
    print(f"Calibration at 20.5 readout photons: {calibrated:.3f} MHz")
    check_models(observed_efficiency)
