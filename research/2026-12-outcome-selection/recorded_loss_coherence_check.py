"""Reproduce the odd-result witness and the single-loss clock calculation."""

import argparse
from hashlib import sha256
from itertools import product
from math import comb
from pathlib import Path
import re

import numpy as np
from numpy.polynomial.legendre import leggauss
from numpy.testing import assert_allclose


CACHE_PDF_HASH = "bf4fcfd7ccbf4d403a580733e09d342ebfb63078922a593a6e8c86ac44049845"
ODD_PROBABILITIES = np.array([218, 104, 162, 162, 162, 160]) / 1000
WIGNER_FIDELITIES = np.array([939, 824, 859, 840, 858, 856]) / 1000


def read_table(pdf_path):
    import fitz

    with fitz.open(pdf_path) as pdf:
        page = next(page for page in pdf if "TABLE III." in page.get_text())
        after_header = page.get_text().split("Cat encoding", 1)[1]
    assert sha256(Path(pdf_path).read_bytes()).hexdigest() == CACHE_PDF_HASH
    values = np.array([float(x) for x in re.findall(r"(?m)^0\.\d{3}$", after_header)])
    return values[:6], values[21:27]


def weighted_fidelity(probabilities, fidelities):
    return np.dot(probabilities, fidelities) / np.sum(probabilities)


def surviving_weight_lower_bound(mean_fidelity):
    return max(0.0, 3 * mean_fidelity - 2)


def rounded_fidelity_floor(probabilities, fidelities, min_preparation, fidelity_shift=0):
    """The linear-fractional objective attains a minimum at a box vertex."""
    rounding = 0.0005
    lowest_fidelities = fidelities - rounding - fidelity_shift
    probabilities_at_vertices = [
        probabilities + rounding * np.array(signs) for signs in product((-1, 1), repeat=6)
    ]
    preparation_at_vertices = product((min_preparation, 1.0), repeat=6)
    return min(
        weighted_fidelity(prior * vertex, lowest_fidelities)
        for prior in preparation_at_vertices
        for vertex in probabilities_at_vertices
    )


def check_maps():
    rng = np.random.default_rng(4567)
    directions = np.array(
        [[1, 0], [0, 1], [1, 1], [1, 1j], [1, -1], [1, -1j]], dtype=complex
    )
    directions /= np.linalg.norm(directions, axis=1, keepdims=True)
    for _ in range(96):
        output_dimension = int(rng.integers(2, 6))
        q_target = np.zeros((2, output_dimension), dtype=complex)
        q_target[0, 0] = q_target[1, 1] = 1 / np.sqrt(2)
        bell = q_target.ravel()
        shape = (3, output_dimension, 2)
        coherent = rng.normal(size=shape) + 1j * rng.normal(size=shape)

        # Outer products implement individual rank-one measure-and-prepare events.
        vectors = rng.normal(size=shape[:2]) + 1j * rng.normal(size=shape[:2])
        effects = rng.normal(size=(3, 2)) + 1j * rng.normal(size=(3, 2))
        selected = vectors[:, :, None] * effects[:, None, :].conj()
        kraus = np.concatenate((coherent, selected))
        kraus /= np.sqrt(1.25 * np.linalg.eigvalsh(sum(k.conj().T @ k for k in kraus))[-1])
        choi_vectors = kraus.transpose(0, 2, 1).reshape((6, -1)) / np.sqrt(2)
        q = np.sum(abs(choi_vectors) ** 2)
        r = np.sum(abs(kraus[:, :2, :]) ** 2) / 2
        bell_overlap = np.sum(abs(choi_vectors @ bell.conj()) ** 2)

        outputs = np.einsum("kij,dj->kdi", kraus, directions)
        probabilities = np.sum(abs(outputs) ** 2, axis=(0, 2))
        target_amplitudes = np.einsum("di,kdi->kd", directions.conj(), outputs[:, :, :2])
        joint_fidelities = np.sum(abs(target_amplitudes) ** 2, axis=0)
        assert_allclose(probabilities.mean(), q, atol=1e-14)
        assert_allclose(joint_fidelities.mean(), (r + 2 * bell_overlap) / 3, atol=1e-14)
        assert np.sum(abs(choi_vectors[3:] @ bell.conj()) ** 2) <= (
            np.sum(abs(kraus[3:, :2, :]) ** 2) / 4 + 1e-14
        )
        selected_fraction = np.sum(abs(choi_vectors[3:]) ** 2) / q
        assert selected_fraction <= 1 - surviving_weight_lower_bound(
            joint_fidelities.mean() / q
        ) + 1e-14


def overlap(decay_rate, angular_gap, width):
    complex_rate = decay_rate + 1j * angular_gap
    return decay_rate / complex_rate * np.expm1(-complex_rate * width) / np.expm1(
        -decay_rate * width
    )


def jump_density(initial_number, decay_rate, energy_levels, gate, time):
    final_energy = energy_levels[initial_number - 1]
    initial_energy = energy_levels[initial_number]
    before = np.exp((-decay_rate * initial_number / 2 - 1j * initial_energy) * time)
    after = np.exp(
        (-decay_rate * (initial_number - 1) / 2 - 1j * final_energy) * (gate - time)
    )
    return np.sqrt(initial_number * decay_rate) * before * after


