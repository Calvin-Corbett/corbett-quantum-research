"""Check the force-limited write-and-erase trajectory and ordinary bath loss."""

from math import atanh, exp, expm1, log1p, pi, sqrt

import numpy as np
from numpy.testing import assert_allclose
from scipy.integrate import quad
from scipy.optimize import minimize


def analytic(g, damping, amplitude):
    half = damping / 2
    limit = g / half
    fraction = amplitude / limit
    write = -log1p(-fraction) / half
    erase = log1p(fraction) / half
    integral = 2 * limit**3 / g * (atanh(fraction) - fraction)
    return write, erase, integral


def propagate_pulses(g, damping, write, erase, bins):
    collected = []
    meter = 0.0
    for duration, control in ((write, g), (erase, -g)):
        step = duration / bins
        loss = sqrt(-expm1(-damping * step))
        transmission = exp(-damping * step / 2)
        for _ in range(bins):
            meter += control * step / 2
            collected.append(loss * meter)
            meter = transmission * meter + control * step / 2
    squared_output = np.vdot(collected, collected).real
    # The overlap is between the two coherent amplitudes +/- each sample.
    return meter, squared_output, (1 + exp(-2 * squared_output)) / 2


def test_schedule(g, damping, amplitude, show=False):
    write, erase, integral = analytic(g, damping, amplitude)
    half = damping / 2
    verified = (quad(lambda r: r**2 / (g - half * r), 0, amplitude)[0]
                + quad(lambda r: r**2 / (g + half * r), 0, amplitude)[0])
    assert_allclose(integral, verified, rtol=1e-11, atol=1e-13)
    after_write = g / half * (-expm1(-half * write))
    after_erase = (after_write + g / half) * exp(-half * erase) - g / half
    assert_allclose(after_write, amplitude, atol=1e-12)
    assert_allclose(after_erase, 0, atol=1e-12)

    best_fidelity = (1 + exp(-2 * damping * integral)) / 2
    errors = []
    for count in (32, 64, 128):
        final_meter, output, returned = propagate_pulses(g, damping, write, erase, count)
        errors.append(abs(output - damping * integral))
        assert_allclose(final_meter, 0, atol=5e-5)
        assert_allclose(returned, best_fidelity, atol=1e-4)
    assert errors[2] < errors[1] < errors[0]
    assert_allclose(output, damping * integral, atol=2e-5)

    firing = -expm1(-2 * amplitude**2)
    if show:
        print(f"optimal write time: {write:.9f} s")
        print(f"optimal erase time: {erase:.9f} s")
        print(f"minimum integrated detector occupation: {integral:.9f} s")
        print(f"ordinary Bell fidelity: {best_fidelity:.9f}")
        print(f"exact-label probability: {firing:.9f}")
        print(f"actualizing-mark Bell ceiling: {1 - firing / 2:.9f}")


def compare_with_grid():
    # A separate optimization uses exact reachable increments at grid points.
    # A flat idle interval is allowed on either side of the write target.
    g, damping, amplitude = 1.0, 0.1, 1.0
    write, erase, integral = analytic(g, damping, amplitude)
    grid = np.linspace(0, 4, 101)
    target = 2.0
    mark = int(target / (grid[1] - grid[0]))
    step = grid[1] - grid[0]
    half = damping / 2
    maximum_increment = g / half * (-expm1(-half * step))
    transmission = exp(-half * step)
    initial = np.maximum(0, g / half + (amplitude - g / half) * np.exp(half * (target - grid)))
    initial[mark:] = np.maximum(0, (amplitude + g / half) * np.exp(-half * (grid[mark:] - target))
                               - g / half)
    assert target >= write and grid[-1] - target >= erase
    bounds = [(0, None)] * len(grid)
    bounds[0] = bounds[-1] = (0, 0)
    bounds[mark] = (amplitude, amplitude)

    def increments(radii):
        return radii[1:] - transmission * radii[:-1]

    def constraints(radii):
        difference = increments(radii)
        return np.concatenate((maximum_increment - difference, maximum_increment + difference))

    result = minimize(
        lambda radii: step * np.dot(radii, radii), initial, jac=lambda radii: 2 * step * radii,
        bounds=bounds, constraints={"type": "ineq", "fun": constraints},
        method="SLSQP", options={"ftol": 1e-12},
    )
    assert result.success, result.message
    assert_allclose(result.x, initial, atol=1e-8)
    assert_allclose(result.fun, integral, atol=0.002)
    print(f"independent sampled occupation integral: {result.fun:.9f} s")


def gravity_scale():
    source, counterweights = 1e-14, 1e-12
    space, displacement, distance = 50e-6, 1e-6, 250e-6
    masses = np.array([source, counterweights / 2, counterweights / 2])
    accelerations = []
    for sign in (1, -1):
        recoil = sign * source * displacement / counterweights
        positions = np.array([sign * displacement, space - recoil, -space - recoil])
        accelerations.append(-6.67430e-11 * np.sum(masses / (distance - positions)**2))
    acceleration = abs(accelerations[0] - accelerations[1])
    hbar, mass, frequency = 1.054571817e-34, 1e-14, 2 * pi
    ideal = acceleration * mass / 2 * sqrt(hbar / (2 * mass * frequency)) / hbar
    ceiling = ideal / (1e-6 / 2)
    print(f"Newtonian acceleration difference: {acceleration:.9g} m/s^2")
    print(f"optimistic resonant rate: {ideal:.9g} s^-1")
    print(f"lossless time to displacement one: {1 / ideal / (365.25 * 86400):.9g} years")
    print(f"exact-label ceiling at illustrative damping: {-expm1(-2 * ceiling**2):.9g}")


if __name__ == "__main__":
    test_schedule(1, 0.1, 1, show=True)
    test_schedule(1, 0.6, 1.4)
    test_schedule(0.5, 0.03, 1)
    compare_with_grid()
    gravity_scale()
    print("All static-force eraser checks passed.")
