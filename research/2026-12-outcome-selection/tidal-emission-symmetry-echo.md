# Can the first lost excitation choose a gravity-coupled path?

17 December 2026 · [Shared-loss code](tidal-bright-loss-code.md) · [Protected-reference erasure](gravity-record-erasure-test.md)

In the shared-reservoir receiver, the first lost excitation carries zero source-path information, even if the entire emitted wave is read coherently. The result holds at finite recovery cadence. A controlled swap of the retained detector memory recovers the source's entanglement without access to the bath. An event law that also projects the source path at the first emission predicts a loss of that entanglement. With four recovery cycles in the worked example, the two predictions give Bell-state fidelities of **100%** and **at most 64.0%**.

## The drive and the recovery share a symmetry

Hold the source in two paths, \(s=\pm1\). In the vacuum and one-excitation sector let \(|v\rangle,|a\rangle,|b\rangle\) denote the motional states. The source controls \(H_s= s\hbar J(|a\rangle\langle b|+|b\rangle\langle a|)\). The single shared vacuum loss operator is \(\sqrt{\kappa_a}|v\rangle\langle a|\). As in the shared-loss code, use a two-level internal memory \(A\), prepare the balanced logical state \(|+_L\rangle=(|0_L\rangle+|1_L\rangle)/\sqrt2\), and write

\[
|0_L\rangle=|+_m\rangle|0_A\rangle,\qquad
|1_L\rangle=|-_m\rangle|1_A\rangle,\qquad
|\pm_m\rangle=(|a\rangle\pm|b\rangle)/\sqrt2 .
\]

Set \(Q=(|v\rangle\langle v|+|a\rangle\langle a|-|b\rangle\langle b|)\otimes X_A\). It reverses \(H_s\), commutes with the shared loss, and acts as logical \(X_L\) on the code. It fixes the ready state. At the end of each finite hold, distinguish the code, vacuum, and orthogonal one-excitation syndrome without measuring the internal label. Map the vacuum pair \(|v\rangle|j_A\rangle\) and the orthogonal pair \(|-_{m}\rangle|0_A\rangle, |+_{m}\rangle|1_A\rangle\) back to their corresponding logical codewords. Keep a distinct register state for each syndrome, including the corrected one-excitation leakage. The map intertwines \(Q\) on the input with \(X_L\) on the returned code. The vacuum reset uses an excitation from a source-independent supply. Every cycle uses a fresh vacuum bath, ideal symmetry-preserving controls, and the one-excitation restriction.

Let \(|\Psi_s\rangle\) be the ordinary joint state of the logical detector and everything it exports, including emitted waves, syndrome registers, and the reset supply. The branch Hamiltonians of the standard system-bath dilation are related by \(Q\) acting on the detector alone. The recovery has the same symmetry, so after any number of cycles,

\[
|\Psi_-\rangle=(X_L\otimes I_{\rm exports})|\Psi_+\rangle .
\]

