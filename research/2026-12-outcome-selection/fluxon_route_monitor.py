"""Recheck a published phase-slip spectrum and a prospective route monitor.

Use Python with PyMuPDF, NumPy and SciPy. The input is the arXiv 2502.07043
PDF with the checksum below. The color cells are published reflected-signal
values, not single-shot outcomes.
"""

import argparse
from collections import defaultdict
from hashlib import sha256
from pathlib import Path

import fitz
import numpy as np
from scipy.integrate import trapezoid
from scipy.linalg import eigh, expm
from scipy.ndimage import gaussian_filter1d
from scipy.optimize import least_squares
from scipy.special import factorial


PDF_SHA256 = "5b2e9c950d46fb617d64e4732b2d5a9c54f7408964d76715b801467a4dfbf6ed"
INDUCTIVE = 34.4
SINGLE = 1.03
DOUBLE = 0.05
RESONATOR = 5.264
COUPLING = 1.146


def published_panel(pdf):
    if sha256(pdf.read_bytes()).hexdigest() != PDF_SHA256:
        raise ValueError("The PDF differs from the archived arXiv version")
    cells = defaultdict(list)
    with fitz.open(pdf) as document:
        paths = document[2].get_drawings()
    for path in paths:
        rect, fill = path["rect"], path["fill"]
        if (path["type"] != "f" or fill is None or not 0.59 < rect.width < 0.61
                or not 0.69 < rect.height < 0.72 or not 353.18 < rect.x0 < 436.68
                or not 84.04 < rect.y0 < 168.45):
            continue
        x = round((rect.x0 + rect.x1) / 2, 2)
        y = (rect.y0 + rect.y1) / 2
        cells[x].append((y, fill[1]))  # Viridis green is monotone on the scale.
    assert len(cells) == 139 and all(len(column) == 119 for column in cells.values())
    tracks = [path for path in paths if len(path["items"]) == 11
              and abs(path["rect"].x0 - 394.935) < 0.01 and path["type"] == "s"]
    fit_ordinates = sorted((track["items"][0][1].y for track in tracks), reverse=True)
    assert len(fit_ordinates) == 2
    return cells, 17.15 - (np.array(fit_ordinates) - 84.063) * 0.30 / 84.385


def ridge_fit(cells, smoothing, upper_cut):
    flux, frequency, branches = [], [], []
    for x, points in sorted(cells.items()):
        phi = (x - 394.935) * 0.002 / (394.935 - 365.11868)
        if not -0.00240 <= phi <= -0.00010:
            continue
        y, green = np.array(sorted(points)).T
        ghz = 17.15 - (y - 84.063) * 0.30 / 84.385
        trace = gaussian_filter1d(green, smoothing)
        bands = ((-1, 16.865, 16.982), (1, 17.008, 17.14))
        for branch, low, high in bands:
            if branch == 1 and abs(phi) < upper_cut:
                continue
            candidates = np.flatnonzero((low <= ghz) & (ghz <= high))
            flux.append(phi)
            frequency.append(ghz[candidates[np.argmax(trace[candidates])]])
            branches.append(branch)
    flux, frequency, branches = map(np.array, (flux, frequency, branches))

    def residual(params):
        middle, half_gap, slope = params
        return (middle + branches * np.hypot(half_gap, slope * flux) - frequency) * 1000

    result = least_squares(residual, [16.992, 0.035, 34], loss="soft_l1", f_scale=6,
                           bounds=([16.96, 0, 20], [17.02, 0.08, 70]))
    return 2000 * result.x[1], np.sqrt(np.mean(result.fun**2))


def hamiltonian(double, limit, cavity_levels, flux=0):
    fluxons = np.arange(-limit, limit + 1)
    hopping = np.diag(INDUCTIVE / 2 * (fluxons - flux)**2)
    for step, strength in ((1, -SINGLE / 2), (2, double / 2)):
        upper = np.diag(np.full(fluxons.size - step, strength), step)
        hopping += upper + upper.T
    oscillators = np.arange(cavity_levels)
    ladder = np.diag(np.sqrt(oscillators[1:]), 1)
    full = (np.kron(hopping, np.eye(cavity_levels))
            + np.kron(np.eye(fluxons.size), np.diag(RESONATOR * oscillators))
            + COUPLING * np.kron(np.diag(fluxons - flux), ladder + ladder.T))
    return fluxons, hopping, full


