"""Check the acoustic phase-recovery calculation and optionally read the optical control."""

from pathlib import Path
from hashlib import md5
from zipfile import ZipFile
import argparse

import numpy as np

DATA_MD5 = "65c4046f9f891c44532aa429353341a4"
OPTICAL_ARCHIVE_PATH = "dataset/TOFS/JSI_Sagnac_80psBin_"
SHAPES = ("4bin2Modes_Symmetric", "4bin4Modes", "6bin4Modes")
C = 299_792_458
WAVELENGTH_M = 1551e-9
DISPERSION_PS_PER_NM = -1350
RAD_PER_PS2 = -2 * np.pi * C * 1e-21 / (WAVELENGTH_M**2 * DISPERSION_PS_PER_NM)


def momentum_readout(probability, phase):
    phased = probability * np.exp(1j * phase)
    return np.array([
        abs(phased.sum()),
        np.abs(phased.sum(axis=1)).sum(),
        np.abs(phased.sum(axis=0)).sum(),
        np.abs(phased).sum(),
    ])


def check_optimal_phase_correction():
    rng = np.random.default_rng(1107)
    for size_a in range(2, 8):
        for size_b in range(2, 8):
            for _ in range(3):
                left, right = rng.normal(size=(2, size_a, size_b))
                left = left + 1j * rng.normal(size=left.shape)
                right = right + 1j * rng.normal(size=right.shape)
                left /= np.linalg.norm(left)
                right /= np.linalg.norm(right)
                cross = left @ right.conj().T
                u, singular, vh = np.linalg.svd(cross)
                phase_correction = vh.conj().T @ u.conj().T
                basis, _ = np.linalg.qr(np.linalg.eig(phase_correction)[1])
                conditional = np.diag(basis.conj().T @ cross @ basis)
                np.testing.assert_allclose(np.abs(conditional).sum(), singular.sum())
                # Independent purification check on the inaccessible daughter.
                lost_left = left.conj().T @ left
                lost_right = right.conj().T @ right
                eigenvalues, eigenvectors = np.linalg.eigh(lost_left)
                root_left = (eigenvectors * np.sqrt(eigenvalues.clip(min=0))) @ eigenvectors.conj().T
                sandwich = root_left @ lost_right @ root_left
                fidelity = np.sqrt(np.linalg.eigvalsh(sandwich).clip(min=0)).sum()
                np.testing.assert_allclose(fidelity, singular.sum(), atol=8e-8, rtol=0)

    bell_pair = np.diag([1, 1]) / np.sqrt(2)
    shifted_pair = np.diag([1, -1]) / np.sqrt(2)
    cross = bell_pair @ shifted_pair.conj().T
    np.testing.assert_allclose(bell_pair @ bell_pair.T, shifted_pair @ shifted_pair.T)
    np.testing.assert_allclose(bell_pair.T @ bell_pair, shifted_pair.T @ shifted_pair)
    np.testing.assert_allclose(
        [np.trace(cross), np.abs(np.diag(cross)).sum()],
        [0, 1],
        atol=1e-14,
    )
    print("108 complex pairs verified against the polar receiver and lost-state fidelity.")
    print("Orthogonal two-bin records have identical marginals and full one-daughter recovery.")


def check_gaussian_readout():
    # Direct quadrature of p(K_plus, y) times the phase. Here y is twice
    # the observed k1, with conditional mean K_plus at fixed K_plus.
    grid = np.linspace(-8, 8, 1001)
    density = np.exp(-grid**2 / 2) / np.sqrt(2 * np.pi)
    step = grid[1] - grid[0]
    distance = 3
    phased = density * np.exp(1j * distance * grid)
    np.testing.assert_allclose(
        abs(phased.sum() * step),
        np.exp(-distance**2 / 2),
        atol=1e-12,
    )
    for ratio in (0.1, 0.25, 0.5, 1.0, 2.0, 3.0):
        for readout_noise in (0.0, 0.1, 0.3):
            effective_variance = ratio**2 + 4 * readout_noise**2
            observation = np.linspace(-32, 32, 4001)
            likelihood = np.exp(
                -(observation[:, None] - grid[None, :])**2 / (2 * effective_variance)
            ) / np.sqrt(2 * np.pi * effective_variance)
            observed = np.abs(likelihood @ phased).sum() * step * (observation[1] - observation[0])
            expected = np.exp(-distance**2 * effective_variance / (2 * (1 + effective_variance)))
            np.testing.assert_allclose(observed, expected, atol=1e-11, rtol=0)
            if (ratio, readout_noise) in ((0.1, 0.0), (0.1, 0.1), (3.0, 0.0)):
                print(f"Gaussian ratio={ratio:.1f}, noise={readout_noise:.1f}: {expected:.6f}")
    print("18 continuum Gaussian phase-recovery integrals verified.")


def optical_report(archive):
    if md5(archive.read_bytes()).hexdigest() != DATA_MD5:
        raise ValueError("Archive does not match the deposited file checksum")
    with ZipFile(archive) as dataset:
        for shape in SHAPES:
            with dataset.open(f"{OPTICAL_ARCHIVE_PATH}{shape}.txt") as stream:
                histogram = np.loadtxt(stream, delimiter=",")
            row_times = histogram[1:, 0]
            col_times = histogram[0, 1:]
            weights = histogram[1:, 1:]
            np.testing.assert_allclose(np.diff(row_times), 80)
            np.testing.assert_allclose(np.diff(col_times), 80)
            if np.any(weights < 0) or weights.sum() <= 0:
                raise ValueError(f"Invalid coincidence counts in {shape}")
            probability = weights / weights.sum()
            phase_per_ps = RAD_PER_PS2 * (
                (row_times - row_times.mean())[:, None] +
                (col_times - col_times.mean())[None, :]
            )
            print(f"{shape}: {weights.sum():.0f} coincidences")
            for delay in (0, 1, 2, 3):
                values = momentum_readout(probability, delay * phase_per_ps)
                assert values[0] <= min(values[1:3]) + 1e-12
                assert max(values[1:3]) <= 1 + 1e-12
                print(f"  delay {delay} ps: " + ", ".join(f"{value:.6f}" for value in values))
            sensitivity = np.array([
                momentum_readout(probability, scale * phase_per_ps)
                for scale in np.linspace(0.95, 1.05, 21)
            ])
            print(
                "  1 ps, scale sensitivity: " + ", ".join(
                    f"{lo:.3f} to {hi:.3f}"
                    for lo, hi in zip(sensitivity.min(axis=0)[:3], sensitivity.max(axis=0)[:3])
                )
            )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--optical-archive", type=Path, help="Faleo et al. Zenodo dataset.zip")
    args = parser.parse_args()
    check_optimal_phase_correction()
    check_gaussian_readout()
    if args.optical_archive:
        optical_report(args.optical_archive)


if __name__ == "__main__":
    main()
