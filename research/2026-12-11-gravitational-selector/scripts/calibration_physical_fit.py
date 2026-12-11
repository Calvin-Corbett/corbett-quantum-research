#!/usr/bin/env python3
"""Convex physical-state sensitivity fits to processed harmonic summaries.

This is not a likelihood, a confidence interval, or a reconstructed microscopic
emission model. A common prestate is used across settings. Setting-dependent
dephasing factors are anchored to the observed marginal phasors. The separate
polarimetry estimates can either constrain its diagonal blocks or remain free.
"""
from __future__ import annotations

import hashlib
import json
import warnings
from pathlib import Path

import cvxpy as cp
import numpy as np

from calibration_consistency_audit import harmonic_fit

BASE = Path(__file__).resolve().parents[1]
I = np.eye(2, dtype=complex)
SX = np.array([[0,1],[1,0]], dtype=complex)
SY = np.array([[0,-1j],[1j,0]], dtype=complex)


def encode(a):
    a = np.asarray(a)
    return {"real":a.real.tolist(), "imag":a.imag.tolist()}


def decode(a):
    return np.asarray(a["real"]) + 1j*np.asarray(a["imag"])


def photon_projector(q_deg, h_deg):
    q,h = np.deg2rad([q_deg,h_deg])
    cq,sq = np.cos(q),np.sin(q)
    uh = np.array([[np.cos(2*h),np.sin(2*h)],[np.sin(2*h),-np.cos(2*h)]])
    uq = np.array([[cq*cq+1j*sq*sq,(1-1j)*cq*sq],
                   [(1-1j)*cq*sq,sq*sq+1j*cq*cq]])
    ket = uq.conj().T @ uh.conj().T[:,0]
    return np.outer(ket,ket.conj())


def solve(problem, solver):
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        if solver == "CLARABEL":
            problem.solve(solver=solver, tol_gap_abs=1e-10, tol_feas=1e-10,
                          tol_gap_rel=1e-10, max_iter=300)
        else:
            problem.solve(solver=solver, eps=1e-9, max_iters=200000)
    assert problem.status in ("optimal", "optimal_inaccurate"), problem.status
    return [str(w.message) for w in caught]


def diagonal_polarimetry(data):
    maps = data["polarimetry"]
    operators = [photon_projector(q,h) for q in maps["qwp_degrees"] for h in maps["hwp_degrees"]]
    results = []
    for side in ("left","right"):
        values = np.asarray(maps["processed_"+side])
        assert np.all(values.sum(axis=2)>0)
        proportions = values[:,:,0]/values.sum(axis=2)
        rho = cp.Variable((2,2),hermitian=True)
        predicted = cp.hstack([cp.real(cp.trace(o@rho)) for o in operators])
        problem = cp.Problem(cp.Minimize(cp.sum_squares(predicted-proportions.ravel())),
                             [rho>>0,cp.trace(rho)==1])
        notes = solve(problem,"CLARABEL")
        results.append({"side":side, "rho":encode(rho.value), "solver_status":problem.status,
                        "warnings":notes, "eigenvalues":np.linalg.eigvalsh(rho.value).tolist(),
                        "descriptive_probability_rms":float(np.sqrt(problem.value/proportions.size))})
    return results


def prepare(data):
    targets,projectors,phasors,normalizers = [],[],[],[]
    for setting in data["fringe_settings"]:
        co,_ = harmonic_fit(setting["phase_radians"],setting["processed_intensity_two_ports"])
        total_dc = co[:,0].sum()
        targets.append(co/(2*total_dc))
        projectors.append([decode(p) for p in setting["photon_projectors"]])
        phasors.append((co[:,1].sum()+1j*co[:,2].sum())/total_dc)
        normalizers.append(float(2*total_dc))
    phasors = np.asarray(phasors)
    anchor = int(np.argmax(abs(phasors)))
    factors = phasors/phasors[anchor]
    assert np.max(abs(factors))<=1+1e-12
    return np.asarray(targets),projectors,phasors,factors,anchor,normalizers


