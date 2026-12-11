"""Test a first-report race against the archived SNSPD timing histograms."""

import argparse
import hashlib
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import linprog
from scipy.stats import poisson


HISTOGRAM_HASH = "39cd430f9ebfd2b75f1dd6b6a348b8bd"
PHOTON_HASH = "f2b7e90605b0e78a3679c71d859e4254"
PULSES = 570_000
POWER_ERROR = 0.05
FAILURE_PROBABILITY = 0.01
PHOTON_NUMBERS = np.arange(20)
GRID_CELLS = 12
FIXED_NUMBER_BIN = 370


def load_archived_array(path, expected_hash):
    with path.open("rb") as source:
        if hashlib.file_digest(source, "md5").hexdigest() != expected_hash:
            raise ValueError(f"Unexpected archive file contents: {path}")
    return np.load(path, allow_pickle=False)


def simultaneous_cdfs(histograms):
    assert np.all(histograms >= 0)
    assert np.all(histograms == histograms.astype(int))
    assert np.all(histograms.sum(axis=1) <= PULSES)
    cdf = histograms.cumsum(axis=1) / PULSES
    delta = np.sqrt(np.log(2 * len(histograms) / FAILURE_PROBABILITY) / (2 * PULSES))
    return cdf, delta


def race_test(histograms, cdf, error, powers):
    ratio = powers[2] * (1 + POWER_ERROR) / (powers[1] * (1 - POWER_ERROR))
    cumulative = histograms.cumsum(axis=1)
    lower = np.maximum(0, cdf[2] - error)
    upper = np.minimum(1, cdf[1] + error)
    separation = lower - ratio * upper
    best = separation.argmax()
    assert best == 330 and separation[best] > 0.1178
    print(f"first-report race, bin {best}: {int(cumulative[1,best])} vs {int(cumulative[2,best])} reports")
    print(f"observed race ratio {cdf[2,best] / cdf[1,best]:.7f}, maximum power ratio {ratio:.7f}")
    print(f"simultaneous 99% lower bound on excess report probability {separation[best]:.7f}")

    # Allow a systematic advance in the brighter setting before applying the same bound.
    for advance in range(len(upper)):
        if np.max(lower[:len(upper) - advance] - ratio * upper[advance:]) <= 0:
            break
    assert advance == 42
    print(f"smallest whole-bin relative advance passing this inequality: {advance} ps")


def cell_constraints(cell_lower, cell_upper, reported, error):
    lower = cell_lower[:, None]
    upper = cell_upper[:, None]
    # Poisson weights are unimodal in the mean, with maximum at that integer.
    minima = np.minimum(poisson.pmf(PHOTON_NUMBERS, lower), poisson.pmf(PHOTON_NUMBERS, upper))
    maxima = poisson.pmf(PHOTON_NUMBERS, np.clip(PHOTON_NUMBERS, lower, upper))
    tail = poisson.sf(PHOTON_NUMBERS[-1], upper).ravel()
    return (np.vstack((minima, -maxima)),
            np.concatenate((reported + error, -reported + error + tail)))


def dual_lower_bound(objective, matrix, boundary, marginals):
    weights = np.minimum(marginals, 0)
    remainder = objective - matrix.T @ weights
    return boundary @ weights + np.minimum(remainder, 0).sum()


def certify_infeasible(matrix, boundary):
    # Phase one minimizes a common nonnegative slack. A verified positive lower
    # bound means no point in the cell could satisfy the original inequalities.
    slack_cost = np.zeros(matrix.shape[1] + 1)
    slack_cost[-1] = 1.0
    augmented = np.column_stack((matrix, -np.ones(len(boundary))))
    bounds = [(0, 1)] * matrix.shape[1] + [(0, None)]
    result = linprog(slack_cost, A_ub=augmented, b_ub=boundary, bounds=bounds, method="highs")
    assert result.success
    weights = np.minimum(result.ineqlin.marginals, 0)
    # For the unbounded slack coordinate its linear coefficient must be nonnegative.
    weights /= max(1, -weights.sum()) * (1 + 1e-12)
    assert 1 + weights.sum() >= 0
    certificate = boundary @ weights + np.minimum(-matrix.T @ weights, 0).sum()
    assert certificate > 1e-9


def fixed_photon_test(cdf, error, powers):
    edges = powers[1:, None] * np.linspace(1 - POWER_ERROR, 1 + POWER_ERROR, GRID_CELLS + 1)
    objective = np.zeros(len(PHOTON_NUMBERS))
    objective[1:3] = [-2, 1]
    infimum = 1.0
    rejected = 0
    for i in range(GRID_CELLS):
        for j in range(GRID_CELLS):
            cell_lower = np.array([0.0, edges[0, i], edges[1, j]])
            cell_upper = np.array([0.0, edges[0, i + 1], edges[1, j + 1]])
            matrix, boundary = cell_constraints(cell_lower, cell_upper, cdf[:, FIXED_NUMBER_BIN], error)
            answer = linprog(objective, A_ub=matrix, b_ub=boundary, bounds=(0, 1), method="highs")
            if answer.status == 2:
                certify_infeasible(matrix, boundary)
                rejected += 1
                continue
            assert answer.success
            certified = dual_lower_bound(objective, matrix, boundary, answer.ineqlin.marginals)
            assert certified <= answer.fun + 1e-8
            infimum = min(infimum, certified)
    assert 0 < rejected < GRID_CELLS**2
    assert infimum > 0.0668
    print(f"certified {rejected} incompatible optical calibration cells of {GRID_CELLS**2}")
    print(f"bin {FIXED_NUMBER_BIN}: two-photon probability minus twice the one-photon probability "
          f"is at least {infimum - 1e-9:.7f}")


def waveform_check():
    thresholds = np.array([0.2, 0.6])
    coefficient = 1.0
    load = 0.2

    def crossing_times(domains, electrical_load):
        def response(time, voltage):
            return domains * coefficient * time * (1 - voltage) - electrical_load * voltage

        def lower(time, voltage):
            return voltage[0] - thresholds[0]

        def higher(time, voltage):
            return voltage[0] - thresholds[1]

        result = solve_ivp(response, (0, 4), [0.0], events=(lower, higher), atol=1e-11, rtol=1e-10)
        assert result.success and all(len(times) == 1 for times in result.t_events)
        return np.array([time[0] for time in result.t_events])

    spacings = []
    for domains in (1, 2, 4, 8):
        ideal = np.sqrt(-2 * np.log1p(-thresholds) / (domains * coefficient))
        np.testing.assert_allclose(crossing_times(domains, 0), ideal, atol=4e-9)
        spacings.append(np.diff(crossing_times(domains, load))[0])
    assert np.all(np.diff(spacings) < 0)
    print("normalized two-threshold spacings for 1, 2, 4 and 8 domains:",
          ", ".join(f"{value:.6f}" for value in spacings))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("histograms", type=Path)
    parser.add_argument("incident_means", type=Path)
    arguments = parser.parse_args()

    histograms = load_archived_array(arguments.histograms, HISTOGRAM_HASH)
    incident = load_archived_array(arguments.incident_means, PHOTON_HASH)
    assert histograms.shape == (122, 550) and incident.shape == (122,)
    np.testing.assert_allclose(incident[:3], [0, 1, 2])

    cdf, error = simultaneous_cdfs(histograms[:3])
    print(f"uniform counting margin per CDF at 99% simultaneous coverage: {error:.8f}")
    race_test(histograms[:3], cdf, error, incident[:3])
    fixed_photon_test(cdf, error, incident[:3])
    waveform_check()


if __name__ == "__main__":
    main()
