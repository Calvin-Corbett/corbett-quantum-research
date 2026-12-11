"""Verify averaged null energy and optical focusing for a collapse shell.

Use length time x^0=ct and set c^2 times the gained near mass to one
for dimensionless shell checks. Spatial and stress scales are restored in example().
"""

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import erf


def crossing(radius_offset, null_intercept):
    radius = (null_intercept**2+radius_offset**2)/(2*null_intercept)
    parameter = radius-null_intercept
    beta = null_intercept/radius
    return radius, parameter, beta


def shell_averaged_energy(radius_offset, null_intercept):
    radius, _, beta = crossing(radius_offset, null_intercept)
    return -beta/(4*np.pi*radius**2)


def null_ray_checks(rng):
    for _ in range(96):
        radius_offset, null_intercept = np.exp(rng.uniform(-2, 2, 2))
        radius, parameter, beta = crossing(radius_offset, null_intercept)
        root_numerical = brentq(
            lambda s: null_intercept+s-np.hypot(s, radius_offset),
            parameter-radius, parameter+radius)
        assert np.isclose(root_numerical, parameter, atol=1e-11)
        assert np.isclose(radius, np.hypot(radius_offset, parameter))
        assert np.isclose(beta, 1-parameter/radius)
        stress_prefactor = -(1-parameter/radius)**2/(4*np.pi*radius**2)
        assert np.isclose(stress_prefactor/beta,
                          shell_averaged_energy(radius_offset, null_intercept))
    print("96 null crossing, shell contraction and affine Jacobian controls passed")


def gaussian_density(r):
    return np.exp(-r*r/2)/(2*np.pi)**1.5


def gaussian_witness(radius, separation, near_probability):
    # Length is in packet widths. c^2 M, the total rest energy, is one.
    gain = 1-near_probability
    attenuation = np.exp(-separation**2/2)
    second_moment = quad(lambda r: r*r*gaussian_density(r), 0, radius)[0]
    angular_moment = quad(lambda r: (r**4-r**5/radius)*gaussian_density(r),
                          0, radius)[0]
    shell_mu = -gain/radius**2*(2*(1-attenuation)*second_moment
                                - attenuation*separation**2*angular_moment)
    pressure = -radius*gain*(1-attenuation)*gaussian_density(radius)/4
    column = ((1+near_probability)+(1-near_probability)*attenuation)
    column *= np.exp(-radius**2/2)/(4*np.pi)
    return shell_mu/2+2*pressure+column, column


def gaussian_checks(rng):
    for _ in range(72):
        radius = rng.uniform(4, 8)
        separation = rng.uniform(12, 24)
        p = rng.uniform(.2, .8)
        total, column = gaussian_witness(radius, separation, p)
        assert total < 0
        direct_column = quad(
            lambda s: p*gaussian_density(np.hypot(radius, s))
            +(1-p)*gaussian_density(np.sqrt(radius**2+s*s+separation**2)),
            -np.inf, 0, epsabs=1e-15)[0]
        direct_column += quad(lambda s: gaussian_density(np.hypot(radius, s)),
                              0, np.inf, epsabs=1e-15)[0]
        assert np.isclose(column, direct_column, atol=1e-15)
        mass_fraction = erf(radius/np.sqrt(2))-np.sqrt(2/np.pi)*radius*np.exp(-radius**2/2)
        measured_fraction = 4*np.pi*quad(lambda r: r*r*gaussian_density(r), 0, radius)[0]
        assert np.isclose(mass_fraction, measured_fraction, atol=1e-13)
    print("72 stationary Gaussian shell and full bulk-column controls passed")


def slab_checks(rng):
    for _ in range(64):
        intercept = rng.uniform(.2, 5)
        b1 = rng.uniform(.3, 6)
        b2 = b1+rng.uniform(.2, 5)
        r1, _, _ = crossing(b1, intercept)
        r2, _, _ = crossing(b2, intercept)
        total = quad(lambda b: 2*np.pi*b*shell_averaged_energy(b, intercept), b1, b2)[0]
        predicted = -intercept**2*(r1**-2-r2**-2)/4
        assert total < 0 and np.isclose(total, predicted, atol=1e-13)

        width = intercept*rng.uniform(.015, .2)
        light_parameter0 = crossing(b1, intercept)[1]
        light_parameter1 = crossing(b1, intercept-width)[1]

        def averaged_shell(a):
            density = 6*a*(width-a)/width**3
            return density*shell_averaged_energy(b1, intercept-a)

        def direct_smoothed_shell(s):
            r = np.hypot(s, b1)
            u = intercept+s-r
            smooth_delta = 6*u*(width-u)/width**3
            return -smooth_delta*(1-s/r)**2/(4*np.pi*r**2)

        smoothed = quad(averaged_shell, 0, width, epsabs=1e-13)[0]
        direct = quad(direct_smoothed_shell, light_parameter0, light_parameter1,
                      epsabs=1e-13)[0]
        assert smoothed < 0 and np.isclose(smoothed, direct, atol=1e-13)
    print("64 parallel-bundle and finite-width shell controls passed")


def example():
    total, column = gaussian_witness(5, 20, .5)
    compact = -.5/(4*np.pi*5**2)
    print(f"Gaussian at R=5 sigma, D=20 sigma: total {total:.10g}, bulk {column:.10g}")
    print(f"Gaussian-to-compact ratio {total/compact:.10g}")
    G, c = 6.67430e-11, 299792458
    print(f"Illustrative 1 kg, half selected, R=0.1 m optical expansion kick: "
          f"{2*G*.5/(c*c*.1**2):.9g} per meter")


if __name__ == "__main__":
    rng = np.random.default_rng(20261210)
    null_ray_checks(rng)
    gaussian_checks(rng)
    slab_checks(rng)
    example()
