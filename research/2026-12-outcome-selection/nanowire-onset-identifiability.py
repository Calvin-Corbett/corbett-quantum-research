"""Read the circuit intervention and evaluate timing confounding in archived SNSPD pulses."""

import argparse
from collections import defaultdict
from pathlib import Path

import fitz
import numpy as np
from PIL import Image
from scipy.ndimage import binary_opening, center_of_mass, gaussian_filter1d, label, uniform_filter1d


def read_circuit_figure(pdf):
    with fitz.open(pdf) as document:
        page = document[5]
        embedded, = page.get_images()
        picture = fitz.Pixmap(fitz.csRGB, fitz.Pixmap(document, embedded[0]))
        if (picture.width, picture.height) != (2508, 1005):
            raise ValueError("Expected the Fig. 5 image in arXiv:2605.14316")
        scaled = Image.frombytes("RGB", (picture.width, picture.height), picture.samples).resize((960, 385))
    red, green, blue = np.moveaxis(np.asarray(scaled, dtype=float), -1, 0)
    blue_marker = (red < 95) & (green > 60) & (green < 175) & (blue > 125) & (blue - red > 70)
    yy, xx = np.ogrid[-3:4, -3:4]
    peaks = binary_opening(blue_marker, structure=xx**2 + yy**2 <= 9)
    blob, _ = label(peaks)
    size = np.bincount(blob.ravel())
    indices = np.flatnonzero((size >= 15) & (size < 120))
    centre = center_of_mass(peaks, blob, indices)
    left = sorted((x, y) for y, x in centre if x < 460 and y > 100)
    right = sorted((x, y) for y, x in centre if x > 554)
    if len(left) != 5 or len(right) != 5:
        raise ValueError("Expected five matched circuit settings in both panels")

    circuit_ns = 200 + (np.array(left)[:, 0] - 139.5) * 600 / (426.5 - 139.5)
    sigma_base = 1 + (261.5 - np.array(left)[:, 1]) / 91
    jitter = 20 + (317.5 - np.array(right)[:, 1]) * 120 / (317.5 - 66)
    for rc, baseline, width in zip(circuit_ns, sigma_base, jitter):
        print(f"Memory {rc:6.1f} ns, baseline RMS {baseline:.3f} mV, FWHM {width:.2f} ps.")
    jitter_ratio = jitter[0] / jitter[-1]
    baseline_ratio = sigma_base[0] / sigma_base[-1]
    print(f"Width ratio {jitter_ratio:.3f}; baseline ratio {baseline_ratio:.3f}; "
          f"minimum slope ratio under common independent jitter {jitter_ratio/baseline_ratio:.3f}.")
    assert jitter_ratio > baseline_ratio


def block_profile(path):
    with np.load(path, allow_pickle=False) as source:
        wave = source["wave"]
        # Archived trigger/pulse-picker rejection criteria from the prior waveform pass.
        valid = ((wave[:, :2000].max(axis=1) <= -20_000)
                 & (source["late_peak"] <= 0) & (wave[:, 3000] >= 10_000))
        chosen = wave[valid].astype(float)
        power = float(source["power"])
    chosen -= np.median(chosen[:, :1500], axis=1)[:, None]
    peak = uniform_filter1d(chosen, 31, axis=1, mode="nearest")[:, 2000:4500].max(axis=1)
    waves = uniform_filter1d(chosen, 5, axis=1, mode="nearest") / peak[:, None]
    time = np.arange(waves.shape[1]) * 7.8125
    grid = np.arange(-500, 601, 5)
    profiles = []
    for wave in waves:
        indices = np.flatnonzero(wave[1950:3400] >= 0.5)
        if len(indices) and indices[0] > 0:
            hi = indices[0] + 1950
            middle = 7.8125 * (hi - 1 + (0.5 - wave[hi - 1]) / (wave[hi] - wave[hi - 1]))
            profiles.append(np.interp(middle + grid, time, wave))
    if not profiles:
        raise ValueError(f"Empty waveform prefix {path.name}")
    profile = gaussian_filter1d(np.median(profiles, axis=0), 2)
    return power, profile, np.gradient(profile, grid), len(profiles)


def timing_fraction(template, derivative, low, high, nuisance):
    fit_window = (template >= low) & (template <= high) & (derivative > 0)
    gain_shape = template[fit_window]
    motion = derivative[fit_window]
    columns = np.column_stack((np.ones(len(motion)), gain_shape))[:, nuisance]
    fit = np.linalg.lstsq(columns, motion, rcond=None)[0]
    residual = motion - columns @ fit
    return residual @ residual / (motion @ motion)


def report_profiles(directory):
    fractions = defaultdict(list)
    total = 0
    for path in sorted(directory.glob("pulse-block-*.npz")):
        power, profile, derivative, count = block_profile(path)
        fractions[power].append(
            [timing_fraction(profile, derivative, lo, hi, nuisance)
             for lo, hi, nuisance in [(.40, .60, [0, 1]), (.20, .80, [0, 1]),
                                      (.10, .90, [0, 1]), (.20, .80, [1]), (.20, .80, [0])]])
        total += count
    if len(fractions) != 4 or any(len(rows) != 11 for rows in fractions.values()):
        raise ValueError("Expected 11 blocks for each of four archived settings")
    print(f"{total} aligned pulses contributed to 44 templates.")
    print("Mean setting   40–60% free   20–80% free   10–90% free   20–80% baseline fixed   amplitude fixed")
    for power, columns in sorted(fractions.items()):
        print(f"{power:12g} " + " ".join(f"{100 * x:.4f}%" for x in np.median(columns, axis=0)))


def check_threshold_model():
    rng = np.random.default_rng(140038)
    times = np.arange(2, 6, 0.05)
    for _ in range(500):
        amplitude, scale = rng.uniform(0.5, 4, 2)
        baseline = rng.normal()
        start, shift = rng.uniform(-0.5, 0.5, 2)
        alternative_amp = amplitude * np.exp(-shift / scale)
        alternative_baseline = baseline + amplitude - alternative_amp
        original = baseline + amplitude * (1 - np.exp(-(times - start) / scale))
        alternative = alternative_baseline + alternative_amp * (1 - np.exp(-(times - start - shift) / scale))
        np.testing.assert_allclose(original, alternative, atol=1e-12)

        slopes = rng.uniform(0.1, 4, size=3)
        fractions = np.array([0.20, 0.45, 0.85])
        matrix = np.column_stack((slopes, -np.ones(len(slopes)), -fractions))
        true_shift = rng.normal(size=3)
        threshold_shift = (matrix @ true_shift) / slopes
        recovered = np.linalg.solve(matrix, slopes * threshold_shift)
        np.testing.assert_allclose(recovered, true_shift, atol=1e-10)
    print("Verified 500 exact non-identifiability examples and nondegenerate threshold calibrations.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("baseline_pdf", type=Path, help="arXiv:2605.14316 PDF")
    parser.add_argument("archive_cache", type=Path, help="44 prefixes from nanowire_waveform_archive.py")
    arguments = parser.parse_args()
    read_circuit_figure(arguments.baseline_pdf)
    report_profiles(arguments.archive_cache)
    check_threshold_model()
