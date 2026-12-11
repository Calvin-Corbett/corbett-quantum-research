"""Verify the shared-source force cap and the dephased joint-state calculation."""

from math import acos, cos, exp, expm1, log, log1p, pi, sin, sqrt

import numpy as np
from scipy.constants import G, hbar
from scipy.linalg import expm
from scipy.optimize import brentq, minimize_scalar


def verify_overlap_under_control():
    rng = np.random.default_rng(73)
    for _ in range(30):
        probe = rng.normal(size=5) + 1j * rng.normal(size=5)
        probe /= np.linalg.norm(probe)
        plus = np.eye(5, dtype=complex)
        minus = plus.copy()
        angle_cap = 0.0
        for dt in (0.03, 0.05, 0.08, 0.06):
            control_matrix = rng.normal(size=(5, 5)) + 1j * rng.normal(size=(5, 5))
            control = (control_matrix + control_matrix.conj().T) / 2
            differences = rng.normal(size=5)
            differential = np.diag(differences)
            plus = expm(-1j * dt * (control + differential / 2)) @ plus
            minus = expm(-1j * dt * (control - differential / 2)) @ minus
            angle_cap += dt * np.ptp(differences) / 2
        overlap = abs(np.vdot(minus @ probe, plus @ probe))
        assert overlap >= cos(min(angle_cap, pi / 2)) - 1e-13

    # Frozen endpoints with equal weights attain the cap.
    angle_cap = 0.73
    endpoints = np.array([1, 1]) / sqrt(2)
    relative = np.diag(np.exp(1j * np.array([-angle_cap, angle_cap])))
    np.testing.assert_allclose(acos(abs(np.vdot(endpoints, relative @ endpoints))), angle_cap)


def negativity(coherence, separation_angle):
    flip_probability = (1 - coherence) / 2
    discriminant_excess = coherence * sin(separation_angle)**2
    if discriminant_excess == 0:
        return 0.0
    return discriminant_excess / (
        2 * (sqrt(flip_probability**2 + discriminant_excess) + flip_probability)
    )


def verify_partial_transpose():
    for overlap in (0, 0.1, 0.4, 0.8, 0.99, 1):
        probe_a = np.array([1, 0])
        probe_b = np.array([overlap, sqrt(1 - overlap**2)])
        # Build the two pure vectors directly in the path basis.
        pure = np.concatenate([probe_a, probe_b]) / sqrt(2)
        phase_flipped = np.concatenate([probe_a, -probe_b]) / sqrt(2)
        for coherence in (0, 0.1, 0.7, 0.99, 1):
            state = (
                (1 + coherence) * np.outer(pure, pure)
                + (1 - coherence) * np.outer(phase_flipped, phase_flipped)
            ) / 2
            partial_transpose = state.reshape(2, 2, 2, 2).transpose(2, 1, 0, 3)
            spectrum = np.linalg.eigvalsh(partial_transpose.reshape(4, 4))
            measured = -spectrum[spectrum < 0].sum()
            np.testing.assert_allclose(measured, negativity(coherence, acos(overlap)), atol=1e-14)


def benchmark():
    source_mass = 1e-14
    probe_mass = 1e-20
    source_center = 2e-6
    probe_extent = 1.05e-6
    source_density = 3515
    old_hold = 1.2

    radius = (3 * source_mass / (4 * pi * source_density)) ** (1 / 3)
    assert source_center - probe_extent > radius
    outside_center = 2 * source_center
    assert outside_center - source_center - probe_extent > radius
    outside_ratio = -source_center**2 * (
        1 / (outside_center - source_center)**2 - 1 / (outside_center + source_center)**2
    ) / 2
    common = (1 + outside_ratio) / sqrt(2)
    differential = (1 - outside_ratio) / sqrt(2)
    np.testing.assert_allclose(differential**2 / (common**2 + differential**2), 169 / 194)
    np.testing.assert_allclose(differential / 2, 13 / (18 * sqrt(2)))
    g_cap = 2 * G * source_mass * probe_mass * probe_extent / (
        hbar * (source_center**2 - probe_extent**2)
    )
    angle = g_cap * old_hold
    dark_cap = sin(angle / 2)**2
    target_distance = 1 - 2.87e-7 - 0.1
    minimum_preparations = log(1 - target_distance**2) / log1p(-dark_cap)

    dp_rate = G * source_mass**2 / hbar * (6 / (5 * radius) - 1 / (2 * source_center))
    optimum_multiplier = brentq(lambda u: -2 * expm1(-u) - u, 1, 2)
    optimum_hold = optimum_multiplier / dp_rate
    peak_cap = (g_cap * optimum_hold)**2 / (2 * expm1(optimum_multiplier))
    optimized = minimize_scalar(
        lambda u: -negativity(exp(-u), min(g_cap * u / dp_rate, pi / 2)),
        bounds=(0.00001, 20),
        method="bounded",
    )
    assert optimized.success
    np.testing.assert_allclose(
        [g_cap, dark_cap, minimum_preparations, dp_rate, optimum_hold, peak_cap],
        [4.586965e-5, 7.574489e-10, 2.192529e9, 70.57804, 0.022579604, 1.367714e-13],
        rtol=2e-6,
    )
    np.testing.assert_allclose(-optimized.fun, peak_cap, atol=0, rtol=1e-9)
    old_negativity = negativity(exp(-dp_rate * old_hold), angle)
    np.testing.assert_allclose(old_negativity, 2.502639e-46, atol=0, rtol=1e-6)

    print(f"Collective phase-angle ceiling at 1.2 s: {angle:.4g} rad")
    print(f"Force-only dark fraction ceiling: {dark_cap:.4g}")
    print(f"Common-acceleration rejection keeps {100 * 169 / 194:.1f}% of array signal power.")
    print(f"Optimistic minimum against the product null: {minimum_preparations:.4g} preparations")
    print(f"DP source-only optimum: {1e3 * optimum_hold:.3g} ms")
    print(f"Negativity ceiling: {peak_cap:.4g} at optimum, {old_negativity:.4g} at 1.2 s")


if __name__ == "__main__":
    verify_overlap_under_control()
    verify_partial_transpose()
    print("Verified the finite-angle cap and the joint-state partial transpose.")
    benchmark()
