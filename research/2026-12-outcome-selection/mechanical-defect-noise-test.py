"""Read mechanical echo source data and check a same-loss defect-noise test."""

import argparse
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile

import numpy as np
from scipy.io import loadmat
from scipy.ndimage import gaussian_filter1d
from scipy.optimize import curve_fit, least_squares
from scipy.signal import periodogram


def source(archive, path):
    return loadmat(BytesIO(archive.read(path)), simplify_cells=True)["Data"]


def fit_phase_decay(archive):
    ramsey = source(archive, "Fig 5/Ramsey.mat")
    time = ramsey["X"] * 1000
    signal = ramsey["Y"]
    frequencies, power = periodogram(signal, fs=1 / np.median(np.diff(time)))
    frequency_guess = frequencies[np.argmax(power)]

    def fringe(t, offset, amplitude, lifetime, frequency, phase):
        return offset + amplitude * np.exp(-t / lifetime) * np.cos(2 * np.pi * frequency * t + phase)

    fit, _ = curve_fit(fringe, time, signal, p0=[0.5, 0.2, 0.064, frequency_guess, 0])
    ramsey_time = fit[2]
    print(f"Ramsey: {ramsey_time * 1000:.2f} us from {len(time)} samples.")
    lifetimes = {}

    def envelope(t, amplitude, lifetime):
        return amplitude * np.exp(-t / lifetime)

    def offset_envelope(t, amplitude, lifetime, offset):
        return offset + envelope(t, amplitude, lifetime)

    for name in ("Echo", "Carr_Purcell_2"):
        trace = source(archive, f"Fig 5/{name}.mat")
        t, s, sigma = trace["X"] * 1000, trace["Y"], trace["Z"]
        result, _ = curve_fit(envelope, t, s, sigma=sigma, p0=[1, 0.8], absolute_sigma=True)
        offset_fit, _ = curve_fit(offset_envelope, t, s, sigma=sigma, p0=[1, 0.8, 0],
                                 absolute_sigma=True)
        lifetimes[name] = result[1]
        print(f"{name}: {result[1] * 1000:.2f} us, "
              f"{offset_fit[1] * 1000:.2f} us with free offset, from {len(t)} samples.")
    common_lag = 0.160  # milliseconds, inside both raw time sweeps
    predicted_echo = np.exp(-common_lag / ramsey_time)
    measured_echo = np.exp(-common_lag / lifetimes["Echo"])
    print(f"At 160 us: Gaussian-stationary echo implied by exponential Ramsey {predicted_echo:.4f}, "
          f"fit to observed echo {measured_echo:.4f}.")
    print(f"CP2/Ramsey lifetime ratio {lifetimes['Carr_Purcell_2'] / ramsey_time:.2f}.")
    bound = (1 / lifetimes["Carr_Purcell_2"] - 1 / 50) * 1000
    print(f"Exponential CP2 rate budget after separately reported 25 ms T1: {bound:.1f} per second.")


def fit_crossing(archive):
    raw = source(archive, "Fig 5/TLS_avoided_crossing.mat")
    frequencies, voltages, image = raw["X"] / 1e6, raw["Y"] * 1000, raw["Z"]
    slope = 0.30  # MHz/mV, held at the published defect slope.
    for edge in (5, 7, 9):
        keep = abs(voltages) > edge
        bias, minima = voltages[keep], []
        for v, row in zip(bias, image[keep]):
            hint = -0.5**2 / (slope * v)
            background = gaussian_filter1d(row, 6)
            local = gaussian_filter1d(row, 1.2) - background
            allowed = np.flatnonzero(abs(frequencies - hint) < 0.1)
            minima.append(frequencies[allowed[np.argmin(local[allowed])]])
        minima = np.array(minima)

        def residual(parameters):
            centre, coupling, bias_origin = parameters
            detuning = slope * (bias - bias_origin)
            dressed = centre + detuning / 2 - np.sign(detuning) * np.hypot(detuning / 2, coupling)
            return dressed - minima

        result = least_squares(residual, [0, 0.5, 0], bounds=([-0.1, 0.2, -3], [0.1, 0.8, 3]),
                               loss="huber", f_scale=0.012)
        assert result.success
        error = np.sqrt(np.mean(result.fun**2))
        print(f"Crossing |V|>{edge} mV, {len(bias)} strips: coupling {result.x[1]:.4f} MHz, "
              f"RMS ridge error {error:.4f} MHz (slope fixed).")


def check_susceptibilities():
    rng = np.random.default_rng(160256)

    def dressed_shift(detuning, coupling):
        return -detuning / 2 + np.sign(detuning) * np.hypot(detuning / 2, coupling)

    for _ in range(500):
        detuning = rng.uniform(1, 10)
        coupling = rng.uniform(0.1, 0.9)
        denominator = np.hypot(detuning, 2 * coupling)
        defect_weight = (1 - detuning / denominator) / 2
        coupling_sensitivity = 2 * coupling / denominator
        step = 1e-5
        for sign in (1, -1):
            d = sign * detuning
            defect_response = (dressed_shift(d - step, coupling) - dressed_shift(d + step, coupling)) / (2 * step)
            coupling_response = (dressed_shift(d, coupling + step) - dressed_shift(d, coupling - step)) / (2 * step)
            np.testing.assert_allclose(defect_response, defect_weight, atol=1e-9)
            np.testing.assert_allclose(coupling_response, sign * coupling_sensitivity, atol=1e-9)

        root = rng.normal(size=(2, 2))
        covariance = root @ root.T
        duration = rng.uniform(0.1, 3)
        static_channels = np.array([[1, 1], [1, 0], [0, 1], [0, 0]])
        exponent = duration * rng.uniform() + duration**2 / 2 * np.einsum(
            "ij,jk,ik->i", static_channels, covariance, static_channels)
        np.testing.assert_allclose((exponent[0] - exponent[1] - exponent[2] + exponent[3])
                                   / duration**2, covariance[0, 1], atol=1e-10)
    print("500 synthetic checks of opposite coupling response, equal defect weight and joint refocusing.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source_zip", type=Path, help="Zenodo 15069397 data.zip")
    arguments = parser.parse_args()
    with ZipFile(arguments.source_zip) as archive:
        fit_phase_decay(archive)
        fit_crossing(archive)
    check_susceptibilities()
