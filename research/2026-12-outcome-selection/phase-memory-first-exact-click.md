# When does a phase-uncertain photon receiver first know the path?

15 December 2026 · [Finite phase reference](phase-reference-first-record.md) · [Adaptive exact receiver](thermal-assisted-exact-mark.md) · [Direct return witness](noise-routing-threshold-echo.md)

With an unknown relative phase that can take two values, the first photon can eliminate a possible phase without settling the source path. Two photons suffice on some trials if they share the same unknown phase. A balanced causal receiver attains the optimal two-photon success. Refreshing the phase independently removes the exact result in the finite-flux continuum limit, even with the same one-photon calibration. The two clocks give distinct protected-reference reversal predictions.

## Two paths and an inaccessible phase setting

Let the source stay in two paths \(j=\pm1\). It writes the sign \(j\) into an optical signal mode. A co-propagating finite reference is prepared without a record of absolute phase available to the photon receiver. Fix nonzero proportional fluxes \(\Phi_s,\Phi_r\), and set \(p=\Phi_s/(\Phi_s+\Phi_r)\). An independent phase shift in the signal is \(+\delta\) or \(-\delta\) with equal probability, \(0<\delta<\pi/2\). First assume this setting persists for the whole trial. For a time interval with mean total photon number \(\lambda=(\Phi_s+\Phi_r)T\), the number is Poisson and independent of the source path and phase setting.

