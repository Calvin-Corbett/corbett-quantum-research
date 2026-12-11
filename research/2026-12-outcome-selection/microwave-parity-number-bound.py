"""Bound a fully number-diagonal contribution to two measured parity-conditioned states."""

import argparse
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile

import cvxpy as cp
import numpy as np


def load_density_matrices(archive_path):
    with ZipFile(archive_path) as archive:
        for label, filename in (("even", "Fig3a.dat"), ("odd", "Fig3b.dat")):
            density = np.loadtxt(BytesIO(archive.read(f"SourceData/{filename}")), delimiter=",")
            if density.shape != (6, 6) or not np.allclose(density, density.T):
                raise ValueError(f"Unexpected reconstructed density matrix for {label} parity")
            yield label, density


def diagonal_bound(density, entry_tolerance):
    witness = cp.Variable(density.shape, symmetric=True)
    nominal = cp.sum(cp.multiply(witness, density))
    rounding = entry_tolerance * cp.sum(cp.abs(witness))
    problem = cp.Problem(cp.Minimize(nominal + rounding),
                         [witness >> 0, cp.diag(witness) >= 1])
    problem.solve(solver="CLARABEL", tol_gap_abs=1e-10, tol_feas=1e-10, tol_gap_rel=1e-10)
    if problem.status != cp.OPTIMAL:
        raise RuntimeError(f"Failed to find a witness: {problem.status}")

    # Return a checked feasible dual witness, rather than treating the
    # solver's approximate optimum as an upper bound.
    certificate = (witness.value + witness.value.T) / 2
    diagonal_deficit = 1 - np.diagonal(certificate).min()
    negative_eigenvalue = -np.linalg.eigvalsh(certificate).min()
    certificate += (max(0, diagonal_deficit, negative_eigenvalue) + 1e-9) * np.eye(len(density))
    assert np.diagonal(certificate).min() >= 1
    assert np.linalg.eigvalsh(certificate).min() > 0
    upper_bound = np.sum(certificate * density) + entry_tolerance * np.sum(abs(certificate))
    return upper_bound, certificate


def pair_visibility(density, first, second, entry_tolerance):
    crossed = max(0, abs(density[first, second]) - entry_tolerance)
    norm = np.sqrt((density[first, first] + entry_tolerance) * (density[second, second] + entry_tolerance))
    return crossed / norm


def check_certificates(certificates):
    rng = np.random.default_rng(368120)
    for _ in range(500):
        weight = rng.uniform()
        selected = weight * np.diag(rng.dirichlet(np.ones(6)))
        amplitude = rng.normal(size=(6, 6)) + 1j * rng.normal(size=(6, 6))
        other = amplitude @ amplitude.conj().T
        actual = selected + (1 - weight) * other / np.trace(other).real
        tolerance = 0.003
        noise = rng.uniform(-tolerance, tolerance, actual.shape)
        rounded = actual.real + (noise + noise.T) / 2
        for certificate in certificates:
            upper = np.sum(rounded * certificate) + tolerance * np.sum(abs(certificate))
            assert weight <= upper + 1e-12
    print("500 noisy positive mixtures checked for both certificates.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source_archive", type=Path, help="Besse et al. ETH SourceData.zip")
    arguments = parser.parse_args()
    certificates = []
    for label, density in load_density_matrices(arguments.source_archive):
        print(f"{label} conditional state, rounded matrix min eigenvalue {np.linalg.eigvalsh(density).min():.6f}")
        for tolerance in (0.0005, 0.002, 0.005, 0.010):
            bound, certificate = diagonal_bound(density, tolerance)
            print(f"absolute entry tolerance {tolerance:.4f}: selected fraction <= {bound:.6f}")
            if tolerance == 0.0005:
                certificates.append(certificate)
        pairs = ((0, 2), (0, 4), (2, 4)) if label == "even" else ((1, 3), (1, 5), (3, 5))
        for first, second in pairs:
            visibility = pair_visibility(density, first, second, 0.0005)
            max_gaussian_coefficient = -np.log(visibility) / (second - first)**2
            print(f"{first}:{second} visibility >= {visibility:.6f}, "
                  f"Gaussian coefficient <= {max_gaussian_coefficient:.6f}")
    check_certificates(certificates)


if __name__ == "__main__":
    main()
