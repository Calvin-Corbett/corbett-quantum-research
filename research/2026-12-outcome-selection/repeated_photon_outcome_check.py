"""Check finite-memory unambiguous reporting for repeated tetrahedral photon marks."""

from itertools import product

import numpy as np
from scipy.integrate import quad
from scipy.stats import poisson


ROOT3 = np.sqrt(3)
COEFFICIENTS = np.array([1, ROOT3, 3, ROOT3])
RANKS = (1, 2, 3, 2)
REPORT_INCREMENTS = (2, 0, 0, 2 * ROOT3)


def markers():
    phase = np.exp(2j * np.pi / 3)
    return np.array(
        [[1, 0]] + [[1 / ROOT3, np.sqrt(2 / 3) * phase**n] for n in range(3)]
    )


def failure(n):
    n = np.asarray(n)
    return COEFFICIENTS[n % 4] * 3.0 ** (-n / 2)


def success(n):
    return 1 - failure(n)


def gram_factor(matrix):
    values, basis = np.linalg.eigh(matrix)
    assert min(values) > -2e-13
    keep = values > 2e-13
    return np.sqrt(values[keep])[:, None] * basis[:, keep].conj().T


def assert_close(actual, expected, tolerance=2e-11):
    np.testing.assert_allclose(actual, expected, atol=tolerance, rtol=tolerance)


def check_sequence(states, single_gram, priors):
    pending = np.ones((1, 4), dtype=complex)
    total_report = np.zeros(4)
    cases = 0
    for step in range(1, 23):
        now = success(step)
        increment = REPORT_INCREMENTS[step % 4] * 3.0 ** (-step / 2)
        gram = single_gram**step
        assert_close(np.linalg.eigvalsh(gram)[0], now)
        residual = gram - now * np.eye(4)
        next_pending = gram_factor(residual)
        assert len(next_pending) == RANKS[step % 4]

        before = np.stack([np.kron(pending[:, j], states[j]) for j in range(4)], axis=1)
        output = np.vstack([np.sqrt(increment) * np.eye(4), next_pending])
        assert_close(before.conj().T @ before, output.conj().T @ output)
        step_map = output @ np.linalg.pinv(before, rcond=2e-13)
        assert_close(step_map @ before, output)
        isometric_support = np.linalg.pinv(before, rcond=2e-13) @ before
        assert_close(isometric_support @ isometric_support, isometric_support)
        assert_close(np.linalg.norm(step_map, 2), 1)

        emitted = (step_map @ before)[:4, :]
        assert_close(abs(emitted) ** 2, increment * np.eye(4))
        total_report += (abs(emitted) ** 2) @ priors
        assert_close(total_report, now * priors)
        assert_close(np.sum(abs(next_pending) ** 2, axis=0), failure(step))
        pending = next_pending
        cases += 1
    return cases


def check_spectrum(states, single_gram):
    cases = 0
    for n in range(24):
        scale = 3.0 ** (-n / 2)
        deviations = (
            [3, -1, -1, -1] if n % 4 == 0
            else [-3, 1, 1, 1] if n % 4 == 2
            else [-ROOT3, -ROOT3, ROOT3, ROOT3]
        )
        assert_close(np.linalg.eigvalsh(single_gram**n), np.sort(1 + scale * np.array(deviations)))
        cases += 1

    explicit = np.ones((4, 1))
    for n in range(1, 7):
        explicit = np.stack([np.kron(x, y) for x, y in zip(explicit, states)])
        assert_close(explicit.conj() @ explicit.T, single_gram**n)
        cases += 1
    assert_close(success(np.arange(9)), [0, 0, 0, 2 / 3, 8 / 9, 8 / 9, 8 / 9, 26 / 27, 80 / 81])
    return cases + 1


def check_classical_limit(states):
    complements = np.stack([-states[:, 1].conj(), states[:, 0].conj()], axis=1)
    projectors = complements[:, :, None] * complements[:, None, :].conj()
    likelihoods = abs(complements.conj() @ states.T) ** 2
    first = projectors / 2
    assert_close(first.sum(axis=0), np.eye(2))
    assert_close(likelihoods, (np.ones((4, 4)) - np.eye(4)) * 2 / 3)
    reports = np.zeros((4, 4))
    for first_excluded, second_excluded in product(range(4), repeat=2):
        if first_excluded == second_excluded:
            continue
        possible_at_second = [i for i in range(4) if i != first_excluded]
        assert_close(
            np.linalg.eigvalsh(projectors[possible_at_second].sum(axis=0) / 2),
            [0.5, 1],
        )
        possible_at_third = [i for i in possible_at_second if i != second_excluded]
        coefficients = 1 / (1 + 1 / ROOT3)
        assert_close(
            np.linalg.eigvalsh(coefficients * projectors[possible_at_third].sum(axis=0)),
            [coefficients * (1 - 1 / ROOT3), 1],
        )
        for label in possible_at_third:
            other = next(i for i in possible_at_third if i != label)
            reports[label, label] += (
                likelihoods[first_excluded, label] / 2
                * likelihoods[second_excluded, label] / 2
                * coefficients * likelihoods[other, label]
            )
    target = (2 / 3) * (1 - 1 / ROOT3)
    assert_close(reports, target * np.eye(4))
    return 15


def waiting_survival(x):
    return (
        (1 + ROOT3 / 2) * np.exp(-(1 - 1 / ROOT3) * x)
        + (1 - ROOT3 / 2) * np.exp(-(1 + 1 / ROOT3) * x)
        - np.exp(-x) * np.cos(x / ROOT3)
    )


def check_waiting_time():
    cases = 0
    counts = np.arange(201)
    failures = failure(counts)
    for time in np.r_[0, np.geomspace(1e-3, 48, 24)]:
        assert_close(np.dot(poisson.pmf(counts, time), failures), waiting_survival(time))
        cases += 1
    assert_close(failures.sum(), 15 / 4)
    assert_close(quad(waiting_survival, 0, np.inf)[0], 15 / 4)
    return cases + 2


def main():
    states = markers()
    single_gram = states.conj() @ states.T
    cases = check_spectrum(states, single_gram) + check_classical_limit(states) + check_waiting_time()
    for priors in (np.full(4, 1 / 4), np.array([0.41, 0.08, 0.46, 0.05]), np.array([0, 1, 0, 0])):
        cases += check_sequence(states, single_gram, priors)
    print(f"{cases} cases passed (Gram spectrum, online memory, reports, and waiting time).")
    print(f"Third-photon report: coherent {success(3):.6%}; separate {(2 / 3) * (1 - 1 / ROOT3):.6%}.")
    print(f"Fourth-photon coherent report: {success(4):.6%}; mean photons: {15 / 4:.2f}.")


if __name__ == "__main__":
    main()
