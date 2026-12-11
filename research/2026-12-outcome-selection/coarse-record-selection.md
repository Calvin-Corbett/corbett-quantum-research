# Does an amplified detector bit choose a finer quantum outcome?

**Result.** A real, amplified readout can report that a single excitation is present while preserving the quantum state of that excitation across two modes. Published symmetric-readout data constrain a first event that would also destroy the logical qubit to \(3.6\times10^{-4}\) per accepted check under the authors' fitted model. A success-weighted test gives a way to bound the same hypothesis without treating a postselected map as trace preserving. An explicit pointer calculation shows how to keep the amplified coarse bit and still undo a phase disturbance within its accepted subspace.

## 1. The detector responds to total occupation

Encode the logical qubit in the one-excitation subspace \(L\) of two modes. A joint readout distinguishes the zero-excitation state from \(L\). In a dispersive cavity this can be achieved by using equal shifts for both logical states, different from the vacuum shift. A readout pulse then changes the outgoing microwave field according to total excitation number. In the ideal matching limit, the two logical branches give the same pointer state and the pulse can be amplified, thresholded, and kept while the state within \(L\) remains quantum.

Hung et al. implemented a symmetric readout resonator coupled to two on-resonance transmons. In their hardware the specific logical basis states are the symmetric and antisymmetric superpositions of \(\lvert ge\rangle,\lvert eg\rangle\). They used a 384 ns readout pulse, integrated it through ring-down, and reported about \(0.8\%\) vacuum-versus-logical separation error. Both the resonator response and the amplifier chain are part of the detector. De Graaf et al. independently implemented a joint occupation check in two cavities using a transmon ancilla and measured six logical cardinal states after repeated checks. [Hung et al., Secs. II–III and Figs. 2–3](https://arxiv.org/pdf/2604.16292) [de Graaf et al., Fig. 3](https://www.nature.com/articles/s41534-024-00944-4)

This probes a different stage from the [native exchange control](exchange-selection-empirical-bound.md). The detector actually issues a classical result during the experiment. A hypothesis that automatically resolves the *finer logical alternative* on that readout predicts an additional loss of logical state fidelity.

## 2. A witness that counts unequal pass rates

Prepare each of the six logical cardinal states \(i\) with equal prior probability. Apply the identical readout interaction and any common correction, then separately test the output for its original logical state. Let \(p_i\) be the probability the readout passes and \(f_i\) the probability that the logical test is correct conditional on passing. Count an accepted output outside the code as incorrect. Define
\[
P=\tfrac16\sum_i p_i,\qquad W=\tfrac16\sum_i p_i f_i .
\]
Here \(P\) is the pass probability and \(W\) is the probability of passing and then giving the correct result. A readout whose passes are more likely on some inputs can be analyzed directly in these variables.

Let \(J\) be the unnormalized Choi state of the pass operation on a logical Bell input. Its trace is \(P\) and its target overlap is \(B=\langle\Phi|J|\Phi\rangle\). Let \(P_L\) be the part of \(P\) whose output stays inside the code. The six cardinal states form a qubit 2-design. Averaging the input target projectors in the Choi formula gives
\[
W=(P_L+2B)/3.
\]
This is the pass-operation version of the average-fidelity identity. The logical Bell reference used in the identity need not be prepared physically if the six input experiments calibrate the same linear quantum instrument. [Process fidelity from input-state data](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=925806)

Suppose the pass operation contains a subchannel of weight \(T\) on the logical Bell input that has destroyed its entanglement with the reference. A definite classical record of the input logical value would do this. The target overlap is at most \(T/2\) on that part of the record, and at most \(P-T\) on the rest. Since \(P_L\le P\), the fraction \(q=T/P\) of accepted trials with such an event satisfies
\[
\boxed{\quad q\le 3(1-W/P).\quad}
\tag{1}
\]
Later operations on the output, including ordinary unitary corrections or a recovery controlled by the classical flag, cannot restore entanglement to an untouched reference after such an event. The bound holds for leakage and unequal pass probabilities. It is tight for a mixture of the identity and complete logical dephasing on accepted trials. If all rejected runs are allowed to contain an event, the all-attempt event probability is bounded by \(1-P+3(P-W)\), capped at one.

An input-basis-specific rule has an even simpler test. If the event resolves the input along logical \(Z\), prepare equally likely \(+X,-X\) and define \(P_X,W_X\) from that pair. The event output is the same for the two preparations because they have identical \(Z\) populations. Even a new superposition prepared after the event cannot correctly return their opposite signs more than half the time on that component. These two preparations also average to the same maximally mixed input as the six states. Therefore
\[
q_Z\le 2(1-W_X/P_X).
\tag{2}
\]
The complementary statement holds for an input-\(X\) record using \(\pm Z\) preparations. This distinction matters at resonance. Resolving which *physical transmon* was occupied would resolve logical \(X\) for the symmetric and antisymmetric encoding of Hung et al. An experiment can test the physical-site and logical-energy alternatives separately.

## 3. Apply the reported decay measurements

Hung et al., Fig. 3 and Appendix F, fit the accepted logical check by a Pauli channel. They report decay parameters \(p_1=2.8(1)\times10^{-4}\) for the longitudinal contrast and \(p_2=2.2(3)\times10^{-4}\) for the transverse contrast. The fitted Pauli weights are \(p_1/4\) for each of \(X,Y\) and \((p_2-p_1/2)/2\) for \(Z\). In that effective, normalized pass channel, the Bell target fidelity is \(1-p_1/4-p_2/2\). Equation (1) gives \(q\le p_1/2+p_2=3.6\times10^{-4}\). Equation (2) gives \(2.2\times10^{-4}\) for input logical-\(Z\) records, or \(2.8\times10^{-4}\) for input logical-\(X\) records in the complementary test. The latter tests a record of the input physical site. These are bounds using the fitted per-check channel and quoted central values. They do not subtract the inferred bit-flip contribution as if its independence from a hypothetical selection event had been established. [Hung et al., Fig. 3 and Appendix F](https://arxiv.org/pdf/2604.16292)

De Graaf et al. report postselected Pauli error \(0.31(1)\%\) per check, using \(p_{\rm Pauli}=3(1-\bar F)/2\). In the effective model inferred from those repeated-check data, (1) gives \(q\le0.62\%\). No shot-level confidence interval for either bound has been computed here. Per-check fits assume an effective repeated operation and cannot replace the weighted single-check witness if acceptance or later recoupling depends on the input or on earlier records. The numbers apply to the logical trials accepted by those models, including the apparatus settings used to suppress logical information in the readout. [de Graaf et al., Fig. 3 and appendix on logical Pauli error](https://arxiv.org/pdf/2406.14621)

## 4. Keep the detector bit while undoing a logical phase disturbance

A simple coherent pointer makes the distinction measurable even with very strong amplification of the coarse result. In field units take the vacuum pointer to be \(\lvert-A\rangle\) and the two logical pointers to be \(\lvert A+ib\rangle\) and \(\lvert A-ib\rangle\), with \(A,b\) real. The two logical pointers have the same real quadrature distribution, while the vacuum pointer has the opposite mean. In a shot with real-quadrature value \(x\), the relative logical phase of the two amplitudes is \(4bx\), up to a calibrated constant. The threshold bit \(\operatorname{sign}(x)\) diagnoses occupancy. Recording \(x\) before truncation to the bit allows a phase correction that undoes this backaction while keeping the occupancy bit. The record reveals no rail preference in this ideal readout. Real-time phase-sensitive measurement feedback has been demonstrated in circuit QED. [de Lange et al.](https://doi.org/10.1103/PhysRevLett.112.080501)

With collection efficiency \(\eta\) modeled by pure loss before homodyne, the logical pointers in the lost output differ by \(2i\sqrt{1-\eta}\,b\). Thus the fully corrected logical coherence is \(e^{-2(1-\eta)b^2}\), and the occupancy error on either definite calibration is \(\operatorname{erfc}(\sqrt{2\eta}\,A)/2\). This uses vacuum input at the loss port. The threshold bit alone generally cannot supply the phase correction. For the receiver distribution \(p(x)\) of mean \(\sqrt{\eta}\,A\) and variance \(1/4\), the coherence after the best correction based only on the bit is the lost-output overlap times
\[
\left|\int_{x\ge0}p(x)e^{4i\sqrt{\eta}\,bx}\,dx\right|
+
\left|\int_{x<0}p(x)e^{4i\sqrt{\eta}\,bx}\,dx\right|.
\]
At \(A=1.5,b=0.35,\eta=0.8\) the threshold error is \(0.365\%\). Keeping the bit alone permits coherence about \(0.7871\); keeping the analogue sample for correction permits \(0.9522\). This is an illustrative model. A large classical occupancy signal and reversible logical phase noise are compatible in the same shot.

For a test of irreversible amplification itself, vary the small logical response mismatch with the vacuum-versus-logical discrimination held fixed. Compare the weighted logical fidelity when the analogue record is used with when only the occupancy bit is retained. A separate control can reverse the mapping to the two physical detector pointer responses *before* amplification so the accepted logical states excite the response whose switch is claimed to select an outcome. That control addresses a law conditioned on a particular physical switch instead of on readout in general. A mathematical projection onto a coarse subspace agrees with these measurements. Whether and how that coarse outcome becomes definite remains the separate physical question.

The [reproduction](coarse_record_selection_check.py) checks 345 trace-decreasing instrument, tightness and pointer cases, and evaluates the published channel fits.
