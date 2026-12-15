"""Verify the finite-window running readout in units A = T = hbar = 1."""

import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh
from scipy.special import roots_jacobi


def schedule_matrices(times):
    m = np.pi * times**2 / 8
    covariance = np.minimum.outer(m, m)
    early, late = np.triu_indices(times.size, 1)
    s = times[early, None]
    t = times[late, None]
    nodes, weights = roots_jacobi(160, .5, 0)
    nodes = (nodes + 1) / 2
    weights /= 2 * np.sqrt(2)
    commutator = np.zeros_like(covariance)
    commutator[early, late] = (
        s[:, 0]**1.5 / 2 * np.sum(weights * (t - 2 * s * nodes) / np.sqrt(t - s * nodes), axis=1)
    )
    return covariance, commutator - commutator.T


def check_schedule():
    previous = 0
    for count in (2, 4, 8, 16, 32, 64, 128):
        times = np.arange(1, count + 1) / count
        covariance, commutator = schedule_matrices(times)
        m = np.diag(covariance)
        increments = np.diff(m, prepend=0)
        difference = np.eye(count) - np.eye(count, k=-1)
        whiten = difference / np.sqrt(increments[:, None])
        whitened_commutator = whiten @ commutator @ whiten.T
        candidates = np.linalg.eigvalsh(1j * whitened_commutator)
        minimum = candidates[-1]
        generalized = eigh(1j * commutator, covariance, eigvals_only=True)[-1]
        np.testing.assert_allclose(minimum, generalized, atol=1e-12, rtol=0)
        assert previous < minimum < 1
        assert np.linalg.eigvalsh(minimum * np.eye(count) - 1j * whitened_commutator)[0] > -1e-12
        assert np.linalg.eigvalsh((minimum - 1e-4) * np.eye(count) - 1j * whitened_commutator)[0] < 0
        print(f"{count:3} deadlines: minimum added variance ratio {minimum:.8f}")
        previous = minimum

    times = np.arange(1, 9) / 8
    _, commutator = schedule_matrices(times)
    for i, j in zip(*np.triu_indices(times.size, 1)):
        s, t = times[i], times[j]
        direct = quad(lambda x: (t - 2 * x) * np.sqrt((s - x) / (t - x)) / 2,
                      0, s, epsabs=1e-13)[0]
        np.testing.assert_allclose(direct, commutator[i, j], atol=2e-11, rtol=0)


def check_first_flags():
    rng = np.random.default_rng(20261215)
    laboratory_time = np.linspace(0, 9, 601)
    normal_steps = rng.standard_normal((2048, laboratory_time.size - 1))
    threshold = np.log(99)
    event_indices = []
    integrated_time_means = []
    for added_noise in (0, 1, 3):
        actual_time = laboratory_time * np.sqrt(1 + added_noise)
        m = np.pi * actual_time**2 / 8
        dm = np.diff(m)
        traces = np.cumsum(
            dm / 2 + normal_steps * np.sqrt((1 + added_noise) * dm / 4), axis=1
        )
        hits = np.abs(4 * traces / (1 + added_noise)) >= threshold
        event_indices.append(np.where(hits.any(axis=1), hits.argmax(axis=1), -1))
        integrated_time_means.append((1 + added_noise) * threshold * np.tanh(threshold / 2) / 2)

    for scaled in event_indices[1:]:
        np.testing.assert_array_equal(scaled, event_indices[0])
    print("Threshold crossings scale on 2,048 matched Gaussian paths.")
    print(f"99% threshold mean clock times: {integrated_time_means[0]:.6f}, "
          f"{integrated_time_means[1]:.6f} (single-window noise and running limit).")


def check_echo():
    rng = np.random.default_rng(20261216)
    for survival in (.15, .4, .8):
        states = []
        for _ in range(2):
            no_flag, flag = rng.normal(size=(2, 3)) + 1j * rng.normal(size=(2, 3))
            states.append(np.concatenate((np.sqrt(survival) * no_flag / np.linalg.norm(no_flag),
                                          np.sqrt(1 - survival) * flag / np.linalg.norm(flag))))
        cross = np.outer(states[0], states[1].conjugate())
        no_flag_projection = np.diag([1, 1, 1, 0, 0, 0])
        after_jump = no_flag_projection @ cross @ no_flag_projection
        recovered = (1 + np.linalg.svd(after_jump, compute_uv=False).sum()) / 2
        np.testing.assert_allclose(recovered, (1 + survival) / 2, atol=1e-14)
        np.testing.assert_allclose(np.linalg.svd(cross, compute_uv=False).sum(), 1, atol=1e-14)
    print("Checked the protected-reference echo with complex markers and three survival fractions.")


if __name__ == "__main__":
    check_schedule()
    check_first_flags()
    check_echo()
