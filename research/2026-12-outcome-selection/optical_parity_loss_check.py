"""Verify the fluorescence loss ceiling and its state constructions."""

from math import exp, log, sqrt

import numpy as np
from scipy.linalg import schur
from scipy.stats import binom


def psd_root(matrix):
    eigenvalues, eigenvectors = np.linalg.eigh(matrix)
    return (eigenvectors * np.sqrt(np.maximum(0, eigenvalues))) @ eigenvectors.conj().T


def root_fidelity(first, second):
    return np.linalg.svd(psd_root(first) @ psd_root(second), compute_uv=False).sum()


def binary_overlap(first, second):
    return sqrt(first * second) + sqrt((1 - first) * (1 - second))


def verify_eraser():
    rng = np.random.default_rng(11)
    for _ in range(20):
        first = rng.normal(size=(5, 3)) + 1j * rng.normal(size=(5, 3))
        second = rng.normal(size=(5, 3)) + 1j * rng.normal(size=(5, 3))
        first /= np.linalg.norm(first)
        second /= np.linalg.norm(second)
        cross = first @ second.conj().T
        lost_first = first.T @ first.conj()
        lost_second = second.T @ second.conj()
        expected = root_fidelity(lost_first, lost_second)

        left, singular, right = np.linalg.svd(cross)
        optimal_unitary = (left @ right).conj().T
        _, basis = schur(optimal_unitary, output="complex")
        recovered = np.abs(np.diag(basis.conj().T @ cross @ basis)).sum()
        np.testing.assert_allclose(singular.sum(), expected)
        np.testing.assert_allclose(recovered, expected)


def verify_count_reconstruction(read_efficiency, eraser_efficiency):
    lost = 1 - eraser_efficiency
    assert read_efficiency <= lost
    counts = np.arange(41)
    for emitted in (1, 7, 20, 40):
        lost_counts = binom.pmf(counts, emitted, lost)
        simulated_silence = lost_counts @ (1 - read_efficiency / lost)**counts
        np.testing.assert_allclose(simulated_silence, (1 - read_efficiency)**emitted)

    # The first-count stop deletes only the positive detections after the first.
    rng = np.random.default_rng(63)
    records = rng.random((3000, 20)) < read_efficiency
    first = records & (np.cumsum(records, axis=1) == 1)
    np.testing.assert_array_equal(~first.any(axis=1), ~records.any(axis=1))


def bright_number_construction(silence_probability, read_efficiency, eraser_efficiency, photons):
    unregistered = (1 - read_efficiency)**photons
    vacuum_weight = (silence_probability - unregistered) / (1 - unregistered)
    assert 0 <= vacuum_weight <= 1
    np.testing.assert_allclose(vacuum_weight + (1 - vacuum_weight) * unregistered, silence_probability)

    lost_efficiency = 1 - eraser_efficiency
    number_distribution = (1 - vacuum_weight) * binom.pmf(
        np.arange(photons + 1), photons, lost_efficiency
    )
    number_distribution[0] += vacuum_weight
    cross = sqrt(vacuum_weight * (1 - vacuum_weight)) * lost_efficiency**(photons / 2)
    corner = np.array([[number_distribution[0], cross], [cross, number_distribution[-1]]])
    return corner, number_distribution[1:-1]


def benchmark():
    bright_silent, dark_silent = 0.05, 0.993
    read_efficiency, eraser_efficiency = 0.05, 0.90
    verify_count_reconstruction(read_efficiency, eraser_efficiency)

    electron_ceiling = binary_overlap(bright_silent, dark_silent)
    parity_ceiling = binary_overlap(1 - 0.908, 0.944)
    amplitude_gap_squared = (sqrt(-log(bright_silent)) - sqrt(-log(dark_silent)))**2
    coherent_recovery = exp(-(1 - eraser_efficiency) * amplitude_gap_squared / (2 * read_efficiency))
    required_efficiency = 1 + 2 * read_efficiency * log(0.8) / amplitude_gap_squared
    np.testing.assert_allclose(
        [electron_ceiling, parity_ceiling, coherent_recovery, required_efficiency],
        [0.30437033, 0.52019486, 0.06636226, 0.99177389],
    )

    # The finite-number bright component approaches the binary ceiling.
    b_corner, b_middle = bright_number_construction(bright_silent, read_efficiency, eraser_efficiency, 512)
    d_corner, d_middle = bright_number_construction(dark_silent, read_efficiency, eraser_efficiency, 512)
    recovery = root_fidelity(b_corner, d_corner) + np.sqrt(b_middle * d_middle).sum()
    assert recovery <= electron_ceiling + 2e-15
    np.testing.assert_allclose(recovery, electron_ceiling, atol=1e-8)

    print(f"Electron calibration: recoverable contrast <= {electron_ceiling:.4f}")
    print(f"End-to-end parity calibration: recoverable contrast <= {parity_ceiling:.4f}")
    print(f"Illustrative coherent-field contrast at 90% eraser collection: {coherent_recovery:.4f}")
    print(f"Illustrative coherent collection for 80% contrast: {100 * required_efficiency:.2f}%")


if __name__ == "__main__":
    verify_eraser()
    benchmark()
    print("Verified the optical complement calibration, optimal phase erasure, and sharpness example.")