def fit(targets, projectors, factors, c, calibration, solver="CLARABEL"):
    rho = cp.Variable((4,4),hermitian=True)
    constraints = [rho>>0,cp.trace(rho)==1]
    if calibration is not None:
        p = cp.Variable()
        constraints += [rho[:2,:2]==p*decode(calibration[0]["rho"]),
                        rho[2:,2:]==(1-p)*decode(calibration[1]["rho"]),p>=0,p<=1]
    predicted,observed = [],[]
    coefficient_operators = []
    for j in range(3):
        eta = factors[j]*(1-c)
        per_setting = []
        for k in range(2):
            # Source convention E(phi)=(I+cos(phi)SX-sin(phi)SY)/2.
            operators = [np.kron(I,projectors[j][k])/2,
                         np.kron(eta.real*SX+eta.imag*SY,projectors[j][k])/2,
                         np.kron(eta.imag*SX-eta.real*SY,projectors[j][k])/2]
            per_setting.append(operators)
            for l,operator in enumerate(operators):
                weight = 1. if l==0 else np.sqrt(.5)
                predicted.append(weight*cp.real(cp.trace(operator@rho)))
                observed.append(weight*targets[j,k,l])
        coefficient_operators.append(per_setting)
    problem = cp.Problem(cp.Minimize(cp.sum_squares(cp.hstack(predicted)-observed)),constraints)
    notes = solve(problem,solver)
    state = np.asarray(rho.value)
    eigs = np.linalg.eigvalsh(state)
    assert eigs.min()>-2e-7 and abs(np.trace(state)-1)<1e-7
    model = np.asarray([[[np.trace(o@state).real for o in ops] for ops in setting]
                        for setting in coefficient_operators])
    difference = model-targets
    integrated_rms = float(np.sqrt(np.sum(difference[:,:,0]**2+.5*np.sum(difference[:,:,1:]**2,axis=2))/6))
    assert abs(integrated_rms-np.sqrt(problem.value/6))<1e-8
    # Independent direct matrix probability check, not the coefficient operators.
    mapping_error = 0.
    for j in range(3):
        output = state.copy()
        output[:2,2:] *= (1-c)*factors[j]
        output[2:,:2] *= (1-c)*np.conj(factors[j])
        for k in range(2):
            for phase in np.linspace(0,2*np.pi,19):
                e = np.array([[1,np.exp(1j*phase)],[np.exp(-1j*phase),1]])/2
                direct = np.trace(np.kron(e,projectors[j][k])@output).real
                via_co = model[j,k] @ np.array([1,np.cos(phase),np.sin(phase)])
                mapping_error = max(mapping_error,float(abs(direct-via_co)))
    assert mapping_error<1e-12
    return {"fixed_diagonal_polarimetry":calibration is not None,
            "independent_c":float(c), "solver":solver, "status":problem.status,
            "warnings":notes, "integrated_port_rms":integrated_rms,
            "objective":float(problem.value), "sigma_eigenvalues":eigs.tolist(),
            "sigma":encode(state), "predicted_harmonic_coefficients":model.tolist(),
            "maximum_coefficient_error":float(np.max(abs(difference))),
            "direct_probability_mapping_max_error":mapping_error,
            "path_left_probability":float(np.trace(state[:2,:2]).real)}


def plot_results(data, payload):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from calibration_consistency_audit import phasor_segment

    plt.rcParams.update({"font.family":"DejaVu Sans", "font.size":10,
                         "axes.spines.top":False,"axes.spines.right":False})
    fig,axes = plt.subplots(1,3,figsize=(15,4.8))
    colors = {"X":"#2563eb","Z":"#059669","Y":"#d97706"}
    phase = np.linspace(0,2*np.pi,300)
    for setting in data["fringe_settings"]:
        label = setting["label"]
        co,_ = harmonic_fit(setting["phase_radians"],setting["processed_intensity_two_ports"])
        summed = co.sum(axis=0); total_dc = summed[0]
        curve = (summed[0]+summed[1]*np.cos(phase)+summed[2]*np.sin(phase))/(2*total_dc)
        axes[0].plot(phase,curve,color=colors[label],label=label,linewidth=2.2)
        z = (co[:,1]+1j*co[:,2])/co[:,0]
        interval = phasor_segment(*z)
        y = {"X":2,"Z":1,"Y":0}[label]
        axes[1].plot([100*interval["minimum"],100*interval["maximum"]],[y,y],
                     color=colors[label],linewidth=10,solid_capstyle="round",alpha=.8)
        axes[1].scatter([100*abs((summed[1]+1j*summed[2])/summed[0])],[y],
                        color="white",edgecolor="black",s=55,zorder=3)
        axes[1].text(100*interval["minimum"],y+.17,f'{100*interval["minimum"]:.1f}–{100*interval["maximum"]:.1f}%',
                     color=colors[label],fontsize=9)
    axes[0].set(title="Summed central fringe fits",xlabel="Electron phase",ylabel="Normalized intensity")
    axes[0].set_xticks([0,np.pi,2*np.pi],["0",r"$\pi$",r"$2\pi$"])
    axes[0].set_ylim(0,1)
    axes[0].legend(title="Photon setting",frameon=False)
    axes[1].set(title="All positive constant port gains",xlabel="Possible marginal contrast (%)",
                xlim=(0,78),ylim=(-.4,2.5),yticks=[0,1,2],yticklabels=["Y","Z","X"])
    axes[1].text(2,-.35,"White dots: supplied relative port scaling",fontsize=8)
    styles = [(False,"stationary","#64748b","-","Common state"),
              (False,"phasor_drift","#2563eb","-","Common state + drift"),
              (True,"stationary","#64748b","--","Common state; fixed CL"),
              (True,"phasor_drift","#2563eb","--","Drift; fixed CL")]
    for fixed,name,color,style,label in styles:
        rows=[r for r in payload["fits"] if r["fixed_diagonal_polarimetry"]==fixed and r["model"]==name]
        axes[2].plot([100*r["independent_c"] for r in rows],
                     [r["integrated_port_rms"] for r in rows],style,color=color,label=label,marker="o",markersize=3)
    axes[2].set(title="Model sensitivity, not confidence",xlabel="Assumed independent dephasing c (%)",
                ylabel="Descriptive harmonic RMS",ylim=(-.003,.082))
    axes[2].legend(frameon=False,fontsize=8,loc="upper left")
    fig.suptitle("Electron–photon source audit: one shared-state calibration is insufficient",fontsize=14,y=1.02)
    fig.text(.5,-.035,"Processed Henke et al. source data • Central fits only • No error bars or significance inferred • CL = separate photon polarimetry",ha="center",fontsize=9)
    fig.tight_layout(w_pad=2.7)
    for extension in ("png","svg"):
        fig.savefig(BASE/f"results/calibration_consistency_overview.{extension}",dpi=180,bbox_inches="tight")
    plt.close(fig)


