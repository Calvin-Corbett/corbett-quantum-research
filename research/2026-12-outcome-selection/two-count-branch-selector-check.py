"""Check a three-branch optical count law and a finite-error memory witness."""

import argparse
import hashlib
import re
import unicodedata
from pathlib import Path

import fitz
import numpy as np
from scipy.integrate import quad
from scipy.stats import poisson


PDF_SHA256 = "3f9b706ad090107f30e9307ef22d7f26e425cebc849bd842402f67f1a129275a"


def check_sector_and_eraser():
    phases = np.exp(2j * np.pi * np.arange(3) / 3)
    single = np.stack([np.ones(3), phases]) / np.sqrt(2)
    recombiner = np.stack([phases, -np.ones(3)], axis=1) / np.sqrt(3)
    intensities = abs(recombiner @ single)**2
    np.testing.assert_allclose(recombiner.conj().T @ recombiner, np.eye(2), atol=1e-15)
    np.testing.assert_allclose(intensities, (1 - np.eye(3)) / 2, atol=1e-15)

    double = np.stack([np.ones(3) / 2, phases / np.sqrt(2), phases**2 / 2])
    gram = double.conj().T @ double
    np.testing.assert_allclose(np.linalg.eigvalsh(gram), [.75, .75, 1.5], atol=1e-15)
    filtered = np.diag([1, 1 / np.sqrt(2), 1]) @ double
    np.testing.assert_allclose(filtered.conj().T @ filtered, .75 * np.eye(3), atol=1e-15)

    for total in (0, 1, 2):
        rail_amplitude = phases**total
        np.testing.assert_allclose(abs(rail_amplitude.sum())**2, 0 if total else 9, atol=1e-13)
        np.testing.assert_allclose(abs(np.sum(rail_amplitude * rail_amplitude.conj()))**2 / 9, 1)
    for port in range(3):
        first = recombiner[port, :] @ single
        corrected = abs(first) / np.linalg.norm(first)
        np.testing.assert_allclose(abs(corrected.sum())**2 / 3, 2 / 3, atol=1e-15)

    for mean in (.01, .2, 1., 3., 5.):
        n = np.arange(70)
        sector_success = 1 - np.where(n % 2 == 0, 1., 2.) * .5**n
        joint = poisson.pmf(n, mean) @ sector_success
        expected = 1 - 1.5 * np.exp(-mean / 2) + .5 * np.exp(-3 * mean / 2)
        np.testing.assert_allclose(joint, expected, atol=2e-15)
        count = (-np.expm1(-mean / 2))**2
        np.testing.assert_allclose(joint - count, .5 * np.exp(-mean / 2) * count, atol=2e-15)
    print("Verified exact tritter nulls, the joint-sector optimum and the two reference-eraser controls.")


def partial_transpose(effect):
    return effect.reshape(2, 2, 2, 2).transpose(0, 3, 2, 1).reshape(4, 4)


def check_robust_separable_bound():
    angle = 2 * np.pi / 3
    rotation = np.array([[np.cos(angle), -np.sin(angle)], [np.sin(angle), np.cos(angle)]])
    pair_rotation = np.kron(rotation, rotation)
    state = np.array([1., 0.])
    states = np.column_stack([np.kron(vector, vector) for vector in (state, rotation @ state, rotation.T @ state)])
    singlet = np.array([0., 1., -1., 0.]) / np.sqrt(2)

    for error in (0., .0001, .001, .01, .025):
        correct = .5 + 4 * error + 2 * np.sqrt(error + 4 * error**2)
        seed = np.outer([np.sqrt(correct), 0., 0., -1 / (6 * np.sqrt(correct))],
                        [np.sqrt(correct), 0., 0., -1 / (6 * np.sqrt(correct))])
        seed += np.outer(singlet, singlet) / 3
        effects = [seed, pair_rotation @ seed @ pair_rotation.T, pair_rotation.T @ seed @ pair_rotation]
        failure = np.eye(4) - sum(effects)
        for effect in effects + [failure]:
            assert np.linalg.eigvalsh(effect)[0] > -1e-14
            assert np.linalg.eigvalsh(partial_transpose(effect))[0] > -1e-14
        probabilities = np.stack([np.diag(states.T @ effect @ states) for effect in effects])
        np.testing.assert_allclose(np.diag(probabilities), correct, atol=1e-14)
        np.testing.assert_allclose(probabilities.sum(axis=0) - correct, error, atol=1e-14)
    print("Verified the separable finite-error bound is attained by explicit PPT effects in the tested range.")


def count_scale(pdf):
    data = pdf.read_bytes()
    assert hashlib.sha256(data).hexdigest() == PDF_SHA256
    fitz.TOOLS.mupdf_display_errors(False)
    with fitz.open(stream=data, filetype="pdf") as paper:
        raw = " ".join(" ".join(page.get_text().split()) for page in paper)
    source = unicodedata.normalize("NFKC", raw)
    efficiency, dark = map(float, re.search(r"efficiency around ([\d.]+)% and a dark count of about ([\d.]+) Hz", source).groups())
    duration, photons = 100e-6, 2.
    bright = efficiency / 100 * photons / (2 * duration) + dark

    def contribution(rate):
        return -np.expm1(-rate * duration) / rate

    correct = 2 * bright * (contribution(bright + dark) - contribution(2 * bright + dark))
    integral = quad(lambda t: 2 * bright * np.exp(-(bright + dark) * t) * -np.expm1(-bright * t), 0, duration)[0]
    np.testing.assert_allclose(integral, correct, atol=1e-15)
    bright_hit, dark_hit = -np.expm1(-np.array([bright, dark]) * duration)
    reported = bright_hit**2 + 2 * bright_hit * (1 - bright_hit) * dark_hit
    print(f"With the published {efficiency:g}% detector and {dark:g}/s dark rate:"
          f" correct {correct:.6%}, report {reported:.6%}, error among reports {(reported - correct) / reported:.6%}.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("izumi_pdf", type=Path)
    inputs = parser.parse_args()
    check_sector_and_eraser()
    check_robust_separable_bound()
    count_scale(inputs.izumi_pdf)
