"""Extract the published Figure 4 marks from the PRX vector PDF and check the witnesses."""

import argparse
import hashlib
from pathlib import Path

import numpy as np
import pymupdf


PDF_SHA256 = "ba6ebd007b16236ea3ec2b51590b06f547b082eda873bc0aac89a33645932b28"
BLUE = (0.13, 0.47, 0.71)
RED = (0.84, 0.16, 0.16)
GREEN = (0.18, 0.63, 0.28)
ORANGE = (0.96, 0.50, 0.13)
BLACK = (0.0, 0.0, 0.0)


def marks(drawings, color, signature, ymin, ymax, expected_count):
    centers = []
    for path in drawings:
        rectangle = path["rect"]
        x = (rectangle.x0 + rectangle.x1) / 2
        y = (rectangle.y0 + rectangle.y1) / 2
        if not (376 < x < 556 and ymin < y < ymax and path["type"] == "s"):
            continue
        rounded_color = tuple(round(value, 2) for value in path["color"])
        shape = (len(path["items"]), round(rectangle.width, 1), round(rectangle.height, 1))
        if rounded_color == color and shape == signature:
            centers.append((x, y))
    # The red crosses consist of two coincident strokes up to PDF roundoff.
    groups = []
    for center in sorted(centers):
        if groups and max(abs(a - b) for a, b in zip(center, groups[-1][0])) < 0.002:
            groups[-1].append(center)
        else:
            groups.append([center])
    centers = np.array([np.mean(group, axis=0) for group in groups])
    assert centers.shape == (expected_count, 2), (color, centers.shape)
    return centers


def panel_four_d(drawings):
    signatures = [(BLUE, (1, 2.0, 2.0)), (ORANGE, (1, 0.0, 1.4)),
                  (GREEN, (1, 1.4, 0.0)), (RED, (1, 1.4, 1.4))]
    paths = [marks(drawings, color, shape, 175, 204, 66) for color, shape in signatures]
    centers = np.stack(paths, axis=1)
    assert np.max(np.ptp(centers[:, :, 0], axis=1)) < 0.004
    x = np.mean(centers[:, :, 0], axis=1)
    # The two main panel spans are the left/right frame and the zero/one ticks.
    ticks = [marks(drawings, BLACK, (1, 175.9, 0.0), 134, 207, 2),
             marks(drawings, BLACK, (1, 0.0, 69.9), 170, 172, 2)]
    y_top, y_zero = np.sort(ticks[0][:, 1])
    x_zero, x_end = ticks[1][:, 0]
    phase = 2 * np.pi * (x - x_zero) / (x_end - x_zero)
    probability = (y_zero - centers[:, :, 1]) / (y_zero - y_top)
    return phase, probability


def panel_four_c(drawings):
    signatures = [(BLUE, (1, 1.4, 1.4), 66), (RED, (8, 1.4, 1.4), 65),
                  (GREEN, (3, 1.4, 1.4), 65)]
    ticks = marks(drawings, BLACK, (1, 3.3, 0.0), 51, 124, 4)[:, 1]
    y_top, y_zero = ticks.min(), ticks.max()
    x_zero, x_end = marks(drawings, BLACK, (1, 0.0, 69.9), 87, 89, 2)[:, 0]
    results = []
    for color, shape, count in signatures:
        x, y = marks(drawings, color, shape, 53, 123, count).T
        phase = 2 * np.pi * (x - x_zero) / (x_end - x_zero)
        results.append((phase, 0.75 * (y_zero - y) / (y_zero - y_top)))
    return results


def harmonics(phase, values):
    design = np.array([np.ones(len(phase)), np.cos(phase), np.sin(phase)]).T
    coefficients, *_ = np.linalg.lstsq(design, values, rcond=None)
    error = np.sqrt(np.mean((values - design @ coefficients)**2, axis=0))
    return coefficients, error


def mixture_bounds(probabilities):
    differences = probabilities[:, None, :] - probabilities[None, :, :]
    pair_distances = np.sum(abs(differences), axis=2) / 2
    largest_pair = np.unravel_index(np.argmax(pair_distances), pair_distances.shape)
    common = probabilities.min(axis=0)
    # This common envelope attains the bound against arbitrary residual probability models.
    assert np.all(probabilities - common >= 0)
    assert np.allclose((probabilities - common).sum(axis=1), 1 - common.sum())
    return 1 - pair_distances[largest_pair], common.sum(), largest_pair


