"""Reanalyze the continuous two-pulse readout traces archived by Hassani et al."""

import argparse
from pathlib import Path
import re

import numpy as np
from scipy.io import loadmat
from scipy.optimize import minimize_scalar
from sklearn.mixture import GaussianMixture


WINDOWS = (slice(21, 32), slice(40, 50))
FILENAME = re.compile(r"2pulseQND_([eg])_neg(\d+(?:,\d+)?)_.*\.mat")


def load_traces(directory, rows):
    by_power = {}
    for path in sorted(directory.glob("2pulseQND_*.mat")):
        match = FILENAME.fullmatch(path.name)
        if match is None:
            continue
        state, power = match.groups()
        data = loadmat(path, variable_names=["I_4", "Q_6", "Timens_2"])
        signals = np.stack((data["I_4"], data["Q_6"]), axis=-1)
        times = data["Timens_2"].ravel()
        if signals.shape != (501, 64, 2) or not np.allclose(times, np.linspace(0, 3200, 64)):
            raise ValueError(f"Unexpected trace dimensions or time axis in {path.name}")
        states = by_power.setdefault(-float(power.replace(",", ".")), {})
        if state in states:
            raise ValueError(f"Duplicate traces in {path.name}")
        states[state] = signals[:rows]
    if not by_power or any(states.keys() != {"g", "e"} for states in by_power.values()):
        raise ValueError("Supply both preparation files for every selected drive setting")
    return by_power


def integrate(states, windows):
    traces = np.concatenate((states["g"], states["e"]))
    return np.stack([traces[:, window].mean(axis=1) for window in windows], axis=1)


def classify(points, states, folds):
    """Fit a shared-covariance linear discriminator per pulse, out of fold."""
    labels = np.empty(points.shape[:2], dtype=np.int64)
    for index in range(5):
        test = folds == index
        train = ~test
        for pulse in range(2):
            samples = points[train, pulse]
            means = np.stack([samples[states[train] == state].mean(axis=0) for state in (0, 1)])
            centered = samples - means[states[train]]
            axis = np.linalg.solve(centered.T @ centered, means[1] - means[0])
            labels[test, pulse] = (points[test, pulse] - means.mean(axis=0)) @ axis > 0
    return labels


def summarize(labels, states):
    wrong = labels != states[:, None]
    counts = np.stack(
        [np.bincount(2 * wrong[states == state, 0] + wrong[states == state, 1], minlength=4)
         for state in (0, 1)]
    )
    by_state = counts / counts.sum(axis=1, keepdims=True)
    predicted_wrong = (by_state[:, 2] + by_state[:, 3]) * (by_state[:, 1] + by_state[:, 3])
    expected = predicted_wrong @ counts.sum(axis=1)
    return counts, expected


def mixture_scores(points, folds):
    """Compare held-out density fits to the pooled preparations of each pulse."""
    improvement = np.zeros(2)
    for index in range(5):
        test = folds == index
        for pulse in range(2):
            train_points = points[~test, pulse]
            scale = train_points.std(axis=0)
            center = train_points.mean(axis=0)
            train_points = (train_points - center) / scale
            test_points = (points[test, pulse] - center) / scale
            scores = []
            for components in (2, 3):
                model = GaussianMixture(n_components=components, n_init=5, random_state=123)
                model.fit(train_points)
                scores.append(model.score_samples(test_points).sum())
            improvement[pulse] += scores[1] - scores[0]
    return improvement / len(points)


def minimum_coherent_mass(a, b, coherence):
    """Minimum diagonal mass of a positive block retaining the given coherence."""
    magnitude = abs(coherence)
    low = min(a, b)
    if magnitude <= low:
        return 2 * magnitude
    return low + magnitude**2 / low


