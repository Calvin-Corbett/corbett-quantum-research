"""Numerical and symbolic checks of the retarded quadrupole response."""

from math import exp, factorial, pi, sin, sqrt

import numpy as np
from scipy.integrate import quad
import sympy as sp


def verify_linear_curvature():
    t, radius, c, gravity = sp.symbols("t R c G", positive=True)
    moment = sp.Function("Q")(t - radius / c)
    retarded = moment / radius
    radial_h00 = gravity / c**2 * (sp.diff(retarded, radius, 2)
                                  - sp.diff(retarded, radius) / radius)
    radial_h0z = 2 * gravity / c**3 * sp.diff(retarded, t, radius)
    radial_hzz = 2 * gravity / c**4 * sp.diff(retarded, t, 2) + radial_h00
    curvature = (sp.diff(radial_h0z, t, radius) / c
                 - sp.diff(radial_h00, radius, 2) / 2
                 - sp.diff(radial_hzz, t, 2) / (2 * c**2))
    expected = 18 * gravity / radius**5 * (
        moment + radius / c * sp.diff(moment, t)
        + radius**2 / (3 * c**2) * sp.diff(moment, t, 2))
    assert sp.simplify(-c**2 * curvature - expected) == 0

    x, y, z = sp.symbols("x y z", real=True)
    space = (x, y, z)
    shape = (1 - x*x - y*y - z*z)**4
    tensor = sp.diag(-sp.Rational(1, 2), -sp.Rational(1, 2), 1)
    distribution = sp.Function("w")(t) * shape * tensor
    current = [-sum(sp.diff(distribution[i, j], t, space[j]) for j in range(3))
               for i in range(3)]
    density = sum(sp.diff(distribution[i, j], space[i], space[j])
                  for i in range(3) for j in range(3))
    stress = distribution.diff(t, 2)
    assert sp.expand(sp.diff(density, t)
                     + sum(sp.diff(current[i], space[i]) for i in range(3))) == 0
    for i in range(3):
        assert sp.expand(sp.diff(current[i], t)
                         + sum(sp.diff(stress[i, j], space[j]) for j in range(3))) == 0
    q_weight = z*z - (x*x + y*y + z*z) / 3
    assert sum(tensor[i, j] * sp.diff(q_weight, space[i], space[j])
               for i in range(3) for j in range(3)) == 2
    print("6 exact curvature, conservation and quadrupole identities passed")


def verify_retarded_smearing():
    a = 0.5
    checks = 0
    for shape_order in (1, 2, 4):
        normalization = quad(lambda r: 4 * pi * r*r * (1 - (r/a)**2)**shape_order, 0, a)[0]

        def sphere_profile(r):
            return (1 - (r/a)**2)**shape_order / normalization

        def slice_profile(s):
            return (pi * a*a / (shape_order + 1)
                    * (1 - (s/a)**2)**(shape_order + 1) / normalization)

        for frequency in (0.1, 1.6, 8.0):
            for radius in (0.75, 1.2, 2.5):
                for retarded_time in (0.3, 1.9):
                    def angular_integrand(r, cosine):
                        distance = sqrt(radius*radius + r*r - 2 * radius * r * cosine)
                        return sin(frequency * (retarded_time + radius - distance)) / distance

                    direct = quad(lambda r: 2 * pi * r*r * sphere_profile(r)
                                  * quad(lambda cosine: angular_integrand(r, cosine), -1, 1)[0],
                                  0, a)[0]
                    convolution = quad(lambda s: slice_profile(s)
                                       * sin(frequency * (retarded_time + s)), -a, a)[0]
                    assert np.isclose(radius * direct, convolution, rtol=0, atol=2e-11)
                    checks += 1
    print(f"{checks} exact finite-source retardation cases passed")


def verify_radius_inversion():
    rng = np.random.default_rng(7813)
    for _ in range(96):
        radii = np.sort(rng.uniform(0.25, 10, 3))
        time_derivatives = rng.normal(size=3)
        normalized_readings = time_derivatives[0] + radii * time_derivatives[1] + (
            radii**2 * time_derivatives[2] / 3)
        weights = np.array([
            np.prod([radii[j] / (radii[i] - radii[j]) for j in range(3) if i != j])
            for i in range(3)
        ])
        assert np.isclose(weights @ normalized_readings, time_derivatives[0], atol=2e-10)
    print("96 three-radius reconstructions passed")


def ramp(z, order):
    return 1 - exp(-z) * sum(z**j / factorial(j) for j in range(order))


def response(z, ratio, order):
    return ramp(z, order) + ratio * exp(-z) * z**(order - 1) / factorial(order - 1)


def verify_event_calibration():
    checks = 0
    for order in (2, 3, 4, 5):
        for ratio in (0.25, 1, 2, 10, 20):
            for z in (0.15, 0.5, 1.0, 2.5, 7.0):
                observed = quad(lambda age: exp(-(z - age) / ratio)
                                * response(age, ratio, order) / ratio, 0, z)[0]
                assert np.isclose(observed, ramp(z, order), rtol=0, atol=1e-12)
                if ratio > 1:
                    peak_age = (order - 1) * ratio / (ratio - 1)
                    assert response(z, ratio, order) <= response(peak_age, ratio, order) + 1e-12
                checks += 1
    peak = response(10 / 3, 10, 4)
    assert peak > 2
    print(f"{checks} response convolution and peak cases passed")
    print(f"smooth ramp example: beta/Gamma=10, event peak={peak:.8f}")


if __name__ == "__main__":
    verify_linear_curvature()
    verify_retarded_smearing()
    verify_radius_inversion()
    verify_event_calibration()