def print_witnesses(phase, probability, controls):
    normalization = probability.sum(axis=1)
    assert np.max(abs(normalization - 1)) < 4e-5
    print(f"Four plotted outcomes sum to {normalization.min():.6f} through {normalization.max():.6f}")
    probability = probability / normalization[:, None]
    pair_bound, common_bound, pair = mixture_bounds(probability)
    print(f"Common projection upper bound from most separated phase pair: {pair_bound:.6f}")
    print(f"Common projection upper bound from all phase settings: {common_bound:.6f}")
    print("Most separated phase indices:", pair)

    signs = np.array([[1, 1, -1, -1], [1, -1, 1, -1], [1, -1, -1, 1]])
    moments = probability @ signs.T
    coeffs, residual = harmonics(phase, moments)
    amplitude = np.linalg.norm(coeffs[1:], axis=0)
    print("Fourier amplitudes for source, receiver, signed joint probability:", amplitude)
    print("RMS deviations from a first harmonic:", residual)
    # Compare fixed extrema windows picked by the nominal 0/pi phase convention.
    positive = np.cos(phase) >= 0.95
    negative = np.cos(phase) <= -0.95
    plus = moments[positive].mean(axis=0)
    minus = moments[negative].mean(axis=0)
    half_span = abs(plus - minus) / 2
    print(f"Near 0, pi window sizes: {positive.sum()}, {negative.sum()}")
    print("Half differences at fixed phase windows:", half_span)
    print(f"Common projection upper bound from fixed parity contrast: {1 - half_span[2]:.6f}")
    # Allow any constant Q2 readout offset between -1 and 1.
    least_joint_signal = max(0, half_span[2] - half_span[0])
    print(f"Joint half difference remaining after arbitrary static readout offset: {least_joint_signal:.6f}")
    print(f"Emission-only projection upper bound with ideal transfer ceiling: {1 - least_joint_signal**2:.6f}")
    erased_from_joint = probability[:, 3] / (probability[:, 1] + probability[:, 3])
    parameters, _ = harmonics(phase, erased_from_joint)
    print(f"Conditional fringe recovered from joint points: {2 * np.linalg.norm(parameters[1:]):.6f} peak-to-peak")
    for name, (control_phase, values) in zip(("unmarked", "marked", "erased"), controls):
        parameters, error = harmonics(control_phase, values)
        print(f"{name}: mean {parameters[0]:.6f}, peak-to-peak {2*np.linalg.norm(parameters[1:]):.6f}, RMS {error:.6f}")


def check_emission_projection():
    identity = np.eye(2)
    x = np.array([[0, 1], [1, 0]])
    z = np.diag([1, -1])
    no_phonon = np.diag([1, 0])
    phonon = np.diag([0, 1])
    for balance in (0.31, 0.5, 0.82):
        for fraction in (0.0, 0.27, 1.0):
            for transfer in (0.0, 0.64, 1.0):
                wavefunction = np.array([np.sqrt(1 - balance), 0, 0, np.sqrt(balance)])
                quiet = np.kron(identity, no_phonon + np.sqrt(1 - fraction) * phonon)
                sharp = np.kron(identity, np.sqrt(fraction) * phonon)
                state = sum(np.outer(k @ wavefunction, k @ wavefunction) for k in (quiet, sharp))
                kept = np.kron(identity, no_phonon + np.sqrt(transfer) * phonon)
                lost = np.kron(identity, np.array([[0, np.sqrt(1 - transfer)], [0, 0]]))
                state = sum(k @ state @ k.T for k in (kept, lost))
                assert abs(np.trace(state) - 1) < 1e-14
                ideal = 2 * np.sqrt(balance * (1 - balance) * (1 - fraction) * transfer)
                value = np.trace(state @ np.kron(x, x))
                assert abs(value - ideal) < 1e-14
                # Check correction for an asymmetric receiver with a constant readout offset.
                offset, visibility = 0.14, 0.68
                source_measurement = (x + z) / np.sqrt(2)
                seen = np.trace(state @ np.kron(source_measurement, offset * identity + visibility * x))
                unmarked = np.trace(state @ np.kron(source_measurement, identity))
                assert abs(seen - offset * unmarked - visibility * ideal / np.sqrt(2)) < 1e-14


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    digest = hashlib.sha256(args.pdf.read_bytes()).hexdigest()
    if digest != PDF_SHA256:
        parser.error(f"The vector extraction is calibrated to {PDF_SHA256}, received {digest}.")
    with pymupdf.open(args.pdf) as document:
        drawings = document[5].get_drawings()
    phase, probability = panel_four_d(drawings)
    controls = panel_four_c(drawings)
    print_witnesses(phase, probability, controls)
    check_emission_projection()
    if args.output is not None:
        np.savetxt(args.output, np.column_stack([phase, probability]), delimiter="\t",
                   fmt="%.8f", header="phase_rad\tPgg\tPge\tPeg\tPee", comments="")


if __name__ == "__main__":
    main()