def flux_pair(energies, basis, fluxons, cavity_levels):
    weights = np.sum(np.abs(basis.reshape(fluxons.size, cavity_levels, -1))**2, axis=1)
    occupied = np.flatnonzero(np.sum(weights[np.abs(fluxons) == 1], axis=0) > 0.9)[:2]
    assert occupied.size == 2
    return energies[occupied] - energies[0]


def transport(limit, cavity_levels, time_points, monitor_rates=()):
    fluxons, hopping, full = hamiltonian(DOUBLE, limit, cavity_levels)
    energies, basis = eigh(full)
    pair = flux_pair(energies, basis, fluxons, cavity_levels)
    stop = 1 / (2 * np.diff(pair)[0])
    oscillator_levels = np.arange(cavity_levels)
    shift = -COUPLING / RESONATOR
    initial = np.zeros((fluxons.size, cavity_levels))
    initial[limit + 1] = shift**oscillator_levels / np.sqrt(factorial(oscillator_levels))
    initial = initial.ravel() / np.linalg.norm(initial)
    samples = np.linspace(0, stop, time_points)
    amplitudes = basis @ ((basis.T @ initial)[:, None] * np.exp(-2j * np.pi * energies[:, None] * samples))
    amplitudes = amplitudes.reshape(fluxons.size, cavity_levels, -1)
    populations = np.sum(np.abs(amplitudes)**2, axis=1)
    center, target = limit, limit - 1
    flux_overlap = np.einsum("kt,jkt->jt", amplitudes[center].conj(), amplitudes)
    inbound = 4 * np.pi * hopping[center, :, None] * flux_overlap.imag
    inbound_count = trapezoid(np.maximum(inbound, 0).sum(axis=0), x=samples)
    dwell_ns = trapezoid(populations[center], x=samples)
    observed = populations[target, -1]

    results = []
    projection = np.diag(np.repeat(fluxons == 0, cavity_levels).astype(float))
    generator = -2j * np.pi * full
    for rate in monitor_rates:
        survived = expm(stop * (generator - rate * projection / 2)) @ initial
        return_without_mark = np.sum(np.abs(survived.reshape(fluxons.size, cavity_levels)[target])**2)
        results.append((rate, 1 - np.vdot(survived, survived).real, return_without_mark))
    return np.array([stop, observed, populations[center].max(), dwell_ns, inbound_count]), results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    args = parser.parse_args()
    cells, tracks = published_panel(args.pdf)
    gap_grid = [ridge_fit(cells, smoothing, cut) for smoothing in (1, 1.5, 2, 2.5)
                for cut in (0.0008, 0.001, 0.0012)]
    print(f"Figure cells: {sum(map(len, cells.values())):,}, author zero-flux tracks {tracks} GHz")
    print(f"Independent ridge gap range {min(g for g, _ in gap_grid):.3f} to "
          f"{max(g for g, _ in gap_grid):.3f} MHz across 12 extraction settings")
    for double in (DOUBLE, 0):
        fluxons, _, full = hamiltonian(double, 4, 9)
        pair = flux_pair(*eigh(full), fluxons, 9)
        print(f"E_s,2/h={double:.3f} GHz: full-model pair {pair} GHz, gap {1000*np.diff(pair)[0]:.3f} MHz")
        if double:
            np.testing.assert_allclose(np.diff(pair), np.diff(tracks), atol=0.0005, rtol=0)
            print(f"  Reconstructed track center offset {(tracks-pair).mean()*1000:.3f} MHz")

    final, marked = transport(4, 9, 20001, [0.001, 0.1, 1, 10, 50, 100, 500, 1000])
    fine, _ = transport(5, 11, 40001)
    np.testing.assert_allclose(final, fine, atol=2e-5, rtol=0)
    stop, transfer, peak, dwell, inbound = final
    print(f"Time={stop:.6f} ns; transfer={transfer:.8f}; peak intermediate={peak:.8f}")
    print(f"Expected intermediate dwell={dwell*1000:.5f} ps; inbound count={inbound:.7f}")
    print(f"Bell path transfer without central visit >= {transfer-inbound:.7f}")
    print(f"Maximum compulsory intermediate dwell for all transferred histories: {dwell*1000/transfer:.5f} ps")
    print(f"Required passive mark rate for 90% detection >= {-np.log(0.1)/dwell:.3f} /ns")
    np.testing.assert_allclose(marked[0][1] / marked[0][0], dwell, atol=3e-5, rtol=0)
    for rate, mark_probability, no_mark_transfer in marked:
        print(f"Monitor {rate:8g} /ns: mark={mark_probability:.8f}, transfer without mark={no_mark_transfer:.8f}")


if __name__ == "__main__":
    main()
