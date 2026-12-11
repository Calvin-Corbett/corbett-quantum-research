"""Check finite-resolution flash records and their continuous-monitor limit."""

from itertools import product

import numpy as np
from scipy.linalg import svdvals
from scipy.special import log_ndtr, ndtr
from scipy.stats import poisson


RNG = np.random.default_rng(387)


def local_error(mean_count, delta):
    maximum = int(poisson.ppf(1 - 1e-13, mean_count))
    counts = np.arange(maximum + 1)
    return np.dot(poisson.pmf(counts, mean_count), ndtr(-delta * np.sqrt(counts)))


def verify():
    checks = 0
    for n in range(1, 7):
        dim = 2**n
        words = np.array(list(product((1, -1), repeat=n)))
        parity = np.prod(words, axis=1)
        for _ in range(12):
            a, b = RNG.uniform(0.002, 1.0, size=2)
            v = np.array([[np.sqrt(a), np.sqrt(b)], [np.sqrt(a), -np.sqrt(b)]])
            v /= np.sqrt(a + b)
            p = np.einsum("bi,bj->bij", v, v)
            contrast = 2 * np.sqrt(a * b) / (a + b)
            assert np.isclose(np.sum(svdvals(p[0] - p[1])) / 2, contrast)
            checks += 1

            flips = RNG.uniform(0.03, 0.45, size=n)
            mapping = np.prod(np.where(words[:, None] == words[None, :],
                                       1 - flips, flips), axis=2)
            rotated = (np.sqrt(a) + np.array([[1], [-1]]) * np.sqrt(b) * parity)**2
            rotated /= dim * (a + b)
            observed = rotated @ mapping
            expected = (1 + np.array([[1], [-1]]) * contrast *
                        np.prod(1 - 2 * flips) * parity) / dim
            assert np.allclose(observed, expected)
            assert np.isclose(np.sum(np.abs(observed[0] - observed[1])) / 2,
                              contrast * np.prod(1 - 2 * flips))
            checks += 2

            # A balanced filter followed by a sharp parity readout achieves
            # the pure-state unambiguous discrimination bound on a known record.
            scale = np.sqrt(min(a, b) / np.array([a, b]))
            success = v * scale
            assert np.allclose(np.sum(success**2, axis=1),
                               1 - abs(np.dot(v[0], v[1])))
            assert abs(np.dot(success[0], success[1])) < 1e-14
            checks += 1

    for delta in (0.08, 0.3, 0.8, 1.5):
        q = np.exp(-delta**2 / 2)
        for mean_count in (0.01, 0.3, 3.0, 12.0, 70.0):
            maximum = int(poisson.ppf(1 - 1e-13, mean_count))
            counts = np.arange(maximum + 1)
            overlap = np.dot(poisson.pmf(counts, mean_count), q**counts)
            actual = local_error(mean_count, delta)
            assert np.isclose(overlap, np.exp(-mean_count * (1 - q)), atol=2e-13)
            assert actual <= overlap / 2 + 2e-13
            checks += 2

    for delta in (0.3, 0.7, 1.1):
        # Work under a tilted Poisson law to keep the asymptotic check stable
        # even when the original error and the exponential factor are tiny.
        q = np.exp(-delta**2 / 2)
        mean_count = 1600.0
        tilted_mean = mean_count * q
        counts = np.arange(int(poisson.ppf(1 - 1e-13, tilted_mean)) + 1)
        rescaled = np.exp(log_ndtr(-delta * np.sqrt(counts)) + delta**2 * counts / 2)
        residual = np.dot(poisson.pmf(counts, tilted_mean), rescaled)
        asymptotic = 1 / (delta * np.sqrt(2 * np.pi * tilted_mean))
        assert np.isclose(residual, asymptotic, rtol=0.009)
        checks += 1

    for exposure in (0.01, 0.1, 0.5, 1.0, 4.0):
        mean_count = 8000
        delta = np.sqrt(2 * exposure / mean_count)
        sequential = local_error(mean_count, delta)
        continuous = ndtr(-np.sqrt(2 * exposure))
        assert np.isclose(sequential, continuous, rtol=0.002)
        checks += 1

    target = 0.01
    critical = -np.log1p(-2 * target) / 4
    error_floor = -np.expm1(-4 * 0.01) / 2
    late_only_error = (1 - (1 - 2 * ndtr(-np.sqrt(8)))**4) / 2
    print(f"Four cells: early hT = 0.01 gives an error floor of {100 * error_floor:.4f}%.")
    print(f"One-percent target requires hT_early <= {critical:.7f} per cell.")
    print(f"Without early monitoring, late hT = 4 gives {100 * late_only_error:.4f}% error.")
    print(f"{checks} checks passed (state discrimination, flash likelihoods, "
          "and the Poisson and Brownian limits).")


if __name__ == "__main__":
    verify()
