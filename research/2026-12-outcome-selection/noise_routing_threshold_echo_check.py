"""Check the threshold survival, source marginal and direct reversal witness."""

import numpy as np
from scipy.linalg import block_diag, eigh_tridiagonal


def survival_series(threshold, clock, drift):
    n = np.arange(160)
    k = np.pi * (n + .5) / threshold
    decay = k**2 + drift**2 / 4
    weights = 2 * np.cosh(drift * threshold / 2) / threshold * (-1.)**n * k / decay
    return weights @ np.exp(-decay * clock)


def survival_diffusion(threshold, clocks, drift):
    grid = np.linspace(-threshold, threshold, 1601)
    step = grid[1] - grid[0]
    points = grid.size - 2
    right = 1 / step**2 + drift / (2 * step)
    left = 1 / step**2 - drift / (2 * step)
    eigenvalues, modes = eigh_tridiagonal(np.full(points, -2 / step**2),
                                         np.full(points - 1, np.sqrt(right * left)))
    middle = points // 2
    scale = (left / right)**((np.arange(points) - middle) / 2)
    weights = modes[middle] * (modes.T @ (1 / scale))
    return [weights @ np.exp(clock * eigenvalues) for clock in clocks]


def check_survivals():
    clocks = (.9, 1.9, 3.8, 7.6)
    for threshold in (np.log(9), np.log(99)):
        for drift in (-1, 0, 1):
            direct = survival_diffusion(threshold, clocks, drift)
            series = [survival_series(threshold, clock, drift) for clock in clocks]
            np.testing.assert_allclose(series, direct, atol=3e-6, rtol=0)
    threshold = np.log(99)
    clock = 3.8
    for name, factor in (("bypass", 1), ("added noise", 2)):
        s = survival_series(threshold, clock / factor, 1)
        local_fringe = np.exp(-clock / 4) * survival_series(threshold, clock / factor, 0)
        print(f"{name}: survival {s:.8f}, return echo {s**2:.8f}, "
              f"immediate-update source fringe {local_fringe:.8f}")
    print("Checked 24 survival values against an independent absorbing diffusion solver.")


def apparatus_unitary(marker, rng):
    supplementary = rng.normal(size=(marker.size, marker.size - 1))
    supplementary = supplementary + 1j * rng.normal(size=supplementary.shape)
    unitary, _ = np.linalg.qr(np.column_stack((marker, supplementary)))
    unitary[:, 0] *= np.vdot(unitary[:, 0], marker)
    return unitary


def project(projection, state):
    return projection @ state @ projection.conjugate().T


def check_echo():
    rng = np.random.default_rng(20261215)
    dimension = 8
    ready = np.zeros(2 * dimension, dtype=complex)
    ready[[0, dimension]] = 1 / np.sqrt(2)
    initial = np.outer(ready, ready.conjugate())
    for _ in range(64):
        # Basis labels are public bit, bypass flag, added-noise flag.
        joint_flags = rng.dirichlet(np.ones(4))
        public_probabilities = rng.dirichlet(np.ones(2), size=2)
        markers = [np.sqrt(np.kron(public, joint_flags)) *
                   np.exp(2j * np.pi * rng.random(dimension))
                   for public in public_probabilities]
        write = block_diag(*(apparatus_unitary(marker, rng) for marker in markers))
        reverse = write.conjugate().T
        forward = project(write, initial)
        upstream_projection = np.diag(np.repeat([1, 0], dimension))
        alternative = np.eye(2 * dimension) - upstream_projection
        upstream = project(upstream_projection, forward) + project(alternative, forward)
        recovered_upstream = project(reverse, upstream)
        recovered_coherent = project(reverse, forward)
        np.testing.assert_allclose(2 * recovered_upstream[0, dimension].real, 0, atol=1e-14)
        np.testing.assert_allclose(2 * recovered_coherent[0, dimension].real, 1, atol=1e-14)

        for routing_bit in (1, 0):
            survives = ((np.arange(dimension) >> routing_bit) & 1) == 0
            no_flag = np.diag(np.tile(survives, 2))
            positive_flag = np.diag(np.concatenate((~survives, np.zeros(dimension))))
            negative_flag = np.diag(np.concatenate((np.zeros(dimension), ~survives)))
            objective = (project(no_flag, forward) + project(positive_flag, forward)
                         + project(negative_flag, forward))
            np.testing.assert_allclose(np.diag(objective), np.diag(forward), atol=1e-14)
            survival = np.array([np.sum(np.abs(marker[survives])**2) for marker in markers])
            np.testing.assert_allclose(survival[0], survival[1], atol=1e-14)
            recovered = project(reverse, objective)
            np.testing.assert_allclose(2 * recovered[0, dimension].real,
                                       np.prod(survival), atol=1e-14)
            # Immediate source-only coherence is the surviving marker inner product.
            marginal = np.trace(objective[:dimension, dimension:])
            np.testing.assert_allclose(2 * marginal,
                                       np.vdot(markers[1][survives], markers[0][survives]),
                                       atol=1e-14)
    print("Checked 128 comparator echoes, unread marginals and unchanged public populations.")


if __name__ == "__main__":
    check_survivals()
    check_echo()
