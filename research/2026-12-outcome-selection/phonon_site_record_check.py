"""Audit information in a phonon record and refit the archived readout controls."""

import argparse
import hashlib
import io
import math
from pathlib import Path
from zipfile import ZipFile

import numpy as np
from scipy.optimize import brentq, curve_fit, minimize, minimize_scalar
from scipy.stats import binom


ARCHIVE_MD5 = "dfabdd5fdd2e5dd81dc1e5e24a6402de"
INJECTION_ARCHIVE_MD5 = "422d3851cee8dd0c514787a17c4a573b"
LOCATIONS = (
    ("A", "20230328", "mov002", 10),
    ("B", "20230412", "mov003", 1),
    ("C", "20230322", "mov001", 500),
)


def overlap(prob_left, prob_right):
    return np.sqrt(prob_left * prob_right) + np.sqrt((1 - prob_left) * (1 - prob_right))


def poisson_overlap(left, right):
    return np.exp(-np.sum(np.square(np.sqrt(left) - np.sqrt(right))) / 2)


def minimum_unselected(left, right, contrast):
    overlap_max = np.sqrt(left * right).sum()
    if contrast < 0 or contrast > overlap_max + 1e-14:
        raise ValueError("Contrast exceeds the record overlap")
    small = np.minimum(left, right)
    large = np.maximum(left, right)
    if contrast <= small.sum():
        return contrast
    shared = small > 0
    small, large = small[shared], large[shared]
    if math.isclose(contrast, overlap_max, abs_tol=1e-14, rel_tol=0):
        return (small.sum() + large.sum()) / 2
    max_ratio = np.sqrt(np.max(large / small))

    def allowed_contrast(ratio):
        return np.sqrt(small * np.minimum(large, ratio**2 * small)).sum()

    ratio = brentq(lambda value: allowed_contrast(value) - contrast, 1, max_ratio)
    return (small.sum() + np.minimum(large, ratio**2 * small).sum()) / 2


def verify_selection_bound():
    left = np.array([0.95, 0.05])
    right = left[::-1]
    assert math.isclose(minimum_unselected(left, right, 0.05), 0.05)
    assert math.isclose(minimum_unselected(left, right, 0.4), 0.85)
    assert math.isclose(minimum_unselected(left, right, np.sqrt(left * right).sum()), 1)
    rng = np.random.default_rng(20261211)
    for _ in range(24):
        left = rng.dirichlet([2, 2, 2])
        right = rng.dirichlet([2, 2, 2])
        overlap_max = np.sqrt(left * right).sum()
        shared = np.minimum(left, right).sum()
        contrast = rng.uniform(shared, overlap_max)
        bound = minimum_unselected(left, right, contrast)
        observed = np.concatenate((left, right))
        result = minimize(
            lambda weights: weights.sum() / 2,
            observed,
            method="SLSQP",
            bounds=[(0, cap) for cap in observed],
            constraints=[{
                "type": "ineq",
                "fun": lambda weights: np.sqrt(weights[:3] * weights[3:]).sum() - contrast,
            }],
            options={"ftol": 1e-11},
        )
        assert result.success, result.message
        assert math.isclose(result.fun, bound, abs_tol=1e-7)
    print("The selected-fraction example attains 0.15. The bound matches 24 numerical optimizations.")


def verify_sensor_array():
    left = np.array([0.75, 0.25])
    right = np.array([0.25, 0.75])
    common_energy_overlap = np.sqrt(left * right).sum()
    assert math.isclose(common_energy_overlap, math.sqrt(3) / 2)
    outcomes = np.arange(21)
    for count in (0, 1, 2, 10, 20):
        slots = outcomes[:count + 1]
        actual = np.sqrt(binom.pmf(slots, count, left[0]) * binom.pmf(slots, count, right[0]))
        assert math.isclose(actual.sum(), common_energy_overlap**count)

    left_mean = 20 * left
    optimum = minimize_scalar(
        lambda scale: -poisson_overlap(left_mean, scale * right), bounds=(0, 60), method="bounded"
    )
    assert optimum.success and math.isclose(optimum.x, 15, abs_tol=1e-5)
    assert math.isclose(-optimum.fun, math.exp(-2.5))
    print(
        f"Array example: one count {common_energy_overlap:.6f}, "
        f"20 fixed counts {common_energy_overlap**20:.6f}, "
        f"20 expected counts {poisson_overlap(left_mean, 20 * right):.6f}, "
        f"maximized over other intensity {-optimum.fun:.6f}."
    )


def exponential(time_us, offset, amplitude, lifetime_us):
    return offset + amplitude * np.exp(-time_us / lifetime_us)


def best_binary_wait(slow, fast):
    rate_slow, rate_fast = 1 / slow, 1 / fast
    return math.log(rate_fast / rate_slow) / (rate_fast - rate_slow)


