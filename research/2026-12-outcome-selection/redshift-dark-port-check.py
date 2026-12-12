"""Verify the redshift detector counting law and published scale inputs."""

import argparse
import hashlib
import re
from pathlib import Path

import fitz
import numpy as np
from numpy.polynomial.hermite import hermgauss
from scipy.constants import G, c, year
from scipy.integrate import quad
from scipy.linalg import expm
from scipy.optimize import minimize_scalar


CLOCK_SHA256 = "5e8cea4af4a6dae2b563dd2a0e0393714f9ccc5d2d3b1a8accbfe2e5f37d1afc"
SOURCE_SHA256 = "6da22b1a4ef1c76dd535d45c83d2c7ce01a00eca42cf881178acc0f9a0c7dd14"
START = np.array([1., 0., 0.])


def pdf_text(path, expected):
    data = path.read_bytes()
    assert hashlib.sha256(data).hexdigest() == expected
    with fitz.open(stream=data, filetype="pdf") as paper:
        return " ".join(" ".join(page.get_text().split()) for page in paper)


def no_count_generator(detuning, collected, loss, noise):
    return np.array([
        [-noise - loss, noise, -detuning],
        [noise, -noise - loss - collected, detuning],
        [detuning / 2, -detuning / 2, -loss - collected / 2 - 2 * noise],
    ])


def total_detection(detuning, collected, loss, noise=0.):
    transfer = noise + detuning**2 / (2 * (loss + collected / 2 + 2 * noise))
    return collected * transfer / (loss * (loss + collected) + (2 * loss + collected) * transfer)


def verify_count_law():
    collected = 1.8
    for detuning in (.0, .8, 1.6):
        for noise in (.0, .045):
            loss = .37
            generator = no_count_generator(detuning, collected, loss, noise)
            density = lambda t: collected * (expm(generator * t) @ START)[1]
            integral = quad(density, 0, np.inf, epsabs=3e-12)[0]
            np.testing.assert_allclose(integral, total_detection(detuning, collected, loss, noise), atol=2e-12)
    assert total_detection(0, collected, .37) == 0
    assert total_detection(0, collected, .37, .045) > 0

    # Integrate exact amplitude evolution, including the critical leakage case.
    for detuning in (.2, collected / 2, 1.3):
        generator = no_count_generator(detuning, collected, 0, 0)
        wait = -np.array([1, 1, 0]) @ np.linalg.solve(generator, START)
        np.testing.assert_allclose(wait, 2 / collected + collected / detuning**2, rtol=2e-13)
        for t in (.02, .7, 2.):
            splitting = np.sqrt(detuning**2 - collected**2 / 4 + 0j)
            bright = -1j * detuning * t / 2 * np.exp(-collected * t / 4) * np.sinc(splitting * t / (2 * np.pi))
            np.testing.assert_allclose((expm(generator * t) @ START)[1], abs(bright)**2, atol=2e-14)

    detuning, loss = .21, .37
    optimum = minimize_scalar(lambda rate: -total_detection(detuning, rate, loss), bounds=(.01, 4), method="bounded")
    np.testing.assert_allclose(optimum.x, np.hypot(detuning, loss) * np.sqrt(2), rtol=2e-6)
    print("Verified the continuous counting density, mean wait, and exact loss/noise probabilities.")


def check_continuum_leakage():
    # Dimensionless geometry with near/far ratios of the published geometry.
    near, far = 2.5, 5.8
    station, center = (near + far) / 2, (far - near) / 2

    def difference(x):
        return 1 / (station - x) - 1 / (station + x)

    normalized_shift = difference(center) - difference(-center)
    gradient = (1 / near**2 + 1 / far**2) / normalized_shift
    nodes, weights = hermgauss(24)

    def dark_packet_clicks(width):
        samples = -center + np.sqrt(2) * width * nodes
        detunings = (difference(samples) - difference(-center)) / normalized_shift
        values = np.array([total_detection(value, 1.8, .37) for value in detunings])
        return weights @ values / np.sqrt(np.pi)

    narrow = dark_packet_clicks(.015)
    narrower = dark_packet_clicks(.0075)
    np.testing.assert_allclose(narrow / narrower, 4., rtol=5e-4)
    print(f"Halving a packet width divides the dark-channel leakage by {narrow / narrower:.6f}.")
    print(f"Weak-signal false/true count ratio for 100 nm RMS around that geometry: {(1e-4 * gradient)**2:.4g}.")


def scale_examples(clock, source):
    clock_hz = 429_228_004_229_872.992  # BIPM 2025 recommended value, Hz.
    fractional_per_mm = float(re.search(r"corresponds to a fractional frequency gradient of -([\d.]+)×\s*10-19/mm", clock)[1]) * 1e-19
    lifetime = float(re.search(r"natural lifetime \(([\d.]+) s\)", clock)[1])
    coherence = float(re.search(r"optical atomic coherence \(([\d.]+) s\)", clock)[1])
    source_mass = float(re.search(r"mass ms = \(([\d.]+)\s*±\s*[\d.]+\) mg", source)[1]) * 1e-6
    near_mm, far_mm = map(float, re.search(r"was varied between ([\d.]+) mm and ([\d.]+) mm", source).groups())

    omega = 2 * np.pi * clock_hz
    for label, diff in (("Earth, 1 mm", fractional_per_mm),
                        ("Reversed gold source", 2 * G * source_mass / c**2 * (1000 / near_mm - 1000 / far_mm))):
        rate = omega * diff
        loss = 1 / lifetime
        best_leak = np.sqrt(2) * np.hypot(rate, loss)
        best_detection = total_detection(rate, best_leak, loss)
        wait = 2 * np.sqrt(2) / rate
        print(f"{label}: detuning {rate:.6g} rad/s, best ideal wait {wait:.6g} s ({wait / year:.4g} yr),"
              f" best count probability with only {lifetime:g} s loss time {best_detection:.6g}.")
    print(f"Measured optical coherence in the separate clock experiment: {coherence:g} s.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("clock", type=Path)
    parser.add_argument("source", type=Path)
    args = parser.parse_args()
    verify_count_law()
    check_continuum_leakage()
    scale_examples(pdf_text(args.clock, CLOCK_SHA256), pdf_text(args.source, SOURCE_SHA256))


if __name__ == "__main__":
    main()
