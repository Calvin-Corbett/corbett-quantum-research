# Can a gravity-shifted photon choose a path at the instant of emission?

17 December 2026 · [First shared-bath emission](tidal-emission-symmetry-echo.md) · [Leakage calibration](first-emission-leakage-calibration.md) · [Protected-reference erasure](gravity-record-erasure-test.md)

A static path-dependent frequency shift can put an exact source label into one emitted photon if the receiver coherently combines two release windows. A sufficiently precise arrival-time record leaves a known phase on the source and gives almost no exact path labels in the same apparatus. A law that physically chooses the source path at emission gives a distinct protected-reference prediction.

## Derive the emitted state from the clock shift

Hold a source in two paths \(s=\pm1\). Let it shift the transition frequency of a loaded emitter to \(\omega_0+s\Omega/2\), with \(\Omega>0\). Remove the common carrier and compare phases to a single calibrated receiver clock. In a flat, vacuum Markov output, take a path-independent release rate \(\kappa(t)\) into one spatial and polarization mode, with no replenishment. With \(S(t)=\exp[-\int_0^t\kappa(u)\,du]\), the probability density for release is \(w(t)=\kappa(t)S(t)\). Up to calibrated common phases, the two conditional output states at the deadline \(T\) are

\[
|\Psi_s(T)\rangle=\sqrt{S(T)}e^{-is\Omega T/2}|e,\mathrm{vac}\rangle
+|g\rangle\int_0^T dt\,\sqrt{w(t)}e^{-is\Omega t/2}|1_t\rangle .
\]

