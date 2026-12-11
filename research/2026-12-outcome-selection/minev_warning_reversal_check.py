"""Extract reported markers from the Yale-hosted Minev et al. Nature PDF.

Run with Python 3, PyMuPDF, and NumPy. Pass the PDF as the only argument.
"""

import argparse
import hashlib
from pathlib import Path

import fitz
import numpy as np


PDF_SHA256 = "6e7001629533fe76179e09d7b49cb980aecd2fd0599017fc6e9268e51de70d1d"


def marker_centers(page, bounds, diameter, colors, count):
    markers = {label: [] for label in colors.values()}
    for drawing in page.get_drawings():
        box = drawing["rect"]
        if (
            drawing["fill"] is None
            or len(drawing["items"]) != 8
            or box not in bounds
            or abs(box.width - diameter) > 0.08
            or abs(box.height - diameter) > 0.08
        ):
            continue
        color = tuple(round(channel, 3) for channel in drawing["fill"])
        if color in colors:
            markers[colors[color]].append(((box.x0 + box.x1) / 2, (box.y0 + box.y1) / 2))
    for label, points in markers.items():
        if len(points) != count:
            raise ValueError(f"{label}: expected {count} markers, found {len(points)}")
    return {label: np.array(sorted(points)).T for label, points in markers.items()}


def maximum_diagonal_fraction(min_population, coherence):
    """Maximal weight of a diagonal density matrix in a normalized qubit."""
    if min_population >= coherence:
        return 1 - 2 * coherence
    return 1 - min_population - coherence**2 / min_population


def analyze_drive_off(page):
    # Fig. 3c, 0–12 us horizontally and +1 to -1 vertically.
    markers = marker_centers(
        page,
        fitz.Rect(342, 269, 540, 384),
        2.79,
        {(1.0, 0.667, 0.0): "X", (0.067, 0.478, 0.067): "Y", (1.0, 0.0, 0.0): "Z"},
        38,
    )
    x_axis, _ = markers["X"]
    time = 12 * (x_axis - 342.7976) / (538.8536 - 342.7976)
    bloch = {}
    for label, (x, y) in markers.items():
        np.testing.assert_allclose(x_axis, x, atol=0.002, rtol=0)
        bloch[label] = (326.2805 - y) / (379.9841 - 326.2805)
    midpoint = int(np.argmin(np.abs(bloch["Z"])))
    peak = int(np.argmax(np.hypot(bloch["X"], bloch["Y"])))
    # Compare the ideal diagonal no-click filter to the central odds slope.
    central = np.abs(bloch["Z"]) <= 0.5
    z_central = bloch["Z"][central]
    log_odds = 2 * np.arctanh(z_central)
    slope, offset = np.polyfit(time[central], log_odds, 1)
    error = np.sqrt(np.mean((log_odds - slope * time[central] - offset) ** 2))
    print(f"Fig. 3c drive off, {len(time)} plotted times")
    for label, position in (("nearest Z=0", midpoint), ("largest transverse coherence", peak)):
        x, y, z = (bloch[axis][position] for axis in "XYZ")
        visibility = np.hypot(x, y)
        diagonal = maximum_diagonal_fraction((1 - abs(z)) / 2, visibility / 2)
        print(f"  {label} at {time[position]:.3f} us")
        print(f"  X={x:.4f} Y={y:.4f} Z={z:.4f}, transverse coherence={visibility:.4f}")
        print(f"  maximum diagonal fraction at this point={diagonal:.4f}")
        if position == midpoint:
            hazard = -np.log1p(-diagonal)
            print(f"  ideal independent clock: integrated hazard <= {hazard:.4f}")
            print(f"  constant hazard <= {hazard / (time[position] - 2):.4f} per us")
    print(f"  central log-odds slope={slope:.4f} per us, RMS log-odds residual={error:.4f}")
    return visibility, diagonal, slope


def analyze_reversal(page):
    # Fig. 4b, ticks x=0, 2pi and y=0.2, 0.8. Keep 2pi as a repeated phase.
    markers = marker_centers(
        page,
        fitz.Rect(181, 64, 292, 155),
        2.63,
        {(0.409, 0.347, 0.650): "G", (0.873, 0.308, 0.603): "D", (0.0, 0.001, 0.001): "control G"},
        31,
    )
    coefficients = {}
    for label, (x, y) in markers.items():
        phase = 2 * np.pi * (x - 184.0294) / (290.5084 - 184.0294)
        population = 0.2 + 0.6 * (142.5440 - y) / (142.5440 - 76.9927)
        design = np.stack((np.ones_like(phase), np.cos(phase), np.sin(phase)), axis=1)
        fit = np.linalg.lstsq(design, population, rcond=None)[0]
        coefficients[label] = fit
        rms = np.sqrt(np.mean((design @ fit - population) ** 2))
        print(f"Fig. 4b {label:9s} offset={fit[0]:.4f}, phase amplitude={np.linalg.norm(fit[1:]):.4f}, RMS={rms:.4f}")
    difference = coefficients["G"] - coefficients["D"]
    population_sum = coefficients["G"] + coefficients["D"]
    amplitude = np.linalg.norm(difference[1:])
    print(f"  G-D difference amplitude={amplitude:.4f}, G+D amplitude={np.linalg.norm(population_sum[1:]):.4f}")
    return amplitude, np.linalg.norm(coefficients["control G"][1:])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    pdf = parser.parse_args().pdf.read_bytes()
    if hashlib.sha256(pdf).hexdigest() != PDF_SHA256:
        parser.error("the PDF differs from the Yale-hosted edition used to calibrate the axes")
    with fitz.open(stream=pdf, filetype="pdf") as document:
        visibility, diagonal, slope = analyze_drive_off(document[2])
        amplitude, control_amplitude = analyze_reversal(document[3])
    assert 0.61 < visibility < 0.63 and 0.37 < diagonal < 0.39
    assert 0.5 < slope < 1.5
    assert 0.59 < amplitude < 0.72 and control_amplitude < 0.01


if __name__ == "__main__":
    main()
