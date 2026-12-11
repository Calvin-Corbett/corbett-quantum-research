"""Check the all-history positivity of dynamical vacuum subtraction."""

import itertools
import math

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq


def dvs_distribution(raw_prepared, raw_vacuum):
    # Index zero is the all-quiet record.
    result = raw_prepared-raw_vacuum
    result[0] += 1
    return result


def controlled_counters(click_probability, count):
    # Each completed qubit has state sqrt(1-p)|0> - i sqrt(p)|1>.
    pulse = np.array([np.sqrt(1-click_probability), -1j*np.sqrt(click_probability)])
    state = np.array([1.0])
    for _ in range(count):
        state = np.kron(state, pulse)
    return state


def repeated_counter_checks(rng):
    for _ in range(96):
        q0 = rng.uniform(.01, .35)
        q1 = rng.uniform(q0+.03, .97)
        p = rng.uniform(.05, .95)
        count = int(rng.integers(2, 8))
        raw_vacuum = abs(controlled_counters(q0, count))**2
        raw_bright = abs(controlled_counters(q1, count))**2
        corrected = dvs_distribution(p*raw_bright+(1-p)*raw_vacuum, raw_vacuum)
        assert np.isclose(corrected.sum(), 1)
        assert np.allclose(corrected.reshape((-1, 2))[:, 1].sum(), p*(q1-q0))
        for i, history in enumerate(itertools.product((0, 1), repeat=count)):
            clicks = sum(history)
            expected = p*(q1**clicks*(1-q1)**(count-clicks)
                          -q0**clicks*(1-q0)**(count-clicks))
            assert np.isclose(corrected[i], expected+(clicks == 0))

        boundary = np.log(q1/q0)/np.log((1-q0)/(1-q1))
        first_negative = math.floor(boundary)+2
        log_ratio = np.log(q1/q0)+(first_negative-1)*np.log((1-q1)/(1-q0))
        assert log_ratio < 0
        assert log_ratio-np.log((1-q1)/(1-q0)) >= -1e-14

        # Replacing each probe's effect first yields a physical instrument.
        step = q1-q0
        physical = p*abs(controlled_counters(step, count))**2
        physical[0] += 1-p
        assert min(physical) >= 0 and np.isclose(physical.sum(), 1)
        assert np.isclose(physical.reshape((-1, 2))[:, 1].sum(), p*(q1-q0))
    print("96 exact conditional-qubit history and finite-step repair controls passed")


def gaussian_quiet(scaled_time, displacement_squared):
    return np.exp(-displacement_squared*scaled_time/(2*(1+scaled_time))) / np.sqrt(
        1+scaled_time)


def gaussian_one(scaled_time, displacement_squared):
    a = 1+scaled_time
    return scaled_time/(2*a)*gaussian_quiet(scaled_time, displacement_squared)*(
        1+displacement_squared/a)


def normalize(z):
    return np.exp(-z*z/2)/np.sqrt(2*np.pi)


def gaussian_checks(rng):
    for _ in range(120):
        mu = rng.uniform(.1, 3)
        s = np.exp(rng.uniform(-5, 3))
        exact_quiet = gaussian_quiet(s, mu**2)
        exact_one = gaussian_one(s, mu**2)
        integrated_quiet = quad(lambda z: normalize(z)*np.exp(-s*(z+mu)**2/2),
                                -12, 12, epsabs=1e-12)[0]
        integrated_one = quad(lambda z: normalize(z)*np.exp(-s*(z+mu)**2/2)
                              *s*(z+mu)**2/2, -12, 12, epsabs=1e-12)[0]
        assert np.isclose(exact_quiet, integrated_quiet, atol=1e-12, rtol=0)
        assert np.isclose(exact_one, integrated_one, atol=1e-12, rtol=0)
        cutoff = brentq(lambda t: gaussian_one(t, mu**2)/gaussian_one(t, 0)-1,
                       1e-8, 20)
        assert gaussian_one(cutoff*.8, mu**2) > gaussian_one(cutoff*.8, 0)
        assert gaussian_one(cutoff*1.2, mu**2) < gaussian_one(cutoff*1.2, 0)
        assert gaussian_quiet(s, 0) > gaussian_quiet(s, mu**2)
    print("120 quadrature, cumulative-history and exact-count sign controls passed")


