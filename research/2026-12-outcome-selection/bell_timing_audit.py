"""Replay Storz et al.'s Bell data and design a finite-population timing audit.

Run with Python 3 and SciPy: python bell_timing_audit.py Storz-public-data.zip
ETH archive: https://doi.org/10.3929/ethz-b-000624026
"""

import argparse
import hashlib
from itertools import product
from fractions import Fraction
from math import ceil, comb, isclose, log, sqrt
from pathlib import Path
from zipfile import ZipFile

from scipy.stats import binom, hypergeom


ARCHIVE_HASH = "2d39d1b6898480d3de0134e2d55ac3faee87af32c8db5bc6fdf6fa6997296909"
TRIAL_FILE = "ETH_repo_upload/main_dataset_all_events.txt"
SIGNS = {(0, 0): 1, (0, 1): -1, (1, 0): 1, (1, 1): 1}


def count_trials(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != ARCHIVE_HASH:
        raise ValueError("The file does not match the public Storz et al. archive")
    counts = {pair: [0, 0] for pair in SIGNS}
    with ZipFile(path) as archive, archive.open(TRIAL_FILE) as trials:
        for _ in range(3):
            next(trials)
        for line in trials:
            if not line.strip():
                continue
            a, x, b, y = map(int, line.split(b","))
            if x not in (-1, 1) or y not in (-1, 1):
                raise ValueError("Expected binary outcomes encoded as -1 and +1")
            pair_counts = counts[a, b]
            pair_counts[0] += 1
            pair_counts[1] += x * y == SIGNS[a, b]
    return counts


def min_zero_hit_audit(trials, minimum_flagged, alpha):
    """Smallest uniform sample with zero hits that excludes minimum_flagged."""
    lo, hi = 1, trials
    while lo < hi:
        midpoint = (lo + hi) // 2
        misses = hypergeom.pmf(0, trials, minimum_flagged, midpoint)
        within_alpha = misses <= alpha
        if isclose(misses, alpha, rel_tol=1e-12):
            exact = Fraction(comb(trials - minimum_flagged, midpoint), comb(trials, midpoint))
            within_alpha = exact <= Fraction(str(alpha))
        if within_alpha:
            hi = midpoint
        else:
            lo = midpoint + 1
    return lo


def check_derivation():
    scores = []
    setting_pairs = tuple(SIGNS)
    schedules = tuple(product((0, 1), repeat=2))
    sharpness = 0
    for x0, x1, y0, y1 in product((-1, 1), repeat=4):
        xs, ys = (x0, x1), (y0, y1)
        local_wins = [xs[a] * ys[b] == SIGNS[a, b] for a, b in setting_pairs]
        scores.append(sum(local_wins))
        for alice_late, bob_late in product(schedules, repeat=2):
            flags = [alice_late[a] or bob_late[b] for a, b in setting_pairs]
            score = sum(win or flag for win, flag in zip(local_wins, flags))
            assert score <= 3 + 0.5 * sum(flags)
            if sum(flags) == 2 and score == 4:
                sharpness += 1
    assert sorted(scores) == [1] * 8 + [3] * 8
    assert sharpness > 0

    # Allow the fallback to adapt its local table after every earlier outcome.
    # The maximizing choice for each upper-tail event still gives Binomial(n, 3/4).
    for target in range(9):
        tail = [float(wins >= target) for wins in range(9)]
        for _ in range(8):
            tail = [
                max(p * after_win + (1 - p) * after_loss for p in (0.25, 0.75))
                for after_loss, after_win in zip(tail, tail[1:])
            ]
        assert abs(tail[0] - binom.sf(target - 1, 8, 0.75)) < 1e-13

    for trials in range(5, 24):
        for flagged in range(1, trials):
            sample = min_zero_hit_audit(trials, flagged, 0.05)
            for size, should_pass in ((sample, True), (sample - 1, False)):
                misses = Fraction(comb(trials - flagged, size), comb(trials, size))
                assert (misses <= Fraction(1, 20)) == should_pass


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    args = parser.parse_args()
    check_derivation()
    counts = count_trials(args.archive)
    trials = sum(total for total, _ in counts.values())
    wins = sum(count for _, count in counts.values())
    assert trials == 2**20
    chsh = sum(2 * count / total - 1 for total, count in counts.values())
    flight_ns, elapsed_ns = 109.489, 107.40
    print(f"N={trials:,} wins={wins:,} W={wins/trials:.9f} S={chsh:.9f}")
    print(f"nominal slack={flight_ns-elapsed_ns:.3f} ns, v_min/c={flight_ns/elapsed_ns:.8f}")
    for alpha in (0.01, 0.005):
        excess = wins - 0.75 * trials - sqrt(trials * log(1 / alpha) / 2)
        preflagged = ceil(4 * excess)
        local_schedule = ceil(2 * excess)
        settings_aware = ceil(excess)
        exact_edits = wins - int(binom.ppf(1 - alpha, trials, 0.75))
        print(f"alpha={alpha}: hybrid capacity at least {excess:.6f} wins")
        print(f"  preflagged minimum {preflagged:,} ({preflagged/trials:.6%})")
        print(f"  local schedule minimum {local_schedule:,} ({local_schedule/trials:.6%})")
        print(f"  settings-aware minimum {settings_aware:,} ({settings_aware/trials:.6%})")
        print(f"  settings-aware exact minimum {exact_edits:,} ({exact_edits/trials:.6%})")
        audit_classes = (
            ("preflagged", preflagged),
            ("local schedule", local_schedule),
            ("settings-aware", exact_edits),
        )
        for label, required in audit_classes:
            sample = min_zero_hit_audit(trials, required, alpha)
            p_miss = hypergeom.pmf(0, trials, required, sample)
            print(f"  {label} sample {sample} with zero flags, maximum p_miss={p_miss:.9f}")


if __name__ == "__main__":
    main()
