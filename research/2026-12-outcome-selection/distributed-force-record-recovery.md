# Can separate force probes recover the same quantum record?

16 December 2026 · [One-bit force recovery](one-bit-force-recovery.md) · [Protected gravity-record erasure](gravity-record-erasure-test.md) · [Independent record calibration](branch-calibration-and-upstream-records.md)

Several probes can all carry information about the same mass path while the full record remains coherent. After a complementary source read, a fixed receiver can recover the unknown state more often by joining probes quantum mechanically than it can with only classical messages from those probes. The genuine early-projection candidate removes this recovered entanglement. Withholding a known probe's erasure bit gives an ordinary-loss control with an exact prediction.

## Make multiple copies of the path information coherently

Let a two-path source \(A\) initially share a Bell pair with an isolated reference \(R\). A path-preserving force writes a pure state \(\lvert e_{ij}\rangle\) into probe \(i\) conditional on source path \(j=0,1\). Assume the probe states are products conditional on that path. An example is a set of calibrated controlled-phase interactions \(\hbar g_iZ_A Z_i\) with independently prepared probe qubits. The modulus of the overlap in probe \(i\) is \(s_i=|\langle e_{i1}|e_{i0}\rangle|\). Compensate the known overlap phases. The ordinary source-fringe factor when all probes are ignored is \(\prod_i s_i\). Redundant recording of path information in a coherent environment is established as a decoherence mechanism. [Riedel and Zurek, redundant photon records](https://doi.org/10.1103/PhysRevLett.105.020404).

Measure the source in the complementary basis, discard it, and send its one-bit result causally. In the frame defined by that bit the reference and probes hold
\[
\lvert\Psi\rangle=\frac{1}{\sqrt2}\left(\lvert0\rangle_R\bigotimes_i\lvert e_{i0}\rangle+\lvert1\rangle_R\bigotimes_i\lvert e_{i1}\rangle\right).
\tag{1}
\]
No quantum system can leave \(R\), and the receiver cannot use a measurement of \(R\) for acceptance. The source's public bit is a complementary-basis outcome. Its emission does not report the original mass path.

For the competing objective law, let a branch-independent first clock with intensity \(\Gamma(t)\) apply \(P_j=\lvert j\rangle\langle j\rvert\) to the original source while its two paths are fixed. No event leaves the normalized source state unchanged. The first-event probability by time \(T\) is \(r=1-e^{-\int_0^T\Gamma(t)dt}\), with label weights \(r p_j\) on initial populations \(p_j\). A latch can keep the sampled sign and send a retarded force signal. The projection that makes the sign actual and the choice of rate are additional physical postulates. Conditional on the sign, each probe can still be prepared in the same \(e_{ij}\) as its definite-path calibration in the coherent model. The objective event removes the cross term between the two terms in (1). Consequently the ordinary choice to read the probe paths can agree for the two models, while phase recovery differs.

## The best single receiver and the best joint receiver

Designate a fixed receiving group \(G\) whose probes can be processed jointly. Probes outside \(G\) can use local quantum instruments and exchange classical messages with the receiver. They cannot send quantum systems or use additional shared entanglement across the cut to \(G\). Let \(s_G=\prod_{i\in G}s_i\) and let \(q>0\) be the all-trial acceptance probability. For the coherent state in (1), the exact best accepted Bell overlap is
\[
C_G(q)=
\begin{cases}
1,&q\le1-s_G,\\
\tfrac12+\sqrt{\lambda_G(q-\lambda_G)}/q,&q>1-s_G,
\end{cases}
\qquad \lambda_G=(1-s_G)/2 .
\tag{2}
\]
This includes a single fixed receiver and the case where all probes are physically collected. The source bit is available in both cases. Adaptive classical communication and arbitrary local filtering at the helpers do not raise this optimum.

For the upper bound, the smaller initial Schmidt weight across \(G\) versus all other systems, including \(R\), is \(\lambda_G\). This follows from the equal mixture of the two group states, with overlap \(s_G\). On each pure outcome the Schmidt rank stays at most two. The smaller Schmidt weight \(e=1-\lambda_{\max}\) cannot increase on average under local operations and classical communication. The opposite side's reduced density matrix is unchanged on average by a local operation, and \(1-\lambda_{\max}\) is concave. All discarded outputs can be refined into pure Kraus branches for this bound. Thus \(q\mathbb E[e\mid\mathrm{acc}]\le\lambda_G\). A two-qubit pure state of smaller Schmidt weight \(e\) has Bell overlap at most \(1/2+\sqrt{e(1-e)}\), a concave increasing function on \([0,1/2]\). This gives (2) also for mixed accepted states after ignoring the refined outcomes. This use of a Schmidt-weight bound follows the established single-copy concentration and measurement-assisted localization framework. [Vidal, single-copy entanglement transformations](https://arxiv.org/abs/quant-ph/9902033) · [Popp et al., localizable entanglement](https://arxiv.org/abs/quant-ph/0411123).

For equality, let each helper measure in the symmetric and antisymmetric basis of its two probe states. After known phase compensation the coefficients for the two paths have equal magnitudes and differ by a sign only on the antisymmetric outcome. Thus the helper's outcome bit has no path information on a definite input and supplies a phase correction. The receiving group collects the source bit and the parity of the helper bits. Its remaining two-state code has overlap \(s_G\). Apply the [one-bit filter](one-bit-force-recovery.md), with retained smaller Schmidt weight \(\min(q/2,\lambda_G)\) before normalization. This attains (2). Summing the two complementary source outcomes gives success effect \(qI\) on the original source. In the exact range the accepted channel is the identity up to the calibrated correction. A late detector can measure any basis of the returned state with the original Born probabilities. The helper bits and final result become public only through ordinary causal signaling.

Reuniting a probe with overlap below one increases the perfect-transfer probability when the group overlap is still positive. For \((s_1,s_2,s_3)=(0.8,0.6,0.5)\), a fixed receiver at probe 1 has perfect-transfer probability at most **0.20**. Collecting all three coherently raises it to **0.76**. At common acceptance \(q=0.60\), the optimal fidelities are **0.87268** and **1**, respectively. Both settings use the same forward interaction and the same ordinary probe record calibration.

## A loss control that can be changed after the force write

In the filter range \(0<q\le1-s_G\), keep the same run and receiver acceptance in every arm. Send all helper bits in one setting. In another, withhold the bit from any chosen subset \(H\) of helpers. A withheld bit acts exactly like discarding that helper's probe. The two sign amplitudes no longer average to the same phase, and the original cross term is multiplied by \(\prod_{i\in H}s_i\). The helper bit may be generated in both arms. Vary only whether the receiver gets it. In this product model, an independently uncollected fragment of overlap \(u\), a calibrated independent sign error \(\beta\le1/2\) on the delivered parity with no decoder side information, and the independent early-event fraction \(r\) give the factor
\[
d=(1-r)u(1-2\beta)\prod_{i\in H}s_i .
\tag{3}
\]
For the indicated exact-range filter, \(F_{\rm acc}=(1+d)/2\). This is also the upper limit for local protocols with access only to the same probes and bits. For the withheld probes no other output or record may reach the receiver or its helpers during the test. After tracing those records, the corrected resource is the mixture of weight \(d\) of its coherent counterpart and weight \(1-d\) of the path mixture. The two components give the same acceptance distribution for any protocol on the probe side alone. The path mixture is separable from \(R\). Its accepted Bell overlap cannot exceed one half, whereas the coherent component cannot exceed one. At larger \(q\) the same argument gives the upper bound \(d C_G(q)+(1-d)/2\).

For the numerical example with receiver 1 and \(q=0.20\), ideal complete help gives fidelity \(1\). Withholding only the third helper's bit gives \(0.75\), even if every write was coherent. If all runs underwent an early sharp choice, sending the bit again cannot restore entanglement and fidelity stays at most \(0.50\). Equations (2)–(3) allow a combined test. Read ordinary path calibration on separate runs, vary which erasure messages arrive after an otherwise fixed write, and compare local recovery with coherent collection of the probes. A missing ordinary record can imitate the objective loss in (3). Calibrate it independently before assigning residual loss to a path event. A force arriving from an exact classical source label is a distinct mechanism from a reversible record, even when both agree on the separate label calibration.

Complementary readout on separated optical systems has been demonstrated. The product force-probe preparation, the controlled message-loss test and coherent reunion described here are proposed for this source model. Establishing a gravitational interaction with these properties would also require a calibrated nongravitational background and independently measured probe overlaps. [Ma et al., separated quantum erasure](https://arxiv.org/abs/1206.6578).

The [checker](distributed_force_record_recovery_check.py) verifies the phase erasure, acceptance, and Bell overlap directly on product probe states, and checks the random local-instrument bounds without assuming the chosen filter.
