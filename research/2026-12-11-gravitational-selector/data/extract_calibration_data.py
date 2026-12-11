#!/usr/bin/env python3
"""Read public numeric source artifacts; never execute the supplied notebooks.

Exports processed observations and exact Jones operators. No sampling errors,
Poisson counts, efficiencies or acquisition timestamps are synthesized.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.io import loadmat

HERE = Path(__file__).resolve().parent
SOURCE = None
ZIP_URL = "https://zenodo.org/api/records/22145272/files/Dataset_Henke_Entanglement.zip/content"


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def complex_json(array):
    a = np.asarray(array)
    return {"real": a.real.tolist(), "imag": a.imag.tolist()}


def operators(q_deg, h_deg):
    q, h = np.deg2rad([q_deg, h_deg])
    ch, sh = np.cos(2*h), np.sin(2*h)
    cq, sq = np.cos(q), np.sin(q)
    uh = np.array([[ch, sh], [sh, -ch]], dtype=complex)
    uq = np.array([[cq*cq+1j*sq*sq, (1-1j)*cq*sq],
                   [(1-1j)*cq*sq, sq*sq+1j*cq*cq]])
    ket = uq.conj().T @ uh.conj().T
    projectors = [np.outer(ket[:, j], ket[:, j].conj()) for j in range(2)]
    return uh, uq, projectors


def main():
    global SOURCE
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source_dir", type=Path, help="Extracted Dataset_Henke_Entanglement directory")
    parser.add_argument("--output", type=Path, default=HERE/"henke_calibration_data.json")
    args = parser.parse_args()
    SOURCE = args.source_dir
    source_files = ["Data/Figure3d_interference_pattern.mat",
                    "Data/SI_Figure6_fitted_interference_patterns.mat",
                    "Data/SI_Figure6_CL_maps_allAngles.mat", "SI_Figure6.m",
                    "Figure_2+3.ipynb", "SI_Figure_2+3+4.ipynb"]
    provenance = [{"member": f, "sha256": sha256(SOURCE/f),
                   "bytes": (SOURCE/f).stat().st_size, "archive_url": ZIP_URL}
                  for f in source_files]
    d = loadmat(SOURCE/source_files[0])
    duplicate = loadmat(SOURCE/source_files[1])
    array_names = [k for k in d if not k.startswith("__")]
    duplicate_equal = all(k in duplicate and np.array_equal(d[k], duplicate[k]) for k in array_names)
    settings = []
    pauli = [np.array([[0,1],[1,0]]), np.array([[0,-1j],[1j,0]]), np.diag([1,-1])]
    residuals = []
    for label, phase_key, q, h in [("X", "phiX", 30, 28), ("Y", "etaY", 74, 80), ("Z", "phiZ", 30, 95)]:
        uh, uq, ps = operators(q, h)
        y = np.column_stack([d[f"photon{label}{j}"].ravel() for j in (1,2)])
        fit = np.column_stack([d[f"fit{label}{j}"].ravel() for j in (1,2)])
        norm = 2*np.mean(y.sum(axis=1))
        settings.append({"label": label, "qwp_degrees": q, "hwp_degrees": h,
                         "phase_source_variable": phase_key,
                         "phase_radians": d[phase_key].ravel().tolist(),
                         "processed_intensity_two_ports": y.tolist(),
                         "si6_probability_normalizer": float(norm),
                         "si6_normalized_two_ports": (y/norm).tolist(),
                         "main_figure_display_normalizer": float(np.max(fit)),
                         "authors_fitted_phase_radians": d["t"].ravel().tolist(),
                         "authors_fitted_intensity_two_ports": fit.tolist(),
                         "U_H": complex_json(uh), "U_Q": complex_json(uq),
                         "photon_projectors": [complex_json(p) for p in ps],
                         "port1_bloch_vector": [float(np.trace(p@ps[0]).real) for p in pauli]})
        residuals += [float(np.max(abs(sum(ps)-np.eye(2))))]
        residuals += [float(np.max(abs(p@p-p))) for p in ps]
    cl = loadmat(SOURCE/source_files[2])
    scalar = lambda k: int(np.asarray(cl[k]).ravel()[0])
    left = [scalar("y_left")-1, scalar("x_left")-1]
    right = [scalar("y_right")-1, scalar("x_right")-1]
    def cl_values(pixel):
        return np.stack([cl[f"detector{j}"][:,:,pixel[0],pixel[1]] for j in (1,2)], axis=-1).tolist()
    polarimetry = {"qwp_degrees": cl["QWP"].ravel().tolist(),
                  "hwp_degrees": cl["HWP"].ravel().tolist(),
                  "selected_pixel_yx_zero_based": {"left": left, "right": right},
                  "source_array_shape": list(cl["detector1"].shape),
                  "array_axis_order": ["QWP", "HWP", "y", "x"],
                  "exported_axis_order": ["QWP", "HWP", "detector_port"],
                  "processed_left": cl_values(left), "processed_right": cl_values(right)}
    payload = {"description": "Processed source intensities, not raw event counts; no reported per-point uncertainty/covariance.",
               "public_dataset_doi": "10.5281/zenodo.22145272",
               "paper_url": "https://www.nature.com/articles/s41567-026-03508-9",
               "supplement_url": "https://static-content.springer.com/esm/art%3A10.1038%2Fs41567-026-03508-9/MediaObjects/41567_2026_3508_MOESM1_ESM.pdf",
               "provenance": provenance, "fringe_settings": settings, "polarimetry": polarimetry,
               "conventions": {"basis": "electron path first, laboratory photon polarization second",
                 "photon_operator": "P_j = U_Q(q)^dagger U_H(h)^dagger |j><j| U_H(h) U_Q(q)",
                 "electron_equatorial_operator": "E(phi) = [[1,exp(+i phi)],[exp(-i phi),1]]/2",
                 "joint_probability": "Re Tr[(E(phi) tensor P_j) rho]",
                 "electron_path_polarimetry": "left=diag(1,0); right=diag(0,1)",
                 "phase_values": "Spatial samples with phases interpolated from elastic maxima and wrapped to [0,2pi); original order preserved.",
                 "source_t_variable": "Uniform phase grid of the fitted curves; not an acquisition timestamp.",
                 "authors_fits": "Fitted source curves, not independent observations.",
                 "SI6_probability_normalization": "y_j / (2*mean(y_1+y_2)) separately for each photon setting; shared estimated denominator.",
                 "uncertainty": "No per-point variances/covariances or event exposures in these MAT files. No errors generated."},
               "validation": {"duplicate_fringe_mat_arrays_identical": duplicate_equal,
                  "photon_projector_max_completeness_or_idempotence_error": max(residuals)}}
    output = args.output
    output.write_text(json.dumps(payload, indent=2)+"\n")
    print(json.dumps({"output": str(output), "bytes": output.stat().st_size,
                      "source_array_keys": array_names, "validation": payload["validation"]}))


if __name__ == "__main__":
    main()