def weak_probe_checks(rng):
    for _ in range(36):
        s = np.exp(rng.uniform(-2, 2))
        mu = rng.uniform(0, 2.5)
        expected = gaussian_one(s, mu**2)
        errors = []
        for count in (4096, 16384):
            def integrand(z):
                p = np.sin(np.sqrt(s/(2*count))*(z+mu))**2
                return normalize(z)*count*p*np.exp((count-1)*np.log1p(-p))

            exact = quad(integrand, -12, 12, epsabs=1e-12)[0]
            errors.append(abs(expected-exact))
        assert errors[1] < 2e-5 and errors[1] <= .26*errors[0]+1e-12
    print("36 finite-qubit to Poisson-mixture limit controls passed")


def prefix_checks(rng):
    for _ in range(48):
        count = 9
        raw_vacuum = rng.dirichlet(np.ones(2**count))
        # Build an admissible raw law dominated on nonempty histories.
        useful = rng.dirichlet(np.ones(2**count))
        raw_prepared = raw_vacuum + raw_vacuum[0]*(useful-np.eye(1, 2**count)[0])
        full = dvs_distribution(raw_prepared, raw_vacuum)
        assert min(full) >= 0 and np.isclose(full.sum(), 1)
        for prefix in range(1, count+1):
            a = raw_prepared.reshape(2**prefix, -1).sum(axis=1)
            b = raw_vacuum.reshape(2**prefix, -1).sum(axis=1)
            corrected = dvs_distribution(a, b)
            assert np.allclose(corrected, full.reshape(2**prefix, -1).sum(axis=1))
            assert 0 <= corrected[1:].sum() <= b[0]+1e-14
    print("48 normalized-prefix and vacuum silent-probability controls passed")


def spacelike_gaussian_checks(rng):
    points, weights = np.polynomial.hermite.hermgauss(56)
    z = np.sqrt(2)*points
    joint_weights = np.outer(weights, weights)/np.pi
    for _ in range(48):
        theta = rng.uniform(.05, 1.4)
        correlation = rng.uniform(-.98, .98)
        second = correlation*z[:, None] + np.sqrt(1-correlation**2)*z[None, :]
        mean = np.dot(weights, np.sin(theta*z)**2)/np.sqrt(np.pi)
        assert np.isclose(mean, -.5*np.expm1(-2*theta**2), atol=1e-13)
        covariance = np.sum(joint_weights*np.sin(theta*z[:, None])**2
                            * np.sin(theta*second)**2)-mean**2
        expected = np.exp(-4*theta**2)*(np.cosh(4*theta**2*correlation)-1)/4
        assert np.isclose(covariance, expected, atol=1e-13)
    print("48 joint Gaussian spatial-block covariance controls passed")


def examples():
    q0, q1 = .02, .10
    k = math.floor(np.log(q1/q0)/np.log((1-q0)/(1-q1)))+2
    print(f"Bernoulli two-preparation case first negative single history at N={k}: "
          f"{q1*(1-q1)**(k-1)-q0*(1-q0)**(k-1):.9g}")
    root = brentq(lambda t: gaussian_one(t, 1)/gaussian_one(t, 0)-1, 1e-8, 20)
    print(f"One-standard-deviation displacement single-count threshold s={root:.8g}")
    for s in (1, 3, 10):
        print(f"s={s}: signed exactly-one={gaussian_one(s, 1)-gaussian_one(s, 0):.8g}, "
              f"corrected at-least-one={gaussian_quiet(s, 0)-gaussian_quiet(s, 1):.8g}")


if __name__ == "__main__":
    rng = np.random.default_rng(20261210)
    repeated_counter_checks(rng)
    gaussian_checks(rng)
    weak_probe_checks(rng)
    prefix_checks(rng)
    spacelike_gaussian_checks(rng)
    examples()
