"""Reproduce the compact-flash bound from Pedalino et al. public scan data."""
import argparse
import hashlib
import io
import urllib.request
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import constants
from scipy.optimize import brentq
from scipy.special import i0, i1
from scipy.stats import f as f_distribution

DATA_URL = "https://zenodo.org/records/17502163/files/Na-Cluster-Interference.zip?download=1"
DATA_MD5 = "7917961b27676f4e9df3af6d3b01c374"
DATA_DIRECTORY = "Na-Cluster-Interference/Na-Cluster/Data_April2025/22042025/"
GRATING_PERIOD = 133e-9
GRATING_DISTANCE = 0.98375
SODIUM_DENSITY = 971.0
MAX_SHIFT_CHAIN = 2000


def read_scans(payload):
    if hashlib.md5(payload).hexdigest() != DATA_MD5:
        raise ValueError("The data archive checksum differs from the published checksum.")
    with zipfile.ZipFile(io.BytesIO(payload)) as archive:
        runs = pd.read_excel(io.BytesIO(archive.read(DATA_DIRECTORY + "Powerscan_85kTh_22042025.xlsx")))
        scan_data = []
        for _, run in runs.iterrows():
            if run["G1 laser power (mW)"] < 1:
                continue
            scan_name = run["name"]
            counts_file = DATA_DIRECTORY + "Interference Scans/" + scan_name + "_s1.dat"
            scan = np.loadtxt(io.BytesIO(archive.read(counts_file)), delimiter="\t")
            power = np.array([
                run["G1 laser power (mW)"],
                run["G2 laser power (mW)"],
                run["G3 laser power (mW)"],
            ]) * 1e-3
            scan_data.append((scan_name, power, scan))
        mass_file = DATA_DIRECTORY + "Mass spec/Sodium_He_60sccm_Ar_161sccm_356C_425nm_L12p5cm_HP_massscan_16.dat"
        mass_spectrum = np.loadtxt(io.BytesIO(archive.read(mass_file)), delimiter="\t")
    return scan_data, mass_spectrum


def measured_visibility(scan, alpha, harmonics):
    phase = 2 * np.pi * scan[:, 0] * 1e-9 / GRATING_PERIOD
    columns = [np.ones(len(phase))]
    for order in range(1, harmonics + 1):
        columns.extend((np.cos(order * phase), np.sin(order * phase)))
    design = np.column_stack(columns)
    values = scan[:, 1]
    coefficients, _, _, _ = np.linalg.lstsq(design, values, rcond=None)
    residual = values - design @ coefficients
    degrees = len(values) - len(coefficients)
    covariance = (residual @ residual) / degrees * np.linalg.inv(design.T @ design)
    confidence_radius = np.sqrt(len(coefficients) * f_distribution.isf(alpha, len(coefficients), degrees))
    amplitude = np.linalg.norm(coefficients[1:3])
    amplitude_error = confidence_radius * np.sqrt(np.linalg.eigvalsh(covariance[1:3, 1:3])[-1])
    intercept_upper = coefficients[0] + confidence_radius * np.sqrt(covariance[0, 0])
    return amplitude / coefficients[0], max(0.0, amplitude - amplitude_error) / intercept_upper


def setup_grid(mass_spectrum, velocity_samples, velocity_width):
    masses_da = 2 * mass_spectrum[:, 0]
    masses_interpolated = np.linspace(masses_da.min(), masses_da.max(), 10 * len(masses_da))
    mass_weights = np.interp(masses_interpolated, masses_da, mass_spectrum[:, 1])
    selected = (masses_interpolated > 0.85 * 170000) & (masses_interpolated < 1.15 * 170000)
    masses_da = masses_interpolated[selected]
    mass_weights = mass_weights[selected]
    mass_weights /= np.sum(mass_weights)
    speeds = np.linspace(158 - 5 * velocity_width, 158 + 5 * velocity_width, velocity_samples)
    speed_weights = np.exp(-0.5 * ((speeds - 158) / velocity_width) ** 2)
    speed_weights[[0, -1]] /= 2
    speed_weights /= speed_weights.sum()
    mass = masses_da[:, None] * constants.atomic_mass
    speed = speeds[None, :]
    weights = mass_weights[:, None] * speed_weights[None, :]
    return mass, speed, weights


def harmonic_weights(mass, speed, powers, phase_samples):
    masses_da = mass / constants.atomic_mass
    alpha = -4.45e-30 * masses_da / 22.9897
    absorption = (0.5837 * (masses_da / 1000) ** (2 / 3) - 1.5) * 4.24e-20
    waist = np.array([560e-6, 540e-6, 575e-6])
    fluence = (powers / waist) / speed[:, :, None]
    phase_shift = (
        8 * np.sqrt(2 * np.pi) * alpha[:, :, None] * fluence
        / (constants.hbar * constants.c)
    )
    absorption_count = (
        16 * GRATING_PERIOD * absorption[:, :, None] * fluence
        / ((2 * np.pi) ** 1.5 * constants.hbar * constants.c)
    )
    half_count = absorption_count / 2
    zero = np.prod(np.exp(-half_count) * i0(half_count), axis=-1)
    transit = GRATING_DISTANCE / speed
    talbot_time = mass * GRATING_PERIOD**2 / constants.h
    xi = transit / talbot_time
    angle = np.arange(phase_samples) * (2 * np.pi / phase_samples)
    grating_pair = np.exp(
        -half_count[:, :, 1, None] * (1 + np.cos(np.pi * xi)[:, :, None] * np.cos(angle))
        + 1j * phase_shift[:, :, 1, None] * np.sin(np.pi * xi)[:, :, None] * np.sin(angle)
    )
    central_harmonic = np.mean(grating_pair * np.exp(-2j * angle), axis=2)
    first = (
        np.exp(-half_count[:, :, 0]) * i1(half_count[:, :, 0])
        * central_harmonic
        * np.exp(-half_count[:, :, 2]) * i1(half_count[:, :, 2])
    )
    return zero, first


