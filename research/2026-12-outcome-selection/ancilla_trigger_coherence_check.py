"""Digitize Goldblatt et al.'s vector plots and bound an ancilla trigger.

Requires PyMuPDF, NumPy and SciPy. Uses arXiv:2403.02081v3, Figs. 2–4.
Measurements are read from plotted vector markers, not underlying shot files.
"""

import argparse
import hashlib
from pathlib import Path

import fitz
import numpy as np
from scipy.optimize import least_squares


PDF_SHA256 = "844027de5d217bdd2dc2128f875e3f2af0be51b433e72d9e52d2c7dd93adcd05"


def marker_centers(drawings, color, item_count, bounds, min_width=0.):
    """Read filled vector symbols inside the calibrated plot rectangle."""
    x_min, y_min, x_max, y_max = bounds
    points = []
    for drawing in drawings:
        if drawing["type"] != "fs" or len(drawing["items"]) != item_count:
            continue
        if drawing["fill"] is None or not np.allclose(drawing["fill"], color, atol=1e-6):
            continue
        box = drawing["rect"]
        x, y = (box.x0 + box.x1) / 2, (box.y0 + box.y1) / 2
        if x_min < x < x_max and y_min < y < y_max and box.width >= min_width:
            points.append((x, y))
    return np.array(sorted(points)).T


def one_flag(panel):
    x, y = marker_centers(panel, (.290196,) * 3, 10, (88, 243, 255, 327))
    assert len(x) == 31
    t_us = (x - 88.74746) / ((227.20554 - 88.74746) / 20)
    normalized = (326.53094 - y) / (326.53094 - 245.49057)
    print(f"Fig. 2(b): one-flag coherence relative to no flags at {t_us[0]:.3f} us: {normalized[0]:.4f}")
    print(f"  Measured revival at {t_us[-3]:.3f} us: {normalized[-3]:.4f}")
    assert .85 < normalized[0] < .88 and .14 < normalized[-3] < .18


def oscillatory_fit(t_ms, probability):
    """Fit an exponential sinusoid with free baseline and quadratures."""
    frequencies = np.linspace(.2, 5, 500)
    centered = probability - probability.mean()
    spectrum = abs(np.exp(-2j * np.pi * np.outer(frequencies, t_ms)) @ centered)
    initial_frequency = frequencies[spectrum.argmax()]

    def residual(params):
        baseline, a, b, frequency, lifetime = params
        phase = 2 * np.pi * frequency * t_ms
        fringe = np.exp(-t_ms / lifetime) * (a * np.cos(phase) + b * np.sin(phase))
        return baseline + fringe - probability

    fit = least_squares(residual, [.5, .35, 0., initial_frequency, 2.7],
                        bounds=([.2, -.7, -.7, .1, .2], [.8, .7, .7, 7, 30]))
    _, a, b, _, lifetime = fit.x
    assert fit.success
    return 2 * np.hypot(a, b), lifetime


def ensemble_with_flags(panel):
    x_scale = (212.14162 - 100.38800) / 5
    x_zero = 100.38800 - x_scale
    series = {
        "off": ((.556863, .478431, .709804), 136.09073, 186.68303),
        "feedback": ((.333333, .682353, .584314), 199.75642, 250.34962),
        "no flags": ((.972549, .615686, .141176), 265.68951, 314.01532),
        "survival": ((.058824, .039216, .039216), 265.68951, 314.01532),
    }
    fits = {}
    for name, (color, y_one, y_zero) in series.items():
        x, y = marker_centers(panel, color, 8, (76, y_one - 3, 218, y_zero + 3))
        assert len(x) == 101
        t_ms = (x - x_zero) / x_scale
        probability = (y_zero - y) / (y_zero - y_one)
        if name == "survival":
            fit = least_squares(lambda p: p[0] * np.exp(-t_ms[1:] / p[1]) - probability[1:], [1., 4.])
            fits[name] = fit.x
        else:
            fits[name] = oscillatory_fit(t_ms, probability)
        print(f"Fig. 3 {name}: amplitude {fits[name][0]:.5f}; decay time {fits[name][1]:.5f} ms")

    t_ms = .5
    values = {name: amplitude * np.exp(-t_ms / lifetime) for name, (amplitude, lifetime) in fits.items()}
    surviving = values["survival"]
    phase_lower = (values["feedback"] - surviving * values["no flags"]) / (1 - surviving)
    print(f"  At {t_ms} ms, lower coherence in flagged shots: {phase_lower:.4f}")
    assert .47 < phase_lower < .52


def heating_slopes(panel):
    x_scale = (507.33923 - 388.77255) / 1.5
    x_zero = 388.77255 - .5 * x_scale
    y_zero = 419.22156
    y_scale = (y_zero - 318.17270) / 2
    series = []
    for item_count, min_width in ((4, 3.), (8, 0.)):
        x, y = marker_centers(panel, (.882353, .329412, 0.), item_count, (353, 308, 507, 425), min_width)
        assert len(x) == 10
        series.append(np.array([(x - x_zero) / x_scale, (y_zero - y) / y_scale]))
    assert np.allclose(series[0][0], series[1][0], atol=1e-5)
    slopes = [np.polyfit(*points, 1)[0] for points in series]
    ratio = slopes[1] / slopes[0]
    by_omission = []
    for index in range(series[0].shape[1]):
        partial = [np.polyfit(*np.delete(points, index, axis=1), 1)[0] for points in series]
        by_omission.append(partial[1] / partial[0])
    print(f"Fig. 4(a) heating slopes: {slopes[0]:.5f} without feedback, {slopes[1]:.5f} with feedback")
    print(f"  Ratio {ratio:.5f}; omitting a paired point gives {min(by_omission):.5f} to {max(by_omission):.5f}")
    print(f"  Model-scoped sharp-event ceiling: {ratio:.5f}; phase-agnostic 2x ceiling {2 * ratio:.5f}")
    assert .13 < ratio < .14


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("pdf", type=Path)
    args = cli.parse_args()
    with args.pdf.open("rb") as file:
        if hashlib.file_digest(file, "sha256").hexdigest() != PDF_SHA256:
            cli.error("Use the original, pinned arXiv:2403.02081v3 PDF.")
    with fitz.open(args.pdf) as doc:
        one_flag(doc[2].get_drawings())
        panel = doc[3].get_drawings()
        ensemble_with_flags(panel)
        heating_slopes(panel)


if __name__ == "__main__":
    main()
