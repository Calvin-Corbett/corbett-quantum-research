"""Check the crosswise detector and the returned-idler echo."""

import numpy as np
from scipy.linalg import block_diag


def covariance_with_tap(n, amplitude, returned):
    identity = np.eye(2)
    local = (n + .5) * identity
    cross = np.sqrt(n * (n + 1)) * np.diag([1, -1])
    pair = np.block([[local, cross], [cross, local]])
    opposite = np.block([[local, -cross], [-cross, local]])
    initial = block_diag(pair, opposite, identity / 2)
    balanced = np.eye(4) / np.sqrt(2)
    mix_pairs = block_diag(np.block([[balanced, balanced], [-balanced, balanced]]),
                           identity)
    tap = np.eye(10)
    keep = np.sqrt(returned) * identity
    lose = np.sqrt(1 - returned) * identity
    tap[6:, 6:] = np.block([[keep, lose], [-lose, keep]])
    operation = tap @ mix_pairs
    difference = np.zeros(10)
    difference[:2] = 2 * np.sqrt(2) * np.array([amplitude.real, amplitude.imag])
    return operation @ initial @ operation.T, operation @ difference


def root_fidelity(covariance, difference):
    return np.exp(-difference @ np.linalg.solve(covariance, difference) / 8)


def check_capture():
    rng = np.random.default_rng(20261215)
    for _ in range(48):
        n = rng.uniform(.05, 4)
        amplitude = complex(*rng.uniform(-1, 1, size=2))
        invariant = np.exp(-abs(amplitude)**2 / (2 * n + 1))
        for returned in (0, rng.uniform(.05, .95), 1):
            covariance, difference = covariance_with_tap(n, amplitude, returned)
            lost = [4, 5, 8, 9]
            np.testing.assert_allclose(covariance[np.ix_(lost[:2], lost[2:])], 0, atol=1e-13)
            np.testing.assert_allclose(difference[lost[2:]], 0, atol=1e-13)
            recovered = root_fidelity(covariance[np.ix_(lost, lost)], difference[lost])
            np.testing.assert_allclose(recovered, invariant, atol=1e-13)

            fragment = [0, 1, 6, 7]
            phase_fix = np.diag([1, 1, -1, -1])
            ratio = returned * n / (1 + (1 - returned) * n)
            diagonal = np.sqrt(1 + ratio) * np.eye(2)
            mixing = -np.sqrt(ratio) * np.diag([1, -1])
            unsqueeze = np.block([[diagonal, mixing], [mixing, diagonal]]) @ phase_fix
            decoded = unsqueeze @ covariance[np.ix_(fragment, fragment)] @ unsqueeze.T
            expected = np.repeat([.5 + (1 - returned) * n, .5], 2)
            np.testing.assert_allclose(decoded, np.diag(expected), atol=1e-13)
            pure_difference = (unsqueeze @ difference[fragment])[2:]
            pure_overlap = root_fidelity(decoded[2:, 2:], pure_difference)
            np.testing.assert_allclose(pure_overlap, np.exp(-abs(amplitude)**2 * ratio), atol=1e-13)
            if returned == 1:
                full_overlap = root_fidelity(covariance[np.ix_(fragment, fragment)],
                                             difference[fragment])
                np.testing.assert_allclose(full_overlap,
                                           np.exp(-(2 * n + 1) * abs(amplitude)**2), atol=1e-13)
                assert 1 - full_overlap > 1 - np.exp(-2 * n * abs(amplitude)**2)
    print("Checked full five-mode propagation and constant leakage in 144 cases.")


def check_echo():
    n, signal_energy = .5, .25
    leakage_overlap = np.exp(-signal_energy / (2 * n + 1))
    for returned in (0, .8, 1):
        strength = (2 * n + 1 if returned == 1
                    else returned * n / (1 + (1 - returned) * n))
        failure = np.exp(-signal_energy * strength)
        accepted = 1 - failure
        marks = np.array([[np.sqrt(accepted), 0],
                          [0, np.sqrt(accepted)],
                          [np.sqrt(failure), np.sqrt(failure)]])
        cross = leakage_overlap * np.outer(marks[:, 0], marks[:, 1])
        inconclusive = np.diag([0, 0, 1])
        coherent = np.linalg.svd(cross, compute_uv=False).sum()
        selected = np.linalg.svd(inconclusive @ cross @ inconclusive, compute_uv=False).sum()
        np.testing.assert_allclose([coherent, selected],
                                   [leakage_overlap, leakage_overlap * failure], atol=1e-14)
        print(f"Returned idler {returned:.1f}: exact yield {accepted:.8f}, "
              f"ordinary echo {(1 + coherent) / 2:.8f}, "
              f"conclusive-projection echo {(1 + selected) / 2:.8f}")


if __name__ == "__main__":
    check_capture()
    check_echo()
