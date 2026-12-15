"""Numerical checks of the two-deadline current receiver in units T = hbar = 1."""

import numpy as np
from scipy.integrate import quad, simpson
from scipy.linalg import solve, solve_banded


def overlap(early):
    return quad(lambda t: (1 - 2 * t) * np.sqrt((early - t) / (1 - t)) / 2,
                0, early, epsabs=1e-13)[0]


def backaction_coefficients(early, modes):
    """Riesz vector components in an orthonormal basis for the covariance norm."""
    samples = 8 * modes
    psi = np.linspace(0, np.pi, samples + 1)
    theta = np.arccos(1 - early * (1 - np.cos(psi)))
    weight = -early / np.sqrt(2 * np.pi) * np.cos(psi)
    coefficients = np.empty(modes)
    for start in range(0, modes, 32):
        end = min(start + 32, modes)
        n = np.arange(start + 1, end + 1)
        coefficients[start:end] = (
            simpson(np.sin(n[:, None] * theta) * weight, x=psi, axis=1) / np.sqrt(n)
        )
    return coefficients


def check_receivers():
    late_mass = np.pi / 8
    for early in (.1, .25, .5, .75, .9, .99):
        early_mass = late_mass * early**2
        c = overlap(early)
        w = backaction_coefficients(early, 128)
        np.testing.assert_allclose(c, w[0] * np.sqrt(late_mass), atol=1e-10, rtol=0)
        norm_squared = w @ w
        assert c > 0 and c**2 / late_mass <= norm_squared <= early_mass
        target = np.zeros_like(w)
        target[0] = np.sqrt(late_mass)
        spectral_overlap = w @ target

        for relative_noise in (.01, .1, 1, 10):
            b = relative_noise * early_mass
            covariance = np.eye(w.size) + np.outer(w, w) / b
            optimized_smearing = solve(covariance, target, assume_a="pos")
            late_information = target @ optimized_smearing
            predicted_information = late_mass - spectral_overlap**2 / (b + norm_squared)
            np.testing.assert_allclose(late_information, predicted_information, atol=1e-13)
            penalty_floor = spectral_overlap**2 / (late_mass * (b + early_mass))
            assert (late_mass - late_information) / late_mass >= penalty_floor

    early = .5
    early_mass = late_mass * early**2
    c = overlap(early)
    estimates = []
    for modes in (1024, 2048, 4096):
        w = backaction_coefficients(early, modes)
        estimates.append(w @ w)
    assert 0 < estimates[2] - estimates[1] < estimates[1] - estimates[0]
    lower_loss = c**2 / (2 * early_mass * late_mass)
    estimated_loss = c**2 / ((early_mass + estimates[-1]) * late_mass)
    print("Checked six deadline ratios and 24 optimum-quadrature linear solves.")
    print(f"Halfway normalized commutator: {c / np.sqrt(early_mass * late_mass):.6f}.")
    print(f"Half-information early read: late loss >= {lower_loss:.4%}; "
          f"estimated ideal receiver loss {estimated_loss:.4%}.")


def check_classical_first_passage():
    for threshold in (.5, 1, 3, 5):
        # Generator of log odds given the positive branch, with A = hbar = 1.
        grid = np.linspace(-threshold, threshold, 4001)
        step = grid[1] - grid[0]
        bands = np.zeros((3, grid.size - 2))
        bands[0, 1:] = 2 / step**2 + 1 / step
        bands[1, :] = -4 / step**2
        bands[2, :-1] = 2 / step**2 - 1 / step
        mean = solve_banded((1, 1), bands, -np.ones(grid.size - 2))
        np.testing.assert_allclose(mean[mean.size // 2],
                                   threshold * np.tanh(threshold / 2) / 2,
                                   rtol=1e-6)
    print("Four absorbing drift-diffusion first-passage means checked.")


if __name__ == "__main__":
    check_receivers()
    check_classical_first_passage()
