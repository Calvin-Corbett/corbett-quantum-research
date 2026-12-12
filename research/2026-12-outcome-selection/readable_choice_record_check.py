"""Check finite-setting bounds for a readable predictor of a coherent choice."""

import argparse
import hashlib
from math import erf, log, sqrt, tanh
from pathlib import Path

import fitz
import numpy as np
from scipy.integrate import quad
from scipy.optimize import linprog, minimize
from scipy.stats import norm


PDF_SHA256 = "d3608c716db091c54731b9cb84a6e1675880ca816b03c83678c1f63e0be270c4"
PEER_TARGET = 0.181421092


def signed_distances(correlators):
    left, right = correlators.shape
    size = 2 * (left + right)
    distance = np.full((size, size), np.inf)
    np.fill_diagonal(distance, 0)
    for x in range(left):
        for y in range(right):
            for i, first_sign in enumerate((1, -1)):
                for j, second_sign in enumerate((1, -1)):
                    a, b = 2 * x + i, 2 * (left + y) + j
                    cost = 1 - first_sign * second_sign * correlators[x, y]
                    distance[a, b] = distance[b, a] = cost
    # Preserve exact zero-weight links, including perfect-correlation edges.
    for mid in range(size):
        distance = np.minimum(distance, distance[:, mid, None] + distance[None, mid, :])
    return distance


def fair_box(correlators):
    signs = np.array([1, -1])
    return (1 + correlators[..., None, None] * signs[:, None] * signs) / 4


def maximum_bias_lp(correlators, first_label_weight):
    """Independently optimize no-signaling probabilities for the first label."""
    left, right = correlators.shape
    variables = np.arange(4 * left * right).reshape(left, right, 2, 2)
    rows, constants = [], []
    for x in range(left):
        for y in range(right):
            row = np.zeros(variables.size)
            row[variables[x, y].ravel()] = 1
            rows.append(row)
            constants.append(first_label_weight)
            if y:
                row = np.zeros(variables.size)
                row[variables[x, y, 0, :]] = 1
                row[variables[x, 0, 0, :]] = -1
                rows.append(row)
                constants.append(0)
            if x:
                row = np.zeros(variables.size)
                row[variables[x, y, :, 0]] = 1
                row[variables[0, y, :, 0]] = -1
                rows.append(row)
                constants.append(0)
    target = np.zeros(variables.size)
    target[variables[0, 0, 0, :]] = -2
    target[variables[0, 0, 1, :]] = 2
    result = linprog(
        target,
        A_eq=rows,
        b_eq=constants,
        bounds=list(zip(np.zeros(variables.size), fair_box(correlators).ravel())),
        method="highs",
    )
    if not result.success:
        raise ArithmeticError(result.message)
    return -result.fun


def check_graph():
    perfect_frustration = np.array([[1, 1], [1, -1]])
    assert signed_distances(perfect_frustration)[0, 1] == 0
    assert maximum_bias_lp(perfect_frustration, 0.5) == 0
    independent = np.zeros((2, 2))
    assert signed_distances(independent)[0, 1] == 2
    assert maximum_bias_lp(independent, 0.5) == 1
    rng = np.random.default_rng(4183)
    for _ in range(60):
        left, right = rng.integers(2, 6, size=2)
        correlations = rng.uniform(-1, 1, size=(left, right))
        distance = signed_distances(correlations)
        cap = distance[0, 1] / 2
        for first_label_weight in (0.5, 0.17):
            expected = min(cap, 2 * first_label_weight, 2 * (1 - first_label_weight))
            np.testing.assert_allclose(maximum_bias_lp(correlations, first_label_weight), expected, atol=1e-8)

        # Construct three conditional boxes with a nonzero, centered prior bias.
        p = np.array([1 / 4, 1 / 4, 1 / 2])
        q = np.array([0.5, 1, -0.75]) * cap
        target = np.dot(p, abs(q))
        potential = (distance[:, 1] - distance[:, 0]) * target / (2 * cap)
        scaled = q[:, None] * potential[None, ::2] / target
        marginal_left = scaled[:, :left, None]
        marginal_right = scaled[:, None, left:]
        low = -1 + abs(marginal_left + marginal_right)
        high = 1 - abs(marginal_left - marginal_right)
        average_low = np.einsum("l,lxy->xy", p, low)
        average_high = np.einsum("l,lxy->xy", p, high)
        interpolation = (correlations - average_low) / (average_high - average_low)
        conditional_correlator = low + (high - low) * interpolation
        signs = np.array([1, -1])
        conditional = (
            1 + marginal_left[..., None, None] * signs[:, None]
            + marginal_right[..., None, None] * signs
            + conditional_correlator[..., None, None] * signs[:, None] * signs
        ) / 4
        assert conditional.min() >= -1e-9
        np.testing.assert_allclose(np.einsum("l,lxyab->xyab", p, conditional), fair_box(correlations), atol=1e-10)
        np.testing.assert_allclose(scaled[:, 0], q)
    print("Matched 120 independent no-signaling LPs and verified 60 explicit three-label decompositions.")


