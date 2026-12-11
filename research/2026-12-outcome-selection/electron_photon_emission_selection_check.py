"""Bound early electron-path selection using Henke et al.'s Zenodo archive."""

import argparse
from contextlib import ExitStack
import hashlib
import io
from pathlib import Path
import shutil
import tempfile
import zipfile

import cvxpy as cp
import h5py
import numpy as np
from scipy.io import loadmat


ARCHIVE_MD5 = "92610782b5675ac89394f941f199ff03"
MEAN_MATRIX = "Data/Figure4a_rho_avg.mat"
PHOTON_BASIS = "Data/SI_Figure7_SU_coherence_correction.mat"
POSTERIOR = "Data/Figure4_Bayesian_rec_chain.mat"
BURN_IN = 100_000
BLOCK_SIZE = 10_000
BELL = np.array([1, 0, 0, 1]) / np.sqrt(2)


def adjoint(matrix):
    return matrix.swapaxes(-1, -2).conj()


def inverse_root(matrix):
    values, vectors = np.linalg.eigh(matrix)
    assert np.min(values) > 0
    return (vectors / np.sqrt(values)[..., None, :]) @ adjoint(vectors)


def matrix_metrics(rho, path_witness):
    left = rho[..., :2, :2]
    right = rho[..., 2:, 2:]
    cross = rho[..., :2, 2:]
    free_cross = np.linalg.svd(cross, compute_uv=False).sum(axis=-1)
    normalized_cross = inverse_root(left) @ cross @ inverse_root(right)
    contraction = np.linalg.svd(normalized_cross, compute_uv=False)[..., 0]
    inverse_sum = inverse_root(left + right)
    values = np.linalg.eigvalsh(inverse_sum @ left @ inverse_sum)
    dual_bound = np.einsum("ij,...ji->...", path_witness, rho).real
    return np.stack((1 - contraction, 1 - 2 * free_cross,
                     np.minimum(1 - 2 * free_cross, dual_bound),
                     values[..., 1], 1 - values[..., 0]), axis=-1)


def positive_part(matrix):
    values, vectors = np.linalg.eigh(matrix)
    return (vectors * np.maximum(values, 0)) @ vectors.conj().T


def path_optimization(rho):
    left = cp.Variable((2, 2), hermitian=True)
    right = cp.Variable((2, 2), hermitian=True)
    zero = np.zeros((2, 2))
    sharp = cp.bmat([[left, zero], [zero, right]])
    primal = cp.Problem(cp.Maximize(cp.real(cp.trace(sharp))),
                        [left >> 0, right >> 0, rho - sharp >> 0])

    witness = cp.Variable((4, 4), hermitian=True)
    identity = np.eye(2)
    dual = cp.Problem(cp.Minimize(cp.real(cp.trace(witness @ rho))),
                      [witness >> 0, witness[:2, :2] >> identity, witness[2:, 2:] >> identity])
    for optimization in (primal, dual):
        optimization.solve(solver=cp.CLARABEL)
        assert optimization.status in (cp.OPTIMAL, cp.OPTIMAL_INACCURATE)

    block = np.zeros_like(rho)
    block[:2, :2] = positive_part(left.value)
    block[2:, 2:] = positive_part(right.value)
    root = inverse_root(rho)
    upper_scale = max(1.0, np.linalg.eigvalsh(root @ block @ root)[-1]) + 1e-10
    lower = np.trace(block).real / upper_scale

    test = witness.value
    correction = max(0, -np.linalg.eigvalsh(test)[0],
                     1 - np.linalg.eigvalsh(test[:2, :2])[0],
                     1 - np.linalg.eigvalsh(test[2:, 2:])[0])
    test = test + (correction + 1e-10) * np.eye(4)
    upper = np.trace(test @ rho).real
    assert 0 < upper - lower < 1e-6
    return lower, upper, test


def posterior_metrics(filename, rotation, path_witness):
    records = []
    total = np.zeros((4, 4), dtype=complex)
    with h5py.File(filename, "r") as source:
        stored = source["rec_rho"]
        assert stored.shape[1:] == (1_000_000, 4, 4)
        for start in range(BURN_IN, stored.shape[1], BLOCK_SIZE):
            raw = stored[0, start:start + BLOCK_SIZE]
            native = (raw["real"] + 1j * raw["imag"]).swapaxes(-1, -2)
            rotated = adjoint(rotation) @ native @ rotation
            total += rotated.sum(axis=0)
            records.append(matrix_metrics(rotated, path_witness))
        sample = native[::1000]
        pt = sample.reshape(-1, 2, 2, 2, 2).transpose(0, 3, 2, 1, 4).reshape(-1, 4, 4)
        np.testing.assert_allclose(np.linalg.eigvalsh(pt)[:, 0],
                                   source["rec_ent"][0, start:stored.shape[1]:1000],
                                   atol=2e-10, rtol=0)
        count = stored.shape[1] - BURN_IN
    return total / count, np.concatenate(records)


def read_archive(path, stack, chain_path):
    with path.open("rb") as source:
        assert hashlib.file_digest(source, "md5").hexdigest() == ARCHIVE_MD5
    archive = stack.enter_context(zipfile.ZipFile(path))
    rho = loadmat(io.BytesIO(archive.read(MEAN_MATRIX)))["rho"]
    unitary = np.kron(np.eye(2), loadmat(io.BytesIO(archive.read(PHOTON_BASIS)))["SU"])
    if chain_path is None:
        location = stack.enter_context(tempfile.TemporaryDirectory())
        chain_path = Path(location) / "posterior.mat"
        with archive.open(POSTERIOR) as source, chain_path.open("wb") as target:
            shutil.copyfileobj(source, target, length=2**20)
    return rho, unitary, chain_path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, help="Dataset_Henke_Entanglement.zip from Zenodo")
    parser.add_argument("--chain-file", type=Path, help="Reuse the extracted posterior MAT file")
    arguments = parser.parse_args()
    labels = ("same-rate projection limit", "arbitrary path fraction, trace norm bound",
              "arbitrary path fraction, combined witness bound",
              "maximum left confidence", "maximum right confidence")
    with ExitStack() as stack:
        rho, unitary, pathway = read_archive(arguments.archive, stack, arguments.chain_file)
        optimal_lower, optimal_upper, witness = path_optimization(rho)
        point = matrix_metrics(rho, witness)
        print(f"published mean state Bell fidelity {np.vdot(BELL, rho @ BELL).real:.9f}")
        print(f"sharp path fraction certified [{optimal_lower:.9f}, {optimal_upper:.9f}]")
        reconstructed, samples = posterior_metrics(pathway, unitary, witness)

    np.testing.assert_allclose(reconstructed, rho, atol=1e-6, rtol=0)
    print(f"posterior draws {len(samples)}; mean-state max difference {abs(reconstructed-rho).max():.3e}")
    print("metric                                    point       posterior 05/50/95 percentiles")
    for i, label in enumerate(labels):
        quantiles = "   ".join(f"{value:.7f}" for value in np.quantile(samples[:, i], (0.05, 0.5, 0.95)))
        print(f"{label:43s} {point[i]:.7f}  {quantiles}")

    assert 0.04 < point[0] < 0.05
    assert 0.45 < optimal_lower < optimal_upper < 0.46
    assert point[3] < 0.87 and point[4] < 0.71


if __name__ == "__main__":
    main()
