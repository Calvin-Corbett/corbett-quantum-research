"""Reconstruct number-threshold coherence from archived mechanical parity grids."""

import argparse
import hashlib
from pathlib import Path

import h5py
import numpy as np
from scipy.linalg import eigvalsh
from scipy.special import eval_genlaguerre, gammaln


TIMES = (0, 15, 30, 45, 60, 75, 90, 120, 150)
STATES = ("20230913_234926", "20230914_075106", "20230914_080335", "20230914_081654",
          "20230914_083512", "20230914_085013", "20230914_090604", "20230914_092653",
          "20230914_094516")
GROUND = "20230912_213236"
DRIVE_TO_ALPHA = 5.94
DATA_MD5 = "780b53131f2ff840daa0980703de9dc3"


def parity_data(archive, keys, key):
    group = archive[key]
    previous_key = keys[keys.index(key) - 1]
    previous = archive[previous_key]
    kind = previous["measurement"][()]
    if kind == b"parity measurement phase calibration":
        phase = 2 * np.pi * previous["xdata"][:].ravel()
        design = np.column_stack([np.ones(len(phase)), np.cos(phase), np.sin(phase)])
        offset, c, s = np.linalg.lstsq(design, previous["ydata"][:].ravel(), rcond=None)[0]
        amplitude = np.hypot(c, s)
    else:
        previous_key = "default"
        offset, amplitude = 0.52, 0.15
    alpha = DRIVE_TO_ALPHA * (group["xxdata"][:] + 1j * group["yydata"][:])
    response = (group["zzdata"][:] - offset) / amplitude
    assert alpha.shape == response.shape
    return alpha, response, previous_key, offset, amplitude


def parity_operators(alpha, dimension):
    z = 2 * alpha.ravel()
    magnitude = abs(z)**2
    operators = np.empty((len(z), dimension, dimension), dtype=complex)
    for n in range(dimension):
        fock_phase = (-1)**n * np.exp(-magnitude/2)
        for m in range(n, dimension):
            difference = m - n
            factor = np.exp((gammaln(n+1) - gammaln(m+1)) / 2)
            value = fock_phase * factor * z**difference * eval_genlaguerre(n, difference, magnitude)
            operators[:, m, n] = value
            if m != n:
                operators[:, n, m] = value.conj()
    return operators


def project_density(trial, threshold_projected):
    if threshold_projected:
        trial[:2, 2:] = 0
        trial[2:, :2] = 0
    values, vectors = np.linalg.eigh(trial)
    ordered = np.sort(values)[::-1]
    shifts = (np.cumsum(ordered) - 1) / np.arange(1, len(ordered)+1)
    shift = shifts[np.count_nonzero(ordered > shifts)-1]
    return (vectors * np.maximum(values-shift, 0)) @ vectors.conj().T


def fit_density(operators, response, threshold_projected=False):
    dimension = operators.shape[-1]
    flat = operators.reshape(len(operators), dimension**2)
    # Fit and remove a constant offset, which cannot produce an angular parity fringe.
    flat = flat - flat.mean(axis=0)
    data = response.ravel() - np.mean(response)
    gram = flat.T @ flat.conj()
    vector = flat.T @ data
    rate = eigvalsh(gram, subset_by_index=[len(gram)-1, len(gram)-1])[0]
    initial = np.zeros((dimension, dimension), complex)
    initial[0, 0] = 1
    state = initial
    auxiliary = state
    for step in range(1, 1501):
        gradient = (gram @ auxiliary.ravel() - vector).reshape(dimension, dimension)
        updated = project_density(auxiliary - gradient / rate, threshold_projected)
        if np.linalg.norm(updated - state) < 4e-10:
            state = updated
            break
        auxiliary = updated + (step - 1) / (step + 2) * (updated - state)
        state = updated
    predicted = flat.conj() @ state.ravel()
    residual = np.sqrt(np.mean(abs(predicted-data)**2))
    assert np.min(np.linalg.eigvalsh(state)) > -1e-12
    assert abs(np.trace(state)-1) < 1e-12
    return state, residual


