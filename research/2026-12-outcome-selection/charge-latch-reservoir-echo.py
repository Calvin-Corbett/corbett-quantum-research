"""Audit archived charge-latch records and verify coherent recovery through a reservoir mode."""

import argparse
import hashlib
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.optimize import curve_fit


SOURCE_MD5 = "7870f0264e717e46a7dd0292d31cf72a"


def decode_histogram(centers, density, shots):
    width = np.diff(centers)[0]
    if not np.allclose(np.diff(centers), width):
        raise ValueError("Expected uniformly spaced histogram centers")
    exact = width * density * shots
    counts = np.rint(exact).astype(int)
    if not np.allclose(exact, counts, atol=1e-7) or counts.sum() != shots:
        raise ValueError("The density does not reconstruct the expected number of shots")
    return counts, width


def gaussian_mixture(x, low_weight, high_weight, low, low_width, high, high_width):
    low_gaussian = np.exp(-0.5 * ((x - low) / low_width)**2) / low_width
    high_gaussian = np.exp(-0.5 * ((x - high) / high_width)**2) / high_width
    return (low_weight * low_gaussian + high_weight * high_gaussian) / np.sqrt(2 * np.pi)


def audit_data(path):
    import h5py

    if hashlib.md5(path.read_bytes()).hexdigest() != SOURCE_MD5:
        raise ValueError("Unexpected version of the source archive")
    with h5py.File(path) as data:
        examples = data["Figure 2/Fig. 2d/Data"][()]
        analog = data["Figure 2/Fig. 2e/Data"][()]
        density_fit = data["Figure 2/Fig. 2e/Fit"][()]
        reset = data["Figure 2/Fig. 2g/Data"][()]

    time, zero, pulsed, unpulsed = [examples[key] for key in examples.dtype.names]
    stable = (time >= 1.9) & (time <= 2.1)
    later = time >= 2.6
    print(f"Three example trace means at 1.9-2.1 ms: "
          f"{zero[stable].mean():.2f}, {pulsed[stable].mean():.2f}, {unpulsed[stable].mean():.2f} pA")
    print(f"Three example trace means at 2.6-2.9 ms: "
          f"{zero[later].mean():.2f}, {pulsed[later].mean():.2f}, {unpulsed[later].mean():.2f} pA")

    x, y = [analog[key] for key in analog.dtype.names]
    counts, width = decode_histogram(x, y, 1000)
    fit_x, fit_y = [density_fit[key] for key in density_fit.dtype.names]
    params, _ = curve_fit(
        gaussian_mixture, fit_x, fit_y, p0=(0.36, 0.64, 211, 1.7, 229, 2.0),
        bounds=([0.0, 0.0, 206.0, 0.1, 223.0, 0.1], [1.0, 1.0, 219.0, 8.0, 239.0, 8.0])
    )
    _, _, low, low_width, high, high_width = params
    snr = (high - low) / np.sqrt((low_width**2 + high_width**2) / 2)
    between = (x - width / 2 >= 218.0) & (x + width / 2 <= 224.0)
    print(f"Fig. 2e: reconstructed {counts.sum()} shots, SNR={snr:.3f}, "
          f"{counts[between].sum()} shots in whole bins between 218 and 224 pA")
    bounds = (x[between].min() - width / 2, x[between].max() + width / 2)
    expected = 1000 * quad(lambda a: gaussian_mixture(a, *params), *bounds)[0]
    print(f"Gaussian fit expects {expected:.2f} shots in those bins")

    for prefix in ("With", "Without"):
        currents, density = [reset[key] for key in reset.dtype.names if key.startswith(prefix + " ")]
        counts, width = decode_histogram(currents, density, 1000)
        cutoff = 235.7
        assert not any(counts[(currents - width / 2 < cutoff) & (currents + width / 2 > cutoff)])
        initial = counts[currents > cutoff].sum()
        print(f"{prefix} reset: {initial}/{counts.sum()} high-current outcomes at 2 ms")


def recovered_contrast(no_transfer, phase_fraction, collected):
    return np.sqrt(no_transfer + (1 - no_transfer) * phase_fraction**2 * collected)


def verify_mode_recovery():
    rng = np.random.default_rng(511)
    for _ in range(128):
        p, retained, efficiency = rng.uniform(0.01, 0.99, size=3)
        first = -np.log((1 + p) / 2)
        second = -np.log(p) - first
        probability = np.array([1 - np.exp(-first), np.exp(-first) * (1 - np.exp(-second))])
        h_plus = np.sqrt(probability / (1 - p))
        h_minus = h_plus * [1, -1]
        assert np.isclose(np.vdot(h_plus, h_minus), 0)
        assert np.isclose(np.linalg.norm(h_plus), 1)
        for transfer_mode in (h_plus, h_minus):
            for receiver_mode in (h_plus, h_minus):
                mode_amplitude = np.sqrt(efficiency) * np.vdot(receiver_mode, transfer_mode)
                collected = abs(mode_amplitude)**2
                # Accessible basis: dark, bright, latched with a local hole,
                # and latched with a hole in the inaccessible environment.
                entangled = np.zeros((2, 4, 2))
                entangled[0, 0, 0] = 1
                entangled[1, 1, 0] = np.sqrt(p)
                entangled[1, 2, 0] = np.sqrt(1 - p) * mode_amplitude
                entangled[1, 3, 1] = np.sqrt((1 - p) * (1 - collected))
                reduced = np.einsum("rae,sbe->rasb", entangled, entangled) / 2
                # A mixture with a complete transfer measurement preserves
                # the two diagonal charge blocks and damps their cross terms.
                reduced[:, :2, :, 2:] *= retained
                reduced[:, 2:, :, :2] *= retained
                assert np.linalg.eigvalsh(reduced.reshape(8, 8)).min() >= -1e-12
                cross = 2 * reduced[0, :, 1, :]
                restored = np.linalg.svd(cross, compute_uv=False).sum()
                assert np.isclose(restored, recovered_contrast(p, retained, collected))
                if np.isclose(collected, 0):
                    assert np.isclose(restored, np.sqrt(p))
    p, efficiency = 0.20, 0.75
    print("Verified 128 equal-emission pulse pairs and 512 receiver configurations")
    print(f"Illustration: matched contrast={recovered_contrast(p, 1, efficiency):.3f}, "
          f"orthogonal or selected contrast={np.sqrt(p):.3f}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data", type=Path, nargs="?")
    args = parser.parse_args()
    verify_mode_recovery()
    if args.data:
        audit_data(args.data)


if __name__ == "__main__":
    main()
