"""Verify a one-dimensional spatial limit for the counted detector."""
import math

import numpy as np
from scipy.integrate import cumulative_trapezoid, solve_ivp
from scipy.interpolate import CubicHermiteSpline


DEADLINE = 0.7
INITIAL_RANK = 0.37
INITIAL_MODES = np.array([1.0, 0.7 * np.exp(0.35j)]) / math.sqrt(1.49)


def channel_rates(grid):
    cosine = np.cos(np.pi * grid)
    return np.vstack([0.65 + 0.42 * cosine, 0.45 - 0.31 * cosine])


def exponential_action(generator, initial):
    energies, vectors = np.linalg.eig(generator)
    coefficients = np.linalg.solve(vectors, initial)
    return lambda t: vectors @ (np.exp(energies * t) * coefficients)


def continuum_example(mode_count, grid_size):
    mode = np.arange(1, mode_count + 1)
    energy = (np.pi * mode)**2 / 2.0
    absorption = np.diag(np.full(mode_count, 1.1))
    absorption += np.diag(np.full(mode_count - 1, 0.055), 1)
    absorption += np.diag(np.full(mode_count - 1, 0.055), -1)
    generator = -1j * np.diag(energy) - absorption / 2.0
    initial = np.pad(INITIAL_MODES, (0, mode_count - 2))
    evolve = exponential_action(generator, initial)
    grid = np.linspace(0.0, 1.0, grid_size + 1)
    basis = math.sqrt(2.0) * np.sin(np.pi * np.outer(grid, mode))
    rates = channel_rates(grid)

    def rhs(time, result):
        density = np.abs(basis @ evolve(time))**2
        cumulative = cumulative_trapezoid(density, grid, initial=0.0)
        cumulative_rate = cumulative_trapezoid(rates * density, grid, axis=1, initial=0.0)
        rank_to_position = np.interp(result[0] * cumulative[-1], cumulative, grid)
        count_rate = np.array([
            np.interp(rank_to_position, grid, values) for values in cumulative_rate
        ])
        # State coordinate zero is the moving rank boundary for the initial tag.
        rank_drift = (result[0] * cumulative_rate[:, -1].sum() - count_rate.sum())
        return np.r_[rank_drift / cumulative[-1], count_rate]

    solution = solve_ivp(
        rhs, (0, DEADLINE), [INITIAL_RANK, 0.0, 0.0],
        rtol=3e-9, atol=1e-10, max_step=0.02,
    )
    assert solution.success
    return solution.y[1:, -1]


