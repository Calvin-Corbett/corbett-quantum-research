"""Check pre-setting record bounds while retaining nondetections as outcomes."""

import math
from functools import lru_cache
from itertools import product

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import block_diag, csr_matrix, hstack, vstack


SHAPE = (3, 3, 3, 3)
SIZE = 81
SIGNS = np.array([1, -1])
TAGS = [(0, None), (1, None), (None, 0), (None, 1)]


@lru_cache
def constraints(read_error):
    equations = []
    for own, other, value in product(range(3), (1, 2), range(3)):
        alice = np.zeros(SHAPE)
        alice[own, other, value] = 1
        alice[own, 0, value] = -1
        equations.append(alice.ravel())
        bob = np.zeros(SHAPE)
        bob[other, own, :, value] = 1
        bob[0, own, :, value] = -1
        equations.append(bob.ravel())
    ns = block_diag([csr_matrix(equations)] * len(TAGS), format="csr")
    subset = hstack([csr_matrix(np.eye(SIZE))] * len(TAGS), format="csr")

    normalization = np.zeros(SHAPE)
    normalization[0, 0] = 1
    mismatches = np.zeros((len(TAGS), len(TAGS) * SIZE))
    for tag_index, (alice, bob) in enumerate(TAGS):
        wrong = np.zeros(SHAPE)
        if alice is not None:
            wrong[0, 0, 1 - alice, :] = 1
            wrong[0, 0, :2, :] -= read_error
        else:
            wrong[0, 0, :, 1 - bob] = 1
            wrong[0, 0, :, :2] -= read_error
        start = tag_index * SIZE
        mismatches[tag_index, start:start + SIZE] = wrong.ravel()
    inequalities = vstack((subset, csr_matrix(mismatches)), format="csr")
    objective = -np.tile(normalization.ravel(), len(TAGS))
    return objective, ns, inequalities


def max_marked(probabilities, read_error=0):
    objective, equalities, inequalities = constraints(read_error)
    limits = np.r_[probabilities.ravel(), np.zeros(len(TAGS))]
    result = linprog(objective, A_eq=equalities, b_eq=np.zeros(equalities.shape[0]),
                     A_ub=inequalities, b_ub=limits, bounds=(0, None), method="highs")
    if not result.success:
        raise ValueError(result.message)
    assert np.max(abs(equalities @ result.x)) < 1e-7
    assert np.max(inequalities @ result.x - limits) < 1e-7
    return -result.fun, -result.ineqlin.marginals[:SIZE].reshape(SHAPE)


def with_erasures(binary, efficiency_a, efficiency_b):
    efficiency_a = np.broadcast_to(efficiency_a, (3,))[:, None]
    efficiency_b = np.broadcast_to(efficiency_b, (3,))[None, :]
    output = np.zeros(SHAPE)
    output[:, :, :2, :2] = binary * (efficiency_a * efficiency_b)[:, :, None, None]
    output[:, :, :2, 2] = binary.sum(axis=3) * (efficiency_a * (1 - efficiency_b))[:, :, None]
    output[:, :, 2, :2] = binary.sum(axis=2) * ((1 - efficiency_a) * efficiency_b)[:, :, None]
    output[:, :, 2, 2] = (1 - efficiency_a) * (1 - efficiency_b)
    assert np.allclose(output.sum(axis=(2, 3)), 1)
    return output


def reference_binary(mixture):
    phases = np.deg2rad([168, 0, 118])
    correlation = -mixture * np.cos(phases[:, None] + phases - np.deg2rad(175))
    return (1 + correlation[:, :, None, None] * SIGNS[:, None] * SIGNS) / 4


def real_binary(state_and_angles):
    theta = state_and_angles[0]
    a = np.asarray(state_and_angles[1:4])
    b = np.asarray(state_and_angles[4:7])
    marg_a = np.cos(2 * theta) * np.cos(a)
    marg_b = np.cos(2 * theta) * np.cos(b)
    correlation = np.outer(np.cos(a), np.cos(b)) + np.sin(2 * theta) * np.outer(np.sin(a), np.sin(b))
    return (1 + marg_a[:, None, None, None] * SIGNS[None, None, :, None]
            + marg_b[None, :, None, None] * SIGNS
            + correlation[:, :, None, None] * SIGNS[:, None] * SIGNS) / 4


def critical_efficiency(binary, read_error=0):
    lo, hi = 0.5, 1.0
    if max_marked(with_erasures(binary, hi, hi), read_error)[0] > 1 - 1e-8:
        return None
    for _ in range(24):
        middle = (lo + hi) / 2
        fraction, _ = max_marked(with_erasures(binary, middle, middle), read_error)
        if fraction < 1 - 2e-8:
            hi = middle
        else:
            lo = middle
    return hi


