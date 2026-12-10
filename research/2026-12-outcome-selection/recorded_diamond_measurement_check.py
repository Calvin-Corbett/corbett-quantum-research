"""Extract published diamond-spin feedback data and bound sharp preselection."""

import argparse
import hashlib
from math import pi, sin
from pathlib import Path

import fitz


PUBLISHER_PDF = "https://qutech.nl/wp-content/uploads/2017/03/Manipulating-a-qubit-through-the-backaction-of-sequential-partial-measurements-and-real-time-feedback.pdf"
PDF_SHA256 = "882a9bd20a5009ddd02252fd1990014b89143102ddb09af3ebba5cd0fec12723"
X_ORIGIN = 417.729
X_PER_MICROSECOND = 1.05578
DIAGONAL_CEILING = (1 + sin(pi / 9)) / 2

# Bounds in PDF points identify the center of each plotted error bar, not the legend.
SERIES = {
    (0.0904, 0.3963, 0.2002): ("fidelity", 390, 422, 440.959, 406.647, 0.5, 0.75),
    (0.8655, 0.1164, 0.2432): ("success", 489, 531, 534.242, 500.047, 0, 0.5),
    (0.3048, 0.4119, 0.6961): ("bright", 489, 531, 534.242, 500.047, 0, 0.5),
}


def extract_points(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != PDF_SHA256:
        raise ValueError(f"Expected the QuTech PDF from {PUBLISHER_PDF}")
    result = {}
    with fitz.open(path) as document:
        for drawing in document[3].get_drawings():
            rect = drawing["rect"]
            color = tuple(round(value, 4) for value in (drawing["fill"] or ()))
            if color not in SERIES or len(drawing["items"]) != 9:
                continue
            name, top, bottom, y0, y1, value0, value1 = SERIES[color]
            x = (rect.x0 + rect.x1) / 2
            y = (rect.y0 + rect.y1) / 2
            if not (421 < x < 524 and top < y < bottom and 0.4 < rect.width < 0.55):
                continue
            time = round((x - X_ORIGIN) / X_PER_MICROSECOND)
            slope = (value1 - value0) / (y0 - y1)
            point = (value0 + slope * (y0 - y), slope * rect.height / 2)
            if name in result.setdefault(time, {}):
                raise ValueError(f"Duplicate {name} at {time} microseconds")
            result[time][name] = point
    return result


def minimum_bright_fidelity(fidelity, success, bright):
    return max(0, 1 - success * (1 - fidelity) / bright)


def maximum_sharp_fraction(fidelity, ceiling):
    return min(1, (1 - fidelity) / (1 - ceiling))


def check_inequalities():
    cases = 0
    ceiling = DIAGONAL_CEILING
    for success in (0.2, 0.5, 1):
        for bright_share in (0.1, 0.4, 0.8, 1):
            for bright_fidelity in (0, ceiling, 0.81, 1):
                for extra_fidelity in (0, ceiling, 1):
                    bright = bright_share * success
                    conditional = bright_share * bright_fidelity + (1 - bright_share) * extra_fidelity
                    assert minimum_bright_fidelity(conditional, success, bright) <= bright_fidelity + 1e-12
                    cases += 1
        for early in (0, 0.2, 0.5, 0.75, 1):
            fidelity = early * ceiling + 1 - early
            assert abs(maximum_sharp_fraction(fidelity, ceiling) - early) < 1e-12
            assert abs(success * (1 - maximum_sharp_fraction(fidelity, ceiling)) - success * (1 - early)) < 1e-12
            cases += 1
    return cases


def check_figure(points):
    expected_times = (4, 6, 8, 10, 15, 25, 35, 50, 75, 100)
    assert tuple(sorted(points)) == expected_times
    for time in expected_times:
        point = points[time]
        assert set(point) == {"fidelity", "success", "bright"}
        f, df = point["fidelity"]
        s, ds = point["success"]
        b, db = point["bright"]
        assert 0 < b <= s <= 1 and 0 < f <= 1
        assert min(df, ds, db) > 0
        print(
            f"{time:3d} us  F={f:.5f}  S={s:.5f}  B={b:.5f}  "
            f"sharp<={maximum_sharp_fraction(f, DIAGONAL_CEILING):.5f}  "
            f"bright F>={minimum_bright_fidelity(f, s, b):.5f}"
        )
    observed = points[8]
    f, df = observed["fidelity"]
    s, ds = observed["success"]
    b, db = observed["bright"]
    assert 0.8200 < f < 0.8203
    assert 0.790 < f - df < 0.792
    fraction = maximum_sharp_fraction(f, DIAGONAL_CEILING)
    assert 0.546 < fraction < 0.548
    assert 0.145 < s * (1 - fraction) < 0.147
    assert 0.710 < minimum_bright_fidelity(f, s, b) < 0.712
    sensitivity = minimum_bright_fidelity(f - df, s + ds, b - db)
    assert 0.63 < sensitivity < 0.65 and sensitivity < DIAGONAL_CEILING
    print(f"8 us bright-branch sensitivity within displayed bars: F >= {sensitivity:.5f}.")
    return len(expected_times) + 6


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path, help=f"Blok et al. PDF from {PUBLISHER_PDF}")
    args = parser.parse_args()
    cases = check_figure(extract_points(args.pdf)) + check_inequalities()
    print(f"{cases} cases passed (published vector data and coherence bounds).")


if __name__ == "__main__":
    main()
