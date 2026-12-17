"""Verify optimal finite-rate photon release with and without inconclusive output."""

from math import cos, exp, pi

import numpy as np
from numpy.testing import assert_allclose
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, linprog


RATE = 4.0
DEADLINE = pi + 0.25


def moment(duration):
    return RATE * (-np.expm1((-RATE + 1j) * duration)) / (RATE - 1j)


def release_moments(early_end, late_start):
    on_time = early_end + DEADLINE - late_start
    probability = 1 - exp(-RATE * on_time)
    overlap = (moment(early_end)
               + np.exp(-RATE * early_end + 1j * late_start) * moment(DEADLINE - late_start))
    return probability, overlap


def check_certificate(early_end, late_start, amplitude, center):
    assert 0 < early_end < center < late_start < DEADLINE
    assert center < pi and DEADLINE - center < pi
    assert amplitude > 0
    assert_allclose(early_end + late_start, 2 * center, atol=1e-13)
    late_duration = DEADLINE - late_start
    weighted_cosine = (np.exp(1j * (late_start - center)) * moment(late_duration)).real
    switch_reward = 1 - amplitude * cos(late_start - center)
    late_reward = 1 - exp(-RATE * late_duration) - amplitude * weighted_cosine
    assert_allclose(switch_reward, late_reward, atol=1e-12)

    def backward(time, value):
        reward = 1 - amplitude * cos(time - center)
        return -RATE * max(0, reward - value[0])

    backward_value = solve_ivp(
        backward, (DEADLINE, 0), [0], rtol=1e-11, atol=1e-13, max_step=0.04
    )
    assert backward_value.success
    p, z = release_moments(early_end, late_start)
    support = p - amplitude * (np.exp(-1j * center) * z).real
    assert_allclose(backward_value.y[0, -1], support, atol=1e-9)
    return support


def verify_every_emission_readable():
    def late_length(early):
        target = exp(RATE * early) * abs(moment(early))
        return brentq(lambda length: abs(moment(length)) - target, 0, 0.50, xtol=1e-14)

    def phase_difference(early):
        late = late_length(early)
        return late - np.angle(moment(late)) + np.angle(moment(early)) - (DEADLINE - pi)

    early = brentq(phase_difference, 0.13, 0.14, xtol=1e-14)
    late = late_length(early)
    late_start = DEADLINE - late
    center = (early + late_start) / 2
    half_gap = (late_start - early) / 2
    amplitude = exp(-RATE * late) / (
        cos(half_gap) - (np.exp(1j * half_gap) * moment(late)).real
    )
    p, z = release_moments(early, late_start)
    assert_allclose(z, 0, atol=1e-12)
    assert_allclose(check_certificate(early, late_start, amplitude, center), p, atol=1e-12)
    assert p <= 2 * RATE * (DEADLINE - pi)
    equal_envelope_p = 2 * (1 - exp(-RATE * (DEADLINE - pi))) / (
        2 - exp(-RATE * (DEADLINE - pi))
    )
    assert p > equal_envelope_p
    print(f"perfect-label windows: a={early:.12f}, b={late_start:.12f}, A={amplitude:.12f}")
    print(f"perfect-label optimum: {p:.12f}")
    print(f"earlier equal-envelope construction: {equal_envelope_p:.12f}")
    print(f"ordinary window-conditioned Bell fidelity: {1 - p / 2 + abs(moment(early)):.12f}")
    print(f"first-emission projection Bell ceiling: {1 - p / 2:.12f}")
    return p


def verify_against_finite_grid(exact):
    bins = 680
    step = DEADLINE / bins
    centers = step * (np.arange(bins) + 0.5)
    moment_per_probability = np.sinc(step / (2 * pi)) * np.exp(1j * centers)
    # Bin probabilities describe a constant density within each bin.
    # Enforcing the rate cap at the end enforces it throughout the bin.
    bounds = RATE * step * np.tril(np.ones((bins, bins))) + np.eye(bins)
    result = linprog(
        -np.ones(bins), A_ub=bounds, b_ub=np.full(bins, RATE * step),
        A_eq=np.vstack((moment_per_probability.real, moment_per_probability.imag)),
        b_eq=[0, 0], method="highs",
    )
    assert result.success, result.message
    feasible = -result.fun
    assert 0 <= exact - feasible < 0.006
    assert_allclose(moment_per_probability @ result.x, 0, atol=1e-9)
    print(f"independent {bins}-bin feasible lower bound: {feasible:.12f}")


def verify_with_inconclusive():
    def late_switch(time, center):
        duration = DEADLINE - time
        projected = (np.exp(1j * (time - center)) * moment(duration)).real
        return exp(-RATE * duration) - cos(time - center) + projected

    # The switch condition is 2-Lipschitz in the center. These margins
    # bracket the late switch throughout the center interval.
    assert late_switch(2.85, 1.545) < -0.01
    assert late_switch(3.05, 1.545) > 0.01

    def schedule(center):
        late = brentq(late_switch, 2.85, 3.05, args=(center,), xtol=1e-14)
        early = 2 * center - late
        return early, late

    def imaginary_overlap(center):
        _, z = release_moments(*schedule(center))
        return (np.exp(-1j * center) * z).imag

    center = brentq(imaginary_overlap, 1.54, 1.55, xtol=1e-14)
    early, late = schedule(center)
    p, z = release_moments(early, late)
    assert (np.exp(-1j * center) * z).real > 0
    upper = check_certificate(early, late, 1, center)
    lower = p - abs(z)
    assert_allclose(lower, upper, atol=1e-12)
    print(f"inconclusive-permitted windows: a={early:.12f}, b={late:.12f}")
    print(f"total emission with inconclusive photons: {p:.12f}")
    print(f"exact-label optimum with inconclusive photons: {lower:.12f}")


if __name__ == "__main__":
    p = verify_every_emission_readable()
    verify_against_finite_grid(p)
    verify_with_inconclusive()
    print("All redshift release-rate checks passed.")
