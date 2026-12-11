"""Re-extract Margalit et al. Fig. 6A and verify a local separation-hazard bound."""

import argparse
from pathlib import Path

import fitz
import numpy as np
from scipy.integrate import quad


def marker_centers(page, color, region, expected):
    boxes = []
    for drawing in page.get_drawings():
        stroke = drawing["color"]
        items = drawing["items"]
        rect = drawing["rect"]
        if (
            drawing["type"] == "s"
            and stroke is not None
            and np.allclose(stroke, color, atol=0.006)
            and len(items) == 4 * expected
            and all(item[0] == "c" for item in items)
            and region.contains(rect)
        ):
            boxes.append(items)
    if len(boxes) != 1:
        raise ValueError(f"Expected one path of {expected} markers, got {len(boxes)}")
    centers = []
    for start in range(0, len(boxes[0]), 4):
        right, top, left, bottom = (curve[1] for curve in boxes[0][start:start + 4])
        centers.append(((right.x + left.x) / 2, (top.y + bottom.y) / 2))
    return np.array(centers)


def cap_centers(page, color, region):
    caps = []
    for drawing in page.get_drawings():
        stroke = drawing["color"]
        rect = drawing["rect"]
        if (
            drawing["type"] == "fs"
            and stroke is not None
            and np.allclose(stroke, color, atol=0.006)
            and region.contains(rect)
            and 3.55 < rect.width < 3.75
            and rect.height < 0.001
        ):
            caps.append(((rect.x0 + rect.x1) / 2, rect.y0))
    return np.array(caps)


def fringe(phase, populations, weights=None):
    rad = np.deg2rad(phase)
    regressors = np.column_stack((np.ones(len(rad)), np.cos(rad), np.sin(rad)))
    if weights is None:
        weights = np.ones(len(rad))
    intercept, cosine, sine = np.linalg.lstsq(
        regressors * weights[:, None], populations * weights, rcond=None
    )[0]
    residuals = populations - regressors @ [intercept, cosine, sine]
    return 2 * np.hypot(cosine, sine), np.sqrt(np.mean(residuals**2))


def minimum_exposure(separation, threshold, acceleration):
    return 2 * np.sqrt(2 * max(0.0, separation - threshold) / acceleration)


def minimum_hazard(separation, acceleration, rate):
    # z = D(1-u^2) removes the integrable turning-point singularity.
    exposure = minimum_exposure(separation, 0.0, acceleration)
    return exposure * quad(lambda u: rate(separation * (1 - u**2)), 0, 1)[0]


def verify_hazard():
    generator = np.random.default_rng(831)
    for _ in range(64):
        maximum = generator.uniform(0.2, 2.0) * 1e-6
        acceleration = generator.uniform(300, 3000)
        acceleration_fraction = generator.uniform(0.12, 1.0)
        turn = np.sqrt(2 * maximum / (acceleration * acceleration_fraction))
        threshold = generator.uniform(0.0, maximum)
        measured = 2 * np.sqrt(2 * (maximum - threshold) /
                               (acceleration * acceleration_fraction))
        assert measured >= minimum_exposure(maximum, threshold, acceleration)
        for exponent in (1, 2, 4):
            def rate(z):
                return (z / maximum)**exponent

            actual = 2 * turn * quad(lambda u: rate(maximum * (1 - u**2)), 0, 1)[0]
            predicted = minimum_hazard(maximum, acceleration, rate)
            assert np.isclose(predicted / actual, np.sqrt(acceleration_fraction))
            rest_to_rest_turn = np.sqrt(maximum / acceleration)
            segment = quad(lambda u: rate(maximum * u**2 / 2), 0, 1)[0]
            segment += quad(lambda u: rate(maximum * (1 - u**2 / 2)), 0, 1)[0]
            rest_to_rest = 2 * rest_to_rest_turn * segment
            assert rest_to_rest >= predicted
    print("Verified 64 exposure bounds and 192 integrated bounds on parabolic and rest-to-rest paths")


def analyze(pdf):
    with fitz.open(pdf) as document:
        page = next(page for page in document if "Fig. 6. Analysis of accuracy." in page.get_text())
        green = marker_centers(page, (0, 0.651, 0), fitz.Rect(325, 57, 553, 180), 7)
        inset = fitz.Rect(330, 126, 450, 173)
        blue = marker_centers(page, (0, 0.447, 0.741), inset, 10)
        caps = cap_centers(page, (0, 0.447, 0.741), inset)
    # Axis calibrations are taken from the labeled ticks in the same PDF.
    green = green[np.argsort(green[:, 0])]
    separation = (green[:, 0] - 325.428) / 113.086
    normalized = (174.25 - green[:, 1]) / 106.98
    inset_distance = separation[np.argmin(abs(separation - 1.31))]
    blue = blue[np.argsort(blue[:, 0])]
    phase = (blue[:, 0] - blue[0, 0]) / 0.315667
    populations = 0.30 + (166.915 - blue[:, 1]) / 89.444
    widths = []
    for x, y in blue:
        ends = caps[abs(caps[:, 0] - x) < 0.001, 1]
        if len(ends) != 2 or not np.isclose(ends.mean(), y, atol=0.002):
            raise ValueError("Could not match the two caps of a phase-scan error bar")
        widths.append(np.ptp(ends) / (2 * 89.444))
    contrast, rms = fringe(phase, populations)
    weighted, _ = fringe(phase, populations, 1 / np.array(widths))
    print("Digitized Fig. 6A, max separation in micrometers and normalized contrast")
    for d, c in zip(separation, normalized):
        print(f"{d:.4f} {c:.4f}")
    print(f"Ten fixed-geometry phase points at {inset_distance:.4f} um: "
          f"C={contrast:.4f}, weighted C={weighted:.4f}, population RMS={rms:.4f}")
    for threshold in (0.5, 0.75, 1.0, 1.2):
        exposure = minimum_exposure(inset_distance * 1e-6, threshold * 1e-6, 2641)
        print(f"Above {threshold:.2f} um for >= {exposure * 1e6:.2f} us, "
              f"rate <= {-np.log(contrast) / exposure:.0f} /s at the central contrast")
    kick, drift, threshold = 5.4e-6, 450e-6, 0.5e-6
    print("Nominal symmetric Fig. 5 trajectory, robustness to the reported acceleration uncertainty")
    for acceleration in (306, 367, 428):
        speed = acceleration * kick
        separation = speed * (drift + kick)
        assert speed * kick / 2 < threshold < separation - speed * kick / 2
        exposure = 2 * ((separation - speed * kick / 2 - threshold) / speed + kick)
        print(f"a={acceleration}, D={separation * 1e6:.3f} um, exposure={exposure * 1e6:.1f} us, "
              f"central rate <= {-np.log(0.48) / exposure:.0f} /s")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path, nargs="?", help="Publisher PDF with readable vector paths")
    args = parser.parse_args()
    verify_hazard()
    if args.pdf:
        analyze(args.pdf)


if __name__ == "__main__":
    main()
