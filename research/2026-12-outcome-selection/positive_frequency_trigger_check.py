"""Check positive-frequency absorption outside the light cone."""

import numpy as np
from numpy.polynomial import Polynomial
from scipy.integrate import quad
from scipy.linalg import expm
from scipy.special import eval_legendre, gamma, jv, k1, spherical_jn
from scipy.stats import poisson


def scalar_kernel_checks(rng):
    for _ in range(48):
        separation = np.exp(rng.uniform(-2, 2))
        mr = np.exp(rng.uniform(-4, 2))
        bessel = mr*k1(mr)/(4*np.pi**2*separation**2)
        direct = quad(lambda x: np.exp(-x-mr**2/(4*x)), 0, np.inf,
                      epsabs=2e-12)[0]/(4*np.pi**2*separation**2)
        assert np.isclose(direct, bessel, rtol=1e-9)
    print("48 massive scalar kernel and direct heat-kernel controls passed")


def tidal_kernel(radius, axial_cosine, regulator=0):
    square = radius**2+regulator**2
    transverse = radius**2*(1-axial_cosine**2)
    return 8/np.pi**2*(1-6*transverse/square+6*(transverse/square)**2)/square**3


def tidal_kernel_checks(rng):
    for _ in range(64):
        sep = np.exp(rng.uniform(-2, 2))
        axial = rng.uniform(-1, 1)
        cutoff = rng.uniform(.24, .85)
        multipoles = [(0, 8/15), (2, 16/21), (4, 8/35)]

        def radial(x):
            angular = sum(weight*eval_legendre(order, axial)*spherical_jn(order, x)
                          for order, weight in multipoles)
            return x**5*np.exp(-cutoff*x)*angular

        integral = quad(radial, 0, np.inf, epsabs=2e-9, limit=600)[0]
        formula = tidal_kernel(sep, axial, cutoff*sep)
        assert np.isclose(integral/(8*np.pi**2*sep**6), formula,
                          rtol=5e-9, atol=5e-10/sep**6)
    nodes = np.sqrt((1+np.array([-1, 1])/np.sqrt(3))/2)
    assert np.allclose([tidal_kernel(1, x) for x in nodes], 0, atol=1e-14)
    print("64 Fourier tidal-kernel controls and both angular nodes passed")


def aperture_checks(rng):
    points, weights = np.polynomial.legendre.leggauss(36)
    for _ in range(48):
        radius, length, energy = np.exp(rng.uniform(-2, 2, 3))
        n_modes = int(rng.integers(2, 9))
        u = (1+points)/2
        area_weights = weights/2*np.pi*radius**2*length
        basis = [Polynomial([0]*n + [1, -2, 1]) for n in range(n_modes)]
        amplitude = np.array([mode(u) for mode in basis])
        laplace = np.array([(4/radius**2)*(mode.deriv()(u)+u*mode.deriv(2)(u))
                            for mode in basis])
        moment = amplitude @ area_weights
        stiffness = (laplace*area_weights) @ laplace.T
        achieved = 4*energy*moment @ np.linalg.solve(stiffness, moment)
        predicted = energy*np.pi*length*radius**6/48
        assert np.isclose(achieved, predicted, rtol=4e-12, atol=0)
        for trial in range(5):
            direction = rng.normal(size=n_modes)
            moment_per_energy = abs(moment @ direction)**2/(direction @ stiffness @ direction)
            assert 4*energy*moment_per_energy <= predicted*(1+1e-12)
    print("48 clamped transverse-aperture optimizations passed")


def first_record_checks(rng):
    dimension = 32
    n = np.arange(dimension)
    annihilation = np.diag(np.sqrt(n[1:]), 1)
    vacuum = np.eye(dimension)[0]
    quadrature = annihilation+annihilation.T
    values, states = np.linalg.eigh(quadrature)
    for _ in range(56):
        strength = rng.uniform(.1, 1.1)
        overlap = rng.uniform(-.98, .98)
        theta = rng.uniform(.08, .9)
        shifted = expm(1j*strength*overlap*quadrature) @ vacuum
        incoming = abs(shifted)**2
        mean = (strength*overlap)**2
        assert np.allclose(incoming, poisson.pmf(n, mean), atol=2e-13)
        efficiency = rng.uniform(.01, .99)
        quiet = np.dot(incoming, (1-efficiency)**n)
        assert np.isclose(quiet, np.exp(-efficiency*mean))
        click_rwa = np.dot(incoming, np.sin(theta*np.sqrt(n))**2)
        assert click_rwa > 0
        probabilities = abs(states.T @ shifted)**2
        baseline = (1-np.exp(-2*theta**2))/2
        assert np.isclose(np.dot(probabilities, np.sin(theta*values)**2), baseline,
                          atol=2e-13, rtol=0)
    print("56 exact loss, rotating-wave, and full local-coupling controls passed")


def compact_radial_variance():
    order = 5.5  # Density proportional to (1-r^2)^4 for r<1.

    def spectrum(x):
        return 2**order*gamma(order+1)*jv(order, x)/x**order

    integral = quad(lambda x: x**5*spectrum(x)**2, 0, 500, epsabs=1e-8,
                    limit=400)[0]
    return integral/(15*np.pi**2)


def example():
    aperture = compact_radial_variance()
    dose = .5*4/(3*np.pi**3)*2/(aperture*20**12)
    print(f"Compact tidal probe variance times radius^6: {aperture:.9g}")
    print(f"At R=20 radii the illustrative optimal leading-order probability is {dose:.9g}")


if __name__ == "__main__":
    rng = np.random.default_rng(20261210)
    scalar_kernel_checks(rng)
    tidal_kernel_checks(rng)
    aperture_checks(rng)
    first_record_checks(rng)
    example()
