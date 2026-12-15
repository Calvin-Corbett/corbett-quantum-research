"""Check the matched-reservoir detector with full covariance propagation."""

import numpy as np
from scipy.linalg import block_diag


def pair_covariance(n, phase):
    local = (n + .5) * np.eye(2)
    cross = np.sqrt(n * (n + 1)) * np.array([[np.cos(phase), np.sin(phase)],
                                             [np.sin(phase), -np.cos(phase)]])
    return np.block([[local, cross], [cross, local]])


def mix_pairs(n, phase, signal, idler, amplitude):
    transmission = np.diag(np.sqrt([signal, signal, idler, idler]))
    reflection = np.diag(np.sqrt([1 - signal, 1 - signal, 1 - idler, 1 - idler]))
    beamsplitters = np.block([[transmission, reflection], [-reflection, transmission]])
    covariance = beamsplitters @ block_diag(pair_covariance(n, 0),
                                           pair_covariance(n, phase)) @ beamsplitters.T
    difference = np.zeros(8)
    difference[:2] = 2 * np.sqrt(2) * np.array([amplitude.real, amplitude.imag])
    return covariance, beamsplitters @ difference


def root_fidelity(covariance, difference):
    return np.exp(-difference @ np.linalg.solve(covariance, difference) / 8)


def check_covariances():
    rng = np.random.default_rng(20261215)
    symplectic = np.kron(np.eye(2), np.array([[0, 1], [-1, 0]]))
    for _ in range(96):
        n = rng.uniform(.05, 3)
        signal, idler = rng.uniform(.05, .95, size=2)
        phase = rng.uniform(-np.pi, np.pi)
        amplitude = complex(*rng.uniform(-1, 1, size=2))
        covariance, difference = mix_pairs(n, phase, signal, idler, amplitude)
        received, lost = covariance[:4, :4], covariance[4:, 4:]
        local = n + .5
        correlation = np.sqrt(signal * idler) + np.exp(1j * phase) * np.sqrt(
            (1 - signal) * (1 - idler))
        variance_product = local**2 - n * (n + 1) * abs(correlation)**2
        expected = np.sqrt(variance_product)
        np.testing.assert_allclose(np.diag(covariance), local, atol=1e-13)
        for pair in (received, lost):
            symplectic_eigenvalues = np.sort(np.abs(np.linalg.eigvals(1j * symplectic @ pair)))
            np.testing.assert_allclose(symplectic_eigenvalues, expected, atol=1e-13)
            assert symplectic_eigenvalues[0] > .5
        direct_lost = root_fidelity(lost, difference[4:])
        predicted_lost = np.exp(-(1 - signal) * abs(amplitude)**2 * local / variance_product)
        np.testing.assert_allclose(direct_lost, predicted_lost, atol=1e-13)
        np.testing.assert_allclose(root_fidelity(covariance, difference),
                                   np.exp(-2 * (2 * n + 1) * abs(amplitude)**2),
                                   atol=1e-13)
        matched, _ = mix_pairs(n, 0, signal, signal, amplitude)
        np.testing.assert_allclose(matched[:4, 4:], 0, atol=1e-13)
        np.testing.assert_allclose(matched[:4, :4], pair_covariance(n, 0), atol=1e-13)
    print("Checked 96 four-mode covariance propagations and matched pure outputs.")


def check_echo():
    n = .5
    amplitude = .5
    for phase in (0, np.pi):
        covariance, difference = mix_pairs(n, phase, .5, .5, amplitude)
        received, lost = covariance[:4, :4], covariance[4:, 4:]
        overlap_lost = root_fidelity(lost, difference[4:])
        full_fringe = root_fidelity(covariance, difference)
        np.testing.assert_allclose(full_fringe, np.exp(-1), atol=1e-13)
        print(f"phase {phase:.5f}: ordinary Bell recovery {(1 + overlap_lost) / 2:.8f}")
        if phase == 0:
            overlap_received = root_fidelity(received, difference[:4])
            acceptance = 1 - overlap_received
            flags = np.array([[np.sqrt(acceptance), 0],
                              [0, np.sqrt(acceptance)],
                              [np.sqrt(overlap_received), np.sqrt(overlap_received)]])
            cross = overlap_lost * np.outer(flags[:, 0], flags[:, 1])
            surviving = np.diag([0, 0, 1])
            coherent = np.linalg.svd(cross, compute_uv=False).sum()
            selected = np.linalg.svd(surviving @ cross @ surviving, compute_uv=False).sum()
            np.testing.assert_allclose([coherent, selected], [overlap_lost, full_fringe],
                                       atol=1e-13)
            print(f"exact marks {acceptance:.8f}, "
                  f"conclusive-projection recovery {(1 + selected) / 2:.8f}")


if __name__ == "__main__":
    check_covariances()
    check_echo()
