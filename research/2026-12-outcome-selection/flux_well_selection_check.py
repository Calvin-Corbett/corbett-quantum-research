"""Check the measured uphill-rate and tunneling-line bounds on flux-well clicks."""

import argparse
from hashlib import sha256
from pathlib import Path

import numpy as np
from numpy.testing import assert_allclose
from scipy.optimize import brentq


PDF_HASH = "76914615e64d79e1db92bf4497f2e98078c0cc489b2e4efa5e48b1115fee44ec"
FLUX_QUANTUM = 2.067833848e-15
HBAR = 1.054571817e-34


def markers(page, box, color, diameter):
    import fitz

    axes = fitz.Rect(*box)
    points = []
    for drawing in page.get_drawings():
        rect = drawing["rect"]
        if (
            drawing["type"] == "fs"
            and drawing["fill"] == color
            and len(drawing["items"]) == 8
            and abs(rect.width - diameter) < 0.15
            and axes.contains(rect)
        ):
            points.append(((rect.x0 + rect.x1) / 2, (rect.y0 + rect.y1) / 2))
    return np.array(sorted(points))


def swap_data(page):
    # Each scale follows the visible integer-GHz and rate/population tick marks.
    lifetime = markers(page, (81.404, 55.082, 195.556, 133.238), (0, 0, 0), 1.55)
    population = markers(page, (81.356, 140.543, 195.602, 218.763), (0, 0, 0), 1.55)
    # The inset in the second panel also contains smaller circles.
    assert len(lifetime) == len(population) == 287
    lifetime[:, 0] = (lifetime[:, 0] - 81.404) / ((185.239 - 81.404) / 6)
    lifetime[:, 1] = (133.238 - lifetime[:, 1]) * 2 / (133.238 - 55.082)
    population[:, 0] = (population[:, 0] - 81.356) / ((185.273 - 81.356) / 6)
    population[:, 1] = (218.763 - population[:, 1]) * 0.4 / (218.763 - 140.543)
    return lifetime, population


def tunneling_profile(page, color):
    points = markers(page, (355.20, 523.50, 527.60, 655.10), color, 2.30)
    points = points[np.abs(points[:, 0] - 493.43) > 0.03]  # Exclude the legend marker.
    assert len(points) == 71
    points[:, 0] = (points[:, 0] - 441.5325) * 800 / ((527.185 - 355.880) / 2)
    points[:, 1] = (655.044 - points[:, 1]) * 3 / (655.044 - 523.526)
    return points.T


def lorentzian_factor(rho, distance, offset):
    # Lower bound on mean wing rate / center rate for a broadened positive line.
    return rho**2 / (rho**2 + distance**2) * np.exp(-offset / rho)


def wing_bound(x, y, allowance=0.0):
    candidates = []
    for center in np.flatnonzero(y >= 0.8 * max(y)):
        peak = y[center] - allowance
        if peak <= 0:
            continue
        offsets = np.arange(1, min(center + 1, len(x) - center))
        for offset in offsets:
            low, high = center - offset, center + offset
            ratio = ((y[low] + y[high]) / 2 + allowance) / peak
            if not 0 < ratio < 1:
                continue
            distance = (x[high] - x[low]) / 2
            if distance < 100:
                continue
            midpoint_error = abs(x[center] - (x[high] + x[low]) / 2)
            width = brentq(
                lambda rho: lorentzian_factor(rho, distance, midpoint_error) - ratio,
                1e-9,
                1e7,
            )
            candidates.append((width, center, offset))
    return min(candidates)


def verify_kernel_bound():
    rng = np.random.default_rng(387)
    for _ in range(256):
        width = rng.uniform(0.1, 10)
        distance = rng.uniform(0.1, 30)
        midpoint = rng.uniform(-5, 5)
        offset = rng.uniform(-2, 2)
        lines = rng.uniform(-20, 20, 12)
        weights = rng.uniform(0, 1, len(lines))

        def broadened(x):
            return np.sum(weights / ((x - lines)**2 + width**2))

        ratio = (broadened(midpoint - distance) + broadened(midpoint + distance)) / (
            2 * broadened(midpoint + offset)
        )
        assert ratio >= lorentzian_factor(width, distance, abs(offset)) - 1e-14
        delta_ratio = width**2 / (width**2 + distance**2)
        assert_allclose(
            (1 / (distance**2 + width**2)) / (1 / width**2), delta_ratio, atol=1e-14
        )


def verify_projection_rate():
    pauli_x = np.array([[0, 1], [1, 0]])
    pauli_z = np.diag([1, -1])
    ground = np.diag([1, 0])
    excited = np.diag([0, 1])
    click_rate = 0.27
    for theta in np.linspace(-np.pi, np.pi, 41):
        pointer = np.sin(theta) * pauli_x + np.cos(theta) * pauli_z
        for initial, final in ((ground, excited), (excited, ground)):
            derivative = click_rate / 2 * (pointer @ initial @ pointer - initial)
            measured = np.trace(final @ derivative)
            assert_allclose(measured, click_rate / 2 * np.sin(theta)**2, atol=1e-14)


def main():
    import fitz

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("quintana_pdf", type=Path)
    path = parser.parse_args().quintana_pdf
    assert sha256(path.read_bytes()).hexdigest() == PDF_HASH
    verify_kernel_bound()
    verify_projection_rate()
    with fitz.open(path) as pdf:
        times, populations = swap_data(pdf[2])
        print("Fig. 2a,b extracted 287 lifetime and 287 population markers")
        for freq in (1.0, 2.0, 3.0, 4.0, 5.0, 6.0):
            measured_freq, lifetime = times[np.argmin(abs(times[:, 0] - freq))]
            population_freq, population = populations[
                np.argmin(abs(populations[:, 0] - measured_freq))
            ]
            assert abs(measured_freq - population_freq) < 0.001
            upper_per_us = 2 * population / lifetime
            sensitivity = 2 * (population + 0.01) / (lifetime - 0.10)
            print(
                f"{freq:.0f} GHz  T1={lifetime:.6f} us  population={population:.6f}  "
                f"rate upper={upper_per_us * 1e6:.2f}/s  "
                f"shifted upper={sensitivity * 1e6:.2f}/s"
            )
            if freq == 5.0:
                assert_allclose(upper_per_us * 1e6, 24897.19, rtol=1e-6)
                print(
                    f"  P(click in 1 us) <= {-np.expm1(-upper_per_us):.5f}, "
                    f"95% deadline >= {-np.log(0.05) / upper_per_us:.2f} us"
                )
        for name, color in (("L to R", (0, 0, 1)), ("R to L", (1, 0, 0))):
            x, y = tunneling_profile(pdf[3], color)
            width, center, offset = wing_bound(x, y)
            shifted_width, *_ = wing_bound(x, y, allowance=0.05)
            rate = width * 1e-6 * FLUX_QUANTUM * (2 * 0.5e-6) / HBAR
            print(
                f"Fig. 4b {name}  {len(x)} markers  width upper={width:.4f} uPhi0  "
                f"shifted upper={shifted_width:.4f} uPhi0  approx rate={rate:.3g}/s  "
                f"center={x[center]:.3f} wings=({x[center-offset]:.3f}, {x[center+offset]:.3f})"
            )
    print("Projection rates and Lorentzian bound verified")


if __name__ == "__main__":
    main()