def verify_bounds():
    generator = np.random.default_rng(6217)
    cases = 0
    for _ in range(96):
        kraus = generator.normal(size=(3, 4, 3, 2)) + 1j * generator.normal(size=(3, 4, 3, 2))
        effect = np.einsum("rksi,rksj->ij", kraus.conj(), kraus)
        eigenvalues, basis = np.linalg.eigh(effect)
        kraus = kraus @ ((basis / np.sqrt(eigenvalues)) @ basis.conj().T)
        vectors = kraus.transpose(0, 1, 3, 2).reshape(3, 4, 6)
        choi = np.einsum("rki,rkj->rij", vectors, vectors.conj()) / 2
        selected = np.zeros_like(choi)
        residual = np.zeros_like(choi)
        for record, matrix in enumerate(choi):
            selected[record] = np.diag(matrix.diagonal())
            for left, right in ((0, 4), (1, 3)):
                a, b = matrix.diagonal().real[[left, right]]
                coherence = matrix[left, right]
                magnitude = abs(coherence)
                x = min(a, max(magnitude**2 / b, magnitude))
                y = magnitude**2 / x
                mass = minimum_coherent_mass(a, b, coherence)
                low = magnitude**2 / b
                def objective(u):
                    return u + magnitude**2 / u

                result = minimize_scalar(
                    objective, bounds=(low, a), method="bounded", options={"xatol": 1e-13}
                )
                numerical_mass = min(objective(low), objective(a), result.fun)
                assert np.isclose(mass, numerical_mass, atol=1e-10)
                assert np.isclose(mass, x + y, atol=1e-10)
                selected[record, left, left] -= x
                selected[record, right, right] -= y
                residual[record, left, left] = x
                residual[record, right, right] = y
                residual[record, left, right] = coherence
                residual[record, right, left] = coherence.conjugate()
                cases += 1
        assert np.linalg.eigvalsh(selected).min() >= -1e-12
        assert np.linalg.eigvalsh(residual).min() >= -1e-12
        ref = np.einsum("risjs->ij", (selected + residual).reshape(3, 2, 3, 2, 3))
        assert np.allclose(ref, np.eye(2) / 2)
    example = np.diag([0.40, 0.05, 0.05, 0.12, 0.04, 0.34]).astype(complex)
    example[0, 4] = example[4, 0] = 0.11
    example[1, 3] = example[3, 1] = 0.03
    partial = example.reshape(2, 3, 2, 3).transpose(2, 1, 0, 3).reshape(6, 6)
    negativity = -np.minimum(np.linalg.eigvalsh(partial), 0).sum()
    assert np.linalg.eigvalsh(example).min() >= -1e-12
    assert np.isclose(2 * negativity, np.sqrt((0.05 - 0.12)**2 + 4 * 0.11**2) - 0.17)
    coherent_mass = minimum_coherent_mass(0.40, 0.04, 0.11) + minimum_coherent_mass(0.05, 0.12, 0.03)
    assert np.isclose(coherent_mass, 0.4025)
    print(f"Verified {cases} block minima, 96 reconstructed channels and the partial-transpose example")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data", nargs="?", type=Path, help="Directory of paired Figure 7b MAT files")
    parser.add_argument("--rows", type=int, choices=(500, 501), default=500)
    parser.add_argument("--window-shift", type=int, choices=range(-2, 3), default=0)
    parser.add_argument("--blocked", action="store_true", help="Hold out contiguous acquisition blocks")
    parser.add_argument("--mixtures", action="store_true", help="Compare held-out two- and three-component densities")
    parser.add_argument("--verify-bounds", action="store_true", help="Check the sharp block bound on random maps")
    args = parser.parse_args()
    if args.verify_bounds:
        verify_bounds()
    if args.data is None:
        if not args.verify_bounds:
            parser.error("supply the data directory or --verify-bounds")
        return
    windows = [slice(w.start + args.window_shift, w.stop + args.window_shift) for w in WINDOWS]
    states = np.repeat([0, 1], args.rows)
    row = np.arange(args.rows)
    folds = np.tile(row * 5 // args.rows if args.blocked else row % 5, 2)
    for power, traces in sorted(load_traces(args.data, args.rows).items()):
        points = integrate(traces, windows)
        labels = classify(points, states, folds)
        counts, expected = summarize(labels, states)
        total = counts.sum(axis=0)
        print(
            f"{power:5g}  g={counts[0].tolist()} e={counts[1].tolist()}  "
            f"agree={total[0] + total[3]} both_wrong={total[3]} independent={expected:.2f}",
            end="",
        )
        if args.mixtures:
            gains = mixture_scores(points, folds)
            print(f"  3-vs-2 log score gains={gains[0]:+.3f}, {gains[1]:+.3f}", end="")
        print()


if __name__ == "__main__":
    main()
