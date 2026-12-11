"""Check the pair-localization witness and optionally refit public spectra."""

import argparse
import hashlib
from pathlib import Path
from zipfile import ZipFile

import numpy as np
from scipy.linalg import expm
from scipy.optimize import curve_fit


ARCHIVE_SHA256 = "d9443dc258f9ac0f0edfc227b8f0172282c7016a930f38dfb2d3b5dff8378da4"


def dissipator(operator, state):
    adjoint = operator.conj().T
    rate = adjoint @ operator
    return operator @ state @ adjoint - (rate @ state + state @ rate) / 2


def projector(vector):
    return np.outer(vector, vector.conj())


def generator(hamiltonian, jumps, state):
    result = -1j * (hamiltonian @ state - state @ hamiltonian)
    for jump in jumps:
        result += dissipator(jump, state)
    return result


def evolve(hamiltonian, jumps, state, duration):
    size = state.shape[0]
    basis = np.eye(size**2).reshape(size**2, size, size)
    matrix = np.column_stack([
        generator(hamiltonian, jumps, element).ravel() for element in basis
    ])
    return (expm(duration * matrix) @ state.ravel()).reshape(size, size)


def check_experiment():
    g_left, g_right = 141, 104
    coupling = np.hypot(g_left, g_right)
    a, b = g_left / coupling, g_right / coupling
    left, right, cavity, vacuum = np.eye(4)
    bright = a * left + b * right
    dark = b * left - a * right
    initial = projector(dark)
    interaction = np.outer(cavity, bright) + np.outer(bright, cavity)
    receiver = expm(-1j * np.pi * interaction / 2)
    assert np.allclose(receiver @ bright, -1j * cavity)
    assert np.allclose(receiver @ dark, dark)
    sign_flip = np.diag([1, -1, 1, 1])

    rate, loss_left, loss_right, detuning = 0.31, 0.07, 0.18, 0.22
    jumps = (
        np.sqrt(rate) * projector(left),
        np.sqrt(rate) * projector(right),
        np.sqrt(loss_left) * np.outer(vacuum, left),
        np.sqrt(loss_right) * np.outer(vacuum, right),
    )
    hamiltonian = np.diag([detuning, 0, 0, 0])
    derivative = np.trace(projector(bright) @ generator(hamiltonian, jumps, initial))
    assert np.isclose(derivative, 2 * a**2 * b**2 * rate)
    duration = 0.63
    state = evolve(hamiltonian, jumps, initial, duration)
    found = (receiver @ state @ receiver.conj().T)[2, 2].real
    expected = a**2 * b**2 * (
        np.exp(-loss_left * duration) + np.exp(-loss_right * duration)
        - 2 * np.exp(-(rate + (loss_left + loss_right) / 2) * duration)
        * np.cos(detuning * duration)
    )
    assert np.isclose(found, expected)
    changed = receiver @ sign_flip @ state @ sign_flip @ receiver.conj().T
    assert np.isclose(changed[2, 2].real - found, -4 * a * b * state[0, 1].real)
    localized = np.diag(np.diag(initial))
    target = float(bright @ localized @ bright)
    print(
        f"Published couplings: first bright-to-cavity swap {250 / coupling:.4f} ns, "
        f"projected-dark bright probability {target:.6f}, "
        f"predicted bright-dark splitting {coupling:.3f} MHz."
    )
    print("Phase reversal and short-time witness agree with the Lindblad evolution.")


def check_noise_controls():
    ground, left, right = np.eye(3)
    rate = 0.31
    local = (np.sqrt(rate) * projector(left), np.sqrt(rate) * projector(right))
    differential = (np.sqrt(rate / 2) * (projector(left) - projector(right)),)
    expected_local = (rate / 2, rate / 2, rate)
    expected_differential = (rate / 4, rate / 4, rate)
    for (index, column), local_rate, differential_rate in zip(
        ((1, 0), (2, 0), (1, 2)), expected_local, expected_differential
    ):
        coherence = np.outer((ground, left, right)[index], (ground, left, right)[column])
        for jumps, expected in [(local, local_rate), (differential, differential_rate)]:
            actual = -sum(dissipator(jump, coherence)[index, column] for jump in jumps)
            assert np.isclose(actual, expected)
    print("Both noise models agree on site coherence and differ on ground-to-site coherence.")


def lorentzian(frequency, amplitude, center, width):
    return amplitude / (1 + (2 * (frequency - center) / width) ** 2)


def doublet(frequency, offset, slope, amp_low, amp_high, low, high, width):
    return (
        offset + slope * frequency
        + lorentzian(frequency, amp_low, low, width)
        + lorentzian(frequency, amp_high, high, width)
    )


def check_archive(path):
    with path.open("rb") as file:
        assert hashlib.file_digest(file, "sha256").hexdigest() == ARCHIVE_SHA256
    with ZipFile(path) as archive:
        for label, run_ids, voltage, guess in (
            ("left", ("727_", "728_"), 1.8105, 141),
            ("right", ("677_",), 2.5225, 104),
        ):
            files = [
                name for name in archive.namelist()
                if name.startswith("MainText/Fig2/")
                and name.split("/")[2].startswith(run_ids)
                and name.endswith(".dat")
            ]
            cuts = []
            for name in files:
                with archive.open(name) as file:
                    data = np.loadtxt(file)
                cuts.append(data[np.isclose(data[:, 0], voltage, rtol=0, atol=1e-8)])
            cut = np.concatenate(cuts)
            frequency = (cut[:, 1] - 6.075e9) / 1e6
            signal = 1000 * cut[:, 3]
            fit, _ = curve_fit(
                doublet, frequency, signal, p0=[0, 0, 30, 30, -guess, guess, 40],
                bounds=(
                    [-np.inf, -np.inf, 0, 0, -220, 45, 1],
                    [np.inf, np.inf, np.inf, np.inf, -45, 220, 130],
                ),
            )
            inferred = (fit[5] - fit[4]) / 2
            rms = np.sqrt(np.mean((signal - doublet(frequency, *fit)) ** 2))
            assert abs(inferred - guess) < 10
            print(
                f"{label}: {len(cut)} points, coupling/2pi={inferred:.3f} MHz, "
                f"common FWHM={fit[6]:.3f} MHz, residual RMS={rms:.3f} mV"
            )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, nargs="?")
    args = parser.parse_args()
    check_experiment()
    check_noise_controls()
    if args.archive:
        check_archive(args.archive)
