"""Verify the published count audit and continuum-selector calculations."""

import argparse
from hashlib import sha256
from math import cos, isclose, pi, sqrt
from pathlib import Path

from openpyxl import load_workbook


FIGURE_4_HASH = "cafe32be93a299563553a980cfcb15c5740e34b7a6e799e9a043b90e7c111dc3"
REFERENCE_HASH = "a0f5850f39314e772fc4fe421b811a55110a6a5e8def4b72f2cae07d169703b8"


def read_counts(workbook, sheet_name):
    rows = list(workbook[sheet_name].values)
    assert len(rows) == 256 and all(len(row) == 256 for row in rows)
    counts = [value for row in rows for value in row]
    assert all(isinstance(value, int) for value in counts)
    return sum(counts), sum(value < 0 for value in counts)


def check_counts(figure_path, reference_path):
    assert sha256(figure_path.read_bytes()).hexdigest() == FIGURE_4_HASH
    assert sha256(reference_path.read_bytes()).hexdigest() == REFERENCE_HASH
    with figure_path.open("rb") as figure_file, reference_path.open("rb") as reference_file:
        figure = load_workbook(figure_file, read_only=True, data_only=True)
        reference = load_workbook(reference_file, read_only=True, data_only=True)
        for basis, flat_id, mixed_id, expected in (
            ("Position", "a", "c", (104625, 3232, 104744, 30575, 9392)),
            ("Momentum", "b", "d", (104439, 5145, 100811, 35018, 6643)),
        ):
            same, negatives = read_counts(figure, f"Fig4b {basis}")
            flat_raw, _ = read_counts(reference, f"Ext. Fig. 2{flat_id}")
            flat_false, _ = read_counts(reference, f"Ext. Fig. 2{flat_id} fc")
            mixed_raw, _ = read_counts(reference, f"Ext. Fig. 2{mixed_id}")
            mixed_false, _ = read_counts(reference, f"Ext. Fig. 2{mixed_id} fc")
            flat, mixed = flat_raw - flat_false, mixed_raw - mixed_false
            assert (same, negatives, flat, mixed, mixed_false) == expected
            print(
                f"{basis}: same {same:,}, negative pixels {negatives:,}, "
                f"no grating {flat:,}, mixed {mixed:,}, "
                f"mixed false fraction {mixed_false / mixed_raw:.2%}"
            )
        figure.close()
        reference.close()


def moments(points):
    mean = sum(value * mass for value, mass in points)
    variance = sum((value - mean) ** 2 * mass for value, mass in points)
    return mean, variance


def check_fraction():
    position_width, momentum_width = 1.164, 0.487
    position_var, momentum_var = position_width**2, momentum_width**2
    bound = sqrt(position_var * momentum_var)
    ratio = sqrt(position_var / momentum_var)
    assert round(position_var * momentum_var, 3) == 0.321
    for fraction in (0.0, 0.3, 0.5, bound - 1e-6):
        residual_scale = (bound - fraction) / (1 - fraction)
        assert 0 < residual_scale < 1
        centered_mixture_scale = fraction + (1 - fraction) * residual_scale
        assert isclose(centered_mixture_scale * ratio, position_var)
        assert isclose(centered_mixture_scale / ratio, momentum_var)
    print(f"Complete-record fraction limits from the fits: {sqrt(0.321):.3f}, {sqrt(0.529):.3f}")


def check_periodic_ambiguity():
    period = 38.5 / 9.50
    shift = 5 * period
    tail_mass = 0.01
    shift_law = [(0, 1 - tail_mass), (-shift, tail_mass / 2), (shift, tail_mass / 2)]
    error_law = [(-1.5, 0.25), (0, 0.5), (1, 0.25)]
    broadened = [
        (error + offset, error_mass * offset_mass)
        for error, error_mass in error_law
        for offset, offset_mass in shift_law
    ]

    def transmitted(center, distribution):
        return sum(
            mass * (0.5 + 0.35 * cos(2 * pi * (center - offset) / period))
            for offset, mass in distribution
        )

    for step in range(-100, 101):
        center = step * period / 19
        assert isclose(transmitted(center, error_law), transmitted(center, broadened))
    mean, variance = moments(error_law)
    new_mean, new_variance = moments(broadened)
    assert isclose(new_mean, mean)
    assert isclose(new_variance - variance, tail_mass * shift**2)
    raised_product = (1.164**2 + tail_mass * shift**2) * 0.487**2
    assert raised_product > 1
    print(f"Ideal grating ambiguity: +{tail_mass * shift**2:.2f} um^2, product {raised_product:.3f}")


def check_slit():
    # A non-Gaussian pair law with three outcomes and nonzero error mean.
    true_errors = [(-2.1, 0.2), (0.3, 0.65), (3.0, 0.15)]
    width, samples = 0.85, 1001
    # Uniform midpoint quadrature over the slit center offset.
    centers = [width * ((index + 0.5) / samples - 0.5) for index in range(samples)]
    scan_errors = [
        (error + center, mass / samples)
        for error, mass in true_errors
        for center in centers
    ]
    mean, variance = moments(true_errors)
    scan_mean, scan_variance = moments(scan_errors)
    assert isclose(mean, scan_mean, abs_tol=1e-12)
    assert isclose(scan_variance - variance, width**2 / 12, abs_tol=1e-7)
    print(f"Full slit scan broadening: {scan_variance - variance:.6f} (width squared / 12)")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("figure_4", type=Path)
    parser.add_argument("extended_figure_2", type=Path)
    args = parser.parse_args()
    check_counts(args.figure_4, args.extended_figure_2)
    check_fraction()
    check_periodic_ambiguity()
    check_slit()
