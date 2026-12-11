#!/usr/bin/env python3
"""Compatibility of extra path dephasing with published electron-photon states.

Established block-positivity theorem applied to a specified post-entanglement
path-projection model. This is not a new fit to raw detection events and does
not produce a model-independent collapse bound. Optional --chain computes a
functional of the authors' state posterior; it is NOT a posterior on c.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.io import loadmat

CHAIN_SHA256 = "8445befd3f15d0d41d5250ede746245444c2ac492a2a3690c2fb87aa4a9cbb72"


def capacity(rho):
    """1-||A^-1/2 X B^-1/2||, using independent Cholesky whitening.

    Broadcasts over leading dimensions. Requires positive definite diagonal
    blocks (true for the supplied data). Singular blocks require support
    restriction; do not silently ridge-regularize an experimental state.
    """
    a = rho[..., :2, :2]
    b = rho[..., 2:, 2:]
    x = rho[..., :2, 2:]
    la, lb = np.linalg.cholesky(a), np.linalg.cholesky(b)
    y = np.linalg.solve(la, x)
    w = np.linalg.solve(lb, y.conj().swapaxes(-1, -2)).conj().swapaxes(-1, -2)
    return 1.0 - np.linalg.svd(w, compute_uv=False)[..., 0]


def undo_dephasing(rho, retained_coherence):
    out = rho.copy()
    out[..., :2, 2:] /= retained_coherence
    out[..., 2:, :2] /= retained_coherence
    return out


def biased_capacity(rho, uniform_capacity):
    """Maximum event fraction for constant but unequal per-path hit rates."""
    pa = np.trace(rho[..., :2, :2], axis1=-2, axis2=-1).real
    pb = 1 - pa
    s = 1-uniform_capacity
    minimum, maximum = np.minimum(pa,pb), np.maximum(pa,pb)
    return np.where(s <= np.sqrt(minimum/maximum),
                    1-2*s*np.sqrt(pa*pb), maximum*(1-s*s))


def mean_audit(rho):
    s = float(capacity(rho))
    bell = np.array([1, 0, 0, 1], complex)/np.sqrt(2)
    pt = rho.reshape(2,2,2,2).swapaxes(1,3).reshape(4,4)
    sigma_y = np.array([[0,-1j],[1j,0]])
    yy = np.kron(sigma_y,sigma_y)
    roots = np.sqrt(np.maximum(0, np.linalg.eigvals(rho @ yy @ rho.conj() @ yy).real))
    roots.sort()
    sensitivity = []
    for fraction in (0., .001, .005, .01, .02, .05):
        perturbed = (1-fraction)*rho + fraction*np.eye(4)/4
        sensitivity.append(dict(depolarizing_fraction=fraction,
                                trace_distance=float(np.linalg.norm(perturbed-rho, ord="nuc")/2),
                                cmax=float(capacity(perturbed))))
    retained = 1-s
    plus_weight = (1+.73)/2
    efficiency_ratio = plus_weight*(1-retained)/((1-plus_weight)*(1+retained))
    conditional_factor = (plus_weight-(1-plus_weight)*efficiency_ratio)/(plus_weight+(1-plus_weight)*efficiency_ratio)
    assert abs(conditional_factor-retained) < 1e-13
    return dict(trace=float(np.trace(rho).real), state_eigenvalues=np.linalg.eigvalsh(rho).tolist(),
                bell_fidelity=float(np.vdot(bell,rho@bell).real),
                partial_transpose_min_eigenvalue=float(np.linalg.eigvalsh(pt)[0]),
                concurrence=float(max(0,roots[-1]-sum(roots[:-1]))),
                path_populations=[float(np.trace(rho[:2,:2]).real),float(np.trace(rho[2:,2:]).real)],
                uniform_event_capacity_at_mean=s,
                unequal_path_event_capacity_at_mean=float(biased_capacity(rho,s)),
                inverse_factor_073_eigenvalues=np.linalg.eigvalsh(undo_dephasing(rho,.73)).tolist(),
                inverse_factor_095_min_eigenvalue=float(np.linalg.eigvalsh(undo_dephasing(rho,.95))[0]),
                systematic_sensitivity=sensitivity,
                ordinary_conditioning_counterexample=dict(initial_contrast=.73,
                   hidden_plus_weight=plus_weight, minus_to_plus_acceptance_ratio=float(efficiency_ratio),
                   conditional_contrast=float(conditional_factor),
                   interpretation="Conventional correlated-source/filter construction, NOT a fit to this apparatus"))


def self_checks():
    errors = []
    recovered = []
    for seed in (20261211, 20261212, 20261213):
        rng = np.random.default_rng(seed)
        for unused in range(200):
            v = rng.normal(size=(4,4))+1j*rng.normal(size=(4,4))
            sigma = v@v.conj().T
            sigma /= np.trace(sigma)
            cc = rng.uniform(0.01,.99)
            rho = sigma.copy()
            rho[:2,2:] *= 1-cc
            rho[2:,:2] *= 1-cc
            limit = float(capacity(rho))
            assert limit >= cc-1e-12
            boundary = undo_dephasing(rho,1-limit)
            errors.append(abs(float(np.linalg.eigvalsh(boundary)[0])))
            assert np.linalg.eigvalsh(boundary)[0] > -1e-11
            impossible = undo_dephasing(rho,(1-limit)*.99)
            assert np.linalg.eigvalsh(impossible)[0] < 0
            recovered.append(float(np.max(abs(undo_dephasing(rho,1-cc)-sigma))))
    assert max(errors) < 1e-10 and max(recovered) < 1e-12
    return dict(seeds=[20261211,20261212,20261213], cases=600,
                maximum_boundary_eigenvalue_error=max(errors),
                maximum_known_input_recovery_error=max(recovered))


def split_rhat(chains):
    """Classical split R-hat, a descriptive check, not full convergence proof."""
    chains = np.asarray(chains)
    half = chains.shape[1]//2
    split = np.concatenate([chains[:,:half],chains[:,-half:]], axis=0)
    within = np.mean(np.var(split,axis=1,ddof=1))
    between = half*np.var(np.mean(split,axis=1),ddof=1)
    return float(np.sqrt(((half-1)*within/half+between/half)/within))


def chain_analysis(path, burnin, chunk, output_dir):
    import h5py
    # Verify the actual publicly downloaded artifact, not its filename alone.
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(8*1024*1024),b""):
            digest.update(block)
    assert digest.hexdigest() == CHAIN_SHA256
    with h5py.File(path,"r") as source:
        ds = source["rec_rho"]
        nchains,nsteps,_,_ = ds.shape
        n = nsteps-burnin
        capacities = np.empty((nchains,n))
        biased = np.empty((nchains,n))
        means = np.zeros((nchains,4,4),complex)
        maximum_trace_error = 0.
        # Read all chains together: HDF5 chunks span all six chains.
        for start in range(burnin,nsteps,chunk):
            stop = min(nsteps,start+chunk)
            data = ds[:,start:stop]
            rho = data["real"]+1j*data["imag"]
            rho = rho.swapaxes(-1,-2)  # MATLAB/HDF5 storage convention
            values = capacity(rho)
            capacities[:,start-burnin:stop-burnin] = values
            biased[:,start-burnin:stop-burnin] = biased_capacity(rho,values)
            means += rho.sum(axis=1)
            maximum_trace_error = max(maximum_trace_error,float(np.max(abs(np.trace(rho,axis1=-2,axis2=-1)-1))))
        means /= n
    quantiles = [.025,.05,.5,.95,.975,.99]
    per_chain=[]
    histograms=[]
    for index,values in enumerate(capacities):
        qs = np.quantile(values,quantiles)
        batches = np.array_split(values,10)
        per_chain.append(dict(chain_zero_based=index, draws=n, mean=float(values.mean()), std=float(values.std()),
                              quantiles=dict(zip(map(str,quantiles),map(float,qs))),
                              cmax_of_chain_mean=float(capacity(means[index])),
                              probability_inverse073_is_not_positive=float(np.mean(values<.27)),
                              q95_by_ten_consecutive_batches=[float(np.quantile(batch,.95)) for batch in batches],
                              unequal_path_event_quantiles=dict(zip(map(str,quantiles),map(float,np.quantile(biased[index],quantiles))))))
        counts,edges = np.histogram(values,bins=np.linspace(0,.16,161))
        histograms.append(dict(chain_zero_based=index, counts=counts.tolist(), outside_histogram=int(n-counts.sum())))
    result=dict(source_sha256=digest.hexdigest(), source_doi="10.5281/zenodo.22145272",
                source_kind="Authors' posterior state samples, NOT raw detection events",
                interpretation="Quantiles of the maximum compatible event fraction for each state; NOT a posterior for c and NOT a frequentist exclusion",
                burnin_steps=burnin, retained_draws_per_chain=n, total_draws=int(capacities.size),
                original_paper_primary_chain_zero_based=0,
                maximum_trace_error=maximum_trace_error, minimum_capacity=float(capacities.min()),
                maximum_capacity=float(capacities.max()), classical_split_rhat=split_rhat(capacities),
                per_chain=per_chain,
                pooled_quantiles_descriptive_only=dict(zip(map(str,quantiles),map(float,np.quantile(capacities,quantiles)))),
                histogram=dict(edges=edges.tolist(),chains=histograms),
                source_systematic_limit="Published reconstruction notes temporal fringe drift; these posterior draws do not add a new drift model")
    np.savez_compressed(output_dir/"dephasing_chain_trace_subsample.npz", cmax=capacities[:,::1000],
                        cmax_biased=biased[:,::1000], step=np.arange(burnin,nsteps,1000))
    (output_dir/"dephasing_posterior_results.json").write_text(json.dumps(result,indent=2)+"\n")
    return result


def plot_results(meanrho, meanresult, posterior, output_dir):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig,axes=plt.subplots(1,3,figsize=(13.8,4.3),layout="constrained")
    if posterior is not None:
        edges=np.array(posterior["histogram"]["edges"])
        centers=(edges[1:]+edges[:-1])/2
        for entry in posterior["histogram"]["chains"]:
            counts=np.array(entry["counts"],float)
            axes[0].plot(100*centers,counts/(posterior["retained_draws_per_chain"]*100*np.diff(edges)),alpha=.7,lw=1.2)
        axes[0].axvline(100*meanresult["uniform_event_capacity_at_mean"],color="black",ls="--",label="At supplied mean state")
        axes[0].legend(fontsize=8)
    axes[0].set(xlabel="Maximum compatible event fraction (%)",ylabel="Posterior density of this bound",title="State posterior: six chains")
    fractions=np.linspace(0,.05,101)
    limits=[capacity((1-f)*meanrho+f*np.eye(4)/4) for f in fractions]
    axes[1].plot(100*fractions,100*np.array(limits),color="#a8482d")
    axes[1].set(xlabel="Illustrative added depolarization (%)",ylabel="Maximum compatible event fraction (%)",title="Sensitivity to state systematics")
    factors=np.linspace(.7,1,201)
    eigs=[np.linalg.eigvalsh(undo_dephasing(meanrho,f))[0] for f in factors]
    axes[2].plot(factors,eigs,color="#345c84")
    axes[2].axhline(0,color="black",lw=.8)
    axes[2].axvline(.73,color="#a8482d",ls=":",label="0.73 visibility interpretation")
    axes[2].axvline(1-meanresult["uniform_event_capacity_at_mean"],color="black",ls="--",label="Positivity boundary")
    axes[2].set(xlabel="Assumed retained path coherence",ylabel="Smallest eigenvalue after inversion",title="A calibration consistency check")
    axes[2].legend(fontsize=7)
    for ax in axes:
        ax.grid(alpha=.2)
    fig.suptitle("Conditional path-dephasing audit — model-dependent, not a collapse detection",fontsize=13)
    fig.savefig(output_dir/"dephasing_data_audit.png",dpi=170)
    fig.savefig(output_dir/"dephasing_data_audit.svg")
    plt.close(fig)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    default_root=Path(__file__).resolve().parents[1]
    parser.add_argument("--mean",type=Path,default=default_root/"data/henke_mean_state.json")
    parser.add_argument("--chain",type=Path)
    parser.add_argument("--burnin",type=int,default=100000)
    parser.add_argument("--chunk",type=int,default=10000)
    parser.add_argument("--output-dir",type=Path,default=default_root/"results")
    parser.add_argument("--plot",action="store_true")
    args=parser.parse_args()
    args.output_dir.mkdir(parents=True,exist_ok=True)
    if args.mean.suffix==".mat":
        source=loadmat(args.mean)
        rho=source["rho"]
    else:
        source=json.loads(args.mean.read_text())
        rho=np.array(source["rho_re"])+1j*np.array(source["rho_im"])
    result=dict(status="PASS", source="Henke et al., Nature Physics (2026), Zenodo 22145272, Figure4a_rho_avg.mat",
                model="Independent complete electron-path projection after entanglement, among the reconstructed accepted pairs",
                mean_state=mean_audit(rho), self_checks=self_checks())
    (args.output_dir/"dephasing_mean_results.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2),flush=True)
    posterior=None
    if args.chain:
        posterior=chain_analysis(args.chain,args.burnin,args.chunk,args.output_dir)
        print(json.dumps({k:v for k,v in posterior.items() if k!="histogram"},indent=2),flush=True)
    elif (args.output_dir/"dephasing_posterior_results.json").exists():
        posterior=json.loads((args.output_dir/"dephasing_posterior_results.json").read_text())
    if args.plot:
        plot_results(rho,result["mean_state"],posterior,args.output_dir)


if __name__=="__main__":
    main()
