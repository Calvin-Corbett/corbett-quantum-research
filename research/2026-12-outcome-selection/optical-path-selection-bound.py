"""Read the matched quartz-plate data and verify a bound on early projection events."""

import argparse
from pathlib import Path

import fitz
import numpy as np


def matched_quartz_run(drawings, bounds, x_ticks, y_ticks):
    def plot_coordinates(x, y):
        plate_thickness = 1200 * (x - x_ticks[0]) / (x_ticks[1] - x_ticks[0])
        concurrence = (y_ticks[0] - y) / (y_ticks[0] - y_ticks[1])
        return plate_thickness, concurrence

    markers = []
    for drawing in drawings:
        rectangle = drawing["rect"]
        if (drawing["type"] == "f" and bounds.contains(rectangle)
                and 2.0 < rectangle.width < 2.3 and 2.0 < rectangle.height < 2.3
                and len(drawing["items"]) == 4 and all(i[0] == "c" for i in drawing["items"])):
            markers.append((rectangle.x0 + rectangle.x1, rectangle.y0 + rectangle.y1))
    x, y = min(((x / 2, y / 2) for x, y in markers),
               key=lambda point: abs(plot_coordinates(*point)[0] - 780))
    caps = []
    for drawing in drawings:
        rectangle = drawing["rect"]
        if (drawing["type"] == "s" and len(drawing["items"]) == 1
                and rectangle.height < 0.001 and 1.2 < rectangle.width < 2.2
                and abs(rectangle.x0 + rectangle.x1 - 2 * x) < 0.03
                and 1.2 < abs(rectangle.y0 - y) < 4.0):
            caps.append(plot_coordinates(x, rectangle.y0)[1])
    if len(caps) != 2:
        raise ValueError(f"Expected two error-bar caps, found {len(caps)}")
    thickness, concurrence = plot_coordinates(x, y)
    return thickness, concurrence, min(caps), max(caps)


def read_figure(pdf):
    with fitz.open(pdf) as document:
        drawings = document[8].get_drawings()
    control = matched_quartz_run(drawings, fitz.Rect(137, 88, 276, 189),
                                (138.86, 274.89), (184.86, 93.10))
    recovery = matched_quartz_run(drawings, fitz.Rect(137, 230, 276, 331),
                                 (138.80, 269.43), (331.15, 235.06))
    for name, (thickness, value, lower, upper) in (("control", control), ("recovery", recovery)):
        print(f"{name} L/lambda={thickness:.2f} C={value:.4f} drawn interval [{lower:.4f}, {upper:.4f}]")
        assert abs(thickness - 780) < 1
    assert recovery[2] > control[3]
    for value in (2.336, 2.210):
        survive = (value - 2) / (2 * np.sqrt(2) - 2)
        print(f"S={value:.3f} implies surviving share >= {survive:.4f} among retained pairs (ideal input).")


def random_density(rng):
    amplitudes = rng.normal(size=(8, 8)) + 1j * rng.normal(size=(8, 8))
    # Vary parity leakage independently in each subensemble, including states
    # whose wrong-polarization probabilities are well below one per cent.
    amplitudes[2:6] *= 10 ** rng.uniform(-3, 0)
    state = amplitudes @ amplitudes.conj().T
    return state / np.trace(state).real


def check_selection_bound():
    rng = np.random.default_rng(522006)
    # Basis |A polarization, B polarization, B mode>. The local instrument
    # can coherently mix B's polarization and mode and split into two ports.
    tag = np.diag([1, 1, -1, -1] * 2)
    for _ in range(500):
        fraction = rng.uniform()
        hit = fraction * random_density(rng)
        surviving = (1 - fraction) * random_density(rng)
        leakage = np.trace((hit + surviving)[2:6, 2:6]).real
        projected = (hit + tag @ hit @ tag) / 2
        post = surviving + projected
        unitary, _ = np.linalg.qr(rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4)))
        optical = np.kron(np.eye(2), unitary)
        post = optical @ post @ optical.conj().T
        port_matrices = (post[:2, 4:6], post[2:4, 6:8])
        observed = 2 * sum(np.linalg.svd(block, compute_uv=False).sum() for block in port_matrices)
        available_leakage = min(leakage, fraction / 2)
        ceiling = 1 - fraction + 2 * np.sqrt(available_leakage * (fraction - available_leakage))
        assert observed <= ceiling + 1e-12
        deficit = max(0, 1 - observed)
        assert fraction <= deficit + 2 * leakage + 2 * np.sqrt(leakage * deficit) + 1e-12

        # With flags the trace-norm budget can saturate. B mode zero carries
        # an unhit Bell pair, while mode one flags a hit in the B=H block.
        bell = np.zeros(8)
        bell[[0, 6]] = np.sqrt((1 - fraction) / 2)
        selected = np.zeros(8)
        selected[[1, 5]] = np.sqrt([fraction - available_leakage, available_leakage])
        saturated = np.outer(bell, bell) + np.outer(selected, selected)
        assert np.isclose(2 * (abs(saturated[0, 6]) + abs(saturated[1, 5])), ceiling)
    calibrated_contrast, leakage = 0.90, 0.001
    deficit = 1 - calibrated_contrast
    cap = deficit + 2 * leakage + 2 * np.sqrt(leakage * deficit)
    print(f"500 instrument comparisons. Illustrative early-projector cap {cap:.3f}.")


def check_spectral_ports():
    rng = np.random.default_rng(390780)
    for _ in range(500):
        weight = rng.dirichlet(np.ones(30))
        theta = rng.uniform(-20 * np.pi, 20 * np.pi, len(weight))
        phases = np.exp(1j * theta)
        characteristic = weight @ phases
        double_delay = weight @ phases**2
        # A controllable sensor phase aligns the constant and double-delay terms.
        reference = -np.angle(double_delay) / 2
        plus = (1 + np.cos(theta + reference)) / 2
        marked = np.array([weight @ (plus * phases), weight @ ((1 - plus) * phases)])
        assert np.isclose(marked.sum(), characteristic, atol=1e-12)
        assert np.isclose(abs(marked[0] - marked[1]), (1 + abs(double_delay)) / 2, atol=1e-12)
        assert abs(marked).sum() >= (1 + abs(double_delay)) / 2 - 1e-12
    print("500 spectra satisfy the all-port phase correction and the recurrence lower bound.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path, help="arXiv:1010.1983v2 PDF")
    read_figure(parser.parse_args().pdf)
    check_selection_bound()
    check_spectral_ports()
