"""Measure a published electron spectrum and check a mixed-mode detector-echo bound."""

import argparse
import hashlib
import io
from pathlib import Path
from zipfile import ZipFile

import numpy as np
from scipy.linalg import eigh


HBAR = 0.6582119569  # meV ps
ARCHIVE_MD5 = "2e7177c968e540d80e7d06047f62d4bc"


def read_map(archive, member):
    data = np.genfromtxt(io.BytesIO(archive.read(member)), delimiter="\t")
    time, energy, field = data[0, 1:], data[1:, 0], data[1:, 1:]
    if not (
        np.isfinite(field).all() and np.allclose(np.diff(time), np.diff(time)[0])
        and np.allclose(np.diff(energy), np.diff(energy)[0])
    ):
        raise ValueError(f"Expected a uniform, finite Wigner grid in {member}")
    return time, energy, field / (2 * np.pi * HBAR)


def inverse_wigner(time, energy, field, samples):
    target = np.linspace(time[0], time[-1], samples)
    dt = target[1] - target[0]
    de = energy[1] - energy[0]
    lag = np.arange(1 - samples, samples) * dt
    # The sinc-squared multiplier integrates piecewise-linear interpolation
    # between the energy samples instead of treating the samples as point masses.
    kernel = de * np.sinc(de * lag / (2 * np.pi * HBAR))**2
    plane_waves = np.exp(-1j * lag[:, None] * energy[None, :] / HBAR)
    characteristic = (kernel[:, None] * plane_waves) @ field
    midpoint = np.linspace(time[0], time[-1], 2 * samples - 1)
    lower = np.clip(np.searchsorted(time, midpoint) - 1, 0, len(time) - 2)
    fraction = (midpoint - time[lower]) / (time[lower + 1] - time[lower])
    interpolated = characteristic[:, lower] * (1 - fraction) + characteristic[:, lower + 1] * fraction
    row = np.arange(samples)[:, None]
    matrix = dt * interpolated[row - row.T + samples - 1, row + row.T]
    matrix = (matrix + matrix.conj().T) / 2
    trace = matrix.trace().real
    return matrix / trace, trace


def physical_projection(values):
    """Frobenius-nearest positive trace-one matrix in the raw eigenbasis."""
    descending = values[::-1]
    counts = np.arange(1, len(values) + 1)
    thresholds = (np.cumsum(descending) - 1) / counts
    eligible = descending > thresholds
    threshold = thresholds[np.flatnonzero(eligible)[-1]]
    projected = np.maximum(values - threshold, 0)
    assert np.isclose(projected.sum(), 1)
    return projected


def integrate(data, time, energy):
    return np.trapezoid(np.trapezoid(data, time, axis=1), energy)


def read_archive(path, samples):
    if hashlib.md5(path.read_bytes()).hexdigest() != ARCHIVE_MD5:
        raise ValueError("Unexpected source archive checksum")
    with ZipFile(path) as archive:
        members = sorted(name for name in archive.namelist() if name.startswith("Figure 3/NPL")
                         and name.endswith("M.dat"))
        if len(members) != 8:
            raise ValueError("Expected eight measured scans")
        for name in members:
            time, energy, field = read_map(archive, name)
            integral = integrate(field, time, energy)
            purity = 2 * np.pi * HBAR * integrate(field**2, time, energy) / integral**2
            matrix, trace = inverse_wigner(time, energy, field, samples)
            eigenvalues = eigh(matrix, eigvals_only=True, driver="evd")
            projected = physical_projection(eigenvalues)
            assert abs(trace - integral) < 0.003
            assert abs(np.sum(eigenvalues**2) - purity) < 0.001
            print(f"{Path(name).stem}: mass={integral:.4f} raw-purity={purity:.4f} "
                  f"raw-top={eigenvalues[-1]:.4f} negative-mass={-eigenvalues[eigenvalues < 0].sum():.4f} "
                  f"PSD-fit-top={projected[-1]:.4f}")


def verify():
    rng = np.random.default_rng(202611)
    for _ in range(96):
        rank = 12
        amplitudes = rng.normal(size=(rank, rank)) + 1j * rng.normal(size=(rank, rank))
        rho = amplitudes @ amplitudes.conj().T
        rho /= rho.trace()
        eigenvalues, basis = np.linalg.eigh(rho)
        sqrt_rho = (basis * np.sqrt(eigenvalues)) @ basis.conj().T
        receiver, _ = np.linalg.qr(rng.normal(size=(rank, 5)) + 1j * rng.normal(size=(rank, 5)))
        transfer = np.diag(rng.uniform(0, 1, size=5)) @ receiver.conj().T
        cap = np.linalg.eigvalsh(transfer @ rho @ transfer.conj().T)[-1]
        _, singular_values, right = np.linalg.svd(transfer @ sqrt_rho)
        assert np.isclose(singular_values[0]**2, cap)
        coherent_vector = sqrt_rho @ right[0].conj()
        incoherent_vector = np.zeros(rank)
        for vector in (coherent_vector, incoherent_vector):
            block = np.block([[np.ones((1, 1)), vector.conj()[None, :]], [vector[:, None], rho]])
            assert np.linalg.eigvalsh(block).min() > -1e-12
        assert np.isclose(np.linalg.norm(transfer @ coherent_vector)**2, cap)
        assert cap <= np.trace(transfer @ rho @ transfer.conj().T).real + 1e-12
    p = 0.2
    print("Verified 96 tight mixed-mode bounds and zero-coherence completions")
    print(f"Illustration: all modes captured, one effective mode 0.070, "
          f"contrast at most {np.sqrt(p + (1 - p) * 0.070):.3f} for p={p:.2f}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", nargs="?", type=Path)
    parser.add_argument("--samples", type=int, default=1320)
    args = parser.parse_args()
    if args.samples < 1240:
        parser.error("Use at least 1240 time samples to cover the source energy range")
    verify()
    if args.archive:
        read_archive(args.archive, args.samples)


if __name__ == "__main__":
    main()
