"""Check the finite-time feedback model and its bounded-gain continuation."""

import argparse
import hashlib
import re
import unicodedata
from pathlib import Path

import fitz
import numpy as np
from scipy.integrate import quad
from scipy.linalg import solve_banded
from scipy.special import xlogy


SOURCE_SHA256 = "55ebf67c2000fa40ba8999a57cc76505a01193aeb1d6c00408cc09ca777c07e8"


def entropy(p):
    return -xlogy(p, p) - xlogy(1 - p, 1 - p)


def gain_squared(p, rate, ceiling_squared):
    return np.minimum(ceiling_squared, rate / (p * (1 - p)))


def capped_exit_mean(epsilon, rate, ceiling_squared):
    threshold = .5 * (1 - np.sqrt(max(0, 1 - 4 * rate / ceiling_squared)))
    dividers = [threshold] if epsilon < threshold < .5 else None

    def integrand(p):
        diffusion = (p * (1 - p))**2 * gain_squared(p, rate, ceiling_squared)
        return 2 * (p - epsilon) / diffusion

    return quad(integrand, epsilon, .5, points=dividers, epsabs=1e-10)[0]


def dirichlet_solution(grid, second_derivative):
    step = grid[1] - grid[0]
    size = len(grid) - 2
    matrix = np.full((3, size), 1.)
    matrix[1] = -2.
    solution = solve_banded((1, 1), matrix, second_derivative(grid[1:-1]) * step**2)
    return np.r_[0., solution, 0.]


def check_dynamics():
    rate, ceiling_squared = 1., 16.
    for epsilon in (.1, .025, .006):
        grid = np.linspace(epsilon, 1 - epsilon, 40001)

        def diffusivity(p):
            return (p * (1 - p))**2 * gain_squared(p, rate, ceiling_squared)

        capped_time = dirichlet_solution(grid, lambda p: -2 / diffusivity(p))
        at_half = len(grid) // 2
        np.testing.assert_allclose(capped_time[at_half], capped_exit_mean(epsilon, rate, ceiling_squared), rtol=4e-7)

        uncapped_time = dirichlet_solution(grid, lambda p: -2 / (rate * p * (1 - p)))
        exact_uncapped = 2 * (entropy(grid) - entropy(epsilon)) / rate
        np.testing.assert_allclose(uncapped_time, exact_uncapped, rtol=0, atol=2e-7)

        # Multiply the branch-1 mean energy by its probability p. Its generator
        # equation is (a/2) v'' = -p u_1^2 = -a/p, also with a finite gain cap.
        branch_one_energy = dirichlet_solution(grid, lambda p: -2 / p)
        raw = -2 * xlogy(grid, grid)
        expected = raw - np.linspace(raw[0], raw[-1], len(grid))
        np.testing.assert_allclose(branch_one_energy, expected, rtol=0, atol=2e-7)
        average_energy = branch_one_energy + branch_one_energy[::-1]
        np.testing.assert_allclose(average_energy, 2 * (entropy(grid) - entropy(epsilon)), rtol=0, atol=3e-7)

    for p0 in (.17, .5, .81):
        conditional = np.array([-2 * np.log(1 - p0), -2 * np.log(p0)])
        np.testing.assert_allclose(np.dot([1 - p0, p0], conditional), 2 * entropy(p0))
    finite_difference = (capped_exit_mean(1e-7, rate, ceiling_squared)
                         - capped_exit_mean(1e-6, rate, ceiling_squared)) / np.log(10)
    np.testing.assert_allclose(finite_difference, 2 / ceiling_squared, rtol=2e-5)
    print("The boundary-value solver reproduces the means, energy identity, and logarithmic cap penalty.")


def observed_scale(pdf):
    data = pdf.read_bytes()
    assert hashlib.sha256(data).hexdigest() == SOURCE_SHA256
    with fitz.open(stream=data, filetype="pdf") as paper:
        raw = " ".join(" ".join(page.get_text().split()) for page in paper)
    source = unicodedata.normalize("NFKC", raw)
    exposure = float(re.search(r"Histograms of Vm\(τ\s*=\s*([\d.]+) μs\)", source)[1]) * 1e-6
    strength = float(re.search(r"θ = π/2 with S = ([\d.]+)", source)[1].rstrip("."))
    efficiency = float(re.search(r"expected dependence for η = ([\d.]+)", source)[1].rstrip("."))

    calibrated_gain_squared = strength / exposure
    rate = calibrated_gain_squared / 4
    ceiling_squared = 4 * calibrated_gain_squared  # Illustrative cap, not measured.
    print(f"Readout scale S/t = {calibrated_gain_squared:.5g}/s, reported efficiency {efficiency:g}.")
    print(f"Ideal exact mean with matching initial strength: {2 * entropy(.5) / rate * 1e6:.6f} us.")
    for epsilon in (.05, .01, .001, .0001):
        ideal = 2 * (entropy(.5) - entropy(epsilon)) / rate
        capped = capped_exit_mean(epsilon, rate, ceiling_squared)
        photons = (entropy(.5) - entropy(epsilon)) / (2 * efficiency)
        print(f"Posterior error {epsilon:g}: ideal {ideal * 1e6:.6f} us, capped {capped * 1e6:.6f} us,"
              f" centered model emitted occupation {photons:.5f}.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("murch_pdf", type=Path)
    inputs = parser.parse_args()
    check_dynamics()
    observed_scale(inputs.murch_pdf)
