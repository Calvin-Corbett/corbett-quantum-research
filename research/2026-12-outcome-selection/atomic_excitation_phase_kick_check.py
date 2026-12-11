"""Check the excitation-time plot and the excitation-sector phase-pulse test."""

import argparse
from hashlib import sha256
from math import exp, isclose, sqrt
from pathlib import Path

import fitz
import numpy as np


MANUSCRIPT_HASH = "4f3f99ccff593fab5b5e70545ca2ae53d5aead30b82914fd007badbe7ce2f454"

# Colors of the observed points in the vector Fig. 3 of the open manuscript.
SERIES = {
    (0.294, 0.533, 0.635): (2, [10, 18, 27]),
    (0.427, 0.639, 0.302): (4, [10, 18, 27]),
    (0.451, 0.294, 0.369): (3, [36]),
}


def read_fig3(path):
    assert sha256(path.read_bytes()).hexdigest() == MANUSCRIPT_HASH
    with fitz.open(path) as document:
        figure_paths = document[4].get_drawings()
    # Locations of labeled 0 and -1 ticks on the plotted response axis.
    zero, negative_one = 177.29355, 264.39197
    scale = negative_one - zero
    ratios = {}
    for color, (nominal_depth, times) in SERIES.items():
        bars = [
            path["rect"]
            for path in figure_paths
            if path["type"] == "s"
            and tuple(round(channel, 3) for channel in path["color"]) == color
            and path["rect"].width < 0.001
            and 190 < path["rect"].x0 < 454
            and path["rect"].height > 15
        ]
        bars.sort(key=lambda bar: bar.x0)
        for duration, bar in zip(times, bars, strict=True):
            center = (bar.y0 + bar.y1) / 2
            ratio = (zero - center) / scale
            error = bar.height / (2 * scale)
            ratios[nominal_depth, duration] = ratio, error
            print(f"OD ~{nominal_depth}, {duration} ns: {ratio:+.3f} +/- {error:.3f}")

    narrow, narrow_err = ratios[3, 36]
    assert (round(narrow, 2), round(narrow_err, 2)) == (-0.82, 0.31)
    strong, strong_err = ratios[2, 27]
    assert (round(strong, 2), round(strong_err, 2)) == (-1.14, 0.22)
    assert (round(ratios[4, 10][0], 2), round(ratios[4, 10][1], 2)) == (0.54, 0.28)
    print(f"36 ns central transmission-area coefficient: {-4 * narrow:.2f}")


def check_finite_pointer():
    # Filtered excitation and no-excitation amplitudes, with destructive interference.
    excited_amplitude, ground_amplitude = 0.2, -0.6
    a, b = excited_amplitude**2, ground_amplitude**2
    c = excited_amplitude * ground_amplitude
    sigma, shift = 0.8, 0.7
    overlap = exp(-shift**2 / (8 * sigma**2))
    coordinate = np.linspace(-12, 12, 24001)
    spacing = coordinate[1] - coordinate[0]

    def wavefunction(center):
        return (2 * np.pi * sigma**2) ** -0.25 * np.exp(
            -(coordinate - center) ** 2 / (4 * sigma**2)
        )

    ground = ground_amplitude * wavefunction(0)
    excited = excited_amplitude * wavefunction(shift)
    for coherence in (0.0, 0.3, 0.9, 1.0):
        interference = 2 * coherence * ground * excited
        plus = ground**2 + excited**2 + interference
        minus = ground**2 + excited**2 - interference
        p_zero, p_pi = sum(plus) * spacing, sum(minus) * spacing
        joint_moment = sum(coordinate * plus) * spacing / shift
        assert isclose(p_zero, a + b + 2 * coherence * overlap * c, abs_tol=1e-11)
        assert isclose(joint_moment, a + coherence * overlap * c, abs_tol=1e-11)
        assert isclose(p_pi - p_zero, 4 * (a - joint_moment), abs_tol=1e-11)
    print("Verified the finite-pointer phase-pulse identity at four coherence strengths")


def check_sharp_bound():
    for coherence in (0.1, 0.25, 0.5, 0.9, 0.99):
        # The extrema of the response occur for opposed real path amplitudes.
        minimum = (1 - 1 / sqrt(1 - coherence**2)) / 2
        magnitude = -minimum
        ground = 1.0
        excited = sqrt(magnitude / (1 + magnitude))
        p_zero = excited**2 + ground**2 - 2 * coherence * excited * ground
        assert isclose(
            (excited**2 - coherence * excited * ground) / p_zero,
            minimum,
            abs_tol=1e-13,
        )
        assert isclose(sqrt(1 - (1 + 2 * magnitude) ** -2), coherence, abs_tol=1e-13)
    print("Verified saturating cases for the single-time coherence bound")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manuscript_pdf", type=Path)
    args = parser.parse_args()
    read_fig3(args.manuscript_pdf)
    check_finite_pointer()
    check_sharp_bound()
