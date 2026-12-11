"""Refit Motlakunta Figure 2b and verify the fluorescence timing test.

Run with NumPy and SciPy installed. Pass the publisher's Source Data ZIP
as an argument to verify a previously downloaded copy.
"""

import argparse
import csv
import hashlib
import io
import math
from pathlib import Path
from urllib.request import urlopen
import zipfile

import numpy as np
from scipy.optimize import curve_fit


ARCHIVE_URL = (
    "https://pmc-oa-opendata.s3.amazonaws.com/PMC11298003.1/"
    "41467_2024_50864_MOESM3_ESM.zip"
)
ARCHIVE_SHA256 = "8ca661359f033bdb7647ef4818d6e7b3613e58113800f1161c5e1077845216ea"


def source_rows(path):
    if path is None:
        with urlopen(ARCHIVE_URL, timeout=30) as response:
            archive = response.read()
    else:
        archive = path.read_bytes()
    if hashlib.sha256(archive).hexdigest() != ARCHIVE_SHA256:
        raise ValueError("Source archive does not match the published copy used here")
    with zipfile.ZipFile(io.BytesIO(archive)) as source:
        csv_text = source.read("source_data/figure_2b/figure_2b.csv").decode("utf-8")
    return list(csv.DictReader(io.StringIO(csv_text)))


def series(rows, *columns):
    return np.array(
        [[float(row[column]) for column in columns] for row in rows if row[columns[0]]]
    ).T


def exponential(t, rate):
    return np.exp(-rate * t)


def independent_anchor(t, amplitude, rate):
    return amplitude * exponential(t, rate)


def curve_rate(t_us, contrast):
    return -np.polyfit(t_us * 1e-6, np.log(contrast), 1)[0]


def refit(rows, case):
    plotted_t, plotted_c = series(rows, f"{case}_fit_x", f"{case}_fit_y")
    t_us, contrast, error = series(
        rows, *(f"{case}_data_{column}" for column in ("x", "y", "y_err"))
    )
    assert t_us[0] == 110 and contrast[0] == 1.0
    times = (t_us - t_us[0]) * 1e-6
    # Shared normalization correlations are unavailable. These fits are descriptive.
    rate, _ = curve_fit(
        exponential, times[1:], contrast[1:], p0=[430.0], sigma=error[1:]
    )
    free_parameters, _ = curve_fit(
        independent_anchor, times, contrast, p0=[1.0, 430.0], sigma=error
    )
    return curve_rate(plotted_t, plotted_c), rate[0], free_parameters[1]


def first_event_survival(mean_events, erase_probability):
    return 1.0 + erase_probability * math.expm1(-mean_events)


def verify_timing():
    bright_rate = 472_000.0  # Crain et al., bright-state count rate
    erase_probability = 0.5
    earliest_exposure = 10e-6  # Motlakunta et al., Supplementary Note 2
    residual = math.exp(-bright_rate * earliest_exposure)
    assert math.isclose(residual, 0.00891517817, rel_tol=1e-6)
    for time in (earliest_exposure, 110e-6, 1.4e-3, 6.2e-3):
        contrast = first_event_survival(bright_rate * time, erase_probability)
        normalized = contrast / first_event_survival(
            bright_rate * earliest_exposure, erase_probability
        )
        assert 1.0 - residual <= normalized <= 1.0
    print(f"Illustrative first-click tail at 10 us: {residual:.5%}")

    # Exact Poisson averages using the known first-event and all-event formulas.
    mean_emissions = 10.0
    probability = 0.1
    low, high = 0.01, 0.04
    emission_survival = first_event_survival(mean_emissions, probability)
    click_survival = [first_event_survival(f * mean_emissions, probability) for f in (low, high)]
    click_ratio = click_survival[1] / click_survival[0]
    assert click_ratio < 1.0
    click_probabilities = [-math.expm1(-f * mean_emissions) for f in (low, high)]
    inferred_probability = (1.0 - click_ratio) / (
        click_probabilities[1] - click_ratio * click_probabilities[0]
    )
    assert math.isclose(inferred_probability, probability)
    for optical_decay_per_emission in (0.0, 0.002, 0.05):
        low_rate = low + optical_decay_per_emission
        high_rate = high + optical_decay_per_emission
        optimum = math.log(high_rate / low_rate) / (high - low)
        derivative = high_rate * math.exp(-high_rate * optimum) - low_rate * math.exp(
            -low_rate * optimum
        )
        assert math.isclose(derivative, 0.0, abs_tol=1e-15)
    negligible_decay_optimum = math.log(high / low) / (high - low)
    assert math.isclose(negligible_decay_optimum, 46.21, abs_tol=0.005)
    assert math.isclose(
        math.exp(-low * negligible_decay_optimum) - math.exp(-high * negligible_decay_optimum),
        0.47247,
        abs_tol=5e-6,
    )

    def exact_average(mean, per_trial_survival):
        terms = (
            math.exp(-mean) * mean**count / math.factorial(count) * per_trial_survival(count)
            for count in range(100)
        )
        return math.fsum(terms)

    for fraction, survival in zip((low, high), click_survival):
        assert math.isclose(
            survival,
            exact_average(fraction * mean_emissions, lambda n: 1.0 if n == 0 else 1.0 - probability),
        )
        assert math.isclose(
            math.exp(-fraction * mean_emissions * probability),
            exact_average(fraction * mean_emissions, lambda n: (1.0 - probability) ** n),
        )
        # Condition on no reported click. Unreported emissions remain Poisson.
        conditional_emission_survival = first_event_survival(
            (1.0 - fraction) * mean_emissions, probability
        )
        no_click_weight = math.exp(-fraction * mean_emissions)
        assert math.isclose(
            no_click_weight * conditional_emission_survival
            + (1.0 - no_click_weight) * (1.0 - probability),
            emission_survival,
        )
    print(f"Example first-click visibility ratio, high/low: {click_ratio:.6f}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, nargs="?")
    args = parser.parse_args()
    rows = source_rows(args.archive)
    present = refit(rows, "case-i")
    absent = refit(rows, "case-ii")
    band_t, edge_a, edge_b = series(
        rows, "case-i_fill_x", "case-i_fill_bottom_y", "case-i_fill_top_y"
    )
    band = sorted((curve_rate(band_t, edge_a), curve_rate(band_t, edge_b)))
    np.testing.assert_allclose(present, [451.47, 456.80, 457.38], atol=0.02)
    np.testing.assert_allclose(absent, [404.37, 403.57, 403.55], atol=0.02)
    np.testing.assert_allclose(band, [367.01, 569.14], atol=0.02)
    for label, present_rate, absent_rate in zip(
        ("Published curves", "Weighted, fixed anchor", "Weighted, free anchor"), present, absent
    ):
        print(f"{label}: present {present_rate:.2f}/s, absent {absent_rate:.2f}/s")
    print(f"Present-ion calibration band slopes: {band[0]:.2f} to {band[1]:.2f}/s")
    verify_timing()


if __name__ == "__main__":
    main()