def main():
    source_path = BASE/"data/henke_calibration_data.json"
    data = json.loads(source_path.read_text())
    targets,projectors,phasors,factors,anchor,normalizers = prepare(data)
    calibration = diagonal_polarimetry(data)
    results = []
    for fixed in (False,True):
        for name,etas in (("stationary",np.ones(3)),("phasor_drift",factors)):
            for c in (0,.04,.1,.2,.3,.35,.5):
                r = fit(targets,projectors,etas,c,calibration if fixed else None)
                r["model"] = name
                results.append(r)
                print(name,"fixed_CL",fixed,"c",c,"RMS",r["integrated_port_rms"],"status",r["status"])
    verification = []
    for c in (0.,.2):
        r = fit(targets,projectors,factors,c,None,"SCS")
        r["model"] = "phasor_drift"
        verification.append(r)
        assert r["maximum_coefficient_error"]<1e-7
    for r in results:
        if not r["fixed_diagonal_polarimetry"] and r["model"]=="phasor_drift" and r["independent_c"] in (0,.2):
            assert r["maximum_coefficient_error"]<1e-7 and min(r["sigma_eigenvalues"])>0
    payload = {
        "interpretation":"Deterministic sensitivity and compatibility witnesses, not confidence limits or a microscopic emission fit",
        "input_sha256":hashlib.sha256(source_path.read_bytes()).hexdigest(),
        "software":{"numpy":np.__version__,"cvxpy":cp.__version__},
        "setting_order":[s["label"] for s in data["fringe_settings"]],
        "summed_phasors":encode(phasors), "drift_factors":encode(factors),
        "drift_factor_magnitudes":abs(factors).tolist(),
        "drift_factor_phases_radians":np.angle(factors).tolist(),
        "anchor_setting":data["fringe_settings"][anchor]["label"],
        "target_harmonic_coefficients":targets.tolist(),
        "normalizers_twice_fitted_summed_DC":normalizers,
        "polarimetry":calibration, "fits":results, "cross_solver_witnesses":verification,
        "metric":"Equal-port phase-integrated squared error of DC/cos/sin summaries; weights 1,1/2,1/2, then RMS over 6 ports",
        "caveats":[
            "One common prestate sigma, not arbitrary independent states per setting.",
            "The setting-specific phase/dephasing factors are estimated from the same processed phasors; not independent calibration.",
            "No variances, Gaussian likelihood, AIC, chi-square or confidence interval is constructed.",
            "Fixing the separate fitted CL states is a restrictive sensitivity scenario with no calibration uncertainty propagated.",
            "Exact c=0 and c=.2 curve fits do not prove that c=.2 is compatible with all apparatus data.",
            "A general unknown prestate/channel can absorb c into conventional dephasing, so a positive best-fit c is not identifiable.",
        ],
    }
    path = BASE/"results/calibration_physical_fit_results.json"
    path.write_text(json.dumps(payload,indent=2)+"\n")
    plot_results(data,payload)


if __name__=="__main__":
    main()
