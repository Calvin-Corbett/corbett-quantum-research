"""Audit paired reset bounds and the Appel et al. plotted nuclear Ramsey data."""

import argparse
import hashlib
from pathlib import Path

import fitz
import numpy as np
from scipy.optimize import minimize_scalar


SHA256 = "bfc46709d686d7d75e5c3bb7e5821ead05ab4ae3043286101fd059c7d687ed76"
Y = np.array([[0, -1j], [1j, 0]])
SPIN_FLIP = np.kron(Y, Y)
BELL = np.eye(2).ravel() / np.sqrt(2)
CHOI_INPUT = np.outer(BELL, BELL)


def positive_root(matrix):
    eigenvalues, basis = np.linalg.eigh(matrix)
    return (basis * np.sqrt(np.maximum(eigenvalues, 0))) @ basis.conj().T


def concurrence(matrix):
    root = positive_root(matrix)
    spin_flipped = SPIN_FLIP @ matrix.conj() @ SPIN_FLIP
    roots = np.sqrt(np.maximum(np.linalg.eigvalsh(root @ spin_flipped @ root), 0))
    return max(0, roots[-1] - roots[:-1].sum())


def apply_qubit_map(state, kraus):
    result = np.zeros((4, 4), dtype=complex)
    for operator in kraus:
        local = np.kron(np.eye(2), operator)
        result += local @ state @ local.conj().T
    return result


def excitation(matrix):
    return matrix.diagonal()[1::2].sum().real


def flagged_channel(rng):
    # One isometry with two separately retained CP branches.
    random_matrix = rng.normal(size=(8, 2)) + 1j * rng.normal(size=(8, 2))
    isometry = np.linalg.qr(random_matrix)[0]
    kraus = isometry.reshape(4, 2, 2)
    return tuple(np.split(kraus, 2))


def check_flagged_bounds():
    rng = np.random.default_rng(4183)
    for _ in range(100):
        trial = rng.normal(size=4) + 1j * rng.normal(size=4)
        trial /= np.linalg.norm(trial)
        state = np.outer(trial, trial.conj())
        first, second = (flagged_channel(rng) for _ in range(2))
        choi_sets = [[apply_qubit_map(CHOI_INPUT, branch) for branch in instrument] for instrument in (first, second)]
        bounds = []
        for choi in choi_sets:
            total = sum(concurrence(block) for block in choi)
            error = sum(excitation(block) for block in choi)
            assert total <= 2 * np.sqrt(error * (1 - error)) + 1e-8
            bounds.append(total)
        after_first = [apply_qubit_map(state, branch) for branch in first]
        np.testing.assert_allclose(
            sum(concurrence(output) for output in after_first),
            concurrence(state) * bounds[0],
            atol=2e-7,
        )
        outputs = [apply_qubit_map(early, late) for early in after_first for late in second]
        assert sum(concurrence(output) for output in outputs) <= concurrence(state) * np.prod(bounds) + 2e-7
    print("Verified flagged concurrence factorization and the sequential bound on 100 random examples.")

    error = 0.0093
    keep = np.diag(np.sqrt([1 - error, error]))
    flip = np.array([[0, np.sqrt(1 - error)], [np.sqrt(error), 0]])
    filtered = [apply_qubit_map(CHOI_INPUT, [kraus]) for kraus in (keep, flip)]
    np.testing.assert_allclose(sum(excitation(state) for state in filtered), error)
    np.testing.assert_allclose(
        sum(concurrence(state) for state in filtered),
        2 * np.sqrt(error * (1 - error)),
    )


def read_ramsey(page):
    traces = {}
    for name, color, count in (("up", (0.122, 0.467, 0.706), 8), ("down", (0.839, 0.153, 0.157), 4)):
        points = []
        for path in page.get_drawings():
            if (
                path["fill"] is None
                or tuple(round(channel, 3) for channel in path["fill"]) != color
                or len(path["items"]) != count
            ):
                continue
            box = path["rect"]
            x, y = (box.x0 + box.x1) / 2, (box.y0 + box.y1) / 2
            if not 99.36 <= y <= 172.46:
                continue
            contrast = (135.90741 - y) / 73.092
            if 350.50275 <= x <= 450.59399:
                points.append((280 + (x - 350.50275) * 20 / 38.49737, contrast))
            if 460.60449 <= x <= 560.69574:
                points.append((1280 + (x - 467.39056) * 20 / 33.92847, contrast))
        assert len(points) == 99
        traces[name] = np.array(sorted(points)).T
    return traces


def fit_frequency(trace, branch_center):
    time, value = trace
    later = time > 500

    def loss(frequency_mhz):
        phase = (2 * np.pi / 1000) * frequency_mhz * (time - 280)
        design = np.column_stack((np.cos(phase), np.sin(phase), np.ones_like(phase), later))
        fit = np.linalg.lstsq(design, value, rcond=None)[0]
        return np.mean((design @ fit - value) ** 2)

    # The visible windows are about 1 us apart and have near-1 MHz aliases.
    # Search on the published physical branch and its two neighboring aliases.
    aliases = []
    for offset in (-1, 0, 1):
        center = branch_center + offset
        result = minimize_scalar(loss, bounds=(center - 0.2, center + 0.2), method="bounded")
        if not result.success:
            raise ArithmeticError(result.message)
        aliases.append((result.x, np.sqrt(result.fun)))
    return aliases


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    pdf = parser.parse_args().pdf.read_bytes()
    if hashlib.sha256(pdf).hexdigest() != SHA256:
        parser.error("PDF must match the arXiv edition used for figure digitization")
    check_flagged_bounds()
    with fitz.open(stream=pdf, filetype="pdf") as document:
        traces = read_ramsey(document[3])
    up, down = (fit_frequency(traces[key], center) for key, center in (("up", 58.56), ("down", 59.06)))
    for (freq_up, rms_up), (freq_down, rms_down) in zip(up, down):
        print(
            f"Ramsey pair: up={freq_up:.6f} MHz [RMS={rms_up:.5f}],"
            f" down={freq_down:.6f} MHz [RMS={rms_down:.5f}], splitting={freq_down-freq_up:.6f} MHz"
        )
    np.testing.assert_allclose(down[1][0] - up[1][0], 0.500, atol=0.005)
    # Report both population-only ceilings as conditional on local calibration.
    reported_contrasts = np.array([0.348, 0.344, 0.423])
    measured_average = (1 + reported_contrasts.mean()) / 2
    excitation_budget = 0.0093
    reset_coherence_bound = 2 * np.sqrt(excitation_budget * (1 - excitation_budget))
    print(f"Six-state average from the published contrasts: {measured_average:.6f}.")
    for resets in (1, 2):
        print(f"Classical memory ceiling with {resets} independent electron resets: {(2 + reset_coherence_bound**resets)/3:.6f}.")
    needed = (1 - np.sqrt(1 - 3 * (measured_average - 2 / 3))) / 2
    print(f"Required per-reset excitation calibration at the central value, two resets: less than {needed:.6f}.")


if __name__ == "__main__":
    main()
