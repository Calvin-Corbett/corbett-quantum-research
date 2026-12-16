# Can a path-selecting click conserve momentum?

16 December 2026 · [Two-pulse event timing](two-pulse-event-recoil-timing.md) · [Finite-range click law](finite-range-click-boundary-wait.md) · [Protected-reference erasure](gravity-record-erasure-test.md)

A compact localization can choose a source path and conserve the detector's total momentum at the event if it localizes a pointer relative to a second physical body. This requires the second body to be localized tightly enough for the record to distinguish the paths. A stationary Gaussian uncertainty in that body leaves an irreducible path error, even with arbitrarily many reads against the same body. The source and pointer alone have exactly the same unread state as in the corresponding absolute-position hit. Measuring the recoil of the second body tests the proposed momentum exchange.

## Put the physical anchor in the event law

Use the completed, corrected [two-pulse receiver](two-pulse-position-memory-selector.md). In the original path frame its ideal displacement of the pointer \(Y\) is \(aQ\). Introduce an independently prepared physical anchor with coordinate \(Z\), momentum \(P_Z\), and mass \(m_Z\). The anchor is distinct from the untouched quantum reference used to check coherence. The pointer momentum is \(P_m\).

At a proposed first event, use the operator density

\[
L_b=f(Y-Z-b),\qquad \int |f(u)|^2du=1 . \tag{1}
\]