def check_homodyne(visibility):
    for efficiency in (0.0, 0.3, 1.0):
        mean = sqrt(-2 * efficiency * log(visibility))

        def weighted_posterior(current):
            return abs(tanh(mean * current)) * (norm.pdf(current, mean) + norm.pdf(current, -mean)) / 2

        numeric, _ = quad(weighted_posterior, -np.inf, np.inf, epsabs=1e-11)
        predicted = erf(mean / sqrt(2))
        np.testing.assert_allclose(numeric, predicted, atol=1e-11)
    print(f"Unit-efficiency homodyne bias at V={visibility}: {predicted:.8f}.")


def chain_cost(angles, visibility):
    return (1 - np.cos(angles[:-1]) * np.cos(angles[1:]) - visibility * np.sin(angles[:-1]) * np.sin(angles[1:])).sum() / 2


def optimize_chain(edges, visibility):
    def objective(interior):
        return chain_cost(np.r_[0, interior, np.pi], visibility)

    def gradient(interior):
        angles = np.r_[0, interior, np.pi]
        cos_neighbors = np.cos(angles[:-2]) + np.cos(angles[2:])
        sin_neighbors = np.sin(angles[:-2]) + np.sin(angles[2:])
        return (np.sin(interior) * cos_neighbors - visibility * np.cos(interior) * sin_neighbors) / 2

    initial = np.linspace(0, np.pi, edges + 1)
    result = minimize(
        objective, initial[1:-1], jac=gradient, method="L-BFGS-B",
        bounds=[(0, np.pi)] * (edges - 1), options={"gtol": 1e-10, "ftol": 1e-14},
    )
    if not result.success:
        raise ArithmeticError(result.message)
    reachable = result.fun
    return reachable, chain_cost(initial, visibility), np.r_[0, result.x, np.pi]


def read_published_table(pdf):
    with fitz.open(stream=pdf, filetype="pdf") as paper:
        words = paper[9].get_text("words", clip=fitz.Rect(310, 220, 566, 714))
    rows = {}
    for word in words:
        rows.setdefault(round(word[1], 2), []).append((word[0], word[4]))
    table = {}
    for group in rows.values():
        row = [value for _, value in sorted(group)]
        if len(row) == 5 and row[0].isdigit():
            table[int(row[0])] = [float(entry) for entry in row[1:]]
    assert set(table) == set(range(2, 46))
    return table


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    pdf = parser.parse_args().pdf.read_bytes()
    if hashlib.sha256(pdf).hexdigest() != PDF_SHA256:
        parser.error("PDF must match the published edition used to read Table III")
    check_graph()
    visibility = 0.99
    check_homodyne(visibility)
    designs = {}
    for edges in (18, 20, 22, 28, 32, 36):
        cost, equal, angles = optimize_chain(edges, visibility)
        assert np.all(np.diff(angles) >= 0)
        designs[edges] = cost
        print(f"V={visibility}, {edges:2d} edges: equal={equal:.8f}, feasible optimized={cost:.8f}")
        if edges in (18, 36):
            print("  analyzer angles in degrees:", np.round(np.rad2deg(angles), 5))
    print(
        "For a 90%-contrast record and 99.9% conclusive pairs:",
        f"36-edge all-trial cost={0.999 * designs[36] + 0.001 * 18:.8f},",
        f"record bias={PEER_TARGET * 0.9:.8f}.",
    )
    observed = read_published_table(pdf)
    n = min(observed, key=lambda settings: observed[settings][0])
    cost, bias, guess, error = observed[n]
    threshold = (n - PEER_TARGET * 0.9) / (n - cost)
    print(f"Published optical benchmark, {n} settings per station: I={cost:.4f}, maximum bias={bias:.4f}, reported guess bound={guess:.4f} ± {error:.4f}.")
    print(f"Illustrative joint detection requirement at 90% record contrast: {threshold:.7%}.")
    assert n == 18 and abs(cost - 0.1262) < 1e-6


if __name__ == "__main__":
    main()
