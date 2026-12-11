"""Check finite well localization, the published fluxon Ramsey fit and echo scale."""

import argparse
from hashlib import sha256
from pathlib import Path

import numpy as np
from numpy.testing import assert_allclose
from scipy.integrate import quad
from scipy.linalg import eigh_tridiagonal
from scipy.ndimage import gaussian_filter1d
from scipy.optimize import brentq, least_squares


PDF_HASH = "2370a7e1c9c5382fdc735ccfa60601d68a29e45aa65aad689b28ba6bc17ffd4a"
PLOT_BLUE = (0.22743572294712067, 0.32547494769096375, 0.6431372761726379)
EJ, EC, EL = 8.11, 0.46, 0.24  # Energies divided by h, in GHz.
APPLIED_FLUX = 0.078
FLUX_QUANTUM = 2.067833848e-15
PLANCK = 6.62607015e-34


def circuit(grid_step):
    phase = grid_step * np.arange(-round(18 / grid_step), round(18 / grid_step) + 1)
    offset = 2 * np.pi * APPLIED_FLUX
    stationary_potential = -EJ * np.cos(phase - offset) + EL * phase**2 / 2
    kinetic = 4 * EC / grid_step**2
    energies, states = eigh_tridiagonal(
        2 * kinetic + stationary_potential,
        np.full(len(phase) - 1, -kinetic),
        select="i",
        select_range=(0, 1),
    )
    saddle = brentq(lambda phi: EJ * np.sin(phi - offset) + EL * phi, -3, -2)
    left = states[phase < saddle].T @ states[phase < saddle]
    right = states[phase >= saddle].T @ states[phase >= saddle]
    assert_allclose(left + right, np.eye(2), atol=1e-12)
    means = (phase[:, None] * states**2).sum(axis=0)
    return energies[1] - energies[0], means, saddle, (left, right), states**2


def record_ceilings(effects):
    survival = sum(np.sqrt(np.prod(np.diag(effect))) for effect in effects)
    bell = (1 + sum(np.sqrt(np.linalg.det(effect)) for effect in effects)) / 2
    return survival, bell


def gaussian_mark_ceiling(weights, grid_step, resolution):
    convolved = gaussian_filter1d(
        weights, resolution / grid_step, axis=0, mode="constant", truncate=9
    )
    assert_allclose(convolved.sum(axis=0), (1, 1), atol=1e-10)
    return np.sqrt(convolved[:, 0] * convolved[:, 1]).sum()


def check_partition_bounds():
    rng = np.random.default_rng(2189)
    for _ in range(96):
        raw = rng.normal(size=(12, 2)) + 1j * rng.normal(size=(12, 2))
        encoding, _ = np.linalg.qr(raw)
        cuts = np.split(encoding, (4, 9))
        effects = [cut.conj().T @ cut for cut in cuts]
        predicted_phase, predicted_bell = record_ceilings(effects)
        phase = 0.0
        bell = 0.0
        for cut in cuts:
            phase_operator = np.outer(cut[:, 0], cut[:, 1].conj())
            phase += np.linalg.svd(phase_operator, compute_uv=False).sum()
            # Recover each sector with its polar isometry.
            u, amplitudes, vh = np.linalg.svd(cut, full_matrices=False)
            decoder = vh.conj().T @ u.conj().T
            bell += abs(np.trace(decoder @ cut))**2 / 4
            assert_allclose(np.trace(decoder @ cut).real, amplitudes.sum(), atol=1e-13)
        assert_allclose(phase, predicted_phase.real, atol=1e-13)
        assert_allclose(bell, predicted_bell.real, atol=1e-13)


def load_ramsey(path):
    import fitz

    assert sha256(path.read_bytes()).hexdigest() == PDF_HASH
    with fitz.open(path) as pdf:
        points = []
        for mark in pdf[3].get_drawings():
            rect = mark["rect"]
            if (
                mark["type"] == "f"
                and mark["fill"] == PLOT_BLUE
                and len(mark["items"]) == 8
                and abs(rect.width - 1.75) < 0.02
                and 445 < rect.x0 < 537
                and 178 < rect.y0 < 273
            ):
                points.append(((rect.x0 + rect.x1) / 2, (rect.y0 + rect.y1) / 2))
    assert len(points) == 102
    x, y = np.array(sorted(points)).T
    time_us = (x - 449.931) / (534.488 - 449.931)
    population = 0.5 + (243.946 - y) * 0.1 / (266.589 - 243.946)
    on_axis = time_us < 1.001
    assert np.count_nonzero(on_axis) == 101
    return time_us[on_axis], population[on_axis]


