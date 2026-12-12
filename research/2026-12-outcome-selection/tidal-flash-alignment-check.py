"""Check the transported quadrature identities against motion and source PDFs."""

import argparse
import hashlib
import re
from pathlib import Path

import fitz
import numpy as np
from scipy.constants import G
from scipy.integrate import quad, solve_ivp


ION_SHA256 = "d8d3577bdc4262737c529108fbd04a7bfce3e0c3b01f55f3a184c96ff42e3234"
SOURCE_SHA256 = "6da22b1a4ef1c76dd535d45c83d2c7ce01a00eca42cf881178acc0f9a0c7dd14"


def pdf_text(path, expected):
    data = path.read_bytes()
    assert hashlib.sha256(data).hexdigest() == expected
    with fitz.open(stream=data, filetype="pdf") as paper:
        return " ".join(" ".join(page.get_text().split()) for page in paper)


def assert_quadrature_sweep():
    # Invert the physical forward trajectory starting at -age, with terminal time zero.
    def terminal_row(age, curvature):
        def motion(time, flattened):
            generator = np.array([[0., 1.], [-curvature(time), 0.]])
            return (generator @ flattened.reshape(2, 2)).ravel()

        forward = solve_ivp(motion, [-age, 0], np.eye(2).ravel(), rtol=2e-12, atol=4e-14)
        matrix = forward.y[:, -1].reshape(2, 2)
        np.testing.assert_allclose(np.linalg.det(matrix), 1, atol=4e-12)
        return np.linalg.solve(matrix.T, [1, age])

    curvature = lambda time: .2 + .9 * np.cos(2 * time)
    sweep = []
    for age in (.1, .4, .95, 1.4, 2.):
        step = 3e-6
        row = terminal_row(age, curvature)
        derivative = (terminal_row(age + step, curvature) - terminal_row(age - step, curvature)) / (2 * step)
        wedge = np.linalg.det(np.stack([row, derivative]))
        np.testing.assert_allclose(wedge, -age**2 * curvature(-age), rtol=2e-8, atol=2e-10)
        sweep.append(wedge)
    assert min(sweep) < 0 < max(sweep)

    # Coasting freezes the terminal measured direction, even after a later spring segment.
    def coast(time):
        return .8 * max(0., time + .7)**2

    first = terminal_row(.8, coast)
    assert abs(first[1]) > 0
    for age in (1., 1.2, 1.5):
        np.testing.assert_allclose(terminal_row(age, coast), first, atol=1e-9)

    for spring in (-.7, .7):
        age = .003
        np.testing.assert_allclose(terminal_row(age, lambda _: spring)[1] / age**3,
                                   -spring / 3, rtol=1e-6)
    print("Time-dependent sweep verified in both directions; coasting freezes a rotated quadrature.")


def source_examples(ion, source):
    ion_hz = float(re.search(r"ω/2π = ([\d.]+) MHz", ion)[1]) * 1e6
    source_mass = float(re.search(r"mass ms = \(([\d.]+)\s*±\s*[\d.]+\) mg", source)[1]) * 1e-6
    distances = np.array([float(distance) for distance in
                          re.search(r"was varied between ([\d.]+) mm and ([\d.]+) mm", source).groups()]) * 1e-3
    pendulum_hz = float(re.search(r"resonance frequency f0 = ([\d.]+) mHz", source)[1]) * 1e-3
    gradients = 2 * G * source_mass / distances**3
    ion_curvature = (2 * np.pi * ion_hz)**2
    pendulum_curvature = (2 * np.pi * pendulum_hz)**2

    cap = 20_000.
    inner, outer = .001, 1.
    coefficient = 8 * np.pi / (3 * np.sqrt(3))
    angular = 2 * np.pi * quad(lambda cosine: max(0, 3 * cosine**2 - 1), -1, 1,
                              points=[-1 / np.sqrt(3), 1 / np.sqrt(3)])[0]
    radial = quad(lambda radius: 1 / radius, inner, outer)[0]
    sharp_bound = coefficient * G * cap * np.log(outer / inner)
    np.testing.assert_allclose(sharp_bound, angular * radial * G * cap, rtol=3e-13)
    needed_density = ion_curvature / (coefficient * G * np.log(outer / inner))
    print(f"Published sphere at {distances * 1e3} mm: axial |curvature| {gradients} s^-2.")
    print(f"Closest sphere curvature/trap curvature: {gradients[0] / ion_curvature:.4g} (ion),"
          f" {gradients[0] / pendulum_curvature:.4g} (ideal translation at the pendulum frequency).")
    print(f"Optimized shell: {sharp_bound:.6g} s^-2, ratio to ion spring {sharp_bound / ion_curvature:.4g}.")
    print(f"Newtonian extrapolation of shell density needed to cancel ion spring: {needed_density:.4g} kg/m^3.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ion", type=Path)
    parser.add_argument("source", type=Path)
    inputs = parser.parse_args()
    assert_quadrature_sweep()
    source_examples(pdf_text(inputs.ion, ION_SHA256), pdf_text(inputs.source, SOURCE_SHA256))


if __name__ == "__main__":
    main()