def lattice_example(size, floor_density=1e-9, monitor_samples=4001):
    spacing = 1.0 / (size + 1)
    grid = spacing * np.arange(1, size + 1)
    rates = channel_rates(grid)
    absorption = rates.sum(axis=0)
    energy = np.diag(np.full(size, 1 / spacing**2))
    energy += np.diag(np.full(size - 1, -0.5 / spacing**2), 1)
    energy += np.diag(np.full(size - 1, -0.5 / spacing**2), -1)
    initial = math.sqrt(2.0 * spacing) * (
        INITIAL_MODES[0] * np.sin(np.pi * grid)
        + INITIAL_MODES[1] * np.sin(2 * np.pi * grid)
    )
    generator = -1j * energy - np.diag(absorption) / 2.0
    values, vectors = np.linalg.eig(generator)
    coefficients = np.linalg.solve(vectors, initial)
    samples = np.linspace(0.0, DEADLINE, monitor_samples)
    # Use the exact lattice semigroup, interpolated with its exact derivative.
    waves = vectors @ (coefficients[:, None] * np.exp(np.outer(values, samples)))
    interpolant = CubicHermiteSpline(samples, waves.T, (generator @ waves).T, axis=0)

    weights = np.abs(initial)**2
    left_edge = np.cumsum(weights) - weights
    tagged = np.clip(INITIAL_RANK - left_edge, 0.0, weights)

    def rhs(time, mass):
        wave = interpolant(time)
        probabilities = np.maximum(np.abs(wave)**2, floor_density * spacing)
        flux = (wave[:-1].conj() * wave[1:]).imag / spacing**2
        q = mass[:-2]
        forward = np.maximum(flux, 0.0) * (q[:-1] / probabilities[:-1])
        backward = np.maximum(-flux, 0.0) * (q[1:] / probabilities[1:])
        net = forward - backward
        change = -absorption * q
        change[:-1] -= net
        change[1:] += net
        return np.r_[change, rates @ q]

    mask = np.zeros((size + 2, size + 2), dtype=bool)
    for offset in (-1, 0, 1):
        mask |= np.eye(size + 2, k=offset, dtype=bool)
    mask[-2:, :size] = True
    solution = solve_ivp(
        rhs, (0, DEADLINE), np.r_[tagged, 0.0, 0.0],
        method="BDF", rtol=3e-8, atol=2e-10, jac_sparsity=mask,
    )
    assert solution.success
    assert abs(np.sum(solution.y[:, -1]) - INITIAL_RANK) < 5e-9

    supremum_drift, supremum_bracket = 0.0, 0.0
    for wave in waves.T[::max(1, monitor_samples // 80)]:
        wave = wave / np.linalg.norm(wave)
        probabilities = np.abs(wave)**2
        flux = (wave[:-1].conj() * wave[1:]).imag / spacing**2
        left_current = np.r_[0.0, flux]
        right_current = np.r_[flux, 0.0]
        edge_rank_jump = (probabilities[:-1] + probabilities[1:]) / 2.0
        error = -probabilities * (left_current + right_current) / 2.0
        error[:-1] += np.maximum(flux, 0.0) * edge_rank_jump
        error[1:] -= np.maximum(-flux, 0.0) * edge_rank_jump
        supremum_drift = max(supremum_drift, np.abs(error).sum())
        supremum_bracket = max(supremum_bracket, np.abs(flux) @ edge_rank_jump**2)
    return solution.y[-2:, -1], supremum_drift, supremum_bracket


def symmetric_jump_example():
    """Compare two different spatial histories with identical first-click laws."""
    gamma = 1.0
    diffusion = gamma / (3.0 * math.pi**2)
    sensitivity = 0.8
    expected = sensitivity / 8.0
    for cells in (15, 63, 255, 511):
        dx = 1.0 / (cells + 1)
        grid = dx * np.arange(1, cells + 1)
        ground = np.sin(np.pi * grid)
        probe = np.cos(np.pi * grid)
        rates = diffusion / dx**2
        right = rates * ground[1:] / ground[:-1]
        left = rates * ground[:-1] / ground[1:]
        action = np.zeros(cells)
        action[:-1] += right * np.diff(probe)
        action[1:] -= left * np.diff(probe)
        decay = 4 * rates * (math.sin(math.pi * dx)**2 - math.sin(math.pi * dx / 2)**2)
        assert np.max(np.abs(action + decay * probe)) < 1e-10
        equilibrium = 2 * dx * ground**2
        stationarity = equilibrium[:-1] * right - equilibrium[1:] * left
        assert np.max(np.abs(stationarity)) < 1e-12
        correlation = sensitivity * (equilibrium @ probe**2) * gamma / (gamma + decay)
    assert abs(correlation - expected) < 1e-6
    print(f"Same public clock, initial-position correlation {sensitivity / 4:.6f} "
          f"(minimal) or {expected:.6f} (symmetric spatial traffic).")


def main():
    reference = continuum_example(16, 1024)
    refined = continuum_example(20, 2048)
    assert np.max(np.abs(reference - refined)) < 3e-7
    print("Continuum first-label masses for initial ranks below 0.37:")
    print(", ".join(f"{value:.9f}" for value in refined))
    print("sites    tag-path max error    Born-weighted drift    rank bracket rate")
    previous_error = math.inf
    for size in (15, 31, 63, 127):
        counts, drift, bracket = lattice_example(size)
        error = np.max(np.abs(counts - refined))
        assert error < previous_error
        previous_error = error
        spacing = 1.0 / (size + 1)
        assert drift < 140.0 * spacing
        assert bracket < 60.0 * spacing
        print(f"{size:5d}    {error:18.9f}    {drift:19.9f}    {bracket:17.9f}")
    baseline = lattice_example(63)[0]
    crosscheck = lattice_example(63, floor_density=1e-11, monitor_samples=8001)[0]
    assert np.max(np.abs(baseline - crosscheck)) < 4e-8
    print("Spatial refinement and the numerical near-node sensitivity check passed.")
    symmetric_jump_example()


if __name__ == "__main__":
    main()
