#!/usr/bin/env python3
"""Test central fringe consistency without inventing a count likelihood.

Data: Henke et al., DOI 10.5281/zenodo.22145272, CC BY 4.0.
The inputs are processed intensities; phase points are not acquisition times.
Neither least-squares residuals nor gain intervals below are confidence regions.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import numpy as np

BASE = Path(__file__).resolve().parents[1]
DATA = BASE / "data/henke_calibration_data.json"


def harmonic_fit(phase, intensities):
    phase = np.asarray(phase)
    intensities = np.asarray(intensities)
    design = np.column_stack([np.ones_like(phase), np.cos(phase), np.sin(phase)])
    coefficients = np.linalg.lstsq(design, intensities, rcond=None)[0].T
    residual = intensities - design @ coefficients.T
    return coefficients, residual


def phasor_segment(z1, z2):
    direction = z1 - z2
    if abs(direction) < 1e-15:
        weight = 0.0
    else:
        weight = float(np.clip(-np.real(np.conj(direction) * z2) / abs(direction)**2, 0, 1))
    closest = z2 + weight * direction
    return {
        "minimum": float(abs(closest)),
        "maximum": float(max(abs(z1), abs(z2))),
        "nearest_weight_port1": weight,
        "nearest_point": [float(closest.real), float(closest.imag)],
    }


def describe(coefficients, residual):
    c = np.asarray(coefficients)
    assert np.all(c[:, 0] > 0)
    z = (c[:, 1] + 1j * c[:, 2]) / c[:, 0]
    summed = c.sum(axis=0)
    total_z = (summed[1] + 1j * summed[2]) / summed[0]
    return {
        "coefficients_offset_cos_sin": c.tolist(),
        "conditional_phasors_real_imag": np.column_stack([z.real, z.imag]).tolist(),
        "conditional_visibilities": abs(z).tolist(),
        "summed_phasor_without_gain_change": [float(total_z.real), float(total_z.imag)],
        "summed_visibility_without_gain_change": float(abs(total_z)),
        "arbitrary_positive_constant_port_gain_visibility_range": phasor_segment(*z),
        "processed_intensity_rms_residual_per_port": np.sqrt(np.mean(residual**2, axis=0)).tolist(),
        "harmonic_dc_probability_normalizer": float(2*summed[0]),
    }


def main():
    source = json.loads(DATA.read_text())
    fit_results, direct_results = {}, {}
    largest_coefficient_difference = 0.
    projector_error = 0.
    for setting in source["fringe_settings"]:
        label = setting["label"]
        c, residual = harmonic_fit(setting["phase_radians"], setting["processed_intensity_two_ports"])
        cf, rf = harmonic_fit(setting["authors_fitted_phase_radians"],
                              setting["authors_fitted_intensity_two_ports"])
        direct_results[label] = describe(c, residual)
        fit_results[label] = describe(cf, rf)
        direct_results[label]["sample_mean_to_harmonic_dc_normalization_ratio"] = (
            setting["si6_probability_normalizer"] / (2*c[:, 0].sum()))
        largest_coefficient_difference = max(largest_coefficient_difference, float(np.max(abs(c-cf))))
        ps = [np.asarray(p["real"]) + 1j*np.asarray(p["imag"]) for p in setting["photon_projectors"]]
        projector_error = max(projector_error, float(np.max(abs(sum(ps)-np.eye(2)))),
                              *[float(np.max(abs(p@p-p))) for p in ps])

    ranges = {j: r["arbitrary_positive_constant_port_gain_visibility_range"]
              for j, r in direct_results.items()}
    gap = ranges["Z"]["minimum"] - ranges["Y"]["maximum"]
    assert gap > .32
    assert largest_coefficient_difference < 1e-6
    assert projector_error < 1e-12
    largest_v = max(max(r["conditional_visibilities"]) for r in direct_results.values())
    result = {
        "status": "PASS: deterministic central-curve inconsistency for the shared-marginal model",
        "interpretation": "Not statistical significance, a collapse detection, or an experimental confidence limit",
        "input_sha256": hashlib.sha256(DATA.read_bytes()).hexdigest(),
        "source_fitted_curves": fit_results,
        "independent_processed_OLS": direct_results,
        "maximum_coefficient_difference": largest_coefficient_difference,
        "projector_completeness_and_idempotence_max_error": projector_error,
        "phase_and_gain_independent_Z_minus_Y_visibility_gap": gap,
        "necessary_scalar_contrast_factor_Y_over_Z_at_most": ranges["Y"]["maximum"]/ranges["Z"]["minimum"],
        "conditional_state_drift_only_trace_distance_at_least": gap/2,
        "no_gain_change_Y_over_Z": direct_results["Y"]["summed_visibility_without_gain_change"] /
                                    direct_results["Z"]["summed_visibility_without_gain_change"],
        "largest_individual_visibility": largest_v,
        "uniform_independent_dephasing_central_cap_from_one_fringe": 1-largest_v,
        "caveats": [
            "Central processed sinusoid estimates only; no covariance or uncertainty inferred.",
            "Unknown positive constant port gains and a common phase offset per setting are allowed in the radial interval test.",
            "Phase-dependent acceptance, additive/background/envelope errors, source drift, or a changed electron POVM can violate the tested package.",
            "The trace-distance consequence applies only if all mismatch is attributed to changed electron states under the same readout.",
            "The per-fringe cap assumes stable acquisition, calibrated phase readout and an independent uniform path-dephasing channel.",
        ],
    }
    path = BASE / "results/calibration_consistency_results.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({"status":result["status"], "visibility_ranges":ranges,
                      "gap":gap, "largest_visibility":largest_v,
                      "central_one_fringe_cap":1-largest_v,
                      "coefficient_crosscheck_error":largest_coefficient_difference}, indent=2))


if __name__ == "__main__":
    main()
