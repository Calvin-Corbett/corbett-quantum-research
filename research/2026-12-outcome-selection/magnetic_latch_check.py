"""Solve a Curie–Weiss first-passage detector and its spin-flip record overlap."""

import numpy as np
from scipy.optimize import brentq
from scipy.sparse import diags
from scipy.sparse.linalg import expm_multiply
from scipy.special import expit, gammaln, logsumexp


TEMPERATURE = 0.20
SIGNAL_FIELD = 0.04
THRESHOLD = 0.70


def spin_rates(spins, field):
    count = np.arange(spins + 1)
    magnetization = 2 * count / spins - 1
    energy = -spins * (magnetization**4 / 4 + field * magnetization)
    step = np.diff(energy) / TEMPERATURE
    up = np.r_[(spins - count[:-1]) * expit(-step), 0]
    down = np.r_[0, count[1:] * expit(step)]
    return magnetization, energy, up, down


def generators(spins, field, tag_overlap=1.0):
    magnetization, _, up, down = spin_rates(spins, field)
    interior = np.abs(magnetization) < THRESHOLD - 1e-12
    low, high = np.flatnonzero(interior)[[0, -1]] + np.array([-1, 1])
    up = (up * interior)[low:high + 1]
    down = (down * interior)[low:high + 1]
    _, _, negative_up, negative_down = spin_rates(spins, -field)
    negative_up = (negative_up * interior)[low:high + 1]
    negative_down = (negative_down * interior)[low:high + 1]

    probability = diags((down[1:], -up - down, up[:-1]), (1, 0, -1), format="csc")
    joint_up, joint_down = np.sqrt(up * negative_up), np.sqrt(down * negative_down)
    diagonal = -(up + down + negative_up + negative_down) / 2
    overlap = diags((tag_overlap*joint_down[1:], diagonal, tag_overlap*joint_up[:-1]),
                    (1, 0, -1), format="csc")
    np.testing.assert_allclose(np.asarray(probability.sum(axis=0)), 0, atol=1e-12)
    assert np.max(overlap.sum(axis=0)) < 1e-12
    initial = np.zeros(len(up))
    initial[spins//2 - low] = 1
    return probability, overlap, initial


def stop_statistics(spins, field, times):
    probability, overlap, initial = generators(spins, field)
    for time in times:
        actual = expm_multiply(time*probability, initial)
        full_record = expm_multiply(time*overlap, initial).sum()
        wrong, correct = actual[[0, -1]]
        silent = actual[1:-1].sum()
        coarse_record = silent + 2*np.sqrt(correct*wrong)
        np.testing.assert_allclose(correct + wrong + silent, 1, atol=5e-11)
        assert full_record <= coarse_record + 5e-11
        yield time, correct, wrong, silent, full_record, coarse_record


def unbiased_erase_log_time(spins):
    """Mean first hit of zero magnetization, starting from all spins up."""
    _, energy, _, down = spin_rates(spins, 0)
    k = np.arange(spins + 1)
    log_weight = (gammaln(spins + 1) - gammaln(k + 1) - gammaln(spins - k + 1)
                  - energy / TEMPERATURE)
    tail_weight = np.logaddexp.accumulate(log_weight[::-1])[::-1]
    positive = k > spins/2
    log_terms = (tail_weight - log_weight)[positive] - np.log(down[positive])
    return logsumexp(log_terms) / np.log(10)


def main():
    bottleneck = brentq(lambda m: TEMPERATURE / (1-m*m) - 3*m*m, 0.01, 0.5)
    critical = TEMPERATURE*np.arctanh(bottleneck) - bottleneck**3
    print(f"Ready minimum disappears at field {critical:.6f}, m={bottleneck:.6f}")
    print("spins    time      correct        wrong          silent     history overlap   coarse overlap")
    for spins in (64, 256, 1024):
        for t, right, wrong, silent, history, coarse in stop_statistics(spins, SIGNAL_FIELD, [0.5, 2, 10, 20]):
            print(f"{spins:5d} {t:7.2f}  {right:12.8f}   {wrong:12.4g}   {silent:10.7f}    "
                  f"{history:12.5g}     {coarse:10.7f}")
        print(f"Unbiased mean erase time from full magnetization: log10={unbiased_erase_log_time(spins):.5f}")

    early_scale = 120
    initial_loss_rate_per_spin = (1 - 1/np.cosh(SIGNAL_FIELD / TEMPERATURE)) / 2
    limit = np.exp(-early_scale*initial_loss_rate_per_spin)
    print(f"For time {early_scale}/N, history overlap tends to {limit:.6f} with no latch.")
    for spins in (256, 1024, 4096):
        _, _, _, silent, history, _ = next(stop_statistics(spins, SIGNAL_FIELD, [early_scale/spins]))
        assert abs(history-limit) < 0.006
        assert silent > 1-1e-9
        print(f"N={spins}: overlap={history:.6f}, no latch={silent:.9f}")

    prior = 0.70
    _, right, wrong, silent, _, _ = next(stop_statistics(256, SIGNAL_FIELD, [20]))
    up_record = prior*right + (1-prior)*wrong
    down_record = prior*wrong + (1-prior)*right
    _, mean_up, mean_down, mean_silent, _, _ = next(
        stop_statistics(256, (2*prior-1)*SIGNAL_FIELD, [20]))
    print(f"Branch-controlled at N=256: up={up_record:.6f}, down={down_record:.6f}, silent={silent:.6f}")
    print(f"Mean-field control at N=256: up={mean_up:.6f}, down={mean_down:.6f}, silent={mean_silent:.6f}")
    assert silent < 0.04 and mean_silent > 0.99

    baseline, untagged, initial = generators(64, SIGNAL_FIELD)
    tagged_probability, tagged, _ = generators(64, SIGNAL_FIELD, tag_overlap=0.0)
    np.testing.assert_array_equal(baseline.toarray(), tagged_probability.toarray())
    np.testing.assert_allclose(expm_multiply(0.5*tagged, initial).sum(),
                               np.exp(0.5*(tagged.diagonal() @ initial)), atol=1e-14)
    assert expm_multiply(0.5*untagged, initial).sum() > 0.70


if __name__ == "__main__":
    main()
