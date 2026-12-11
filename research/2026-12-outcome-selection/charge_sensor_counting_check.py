"""Verify the charge-sensor linewidth extraction and counted phase model."""

import argparse
import hashlib
import math
from pathlib import Path
from urllib.request import urlopen

import numpy as np
import pymupdf
from scipy.linalg import expm


SOURCE = "https://arxiv.org/pdf/2406.11383v1"
SHA256 = "618e03159729723116770dc2767e16bc06384b858e4c72c237f3a6b0eff03680"


def read_source(path):
    if path is None:
        with urlopen(SOURCE, timeout=30) as response:
            data = response.read()
    else:
        data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != SHA256:
        raise ValueError("Source PDF does not match the figure calibration")
    return pymupdf.open(stream=data, filetype="pdf")


def figure_points(page):
    centers = set()
    for drawing in page.get_drawings():
        fill = drawing["fill"]
        if drawing["type"] != "f" or not fill:
            continue
        if not np.allclose(fill, (0.0, 0.4471, 0.7412), atol=1e-6):
            continue
        box = drawing["rect"]
        x, y = (box.x0 + box.x1) / 2, (box.y0 + box.y1) / 2
        if len(drawing["items"]) == 4 and 3.9 < box.width < 4.2:
            if 347 < x < 539 and 219 < y < 299:
                centers.add((x, y))
    # Figure 3b calibrated against its plotted major ticks.
    x, y = np.array(sorted(centers)).T
    assert len(x) == 6
    return (x - 349.3380432) / 10.51515876, (308.4085388 - y) / 16.7645


def verify_reported_point(page):
    current, linewidth = figure_points(page)
    slope = np.dot(current, linewidth - 0.710) / np.dot(current, current)
    assert math.isclose(2 * math.pi * slope, 1.7653, abs_tol=0.0001)
    print("Digitized Fig. 3b, detector current over e and linewidth over 2*pi (GHz):")
    for x, y in zip(current, linewidth):
        print(f"  {x:6.3f}, {y:5.3f}")
    print(f"Line fit with the published baseline fixed, angular-rate slope: {2*math.pi*slope:.3f}")

    # Use the paper's tabulated-in-prose numbers for the point-(c) comparison.
    j = 270e-12 / 1.602176634e-19 / 1e9
    cos_squared = 1 - (2 * 2.8 / 6.716) ** 2
    projection_rate_scale = 2 * j * (1 + cos_squared)
    total = 2 * math.pi * (1.150 - 0.710) / projection_rate_scale
    residual = 2 * math.pi * (1.150 - 0.710 - 0.250) / projection_rate_scale
    assert math.isclose(total, 0.629, abs_tol=0.001)
    assert math.isclose(residual, 0.271, abs_tol=0.001)
    print(f"Point-(c) naive independent-projection equivalents: {total:.3f} total, {residual:.3f} residual")
    return j


def occupancy_spectrum(j, fano, angular_frequency):
    total_rate = 2 * j / (1 - fano)
    return 2 * j / (total_rate**2 + angular_frequency**2)


def asymptotic_projection_decay(j, fano, q):
    total_rate = 2 * j / (1 - fano)
    inside = 1 - 4 * j / total_rate * (2 * q - q**2)
    return (total_rate / 2) * (1 - math.sqrt(inside))


def verify_equal_current(j):
    fast, slow = 0.94, 0.5
    zero_ratio = occupancy_spectrum(j, fast, 0) / occupancy_spectrum(j, slow, 0)
    frequency = 2 * math.pi * 6.716
    resonance_ratio = occupancy_spectrum(j, fast, frequency) / occupancy_spectrum(j, slow, frequency)
    jump_ratio = asymptotic_projection_decay(j, fast, 0.27) / asymptotic_projection_decay(j, slow, 0.27)
    assert math.isclose(zero_ratio, 0.0144)
    assert math.isclose(resonance_ratio, 0.369, abs_tol=0.003)
    assert math.isclose(jump_ratio, 0.878, abs_tol=0.003)
    print(f"Fixed-current ratios, high to low Fano: S(0) {zero_ratio:.4f}, S(omega) {resonance_ratio:.4f}")
    print(f"Fixed-current ratio for ideal jump-only loss at q=0.27: {jump_ratio:.4f}")


def coherence_by_exit_count(load, unload, detuning, q, initial, time, max_exits):
    # A detector with N observed exits has at most two charge states in each cell.
    generator = np.zeros((2 * (max_exits + 1), 2 * (max_exits + 1)), dtype=complex)
    for exits in range(max_exits + 1):
        empty, occupied = 2 * exits, 2 * exits + 1
        generator[empty, empty] = -load
        generator[occupied, occupied] = -unload + 1j * detuning
        generator[occupied, empty] = load * (1 - q)
        if exits < max_exits:
            generator[empty + 2, occupied] = unload * (1 - q)
    return expm(generator * time)[:, initial].reshape(-1, 2)


def verify_conditioned_witness():
    for initial in (0, 1):
        for detuning in (0.0, 0.74, 4.5):
            args = (0.8, 2.1, detuning)
            phase_only = coherence_by_exit_count(*args, 0.0, initial, 3.1, max_exits=8)
            with_projection = coherence_by_exit_count(*args, 0.27, initial, 3.1, max_exits=8)
            jumps = 2 * np.arange(9)[:, None] + np.arange(2) - initial
            np.testing.assert_allclose(with_projection, phase_only * 0.73**jumps, atol=1e-12)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path, nargs="?")
    args = parser.parse_args()
    with read_source(args.pdf) as pdf:
        j = verify_reported_point(pdf[2])
    verify_equal_current(j)
    verify_conditioned_witness()
    print("Verified the exit-count and endpoint-occupancy test.")


if __name__ == "__main__":
    main()