def check_wavepackets():
    nodes, weights = leggauss(64)
    for decay_rate, kerr, gate, bins in product(
        (0.3, 1.0, 2.5), (-19.0, -3.0, 0.0, 7.0), (0.04, 0.5), (1, 4, 16, 40)
    ):
        number = np.arange(5)
        energy_levels = 11 * number + kerr * number * (number - 1) / 2
        eta = np.exp(-decay_rate * gate)
        expected_zero = 2 * (1 - eta) * eta**3
        expected_one = 2 * (1 - eta) * eta
        width = gate / bins
        time = (nodes[None, :] + 1) * width / 2 + np.arange(bins)[:, None] * width
        quadrature_weights = weights * width / 2
        a_zero = jump_density(4, decay_rate, energy_levels, gate, time) / np.sqrt(2)
        a_one = jump_density(2, decay_rate, energy_levels, gate, time)
        norm_zero = np.sum(abs(a_zero) ** 2 * quadrature_weights)
        norm_one = np.sum(abs(a_one) ** 2 * quadrature_weights)
        assert_allclose((norm_zero, norm_one), (expected_zero, expected_one), atol=1e-14)

        q_joint = np.sum(a_zero * (eta * a_one).conj() * quadrature_weights, axis=1)
        static_phase = (energy_levels[3] - energy_levels[1]) * gate
        assert_allclose(
            np.sum(q_joint) * np.exp(1j * static_phase) / expected_zero,
            overlap(decay_rate, 2 * kerr, gate),
            atol=1e-13,
        )
        assert_allclose(
            np.sum(abs(q_joint)) / expected_zero,
            abs(overlap(decay_rate, 2 * kerr, width)),
            atol=1e-13,
        )


def check_contaminants(eta, s_zero, s_one, s_three):
    for efficiency in (0.1, 0.2, 0.5, 0.8, 1.0):
        accepted = {1: 0.0, 3: 0.0}
        for photons, prior in ((0, 0.25), (4, 0.25), (2, 0.5)):
            for lost in range(1, photons + 1, 2):
                lost_probability = (
                    comb(photons, lost) * eta ** (photons - lost) * (1 - eta) ** lost
                )
                one_detected = lost * efficiency * (1 - efficiency) ** (lost - 1)
                accepted[lost] += prior * lost_probability * one_detected
        contamination_weight = 3 * (1 - efficiency) ** 2 * s_three
        predicted_ratio = contamination_weight / (s_zero + s_one + contamination_weight)
        assert_allclose(accepted[3] / sum(accepted.values()), predicted_ratio, atol=1e-14)
        if efficiency in (0.1, 0.8):
            print(f"three-loss contamination at {efficiency:.0%} efficiency={predicted_ratio:.8f}")
    dead_time_bound = 3 * s_three / (s_zero + s_one + 3 * s_three)
    print(f"three-loss contamination with dead time at 10% efficiency <= {dead_time_bound:.8f}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("burkhart_pdf", nargs="?", help="optional published PDF for Table III")
    args = parser.parse_args()
    if args.burkhart_pdf:
        observed = read_table(args.burkhart_pdf)
        assert_allclose(observed, (ODD_PROBABILITIES, WIGNER_FIDELITIES), atol=0, rtol=0)
        print("Table III matched six parity probabilities and six Wigner fidelities")

    p, f = ODD_PROBABILITIES, WIGNER_FIDELITIES
    mean = weighted_fidelity(p, f)
    surviving = surviving_weight_lower_bound(mean)
    assert_allclose(mean, 0.8694132231404958, atol=1e-14)
    print(f"odd herald={p.mean():.8f}, weighted fidelity={mean:.8f}, Bell lower={(3*mean-1)/2:.8f}")
    print(f"surviving weight among accepted={surviving:.8f}, among all={p.mean()*surviving:.8f}")
    for min_preparation, shift in ((1, 0), (0.97, 0), (0.97, 0.03)):
        floor = rounded_fidelity_floor(p, f, min_preparation, shift)
        print(
            f"preparation floor={min_preparation:.2f}, fidelity shift={shift:.2f}, "
            f"surviving fraction lower={surviving_weight_lower_bound(floor):.8f}"
        )
    check_maps()
    check_wavepackets()
    print("96 randomized accepted maps and 96 time-resolved wavepacket cases matched")

    decay_rate = 1 / (578e-6)
    gate = 90e-6
    kerr = 2 * np.pi * 6e3
    eta = np.exp(-decay_rate * gate)
    s_zero, s_one = 2 * (1 - eta) * eta**3, 2 * (1 - eta) * eta
    s_three = 2 * (1 - eta)**3 * eta
    print(f"exact-one probabilities={s_zero:.8f}, {s_one:.8f}")
    pooled = abs(overlap(decay_rate, 2 * kerr, gate))
    time_corrected = abs(overlap(decay_rate, 2 * kerr, 2e-6))
    print(f"overlap for 90- and 2-us windows={pooled:.8f}, {time_corrected:.8f}")
    check_contaminants(eta, s_zero, s_one, s_three)


if __name__ == "__main__":
    main()
