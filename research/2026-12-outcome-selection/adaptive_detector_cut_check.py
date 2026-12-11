"""Digitize Izumi et al. Fig. 3(a) and check two midpoint-cut bounds.

Run with NumPy, SciPy and PyMuPDF against https://arxiv.org/pdf/1910.03852.
"""

import argparse
from hashlib import sha256
from math import sqrt
from pathlib import Path

import fitz
import numpy as np
from scipy.optimize import brentq, minimize_scalar


PDF_SHA256 = "40d624560895f3bd5dac40942118cecc172f5fe1fdadd259cc78c752f2ae62ac"


def read_split_scan(path):
    if sha256(path.read_bytes()).hexdigest() != PDF_SHA256:
        raise ValueError("Use the indicated arXiv v2 PDF")
    with fitz.open(path) as document:
        paths = document[3].get_drawings()
    red = (0.768627, 0.305882, 0.321569)
    markers, bars = [], []
    for draw in paths:
        box = draw["rect"]
        if not (100 < box.x0 < 290 and 54 < box.y0 < 160):
            continue
        fill, stroke = draw["fill"], draw["color"]
        if fill is not None and np.allclose(fill, red, atol=1e-5) and 5.0 < box.width < 5.3 and 5.0 < box.height < 5.3:
            markers.append(((box.x0+box.x1)/2, (box.y0+box.y1)/2))
        if stroke is not None and np.allclose(stroke, red, atol=1e-5) and box.width < 1e-4 and box.height > 5:
            bars.append((box.x0, box.y0, box.y1))
    markers, bars = map(sorted, (markers, bars))
    assert len(markers) == len(bars) == 7
    x = (np.array([p[0] for p in markers]) - 107.178894) / (284.055267 - 107.178894)
    grid = np.array([0, 0.1, 0.3, 0.5, 0.7, 0.9, 1])
    np.testing.assert_allclose(x, grid, atol=1e-4, rtol=0)
    result = []
    for split, (position, center), (bx, upper, lower) in zip(grid, markers, bars):
        assert abs(position-bx) < 1e-3 and abs(center-(upper+lower)/2) < 0.05
        error = 0.04 + (168.351-center)*0.01/(168.351-143.161)
        bar = (lower-upper)*0.005/(168.351-143.161)
        result.append((split, error, bar))
    return result


def independent_cap(bias, split):
    if bias <= sqrt(split):
        return 1
    return 1 - sqrt((bias**2-split)/(1-split))


def grouped_bias(split, cut_vacuum, cut_photon):
    cut = sqrt(split * cut_vacuum * cut_photon)
    keep = sqrt((1-cut_vacuum) * (split*(1-cut_photon) + (1-split)*(1-cut_vacuum)))
    return cut + keep


def max_bias(fraction, split):
    vacuum_weight = 1 - split/2
    photon_weight = split/2
    low = max(0, (fraction-photon_weight)/vacuum_weight)
    high = min(1, fraction/vacuum_weight)

    def score(cut_vacuum):
        cut_photon = np.clip((fraction-vacuum_weight*cut_vacuum)/photon_weight, 0, 1)
        return grouped_bias(split, cut_vacuum, cut_photon)

    if high-low < 1e-14:
        return score(low)
    search = minimize_scalar(lambda value: -score(value), bounds=(low, high), method="bounded",
                             options={"xatol": 1e-12})
    return max(score(low), score(high), score(search.x))


def history_cap(bias, split):
    if bias <= sqrt(split):
        return 1
    if split == 0:
        return 1-bias
    return brentq(lambda fraction: max_bias(fraction, split)-bias, 0, 1, xtol=1e-11)


def check_attainment():
    rng = np.random.default_rng(20261212)
    for _ in range(500):
        split, cut_vacuum, cut_photon, fraction = rng.uniform(0, 1, 4)
        phases = (1, -1)
        states = [np.array([1, sign*sqrt(1-split), sign*sqrt(split), 0])/sqrt(2) for sign in phases]

        def observed(footprints):
            outcomes = []
            effects = []
            for a, b, tag in footprints:
                for mark in phases:
                    row = np.array([sqrt(a), mark*sqrt(b)])/sqrt(2)
                    effects.append(np.outer(row, row))
                    reduced = [np.outer(row @ state.reshape(2, 2), row @ state.reshape(2, 2)) for state in states]
                    for rho in reduced:
                        rho[0, 1] *= 1-tag
                        rho[1, 0] *= 1-tag
                    outcomes.append(sum(abs(np.linalg.eigvalsh(reduced[0]-reduced[1]))))
            np.testing.assert_allclose(sum(effects), np.eye(2), atol=1e-14)
            return sum(outcomes)/2

        np.testing.assert_allclose(observed([(1, 1, fraction)]), sqrt(split+(1-split)*(1-fraction)**2), atol=1e-14)
        grouped = observed([(cut_vacuum, cut_photon, 1), (1-cut_vacuum, 1-cut_photon, 0)])
        np.testing.assert_allclose(grouped, grouped_bias(split, cut_vacuum, cut_photon), atol=1e-14)
        weighted = (1-split/2)*cut_vacuum + (split/2)*cut_photon
        assert grouped <= max_bias(weighted, split) + 1e-10


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paper", type=Path)
    page = parser.parse_args().paper
    for split, error, error_bar in read_split_scan(page):
        bias = 1-2*error
        print(f"Fig. 3(a) split={split:.1f}: error {error:.6f}, plotted bar {error_bar:.6f}; "
              f"independent cut <= {independent_cap(bias, split):.6f}, history cut <= {history_cap(bias, split):.6f}")
        if split == 0.3:
            conservative = 1-2*(error+error_bar)
            print(f"  Error increased by one plotted bar: {independent_cap(conservative, split):.6f}, "
                  f"{history_cap(conservative, split):.6f}")
    check_attainment()
    print("500 seeded effects and post-cut trace-norm checks passed.")


if __name__ == "__main__":
    main()
