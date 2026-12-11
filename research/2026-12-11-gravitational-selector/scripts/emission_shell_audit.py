#!/usr/bin/env python3
"""Audit the project's emission/recoil repair, not a microscopic material model.

Run from any directory. Outputs go to ../results by default. All spectra and
couplings in this file are illustrative. No experimental data are fitted here.
The companion dephasing-data analysis handles measured source data separately.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
import scipy
from scipy.constants import c as LIGHT_C, e, electron_mass
from scipy.linalg import expm
from scipy.optimize import brentq


REST_EV = electron_mass * LIGHT_C**2 / e


def shell(epsilon, theta, omega=0.0, target_kg=1e-20, incident_ev=2e5):
    """Exact relativistic electron; nonrelativistic target COM. Momenta*c in eV.

    Rationalizing p_in-p_z avoids subtracting two ~5e5 eV numbers. Scaling
    recoil energy before root finding avoids an absolute tolerance larger
    than the recoil energy itself. theta is in radians, energies in eV.
    """
    mass_ev = target_kg * LIGHT_C**2 / e
    p0 = np.sqrt(incident_ev * (incident_ev + 2 * REST_EV))
    px = epsilon * np.sin(theta)
    recoil_scale = epsilon**2 / (2 * mass_ev)

    def components(ratio):
        loss = epsilon + omega + recoil_scale * ratio
        te = incident_ev - loss
        pz = np.sqrt(te * (te + 2 * REST_EV) - px**2)
        qz = (loss * (2 * (incident_ev + REST_EV) - loss) + px**2) / (p0 + pz)
        qz -= epsilon * np.cos(theta)
        return te, pz, qz

    def equation(ratio):
        return ratio - (components(ratio)[2] / epsilon)**2

    upper = 1.0
    while equation(upper) < 0:
        upper *= 2
        if upper > 1e8:
            raise ValueError("No low-recoil branch in specified range")
    ratio = brentq(equation, 0.0, upper, xtol=2e-14, rtol=2e-14)
    te, pz, qz = components(ratio)
    recoil = recoil_scale * ratio
    ep = np.array([-px, 0.0, pz])
    photon = np.array([px, 0.0, epsilon * np.cos(theta)])
    material = np.array([0.0, 0.0, qz])
    momentum_error = float(np.max(np.abs(ep + photon + material - [0, 0, p0])))
    reconstructed_te = np.dot(ep, ep) / (np.sqrt(REST_EV**2 + np.dot(ep, ep)) + REST_EV)
    energy_error = abs(reconstructed_te + epsilon + omega + recoil - incident_ev)
    return dict(photon_ev=float(epsilon), angle_deg=float(np.rad2deg(theta)),
                material_internal_ev=float(omega), target_kg=float(target_kg),
                outgoing_electron_ev=float(te), recoil_momentum_ev_c=float(qz),
                recoil_energy_ev=float(recoil), momentum_error_ev_c=momentum_error,
                energy_error_ev=float(energy_error), photon_band_ratio=float(abs(px) / epsilon))


def projector(n, index):
    p = np.zeros((n, n), complex)
    p[index, index] = 1
    return p


def apply_channel(rho, kraus):
    return sum(k @ rho @ k.conj().T for k in kraus)


def event_kraus(probability):
    p0, pa, pb = [projector(3, i) for i in range(3)]
    return [p0 + np.sqrt(1 - probability) * (pa + pb),
            np.sqrt(probability) * pa, np.sqrt(probability) * pb]


def lindblad_matrix(h, jumps):
    """Construct the Liouvillian by applying it to matrix units, independently
    of a vectorization identity. Column-major flattening is explicit."""
    n = len(h)
    columns = []
    for index in range(n * n):
        matrix_unit = np.zeros(n * n, complex)
        matrix_unit[index] = 1
        rho = matrix_unit.reshape((n, n), order="F")
        derivative = -1j * (h @ rho - rho @ h)
        for jump in jumps:
            rate = jump.conj().T @ jump
            derivative += jump @ rho @ jump.conj().T - (rate @ rho + rho @ rate) / 2
        columns.append(derivative.flatten(order="F"))
    return np.array(columns).T


def run_audit():
    # Grid, plus an independent high-precision check in team/emission_theory_check.py.
    rows = [shell(energy, np.deg2rad(angle), omega)
            for energy in np.linspace(1.55, 3.10, 21)
            for angle in np.linspace(10.0, 70.0, 31)
            for omega in (0.0, 0.02, 0.08)]
    max_energy = max(row["energy_error_ev"] for row in rows)
    max_momentum = max(row["momentum_error_ev_c"] for row in rows)
    assert max_energy < 2e-10 and max_momentum < 2e-10
    assert max(row["photon_band_ratio"] for row in rows) < 1

    # Finite-band mirror doublets: equal internal records and equal sign phases
    # factor a Bell sign state from all unresolved frequency/angle/sideband modes.
    bell = np.array([0, 1, 1, 0], complex) / np.sqrt(2)
    bell_rho = np.outer(bell, bell.conj())
    rngs = [np.random.default_rng(seed) for seed in (20261211, 20261212, 20261213)]
    mirror_error = 0.0
    gram_error = 0.0
    unitarity_error = 0.0
    echo_error = 0.0
    trace_error = 0.0
    minimum_output_eigenvalue = 1.0
    for rng in rngs:
        for unused in range(100):
            amplitudes = rng.normal(size=20) + 1j * rng.normal(size=20)
            amplitudes /= np.linalg.norm(amplitudes)
            reduced_sign = sum(abs(a)**2 * bell_rho for a in amplitudes)
            mirror_error = max(mirror_error, float(np.max(abs(reduced_sign - bell_rho))))

            # An explicit conventional environment realizes the same dephasing.
            n = 5
            vectors = rng.normal(size=(n, 7)) + 1j * rng.normal(size=(n, 7))
            vectors /= np.linalg.norm(vectors, axis=1)[:, None]
            gram = vectors @ vectors.conj().T  # <R_j|R_i> convention
            prob = rng.random()
            extended = np.hstack([np.sqrt(1-prob) * vectors, np.sqrt(prob) * np.eye(n)])
            gram_prime = (1-prob) * gram + prob * np.eye(n)
            gram_error = max(gram_error, float(np.max(abs(extended @ extended.conj().T - gram_prime))))

            # Equal-energy asymptotic S matrix: an allowed unitary, not derived g.
            p = rng.random()
            phi = rng.uniform(-np.pi, np.pi)
            q = rng.random()
            sign = np.array([0, np.sqrt(p), np.sqrt(1-p)*np.exp(1j*phi)])
            ready = np.array([1., 0, 0], complex)
            generator = np.outer(sign, ready.conj()) + np.outer(ready, sign.conj())
            scattering = expm(-1j * np.arcsin(np.sqrt(q)) * generator)
            unitarity_error = max(unitarity_error, float(np.max(abs(scattering.conj().T @ scattering - np.eye(3)))))
            initial = np.outer(ready, ready.conj())
            emitted = scattering @ initial @ scattering.conj().T
            output = apply_channel(emitted, event_kraus(prob))
            echoed = scattering.conj().T @ output @ scattering
            expected_return = ((1-q) + q*np.sqrt(1-prob))**2 + prob*q*q*(p*p + (1-p)**2)
            echo_error = max(echo_error, abs(float(echoed[0, 0].real)-expected_return))
            trace_error = max(trace_error, abs(float(np.trace(output).real)-1))
            minimum_output_eigenvalue = min(minimum_output_eigenvalue, float(np.linalg.eigvalsh(output)[0]))
    assert max(mirror_error, gram_error, unitarity_error, echo_error, trace_error) < 5e-14
    assert minimum_output_eigenvalue > -1e-14

    # Complete positivity constraints: preserve ready/emission coherence a and
    # reduce inter-emission coherence to b. Setting a=1,b<1 is NOT a channel.
    invalid_cp = []
    for prob in (0.01, 0.1, 0.5, 1.0):
        b = 1-prob
        invalid = np.array([[1, 1, 1], [1, 1, b], [1, b, 1.]])
        a = np.sqrt(1-prob)
        valid = np.array([[1, a, a], [a, 1, b], [a, b, 1.]])
        assert np.linalg.eigvalsh(invalid)[0] < 0
        assert np.linalg.eigvalsh(valid)[0] > -1e-13
        invalid_cp.append(dict(c=prob, invalid_min_eigenvalue=float(np.linalg.eigvalsh(invalid)[0])))

    # Full interacting Hamiltonian vs asymptotic H0 must not be conflated.
    ready = np.array([1., 0, 0], complex)
    sign = np.array([0, 1, 1], complex) / np.sqrt(2)
    hint = np.outer(ready, sign.conj()) + np.outer(sign, ready.conj())
    pa, pb = projector(3, 1), projector(3, 2)
    adjoint_hint = sum(j @ hint @ j - (j @ hint + hint @ j)/2 for j in (pa, pb))
    assert np.max(abs(adjoint_hint + hint/2)) < 1e-14
    ground = (ready-sign)/np.sqrt(2)
    ground_injection = float(np.vdot(ground, adjoint_hint @ ground).real)
    assert abs(ground_injection - 0.5) < 1e-14
    emission_probability = []
    initial = np.outer(ready, ready.conj())
    for rate in (0., 0.01, 0.1, 1., 10., 100., 1000.):
        generator = lindblad_matrix(hint, [np.sqrt(rate)*pa, np.sqrt(rate)*pb])
        evolved = (expm(generator*np.pi/2) @ initial.flatten(order="F")).reshape((3, 3), order="F")
        assert abs(np.trace(evolved)-1) < 1e-12
        assert np.linalg.eigvalsh(evolved)[0] > -1e-12
        emission_probability.append(dict(lambda_over_g=rate, emitted_probability=float(1-evolved[0, 0].real)))
    assert abs(emission_probability[0]["emitted_probability"]-1) < 1e-14
    assert emission_probability[-1]["emitted_probability"] < 0.01
    return dict(status="PASS", interpretation="Project-candidate audit; synthetic null model, not a material prediction or data fit",
                versions=dict(numpy=np.__version__, scipy=scipy.__version__),
                constants=dict(electron_rest_energy_ev=REST_EV, target_kg=1e-20, incident_ev=200000),
                grid=dict(cases=len(rows), max_energy_residual_ev=max_energy, max_momentum_residual_ev_c=max_momentum,
                          recoil_momentum_range_ev_c=[min(r["recoil_momentum_ev_c"] for r in rows), max(r["recoil_momentum_ev_c"] for r in rows)],
                          recoil_energy_range_ev=[min(r["recoil_energy_ev"] for r in rows), max(r["recoil_energy_ev"] for r in rows)]),
                randomized_checks=dict(seeds=[20261211,20261212,20261213], cases=300,
                          mirror_sign_density_error=mirror_error, material_gram_dilation_error=gram_error,
                          unitary_error=unitarity_error, echo_error=echo_error, trace_error=trace_error,
                          minimum_output_eigenvalue=minimum_output_eigenvalue),
                invalid_no_emission_extension=invalid_cp,
                during_emission=dict(adjoint_interaction_factor=-0.5, ground_injection_units_hbar_g_lambda=ground_injection,
                                     emission_probabilities=emission_probability),
                sample_kinematics=[shell(2.25, np.deg2rad(45), omega) for omega in (0.,0.02,0.08)])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=Path(__file__).resolve().parents[1]/"results")
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    result = run_audit()
    output = json.dumps(result, indent=2)
    (args.output_dir/"emission_shell_results.json").write_text(output+"\n")
    print(output)


if __name__ == "__main__":
    main()