Tracing out the logical detector gives identical export states for the two paths. Any measurement on those exports, including a coherent measurement across emission times, has path-independent probabilities. The same result applies to any time count, or sequence of counts. The shared loss can tag energy transfer and its time. It supplies no exact which-path label. This uses the physical direction of the loss channel and the balanced ready state. It is a particular application of detector-state distinguishability. [Englert](https://doi.org/10.1103/PhysRevLett.77.2154) · [Dürr et al.](https://www.nature.com/articles/25653).

## Compute the finite-cycle count

For calibration, allow a second independent vacuum loss of \(b\) at rate \(\kappa_b\). In the one-excitation basis \((a,b)\), define \(\gamma=(\kappa_a+\kappa_b)/4\), \(\delta=(\kappa_a-\kappa_b)/4\), \(\nu^2=\delta^2-J^2\), \(C(t)=\cosh(\nu t)\) and \(B(t)=\sinh(\nu t)/\nu\). Use \(B(t)=t\) at \(\nu=0\). The unnormalized amplitude before a loss is

\[
M_s(t)=e^{-\gamma t}[C(t)I-B(t)(\delta Z+i s J X)] .
\]

The no-loss code and leakage amplitudes for the first logical basis vector are \(e^{-\gamma t}[C(t)-isJB(t)]\) and \(-e^{-\gamma t}\delta B(t)\). For the other basis vector the sign on \(i\) is reversed, and the leakage amplitude is unchanged. Each loss at time \(t\) leads to vacuum until the next recovery. The per-cycle probability to emit into bath \(j=a,b\) during a hold of length \(\Delta\) is

\[
p_{a,b}(\Delta)=\frac{\kappa_{a,b}}{2}\int_0^\Delta e^{-2\gamma t}
\left([C(t)\mp\delta B(t)]^2+J^2B(t)^2\right)\,dt ,
\]

with the minus sign for \(a\). The two source paths and the two logical basis states give the same magnitudes. Orthogonal internal memory labels also give the same probability for every logical superposition. Every recovered history therefore has a scalar probability and a conditional diagonal logical unitary. For \(n\) equal cycles the probability of at least one loss is \(q=1-(1-p_a-p_b)^n\). For the one-bath candidate the waiting probability within a cycle follows by integrating the \(a\) density up to the current time, and completed cycles contribute a factor \(1-p_a(\Delta)\) each.

## Test a source selection at the emission

Prepare the source and an isolated reference in a Bell state. After the last recovery apply \(X_L\) controlled coherently on the source's minus path, leaving the emitted fields unread. The ordinary evolution then has the same joint detector and bath state on both source paths. The source and reference factor out in their original Bell state. This reversal uses a coherent source-controlled gate with calibration independent of a path measurement. It does not depend on knowing when an excitation escaped or even whether one did.

Consider the explicit alternative that the first \(a\) emission really projects the source onto one held path. The hypothetical jump instrument adds a pair of exclusive source projections to the ordinary emission map. Since the emission rates are path-independent, the added projection gives Born weights, and \(q\) is the fraction that have become definite by the end of the hold. A separate source analyzer can read the label after the event. This candidate needs the projection as a new dynamical premise and does not encode the label in the escaped excitation. The \(q\) selected fraction is separable across the isolated reference. Its recovered Bell fidelity is at most \(1/2\), regardless of feedback on the detector and source. Thus \(F\le 1-q/2\) on all trials. In the ideal projection model with no other errors the symmetry gate attains that upper bound. For \(\kappa_a/|J|=4\), \(\kappa_b=0\), and four cycles over \(T=\pi/(4|J|)\), one gets \(q=0.720201\) and \(F\le0.639899\).

The extra bath changes the symmetry in a calibrated way. \(Q\) changes the sign of the \(b\) loss operator. In the ordinary joint state, the minus path is now related to the plus path by \(X_L\) and a sign \((-1)^{N_b}\) on each bath state of \(N_b\) emitted quanta. Since each cycle starts in the code and has the same \(p_b\), tracing that bath after the same gate gives the ordinary prediction

\[
F_{\rm ordinary}=\frac{1+(1-2p_b)^n}{2}.
\]

In the four-cycle example with \(\kappa_b/|J|=0.02\), this is **99.22%**. A measured \(b\)-count parity can remove its phase on the source. This formula refers to the controlled swap at finite cadence. The [previous phase-reversal protocol](tidal-bright-loss-code.md) uses a different gate in the fast limit.

## What the experiment would require

Use a reversible engineered exchange first. Measure the count curve on held paths, calibrate the controlled swap and each leakage syndrome, and use a matched force-off reversal to check ordinary source and reference loss. Deliberately inject a calibrated \(b\) loss and compare the observed fidelity to the parity prediction. Deliberately project the source whenever a count is registered as a positive control. Compare protected-reference measurements on all trials, with no filtering on whether a count occurred. A gravity-specific test would additionally need a physical gravity-coupled source and a measured tidal exchange. The direct benchmark in the repo still requires roughly a million years for the stated phase. Quantum erasure and repeated correction have laboratory precedents in other settings. This finite-cadence receiver and the first-emission event comparison remain untested. [Ma et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3557028/) · [Unden et al.](https://arxiv.org/abs/1602.07144) · [Tabletop estimate](tidal-mode-exchange-selector.md).

The [checker](tidal_emission_symmetry_echo_check.py) compares the predicted fidelities with an independent finite-cycle open-system calculation and verifies the bath symmetry. [Saved check output](results/tidal-emission-symmetry-echo.txt).
