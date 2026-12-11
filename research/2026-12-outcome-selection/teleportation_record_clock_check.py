"""Check coordinates from the logical Bell-transfer plot and a weak parity model."""

import argparse
from hashlib import sha256
from pathlib import Path

import numpy as np
from numpy.testing import assert_allclose
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import ndtr, ndtri


PDF_HASH = "d56797bf2d68f7e00c8fdef7cf1668ffc10a9d69b226feb5b3c63d94e480e5e8"
BLUE_GREEN = (0.2235141545534134, 0.47843137383461, 0.49802395701408386)
DARK_GREEN = (0.10588235408067703, 0.3333180844783783, 0.3490043580532074)
X = np.array([[0, 1], [1, 0]])
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1, -1])
IDENTITY = np.eye(2)
PARITY = np.kron(X, X)
JOIN_ZERO = np.kron(IDENTITY, np.array([[1], [0]]))


def read_plot(path):
    import fitz

    assert sha256(path.read_bytes()).hexdigest() == PDF_HASH
    with fitz.open(path) as pdf:
        paths = pdf[2].get_drawings()
        ticks = [
            g["rect"].x0
            for g in paths
            if g["type"] == "s"
            and g["rect"].width < 0.001
            and 395 < g["rect"].x0 < 510
            and abs(g["rect"].height - 195.893) < 0.01
        ]
        assert len(ticks) == 6
        ticks.sort()
        assert_allclose(np.diff(ticks), np.diff(ticks).mean(), atol=0.001)
        ends = []
        for color in (BLUE_GREEN, DARK_GREEN):
            rect, = (
                g["rect"] for g in paths if g["type"] == "f" and g["fill"] == color
                and abs(g["rect"].y0 - 240.047) < 0.005 and len(g["items"]) == 1
            )
            ends.append(rect.x1)
    return (np.array(ends) - ticks[0]) / (ticks[-1] - ticks[0])


def final_corrections(parity, readout):
    correction = (Z if parity < 0 else IDENTITY) @ (X if readout else IDENTITY)
    measured = np.kron(np.eye(2)[readout].reshape(1, 2), IDENTITY)
    return correction @ measured


def bell_overlap_from_maps(maps):
    return sum(abs(np.trace(operator))**2 / 4 for operator in maps)


def check_last_readout_axis():
    rng = np.random.default_rng(2704)
    for _ in range(60):
        axis = rng.normal(size=3)
        axis /= np.linalg.norm(axis)
        selective = axis[0] * X + axis[1] * Y + axis[2] * Z
        maps = []
        for parity in (-1, 1):
            projected = (np.eye(4) + parity * PARITY) / 2 @ JOIN_ZERO
            for sign in (-1, 1):
                sender = np.kron((IDENTITY + sign * selective) / 2, IDENTITY)
                for result in (0, 1):
                    maps.append(final_corrections(parity, result) @ sender @ projected)
        assert_allclose(sum(k.conj().T @ k for k in maps), IDENTITY, atol=1e-14)
        assert_allclose(bell_overlap_from_maps(maps), (1 + axis[2] ** 2) / 2, atol=1e-14)


def weak_instrument(probabilities):
    amps = np.sqrt(probabilities)
    return (amps[0] + amps[1]) / 2 * np.eye(4) + (amps[0] - amps[1]) / 2 * PARITY


def check_early_records():
    rng = np.random.default_rng(5801)
    for _ in range(80):
        probs = rng.random((2, 5))
        probs /= probs.sum(axis=1, keepdims=True)
        q = rng.uniform(0, 1)
        r = q / 2
        stopped = []
        resumed = []
        for h in range(probs.shape[1]):
            weak = weak_instrument(probs[:, h])
            for final_b in (0, 1):
                # The sign of the I-vs-X amplitudes is known from the early record.
                signed = Z if probs[0, h] < probs[1, h] else IDENTITY
                stopped.append(signed @ final_corrections(1, final_b) @ weak @ JOIN_ZERO)
            for parity_index, parity in enumerate((1, -1)):
                end = (np.eye(4) + parity * PARITY) / 2
                given_final = np.array(
                    [(1 - r) * probs[parity_index, h], r * probs[1 - parity_index, h]]
                )
                guess_flip = given_final[0] < given_final[1]
                guess = -parity if guess_flip else parity
                for final_b in (0, 1):
                    readout = final_corrections(guess, final_b) @ end
                    resumed.append(np.sqrt(1 - r) * readout @ weak @ JOIN_ZERO)
                    resumed.append(np.sqrt(r) * readout @ np.kron(Z, IDENTITY) @ weak @ JOIN_ZERO)
        assert_allclose(sum(k.conj().T @ k for k in stopped), IDENTITY, atol=1e-14)
        assert_allclose(sum(k.conj().T @ k for k in resumed), IDENTITY, atol=1e-14)
        diversity = np.abs(probs[0] - probs[1]).sum() / 2
        expected_lost = np.minimum((1 - r) * probs, r * probs[::-1, :]).sum() / 2
        assert_allclose(bell_overlap_from_maps(stopped), (1 + diversity) / 2, atol=1e-14)
        assert_allclose(bell_overlap_from_maps(resumed), 1 - expected_lost, atol=1e-14)
        assert expected_lost >= q * (1 - diversity) / 2 - 1e-14


def gaussian_error(mu, q):
    r = q / 2
    if mu == 0 or r == 0:
        return r
    offset = np.log((1 - r) / r) / (2 * mu)
    return (1 - r) * ndtr(-offset - mu) + r * ndtr(offset - mu)


def check_gaussian_error():
    for mu in (0.1, 0.4, 1.0, 2.5):
        for q in (0.05, 0.25, 0.5, 1.0):
            r = q / 2
            crossing = -np.log((1 - r) / r) / (2 * mu)

            def density(h, mean):
                return np.exp(-0.5 * (h - mean) ** 2) / np.sqrt(2 * np.pi)

            part1 = quad(lambda h: (1 - r) * density(h, mu), -np.inf, crossing)[0]
            part2 = quad(lambda h: r * density(h, -mu), crossing, np.inf)[0]
            assert_allclose(gaussian_error(mu, q), part1 + part2, atol=1e-12)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phoenix_pdf", type=Path)
    lower, upper = read_plot(parser.parse_args().phoenix_pdf)
    corr_min = 2 * upper - 1
    corr_max = 2 * lower - corr_min
    assert_allclose((lower, upper), (0.854, 0.914), atol=0.0005)
    print(f"Bell overlap={lower:.6f}..{upper:.6f}, unordered correlations={corr_min:.6f}, {corr_max:.6f}")
    print(f"early entanglement-breaking component upper={2*(1-lower):.6f}")
    check_last_readout_axis()
    check_early_records()
    check_gaussian_error()
    print("60 axes, 80 discrete instruments and 16 Gaussian cases verified")
    for mu in (0, 0.25, 0.5, 1, 1.5, 2):
        d = 2 * ndtr(mu) - 1
        bound = min(1, 2 * (1 - lower) / (1 - d))
        q_one_fidelity = 1 - gaussian_error(mu, 1)
        exact_bound = (
            1 if q_one_fidelity >= lower
            else brentq(lambda q: 1 - gaussian_error(mu, q) - lower, 0, 1)
        )
        print(
            f"prefix separation={mu:.2f}, D={d:.6f}, q_bound={bound:.6f}, "
            f"optimal-decoder q_bound={exact_bound:.6f}, q=1 fidelity={q_one_fidelity:.6f}"
        )
    print(f"every-shot compatible at Gaussian separation mu >= {ndtri(lower):.6f}")


if __name__ == "__main__":
    main()
