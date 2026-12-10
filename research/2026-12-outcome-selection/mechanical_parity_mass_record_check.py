"""Check additive and parity-sensitive mass-record predictions."""

from itertools import product

import numpy as np
from scipy.integrate import dblquad
from scipy.special import ndtr


def total_variation(t, u, v, w=None):
    if w is None:
        w = np.zeros(2)
    means = np.sqrt(t) * np.array([
        s1 * u + s2 * v + s1 * s2 * w
        for s1, s2 in product((1, -1), repeat=2)
    ])

    def integrand(y, x):
        relative = np.array([x, y]) - means
        f = np.exp(-np.sum(relative**2, axis=1) / 2) / (2 * np.pi)
        return abs(f[0] + f[3] - f[1] - f[2]) / 4

    window = 9 + np.max(np.abs(means))
    return dblquad(integrand, -window, window, -window, window,
                   epsabs=3e-8, epsrel=2e-6)[0]


def verify():
    checks = 0
    u, v = np.array([0.7, 0]), np.array([0, 1.1])
    for t in (0.002, 0.03, 0.3, 1.0):
        expected = (2 * ndtr(np.linalg.norm(u) * np.sqrt(t)) - 1) * (
                    2 * ndtr(np.linalg.norm(v) * np.sqrt(t)) - 1)
        actual = total_variation(t, u, v)
        assert np.isclose(actual, expected, rtol=2e-5)
        if t < 0.003:
            assert np.isclose(actual / t, 2 * np.linalg.norm(u) * np.linalg.norm(v) / np.pi,
                              rtol=0.002)
        checks += 1

    # At equal within-parity visibility, orthogonal parity-pair directions
    # give the sharp maximum across additive field geometries.
    a = 1.4
    for t in (0.01, 0.19, 0.8):
        bound = (2 * ndtr(a * np.sqrt(t / 2)) - 1)**2
        for cosine in (0.0, 0.45, 0.9, 1.0):
            even = np.array([a, 0])
            odd = a * np.array([cosine, np.sqrt(1 - cosine**2)])
            actual = total_variation(t, (even + odd) / 2, (even - odd) / 2)
            assert actual <= bound + 2e-7
            if cosine == 0:
                assert np.isclose(actual, bound, rtol=2e-5)
            checks += 1

    w = np.array([0.8, 0])
    zero = np.zeros(2)
    for t in (0.001, 0.2, 1.0):
        exact = 2 * ndtr(np.linalg.norm(w) * np.sqrt(t)) - 1
        assert np.isclose(total_variation(t, zero, zero, w), exact, rtol=2e-5)
        checks += 1

    # Test the intrinsic mechanical response by differentiating the
    # potential at the predicted equilibrium and checking both parities.
    for k, stiffness_change, force in ((4.0, 1.2, 0.63), (1.5, -0.6, 0.78),
                                        (0.5, 0.45, -0.033)):
        alpha = -force * k / (k**2 - stiffness_change**2)
        eta = -force * stiffness_change / (k**2 - stiffness_change**2)
        for s1, s2 in product((1, -1), repeat=2):
            a = eta * s1 * s2
            gradient = (k + stiffness_change * s2) * (a - alpha * s1) - force * s1
            assert abs(gradient) < 1e-14
            assert k + stiffness_change * s2 > 0
            checks += 1

    for visibility in (0.9, 0.99, 0.999):
        exposure = -2 * np.log(visibility)
        sharp = (2 * ndtr(np.sqrt(exposure / 2)) - 1)**2
        assert sharp <= exposure / np.pi
        checks += 1

    visibility = 0.99
    sharp = (2 * ndtr(np.sqrt(-np.log(visibility))) - 1)**2
    print(f"At both visibility values 0.99, additive parity TV <= {sharp:.8f}.")
    print(f"{checks} cases passed (Gaussian readout bounds and mechanical parity response).")


if __name__ == "__main__":
    verify()
