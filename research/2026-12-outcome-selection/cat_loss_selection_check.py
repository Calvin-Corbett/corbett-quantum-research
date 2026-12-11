"""Check photon-loss-conditioned phase selection and read published cat-qubit figures."""

import argparse
from hashlib import sha256
from pathlib import Path

import fitz
import numpy as np
from scipy.linalg import expm
from scipy.optimize import minimize_scalar

REGLADE_SHA256 = "982ef78028b364df136dce12419f609ed8e2b77ec4560ccff75182ef759f79cd"
HAZANOV_SHA256 = "21c8c9eadd951278e58d611cd1e5ce5d702829a8928a9aa8646a6f0755c9a1c6"
EVEN = np.array([1.0, 0.0])
SIGNS = np.array([1.0, -1.0])
IDENTITY = np.eye(2)
SWAP = np.array([[0.0, 1.0], [1.0, 0.0]])


def photon_jumps(n, loss_rate, selection):
    """State populations in the orthogonal even/odd cat basis."""
    loss = loss_rate * n * np.diag([np.tanh(n), 1 / np.tanh(n)])
    branch_update = (1 - selection) * SWAP + selection * np.ones((2, 2)) / 2
    return loss, branch_update @ loss


def count_resolved_parity(n, loss_rate, selection, efficiency, dark_rate, time, max_count):
    loss, jumps = photon_jumps(n, loss_rate, selection)
    unregistered = -loss + (1 - efficiency) * jumps - dark_rate * IDENTITY
    registered = efficiency * jumps + dark_rate * IDENTITY
    size = 2 * (max_count + 1)
    generator = np.zeros((size, size))
    for count in range(max_count + 1):
        current = slice(2 * count, 2 * count + 2)
        generator[current, current] = unregistered
        if count < max_count:
            following = slice(2 * count + 2, 2 * count + 4)
            generator[following, current] = registered
    initial = np.zeros(size)
    initial[:2] = EVEN
    result = (expm(time * generator) @ initial).reshape(-1, 2)
    probability = result.sum(axis=1)
    conditional = (result @ SIGNS) / probability
    return probability, conditional * (-1.0)**np.arange(max_count + 1)


def large_cat_corrected(n, loss_rate, selection, efficiency, dark_rate, time, counts):
    mean_rate = n * loss_rate
    genuine = efficiency * mean_rate / (efficiency * mean_rate + dark_rate)
    registered_factor = genuine * (1 - selection) - (1 - genuine)
    unregistered = np.exp(-(2 - selection) * (1 - efficiency) * mean_rate * time)
    return unregistered * registered_factor**counts


def check_loss_models():
    rng = np.random.default_rng(741)
    for _ in range(48):
        n = rng.uniform(0.3, 15)
        selection = rng.uniform(0, 1)
        loss_rate = rng.uniform(0.2, 2)
        time = rng.uniform(0.005, 2)
        loss, jumps = photon_jumps(n, loss_rate, selection)
        observed = SIGNS @ expm((jumps - loss) * time) @ EVEN
        equilibrium = 1 / np.cosh(2 * n)
        decay = (2 - selection) * loss_rate * n / np.tanh(2 * n)
        predicted = equilibrium + (1 - equilibrium) * np.exp(-decay * time)
        np.testing.assert_allclose(observed, predicted, atol=2e-14)

    counts = np.arange(6)
    for _ in range(36):
        selection = rng.uniform(0, 1)
        efficiency = rng.uniform(0.15, 0.95)
        dark_rate = rng.uniform(0, 2)
        time = rng.uniform(0.03, 0.5)
        _, corrected = count_resolved_parity(20, 0.5, selection, efficiency, dark_rate, time, 5)
        predicted = large_cat_corrected(20, 0.5, selection, efficiency, dark_rate, time, counts)
        np.testing.assert_allclose(corrected, predicted, atol=2e-14)

    print("48 exact finite-cat parity decays and 36 count-conditioned limits verified.")
    for n in (2.5, 11.3):
        print(f"n={n:.1f}: exact versus large-cat parity after zero, one, two clicks")
        for selection in (0, 0.25, 1):
            _, exact = count_resolved_parity(n, 1/n, selection, 0.5, 0.05, 1, 2)
            limit = large_cat_corrected(n, 1/n, selection, 0.5, 0.05, 1, np.arange(3))
            print(f"  p={selection:.2f}: {np.round(exact, 6)} versus {np.round(limit, 6)}")


def drawings_from_pdf(path, digest):
    if sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError(f"PDF revision differs for {path.name}")
    with fitz.open(path) as pdf:
        return pdf[4].get_drawings()


def midpoint(rect):
    return (rect.x0 + rect.x1) / 2, (rect.y0 + rect.y1) / 2


