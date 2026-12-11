"""Read Opremcak et al. Fig. 4(c) and check a two-detector absorption echo.

Usage: python jpm_absorption_echo.py opremcak-jpm.pdf
PDF: https://arxiv.org/pdf/2008.02346 (the archived version checked below)
Dependencies: PyMuPDF, NumPy and SciPy.
"""

import argparse
from hashlib import sha256
from math import atan, exp, pi, sqrt
from pathlib import Path

import fitz
import numpy as np
from scipy.linalg import expm


PDF_SHA256 = "0210857cbdffcab84242db30106a9ec939507ff12703473e4b904b10c6532f5a"


def read_figure(pdf):
    if sha256(pdf.read_bytes()).hexdigest() != PDF_SHA256:
        raise ValueError("Use the vector arXiv PDF with the documented SHA-256.")
    with fitz.open(pdf) as document:
        paths = document[3].get_drawings()

    x_start, x_end = 254.50, 370.436
    y_top, y_bottom = 180.6977, 257.9516
    curves = {}
    for path in paths:
        bounds, segments, color = path["rect"], path["items"], path["color"]
        if (color is None or len(segments) != 101 or abs(bounds.x0 - x_start) > 0.03
                or abs(bounds.x1 - x_end) > 0.03 or bounds.y0 < y_top - 0.03
                or bounds.y1 > y_bottom + 0.03):
            continue
        # The last PDF segment extends a small fraction beyond the x=100 grid line.
        points = [segments[0][1], *(segment[2] for segment in segments[:-1])]
        time = np.array([(point.x - x_start) * 100 / (x_end - x_start) for point in points])
        np.testing.assert_allclose(time, np.arange(101), atol=0.013, rtol=0)
        probability = np.array([(y_bottom - point.y) / (y_bottom - y_top) for point in points])
        label = "bright" if color[0] > color[2] else "dark"
        if label in curves:
            raise ValueError(f"More than one vector trace identified for {label}")
        curves[label] = probability
    if curves.keys() != {"bright", "dark"}:
        raise ValueError("Expected one bright and one dark photocounter trace")
    return curves


def damped_swap(coupling, relaxation, duration, cavity_loss=0):
    generator = np.array([
        [-cavity_loss / 2, -1j * coupling],
        [-1j * coupling, -relaxation / 2],
    ])
    return expm(duration * generator)


def echo_formula(p_cavity, p_junction, marked):
    no_mark = (p_cavity + p_junction) ** 2
    accepted = (1 - marked) * no_mark + marked * (p_cavity**2 + p_junction**2)
    coherent_weight = (1 - marked) * no_mark + marked * p_cavity**2
    return accepted, coherent_weight / accepted


def first_cavity_zero(coupling, relaxation, cavity_loss=0):
    decay_difference = (relaxation - cavity_loss) / 4
    frequency = sqrt(coupling**2 - decay_difference**2)
    return (pi / 2 + atan(decay_difference / frequency)) / frequency


def propagate_density(rho, swap):
    """Apply a swap and amplitude damping on two rails and a common vacuum."""
    survivor = np.zeros((5, 5), dtype=complex)
    survivor[:2, :2] = swap
    survivor[2:4, 2:4] = swap
    survivor[4, 4] = 1
    propagated = survivor @ rho @ survivor.conj().T
    # In this excitation-diagonal input sector any loss ends in the same vacuum.
    propagated[4, 4] += np.trace(rho) - np.trace(propagated)
    return propagated


def check_echo():
    rng = np.random.default_rng(20261212)
    ket = np.array([1, 0, 1, 0, 0], dtype=complex) / sqrt(2)
    rho = np.outer(ket, ket.conj())
    groups = np.array([0, 1, 0, 2, 0])
    pinching = groups[:, None] == groups
    emission = np.array([0, 2])
    for _ in range(500):
        coupling = rng.uniform(0.05, 0.6)
        relaxation = rng.uniform(0.01, 0.4)
        duration = rng.uniform(0.02, 12)
        marked = rng.uniform(0, 1)
        swap = damped_swap(coupling, relaxation, duration)
        midpoint = propagate_density(rho, swap)
        midpoint = (1 - marked) * midpoint + marked * pinching * midpoint
        final = propagate_density(midpoint, swap.conj().T)
        returned = final[np.ix_(emission, emission)]
        accept = np.trace(returned).real
        contrast = 2 * abs(returned[0, 1]) / accept
        predicted = echo_formula(*np.abs(swap[:, 0])**2, marked)
        np.testing.assert_allclose((accept, contrast), predicted, atol=2e-13, rtol=0)
        assert np.linalg.eigvalsh(final).min() > -1e-13


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    args = parser.parse_args()
    curves = read_figure(args.pdf)
    check_echo()
    bright, dark = curves["bright"], curves["dark"]
    for time in (0, 5, 6, 8, 10, 12, 14, 100):
        print(f"Fig. 4(c) {time:3} ns: bright {bright[time]:.5f}, dark {dark[time]:.5f}")
    print(f"6 to 12 ns contrast drop in bright reports: {bright[6] - bright[12]:.5f}")
    print(f"Ideal retained-mark fraction of 6 ns reports <= {bright[12] / bright[6]:.5f}")

    coupling, relaxation = pi / 10, 1 / 5
    zero = first_cavity_zero(coupling, relaxation)
    p_cavity, p_junction = np.abs(damped_swap(coupling, relaxation, zero)[:, 0])**2
    np.testing.assert_allclose([p_cavity, p_junction], [0, exp(-relaxation * zero / 2)], atol=1e-14)
    print(f"Cavity zero {zero:.5f} ns; junction survival {p_junction:.5f}; echo acceptance {p_junction**2:.5f}")
    for offset in (-0.5, 0, 0.5):
        populations = np.abs(damped_swap(coupling, relaxation, zero + offset)[:, 0])**2
        for marked in (0, 0.25, 1):
            accept, contrast = echo_formula(*populations, marked)
            print(f"Offset {offset:+.1f} ns, mark {marked:.2f}: acceptance {accept:.6f}, visibility {contrast:.6f}")
    junction_populations = []
    for measured_mhz, cavity_lifetime in ((62, 1530), (63, 1510)):
        coupling = 2 * pi * measured_mhz / 1000
        cavity_loss = 1 / cavity_lifetime
        time = first_cavity_zero(coupling, relaxation, cavity_loss)
        expected_population = exp(-(relaxation + cavity_loss) * time / 2)
        populations = np.abs(damped_swap(coupling, relaxation, time, cavity_loss)[:, 0])**2
        np.testing.assert_allclose(populations, [0, expected_population], atol=1e-14, rtol=0)
        junction_populations.append(expected_population)
        print(f"{measured_mhz} MHz spectroscopy: cavity zero {time:.5f} ns; junction survival {expected_population:.6f}")
    left, right = junction_populations
    accepted = (left**2 + right**2) / 2
    imbalance = left * right / accepted
    print(f"Two-device predicted echo acceptance {accepted:.6f}, visibility from imbalance alone {imbalance:.8f}")
    print(f"All photons returned in the linear n=2, 3, 27 model: {[(left**(2*n)+right**(2*n))/2 for n in (2, 3, 27)]}")
    print("500 seeded density-matrix controls passed.")


if __name__ == "__main__":
    main()