The real profile \(f\) is compactly supported in \([-w,w]\), with a square-integrable derivative. The law postulates that one value of \(b\) occurs with density \(\|L_b\Psi\|^2\). It updates the state to \(L_b\Psi/\|L_b\Psi\|\) and writes \(b\) into the latch. The normalized integrated effect gives a state-independent total event probability for a scheduled attempt and also allows an independent first-hit Poisson clock of rate \(\lambda\). This is an explicit relative-coordinate version of a localization jump. It supplies an actual hit as a physical assumption. A unitary receiver and a coherent write can copy the same relative displacement without this extra rule. [Ghirardi, Rimini and Weber](https://doi.org/10.1103/PhysRevD.34.470) · [Miyadera, Loveridge and Busch, localized physical references](https://arxiv.org/abs/1510.02063).

Each \(L_b\) commutes with \(P_m+P_Z\), since simultaneous translations preserve \(Y-Z\). The event can therefore act inside every total-momentum sector. More precisely, the unread momentum distribution of the pair's sum is exactly conserved, and an initial total-momentum eigenstate remains in its sector for any mark. Conditioning on a mark can update the relative probabilities of populated sectors if the input state correlated them with the relative coordinate. The external trap, pulses and latch readout can exchange momentum separately. The conservation claim in (1) is about the jump on the pointer and anchor, with a translation-invariant mark and no external kick at the jump.

## What sets the accuracy of the actual path label?

Hold two original paths with support intervals \(I_0,I_1\), with the source-position preparations and receiver the same across calibration and test runs. Let the ready pointer have support \([-w_p,w_p]\) and the anchor support \([-w_Z,w_Z]\) at the event. With independent product preparation, the record on path \(j\) is supported in

\[
a I_j+[-(w_p+w_Z+w),w_p+w_Z+w]. \tag{2}
\]

If the scaled interval gap exceeds \(2(w_p+w_Z+w)\), each possible mark deletes the other source component. Under the objective premise, the first event already gives one definite original label, with the original Born probabilities. A Poisson clock gives joint label and deadline probabilities \(p_j(1-e^{-\lambda T})\). As a calibration example take \(a=1\), centers \(\pm0.8\), packet half-width \(0.3\), \(w_p=w=0.10\), and \(w_Z=0.20\). In these common length units the record supports are separated by \(0.20\). The matter carrying the anchor is an independently specified resource. Compact preparation of this width in the domain of the kinetic energy costs at least \(\pi^2\hbar^2/(8m_Z w_Z^2)\), by the lowest Dirichlet eigenvalue on the interval. A freely moving finite-mass anchor need not maintain compact support up to the event. [Moving-pointer proof](moving-pointer-localization-tails.md).

For a held anchor with Gaussian position density of standard deviation \(\sigma_Z>0\), every record value has positive density on each source path. This follows from convolution with the strictly positive anchor density. Thus a relative mark cannot make one source branch exactly vanish in this case. It can localize a relationship while leaving uncertainty about the originally encoded path.

There is a stronger restriction for repeated marks on a shared static anchor. Take two sharp held coordinates separated by \(d\) and use fresh identical pointers, each relative to the same anchor. Assume the position variables do not evolve during the repeated writes. All the filters are diagonal in the shared held positions, so the joint mark law can be computed by sampling the anchor's position once and then taking conditionally independent marks. If the source coordinate was \(x\), every mark depends on it only through \(V=ax-Z\). Even revealing \(V\) exactly gives equal-prior position-label error

\[
P_{\rm err}\ge\Phi\!\left(-\frac{|a|d}{2\sigma_Z}\right), \tag{3}
\]

where \(\Phi\) is the standard normal cumulative distribution. The two \(V\) laws are displaced Gaussians with equal variance, and the best rule divides them at their midpoint. Passing from \(V\) to any record generated from it can only reduce distinguishability. The bound is approached by indefinitely many independent finite-variance fresh-pointer marks around the same \(V\), since their calibrated mean tends to \(V\). For \(d=1.60\), \(|a|=1\), and \(\sigma_Z=0.40\), even this ideal complete record has at least **2.275%** decision error. At every finite number of writes the two mark laws have overlapping support. The limit in (3) assumes a shared static uncertainty. Independent re-preparation of the anchor or reading its position in an independently calibrated frame is an extra physical operation and changes this bound.

## The two recoils test the mechanism

When the mark is ignored, the channel in (1) has a simple unitary mixture. It applies \(e^{i\xi(Y-Z)/\hbar}\) with density \(|\widetilde f(\xi)|^2\), because the unread multiplier in the relative-coordinate basis is the autocorrelation of \(f\). The kicks have zero mean and variance \(D=\hbar^2\int |f'|^2\). They shift \(P_m\) by \(+\xi\) and \(P_Z\) by \(-\xi\). This is a representation of the unread map. The postulated individual event is the mark and conditional localization in (1). [Vacchini, equivalent momentum-transfer channels](https://arxiv.org/abs/quant-ph/0701218).

For a hit fraction \(p\), after subtracting a matched no-hit baseline, the momentum changes obey

\[
\Delta\operatorname{Var}(P_m)=\Delta\operatorname{Var}(P_Z)=pD,
\qquad \Delta\operatorname{Cov}(P_m,P_Z)=-pD,
\qquad \Delta\operatorname{Var}(P_m+P_Z)=0 . \tag{4}
\]

This refers to the event coordinates, with known deterministic propagation undone or mapped back. In particular the detector reversal preserves \(P_m\) for the bilinear two-pulse model. The opposite shift of the anchor is an independent prediction. A lab-fixed position hit \(f(Y-b)\) would give the same change of pointer momentum variance but no anchor recoil in this comparison.

For every \(\xi\), tracing out the anchor eliminates the conjugation by \(e^{-i\xi Z/\hbar}\). Therefore the two models induce exactly the same unread channel on the source, pointer, and protected reference when the anchor is discarded. This holds even for an initially correlated anchor, as long as it has no later controlled interaction in the protocol. A source–pointer echo alone cannot infer the momentum exchange. The recorded mark statistics or the joint anchor momentum measurement provide information that reduced echo omits. Ordinary recoil coupling can reproduce (4) and must be calibrated independently.

## Experiment and limits

Prepare a narrow anchor for the exact-label calibration and broaden its position distribution while holding the detector gain and the event width fixed. Record held-path error and all inconclusive trials. Separately reverse the unread interaction with the source entangled with an isolated reference, retaining the physical anchor and measuring its recoil in an interleaved comparison. A coherent implementation whose pointer, anchor and prospective outputs are fully recovered can restore the initial entanglement. Each actual exclusive late mark gives a separable source-side state relative to the isolated reference. In the ideal model, deterministic recovery has Bell fidelity at most \(1-p/2\) over all trials, even with access to the anchor. If a mark leaves both source branches, this exclusive-event bound does not apply to that mark.

Compare with force-off controls, deliberate ordinary momentum exchange, and independent loss calibration of the pointer and anchor outputs. A momentum-conserving open coupling can make the same unread kicks. Attribution to an objective gravitational process requires evidence for irreversible selection at the relative mark beyond those ordinary channels. Existing quantum-reference work motivates the model, and the recoil and error-floor predictions here are mathematical. The proposed gravity experiment remains unrun. [Reference-frame accuracy](https://arxiv.org/abs/1510.02063) · [Protected-reference erasure](gravity-record-erasure-test.md).

The [checker](relative_latch_anchor_selection_check.py) checks momentum conservation, equality of the marginal channels, separation of compact marks, and the Gaussian error-floor example.