def report_reglade(path):
    drawing = drawings_from_pdf(path, REGLADE_SHA256)
    # Fig. 4(c) axes: these are PDF positions of the 5, 10 and 0.1, 0.2 ticks.
    xscale = 5 / (269.719 - 226.941)
    yscale = 0.1 / (268.731 - 235.586)
    points = []
    for shape in drawing:
        rect = shape["rect"]
        if (194 < rect.x0 < 280 and 204 < rect.y0 < 295 and
                len(shape["items"]) == 8 and shape["type"] == "s" and
                np.allclose(shape["color"], (0.1216, 0.4667, 0.7059), atol=0.001)):
            x, y = midpoint(rect)
            points.append((5 + (x - 226.941) * xscale, 0.1 + (268.731 - y) * yscale))
    assert len(points) == 15
    n, rate_mhz = np.asarray(points).T
    slope = np.dot(n, rate_mhz) / np.dot(n, n)

    def line_slope(shape):
        path = shape["items"]
        assert len(path) == 14 and all(item[0] == "l" for item in path)
        start, end = path[0][1], path[-1][2]
        return (start.y - end.y) * yscale / ((end.x - start.x) * xscale)

    dashed, solid = [line_slope(drawing[i]) for i in (102, 103)]
    np.testing.assert_allclose(slope, solid, rtol=1e-4)
    print(f"Reglade et al., Fig. 4(c): {len(n)} parity-rate markers")
    print(f"  Through-origin slope {slope:.6f}; plotted solid {solid:.6f}; "
          f"dashed {dashed:.6f} MHz per photon")
    print(f"  Slope ratio {slope/dashed:.5f}; equivalent lifetimes "
          f"{1/(np.pi*slope):.3f} (parity) and {1/(np.pi*dashed):.3f} us (reference)")


def report_hazanov(path):
    drawing = drawings_from_pdf(path, HAZANOV_SHA256)
    # Fig. 4(b) axes and vector points. Error bars are one standard error
    # on lifetime and the authors' Kerr-calibration uncertainty on n.
    xscale = 5 / (410.108 - 380.425)
    yscale = 0.1 / (261.914 - 243.150)
    centers = np.array([midpoint(drawing[i]["rect"]) for i in range(137, 146)])
    n = 10 + (centers[:, 0] - 380.425) * xscale
    life_us = (261.914 - centers[:, 1]) * yscale
    sigma_n = np.array([drawing[i]["rect"].width for i in range(119, 128)]) * xscale / 2
    sigma_life = np.array([drawing[i]["rect"].height for i in range(128, 137)]) * yscale / 2
    np.testing.assert_allclose(n[[0, -1]], [7.4, 24.2], atol=2e-3)
    assert np.all(sigma_life > 0)

    def diagnostic(scale, selected):
        mean = scale / n[selected]
        variance = sigma_life[selected]**2 + (scale * sigma_n[selected] / n[selected]**2)**2
        return np.sum((life_us[selected] - mean)**2 / variance)

    print("Hazanov et al., Fig. 4(b): n, parity lifetime (ns) and inferred n times lifetime (us)")
    for photons, life in zip(n, life_us):
        print(f"  {photons:.1f}, {1000*life:.2f}, {photons*life:.3f}")
    for mask in (n > 0, n >= 13, n >= 19):
        fit = minimize_scalar(lambda scale: diagnostic(scale, mask), bounds=(1, 12), method="bounded")
        print(f"  {mask.sum()} markers: T1/(2-p) = {fit.x:.3f} us, "
              f"weighted squared residual {fit.fun:.2f}; at 4.1 or 8.2 us "
              f"{diagnostic(4.1, mask):.2f} or {diagnostic(8.2, mask):.2f}")


def report_design_point():
    exposure, efficiency, dark = 1.0, 0.65, 0.05
    mean_counts = efficiency * exposure + dark
    print(f"Design: total true loss {exposure:.2f}, mean registered counts {mean_counts:.2f}")
    for selection in (0, 0.25, 1):
        contrast = large_cat_corrected(8, 1/8, selection, efficiency, dark, 1, np.arange(3))
        print(f"  p={selection:.2f}, corrected count classes [0,1,2]: {np.round(contrast, 6)}")
    for selection in np.linspace(0, 1, 11):
        mean_counts = 0.5
        weights = np.array([np.exp(-mean_counts)])
        for m in range(1, 20):
            weights = np.r_[weights, weights[-1] * mean_counts / m]
        means = large_cat_corrected(8, 1/8, selection, 0.5, 0, 1, np.arange(len(weights)))
        np.testing.assert_allclose(np.dot(weights, means), np.exp(-1), atol=2e-14)
    print("Verified the count-averaged blind spot at 50% collection.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reglade_pdf", type=Path, help="arXiv 2307.06617 PDF")
    parser.add_argument("hazanov_pdf", type=Path, help="arXiv 2611.04868 PDF")
    args = parser.parse_args()
    check_loss_models()
    report_reglade(args.reglade_pdf)
    report_hazanov(args.hazanov_pdf)
    report_design_point()


if __name__ == "__main__":
    main()
