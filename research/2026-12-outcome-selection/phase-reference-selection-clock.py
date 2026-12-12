"""Check time bounds and a finite-reference receiver for phase-coded records."""

import argparse
import hashlib
from pathlib import Path

import fitz
import numpy as np
from scipy.linalg import eigvalsh
from scipy.stats import binom, poisson


PDF_SHA256 = "3f9b706ad090107f30e9307ef22d7f26e425cebc849bd842402f67f1a129275a"


def poisson_sectors(alphabet, photons):
    cutoff = max(alphabet + 2, int(poisson.ppf(1 - 1e-14, photons)))
    n = np.arange(cutoff + 1)
    return np.bincount(n % alphabet, weights=poisson.pmf(n, photons), minlength=alphabet)


def binomial_sectors(alphabet, number, fraction):
    k = np.arange(number + 1)
    return np.bincount(k % alphabet, weights=binom.pmf(k, number, fraction), minlength=alphabet)


def ideal_success(alphabet, photons):
    return alphabet * min(poisson_sectors(alphabet, photons))


def finite_success(alphabet, signal, reference):
    total = signal + reference
    if total == 0:
        return 0.0
    cutoff = max(alphabet + 2, int(poisson.ppf(1 - 1e-14, total)))
    n = np.arange(alphabet - 1, cutoff + 1)
    fraction = signal / total
    sector_success = [alphabet * min(binomial_sectors(alphabet, count, fraction)) for count in n]
    return poisson.pmf(n, total) @ sector_success


def static_success(alphabet, signal, reference=np.inf):
    if signal == 0:
        return 0.0
    effective = signal if np.isinf(reference) else signal * reference / (signal + reference)
    phases = 2 * np.pi * np.arange(1, alphabet) / alphabet
    return np.prod(-np.expm1(-effective * 2 * (1 - np.cos(phases)) / alphabet))


def check_gram():
    checks = 0
    for alphabet in (2, 3, 4, 5, 6):
        phases = np.exp(2j * np.pi * np.arange(alphabet) / alphabet)
        pairwise = phases.conj()[:, None] * phases
        for number in (alphabet - 2, alphabet - 1, alphabet, 2 * alphabet):
            for fraction in (0.1, 0.45, 0.72):
                gram = (1 - fraction + fraction * pairwise)**number
                eigenvalues = eigvalsh(gram)
                sector_eigenvalues = np.sort(alphabet * binomial_sectors(alphabet, number, fraction))
                np.testing.assert_allclose(eigenvalues, sector_eigenvalues, atol=6e-14)
                success = min(sector_eigenvalues)
                # A successful map sends the alphabet to orthogonal states.
                # The complementary failure map must have a positive Gram matrix.
                assert eigvalsh(gram - success * np.eye(alphabet))[0] >= -6e-14
                assert eigvalsh(gram - (success + 1e-7) * np.eye(alphabet))[0] < -9e-8
                checks += 1

        for signal in (0.07, 0.4, 1.5, 3.0, 7.0):
            gram = np.exp(signal * (pairwise - 1))
            np.testing.assert_allclose(eigvalsh(gram)[0], ideal_success(alphabet, signal), atol=6e-14)
            sector_weights = poisson_sectors(alphabet, signal)
            twirl = sum(w * np.outer(phases**n, (phases**n).conj()) for n, w in enumerate(sector_weights))
            np.testing.assert_allclose(twirl, gram.T, atol=3e-14)
            for reference in (0, 0.2, 1.2, 3.0, 50.0):
                bound = finite_success(alphabet, signal, reference)
                assert static_success(alphabet, signal, reference) <= bound + 1e-13
                assert bound <= min(ideal_success(alphabet, signal), ideal_success(alphabet, reference)) + 1e-13
                np.testing.assert_allclose(bound, finite_success(alphabet, reference, signal), atol=8e-14)
    print(f"Matched {checks} direct fixed-number Gram spectra and verified the phase-kick channel.")