def shift_exposure(mass, speed, compact_radius):
    """Lower bound on the integrated dephasing per unit flash rate."""
    transit = GRATING_DISTANCE / speed
    separation = constants.h * transit / (mass * GRATING_PERIOD)
    body_radius = (3 * mass / (4 * np.pi * SODIUM_DENSITY)) ** (1 / 3)
    scaled_sep = separation / (2 * (compact_radius + body_radius))

    # An interval of length 2R supports at most ceil(2R/s) sites of a shift chain.
    lengths = np.arange(2, MAX_SHIFT_CHAIN + 1)
    loss = 2 * np.sin(np.pi / (2 * (lengths + 1))) ** 2
    widths = 1 / (lengths - 1) - 1 / lengths
    tail = np.zeros(MAX_SHIFT_CHAIN + 1)
    tail[1:MAX_SHIFT_CHAIN] = np.cumsum((loss * widths)[::-1])[::-1]
    chain_length = np.clip(np.ceil(1 / scaled_sep).astype(int), 2, MAX_SHIFT_CHAIN)
    integral = tail[chain_length] + loss[chain_length - 2] * np.maximum(
        0.0, scaled_sep - 1 / chain_length
    )
    integral = np.where(scaled_sep >= 1, tail[1] + scaled_sep - 1, integral)
    return (mass / constants.proton_mass) * 2 * transit * integral / scaled_sep


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path, help="Use a local copy of the Zenodo ZIP.")
    parser.add_argument("--velocity-samples", type=int, default=65)
    parser.add_argument("--velocity-width", type=float, default=9.0)
    parser.add_argument("--phase-samples", type=int, default=64)
    parser.add_argument("--fit-harmonics", type=int, choices=(1, 3), default=1)
    args = parser.parse_args()
    if args.archive:
        payload = args.archive.read_bytes()
    else:
        with urllib.request.urlopen(DATA_URL, timeout=20) as response:
            payload = response.read()

    scans, mass_spectrum = read_scans(payload)
    mass, speed, weights = setup_grid(mass_spectrum, args.velocity_samples, args.velocity_width)
    radii_nm = np.array([5, 10, 20, 40, 60, 100, 200, 500])
    exposure = np.array([shift_exposure(mass, speed, radius * 1e-9) for radius in radii_nm])

    estimated_scans = []
    for name, powers, values in scans:
        estimate, lower = measured_visibility(values, 0.05 / len(scans), args.fit_harmonics)
        zero, first = harmonic_weights(mass, speed, powers, args.phase_samples)
        transmitted = np.sum(weights * zero)
        weights_upper = 2 * weights * np.abs(first) / transmitted
        baseline = 2 * abs(np.sum(weights * first)) / transmitted
        estimated_scans.append((name, estimate, lower, weights_upper, baseline, powers))

    print(f"{len(scans)} scans, mean calibration mass {np.sum(mass * weights) / constants.atomic_mass:.2f} Da")
    sorted_scans = sorted(estimated_scans, key=lambda item: item[2], reverse=True)
    representative = next(item for item in estimated_scans if item[0] == "Sodium_int_powerscan_47")
    for group in (sorted_scans[0], representative):
        name, estimate, lower, weights_upper, baseline, powers = group
        print(f"{name} V={estimate:.5f}, lower={lower:.5f}, baseline={baseline:.5f}, "
              f"envelope={weights_upper.sum():.5f}, G2={powers[1] * 1000:.3f} mW")

    for optical_scale in (1.0, 1.25):
        constraining_scans = [
            item for item in estimated_scans if 0 < item[2] < optical_scale * item[3].sum()
        ]
        inconsistent = [item[0] for item in estimated_scans if item[2] >= optical_scale * item[3].sum()]
        if inconsistent:
            raise ValueError(f"The optical envelope already fails at zero flash rate: {inconsistent}")
        for radius_nm, model_exposure in zip(radii_nm, exposure):
            crossings = []
            for name, _, lower, upper, _, _ in constraining_scans:
                def gap(rate):
                    return optical_scale * np.sum(upper * np.exp(-rate * model_exposure)) - lower

                rate = brentq(gap, 0, 1e4, xtol=1e-12)
                crossings.append((rate, name))
            rate, limiting_scan = min(crossings)
            print(f"scale={optical_scale:.2f}, R={radius_nm:3} nm, "
                  f"gamma upper={rate:.6g} /s ({limiting_scan})")


if __name__ == "__main__":
    main()
