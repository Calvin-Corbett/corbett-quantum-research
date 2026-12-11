"""Decode Burenkov et al. Fig. 2 and check a coherent-reference counter test.

Run with NumPy and PyMuPDF, using the APS accepted-manuscript PDF.
"""

import argparse
from hashlib import sha256
from math import sqrt
from pathlib import Path

import fitz
import numpy as np


PDF_SHA256 = "752dc59684d03ed328bbe7e1b8d6ca039e4d7ce862a5acad2507585bd6ee70e8"
IMAGE_SIZE = 128
COMPONENT_MARGIN = 0.0031


def decode_images(pdf):
    if sha256(pdf.read_bytes()).hexdigest() != PDF_SHA256:
        raise ValueError("Use the documented accepted manuscript version")
    with fitz.open(pdf) as document:
        pixels = [draw for draw in document[3].get_drawings() if draw["fill"] is not None]
    pixel_count = IMAGE_SIZE**2
    assert len(pixels) == 3 * pixel_count
    colors = []
    for start in range(0, len(pixels), pixel_count):
        panel = pixels[start : start + pixel_count]
        assert all(len(path["items"]) == 1 and path["items"][0][0] == "re" for path in panel)
        x = np.array([path["rect"].x0 for path in panel]).reshape(IMAGE_SIZE, IMAGE_SIZE)
        y = np.array([path["rect"].y0 for path in panel]).reshape(IMAGE_SIZE, IMAGE_SIZE)
        np.testing.assert_allclose(np.ptp(x, axis=0), 0, atol=0.002)
        np.testing.assert_allclose(np.ptp(y, axis=1), 0, atol=0.002)
        np.testing.assert_allclose(np.diff(x, axis=1), 1.15, atol=0.004)
        np.testing.assert_allclose(np.diff(y, axis=0), -1.15, atol=0.004)
        rgb = np.array([path["fill"] for path in panel])
        assert np.max(np.abs(255*rgb - np.rint(255*rgb))) < 0.005
        red, green, blue = rgb.T
        colors.append(np.column_stack((1 - (red+green+blue)/2, (red+green-blue)/2,
                                       (green+blue-red)/2, (red+blue-green)/2)))
    assert min(panel.min() for panel in colors) >= -COMPONENT_MARGIN
    return colors


def summarize_panel(scores, truth, label):
    winner = scores.argmax(axis=1)
    confidence = scores.max(axis=1)
    ordered = np.sort(scores, axis=1)
    certain_winner = ordered[:, -1] - ordered[:, -2] > 2*COMPONENT_MARGIN
    in_band = (certain_winner & (confidence >= 0.90+COMPONENT_MARGIN)
               & (confidence < 0.95-COMPONENT_MARGIN))
    correct = winner == truth
    score_true = scores[np.arange(len(truth)), truth]
    confusion = np.bincount(4*truth + winner, minlength=16).reshape(4, 4)
    print(f"{label}: confidence {confidence.mean():.6f}; observed accuracy {correct.mean():.6f}; "
          f"average true-state score {score_true.mean():.6f}")
    print(f"  Unambiguous PDF winners {certain_winner.sum():,}; protected 0.90-0.95 bin {in_band.sum():,}; "
          f"confidence {confidence[in_band].mean():.6f}; accuracy {correct[in_band].mean():.6f}")
    print(f"  Mean score vector {scores.mean(axis=0)}")
    print(f"  Confusion counts\n{confusion}")
    return confusion


def phase_checks():
    rng = np.random.default_rng(20261212)
    for _ in range(500):
        amplitude = rng.normal(size=(5, 2)) + 1j*rng.normal(size=(5, 2))
        dark = rng.uniform(0, 2)
        attenuation = rng.uniform(0, 1)
        population = rng.uniform(0.01, 0.99)
        phase = rng.uniform(0, 2*np.pi)
        wave = np.array([sqrt(population), np.exp(1j*phase)*sqrt(1-population)])
        rho = np.outer(wave, wave.conj())
        rho[0, 1] *= attenuation
        rho[1, 0] *= attenuation
        for pair in amplitude:
            jump = np.diag(pair)
            rho = jump @ rho @ jump.conj().T + dark*rho
        rho /= np.trace(rho)
        diagonal = np.array([population, 1-population]) * np.prod(np.abs(amplitude)**2+dark, axis=0)
        diagonal /= diagonal.sum()
        factor = np.abs(amplitude[:, 0]*amplitude[:, 1].conj()+dark)
        factor /= np.sqrt(np.prod(np.abs(amplitude)**2+dark, axis=1))
        expected = 2*sqrt(diagonal.prod()) * attenuation * factor.prod()
        np.testing.assert_allclose(2*abs(rho[0, 1]), expected, atol=1e-14)
        np.testing.assert_allclose(np.diag(rho), diagonal, atol=1e-14)
        assert np.linalg.eigvalsh(rho)[0] > -1e-13


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paper", type=Path)
    args = parser.parse_args()
    prepared, experiment, simulated = decode_images(args.paper)
    truth = prepared.argmax(axis=1)
    np.testing.assert_array_equal(np.bincount(truth), [4096]*4)
    counts = summarize_panel(experiment, truth, "Experimental reconstruction")
    summarize_panel(simulated, truth, "Simulated homodyne reconstruction")
    probability = counts / counts.sum(axis=1, keepdims=True)
    overlap = np.sqrt(probability) @ np.sqrt(probability).T
    phase = np.arange(4)*np.pi/2
    loss = np.exp(-(1-0.745)*2.68*(1-np.cos(phase[:, None]-phase[None, :])))
    for left, right in ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)):
        print(f"Pair {left},{right}: decision-only overlap {overlap[left, right]:.6f}, "
              f"ceiling with optical-loss model {(overlap*loss)[left, right]:.6f}")
    phase_checks()
    print("500 seeded masked-photon phase and diagonal-likelihood checks passed.")


if __name__ == "__main__":
    main()
