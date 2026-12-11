"""Test emission-time declarations from the archived mean output quadratures.

Run with the publisher's repository.zip from doi:10.5281/zenodo.20746542.
Requires NumPy. Use one port at a time and filter each time bin independently.
"""

import argparse
import hashlib
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile

import numpy as np


ARCHIVE_SHA256 = "d4acd5cf231ce83b28cee6508d93fed2362d84824b57350e8310d418f66d58de"
PLANCK = 6.62607015e-34
SAMPLE_SECONDS = 1e-9
IMPEDANCE_OHMS = 50
# Data index, frequency in Hz, voltage gain, conservative extra gain in dB.
PORTS = {
    "31 left": (3, 7739291291, 20257.035000087893, 0.5),
    "32 right": (2, 7781385385, 13629.000595153633, 1.75),
}


def normalized_trace(archive, port):
    index, frequency, gain, extra_gain_db = PORTS[port]
    entry = (
        "Data/Figure 5/20250425_MMGA44_qubit_emission_steady_MM_single_flux_raw_check_"
        f"{index}.npz"
    )
    # The publisher serialized a dict as a NumPy object array. The entire
    # archive is verified against the pinned digest before opening this file.
    with np.load(BytesIO(archive.read(entry)), allow_pickle=True) as source:
        data = source["data"].item()
    quadratures = data["adc1_e"] + 1j * data["adc2_e"]
    scale = np.sqrt(SAMPLE_SECONDS / (IMPEDANCE_OHMS * PLANCK * frequency))
    # Use I+iQ directly. The figure notebook also multiplies this by 1+i.
    # Omitting that factor is conservative and gives half the signal energy.
    return quadratures[280:1480] * scale / (gain * 10 ** (extra_gain_db / 20))


def time_bin_amplitudes(trace, width, start, stop, guard=0):
    """Twice the coherence norm in each selected, orthogonal output window."""
    mhz = np.fft.fftfreq(width, d=0.001)
    clean_band = (mhz >= 10) & (mhz <= 100)
    return np.array([
        2 * np.linalg.norm(np.fft.fft(trace[t:t + width], norm="ortho")[clean_band])
        for t in range(start, stop - width + 1, width + guard)
    ])


def sharp_time_fraction(amplitudes):
    """Largest q with x in q B_1 + (1-q) B_2, for nonnegative x."""
    if amplitudes.sum() <= 1:
        return 1.0
    sorted_x = np.sort(amplitudes)[::-1]
    sums = np.cumsum(sorted_x)
    ranks = np.arange(1, len(amplitudes) + 1)
    lo, hi = 0.0, 1.0
    for _ in range(55):
        q = (lo + hi) / 2
        # The projection onto the l1 ball is max(x - cutoff, 0).
        cutoff = max(0, np.max((sums - q) / ranks))
        distance = np.linalg.norm(np.minimum(amplitudes, cutoff))
        if distance <= 1 - q:
            lo = q
        else:
            hi = q
    return lo


def verify_mode_projection():
    # The periodic electrical pickup in the paper has lines at n*125 MHz.
    # Window-local Fourier projections with width divisible by eight reject it
    # exactly. They also cannot create a mean in any window with zero input.
    samples = np.arange(1200)
    pickup = np.exp(2j * np.pi * np.outer(samples, np.arange(8) / 8)).sum(axis=1)
    for width in (16, 24, 32):
        assert max(time_bin_amplitudes(pickup, width, 160, 1120)) < 2e-11
    pulse = np.zeros(1200, dtype=complex)
    pulse[200:216] = np.exp(2j * np.pi * np.arange(16) / 16)
    assert np.count_nonzero(time_bin_amplitudes(pulse, 16, 200, 1120)) == 1

    # Uniform x makes the l1 witness and the distance calculation coincide.
    for width in (2, 3, 16, 57):
        for q in (0.0, 0.25, 0.75, 1.0):
            x = np.full(width, q / width + (1 - q) / np.sqrt(width))
            assert abs(sharp_time_fraction(x) - q) < 1e-12


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("archive", type=Path, help="published repository.zip")
    args = cli.parse_args()
    with args.archive.open("rb") as file:
        if hashlib.file_digest(file, "sha256").hexdigest() != ARCHIVE_SHA256:
            cli.error("The archive hash differs from the verified source deposit.")
    verify_mode_projection()
    with ZipFile(args.archive) as archive:
        for port in PORTS:
            trace = normalized_trace(archive, port)
            for width, start, stop, guard in (
                (16, 200, 1120, 0), (24, 200, 1120, 0),
                (16, 160, 1000, 8), (16, 1120, 1200, 0),
            ):
                x = time_bin_amplitudes(trace, width, start, stop, guard)
                witness = x.sum()
                q = sharp_time_fraction(x)
                if witness > 1:
                    leakage_budget = (
                        np.sqrt(len(x) - 1) * witness - np.sqrt(len(x) - witness ** 2)
                    ) ** 2 / len(x) ** 2
                    error_budget = (witness - 1) / (2 * np.sqrt(len(x)))
                else:
                    leakage_budget = error_budget = 0.
                print(f"{port}, {width} ns, {start}:{stop} ns, guard {guard} ns,")
                print(f" {len(x)} bins, witness {witness:.5f}, sharp fraction <= {q:.5f},")
                print(f" additive norm margin {error_budget:.6f}, leakage {leakage_budget:.7f}")

            primary = time_bin_amplitudes(trace, 16, 200, 1120)
            expected = 1.44951 if port == "31 left" else 1.01345
            assert abs(primary.sum() - expected) < 0.00001
            assert time_bin_amplitudes(trace, 16, 1120, 1200).sum() < .02


if __name__ == "__main__":
    main()
