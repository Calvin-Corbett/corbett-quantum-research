"""Bound early spectral confinement using raw atomic-frequency-comb echo histograms."""

from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path

import numpy as np
from scipy.linalg import eigvalsh, toeplitz
from scipy.stats import beta

# The 1 ns trace has much less separation from the transmitted pulse.
HASHES = {
    5: "3a6065840cade8dd94381529ff004dcabcd90a4715bef2843c80962904f0d422",
    18: "14bd004fe1521a9b96a7d8ea7c330db13b6876652c203369c3d443e58f5b02f2",
    31: "417469aed3318ef4db8eb9c0f9a99fcae345f2facfae9f3964fd113e76830e86",
    56: "5c8151bfc5708f51000b788567e6ee44dbd71030535a2d3bf59b97a84be9a77e",
    68: "bf43468e255cd6e82baa21b1a0176f5aa4e6ea1f778e0d6b2e2e2bf4950105c1",
    81: "ee5373986d0ce07d274b82c64bad3231f62268fd70eec9a3003040d223def8ca",
    94: "ab81a3de45f656404b0ce5ec0bf210fb9b8ead6de3b155a7d1622794e0634522",
}
BIN_NS = 0.080
HALF_BIN_NS = 0.041  # Includes rounding of the stored bin coordinate.
WINDOWS_NS = (0.8, 1.2, 1.6, 2.0)
TOOTH_COUNTS = (1, 8, 16, 32, 64)
ALPHA = 0.05


def window_matrix(tooth_count, relative_width):
    """The probability operator for a centered interval in one comb period."""
    kernel = relative_width * np.sinc(relative_width * np.arange(tooth_count))
    return toeplitz(kernel)


def max_window_fraction(tooth_count, relative_width):
    last = tooth_count - 1
    return eigvalsh(
        window_matrix(tooth_count, relative_width), subset_by_index=[last, last]
    )[0]


def maximum_harmonic(tooth_count, lag):
    """Numerical radius of the lag-shift operator on the comb."""
    chain = (tooth_count + lag - 1) // lag
    return np.cos(np.pi / (chain + 1))


def cosine_lower_for_bins(centers, period_ns, lag, whole_period):
    frequency = 2 * np.pi * lag / period_ns
    left, right = frequency * (centers - HALF_BIN_NS), frequency * (centers + HALF_BIN_NS)
    includes_minimum = np.ceil((left - np.pi) / (2 * np.pi)) <= np.floor(
        (right - np.pi) / (2 * np.pi)
    )
    result = np.where(includes_minimum, -1, np.minimum(np.cos(left), np.cos(right)))
    result[~whole_period] = np.minimum(0, result[~whole_period])
    return result


def prepare_histogram(file, period):
    if sha256(file.read_bytes()).hexdigest() != HASHES[period]:
        raise ValueError(f"Archive checksum mismatch for {file.name}")
    x, counts = np.loadtxt(file).T
    assert np.all(counts >= 0) and np.all(counts == counts.astype(int))
    # Prompt is the strongest bin in the transmitted-pulse region. The echo
    # window is offset by the labeled delay, without fitting the echo peak.
    prompt_region = x * BIN_NS < (41.6 if period == 5 else 49)
    prompt = x[prompt_region][counts[prompt_region].argmax()]
    centers = (x - prompt) * BIN_NS - period
    overlaps = np.abs(centers) < period / 2 + HALF_BIN_NS
    return centers[overlaps], counts[overlaps].astype(int)


def confinement_bound(signal_lower, selected_limit, full_limit):
    if full_limit - selected_limit <= 1e-12:
        return 1.0
    return float(np.clip((full_limit - signal_lower) / (full_limit - selected_limit), 0, 1))


def analyze(file, period, per_test_alpha):
    centers, counts = prepare_histogram(file, period)
    count = counts.sum()
    tooth_count = 6 * period
    whole_period = np.abs(centers) + HALF_BIN_NS <= period / 2
    interval_upper = {tooth: (1.0, None) for tooth in TOOTH_COUNTS if tooth < tooth_count}
    harmonic_upper = {}
    best = {}
    for width in WINDOWS_NS:
        hits = counts[np.abs(centers) + HALF_BIN_NS <= width / 2].sum()
        lower = beta.ppf(per_test_alpha, hits, count - hits + 1) if hits else 0.0
        full_limit = max_window_fraction(tooth_count, width / period)
        for group in interval_upper:
            limit = max_window_fraction(group, width / period)
            bound = confinement_bound(lower, limit, full_limit)
            if bound < interval_upper[group][0]:
                interval_upper[group] = (bound, width)
        best[width] = (hits, lower)

    for group in interval_upper:
        estimator = cosine_lower_for_bins(centers, period, group, whole_period)
        observed = np.average(estimator, weights=counts)
        lower = max(0.0, observed - np.sqrt(2 * np.log(1 / per_test_alpha) / count))
        full_limit = maximum_harmonic(tooth_count, group)
        harmonic_upper[group] = confinement_bound(lower, 0, full_limit)
    return count, interval_upper, harmonic_upper, best


def verify_kernels():
    rng = np.random.default_rng(218)
    sample_count = 24000
    for _ in range(24):
        tooth_count = int(rng.integers(3, 21))
        width = rng.uniform(0.02, 0.8)
        phase = rng.uniform(-np.pi, np.pi)
        times = phase / (2 * np.pi) + width * ((np.arange(sample_count) + 0.5) / sample_count - 0.5)
        amplitude = rng.normal(size=tooth_count) + 1j * rng.normal(size=tooth_count)
        amplitude /= np.linalg.norm(amplitude)
        fourier = np.exp(2j * np.pi * times[:, None] * np.arange(tooth_count))
        quadrature = width * np.mean(np.abs(fourier @ amplitude)**2)
        rotated = amplitude * np.exp(1j * phase * np.arange(tooth_count))
        expected = np.vdot(rotated, window_matrix(tooth_count, width) @ rotated).real
        np.testing.assert_allclose(quadrature, expected, rtol=4e-7)
        lag = int(rng.integers(1, tooth_count))
        shift = np.eye(tooth_count, k=lag)
        eigen = eigvalsh((shift + shift.T) / 2)[-1]
        np.testing.assert_allclose(eigen, maximum_harmonic(tooth_count, lag), atol=2e-14)
    print("24 direct window integrals and 24 lag-shift maxima verified.")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="Directory containing the fig3raw files")
    args = parser.parse_args()
    verify_kernels()
    per_test_alpha = ALPHA / (len(HASHES) * (len(WINDOWS_NS) + len(TOOTH_COUNTS)))
    for period in HASHES:
        file = args.folder / f"{period}ns.txt"
        count, intervals, harmonics, gates = analyze(file, period, per_test_alpha)
        print(f"{period} ns, {count} counts; upper bounds for window / harmonic:")
        for group, (limit, width) in intervals.items():
            print(f"  {group:2} teeth: {limit:.5f} / {harmonics[group]:.5f}; gate {width}")
        if period == 94:
            for width, (hits, lower) in gates.items():
                print(f"  Window {width:.1f} ns: {hits} counts, lower fraction {lower:.6f}")
            width = 2.0
            _, lower = gates[width]
            kappa = 1.1
            adjusted = lower / (kappa - (kappa - 1) * lower)
            cap = confinement_bound(adjusted, width / period,
                                    max_window_fraction(6 * period, width / period))
            print(f"  One tooth with hypothetical 10% gain ratio: {cap:.5f}")


if __name__ == "__main__":
    main()
