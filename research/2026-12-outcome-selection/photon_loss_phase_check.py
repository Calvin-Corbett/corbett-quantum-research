"""Check for phase in the measured odd sector after a binomial-code idle."""

import argparse
import hashlib
from math import comb, exp, pi, sqrt
from pathlib import Path

import numpy as np
from openpyxl import load_workbook
from scipy.integrate import quad

from marti_threshold_check import fit_density, parity_operators


WORKBOOK_MD5 = "0b60ab3ecac2f3ad7d4fdc9e701de946"
GRIDS = (("prepared", 11), ("90 us without correction", 49), ("90 us with correction", 86))


def read_grid(sheet, header):
    table = list(sheet.iter_rows(min_row=header, max_row=header + 31,
                                 min_col=1, max_col=32, values_only=True))
    real, imaginary = np.meshgrid(table[0][1:], [row[0] for row in table[1:]])
    parity = np.array([row[1:] for row in table[1:]])
    assert real.shape == imaginary.shape == parity.shape == (31, 31)
    assert np.max(abs(parity)) <= 1
    return (real + 1j*imaginary).ravel(), parity.ravel()


def linear_odd_coherence(operators, response):
    dimension = operators.shape[-1]
    pairs = [(i, j) for i in range(dimension) for j in range(i + 1, dimension)]
    diagonal = operators.diagonal(axis1=1, axis2=2).real
    columns = [diagonal[:, 1:] - diagonal[:, :1], np.ones(len(response))]
    for i, j in pairs:
        columns.extend((2*operators[:, i, j].real, 2*operators[:, i, j].imag))
    design = np.column_stack(columns)
    estimate = np.linalg.lstsq(design, response - diagonal[:, 0], rcond=None)[0]
    index = dimension + 2*pairs.index((1, 3))
    return estimate[index] + 1j*estimate[index + 1]


def loss_weight(survival, losses):
    return survival**2 * (1-survival)**losses * sqrt(comb(1+losses, losses)*comb(3+losses, losses))


def background_cap(initial_odd, tail_population, survival_low, survival_high):
    # The weights decrease for losses >= 2 and eta^2(1-eta)^2 decreases above 1/2.
    assert survival_low > 0.5 and (1-survival_low)*sqrt(24)/3 < 1
    return survival_high**2 * initial_odd + loss_weight(survival_low, 2)*sqrt(tail_population)


def phase_factor(wait, lifetime, detuning):
    rate = 1/lifetime
    exponent = rate - 1j*detuning
    return (rate/exponent) * np.expm1(-wait*exponent) / np.expm1(-wait*rate)


def check_loss_model():
    rng = np.random.default_rng(578)
    for _ in range(150):
        vector = rng.normal(size=18) + 1j*rng.normal(size=18)
        vector /= np.linalg.norm(vector)
        survival = rng.uniform(0.84, 0.88)
        without_one_loss = sum(loss_weight(survival, k) * vector[1+k]*vector[3+k].conjugate()
                               for k in range(15) if k != 1)
        ceiling = background_cap(abs(vector[1]*vector[3]), np.linalg.norm(vector[5:])**2, 0.84, 0.88)
        assert abs(without_one_loss) <= ceiling + 1e-13
    np.testing.assert_allclose(phase_factor(90, 578, 0), 1)
    np.testing.assert_allclose(abs(phase_factor(90, 578, 2*pi/90)), 0.0247743052, atol=1e-10)
    detuning = 1.7*pi/90
    integrand = lambda time: np.exp(-time/578 + 1j*detuning*time)
    integral = quad(integrand, 0, 90, complex_func=True)[0] / (578*(1-exp(-90/578)))
    np.testing.assert_allclose(phase_factor(90, 578, detuning), integral, atol=1e-13)


def describe(path):
    with path.open("rb") as stream:
        if hashlib.file_digest(stream, "md5").hexdigest() != WORKBOOK_MD5:
            raise ValueError("Use the published Figure 2 source workbook specified in the research note.")
    sheet = load_workbook(path, read_only=True, data_only=True)["Figure 2(b-e) data"]
    print("Grid                       E parity(0)  fitted |rho13|  fitted |rho24|  linear |rho13|  p>=5")
    for case, row in GRIDS:
        alpha, response = read_grid(sheet, row)
        for dimension in (8, 12, 16):
            operators = parity_operators(alpha, dimension)
            state, _ = fit_density(operators, response)
            population = state.diagonal().real
            linear = f"{abs(linear_odd_coherence(operators, response)):.6f}" if dimension == 8 else "   -    "
            origin = response[np.argmin(abs(alpha))]
            print(f"{case:25s} {origin:10.4f}  {abs(state[1,3]):13.6f}  {abs(state[2,4]):13.6f}  "
                  f"{linear:>14s}  {population[5:].sum():.6f}")
        for factor in (0.95, 1.05):
            state, _ = fit_density(parity_operators(factor*alpha, 12), response)
            print(f"  displacement scale {factor:.2f}: |rho13|={abs(state[1,3]):.6f}, "
                  f"p>=5={state.diagonal().real[5:].sum():.6f}")

    ceiling = background_cap(0.04, 0.05, 0.84, 0.88)
    print(f"Background-only ceiling with stated preparation budgets: {ceiling:.6f}")
    print(f"Same ceiling allowing the illustrative heating budget: {ceiling + 0.003*(1+2.5)/2:.6f}")
    print(f"Relative one-loss phase at detuning 1/90 us: {abs(phase_factor(90,578,2*pi/90)):.6f}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source_xlsx", type=Path)
    args = parser.parse_args()
    check_loss_model()
    describe(args.source_xlsx)


if __name__ == "__main__":
    main()
