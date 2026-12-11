"""Replay published helium correlations and check the free-fall phase test.

Usage: python helium_motional_gravity_check.py PATH_TO_ZENODO_FIGURE_FILES
Figure tables are from https://zenodo.org/records/17939482.
"""

import argparse
import hashlib
import math
from pathlib import Path

import numpy as np


FIGURE_HASHES = {
    "Fig3b_E.txt": "2213944af1f64ab749e62a4cbe8bc13b",
    "Fig3b_E_uncorrelated.txt": "c299f96d64e7c2ee9dd82b7968afd606",
    "Fig3c_C.txt": "5e3eaedd9b6f346a69bc9ef8dcc88805",
}

# Athreya et al., arXiv:2609.02009, Table I, in its printed order.
ANGLES = np.array([[-1.436, -0.652], [-1.436, 0.919],
                   [-3.007, -0.652], [-3.007, 0.919]])
CORRELATIONS = np.array([0.385, -0.818, 0.601, 0.714])
ERRORS = np.array([0.093, 0.076, 0.087, 0.089])
CHSH_SIGNS = np.array([1, -1, 1, 1])


def read_figures(directory):
    tables = {}
    for name, expected_hash in FIGURE_HASHES.items():
        path = directory / name
        assert hashlib.md5(path.read_bytes()).hexdigest() == expected_hash, name
        tables[name] = np.loadtxt(path, delimiter=",")
    return tables


def fit_contrast(table):
    phase, correlation = table.T
    design = np.column_stack((np.ones(len(phase)), np.cos(phase), np.sin(phase)))
    offset, cosine, sine = np.linalg.lstsq(design, correlation, rcond=None)[0]
    return offset, math.hypot(cosine, sine)


def verify_analyzers(chsh_cap):
    # A local equatorial observable is Pauli X rotated about the path Z axis.
    phases = np.exp(1j * ANGLES)
    local = np.zeros((4, 2, 2, 2), dtype=complex)
    local[:, :, 0, 1] = phases.conj()
    local[:, :, 1, 0] = phases
    correlators = np.array([np.kron(a, b) for a, b in local])
    assert np.all(np.diagonal(correlators, axis1=1, axis2=2) == 0)
    bell_operator = np.einsum("j,jab->ab", CHSH_SIGNS, correlators)
    assert np.isclose(np.linalg.norm(bell_operator, ord=2), chsh_cap)

    # The proposed local path swap changes the sign of B's phase. A diagonal
    # phase correction undoes classical drift and preserves the tagged mixture.
    generator = np.random.default_rng(771)
    weights = generator.uniform(size=500)
    drift = generator.normal(size=(500, 2))
    for parity, branch in [(1, 3), (-1, 2)]:
        first_branch = 0 if parity == 1 else 1
        for weight, (phase_a, phase_b) in zip(weights, drift):
            state = np.zeros(4, dtype=complex)
            state[first_branch] = math.sqrt(weight)
            state[branch] = math.sqrt(1 - weight)
            phases_by_path = np.exp(1j * np.array([0, phase_b, phase_a, phase_a + phase_b]))
            noisy = state * phases_by_path
            relative_phase = phases_by_path[branch] / phases_by_path[first_branch]
            assert np.isclose(relative_phase, np.exp(1j * (phase_a + parity * phase_b)))
            corrected = noisy * phases_by_path.conj()
            assert np.allclose(corrected, state)
            tagged = np.diag(np.abs(noisy)**2)
            corrected_tagged = phases_by_path.conj()[:, None] * tagged * phases_by_path[None, :]
            assert np.allclose(corrected_tagged, tagged)
            assert np.allclose(np.einsum("jab,ba->j", correlators, corrected_tagged), 0)


def verify_acceleration(k_eff, pulse_spacing):
    time = np.linspace(0, 2 * pulse_spacing, 20001)
    triangle = k_eff * np.minimum(time, 2 * pulse_spacing - time)
    response = k_eff * pulse_spacing**2
    assert np.isclose(np.trapezoid(triangle, time), response, atol=1e-12)
    for frequency in (31.0, 300.0, 1000.0, 1 / pulse_spacing, 3500.0):
        omega = 2 * math.pi * frequency
        numeric = np.trapezoid(triangle * np.exp(1j * omega * time), time)
        analytic = k_eff * (np.expm1(1j * omega * pulse_spacing) / (1j * omega))**2
        assert np.isclose(numeric, analytic, rtol=1e-6, atol=1e-10)

    generator = np.random.default_rng(981)
    base = generator.normal(size=(2, 250_000))
    for correlation in (-0.75, 0.0, 0.6, 1.0):
        phase_a = 0.43 * base[0]
        phase_b = 0.37 * (correlation * base[0] + math.sqrt(1 - correlation**2) * base[1])
        loss_plus = abs(np.exp(1j * (phase_a + phase_b)).mean())
        loss_minus = abs(np.exp(1j * (phase_a - phase_b)).mean())
        covariance = 0.43 * 0.37 * correlation
        assert abs(0.5 * math.log(loss_minus / loss_plus) - covariance) < 0.002


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("figure_directory", type=Path)
    tables = read_figures(parser.parse_args().figure_directory)
    for name in ("Fig3b_E.txt", "Fig3b_E_uncorrelated.txt"):
        offset, contrast = fit_contrast(tables[name])
        print(f"{name}: {len(tables[name])} points, offset={offset:.5f}, contrast={contrast:.5f}")
    peak = tables["Fig3c_C.txt"][np.argmax(tables["Fig3c_C.txt"][:, 1])]
    print(f"Fig3c_C.txt: restricted witness {peak[1]:.7f} at {peak[0]:.7f} rad")

    score = CHSH_SIGNS @ CORRELATIONS
    uncertainty = np.linalg.norm(ERRORS)
    separation_a, separation_b = ANGLES[-1] - ANGLES[0]
    chsh_cap = 2 * math.sqrt(1 + abs(math.sin(separation_a) * math.sin(separation_b)))
    early_fraction = 1 - score / chsh_cap
    print(f"Table I: CHSH={score:.3f} +/- {uncertainty:.3f}, accepted point bound={early_fraction:.5f}")
    print(f"Accepted bound using score one reported standard error lower={early_fraction + uncertainty / chsh_cap:.5f}")
    assert math.isclose(score, 2.518)
    assert 0.109 < early_fraction < 0.111
    verify_analyzers(chsh_cap)

    pulse_spacing = 350e-6
    bragg_wavelength = 1083.19e-9
    atom_mass = 4.00260325413 * 1.66053906892e-27
    hbar = 1.054571817e-34
    k_eff = math.sqrt(2) * 2 * math.pi / bragg_wavelength
    max_separation = hbar * k_eff * pulse_spacing / atom_mass
    pair_response = 2 * k_eff * pulse_spacing**2
    shake = 0.10
    attenuation = math.exp(-0.5 * (pair_response * shake)**2)
    print(f"Max arm separation={max_separation * 1e6:.3f} um; aligned phase response={pair_response:.5f} rad/(m/s^2)")
    print(f"Common Gaussian acceleration at {shake:.2f} m/s^2 rms: D_plus={attenuation:.6f}, D_minus=1")
    verify_acceleration(k_eff, pulse_spacing)
    print("Verified 1,000 state/phase examples, five response frequencies and four covariance cases.")


if __name__ == "__main__":
    main()