def loss_only_threshold_bound(survival, thermal_occupation=0):
    gain = 1 + (1-survival)*thermal_occupation
    transmission = survival/gain
    assert (1-transmission)*np.sqrt(5/3) <= 1
    # Among inputs with n >= 2, the maximum two-step shift weight occurs at n = 2.
    return transmission * np.sqrt(6) * (1-transmission)**2 / gain**2


def parity_integral(alpha, parity, stride):
    x, ix = np.unique(alpha.real.ravel(), return_inverse=True)
    y, iy = np.unique(alpha.imag.ravel(), return_inverse=True)
    assert len(x)*len(y) == alpha.size
    integrand = np.empty((len(x), len(y)), dtype=complex)
    integrand[ix, iy] = (parity * alpha**2 * np.exp(-2*abs(alpha)**2)).ravel()
    integral = np.trapezoid(np.trapezoid(integrand[::stride, ::stride], y[::stride], axis=1), x[::stride])
    inner_radius = min(-x[0], x[-1], -y[0], y[-1])
    outside_bound = np.sqrt(2) * (4*inner_radius**2 + 2) * np.exp(-2*inner_radius**2)
    return abs(integral * 8 * np.sqrt(2) / np.pi), outside_bound


def check_parity_and_loss():
    grid = np.linspace(-2.38, 2.38, 41)
    alpha = grid[None, :] + 1j*grid[:, None]
    operators = parity_operators(alpha, 8)
    state = np.zeros((8, 8), complex)
    state[0, 0] = state[2, 2] = 0.5
    state[0, 2] = 0.5j
    state[2, 0] = -0.5j
    parity = np.einsum("kij,ji->k", operators, state).real.reshape(alpha.shape)
    reconstructed, residual = fit_density(operators, parity)
    assert abs(reconstructed[0, 2] - state[0, 2]) < 3e-6 and residual < 1e-6
    cross, tail = parity_integral(alpha, parity, 1)
    assert abs(cross - 0.5) < tail
    for survival in (0.3, 0.7, 0.89, 0.97):
        k = np.arange(2, 80)
        weights = survival*np.sqrt((k+1)*(k+2)/2)*(1-survival)**k
        assert abs(weights.max() - loss_only_threshold_bound(survival)) < 1e-14


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("hdf5", type=Path)
    parser.add_argument("--cutoff", type=int, default=12)
    parser.add_argument("--scale", type=float, default=1.0)
    args = parser.parse_args()
    assert args.cutoff >= 5
    check_parity_and_loss()
    with args.hdf5.open("rb") as file:
        if hashlib.file_digest(file, "md5").hexdigest() != DATA_MD5:
            parser.error("File does not match the published HDF5 archive.")
    with h5py.File(args.hdf5, "r") as archive:
        keys = list(archive.keys())
        for time, key in zip((-1, *TIMES), (GROUND, *STATES)):
            alpha, data, clock, _, scale = parity_data(archive, keys, key)
            alpha *= args.scale
            operators = parity_operators(alpha, args.cutoff)
            state, residual = fit_density(operators, data)
            _, zero_residual = fit_density(operators, data, threshold_projected=True)
            loss_cap = loss_only_threshold_bound(np.exp(-max(0, time)/132))
            thermal_cap = loss_only_threshold_bound(np.exp(-max(0, time)/128), 0.10)
            cross, outside = parity_integral(alpha, data, 1)
            coarse, _ = parity_integral(alpha, data, 2)
            print(f"{time:3} us {key} calib {clock} ({scale:.5f}) |rho02|={abs(state[0,2]):.6f} "
                  f"p0={state[0,0].real:.5f} p2={state[2,2].real:.5f} "
                  f"RMS {residual:.6f} vs {zero_residual:.6f} loss cap {loss_cap:.6f} "
                  f"thermal example {thermal_cap:.6f} "
                  f"parity {cross:.6f} coarse {coarse:.6f} outside {outside:.6f}", flush=True)


if __name__ == "__main__":
    main()