def compare_lifetimes(slow, fast, wait):
    slow_survival = math.exp(-wait / slow)
    fast_survival = math.exp(-wait / fast)
    guess = (1 + abs(slow_survival - fast_survival)) / 2
    coherence_limit = overlap(slow_survival, fast_survival)
    return guess, coherence_limit


def timed_decay_overlap(left_lifetime, right_lifetime, deadline):
    rate_left, rate_right = 1 / left_lifetime, 1 / right_lifetime
    average_rate = (rate_left + rate_right) / 2
    silent = math.exp(-average_rate * deadline)
    return silent + (1 - silent) * math.sqrt(rate_left * rate_right) / average_rate


def fit_reads(archive, date, position, power):
    import h5py

    lifetimes = []
    for repetition in range(10):
        name = f"raw_data/figure2/{date}_T1-CW_{position}_{power}nW_{repetition}.h5"
        with h5py.File(io.BytesIO(archive.read(name)), "r") as source:
            table = source["df/table"]
            assert b"VTime" in table.attrs["values_block_0_kind"]
            assert b"VI" in table.attrs["values_block_1_kind"]
            assert b"VQ" in table.attrs["values_block_1_kind"]
            record = table[()]
        time_us = record["values_block_0"][:, 0].astype(float) / 1000
        in_phase, quadrature = record["values_block_1"][:, :2].T
        amplitude = 1000 * np.hypot(in_phase, quadrature)
        asymptote = np.median(amplitude[len(amplitude) * 4 // 5:])
        fit, _ = curve_fit(
            exponential,
            time_us,
            amplitude,
            p0=(asymptote, amplitude[0] - asymptote, 5),
            bounds=([-np.inf, -np.inf, 0.01], [np.inf, np.inf, 500]),
        )
        lifetimes.append(fit[2])
    return np.asarray(lifetimes)


def check_archive(path):
    with path.open("rb") as stream:
        assert hashlib.file_digest(stream, "md5").hexdigest() == ARCHIVE_MD5
    with ZipFile(path) as archive:
        equal_power = {}
        matched_response = {}
        for label, date, position, matched_power in LOCATIONS:
            responses = {
                power: fit_reads(archive, date, position, power)
                for power in sorted({1, matched_power})
            }
            equal_power[label] = responses[1].mean()
            matched_response[label] = responses[matched_power].mean()
            for power, lifetimes in responses.items():
                print(
                    f"{label} at {power} nW: mean lifetime {lifetimes.mean():.4f} us, "
                    f"between-trace SD {lifetimes.std(ddof=1):.4f} us"
                )

    slow, fast = equal_power["C"], equal_power["B"]
    wait = best_binary_wait(slow, fast)
    guess, cap = compare_lifetimes(slow, fast, wait)
    assert timed_decay_overlap(slow, fast, wait) <= cap
    print(
        f"B versus C at 1 nW: optimal binary wait {wait:.4f} us, "
        f"guess {guess:.6f}, snapshot overlap {cap:.6f}, "
        f"timed overlap {timed_decay_overlap(slow, fast, wait):.6f}, "
        f"long-time timed overlap {timed_decay_overlap(slow, fast, math.inf):.6f}."
    )
    survivals = np.exp(-wait / np.array([slow, fast]))
    records = np.column_stack([survivals, 1 - survivals])
    limit = 1 - minimum_unselected(records[0], records[1], 0.60)
    print(f"With those calibrations, a hypothetical 0.60 echo bounds selection by {limit:.6f}.")
    slow, fast = max(matched_response.values()), min(matched_response.values())
    guess, cap = compare_lifetimes(slow, fast, best_binary_wait(slow, fast))
    print(f"Power-compensated three-site control: strongest ideal binary guess {guess:.6f}, overlap {cap:.6f}.")


def check_injection_archive(path):
    with path.open("rb") as stream:
        assert hashlib.file_digest(stream, "md5").hexdigest() == INJECTION_ARCHIVE_MD5
    with ZipFile(path) as archive, archive.open("Figure2a.dat") as file:
        data = np.genfromtxt(file, delimiter=",", skip_header=1)
    copper = data[np.isfinite(data[:, 1]), :3]
    bare = data[np.isfinite(data[:, 5]), 4:7]
    peak = bare[np.argmax(bare[:, 1])]
    copper_at_peak = copper[np.isclose(copper[:, 0], peak[0], rtol=0, atol=1e-10)]
    assert len(copper_at_peak) == 1 and peak[0] == 32
    ratio = peak[1] / copper_at_peak[0, 1]
    print(
        f"Separate injection control: non-Cu peak {peak[1]:.6f}/us at {peak[0]:.1f} us, "
        f"Cu response then {copper_at_peak[0, 1]:.6f}/us, rate ratio {ratio:.3f}."
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", nargs="?", type=Path)
    parser.add_argument("--injection", type=Path)
    args = parser.parse_args()
    verify_selection_bound()
    verify_sensor_array()
    if args.archive:
        check_archive(args.archive)
    if args.injection:
        check_injection_archive(args.injection)