At total number \(N\), the two-mode normalized state representing \(z=j e^{\pm i\delta}\) has coordinates
\[
v_z^{(N)}(k)=
\sqrt{\binom{N}{k}p^k(1-p)^{N-k}}\,z^k,\qquad 0\le k\le N.
\]
Each branch is the equal mixture of its two such states. Independent common-phase averaging between successive time cells is allowed. Given a fixed list of cell photon numbers, \(N\) photons with the same relative phase have the same inner products as the one-cell states \(v_z^{(N)}\), by multiplying the individual-photon inner products. Neither the phase setting nor its external tag is supplied to the receiver. This is a controlled finite-reference model. More hidden information in a particular source or detector would require a different analysis. [Earlier finite-reference sectors](phase-reference-first-record.md) · [Rudolph, Spekkens and Turner, support of exact mixed-state effects](https://arxiv.org/abs/quant-ph/0303071).

## The exact two-photon ceiling

For \(N=0,1\) the wrong-path support already fills the sector. Every nonzero effect that can fire on one path also has nonzero probability on the other. An exact path report cannot occur at the first photon in this model.

At \(N=2\) each wrong pair spans a plane. A conclusive effect for the positive path must be supported on the unit vector \(w_+\) with overlap polynomial proportional to \(z^2+2\cos(\delta)z+1\), which vanishes at the two negative-path phases. The two-photon ket components before normalization are
\[
\left(\frac1{1-p},\,\frac{2\cos\delta}{\sqrt{2p(1-p)}},\,\frac1p\right).
\]
The other effect uses \(w_-\), obtained by flipping the sign of the middle component. After averaging the measurement over the branch interchange, the effects are \(a|w_\pm\rangle\langle w_\pm|\), with \(a\le1/(1+|\langle w_-,w_+\rangle|)\). For either positive phase the overlap polynomial has magnitude \(4\cos\delta\). If \(A=(1-p)^{-2}+p^{-2}\) and \(B=2\cos^2\delta/[p(1-p)]\), the overlap of the two reciprocal vectors is \((A-B)/(A+B)\ge0\). Thus the attainable two-photon success on either branch is
\[
q_{2,{\rm joint}}=
\frac{8\cos^2\delta\,p^2(1-p)^2}{p^2+(1-p)^2}.
\tag{1}
\]
The fixed-deadline exact-report fraction has leading term \(q_{2,{\rm joint}}\lambda^2/2\). For an upper bound, add the probability of three or more photons to the exact two-photon contribution. The two-photon sector measurement attains this leading term.

If the phase has an infinite support in a single trial and the detector lacks its tag, every finite \(N\) sector has full support on either branch. Indeed \(N+1\) distinct phase points give a Vandermonde matrix of full rank. A continuous phase distribution therefore gives zero strictly exact labels in this finite-energy receiver, even when calibrated errors can be small. The two-phase model is an explicit count mechanism under its specified phase preparation.

## A causal receiver that keeps only the first eliminated phase

On the first photon use four effects \(a_1|w_k^{(1)}\rangle\langle w_k^{(1)}|\), one for each candidate phase \(z_k\). Here \(w_k^{(1)}\) is the single-photon ket orthogonal to that candidate. With \(a_1=1/[4\max(p,1-p)]\) these effects sum to at most the identity. Include an inconclusive effect for the remainder. A passive interferometer with empty ancilla ports and number counting implements the corresponding single-photon isometry. A click rules out its candidate and sets the next measurement to test the other phase of the same candidate path. On the next photon, the projection onto that phase's orthogonal ket is conclusive if it clicks. Then both phases of the tested path are excluded. The actual report is the other path. A complementary result leaves the attempt inconclusive. The required feedforward is local to the detector. [Sidhu et al., passive optical elimination receivers](https://arxiv.org/abs/2109.00008).

For a given true phase \(z\), the squared rejection amplitude for \(z_k\) is \(p(1-p)|z-z_k|^2\). The product of those factors for the two wrong phases is \(16p^2(1-p)^2\cos^2\delta\). Either order can occur, giving
\[
q_{2,{\rm seq}}=
\frac{8\cos^2\delta\,p^2(1-p)^2}{\max(p,1-p)} .
\tag{2}
\]
This is also the best two-photon success with immediate destructive readout of each photon, retaining only classical data between them. Each possible first result with nonzero success has to eliminate a wrong-path phase, because the second photon can exclude at most one of the two linearly independent wrong hypotheses. A first effect can exclude at most one phase. The exchange symmetries permit a common weight for the four first effects, and positivity of their sum gives exactly the bound on \(a_1\). The orthogonal projection attains the best possible second test. At equal flux \(p=1/2\), (1) and (2) both equal \(\cos^2\delta\). At unequal nonzero flux the two-photon joint optimum exceeds the destructive sequential optimum.

Repeat attempts on disjoint photon pairs after any inconclusive result, with the same held relative phase. Each pair succeeds with the same probability \(q=q_{2,{\rm seq}}\) for every definite path and phase. The number of arrived photons through the deadline is \(N\sim{\rm Poisson}(\lambda)\). For ideal detection and switching time short relative to photon spacings, the no-exact-count probability is
\[
S(T)=\mathbb E[(1-q)^{\lfloor N/2\rfloor}]
=e^{-\lambda}\left[\cosh(\lambda\sqrt{1-q})
+\frac{\sinh(\lambda\sqrt{1-q})}{\sqrt{1-q}}\right].
\tag{3}
\]
The limit at \(q=1\) is \(e^{-\lambda}(1+\lambda)\). The first exact outcome is reported at the second count of the first successful pair. If the pulse is sustained and \(q>0\), it occurs almost surely, with mean time \(2/[q(\Phi_s+\Phi_r)]\). The probability of completing on a particular path by the deadline is \((1-S(T))\) times its Born weight. A durable latch can record that path and timestamp after the successful pair. The photon instrument describes the observed record. An objective model adds the irreversible event when the specified physical count forms.

## A phase-memory control with matched one-photon statistics

Use time cells of duration \(\Delta\) with the same independently averaged common phase in both settings. In the control, refresh the relative phase bit independently in each cell. In the comparison, keep it fixed through the trial. The relative-phase distribution of each individual photon, the mode energies, and the total photon-count law agree. With independent relative phases the conditional state factors over cells. In a block where every cell has at most one photon, the support under either path is the entire block. Even arbitrary joint processing of these cells gives no exact label in that block. The probability of any cell having two or more photons bounds the exact report fraction by
\[
P_{\rm exact}^{\rm refresh}(T)\le \frac12(\Phi_s+\Phi_r)^2T\Delta .
\tag{4}
\]
For equal cells with \(T/\Delta\) integral, this is the union bound from \(\Pr(N_{\rm cell}\ge2)\le\mathbb E[N_{\rm cell}(N_{\rm cell}-1)]/2\). Shortening \(\Delta\) to zero at fixed flux makes the exact yield vanish. A held phase gives (3) regardless of the number of empty cells between photons. Input phase preparation must be calibrated across cells. The bound assumes the number blocks for the separate common-phase averages and does not constrain a receiver with access to an external phase tag or additional temporal coherence.

## Test which count would make the outcome irreversible

In the protected-reference arm, retain the routing, phase-control, counter and provisional flag registers coherently and apply the direct inverse and ready-return test of the [threshold echo](noise-routing-threshold-echo.md). Choose the phase interventions after the source has written the signal, and bound ordinary leakage into any phase or counter-control lines independently. For the held-phase setting a proposed objective path projection on **any first photon** uses survival \(e^{-\lambda}\). A projection only when an **exact path is reported** uses (3). The unnormalized returned coherence is the product of the two path survival probabilities, which are equal in this example. Thus the first-photon rule gives \(e^{-2\lambda}\), the exact-report rule gives \(S(T)^2\), and controlled reversible quantum evolution gives one. These formulations leave the forward count probabilities intact. A projection on the first photon is an extra source-update hypothesis even though the first mark has ambiguous path support. The two-count detector comparison can be performed in a common causal future.

For \(p=1/2\), \(\delta=\pi/6\) and \(\lambda=1\), exact reports occur with probability \(0.20177\) in the held-phase receiver. The two objective rules predict returned coherences \(0.13534\) and \(0.63717\), with identical source preparation and photon flux. An independent downstream ordinary loss could imitate either decrease if left uncontrolled. Use branch-prepared trials for the exact-port rates, independently calibrate phase persistence and switching, and separately demonstrate coherent reversal of the counters. Closed-loop optical phase discrimination and phase tracking have been measured in other receivers. Those experiments do not test the proposed protected-reference comparison or establish an objective gravity event. [DiMario and Becerra, adaptive photon-counting receiver](https://www.nature.com/articles/s41534-022-00595-3) · [DiMario and Becerra, phase tracking](https://arxiv.org/abs/2007.02796).

The [checker](phase_memory_first_exact_click_check.py) verifies the two-photon support bound with independent state and effect matrices, reconstructs the causal receiver and Poisson clock, and checks finite-cell phase refresh.
