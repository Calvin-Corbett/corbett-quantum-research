"""Bound an emission timestamp using a probe immune to receiver phase shifts.

Run on the archive from doi:10.5281/zenodo.20746542. Requires NumPy.
"""

import argparse
import hashlib
from pathlib import Path
from zipfile import ZipFile

import numpy as np

from microwave_emission_time_check import ARCHIVE_SHA256, normalized_trace


def tone_probe(width, frequency_mhz):
    """Windowed tone orthogonal to fixed 125 MHz pickup and its harmonics."""
    samples = np.arange(width)
    mode = np.hanning(width) * np.exp(2j * np.pi * frequency_mhz * samples / 1000)
    for residue in range(8):
        mode[residue::8] -= mode[residue::8].mean()
    return mode / np.linalg.norm(mode)


def spectral_envelope(mode, center_mhz, half_width_mhz, grid=1 << 19):
    """Upper-bound the spectral L1 norm and its portion outside a band."""
    frequency_mhz = np.fft.fftfreq(grid, d=.001)
    magnitude = np.abs(np.fft.fft(mode, grid))
    # Trapezoid error on |V| uses the integrated derivative bound
    # ||(|V|)'||_1 <= ||V'||_2. Center the sequence without changing |V|.
    centered_samples = np.arange(len(mode)) - len(mode) // 2
    margin = np.pi * np.linalg.norm(mode * centered_samples) / grid
    # Include the entire outer grid cell if any of it is outside the band.
    outside = abs(frequency_mhz - center_mhz) >= half_width_mhz - 500 / grid
    return magnitude.mean() + margin, magnitude[outside].sum() / grid + margin


def all_pass_demo(width=16):
    """Give a causal filter with identical amplitude gain and nonzero tails."""
    a = np.sqrt(1 - 1 / width)
    angle = np.linspace(-np.pi, np.pi, 4096)
    z_inverse = np.exp(-1j * angle)
    response = (z_inverse - a) / (1 - a * z_inverse)
    assert np.max(abs(abs(response) - 1)) < 1e-13
    delayed_fraction = (1 - a ** 2) * a ** (2 * (width - 1))
    impulse = np.r_[-a, (1 - a ** 2) * a ** np.arange(2000)]
    assert abs(np.sum(impulse[width:] ** 2) - delayed_fraction) < 1e-14
    return delayed_fraction


def verify_probes():
    mode = tone_probe(768, 60.7)
    periodic_pickup = np.exp(2j * np.pi * np.outer(np.arange(768), np.arange(8) / 8))
    assert np.max(abs(mode.conj() @ periodic_pickup)) < 1e-11
    bound, _ = spectral_envelope(mode, 60.7, 5)

    # Even adversarial, noncausal phase choices obey the bound. This is a
    # stronger numerical check than restricting to a causal filter family.
    rng = np.random.default_rng(20261211)
    grid = 4096
    spectrum = np.fft.fft(mode, grid)
    for _ in range(64):
        shifted = np.fft.ifft(spectrum * np.exp(1j * rng.uniform(-np.pi, np.pi, grid)))
        for width in (2, 4, 6, 16):
            power = abs(shifted) ** 2
            circular = np.r_[power, power[:width - 1]]
            local_norm = np.sqrt(np.max(np.convolve(circular, np.ones(width), mode="valid")))
            assert local_norm <= np.sqrt(width) * bound


def verify_clock_switch():
    """Recover chip-bin amplitudes under receiver echoes and fixed pickup."""
    grid = 2048
    bins = (slice(20, 36), slice(36, 52), slice(52, 68))
    field = np.zeros(grid, dtype=complex)
    for index, section in enumerate(bins):
        field[section] = np.exp(1j * index * .8) / (8 * np.sqrt(len(bins)))
    assert np.isclose(np.linalg.norm(field), .5)
    z_inverse = np.exp(-2j * np.pi * np.fft.fftfreq(grid))
    pole = np.sqrt(15 / 16)
    transfer = (z_inverse - pole) / (1 - pole * z_inverse)
    pickup = np.exp(2j * np.pi * np.arange(grid) / 8) / 100

    def receive(waveform):
        return np.fft.ifft(transfer * np.fft.fft(waveform)) + pickup

    received = receive(field)
    norm_sum = 0.
    for section in bins:
        shifted = field.copy()
        shifted[section] *= -1
        isolated = (received - receive(shifted)) / 2
        assert np.isclose(np.linalg.norm(isolated), np.linalg.norm(field[section]))
        norm_sum += np.linalg.norm(isolated)
    assert np.isclose(2 * norm_sum, np.sqrt(len(bins)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    args = parser.parse_args()
    with args.archive.open("rb") as file:
        if hashlib.file_digest(file, "sha256").hexdigest() != ARCHIVE_SHA256:
            parser.error("Archive hash differs from the verified source deposit.")
    verify_probes()
    verify_clock_switch()
    print(f"Flat-gain all-pass example, energy beyond 16 ns: {all_pass_demo():.5%}")
    with ZipFile(args.archive) as archive:
        for port, center in (("31 left", 60.7), ("32 right", 85.5)):
            received = normalized_trace(archive, port)
            for start, length in ((160, 768), (200, 768), (160, 640)):
                mode = tone_probe(length, center)
                signal = 2 * abs(np.vdot(mode, received[start:start + length]))
                beta, beta_out = spectral_envelope(mode, center, 5)
                maximum_width = (signal / beta) ** 2
                print(f"{port}, {start}:{start + length} ns, {center} MHz:")
                print(f"  observed {signal:.6f}, beta <= {beta:.6f}, beta_out <= {beta_out:.6f}")
                print(f"  excluded widths < {maximum_width:.4f} ns at unit gain")
                if start == 160 and length == 768:
                    width = 4 if port == "31 left" else 2
                    sharp_ceiling = np.sqrt(width) * beta
                    q_bound = (1 - signal) / (1 - sharp_ceiling)
                    max_gain = signal / sharp_ceiling
                    two_band_ceiling = np.sqrt(width) * (1.2 * beta + (3 - 1.2) * beta_out)
                    print(f"  {width} ns: sharp fraction <= {q_bound:.5f} at unit gain")
                    print(f"  excess survives uniform amplitude gain < {max_gain:.5f}x")
                    print(f"  ceiling for 1.2x in band and 3x outside: {two_band_ceiling:.6f}")
                    assert signal > two_band_ceiling


if __name__ == "__main__":
    main()
