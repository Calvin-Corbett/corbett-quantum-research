"""Check the exterior phase projection, covariance, and radial source control."""

from math import exp, pi, sqrt

import numpy as np
from scipy.constants import G, c, hbar
from scipy.integrate import quad
from scipy.spatial.distance import cdist


def ball_potential(radius, distances):
    """Newtonian kernel of a uniform ball with mass normalized to one."""
    distances = np.asarray(distances)
    exterior = 1 / np.maximum(radius, distances)
    return np.where(
        distances < radius,
        (3 - (distances / radius)**2) / (2 * radius),
        exterior,
    )


def average_in_ball(radius, potential):
    return quad(lambda u: 3 * u**2 * potential(radius * u), 0, 1)[0]


def verify_projection(radius, boundary, separation):
    rng = np.random.default_rng(95)
    centers = np.array([[-separation / 2, 0, 0], [separation / 2, 0, 0]])
    points = rng.uniform(-3 * separation, 3 * separation, (400, 3))
    distances = cdist(points, centers)
    outside = np.min(distances, axis=1) >= boundary
    shell_potential = 1 / np.maximum(boundary, distances[outside])
    np.testing.assert_allclose(ball_potential(radius, distances[outside]), shell_potential)
    assert np.count_nonzero(outside) > 300

    distances = np.linspace(0, radius, 51)
    np.testing.assert_array_equal(1 / np.maximum(boundary, distances), np.full(51, 1 / boundary))
    self_integral = average_in_ball(radius, lambda d: ball_potential(radius, d))
    cross_integral = average_in_ball(radius, lambda d: 1 / boundary)
    np.testing.assert_allclose(self_integral, 6 / (5 * radius))
    np.testing.assert_allclose(cross_integral, 1 / boundary)
    np.testing.assert_allclose(
        self_integral - 2 * cross_integral + 1 / boundary,
        6 / (5 * radius) - 1 / boundary,
    )


def array_remaining_rate(radius, separation, factor, imprecision):
    boundary = 1.35e-6
    clearance = 40e-9
    probe_radius = boundary - radius - clearance
    centers = np.array([[-separation / 2, 0, 0], [separation / 2, 0, 0]])
    directions = np.concatenate([np.eye(3), -np.eye(3)])
    probes = np.concatenate([center + boundary * directions for center in centers])
    source_distances = cdist(probes, centers)
    assert source_distances.min() >= radius + probe_radius
    pair_distances = cdist(probes, probes)
    np.fill_diagonal(pair_distances, np.inf)
    assert pair_distances.min() > 2 * probe_radius

    covariance = 1 / pair_distances
    np.fill_diagonal(covariance, 6 * (1 + imprecision) / (5 * probe_radius))
    assert min(np.linalg.eigvalsh(covariance)) > 0
    source_cross = 1 / source_distances[:, 0] - 1 / source_distances[:, 1]
    weights = np.linalg.solve(covariance, source_cross)
    np.testing.assert_allclose(weights.sum(), 0, atol=1e-14)
    explained = source_cross @ weights
    return factor * (6 / (5 * radius) - 1 / separation - explained / 2)


def radial_control(radius, factor):
    inner = radius - 1e-9
    self_inner = average_in_ball(inner, lambda d: ball_potential(inner, d))
    self_outer = average_in_ball(radius, lambda d: ball_potential(radius, d))
    cross = average_in_ball(inner, lambda d: ball_potential(radius, d))
    np.testing.assert_allclose(cross, 3 / (2 * radius) - 3 * inner**2 / (10 * radius**3))
    numeric = factor * (self_inner + self_outer - 2 * cross) / 2
    radius_ratio = inner / radius
    rate = 3 * factor / (10 * radius) * (1 - radius_ratio)**2 * (radius_ratio + 2) / radius_ratio
    np.testing.assert_allclose(numeric, rate, rtol=1e-8)
    np.testing.assert_allclose(rate, 8.3929694e-5, rtol=1e-7)

    far_points = np.linspace(radius, 5 * radius, 20)
    np.testing.assert_allclose(ball_potential(inner, far_points), ball_potential(radius, far_points))
    return rate


def main():
    mass = 1e-14
    density = 3515
    radius = (3 * mass / (4 * pi * density)) ** (1 / 3)
    separation = 4e-6
    boundary = 1.10e-6
    short_hold = 0.02258
    factor = G * mass**2 / hbar
    verify_projection(radius, boundary, separation)

    raw = factor * (6 / (5 * radius) - 1 / separation)
    rim = factor / (5 * radius)
    setback = factor * (6 / (5 * radius) - 1 / boundary)
    array = array_remaining_rate(radius, separation, factor, 0)
    array_with_noise = array_remaining_rate(radius, separation, factor, 0.25)
    np.testing.assert_allclose(
        [raw, rim, setback, array, array_with_noise],
        [70.57804225, 14.40005678, 28.86471006, 46.16443529, 49.98917420],
        rtol=1e-8,
    )
    assert 0 < rim < setback < array < array_with_noise < raw

    time_rms = hbar * sqrt(2 * (raw - rim) * short_hold) / (mass * c**2)
    phase_rms = 2 * pi * 4e14 * time_rms
    np.testing.assert_allclose([time_rms, phase_rms], [1.87e-37, 4.70e-22], rtol=0.005)
    print(f"Raw rate: {raw:.3f}/s; short-hold visibility {exp(-raw * short_hold):.3f}")
    print(f"Boundary reference: {rim:.3f}/s, visibility {exp(-rim * short_hold):.3f}")
    print(f"Setback reference: {setback:.3f}/s, visibility {exp(-setback * short_hold):.3f}")
    print(f"Ideal sensor array: {array:.3f}/s, visibility {exp(-array * short_hold):.3f}")
    print(f"Noisy sensor array: {array_with_noise:.3f}/s, visibility {exp(-array_with_noise * short_hold):.3f}")
    print(f"Best boundary correction after 1.2 s: {exp(-rim * 1.2):.4g} visibility")
    print(f"Short-hold time signal: {time_rms:.4g} s; 400 THz phase {phase_rms:.4g} rad")
    print(f"Radial source: {radial_control(radius, factor):.4g}/s, no exterior phase correlation")


if __name__ == "__main__":
    main()
