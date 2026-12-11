"""Check reciprocal Ising measurement-feedback with correlated phase diffusion."""

from itertools import product

import numpy as np
from scipy.linalg import eigvalsh
from scipy.special import ndtr, ndtri


RNG = np.random.default_rng(417)
SIGNS = np.array(list(product((1, -1), repeat=2)), dtype=float)


def channel_symbol(a, b, corr, coupling, elapsed):
    covariance = np.array([[a, corr], [corr, b]])
    differences = SIGNS[:, None, :] - SIGNS[None, :, :]
    decay = np.einsum("abi,ij,abj->ab", differences, covariance, differences)
    phases = np.prod(SIGNS, axis=1)
    relative_phase = phases[:, None] - phases[None, :]
    return np.exp(-elapsed * decay / 2 - 1j * elapsed * coupling * relative_phase)


def feedback_symbol(a, b, corr, coupling, elapsed, root_sign=1):
    h = np.sqrt(a*b)
    scale = (a/b)**0.25
    tilt = corr/coupling
    margin = max(0.0, a*b - corr**2 - coupling**2)
    measure = (h + root_sign * np.sqrt(margin)) / (2 * (1 + tilt**2))
    self_feedback = measure*tilt
    local = SIGNS * np.array([scale, 1/scale])
    measurement = np.sqrt(measure) * local
    feedback = local @ np.array([[self_feedback, coupling/2],
                                 [coupling/2, self_feedback]]) / np.sqrt(measure)
    dm = measurement[:, None, :] - measurement[None, :, :]
    df = feedback[:, None, :] - feedback[None, :, :]
    sm = measurement[:, None, :] + measurement[None, :, :]
    return np.exp(-elapsed * (np.sum(dm**2 + df**2, axis=-1)/2
                             + 1j*np.sum(df*sm, axis=-1)))


def partial_transpose(matrix):
    return matrix.reshape(2, 2, 2, 2).transpose(0, 3, 2, 1).reshape(4, 4)


def check():
    checks = 0
    for _ in range(35):
        coupling = RNG.choice((-1, 1)) * RNG.uniform(0.1, 2)
        corr = RNG.uniform(-4, 4)
        ratio = np.exp(RNG.uniform(-3, 3))
        threshold = np.sqrt(corr**2 + coupling**2)
        for extra in (0.0, RNG.uniform(0.005, 4.0)):
            h = threshold + extra
            a, b = h*ratio, h/ratio
            for elapsed in (0.007, 0.2, 1.3):
                target = channel_symbol(a, b, corr, coupling, elapsed)
                realized = feedback_symbol(a, b, corr, coupling, elapsed)
                reverse_root = feedback_symbol(a, b, corr, coupling, elapsed, -1)
                assert np.allclose(target, realized, atol=5e-10)
                assert np.allclose(target, reverse_root, atol=5e-10)
                assert np.min(eigvalsh(partial_transpose(target/4))) >= -1e-11
                checks += 3

        # Set the covariance on the CP side of the boundary but below
        # the nonentangling threshold. A short time reveals the difference.
        h = (threshold + abs(corr))/2
        a, b = h*ratio, h/ratio
        short = 1e-7 / max(a, b, abs(coupling), 1)
        out = channel_symbol(a, b, corr, coupling, short) / 4
        block_rate = eigvalsh([[a, -corr - 1j*coupling],
                              [-corr + 1j*coupling, b]])[0]
        assert block_rate < 0
        assert np.isclose(eigvalsh(partial_transpose(out))[0] / short,
                          block_rate, atol=3e-8)
        checks += 2

        for cell_visibility in (0.99, 0.7, 0.35):
            a, b = threshold*ratio, threshold/ratio
            duration = -np.log(cell_visibility)/(2*a)
            unexplained = b - corr**2/a
            diagnostic = ndtr(abs(coupling)*np.sqrt(duration/unexplained))
            ceiling = ndtr(np.sqrt(-np.log(cell_visibility)/2))
            assert np.isclose(diagnostic, ceiling)
            assert ndtr(abs(coupling)*np.sqrt(duration/b)) <= ceiling + 1e-14
            checks += 2

    two_roots = (1 + np.array([-1, 1]) * np.sqrt(0.75)) / (2*(1 + (0.4/0.3)**2))
    communication_success = ndtr(2 * np.sqrt(two_roots))
    assert communication_success[1] - communication_success[0] > 0.25
    checks += 1
    print(f"Same force channel, two actual communication records: "
          f"{100*communication_success[0]:.4f}% and "
          f"{100*communication_success[1]:.4f}% success after one unit of time.")

    ceiling = ndtr(np.sqrt(-np.log(0.99)/2))
    print(f"99% source visibility gives an optimal-path success ceiling of "
          f"{100*ceiling:.4f}%.")
    print(f"99% success requires calibrated intrinsic visibility no larger than "
          f"{np.exp(-2*ndtri(0.99)**2):.6g}.")
    print(f"{checks} cases passed (exact feedback maps, short-time entanglement, "
          "and force readout).")


if __name__ == "__main__":
    check()
