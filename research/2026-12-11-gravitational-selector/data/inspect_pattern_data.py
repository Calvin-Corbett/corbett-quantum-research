#!/usr/bin/env python3
"""Extract retained numeric SI4 summaries through a restricted NumPy reader.

The public NPY dictionaries use pickled NumPy arrays. Only four NumPy numeric
construction classes are permitted; supplied notebooks/code are never run.
Field names are preserved. Unknown units and acquisition semantics are not
invented from suggestive names.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pickle
from pathlib import Path

import numpy as np
from scipy.io import loadmat

HERE = Path(__file__).resolve().parent
DATA = None
PAIRS = [("X", 30, 28), ("Y", 74, 80), ("Z", 30, 95)]


class RestrictedNumpyUnpickler(pickle.Unpickler):
    def find_class(self, module, name):
        allowed = {("numpy.core.multiarray", "_reconstruct"): np._core.multiarray._reconstruct,
                   ("numpy.core.multiarray", "scalar"): np._core.multiarray.scalar,
                   ("numpy", "ndarray"): np.ndarray, ("numpy", "dtype"): np.dtype}
        if (module, name) not in allowed:
            raise pickle.UnpicklingError(f"Disallowed class: {module}.{name}")
        return allowed[(module, name)]


def load_numeric_dict(path):
    with path.open("rb") as f:
        version = np.lib.format.read_magic(f)
        if version != (1, 0):
            raise ValueError(f"Unexpected NPY version {version}")
        shape, fortran, dtype = np.lib.format.read_array_header_1_0(f)
        if shape != () or dtype != np.dtype("object"):
            raise ValueError("Expected the documented scalar object dictionary container")
        d = RestrictedNumpyUnpickler(f).load().item()
    for k, v in d.items():
        if not isinstance(k, str):
            raise ValueError("Non-string dictionary key")
        a = np.asarray(v)
        if a.dtype.kind not in "biufc":
            raise ValueError(f"Non-numeric payload at {k}")
    return d


def json_numeric(v):
    a = np.asarray(v)
    if np.iscomplexobj(a):
        return {"real": a.real.tolist(), "imag": a.imag.tolist()}
    return a.tolist()


def match_pattern(raw, target):
    """Descriptive best contiguous affine match; not evidence of provenance."""
    options = []
    for offset in range(len(raw)-len(target)+1):
        x = raw[offset:offset+len(target)]
        coeff = np.linalg.lstsq(np.column_stack([np.ones(len(x)), x]), target, rcond=None)[0]
        error = target-coeff[0]-coeff[1]*x
        options.append((float(np.mean(error**2)), offset, coeff.tolist()))
    mse, offset, coef = min(options)
    return {"offset": offset, "intercept_slope": coef,
            "relative_rms_residual_to_target_std": float(np.sqrt(mse)/np.std(target))}


def main():
    global DATA, HERE
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source_data_dir", type=Path, help="Extracted source Data directory")
    parser.add_argument("--output-dir", type=Path, default=HERE)
    args = parser.parse_args()
    DATA, HERE = args.source_data_dir, args.output_dir
    HERE.mkdir(parents=True, exist_ok=True)
    raw = loadmat(DATA/"Figure3d_interference_pattern.mat")
    sources = []
    diagnostics = {}
    drift_sources = []
    phase_diagnostics = {}
    for label, q, h in PAIRS:
        f = DATA/f"SI_Figure4_patterns_QWP={q}_HWP={h}.npy"
        d = load_numeric_dict(f)
        sources.append({"label": label, "member": f"Data/{f.name}",
            "bytes": f.stat().st_size, "sha256": hashlib.sha256(f.read_bytes()).hexdigest(),
            "fields": {k: json_numeric(v) for k, v in d.items()}})
        s = {"best_contiguous_affine_match_to_fringe_mat": {
             str(j): match_pattern(d[f"tdc{j}_pattern"], raw[f"photon{label}{j}"].ravel())
             for j in (1,2)}}
        if "amplitude_el" in d:
            drift_sources.append({"label": label, "member": f"Data/{f.name}",
                "sha256": hashlib.sha256(f.read_bytes()).hexdigest(),
                "qwp_degrees": q, "hwp_degrees": h,
                "fields": {k: json_numeric(v) for k,v in d.items()
                    if k in ("t_max", "n_bins") or k.startswith(("counts_", "amplitude_", "phase_", "avg_", "std_"))}})
            s["number_of_summary_entries"] = len(d["amplitude_el"])
            s["stored_scalar_metadata"] = {k: json_numeric(d[k]) for k in ["t_max", "n_bins"]}
            s["summary_reproduction"] = {}
            for j in (1,2):
                a = d[f"amplitude_tdc{j}"]
                p = d[f"phase_tdc{j}"]
                s["summary_reproduction"][str(j)] = {
                   "mean_amplitude": float(np.mean(a)), "population_std_amplitude": float(np.std(a)),
                   "stored_mean_amplitude": float(d[f"avg_amp_tdc{j}"]),
                   "stored_std_amplitude": float(d[f"std_amp_tdc{j}"]),
                   "stored_mean_phase": float(d[f"avg_ph_tdc{j}"]),
                   "stored_std_phase": float(d[f"std_ph_tdc{j}"]),
                   "mean_raw_phase": float(np.mean(p)), "population_std_raw_phase": float(np.std(p)),
                   "descriptive_pearson_amplitude_vs_elastic": float(np.corrcoef(a,d["amplitude_el"])[0,1])}
            # A Fourier-amplitude weighted sum is merely a derived diagnostic:
            # the source does not document whether these entries are time bins.
            a1, a2 = d["amplitude_tdc1"], d["amplitude_tdc2"]
            p1, p2 = d["phase_tdc1"], d["phase_tdc2"]
            n1, n2 = d["counts_tdc1"], d["counts_tdc2"]
            aggregate = (n1*a1*np.exp(1j*p1)+n2*a2*np.exp(1j*p2))/(n1+n2)
            s["derived_aggregate_retained_fourier_amplitude"] = abs(aggregate).tolist()
            s["derived_aggregate_phase_relative_to_retained_elastic"] = np.angle(aggregate*np.exp(-1j*d["phase_el"])).tolist()
            s["descriptive_pearson_aggregate_amplitude_vs_elastic"] = float(np.corrcoef(abs(aggregate),d["amplitude_el"])[0,1])
            s["warning"] = "Correlations summarize stored arrays only. Entry exposure/order, filtering, normalization and Fourier-peak matching are undocumented; no inferential p-values or calibration likelihood."
            def circular_center(p):
                return np.angle(np.exp(1j*(p-np.angle(np.mean(np.exp(1j*p))))))
            phase_diagnostics[label] = {}
            pe = d["phase_el"]
            centered_elastic = circular_center(pe)
            for j in (1,2):
                p = d[f"phase_tdc{j}"]
                centered_port = circular_center(p)
                centered_difference = circular_center(np.angle(np.exp(1j*(p-pe))))
                phase_diagnostics[label][str(j)] = {
                    "pearson_centered_phase_elastic_vs_port": float(np.corrcoef(centered_elastic,centered_port)[0,1]),
                    "elastic_centered_phase_std": float(np.std(centered_elastic)),
                    "port_centered_phase_std": float(np.std(centered_port)),
                    "difference_centered_phase_std": float(np.std(centered_difference))}
        diagnostics[label] = s
    coin = DATA/"SI_Figure3_coincidence_HWP=95.npy"
    sources.append({"label": "Z_coincidence_histogram", "member": f"Data/{coin.name}",
       "bytes": coin.stat().st_size, "sha256": hashlib.sha256(coin.read_bytes()).hexdigest(),
       "fields": {k: json_numeric(v) for k,v in load_numeric_dict(coin).items()}})
    output = {"public_archive_url": "https://zenodo.org/api/records/22145272/files/Dataset_Henke_Entanglement.zip/content",
      "sources": sources,
      "limitations": ["Only numeric dictionaries are read. Published plotting code does not document generation of retained amplitude/count/phase summary arrays.",
        "The stored std values are descriptive dispersion, not documented per-point standard errors or covariance.",
        "t_max and n_bins are retained field names with unverified units; they are not converted to timestamps.",
        "The coincidence histogram contains aggregate integer lag-bin counts, not raw event positions or per-pixel coincidence/accidental arrays."],
      "descriptive_diagnostics": diagnostics}
    out = HERE/"henke_retained_pattern_summaries.json"
    out.write_text(json.dumps(output, indent=2)+"\n")
    summary = HERE/"retained_summary_diagnostics.json"
    summary.write_text(json.dumps(diagnostics, indent=2)+"\n")
    (HERE/"retained_phase_diagnostics.json").write_text(json.dumps(phase_diagnostics,indent=2)+"\n")
    small = HERE/"henke_drift_summaries.json"
    small.write_text(json.dumps({"description": "Retained source summaries with undocumented acquisition-entry semantics; descriptive diagnostics only.",
        "sources": drift_sources, "limitations": output["limitations"],
        "amplitude_diagnostics": diagnostics, "phase_diagnostics": phase_diagnostics},indent=2)+"\n")
    print(json.dumps({"output":str(out),"bytes":out.stat().st_size,"diagnostics":str(summary),
        "small_drift_output": str(small), "small_drift_bytes": small.stat().st_size}))


if __name__ == "__main__":
    main()