Here the continuous time modes obey delta-function orthogonality and \(P=1-S(T)\) is the common emission probability. This is a single-excitation Markov model. It assumes identical envelopes, an otherwise indistinguishable final emitter, and no unaccounted path record. Time-resolved interference of frequency-displaced photons and controlled release into multiple time bins have experimental precedents. [Legero et al.](https://arxiv.org/abs/quant-ph/0406096) · [Lee et al.](https://doi.org/10.1103/PhysRevX.8.021078).

## When can this photon carry an exact label?

The emitted states have common squared norm \(P\) and overlap of magnitude \(|z|\), where

\[
z=\int_0^T w(t)e^{i\Omega t}\,dt .
\]

Any error-free pair of detector outcomes must leave the entire overlap in the inconclusive output. For equal path priors the common failure weight is therefore at least \(|z|\), and a coherent two-mode analyzer attains it. Equivalently, the emission Gram matrix with diagonal \(P\) and off-diagonal \(z\) dominates the exact-report effect \(qI\) up to \(q=P-|z|\). Its positive remainder gives the inconclusive output. With the vacuum counted as inconclusive, **the all-trial exact fraction is \(q=P-|z|\)**. A stored waveform and a mode analyzer can route the two conclusive outputs to separate registers. Their effects on the source are \(qP_+\) and \(qP_-\), with \(P_s\) the source projectors. The conclusive label therefore has Born weights. An objective event when one register first latches is an additional premise to this receiver dynamics. [Clarke et al.](https://arxiv.org/abs/quant-ph/0007063).

If \(\Omega T\le\pi\), taking the real part along the midpoint of the phase arc gives \(|z|\ge P\cos(\Omega T/2)\). Before a half turn, no envelope can reach \(q=P>0\), and \(q/P\le1-\cos(\Omega T/2)\). At exactly a half turn an ordinary integrable release density still gives \(|z|>0\) for \(P>0\), since the midpoint projection is positive except at the endpoints. With a constant release rate \(\kappa\) and a long deadline, \(P\to1\) and \(|z|\to\kappa/\sqrt{\kappa^2+\Omega^2}\). The exact fraction is approximately \(\Omega^2/(2\kappa^2)\) for a small shift.

There is a bounded-rate construction just beyond the half-turn threshold. Let \(T=\pi/\Omega+L\) with \(0<L<\pi/\Omega\), and limit \(\kappa(t)\) to \(K\). Use equal unconditional release densities in two windows separated by \(\pi/\Omega\), and close the output between them. Setting \(\kappa=K\) in the late window gives an emission weight of \(p=(1-p)(1-e^{-KL})\) there if the early window already emitted weight \(p\). In the early window realize the same local density \(K(1-p)e^{-Kt}\) with a rate \(K(1-p)e^{-Kt}/[p+(1-p)e^{-Kt}]\le K\). The phase contributions cancel exactly. Thus

\[
q=P=\frac{2(1-e^{-KL})}{2-e^{-KL}}
\]

is achievable with finite pulses. The proof gives an achievable fraction beyond the earliest threshold. It does not optimize every possible envelope at longer deadlines.

## Read a time, or read the phase between times

Suppose a clock stores which bin \(I_h\) received the photon, while the within-bin field is otherwise still available. Ordinary interference across two different bins then requires returning the clock record. Define \(P_h=\int_{I_h}w(t)\,dt\) and \(z_h=\int_{I_h}w(t)e^{i\Omega t}\,dt\). If the clock record stays outside that reversal, the optimum photon label fraction is

\[
q_{\rm clock}=\sum_h(P_h-|z_h|).
\]

For arbitrary bin widths at most \(\tau\le\pi/\Omega\), the same midpoint argument gives \(q_{\rm clock}\le P[1-\cos(\Omega\tau/2)]\). In the limit of an exact time read, the emission operation on the source is only a diagonal unitary phase times \(\sqrt{w(t)}\). It changes no path weight. In particular, the time cannot serve as the proposed exact label, even though the same photon can give one with a later coherent analyzer. If postulated dynamics add a path projection at that first emission, its two rates are instead \(\kappa(t)\) times the current Born weights. The unprojected survival probability is \(S(t)\). The law supplies the selection; the time count can be read with the same distribution in either case.

## A protected-reference prediction at the same release setting

Start the source entangled with an isolated reference. Keep the actual time-bin readout, discard the photon, and use a phase correction conditioned on the bin to align \(z_h\). In the no-emission sector undo the known survival phase. In the ideal ordinary model this gives an all-trial Bell fidelity

\[
F_{\rm ordinary}=\frac{1+S(T)+\sum_h |z_h|}{2}
=1-q_{\rm clock}/2 .
\]

If the first emission also projects the source onto one real path, the emitted fraction is separable across the reference and gives fidelity at most \(1/2\). Its all-trial prediction is \(F\le1-P/2\). Time feedback cannot restore the missing coherence. This comparison uses the same time receiver and the same release distribution under either prediction. A separate coherent-mode run reads the source label without copying a time-bin record first.

For \(K=4\Omega\) and \(L=0.25/\Omega\), the two-window construction emits on **77.46%** of trials. With both windows coherent, every emitted photon admits an exact label. Copying only the window identity drops exact photon labels to **0.192%** of all trials. The ordinary time-conditioned reversal gives **99.90%** fidelity, while a source projection at every emission gives at most **61.27%**. Both benchmarks use every trial.

In a synthetic precursor, calibrate the frequency difference and released waveform on held paths, and interleave a zero-shift echo with the same gate pulses. Inject a source projection triggered by a registered emission as a positive control. Measure ordinary loss, including any mode or clock record external to the model. The [hidden-tag obstruction](first-emission-leakage-calibration.md) still applies if a parasitic interaction can write a separate path record. The comparison here is an experiment proposal.

## Direct gravitational scale

For a weak static potential difference at the emitter relative to the receiver clock, \(\Omega=\omega_0|\Delta\Phi|/c^2\). With \(\omega_0/(2\pi)=5\times10^{14}\,\mathrm{Hz}\) and a \(90\,\mathrm{mg}\) spherical source held at radii 2 and 4 mm, the local Newtonian term gives \(\Omega\simeq5.25\times10^{-14}\,\mathrm{s}^{-1}\). Here the receiver is assumed far enough away that the source-induced differential shift there is negligible. The half-turn takes about **1.90 million years**. An illustrative unshaped \(10^6\,\mathrm{s}^{-1}\) release gives a long-window exact label fraction of about **\(1.38\times10^{-39}\)**. The numbers are a weak-field model estimate. Optical clock redshift and classical forces from millimetre-scale masses have been measured separately. Neither measures this source in held quantum alternatives or the proposed event law. [Bothwell et al.](https://www.nature.com/articles/s41586-021-04349-7) · [Westphal et al.](https://www.nature.com/articles/s41586-021-03250-7).

The [checker](redshift_emission_time_choice_check.py) verifies the bounded-rate schedule and the count and coherence predictions by integrating the released state and constructing the conditional source-reference density matrices. [Saved check output](results/redshift-emission-time-choice.txt).
