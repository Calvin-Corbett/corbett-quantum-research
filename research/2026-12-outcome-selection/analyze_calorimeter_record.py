"""Reproduce the bolometer voltage record and check the equal-heating control."""

import argparse
import hashlib
import itertools
import json
import math
from pathlib import Path

import h5py
import numpy as np
from numpy.polynomial.hermite import hermgauss
from scipy.io import netcdf_file
from scipy.stats import poisson


RAW_NAME = "bolometer-characterization-timetrace-76.nc"
FIT_NAME = "bolometer-characterization-timetrace-76-calculated-fidelity.nc"
INPUT_HASHES = {
    RAW_NAME: "fe151d5ba54c38ac32edc5f0a2e8e7977e2b14cdb9c9ec2680b0b3892e5b9df0",
    FIT_NAME: "a2bba5a2675ed5edb6a1ae5d9cd84259e63ec1519ca43a0e8067b155e765a9ca",
}


def verify_inputs(directory):
    for name, expected in INPUT_HASHES.items():
        with (directory / name).open("rb") as file:
            actual = hashlib.file_digest(file, "sha256").hexdigest()
        if actual != expected:
            raise ValueError(f"Unexpected SHA-256 for {name}")


def overlap_ceiling(p, q):
    return (1 + np.sqrt(np.asarray(p) * np.asarray(q)).sum()) / 2


def analyze_archive(directory):
    verify_inputs(directory)
    with netcdf_file(directory / FIT_NAME, mmap=False) as cached, h5py.File(
        directory / RAW_NAME, "r"
    ) as raw:
        datasets = cached.variables
        contrast = datasets["fidelity"].data
        window = np.unravel_index(np.nanargmax(contrast), contrast.shape)
        integration_time = datasets["integration_time"].data[window[0]]
        end_time = datasets["ro_end"].data[window[1]]
        angle = datasets["optimal_phi"].data[window]
        threshold = datasets["optimal_demarcation"].data[window]
        middle = datasets["bin"].data
        bin_spacing = middle[1] - middle[0]
        edges = np.r_[middle - bin_spacing / 2, middle[-1] + bin_spacing / 2]

        real_voltage = raw["readout_meta_CH0_re"]
        station = json.loads(real_voltage.attrs["snapshot"])["station"]
        delay = station["parameters"]["heater_idle_time"]["value"]
        prep_pulse = station["components"]["qubit_pi_pulse"]["parameters"]["length"]["value"]
        time = raw["readout_meta_time"][:] - delay - prep_pulse
        voltage = real_voltage[:] + 1j * raw["readout_meta_CH0_im"][:]
        baseline = voltage[0, :, time <= 0].mean()
        end = int(np.argmin(np.abs(time - end_time))) + 1
        span = round(integration_time / (time[1] - time[0]))
        average = voltage[:, :, end - span:end].mean(axis=2)
        readings = np.real((average - baseline) * np.exp(-2j * np.pi * angle))
        observed = np.stack([np.histogram(values, bins=edges)[0] for values in readings])
        cached_probabilities = datasets["histograms"].data[window].T
        shot_count = voltage.shape[1]
        np.testing.assert_allclose(observed / shot_count, cached_probabilities, atol=1e-14)
        np.testing.assert_array_equal(observed.sum(axis=1), [shot_count, shot_count])
        excited_calls = (readings >= threshold).sum(axis=1)
        np.testing.assert_array_equal(excited_calls, [103, 721])
        q0, q1 = excited_calls / shot_count
        np.testing.assert_allclose(q1 - q0, contrast[window], atol=1e-14)

        binary = overlap_ceiling([q0, 1 - q0], [q1, 1 - q1])
        binned = overlap_ceiling(*(observed / shot_count))
        # 101 fixed quadratures in the authors' public analysis, and all cached windows.
        settings = 101 * contrast.size
        error = math.sqrt(math.log(4 * settings / 0.05) / (2 * shot_count))
        high0 = min(1, q0 + error)
        low1 = max(0, q1 - error)
        if high0 < low1:
            confidence_upper = overlap_ceiling([high0, 1 - high0], [low1, 1 - low1])
        else:
            confidence_upper = 1.0

    np.testing.assert_allclose([binary, binned, confidence_upper],
                               [0.886387657954, 0.874674950642, 0.950371007694],
                               rtol=0, atol=1e-11)
    print(f"Reproduced both {shot_count}-shot histograms from the raw voltage traces")
    print(f"Window: ends at {end_time * 1e6:.2f} us, duration {integration_time * 1e6:.2f} us")
    print(f"Excited calls: {excited_calls[0]}, {excited_calls[1]}; contrast {q1 - q0:.3f}")
    print(f"Bell ceilings: binary {binary:.6f}, binned {binned:.6f}")
    print(f"Simultaneous 95% upper limit for binary data: {confidence_upper:.6f}")


def visibility(n_mean, efficiency, theta, sigma, gain):
    lost = (1 - efficiency) * n_mean * (1 - math.cos(theta))
    detected = efficiency * n_mean * (1 - math.cos((1 - gain) * theta))
    noise = (gain * sigma * theta) ** 2 / 2
    return math.exp(-lost - detected - noise)


def check_calorimeter_model():
    gaussian_nodes, gaussian_weights = hermgauss(60)
    gaussian_weights /= math.sqrt(math.pi)
    cases = 0
    for n_mean, efficiency, theta in itertools.product(
        (1, 7, 35, 200), (0.3, 0.8, 1), (0, 0.13, 0.7, 1.2)
    ):
        detected = efficiency * n_mean
        lost = (1 - efficiency) * n_mean
        detected_counts = np.arange(int(poisson.ppf(1 - 1e-14, detected)) + 1)
        lost_counts = np.arange(int(poisson.ppf(1 - 1e-14, lost)) + 1)
        raw_phase = np.dot(poisson.pmf(lost_counts, lost), np.exp(1j * theta * lost_counts))
        for sigma, gain in itertools.product((0, 0.33, 1.8), (0, 0.33, 1)):
            readings = detected_counts[:, None] + math.sqrt(2) * sigma * gaussian_nodes
            phase = theta * (detected_counts[:, None] - gain * readings)
            average = (np.exp(1j * phase) @ gaussian_weights)
            actual = abs(raw_phase * np.dot(poisson.pmf(detected_counts, detected), average))
            expected = visibility(n_mean, efficiency, theta, sigma, gain)
            np.testing.assert_allclose(actual, expected, rtol=0, atol=8e-13)
            cases += 1

    theta = math.acos(1 - 1 / 100_000)
    finite = visibility(100_000, 0.9, theta, 0.5 * math.sqrt(90_000), 1 / 1.25)
    limit = math.exp(-0.28)
    np.testing.assert_allclose(finite, limit, rtol=0, atol=5e-6)
    print(f"{cases} model cases passed")
    print(f"Illustrative bright-pulse echo visibility: {limit:.6f}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data", type=Path, help="directory containing the two source NetCDF files")
    args = parser.parse_args()
    analyze_archive(args.data)
    check_calorimeter_model()


if __name__ == "__main__":
    main()
