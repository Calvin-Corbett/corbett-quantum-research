"""Check local-field readout bounds and the opposite-wedge geometry."""

import numpy as np
from scipy.integrate import quad
from scipy.special import rel_entr, xlogy


def symmetric_information(error):
    return (1 - 2*error) * np.log((1-error)/error)


def record_checks(rng):
    for _ in range(96):
        p0, p1, yield_rate = rng.uniform(.001, .999, 3)
        conditional_error = rng.uniform(.0001, .499)
        divergence = rel_entr(p1, p0) + rel_entr(1-p1, 1-p0)
        entropy = -xlogy(p1, p1) - xlogy(1-p1, 1-p1)
        assert p0 >= np.exp(-(divergence+entropy)/p1)
        correct = yield_rate * (1-conditional_error)
        wrong = yield_rate * conditional_error
        first = np.array([correct, wrong, 1-yield_rate])
        second = first[[1, 0, 2]]
        assert np.isclose(rel_entr(first, second).sum(),
                          yield_rate*symmetric_information(conditional_error), atol=1e-14)
    print("96 binary and three-outcome record controls passed")


def unit_pulse(x, a, b):
    return 2/(b-a) * np.sin(2*np.pi*(x-a)/(b-a))**2


def wedge_checks(rng):
    for _ in range(144):
        u0, v0 = rng.uniform(-2, 2, 2)
        du, dv = rng.uniform(.15, 4, 2)
        u1, v1 = u0+du, v0+dv
        bounds = np.array([[u0, u1], [v0, v1]])
        compact = [a+(b-a)*np.sort(rng.uniform(.05, .95, 2)) for a, b in bounds]
        e_right, e_left = rng.uniform(.05, 2, 2)
        energies = np.array([e_right, e_left])
        e_total, momentum = e_right+e_left, e_right-e_left

        # Evaluate the two boosted modular weights on the same time-zero slice.
        x_right, t_right = (u0+v0)/2, (v0-u0)/2
        x_left, t_left = (u1+v1)/2, (v1-u1)/2
        moment = sum(e*quad(lambda x: x*unit_pulse(x, a, b), a, b)[0]
                     for e, (a, b) in zip(energies, compact))
        right = 2*np.pi*(moment-x_right*e_total+t_right*momentum)
        left = 2*np.pi*(-moment+x_left*e_total-t_left*momentum)
        expected = np.pi/2*(du*(e_total+momentum)+dv*(e_total-momentum))
        assert min(right, left) >= 0
        assert np.isclose((right+left)/2, expected, atol=1e-12)

        rapidity = rng.uniform(-3, 3)
        light_cone_widths = np.array([du, dv]) * np.exp([rapidity, -rapidity])
        boosted_energies = energies * np.exp([-rapidity, rapidity])
        assert np.isclose(np.pi*np.dot(light_cone_widths, boosted_energies),
                          expected, atol=1e-12)

        direct_right = 2*np.pi*sum(
            e*quad(lambda x: (x-lower)*unit_pulse(x, a, b), a, b)[0]
            for e, lower, (a, b) in zip(energies, [u0, v0], compact))
        direct_left = 2*np.pi*sum(
            e*quad(lambda x: (upper-x)*unit_pulse(x, a, b), a, b)[0]
            for e, upper, (a, b) in zip(energies, [u1, v1], compact))
        assert np.allclose([right, left], [direct_right, direct_left], atol=1e-12)
    print("144 opposite-wedge, wave-energy and boost-invariance controls passed")


def thermal_weight(x, interval, beta_time):
    front = np.pi*x/beta_time
    back = np.pi*(interval-x)/beta_time
    # Rewrite the hyperbolic sine ratio without exponential overflow.
    return beta_time * (-np.expm1(-2*front)) * (-np.expm1(-2*back)) / -np.expm1(
        -2*(front+back))


def chiral_checks(rng):
    for _ in range(120):
        time, energy = np.exp(rng.uniform(-3, 3, 2))
        beta_time = time*np.exp(rng.uniform(-9, 9))
        direct = quad(lambda x: energy*unit_pulse(x, 0, time)
                      * thermal_weight(x, time, beta_time), 0, time, epsabs=1e-11)[0]
        uniform_bound = energy*beta_time*np.tanh(np.pi*time/(2*beta_time))
        midpoint = thermal_weight(time/2, time, beta_time)
        assert np.isclose(uniform_bound, energy*midpoint)
        assert direct <= uniform_bound*(1+1e-11) <= np.pi*energy*time/2*(1+1e-10)
        colder = quad(lambda x: energy*unit_pulse(x, 0, time)
                      * thermal_weight(x, time, 2*beta_time), 0, time, epsabs=1e-11)[0]
        assert 0 < direct <= colder*(1+1e-11)
        near_vacuum = quad(lambda x: energy*unit_pulse(x, 0, time)
                           * thermal_weight(x, time, 1e6*time),
                           0, time, epsabs=1e-11)[0]
        exact_vacuum = 2*np.pi*energy*time*(1/6+1/(8*np.pi**2))
        assert np.isclose(near_vacuum, exact_vacuum, rtol=1e-10)
    print("120 chiral interval, thermal and vacuum controls passed")


def example():
    epsilon, yield_rate = .01, .5
    required = yield_rate*symmetric_information(epsilon)
    hbar = 1.054571817e-34
    energy, width_in_seconds = 2.12e-49, 1e-6
    gravity_bound = 2*np.pi*width_in_seconds*energy/hbar
    print(f"50% yield at 1% error requires {required:.8f} nats")
    print(f"Chiral vacuum only: energy times duration >= {2*required/np.pi:.8f} hbar")
    print(f"Illustrative graviton contrast: D <= {gravity_bound:.8g} nats, "
          f"yield <= {gravity_bound/symmetric_information(epsilon):.8g}")


if __name__ == "__main__":
    rng = np.random.default_rng(20261210)
    record_checks(rng)
    wedge_checks(rng)
    chiral_checks(rng)
    example()