def check_clock():
    mu = 1e-5
    for ratio in (0.1, 0.5, 1.0, 2.0, 4.0):
        ratio_prediction = (2 / 3) * min(1, ratio)**3
        limit = finite_success(4, mu, ratio * mu) / mu**3
        np.testing.assert_allclose(limit, ratio_prediction, rtol=5e-5)
    np.testing.assert_allclose(static_success(4, mu) / mu**3, 0.25, rtol=1.2e-5)
    print("QPSK conclusive fraction at a fixed cutoff")
    for mu in (0.25, 1.0, 1.5, 3.0):
        total = 2 * mu
        z = total / np.sqrt(2)
        van_enk_failure = np.exp(-total) * (2 * np.cosh(z) + np.sqrt(2) * np.sinh(z) - 1)
        np.testing.assert_allclose(finite_success(4, mu, mu), 1 - van_enk_failure, atol=1e-13)
        print(f"mu={mu:.2f}: ideal reference bound={ideal_success(4, mu):.7f},"
              f" equal reference bound={finite_success(4, mu, mu):.7f},"
              f" half reference bound={finite_success(4, mu, mu / 2):.7f},"
              f" static ideal reference={static_success(4, mu):.7f},"
              f" static equal reference={static_success(4, mu, mu):.7f}.")
    print(f"QPSK reference-only ceiling for one mean photon: {ideal_success(4, 1):.7f}.")


def error_floor(alphabet, conclusive, exact_cap):
    if conclusive <= exact_cap:
        return 0.0
    root = np.sqrt(alphabet * conclusive - exact_cap) - np.sqrt((alphabet - 1) * exact_cap)
    return (root / alphabet)**2


def check_noisy_readers():
    rng = np.random.default_rng(31021)
    for alphabet in (3, 4, 5):
        phases = np.exp(2j * np.pi * np.arange(alphabet) / alphabet)
        for _ in range(30):
            weights = rng.dirichlet(np.ones(alphabet))
            states = np.sqrt(weights[:, None]) * phases[None, :]**np.arange(alphabet)[:, None]
            dilation = rng.normal(size=(2 * (alphabet + 1), alphabet)) + 1j * rng.normal(
                size=(2 * (alphabet + 1), alphabet)
            )
            isometry, _ = np.linalg.qr(dilation)
            tagged = (isometry @ states).reshape(alphabet + 1, 2, alphabet)
            probabilities = (abs(tagged)**2).sum(axis=1)[:alphabet]
            conclusive = probabilities.sum() / alphabet
            correct = np.trace(probabilities) / alphabet
            wrong = conclusive - correct
            assert wrong >= error_floor(alphabet, conclusive, alphabet * min(weights)) - 1e-13
    print("Checked the error-tolerant bound on 90 independently generated receiver isometries.")


def panel_points(drawings, border_seq, last_tick, marker_range):
    by_seq = {item["seqno"]: item for item in drawings}
    border = by_seq[border_seq]["rect"]
    top, bottom = border.y0, border.y1
    if border.height < 70:
        raise ValueError("could not locate the expected vertical axis")
    colors = {}
    for seq in marker_range:
        marker = by_seq[seq]
        assert marker["type"] == "f" and len(marker["items"]) == 8
        rect = marker["rect"]
        assert abs(rect.width - rect.height) < 0.003
        y = last_tick * (bottom - (rect.y0 + rect.y1) / 2) / border.height
        color = "red" if marker["fill"][0] > 0.9 else "green"
        colors.setdefault(color, []).append(y)
    assert all(len(values) == 4 for values in colors.values())
    return colors


def read_published_figure(pdf):
    with fitz.open(stream=pdf, filetype="pdf") as document:
        drawings = document[6].get_drawings()
    conclusive = panel_points(drawings, 57, 0.6, range(32, 40))
    error = panel_points(drawings, 202, 0.015, range(161, 169))
    for color, photons in (("red", 1.5), ("green", 3.0)):
        for index, stages in enumerate((4, 6, 8, 10)):
            print(f"Figure 7: mu={photons:.1f}, stages={stages:2d},"
                  f" conclusive={conclusive[color][index]:.5f},"
                  f" reported error={error[color][index]:.5f}.")
    calibrated_tail = conclusive["green"][-1]
    early = -np.expm1(np.log1p(-calibrated_tail) / 12)
    exact_cap = ideal_success(4, 3 / 12)
    wrong = error_floor(4, early, exact_cap)
    print(f"60 us calibration projected to 5 us: constant hazard={early:.7f},"
          f" zero-error optical cap={exact_cap:.7f}, minimum error/trial={wrong:.7f},"
          f" minimum error/conclusive={wrong / early:.7f}.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    pdf = parser.parse_args().pdf.read_bytes()
    if hashlib.sha256(pdf).hexdigest() != PDF_SHA256:
        parser.error("use the arXiv v3 PDF cited in the note")
    check_gram()
    check_clock()
    check_noisy_readers()
    read_published_figure(pdf)


if __name__ == "__main__":
    main()
