"""Check a collective sharp-event signature in published silicon Ramsey data.

Requires NumPy and SciPy. The archive is the authors' 10.5281/zenodo.3835990.
"""

import argparse
import hashlib
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile

import numpy as np
from scipy.io import loadmat
from scipy.optimize import least_squares


ARCHIVE_SHA = "fff6471dea17588b24ddef2c646c468ed55bf0a472c1c7155ccb8c94325e86ab"
SINGLE_T2_US = np.array([.97, .59])
SINGLE_T2_FIT_ERRORS = np.array([.02, .02])
ANALYSIS_TIME_US = .3


def ramsey_data(trace, correct_readout):
    """Use the authors' timing rows and the last two preparation calibrations."""
    shots = trace["singleShotData"]
    outcome = 2 * shots[:, :, 1, :] + shots[:, :, 0, :]
    counts = np.stack([(outcome == j).sum(axis=(0, 2)) for j in range(4)], axis=1)
    totals = counts.sum(axis=1)
    measured = counts / totals[:, None]
    coefficients = np.array([1., 0., 0., 0.])
    if correct_readout:
        marginal_one = measured[-2:, 2] + measured[-2:, 3]
        marginal_two = measured[-2:, 1] + measured[-2:, 3]
        readout = []
        for marginal, preparation in zip((marginal_one, marginal_two), (.985, .966)):
            up = marginal[1] / preparation
            readout.append([[1 - marginal[0], 1 - up], [marginal[0], up]])
        coefficients = np.linalg.solve(np.kron(*readout).T, coefficients)
    p00 = measured @ coefficients
    errors = np.sqrt((measured @ (coefficients ** 2) - p00 ** 2) / totals)
    # Match the authors' removal of the initial frequency calibration rows,
    # first delay point and final readout calibration rows.
    included = slice(12, -2)
    return trace["sweepData"][included] * 1e6, p00[included], errors[included], totals[included].sum()


def decay_fit(t, signal, error):
    """Independent weighted fit of the published Gaussian fringe model."""
    grid = np.fft.rfftfreq(2048, d=t[1] - t[0])
    transform = abs(np.fft.rfft(signal - signal.mean(), 2048))
    candidate = (grid >= .5) & (grid <= 20)
    frequency_seed = grid[candidate][np.argmax(transform[candidate])]

    def residual(parameters):
        a, b, baseline, frequency, width = parameters
        phase = 2 * np.pi * frequency * t
        curve = (a * np.cos(phase) + b * np.sin(phase)) * np.exp(-(t / width) ** 2)
        return (curve + baseline - signal) / error

    solutions = []
    for frequency in (frequency_seed, 6.):
        phase = 2 * np.pi * frequency * t
        scale = np.exp(-(t / .5) ** 2)
        basis = np.column_stack((scale * np.cos(phase), scale * np.sin(phase), np.ones_like(t)))
        a, b, baseline = np.linalg.lstsq(basis, signal, rcond=None)[0]
        fit = least_squares(residual, [a, b, baseline, frequency, .5],
                            bounds=([-np.inf, -np.inf, -np.inf, .5, .05],
                                    [np.inf, np.inf, np.inf, 20., 10.]))
        solutions.append(fit)
    return min(solutions, key=lambda fit: fit.cost).x[-1]


def defect(single, parallel, antiparallel, time=ANALYSIS_TIME_US):
    """Natural-log identity for contrast = exp(-(t/T2*)**2)."""
    return time ** 2 * (2 * np.sum(single ** -2, axis=-1) - parallel ** -2 - antiparallel ** -2)


def verify_jump_sign():
    rng = np.random.default_rng(20261211)
    phases = rng.uniform(-np.pi, np.pi, size=(2, 2000))
    first, second = phases
    logs = 1 - np.cos([first, second, first + second, first - second])
    from_logs = 2 * (logs[0] + logs[1]) - logs[2] - logs[3]
    from_kicks = 2 * (1 - np.cos(first)) * (1 - np.cos(second))
    assert np.allclose(from_logs, from_kicks)
    assert from_kicks.min() >= 0
    phase_grid = np.linspace(-np.pi, np.pi, 1024, endpoint=False)
    assert np.isclose(np.mean(2 * (1 - np.cos(phase_grid)) ** 2), 3.)

    # For two spins the possible total occupations are 0, 1, 2. An
    # unread sharp meter and three equally weighted phase kicks agree.
    occupation = np.array([0, 1, 1, 2])
    rho = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4))
    rho = rho @ rho.conj().T
    rho /= np.trace(rho)
    difference = occupation[:, None] - occupation
    projection = rho * (difference == 0)
    kicks = [rho * np.exp(2j * np.pi * k * difference / 3) for k in range(3)]
    assert np.allclose(projection, np.mean(kicks, axis=0))


def audit(archive, correct_readout):
    data = loadmat(BytesIO(archive.read("Data/Fig3/RamseySingleShot.mat")), simplify_cells=True)
    groups = {"AP": [], "P": []}
    total_shots = 0
    for name, trace in data.items():
        kind = name.split("_")[0]
        if kind in groups:
            t, mean, error, shots = ramsey_data(trace, correct_readout)
            groups[kind].append(decay_fit(t, mean, error))
            total_shots += shots
    print(f"{'Corrected' if correct_readout else 'Raw'} P00, {total_shots:,} shots")
    assert [len(groups[k]) for k in ("AP", "P")] == [8, 9]
    assert total_shots == 4_080_000
    ap, p = (np.array(groups[k]) for k in ("AP", "P"))
    print(f"  Gaussian T2* AP {ap.mean():.5f} us, P {p.mean():.5f} us")
    for label, ap_group, p_group in (("session 1", ap[:5], p[:5]), ("session 2", ap[5:], p[5:]),
                                     ("all traces", ap, p)):
        value = defect(SINGLE_T2_US, p_group.mean(), ap_group.mean())
        print(f"  {label} defect at {ANALYSIS_TIME_US} us: {value:.5f}")
    fitted = defect(SINGLE_T2_US, p.mean(), ap.mean())
    single_swell = np.sqrt((ap.mean() ** -2 + p.mean() ** -2) / (2 * np.sum(SINGLE_T2_US ** -2)))
    print(f"  Gaussian noise amplitude needed to match both pairs: {single_swell:.5f}x")
    assert -.4 < fitted < -.1

    if correct_readout:
        rng = np.random.default_rng(37)
        count = 20000
        single_draws = rng.normal(SINGLE_T2_US, SINGLE_T2_FIT_ERRORS, size=(count, 2))
        resampled_ap = rng.choice(ap, size=(count, len(ap))).mean(axis=1)
        resampled_p = rng.choice(p, size=(count, len(p))).mean(axis=1)
        bounds = np.quantile(defect(single_draws, resampled_p, resampled_ap), [.025, .975])
        print(f"  Descriptive resampling interval without calibration drift: {bounds}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    args = parser.parse_args()
    with args.archive.open("rb") as file:
        if hashlib.file_digest(file, "sha256").hexdigest() != ARCHIVE_SHA:
            parser.error("Archive hash differs from the verified source deposit.")
    verify_jump_sign()
    published = defect(SINGLE_T2_US, .387, .513)
    print(f"Published central-value defect at {ANALYSIS_TIME_US} us: {published:.5f}")
    with ZipFile(args.archive) as archive:
        audit(archive, True)
        audit(archive, False)


if __name__ == "__main__":
    main()