def check_reference_geometry():
    for mixture, expected in ((0.992293193193193, 0.96231), (1.0, 0.95964)):
        binary = reference_binary(mixture)
        critical = critical_efficiency(binary)
        assert abs(critical - expected) < 1e-5
        print(f"Published angles, model mu={mixture:.6f}: critical efficiency={critical:.6f}")
        for efficiency in (0.95, 0.97, 0.99, 1.0):
            fraction, _ = max_marked(with_erasures(binary, efficiency, efficiency))
            print(f"  eta={efficiency:.2f}, either-mark fraction <= {fraction:.6f}")
    critical = critical_efficiency(reference_binary(0.992293193193193), 0.01)
    assert abs(critical - 0.96541) < 1e-5
    print(f"Published angles with 1% sign error: critical efficiency={critical:.6f}")
    pi = math.pi
    chsh = real_binary([pi/4, 0, pi/2, pi/4, pi/4, -pi/4, 0])
    critical = critical_efficiency(chsh)
    assert np.isclose(critical, 4 / (3 + math.sqrt(2)), atol=2e-7)
    print(f"Maximally entangled CHSH angles: critical efficiency={critical:.6f}")


def hardy_binary(ratio_squared):
    # Real state in the path-read basis: |01> + |10> + sqrt(u) |11>.
    ratio = math.sqrt(ratio_squared)
    state = np.array([[0, 1], [1, ratio]]) / math.sqrt(2 + ratio_squared)
    readout = np.eye(2)
    reversal = np.array([[ratio, -1], [1, ratio]]) / math.sqrt(1 + ratio_squared)
    bases = [readout, reversal, reversal]
    return np.array([[abs(a @ state @ b.T)**2 for b in bases] for a in bases])


def hardy_score_with_misses(probabilities):
    # Map a miss to '-', and keep both trials with one detector and trials
    # with neither detector. The terms below are rates per setting choice.
    success = probabilities[1, 1, 0, 0]
    contradictions = probabilities[0, 0, 0, 0] + probabilities[1, 0, 0, 1:].sum() + probabilities[0, 1, 1:, 0].sum()
    missed_readout = probabilities[0, 0, 2, :].sum() + probabilities[0, 0, :, 2].sum()
    return success - contradictions, missed_readout


def check_hardy_design():
    ratio_squared = (math.sqrt(5) - 1) / 2
    binary = hardy_binary(ratio_squared)
    success = ratio_squared / ((1 + ratio_squared)**2 * (2 + ratio_squared))
    marginal = 1 / ((1 + ratio_squared) * (2 + ratio_squared))
    assert np.isclose(binary[1, 1, 0, 0], success)
    assert np.isclose(binary[1, 0, 0, :].sum(), marginal)
    assert binary[0, 0, 0, 0] + binary[1, 0, 0, 1] + binary[0, 1, 1, 0] < 1e-29

    for read in (1.0, 0.999, 0.995, 0.99, 0.98):
        loss = 1 - read
        cut = (loss * marginal + math.sqrt((loss * marginal)**2 + 2 * loss * success)) / success
        print(f"Ideal Hardy, eta_read={read:.3f}: sufficient reversal efficiency > {cut:.6f}")
    for read, reversal, quality in [(1, 0.1, 1), (0.99, 0.55, 1), (0.99, 0.7, 0.99), (0.98, 0.85, 0.99)]:
        efficiencies = [read, reversal, reversal]
        prepared = quality * binary + (1 - quality) / 4
        probabilities = with_erasures(prepared, efficiencies, efficiencies)
        score, penalty = hardy_score_with_misses(probabilities)
        ideal_score = reversal**2 * success - 2 * reversal * (1 - read) * marginal
        mixed_score = (reversal**2 - read**2) / 4 - 2 * reversal * (read / 4 + (1 - read) / 2)
        assert np.isclose(score, quality * ideal_score + (1 - quality) * mixed_score)
        analytic_limit = min(1, 1 - 2 * (score - penalty))
        fraction, _ = max_marked(probabilities)
        assert fraction <= analytic_limit + 1e-9 < 1
        print(f"Hardy design read={read:.3f}, reverse={reversal:.2f}, mixture={quality:.2f}: "
              f"score={score:.7f}, penalty={penalty:.7f}, analytic fraction={analytic_limit:.6f}, LP={fraction:.6f}")


def check_ordinary_hardy_benchmark():
    # Printed rates in Zhao et al., arXiv:2401.03505, Fig. 3 and text.
    good = 3.227e-3
    bad = np.array([1.120e-4, 1.578e-4, 1.818e-4, 1.157e-3, 1.154e-3])
    score = good - bad.sum()
    assert abs(score - 4.646e-4) < 3e-7
    print(f"Independent ordinary Hardy experiment: score={score:.7f} from the rounded published rates")


def main():
    check_reference_geometry()
    check_hardy_design()
    check_ordinary_hardy_benchmark()


if __name__ == "__main__":
    main()
