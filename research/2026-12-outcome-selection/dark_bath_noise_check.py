"""Replay the optical ringdown and bound a constant force-noise contribution.

Usage: python dark-bath-noise_check.py PATH_TO_ZENODO_CSV_DIRECTORY
Source: https://zenodo.org/records/21905754
"""

import argparse
import hashlib
import math
from pathlib import Path

import numpy as np
from scipy.optimize import brentq, curve_fit


SOURCE_HASHES = {
    "Fig_3d_release-free.csv": "7445f6b89161d4b487f609522f81d720",
    "Fig_5e.csv": "970a005620927aaa7826052821a8cae4",
    "Fig_5f.csv": "dcff739d325494e9a6e15c7aae62a20b",
}


def read_tables(directory):
    tables = {}
    for name, expected in SOURCE_HASHES.items():
        path = directory / name
        assert hashlib.md5(path.read_bytes()).hexdigest() == expected, name
        tables[name] = np.loadtxt(path, delimiter=",", skiprows=1)
    return tables


def fit_decay(time, occupation, errors, offset):
    if offset:
        def model(time, amplitude, rate, base):
            return amplitude * np.exp(-rate * time) + base
        initial = [64, 4, 0.8]
    else:
        def model(time, amplitude, rate):
            return amplitude * np.exp(-rate * time)
        initial = [1, 4]
    parameters, covariance = curve_fit(model, time, occupation, p0=initial,
                                      sigma=errors, absolute_sigma=True, bounds=(0, np.inf))
    return parameters, np.sqrt(np.diag(covariance))


def dark_floor_interval(row, rate):
    repetition, initial, initial_lower, initial_upper, final, _, final_upper, *_ = row
    dark_interval = 1000 / repetition - 0.1
    surviving = math.exp(-rate * dark_interval)
    relaxed = -math.expm1(-rate * dark_interval)
    # The reported final value is asymptotic. With positive on-pulse damping
    # the state at switch-off lies between the initial and asymptotic values.
    switch_off_upper = max(initial + initial_upper, final + final_upper)
    floor_lower = (initial - initial_lower - surviving * switch_off_upper) / relaxed
    floor_upper = (initial + initial_upper) / relaxed
    return max(0, floor_lower), floor_upper


def check_dynamics(tables):
    ringdown = tables["Fig_3d_release-free.csv"]
    p, errors = fit_decay(ringdown[:, 0] * 1e6, ringdown[:, 1], ringdown[:, 2], False)
    print(f"Resonant dark ringdown: gamma/2pi={p[1] / (2 * math.pi):.5f} +/- "
          f"{errors[1] / (2 * math.pi):.5f} MHz")
    assert 0.65 < p[1] / (2 * math.pi) < 0.67

    # The source table says 'ns'; the published axis and pulse duration use us.
    pump_probe = tables["Fig_5f.csv"]
    p, errors = fit_decay(*pump_probe[:, :3].T, True)
    print(f"Pump-probe: gamma/2pi={p[1] / (2 * math.pi):.5f} MHz, "
          f"floor={p[2]:.4f} +/- {errors[2]:.4f}")
    assert 0.60 < p[1] / (2 * math.pi) < 0.62

    sweep = tables["Fig_5e.csv"]
    low = sweep[np.argmin(sweep[:, 0])]
    high = sweep[np.argmax(sweep[:, 0])]
    rate = 2 * math.pi * 0.66
    low_floor = dark_floor_interval(low, rate)
    high_floor = dark_floor_interval(high, rate)
    print(f"Required dark floor at {low[0]:.3f} kHz: [{low_floor[0]:.5f}, {low_floor[1]:.5f}]")
    print(f"Required dark floor at {high[0]:.3f} kHz: [{high_floor[0]:.5f}, {high_floor[1]:.5f}]")
    for trial_rate in (rate, 2 * math.pi * 0.55):
        assert dark_floor_interval(high, trial_rate)[0] - dark_floor_interval(low, trial_rate)[1] > 0.65

    def gap(rate):
        return dark_floor_interval(high, rate)[0] - dark_floor_interval(low, rate)[1]

    damping_ceiling = brentq(gap, 0.02, 2.0) / (2 * math.pi)
    assert 0.120 < damping_ceiling < 0.121
    white_ceiling = rate * 1e6 * low_floor[1]
    print(f"Common floor requires gamma/2pi <= {damping_ceiling:.5f} MHz; "
          f"constant symmetric heating <= {white_ceiling:.0f} quanta/s at nominal damping")


def dissipator(operator, density):
    norm = operator.conj().T @ operator
    return operator @ density @ operator.conj().T - (norm @ density + density @ norm) / 2


def check_noise_degeneracy():
    generator = np.random.default_rng(15335)
    for _ in range(500):
        dimension = int(generator.integers(3, 11))
        lowering = np.diag(np.sqrt(np.arange(1, dimension)), 1)
        raising = lowering.T
        matrix = generator.normal(size=(dimension, dimension)) + 1j * generator.normal(size=(dimension, dimension))
        density = matrix @ matrix.conj().T
        density /= np.trace(density)
        occupation, extra, damping = generator.uniform(0.1, 3, 3)
        down = dissipator(lowering, density)
        up = dissipator(raising, density)
        original = damping * ((occupation + 1) * down + occupation * up) + extra * (down + up)
        hotter = occupation + extra / damping
        assert np.allclose(original, damping * ((hotter + 1) * down + hotter * up))

    for _ in range(500):
        # Independent equilibrium baths contribute nonnegative damping. A
        # symmetric extra force adds equal up and down rates and zero damping.
        damping = generator.uniform(0.1, 3, 5)
        occupation = generator.uniform(0.05, 0.8, 5)
        extra = generator.uniform(0, 3)
        up = damping @ occupation + extra
        total_damping = damping.sum()
        assert max(0, up - 0.8 * total_damping) <= extra <= up - 0.05 * total_damping


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data_directory", type=Path)
    check_dynamics(read_tables(parser.parse_args().data_directory))
    check_noise_degeneracy()
    print("Verified 500 equal-generator examples and 500 passive-bath rate bounds.")


if __name__ == "__main__":
    main()
