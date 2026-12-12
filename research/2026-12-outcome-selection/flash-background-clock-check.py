"""Check masking of a Poisson mass flash by branch-independent matter."""

import argparse
import hashlib
from math import ceil, cos, cosh, exp, log1p, pi, sin, sqrt, tanh
from pathlib import Path

import fitz
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq, minimize


REFERENCE_PDF = "3f43b60e49ad98f39c07f05dbb2842ce6a0d8178291922f63639b72d053031af"


def localization(plus, minus, background):
    return ((np.sqrt(plus + background) - np.sqrt(minus + background))**2).sum() / 2


def best_background(plus, minus, budget):
    difference, total = abs(plus - minus), plus + minus
    contrast = brentq(lambda scale: np.maximum(0, difference - total * scale).sum() - 2 * budget * scale,
                      0, 1, xtol=1e-14)
    return np.maximum(0, difference / contrast - total) / 2


def check_mass_budget():
    rng = np.random.default_rng(68342)
    for _ in range(32):
        plus, minus = rng.dirichlet(np.ones(7), 2)
        budget = rng.uniform(0.1, 3)
        background = best_background(plus, minus, budget)
        fitted = minimize(lambda x: localization(plus, minus, x), np.full(len(plus), budget / len(plus)),
                          method="SLSQP", bounds=[(0, None)] * len(plus),
                          constraints={"type": "eq", "fun": lambda x: x.sum() - budget},
                          options={"ftol": 1e-13, "maxiter": 300})
        if not fitted.success:
            raise ArithmeticError(fitted.message)
        np.testing.assert_allclose(background.sum(), budget, atol=1e-12)
        actual = localization(plus, minus, background)
        np.testing.assert_allclose(actual, fitted.fun, atol=2e-11)
        tv_mass = abs(plus - minus).sum() / 2
        assert actual >= 1 + budget - sqrt((1 + budget)**2 - tv_mass**2) - 1e-13
        exact = 1 / (sqrt(1 + budget / 2) + sqrt(budget / 2))**2
        np.testing.assert_allclose(localization(np.array([1., 0.]), np.array([0., 1.]), budget / 2), exact)
    print("Matched the mass allocation formula to 32 constrained numerical minimizations.")


def check_clock():
    for beta in (0.1, 0.5, 1, 2, 10, 100):
        positive, negative = 1 + beta, beta
        step = log1p(1 / beta)
        k = ceil(np.log(99) / step)
        size = 2 * k - 1
        diagonal = np.full(size, -(positive + negative))
        generator = np.diag(diagonal) + np.diag(np.full(size - 1, positive), 1) + np.diag(np.full(size - 1, negative), -1)
        absorption = np.zeros(size)
        absorption[0] += negative
        absorption[-1] += positive
        lower_exit = np.zeros(size)
        lower_exit[0] = negative
        alpha = k * step / 2
        error = 1 / (1 + exp(2 * alpha))
        wait = k * tanh(alpha)
        right_sides = np.column_stack((np.ones(size), lower_exit))
        moments = np.linalg.solve(-generator, right_sides)[k - 1]
        np.testing.assert_allclose(moments, [wait, error], rtol=2e-9)
        for s in (0.001, 0.01, 0.1):
            angle = np.arccosh((s + positive + negative) / (2 * sqrt(positive * negative)))
            expected = cosh(alpha) / cosh(k * angle)
            result = np.linalg.solve(s * np.eye(size) - generator, absorption)[k - 1]
            np.testing.assert_allclose(result, expected, rtol=2e-9)
        gamma = 1 / (sqrt(positive) + sqrt(negative))**2
        print(f"beta={beta:g}: relative localization={gamma:.7f},"
              f" probe noise multiplier={1 + 2 * beta:g},"
              f" mean wait times vacuum rate={wait:.5f}, wrong fraction={error:.5f}.")
    print("Checked all waiting transforms against the transient generator.")


def check_feedback():
    for phase in (0.03, 0.1, 0.35, 0.8, 1.5):
        beta = (1 / sin(phase) - 1) / 2
        attenuation = 1 + 2 * beta - 2 * sqrt(beta * (1 + beta)) * cos(phase)
        np.testing.assert_allclose(attenuation, sin(phase), atol=2e-14)
        for nearby in (beta * 0.98, beta * 1.02):
            assert 1 + 2 * nearby - 2 * sqrt(nearby * (1 + nearby)) * cos(phase) >= attenuation
    print("Verified the opposite background trends of localization and probe noise, and the total source minimum.")


def circular_segment(radius, height):
    if radius <= height:
        return 0.0
    ratio = height / radius
    return radius**2 * (np.arccos(ratio) - ratio * np.sqrt(1 - ratio**2))


def exclusive_fraction(slit_nm, film_nm, period_nm, radius_nm, offset_nm):
    width, thickness, period, offset = np.array([slit_nm, film_nm, period_nm, offset_nm]) / radius_nm
    assert 0 < width < period and width < 2 and abs(offset) <= thickness / 2

    def cross_section(x):
        relative = (x + period / 2) % period - period / 2
        lateral_gap = max(width / 2 - abs(relative), 0)
        z_min = thickness / 2 + sqrt(1 - lateral_gap**2)
        radius = sqrt(max(0, 1 - x**2))
        return circular_segment(radius, z_min - offset) + circular_segment(radius, z_min + offset)

    blocks = ceil(1 / period) + 1
    points = [center + shift for n in range(-blocks, blocks + 1)
              for center in (n * period,) for shift in (-width / 2, 0, width / 2)
              if -1 < center + shift < 1]
    integral = quad(cross_section, -1, 1, points=sorted(points), epsabs=2e-13, limit=200)[0]
    return integral / (4 * pi / 3)


def read_geometry(pdf):
    with fitz.open(stream=pdf, filetype="pdf") as paper:
        text = " ".join(paper[index].get_text() for index in (11, 12)).replace("\n", " ")
    normalized = " ".join(text.split())
    assert "period of 100 nm and an opening width of 50 nm (Figure 4a) and 75 nm (Figure 4b)" in normalized
    assert "10 nm thin membrane" in normalized
    return (50.0, 75.0), 10.0, 100.0


def check_grating(pdf):
    widths, thickness, pitch = read_geometry(pdf)
    radius = 100.0
    for width in widths:
        critical_radius = (width**2 + thickness**2) / (4 * thickness)
        half_range = thickness / 2 + sqrt(radius**2 - (width / 2)**2) - radius
        fraction = exclusive_fraction(width, thickness, pitch, radius, 0)
        assert (fraction == 0) == (half_range >= 0)
        distance = max(0, half_range)
        if distance:
            assert exclusive_fraction(width, thickness, pitch, radius, distance * 0.999) == 0
            assert exclusive_fraction(width, thickness, pitch, radius, distance * 1.2) > 0
        print(f"Slit width={width:g} nm, thickness={thickness:g} nm: critical radius={critical_radius:.4f} nm,"
              f" exact-rate fraction at center={fraction:.9g}, full-mask half-width={distance:.6f} nm.")
        print(f"  Full-mask traversal time at 150 m/s: {2 * distance / 150 * 1000:.5f} ps.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    pdf = parser.parse_args().pdf.read_bytes()
    if hashlib.sha256(pdf).hexdigest() != REFERENCE_PDF:
        parser.error("use the linked arXiv v1 PDF")
    check_mass_budget()
    check_clock()
    check_feedback()
    check_grating(pdf)


if __name__ == "__main__":
    main()
