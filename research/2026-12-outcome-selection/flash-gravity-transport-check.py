"""Check a moving source for fixed-position flash memory and Newtonian feedback."""

import argparse
import hashlib
import re
from io import BytesIO
from pathlib import Path

import fitz
import numpy as np
from numpy.polynomial.legendre import leggauss
from PIL import Image
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import erf, erfcx


PDF_SHA256 = "6da22b1a4ef1c76dd535d45c83d2c7ce01a00eca42cf881178acc0f9a0c7dd14"


def gaussian_box(u):
    return np.sqrt(np.pi) * erf(u) / u + np.expm1(-u**2) / u**2


def gaussian_exp(u):
    return np.sqrt(np.pi) * erfcx(1 / (2 * u)) / (2 * u)


def ball_overlap(displacement):
    d = np.minimum(displacement, 2)
    return 1 - 3 * d / 4 + d**3 / 16


def sphere_box(length):
    if length <= 2:
        return 1 - length / 4 + length**3 / 160
    return 3 / (2 * length) - 4 / (5 * length**2)


def check_mean_mass():
    for u in (.01, .05, .3, 1., 4., 9.):
        box = quad(lambda x: 2 * (1 - x) * np.exp(-u**2 * x**2), 0, 1)[0]
        exponential = quad(lambda x: np.exp(-x - u**2 * x**2), 0, np.inf)[0]
        sphere = quad(lambda x: 2 * (1 - x) * ball_overlap(u * x),
                      0, min(1, 2 / u))[0]
        np.testing.assert_allclose([box, exponential, sphere], [gaussian_box(u), gaussian_exp(u), sphere_box(u)], atol=2e-12)
    for drift in (0.5, 1., 4.):
        mass = gaussian_box(drift)
        print(f"Gaussian drift parameter={drift:.1f}: source mass fraction={mass:.7f};"
              f" mean-velocity repair gives {1 - mass:.7f} ensemble difference.")
    length = 369820 * 684e-6 / .001
    assert length > 2
    cap = 3 * np.pi / 2 * (2 / length)**2
    print(f"CMB-speed example, radius 1 mm and memory 684 us: effective mass fraction={sphere_box(length):.6g},"
          f" all-position acceleration cap relative to ordinary surface gravity={cap:.6g}.")


def lens_field(center, difference, order):
    """Axial field in units of GM/R^2 for the intersection of two unit balls."""
    dw = abs(difference) / 2
    half_height = np.maximum(0, 1 - dw)
    node, weight = leggauss(order)
    field = np.zeros_like(center)
    for point, amount in zip(node, weight):
        z = half_height * (point + 1) / 2
        radius_sq = np.maximum(0, 1 - (z + dw)**2)
        for side in (-1, 1):
            axial = center + side * z
            distance = np.sqrt(axial**2 + radius_sq)
            field += amount * radius_sq / (distance * (distance + axial))
    return .75 * half_height * field


def force_curve(angle, angular_width, center, amplitude, order):
    node, weight = leggauss(order)
    normalized_time = (node + 1) / 2
    time_weight = weight / 2
    later = normalized_time[:, None]
    earlier = later * normalized_time[None, :]
    later_position = center + amplitude * np.cos(angle[:, None, None] - angular_width * later)
    earlier_position = center + amplitude * np.cos(angle[:, None, None] - angular_width * earlier)
    center_position = (later_position + earlier_position) / 2
    difference = later_position - earlier_position
    both_weights = 2 * later * time_weight[:, None] * time_weight[None, :]
    return np.einsum("tij,ij->t", lens_field(center_position, difference, order), both_weights)


def extract_calibration(pdf):
    with fitz.open(stream=pdf, filetype="pdf") as document:
        setup = " ".join(document[2].get_text().split())
        methods = " ".join(document[13].get_text().split())
        panel = Image.open(BytesIO(document.extract_image(226)["image"])).convert("RGB")
    drive = float(re.search(r"fmod = ([\d.]+) mHz", setup)[1]) / 1000
    amplitude = float(re.search(r"dm ≈([\d.]+) mm", setup)[1])
    center = float(re.search(r"d0 ≈([\d.]+)mm", setup)[1])
    lag = re.search(r"lag of \((\d+) ± (\d+)\) ms", methods)
    assert tuple(map(int, lag.groups())) == (509, 3)
    pixels = np.asarray(panel, dtype=int)
    assert panel.size == (720, 350)
    ticks = [84, 188, 292]
    assert all((pixels[y, 649:653] == 0).all() for y in ticks)

    def residual_ratio(columns):
        region = pixels[145:281, columns]
        r, g, b = region.transpose(2, 0, 1)
        red = (r > 90) & (g < .65 * r) & (b < .6 * r)
        yellow = (r > 185) & (g > 145) & (g < .93 * r) & (b < .72 * g)
        return 10**((np.where(red)[0].min() - np.where(yellow)[0].min()) / (ticks[1] - ticks[0]))

    ratios = [residual_ratio(slice(295, 305)), residual_ratio(slice(355, 364))]
    print(f"Published run: frequency={drive*1000:g} mHz, mean distance={center:g} mm,"
          f" excursion amplitude={amplitude:g} mm, drive-to-position lag={lag[1]} +/- {lag[2]} ms.")
    print(f"Figure 2 raster residual / signal heights: fundamental={ratios[0]:.4f}, second={ratios[1]:.4f}.")
    return drive, center, amplitude, ratios[0]


def report_forces(drive, center, amplitude, empirical_ratio):
    sample = 512
    angle = np.arange(sample) * 2 * np.pi / sample
    finder = np.exp(-1j * np.arange(1, 3)[:, None] * angle)
    newton = 1 / (center + amplitude * np.cos(angle))**2
    base = finder @ newton
    np.testing.assert_allclose(force_curve(angle, 0, center, amplitude, 24), newton, rtol=2e-5)

    def transfer(seconds, order=22):
        width = 2 * np.pi * drive * seconds
        actual = finder @ force_curve(angle, width, center, amplitude, order) / base
        expected_phase = -np.arange(1, 3) * width / 2
        np.testing.assert_allclose(np.angle(actual), expected_phase, atol=5e-7)
        return actual

    for seconds in (.000684, .5, 1., 5.):
        response = transfer(seconds)
        np.testing.assert_allclose(response, transfer(seconds, 34), atol=2e-6)
        print(f"Memory={seconds:g} s: fundamental magnitude={abs(response[0]):.6f},"
              f" phase={np.rad2deg(np.angle(response[0])):.6f} deg,"
              f" residual fractions={abs(response[0]-1):.6f},{abs(response[1]-1):.6f}.")
    crossing = brentq(lambda s: abs(transfer(s)[0] - 1) - empirical_ratio, 1, 10, xtol=1e-6)
    print(f"Illustrative crossing of plotted fundamental residual: {crossing:.3f} s (not a statistical limit).")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    pdf = parser.parse_args().pdf.read_bytes()
    if hashlib.sha256(pdf).hexdigest() != PDF_SHA256:
        parser.error("use the linked arXiv PDF")
    check_mean_mass()
    report_forces(*extract_calibration(pdf))


if __name__ == "__main__":
    main()
