"""Check a Galilean transported flash instrument and a trapped-ion crossing."""

import argparse
import hashlib
import re
from pathlib import Path

import fitz
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.constants import atomic_mass, hbar
from scipy.integrate import quad, simpson
from scipy.linalg import eigvalsh, expm
from scipy.special import erf
from scipy.stats import norm


PDF_SHA256 = "d8d3577bdc4262737c529108fbd04a7bfce3e0c3b01f55f3a184c96ff42e3234"


def coefficients(age):
    return np.cos(age) + age * np.sin(age), age * np.cos(age) - np.sin(age)


def check_transport():
    harmonic = np.array([[0., 1.], [-1., 0.]])
    free = np.array([[0., 1.], [0., 0.]])
    for age in (.01, .3, .7, 1.7, 3.):
        projection = np.array([1., age])
        np.testing.assert_allclose(projection @ expm(-age * harmonic), coefficients(age), atol=1e-13)
        np.testing.assert_allclose(projection @ expm(-age * free), [1, 0], atol=1e-13)
        angle = np.arctan(age) - age
        np.testing.assert_allclose(np.array(coefficients(age)),
                                   np.hypot(1, age) * np.array([np.cos(angle), np.sin(angle)]), atol=1e-13)
    first, second = np.array(coefficients(.5)), np.array(coefficients(1.5))
    bracket = np.linalg.det(np.stack([first, second]))
    assert bracket < 0
    print(f"Harmonic quadrature bracket at the two illustrative ages: {bracket:.8f} in oscillator units.")


def check_instrument():
    dimension = 10
    lowering = np.diag(np.sqrt(np.arange(1, dimension)), k=1)
    position = (lowering + lowering.T) / np.sqrt(2)
    spectrum, eigenvectors = np.linalg.eigh(position)
    number = np.arange(dimension)
    nodes, weights = leggauss(12)
    x = np.linspace(-26, 26, 1201)
    operators = []
    for age in (nodes + 1) * .9:
        angle = np.arctan(age) - age
        rotated = np.exp(1j * number * angle)[:, None] * eigenvectors
        marking = np.sqrt(norm.pdf(x[:, None], np.hypot(1, age) * spectrum, .6))
        operators.append(np.einsum("in,xn,jn->xij", rotated, marking, rotated.conj()))
    operators = np.stack(operators)
    weights = weights / 2
    average = np.einsum("s,sxij->xij", weights, operators)
    incoherent = simpson(np.einsum("s,sxij,sxjk->xik", weights, operators, operators), x=x, axis=0)
    coherent = simpson(average @ average, x=x, axis=0)
    deviation = operators - average
    variance = simpson(np.einsum("s,sxij,sxjk->xik", weights, deviation, deviation), x=x, axis=0)
    np.testing.assert_allclose(incoherent, np.eye(dimension), atol=2e-13)
    np.testing.assert_allclose(incoherent - coherent, variance, atol=2e-13)
    minimum, maximum = eigvalsh(coherent)[[0, -1]]
    assert 0 < minimum < maximum < 1
    print(f"Truncated harmonic instrument: tagged intensity is identity; coherent intensity range [{minimum:.7f}, {maximum:.7f}].")


def read_experiment(pdf):
    with fitz.open(stream=pdf, filetype="pdf") as paper:
        text = " ".join(" ".join(page.get_text().split()) for page in paper)
    mass_number = float(re.search(r"single (171)Yb\+ ion", text)[1])
    frequency = float(re.search(r"ω/2π = ([\d.]+) MHz", text)[1]) * 1e6
    separation = float(re.search(r"spacial separation of ([\d.]+) nm", text)[1])
    contrast = re.search(r"Contrast of C0 = (0\.19)\((2)\)", text)
    print(f"Published: Yb-{mass_number:g}, axial frequency={frequency / 1e6:g} MHz,"
          f" maximum separation={separation:g} nm, motional fringe contrast={contrast[1]}({contrast[2]}).")
    ground_width = np.sqrt(hbar / (2 * mass_number * atomic_mass * 2 * np.pi * frequency)) * 1e9
    return frequency, separation / 2, ground_width


def crossing_bias(span, displacement, ground_width, smearing):
    def integrand(age):
        _, momentum = coefficients(age)
        width = np.hypot(smearing, ground_width * np.hypot(1, age))
        return erf(displacement * abs(momentum) / (np.sqrt(2) * width))

    return quad(integrand, 0, span, epsabs=1e-11)[0] / span


def verify_crossing(frequency, displacement, ground_width):
    smearing = 100.
    print(f"Ground position RMS width: {ground_width:.5f} nm; assumed smearing RMS: {smearing:g} nm.")
    for microseconds in (.05, .10, .25, .50):
        span = 2 * np.pi * frequency * microseconds * 1e-6
        bias = crossing_bias(span, displacement, ground_width, smearing)
        print(f"Memory={microseconds:.2f} us: mark bias={bias:.8f}, optimum one-mark accuracy={(1 + bias) / 2:.7%}.")

    short = 0.005
    coefficient = np.sqrt(2 / np.pi) * displacement / (12 * np.hypot(smearing, ground_width))
    np.testing.assert_allclose(crossing_bias(short, displacement, ground_width, smearing) / short**3,
                               coefficient, rtol=5e-6)
    nodes, weights = leggauss(48)
    age = (nodes + 1) * np.pi / 2
    _, momentum = coefficients(age)
    width = np.hypot(smearing, ground_width * np.hypot(1, age))
    grid = np.linspace(-1300, 1300, 11001)
    density = norm.pdf(grid[:, None], displacement * momentum, width) @ (weights / 2)
    direct = simpson(abs(density - density[::-1]), x=grid) / 2
    assert (density[:len(grid) // 2] >= density[::-1][:len(grid) // 2]).all()
    np.testing.assert_allclose(direct, crossing_bias(np.pi, displacement, ground_width, smearing), atol=2e-8)
    print("Verified the cubic onset and checked the one-mark bias by direct Gaussian-mixture comparison.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    pdf = parser.parse_args().pdf.read_bytes()
    if hashlib.sha256(pdf).hexdigest() != PDF_SHA256:
        parser.error("use the linked arXiv source PDF")
    check_transport()
    check_instrument()
    verify_crossing(*read_experiment(pdf))


if __name__ == "__main__":
    main()
