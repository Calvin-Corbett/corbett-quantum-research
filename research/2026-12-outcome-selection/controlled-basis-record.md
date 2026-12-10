# Can a detector record an outcome while the basis stays quantum?

**Result.** A detector can write one sharp public label while its quantum control is still coherent between two measurement bases. Measuring the basis first can give the same complete click statistics and destroy that coherence. The amount that survives is bounded by both the timing information written to the public record and the basis information that leaks into the apparatus. A reference experiment can test this difference while keeping the recorded result.

## 1. Fix the public label without reading the basis

Let a control qubit \(Q\) program either the \(Z\) or \(X\) projective measurement of a target \(S\), with orthogonal program states \(|0\rangle_Q,|1\rangle_Q\). Write \(P^0_j,P^1_j\) for the two target projectors associated with the single public label \(j\). The joint projector is
\[
 Q_j=|0\rangle\langle0|_Q\otimes P^0_j
                     +|1\rangle\langle1|_Q\otimes P^1_j.
\tag{1}
\]
The label \(j\) now denotes a subspace of \(Q S\). It does not itself specify which basis was used. Controlled gates and quantum-controlled analyzers are established laboratory ingredients. The fact that coherence can depend on how the control is physically implemented is also known. [Peruzzo et al., quantum-controlled analyzer](https://arxiv.org/abs/1205.4926) [Quantum-controlled measurements](https://doi.org/10.1088/1367-2630/16/6/063056) [Coherent control of processes](https://arxiv.org/abs/2106.12463)

There is a useful uniqueness result for the effect. Suppose a device is calibrated exactly to \(P^0_j,P^1_j\) on the two classical program inputs, with the same labels and no inconclusive result. Each positive effect \(E_j\) has those two diagonal blocks. Positivity implies that \(E_j\) annihilates any vector lying in one of the wrong-label subspaces in either program branch. Thus its support is contained in the range of \(Q_j\). The supports for distinct labels are orthogonal and their sum is the whole space. Since \(\sum_jE_j=I\), it follows that \(E_j=Q_j\). In contrast, the state left behind by the effect remains underdetermined. For a small uniform calibration error \(\|E_{j,bb}-P^b_j\|\le\epsilon\), positivity bounds either out-of-support row or column of the off-diagonal program block by \(\sqrt\epsilon\). Positivity of \(I-E_j\) bounds its block between the two intended supports by \(\epsilon\). Decomposing by these supports gives \(\|E_{j,01}\|\le2\sqrt\epsilon+\epsilon\). This bounds a spurious phase dependence of public label frequencies, separate from genuine coherence retained after a label.

Two instruments illustrate the difference. One couples an output pointer to the composite projector \(Q_j\), copying only \(j\), and gives the conditional operator \(Q_j\). Another records both \(j\) and a distinguishable basis flag \(b\), then hides the basis flag from the experimenter. Its conditional operation is a sum over the two Kraus operators \(|b\rangle\langle b|\otimes P^b_j\). Both instruments produce \(E_j=Q_j\). Only the first retains coherence between the two programs on the recorded branch. Orthogonal program inputs in this construction satisfy the [programming constraint for sharp measurements](basis-programming-by-detector-state.md).

To make a timed model, use a single local jump channel for each \(j\) with \(J_j=\sqrt\Gamma Q_j\) on the ready state, and latch after the first jump. The total rate operator is \(\Gamma I\), so silence contributes a scalar amplitude and reports have a local exponential clock. Splitting the jump into distinguishable channels \((b,j)\) produces the same waiting law and the same public \(j\). The apparatus must physically combine the two program amplitudes in the same record channel to realize the first case.

## 2. Keep the actual pointer result during the coherence test

Entangle the program with a protected reference \(R\) as \((|00\rangle+|11\rangle)_{RQ}/\sqrt2\). Feed the target a calibrated eigenstate of \(Y\), so both logical bases have outcome probabilities \(1/2,1/2\). Apply the controlled instrument and save the observed label \(j\). With the single \(j\) channel, a phase correction and a local controlled reset of the target, conditioned on \(j\), make the two target outputs identical while returning \(RQ\) to a Bell state. The reset is a different local unitary for each orthogonal \(Q\) value and leaves the measured record \(j\) intact. It neither touches \(R\) nor requires discarding a particular label. The two-channel basis-resolving detector instead leaves an incoherent \(RQ\) mixture with Bell fidelity \(1/2\). If a hypothesized irreversible basis projection acts on a fraction \(p\) of the tested records, with no new coupling to \(R\), then their calibrated Bell fidelity obeys \(F_{\rm Bell}\le1-p/2\). This gives a direct bound on the fraction already projected into a definite program. It does not constrain labels on trials outside the tested record set without weighting by the selection probability.

A second preparation uses a target already entangled with another reference \(T\). The target alone is \(I/2\), so both programs still have equal probabilities for every \(j\). After a local reset of the target, the \(RQT\) state conditional on \(j\) is proportional to
\[
 |00\rangle_{RQ}|j_0^*\rangle_T+
 |11\rangle_{RQ}|j_1^*\rangle_T.
\tag{2}
\]
The \(RQ\) fidelity without using \(T\), after optimizing the relative phase, is \((1+|\langle j_0|j_1\rangle|)/2\), or \(0.853553\) for \(Z\) and \(X\). On separate trials read \(T\) in a basis in which both target-reference vectors have the same probabilities, for example \(Y\) for the real \(Z/X\) eigenstates. The result tells the phase correction on \(Q\), restores \(RQ\) in the ideal coherent instrument, and leaves the recorded \(j\) in place. The conditional operation requires access to the classical result from \(T\). This removes which-basis information carried by the target reference as an explanation of residual loss. Irreversible loss from an uncontrolled basis flag elsewhere would survive that correction.

## 3. Separate public timing information from hidden basis information

Write a complete accessible record \(r\) for the click time, label, and any deadline with no result. Let \(p_b(r)\) be its distribution under program \(b\) for the chosen target preparation. After observing \(r\), express the two conditional apparatus states as purifications \(|\xi_b(r)\rangle\) on accessible degrees of freedom \(A\) and inaccessible \(E\), with squared norms \(p_b(r)\). These vectors include any independent initial purification of an apparatus mixture. The unnormalized reference–program state before tracing the apparatus comes from
\[
 \tfrac{1}{\sqrt2}\bigl(|00\rangle_{RQ}|\xi_0(r)\rangle+
                             |11\rangle_{RQ}|\xi_1(r)\rangle\bigr).
\]
Using arbitrary program-controlled unitaries on \(A\) and a phase correction conditioned on \(r\), the largest average \(RQ\) coherence, normalized so a Bell pair has visibility one, is
\[
 V_{\rm avail}=\int \sqrt{p_0(r)p_1(r)}
                  \,B\bigl(\rho^0_{E|r},\rho^1_{E|r}\bigr)\,dr.
\tag{3}
\]
Here \(B\) is root fidelity, \(\rho^b_{E|r}\) is normalized, and the integral includes any no-click atom. For each record, maximizing the accessible overlap gives the trace norm of \(\operatorname{tr}_E|\xi_0\rangle\langle\xi_1|\), by polar decomposition. Uhlmann's theorem identifies that maximum with the weighted root fidelity in (3). The corresponding Bell fidelity averaged over the public outcomes is \((1+V_{\rm avail})/2\). If some outcomes are excluded in a witness, use their joint acceptance weights rather than applying the full-run bound to a renormalized ensemble. [Uhlmann fidelity and accessible purifications](https://doi.org/10.1016/0034-4877(76)90060-4)

When all conditional outputs are accessible, a further heralded local filter can exactly balance the two program amplitudes for each \(r\) and restore the Bell pair with total probability \(\int\min(p_0,p_1)dr\), without changing \(r\). In each record class a contraction bounds the equal final weight by the smaller squared amplitude. The Gaussian and photon-counting cases can also lose coherence through unread apparatus records: a product of inaccessible pure field fragments contributes the product of their amplitude overlaps in (3). For coherent fragments that factor is \(\exp[-\tfrac12\sum_k\|\alpha_{0,k}-\alpha_{1,k}\|^2]\). A proposed gravity channel that records the choice of basis must specify such branch-sensitive degrees of freedom or predict an independent projection. Equal public count statistics alone cannot exclude those records.

For instance, keep both outcomes equally likely for each program but use two different clock rates \(\Gamma_0,\Gamma_1\). With no leakage apart from the saved record, to a deadline \(D\) the remaining optimal average program visibility is
\[
 V(D)=e^{-(\Gamma_0+\Gamma_1)D/2}
       + \frac{2\sqrt{\Gamma_0\Gamma_1}}{\Gamma_0+\Gamma_1}
             \left[1-e^{-(\Gamma_0+\Gamma_1)D/2}\right].
\tag{4}
\]
The first term is the no-count overlap and the second is the integrated click overlap. Matched clocks leave full visibility. A rate ratio of four gives \(V(\infty)=0.8\) even without any extra hidden basis record. This extends the [timestamp calibration](bell-timing-channel.md) to a quantum choice of the basis. The experimental controls should therefore match the whole waiting law under each program and calibrate output modes as well as clock counts before attributing a loss of program coherence to an irreversible projection.

This gives a definite physical operation that can record a label of the *joint controlled observable* without deciding a classical setting. The reference comparison tests the extra hypothesis of a preceding basis selection. It still leaves open the rule that makes the public record objectively actual in an individual run.

Run [the numerical check](controlled_basis_record_check.py) with Python, NumPy, and SciPy. It verifies 238 effect, fidelity, erasure, and timing cases.
