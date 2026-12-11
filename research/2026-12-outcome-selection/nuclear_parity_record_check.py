"""Verify the blind parity-record interval and extract published tomography."""

from argparse import ArgumentParser
from hashlib import sha256
from itertools import product
from pathlib import Path

import numpy as np


def three_paulis(first, second, third):
    return np.kron(np.kron(first, second), third)


def parity_operators():
    x = np.array([[0, 1], [1, 0]])
    y = np.array([[0, -1j], [1j, 0]])
    return (
        three_paulis(x, y, y),
        three_paulis(y, x, y),
        three_paulis(y, y, x),
        three_paulis(x, x, x),
    )


def history_states(observables, projection_after=None):
    identity = np.eye(observables[0].shape[0])
    histories = {(): identity / len(identity)}
    for index, observable in enumerate(observables, start=1):
        next_histories = {}
        for sign in (1, -1):
            projector = (identity + sign * observable) / 2
            for prefix, state in histories.items():
                updated = projector @ state @ projector
                if index == projection_after:
                    updated = np.diag(np.diag(updated))
                next_histories[prefix + (sign,)] = updated
        histories = next_histories
    return histories


def verify_times():
    observables = parity_operators()
    ideal = history_states(observables)
    for after in (1, 2, 3):
        hit = history_states(observables, after)
        probabilities_ideal = np.array([np.trace(ideal[key]).real for key in ideal])
        probabilities_hit = np.array([np.trace(hit[key]).real for key in ideal])
        score = -np.array([np.prod(key) for key in ideal])
        np.testing.assert_allclose(score @ probabilities_ideal, 1)
        np.testing.assert_allclose(score @ probabilities_hit, 1 if after == 2 else 0)
        if after == 2:
            np.testing.assert_array_equal(probabilities_ideal, probabilities_hit)

        tomography = history_states(observables[:3], after)
        recovered = sum(
            key[after - 1] * np.trace(observables[after - 1] @ state).real
            for key, state in tomography.items()
        )
        np.testing.assert_allclose(recovered, 0)

    repeated = (observables[0], observables[1], observables[1])
    for after in (None, 2):
        histories = history_states(repeated, after)
        agreement = sum(
            np.trace(state).real for key, state in histories.items() if key[1] == key[2]
        )
        np.testing.assert_allclose(agreement, 1.0 if after is None else 0.5)
    print("Verified identical four-sign distributions after a sharp choice in gap two.")
    print("Repeating the second parity detects the ambiguity: agreement 1 versus 1/2.")


def published_tomography(pdf):
    import fitz

    expected_pdf = "ec5fa492d185a3f66aa2ad55ccc7eb07bac5f66fa65dc209b2f2bd5c3a7567d0"
    assert sha256(pdf.read_bytes()).hexdigest() == expected_pdf, "Use the linked arXiv PDF."
    with fitz.open(pdf) as document:
        paths = document[3].get_drawings()
    blue = [
        path["rect"]
        for path in paths
        if path.get("fill") is not None and np.allclose(path["fill"], (0.122, 0.467, 0.706), atol=0.001)
    ]
    assert len(blue) == 56
    blue.sort(key=lambda rect: (rect.y0 + rect.y1) / 2)
    # The rectangular reference bars have height 2 units across all eight panels.
    scale = (107.1738 - 75.5919) / 2
    first_zero = 91.383
    row_step = (383.19 - first_zero) / 7
    observations = np.empty((8, 7))
    for index in range(8):
        row = sorted(blue[7 * index:7 * (index + 1)], key=lambda rect: rect.x0)
        zero = first_zero + index * row_step
        for column, bar in enumerate(row):
            observations[index, column] = -(bar.y0 + bar.y1 - 2 * zero) / scale

    # Rounded, conditional branch frequencies printed on the tree in Fig. 2.
    first_positive = 0.473
    second_positive = {1: 0.468, -1: 0.465}
    third_positive = {(1, 1): 0.470, (1, -1): 0.468, (-1, 1): 0.469, (-1, -1): 0.445}
    signs, probabilities = [], []
    for a, b, c in product((1, -1), repeat=3):
        signs.append([-a * b * c, a, b, c, a * b, a * c, b * c])
        prefix_rates = (first_positive, second_positive[a], third_positive[a, b])
        probabilities.append(np.prod([p if sign == 1 else 1 - p for p, sign in zip(prefix_rates, (a, b, c))]))
    np.testing.assert_allclose(sum(probabilities), 1)
    signed = np.array(signs) * observations
    fidelity = (1 + signed.sum(axis=1)) / 8
    average_fidelity = probabilities @ fidelity
    target_coherence = probabilities @ signed[:, :4].mean(axis=1)
    recorded_sign = probabilities @ signed[:, 1:4]
    np.testing.assert_allclose([average_fidelity, target_coherence], [0.63446, 0.64530], atol=0.001)
    np.testing.assert_allclose(recorded_sign, [0.54173, 0.68330, 0.79144], atol=0.001)
    print(f"Fig. 2 reconstructed weighted GHZ fidelity: {average_fidelity:.4f}")
    print("Record/tomography agreements:", ", ".join(f"{value:.3f}" for value in recorded_sign))
    print("Central bounds at each snapshot:", ", ".join(f"{1 - value:.3f}" for value in recorded_sign))
    print(f"Central target-pair-only bound: {1 - target_coherence:.3f}")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("public_pdf", type=Path, nargs="?")
    arguments = parser.parse_args()
    verify_times()
    if arguments.public_pdf:
        published_tomography(arguments.public_pdf)