def fit_ramsey(times, populations, exp_term, gaussian_term):
    def model(parameters):
        center, cosine, sine, freq, decay, quadratic = parameters
        phase = 2 * np.pi * freq * times
        return center + (cosine * np.cos(phase) + sine * np.sin(phase)) * np.exp(
            -decay * times - quadratic * times**2
        )

    max_exp = 50 if exp_term else 1e-12
    max_gaussian = 300 if gaussian_term else 1e-12
    fitted = least_squares(
        lambda parameters: model(parameters) - populations,
        [0.55, 0.01, 0.22, 7.1, min(1.1, max_exp / 2), min(1.1, max_gaussian / 2)],
        bounds=([0, -0.5, -0.5, 5, 0, 0], [1, 0.5, 0.5, 9, max_exp, max_gaussian]),
    )
    _, cosine, sine, freq, decay, quadratic = fitted.x
    amplitude = np.hypot(cosine, sine) * np.exp(-0.5 * decay - 0.25 * quadratic)
    rms = np.linalg.norm(fitted.fun) / np.sqrt(len(times))
    return freq, amplitude, decay, quadratic, rms


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("earnest_pdf", type=Path)
    times, populations = load_ramsey(parser.parse_args().earnest_pdf)
    for exp_term, gaussian_term in ((True, False), (False, True), (True, True)):
        freq, amplitude, decay, quadratic, rms = fit_ramsey(
            times, populations, exp_term, gaussian_term
        )
        print(
            f"{len(times)} points, exponential={exp_term}, Gaussian={gaussian_term}: "
            f"frequency={freq:.5f} MHz, half-us amplitude={amplitude:.6f}, "
            f"linear={decay:.6f}, quadratic={quadratic:.6f}, residual RMS={rms:.6f}"
        )
    central_visibility = 2 * amplitude
    for step in (0.02, 0.01, 0.005):
        gap, means, saddle, effects, densities = circuit(step)
        floor, bell = record_ceilings(effects)
        print(
            f"step={step:.3f}, gap={gap:.8f} GHz, phase means={means}, "
            f"barrier={saddle:.6f}, phase ceiling={floor:.8f}, Bell ceiling={bell:.8f}"
        )
    left, right = effects
    print(f"opposite-side tails={left[0, 0]:.9g}, {right[1, 1]:.9g}")
    selection_upper = (1 - central_visibility) / (1 - floor)
    rate_upper = -np.log1p(-selection_upper) / 0.5e-6
    slope_hz_per_flux_quantum = 2 * np.pi * EL * np.abs(means[1] - means[0]) * 1e9
    current = PLANCK * slope_hz_per_flux_quantum / FLUX_QUANTUM
    print(
        f"model-attributed 0.5-us selected fraction <= {selection_upper:.6f}, "
        f"rate <= {rate_upper:.1f}/s, current difference={current * 1e9:.5f} nA"
    )
    for resolution in (0.25, 0.5, 1.0, 1.5, 2.0):
        ceiling = gaussian_mark_ceiling(densities, step, resolution)
        print(f"Gaussian phase readout resolution={resolution:.2f}, phase ceiling={ceiling:.8f}")
    threshold = brentq(
        lambda resolution: gaussian_mark_ceiling(densities, step, resolution) - central_visibility,
        0.5, 2.0,
    )
    print(f"Gaussian mark needs resolution >= {threshold:.6f} to allow this much contrast")
    kernel = quad(lambda x: np.sin(x)**4 / x**3, 0, 150, limit=400)[0]
    assert_allclose(kernel, np.log(2), atol=2e-5)
    echo_time = 1 / (np.sqrt(2 * kernel) * 2 * np.pi * slope_hz_per_flux_quantum * 1.3e-6)
    print(f"ideal Hahn echo for quoted 1/f amplitude={echo_time * 1e6:.4f} us")
    check_partition_bounds()
    print("96 multirank partitions checked against singular values and optimal recovery")


if __name__ == "__main__":
    main()
