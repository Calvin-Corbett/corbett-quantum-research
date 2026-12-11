"""Replay Gaikwad et al. Fig. 3(c) and check a discard-and-retrieve test.

Run with Python, PyMuPDF, NumPy and SciPy against arXiv:2401.13735v2.
"""

import argparse
from hashlib import sha256
from math import exp, log, sqrt
from pathlib import Path

import fitz
import numpy as np
from scipy.linalg import expm
from scipy.optimize import least_squares


PDF_SHA256 = "6ce83a3b42d2dce3b4a926b3d455264f55490c58e9bfa46d192648ce5b649355"


def read_panel(pdf):
    if sha256(pdf.read_bytes()).hexdigest() != PDF_SHA256:
        raise ValueError("Use the archived arXiv PDF version with the documented SHA-256")
    data = {}
    with fitz.open(pdf) as document:
        for path in document[2].get_drawings():
            edges, bounds = path["items"], path["rect"]
            if len(edges) != 50 or not (196 < bounds.x0 < 197 and 303 < bounds.x1 < 304):
                continue
            points = np.array([edges[0][1], *(edge[2] for edge in edges)])
            time = (points[:, 0] - 196.33618) * 10 / (303.84225 - 196.33618)
            np.testing.assert_allclose(time, np.linspace(0, 10, 51), atol=0.005, rtol=0)
            concurrence = (173.4000 - points[:, 1]) / (173.4000 - 119.64809)
            data["on" if path["color"][1] > 0.5 else "off"] = concurrence
    if data.keys() != {"on", "off"}:
        raise ValueError("The two expected Fig. 3(c) vector traces were not present")
    return np.linspace(0, 10, 51), data


def fit_swap(times, data):
    def residual(parameters):
        amplitude, life, period, delay = parameters
        return amplitude * np.exp(-times / life) * np.abs(np.cos(np.pi * (times-delay) / period)) - data

    fit = least_squares(residual, [0.88, 6, 2.2, 0], bounds=([0.7, 1, 1.9, -0.4], [1.02, 30, 2.5, 0.4]))
    return fit.x, sqrt(np.mean(fit.fun**2))


def traced_return_channel(write, read, survival, retained_phase):
    # At the break the environment holds the input after amplitude damping.
    # Combining the write efficiency with hold and read damping is independently
    # verified below by evolving the full three-qubit reference-system model.
    eta = (np.sin(write) * np.sin(read))**2 * survival
    concurrence = retained_phase * sqrt(eta)
    return (1 + eta + 2 * concurrence) / 4, concurrence


def apply_local(rho, kraus, qubit):
    result = np.zeros_like(rho)
    for step in kraus:
        operator = np.kron(np.kron(np.eye(2**qubit), step), np.eye(2**(2-qubit)))
        result += operator @ rho @ operator.conj().T
    return result


def concurrence(rho):
    pauli_y = np.array([[0, -1j], [1j, 0]])
    spin_flip = np.kron(pauli_y, pauli_y)
    roots = np.sort(np.sqrt(np.maximum(0, np.linalg.eigvals(rho @ spin_flip @ rho.conj() @ spin_flip).real)))
    return max(0, roots[-1] - roots[:-1].sum())


def verify_channel():
    exchange = np.zeros((4, 4))
    exchange[1, 2] = exchange[2, 1] = 1
    bell = np.array([1, 0, 0, 1]) / sqrt(2)
    initial = np.kron(bell, [1, 0])
    rng = np.random.default_rng(20261212)
    for _ in range(250):
        write, read = rng.uniform(0.05, np.pi / 2, 2)
        survival, phase = rng.uniform(0, 1, 2)
        put = np.kron(np.eye(2), expm(-1j * write * exchange)) @ initial
        rho = np.outer(put, put.conj())
        replacement = (np.diag([1, 0]), np.array([[0, 1], [0, 0]]))
        rho = apply_local(rho, replacement, qubit=1)
        damping = (np.diag([1, sqrt(survival)]), np.array([[0, sqrt(1-survival)], [0, 0]]))
        rho = apply_local(rho, damping, qubit=2)
        dephasing = (sqrt((1 + phase)/2) * np.eye(2), sqrt((1 - phase)/2) * np.diag([1, -1]))
        rho = apply_local(rho, dephasing, qubit=2)
        get = np.kron(np.eye(2), expm(1j * read * exchange))
        rho = get @ rho @ get.conj().T
        measured = np.trace(rho.reshape(4, 2, 4, 2), axis1=1, axis2=3)
        observed = ((bell @ measured @ bell).real, concurrence(measured))
        np.testing.assert_allclose(observed, traced_return_channel(write, read, survival, phase), atol=2e-8, rtol=0)

    # A logged +/- pi/2 phase-kick channel and an unread number projection
    # give the same qubit channel at each flag. Only the phase kicks can be undone.
    state = np.array([[0.4, 0.2 + 0.1j], [0.2 - 0.1j, 0.6]])
    kicks = [np.diag([np.exp(-1j*sign*np.pi/4), np.exp(1j*sign*np.pi/4)]) for sign in (-1, 1)]
    np.testing.assert_allclose(sum(k @ state @ k.conj().T for k in kicks)/2, np.diag(np.diag(state)), atol=1e-14)
    for kick in kicks:
        np.testing.assert_allclose(kick.conj().T @ (kick @ state @ kick.conj().T) @ kick, state, atol=1e-14)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paper", type=Path)
    args = parser.parse_args()
    time, data = read_panel(args.paper)
    for index in (0, 6, 10, 22, 28):
        print(f"Fig. 3(c) t={time[index]:.1f} us: coupled C={data['on'][index]:.5f}, idle C={data['off'][index]:.5f}")
    fit, residual = fit_swap(time, data["on"])
    print(f"Descriptive swapped-amplitude fit period={fit[2]:.5f} us, residual RMS={residual:.5f}")
    print(f"Illustrative upper fraction for full sharp cuts before first revival: {1-data['on'][10]:.5f}")
    hold = log(2) / 2.4
    survival = exp(-hold / 28)
    for interpretation, phase in (("logged phase kicks reversed", 1), ("sharp labels at flags", 0.5)):
        fidelity, co = traced_return_channel(np.pi/2, np.pi/2, survival, phase)
        print(f"{interpretation}: hold={hold:.6f} us, energy survival={survival:.6f}, C={co:.6f}, F={fidelity:.6f}")
    verify_channel()
    print("250 seeded reference-system-environment channel checks passed.")


if __name__ == "__main__":
    main()
