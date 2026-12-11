"""Reanalyse Thomas et al.'s single-atom GHZ record data from Zenodo 6598546."""

import argparse
import hashlib
from pathlib import Path

import numpy as np
from scipy.stats import beta


CHECKSUMS = {
    2: ("d62a8bd8ba00a2cfa7a95b7126435525", "9067e5f1f48ccdce5bda1bb5bf12775b"),
    3: ("c06617844bf7b38bc7c7ec907b677bdc", "6ff7f4b5c94af1e66e904f16b6a3ab7c"),
    4: ("3a75e8b371774914dd545946a834d794", "59fac5d2f4761d72a876e28422a8c8f7"),
    5: ("979b3f6c46af0c429a9b6a99d50eaa2d", "d6b9559393f469fe00c9558f6247388d"),
    6: ("e526d41be3cb558f33c46e9f0267ad49", "df8631bffe9647e0c7260920cf134d67"),
    8: ("5851fbbeeb7ef2c9aec4195824030aac", "d8cfd3c4161bf25f0fd81149040047e4"),
    10: ("35cc5f3910ee50185f85e6952034a7f7", "3df4892a97732907a1289178ce00ae99"),
    14: ("2346e0a325a91f8fde781abfaf6be32f", "273b543fa15e195dd13bc624482feec2"),
}


def load_counts(folder, measure, photons, digest):
    path = folder / f"Fig2_{measure}_{photons}.csv"
    with path.open("rb") as stream:
        if hashlib.file_digest(stream, "md5").hexdigest() != digest:
            raise ValueError(f"{path} does not match the Zenodo archive")
    table = np.loadtxt(path, delimiter=",", skiprows=1)
    outcomes = table[:, -photons:]
    assert np.all(np.isin(outcomes, (-1, 1)))
    return (table[:, 1] if table.shape[1] == photons + 2 else None), outcomes


def lower_binomial(successes, attempts, tail):
    if successes == 0:
        return 0.0
    return beta.ppf(tail, successes, attempts - successes + 1)


def fit_phase(phase, parity, photons, tail):
    harmonics = range(2 if photons % 2 == 0 else 1, photons + 1, 2)
    columns = [np.ones(len(phase))] if photons % 2 == 0 else []
    for order in harmonics:
        columns.extend([np.cos(order * phase), np.sin(order * phase)])
    design = np.column_stack(columns)
    assert np.linalg.matrix_rank(design) == len(columns)
    weights = np.linalg.pinv(design)[-2:]
    np.testing.assert_allclose(weights @ design, np.eye(len(columns))[-2:], atol=1e-12)
    estimate = weights @ parity
    radius = np.linalg.norm(weights, axis=1) * np.sqrt(2 * np.log(1/tail))
    return np.linalg.norm(estimate), np.linalg.norm(np.maximum(0, abs(estimate) - radius))


def exact_choice_point(coherence, populations):
    cross = coherence / 2
    small, large = sorted(populations)
    if cross**2 > small*large + 1e-12:
        return None
    survival = coherence if small >= cross else small + cross**2/small
    return 1 - survival


def check_phase_and_selection():
    phase = np.random.default_rng(659).uniform(0, np.pi, 70)
    parity = 0.48*np.cos(6*phase) + 0.36*np.sin(6*phase) + 0.12*np.sin(2*phase) + 0.04
    estimate, _ = fit_phase(phase, parity, 6, 0.01)
    np.testing.assert_allclose(estimate, 0.6, atol=1e-13)
    np.testing.assert_allclose(exact_choice_point(0.6, (0.65, 0.20)), 0.35, atol=1e-13)
    assert exact_choice_point(0.9, (0.65, 0.20)) is None


def analyse(folder):
    # Keep both bound families simultaneous at 95%, conditional on the stated
    # counting and sampling model. The allocation is fixed before comparing N.
    record_tail = 0.025 / sum(n*(n-1)//2 + 2*(n-1) for n in CHECKSUMS)
    coherence_tail = 0.025 / (4*(len(CHECKSUMS)-1) + 2)
    print("N    Z rows parity rows aligned    worst pair [lower]      coherence [lower]    per copy cap")
    details = []
    for photons, digests in CHECKSUMS.items():
        _, population = load_counts(folder, "population", photons, digests[0])
        phase, outcomes = load_counts(folder, "coherence", photons, digests[1])
        parity = outcomes.prod(axis=1)
        aligned = int(np.sum(np.all(population == population[:, :1], axis=1)))
        pair_counts = np.sum(population[:, :, None] == population[:, None, :], axis=0)
        pairs = pair_counts[np.triu_indices(photons, 1)]
        worst = int(pairs.min())
        worst_lower = lower_binomial(worst, len(population), record_tail)
        conditioned, aligned_populations = [], []
        for value in (1, -1):
            subset = population[population[:, 0] == value]
            linked = int(np.sum(subset[:, 1:] == value, axis=0).min())
            conditioned.append((linked/len(subset), lower_binomial(linked, len(subset), record_tail)))
            aligned_populations.append(np.mean(np.all(population == value, axis=1)))
        if phase is None:
            positive = int(np.count_nonzero(parity > 0))
            estimate = max(0, parity.mean() + aligned/len(population) - 1)
            lower = max(0, 2*lower_binomial(positive, len(parity), coherence_tail)
                        + lower_binomial(aligned, len(population), coherence_tail) - 2)
        else:
            estimate, lower = fit_phase(phase, parity, photons, coherence_tail)
        copy_cap = 1 - lower**(1/(photons-1))
        print(f"{photons:2}  {len(population):7} {len(parity):11} {aligned/len(population):.6f}   "
              f"{worst/len(population):.6f} [{worst_lower:.6f}]   "
              f"{estimate:.6f} [{lower:.6f}]   {copy_cap:.6f}")
        details.append((photons, conditioned, exact_choice_point(estimate, aligned_populations)))
    print("N   worst match to first R [lower]   worst match to first L [lower]   sharp branch point cap")
    for photons, (right, left), upper in details:
        point = f"{upper:.6f}" if upper is not None else "incompatible central estimates"
        print(f"{photons:2}  {right[0]:.6f} [{right[1]:.6f}]              "
              f"{left[0]:.6f} [{left[1]:.6f}]               {point}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data_directory", type=Path)
    args = parser.parse_args()
    check_phase_and_selection()
    analyse(args.data_directory)


if __name__ == "__main__":
    main()
