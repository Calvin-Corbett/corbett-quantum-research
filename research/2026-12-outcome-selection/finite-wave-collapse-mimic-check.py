"""Check a finite-energy free-wave model against a memoryless branch jump."""

import argparse
import hashlib
import re
import unicodedata
from pathlib import Path

import fitz
import numpy as np
from scipy.constants import G, c, hbar, parsec


LVK_SHA256 = "347f2f0ebb5f98f097649d4ce2a4f7570ad8e97745c592ec814383a59738513c"
DEADLINE = .01
RATE = 100.
VARIANCE = RATE * DEADLINE / 2


def periodic_covariance(lag):
    distance = abs((np.asarray(lag) + DEADLINE) % (2 * DEADLINE) - DEADLINE)
    return VARIANCE * (1 - 2 * distance / DEADLINE)


def mixing_covariance(lag):
    def triangle(time):
        return RATE * np.maximum(DEADLINE - abs(time), 0)

    offset = 3 * DEADLINE
    return triangle(lag) - (triangle(lag - offset) + triangle(lag + offset)) / 2


def comb(modes):
    odd = 2 * np.arange(modes) + 1
    return np.pi * odd / DEADLINE, 8 / (np.pi * odd)**2


def check_increment_process():
    edges = DEADLINE * np.array([0, .07, .31, .42, .82, 1.])
    differences = np.diff(np.eye(len(edges)), axis=0)
    lags = edges[:, None] - edges
    expected = 2 * RATE * np.diag(np.diff(edges))
    for cov in (periodic_covariance, mixing_covariance):
        np.testing.assert_allclose(differences @ cov(lags) @ differences.T, expected, atol=2e-15)
        for scale in (.03, .49, 1):
            # Intervening pulse weights may change sign. This includes path swaps.
            q = np.array([1., -.18, .0, .31, -.23])
            pulse = differences.T @ q
            exponent = pulse @ cov(scale * lags) @ pulse / 2
            np.testing.assert_allclose(exponent, RATE * scale * (q**2 @ np.diff(edges)), atol=2e-15)

    long = np.linspace(0, 9 * DEADLINE, 181)
    matrix = mixing_covariance(long[:, None] - long)
    assert np.linalg.eigvalsh(matrix)[0] > 0
    np.testing.assert_allclose(periodic_covariance(2 * DEADLINE), VARIANCE)
    np.testing.assert_allclose(mixing_covariance(5 * DEADLINE), 0.)
    print("Both spectra give identical independent Gaussian increments throughout the window.")
    print("The minimum-energy spectrum revives at twice the window; the mixing spectrum plateaus.")


def check_finite_band_and_smooth_control():
    for mode_count in (6, 32, 256):
        frequencies, weights = comb(mode_count)
        times = np.linspace(0, DEADLINE, 301)
        exact = RATE * times
        truncated = VARIANCE * (1 - np.cos(times[:, None] * frequencies)) @ weights
        difference = exact - truncated
        assert difference.min() > -2e-14
        assert difference.max() <= 2 * RATE * DEADLINE / (np.pi**2 * mode_count)

    width = .73 * DEADLINE
    frequencies, weights = comb(256)
    rise_frequency = 2 * np.pi / width
    # Fourier transform of the derivative of the raised-cosine pulse sin^2(pi t/width).
    derivative = rise_frequency**2 * np.expm1(1j * frequencies * width) / (2 * (frequencies**2 - rise_frequency**2))
    exponent = VARIANCE / 2 * (abs(derivative)**2 @ weights)
    np.testing.assert_allclose(exponent, 3 * RATE * width / 8, rtol=2e-10)
    print(f"Smooth finite-duration pulse: spectral exponent {exponent:.10f}, white law {3 * RATE * width / 8:.10f}.")


def observation_scale(pdf):
    data = pdf.read_bytes()
    assert hashlib.sha256(data).hexdigest() == LVK_SHA256
    with fitz.open(stream=data, filetype="pdf") as document:
        source = " ".join(" ".join(page.get_text().split()) for page in document)
    source = unicodedata.normalize("NFKC", source)
    amplitude = float(re.search(r"scale-invariant backgrounds are constrained to ΩGW\(25 Hz\) ≤([\d.]+) × 10−9", source)[1]) * 1e-9
    upper_frequency = float(re.search(r"0 64\.7 1\.1\s*±\s*4\.8 53\.3 0\.3\s*±\s*4\.9 ([\d.]+) 0\.7\s*±\s*3\.4", source)[1])
    # Illustrative Hubble constant and the previously calculated squared quadrupole.
    hubble = 67.4e3 / (1e6 * parsec)
    quadrupole_squared = 2.67e-46
    energy_scale = 3 * c**2 * hubble**2 / (8 * np.pi * G)
    band_energy = energy_scale * amplitude * np.log(upper_frequency / 20)
    scale = 4 * np.pi * G * quadrupole_squared / (5 * hbar**2 * c**2)
    mimic_energy = RATE * DEADLINE / scale
    print(f"At the published flat-template limit the 20–{upper_frequency:g} Hz band holds {band_energy:.4g} J/m^3.")
    print(f"Occupancy contribution to the single-hold exponent is at most {scale * band_energy:.4g} in that band.")
    print(f"An exact 10 ms, 100/s white mimic for the example quadrupole needs {mimic_energy:.4g} J/m^3.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lvk_pdf", type=Path)
    inputs = parser.parse_args()
    check_increment_process()
    check_finite_band_and_smooth_control()
    observation_scale(inputs.lvk_pdf)
