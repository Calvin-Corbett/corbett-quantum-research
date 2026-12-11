"""Read calibrated ion count histograms and check a count-matched coherence experiment."""

import argparse
from pathlib import Path

import fitz
import numpy as np
from scipy.stats import poisson


def read_histograms(pdf):
    count = np.zeros((2, 43))
    with fitz.open(pdf) as document:
        paths = document[3].get_drawings()
    colour_to_index = {(1.0, 0.0, 0.0): 0, (0.0, 0.0, 1.0): 1}
    for draw in paths:
        box = draw["rect"]
        if (draw["type"] != "f" or len(draw["items"]) != 1
                or abs(box.y1 - 131.468) >= 0.005 or not 0.9 < box.width < 1.05
                or draw.get("fill") not in colour_to_index):
            continue
        label = colour_to_index[draw["fill"]]
        x_origin = (80.163, 79.207)[label]
        bin_index = round((box.x0 - x_origin) / 2.73046)
        count[label, bin_index] = 10 ** (5 * (131.469 - box.y0) / (131.469 - 58.090))

    assert np.allclose(count.sum(axis=1), 100_000, rtol=0.005)
    bright, dark = count / count.sum(axis=1, keepdims=True)
    print(f"Bright/dark reconstructed totals: {count[0].sum():.0f}, {count[1].sum():.0f}")
    bright_error, dark_error = bright[:6].sum(), dark[6:].sum()
    error = (bright_error + dark_error) / 2
    optimum = np.minimum(bright, dark).sum() / 2
    print(f"Threshold of six counts: errors bright={bright_error:.7f}, dark={dark_error:.7f}, "
          f"equal-prior {error:.7f}. Best arbitrary count classifier {optimum:.7f}.")
    np.testing.assert_allclose(error, optimum, atol=1e-12)

    means = count @ np.arange(count.shape[1]) / count.sum(axis=1)
    poisson_errors = poisson.cdf(5, means[0]), poisson.sf(5, means[1])
    poisson_error = np.mean(poisson_errors)
    print(f"Means {means[0]:.5f}, {means[1]:.5f}; stable Poisson threshold error "
          f"{poisson_error:.8f}, figure ratio {error / poisson_error:.2f}.")
    print(f"Count-record affinity: {np.sqrt(bright * dark).sum():.6f}.")
    for k in (0, 5, 6, 9):
        q = bright[k] / (bright[k] + dark[k])
        print(f"n={k}: posterior for bright {q:.5f}; ideal retained phase cap {2*np.sqrt(q*(1-q)):.5f}.")
    print(f"Illustrative stable-rate, distinguishable-background multiplier per click "
          f"{np.sqrt(means[1] / means[0]):.5f}.")


def no_count(matrix, duration, background, emission, efficiency):
    count_bright = background + efficiency * emission
    off_diagonal = np.exp(-duration * (background + emission / 2))
    return matrix * np.array([[np.exp(-count_bright * duration), off_diagonal],
                              [off_diagonal, np.exp(-background * duration)]])


def check_count_matched_instruments():
    rng = np.random.default_rng(9912506)
    for _ in range(500):
        background, emission = rng.uniform(0.1, 8, 2)
        efficiency, overlap = rng.uniform(size=2)
        observed_emission = efficiency * emission
        count_bright = background + observed_emission
        initial_phase = rng.uniform(-np.pi, np.pi)
        initial = np.array([[1, np.exp(1j * initial_phase)],
                            [np.exp(-1j * initial_phase), 1]]) / 2
        click_one = np.diag([np.sqrt(background) + 1j * overlap * np.sqrt(observed_emission),
                             np.sqrt(background)])
        click_two = np.diag([np.sqrt((1 - overlap**2) * observed_emission), 0])
        gaps = rng.uniform(0.001, 0.10, rng.integers(1, 9))
        elapsed = gaps.sum()
        number = len(gaps) - 1

        branches = initial
        for gap in gaps[:-1]:
            branches = no_count(branches, gap, background, emission, efficiency)
            branches = (click_one @ branches @ click_one.conj().T
                        + click_two @ branches @ click_two.conj().T)
        branches = no_count(branches, gaps[-1], background, emission, efficiency)

        likelihoods = (count_bright**number * np.exp(-count_bright * elapsed),
                       background**number * np.exp(-background * elapsed))
        np.testing.assert_allclose(branches.diagonal(), np.array(likelihoods) / 2, atol=1e-13)
        normalized = branches / branches.trace()
        ideal = 2 * np.sqrt(np.prod(likelihoods)) / sum(likelihoods)
        coherence_per_click = np.sqrt((background + overlap**2 * observed_emission) / count_bright)
        expected = ideal * np.exp(-(1 - efficiency) * emission * elapsed / 2) * coherence_per_click**number
        np.testing.assert_allclose(2 * abs(normalized[0, 1]), expected, atol=1e-12)
        assert np.linalg.eigvalsh(normalized).min() >= -1e-12
    print("Verified equal count likelihoods and different coherence for 500 exact synthetic histories.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("todaro_pdf", type=Path, help="NIST Todaro et al. PDF 3089")
    arguments = parser.parse_args()
    read_histograms(arguments.todaro_pdf)
    check_count_matched_instruments()
