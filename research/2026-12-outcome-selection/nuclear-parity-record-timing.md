# Can three published parity records hide an earlier spin choice?

A detector can report a parity, such as whether two labels agree, while leaving the individual labels coherent. The diamond experiment of [van Dam et al.](https://doi.org/10.1103/PhysRevLett.123.050401) records consecutive nuclear-spin parities with an optical electron-spin readout. Its four-record sequence has a specific timing ambiguity. With a maximally mixed preparation, a complete spin-basis projection between the second and third reads leaves the entire distribution of the four recorded signs unchanged in the ideal protocol. The experiment's independent final spin tomography supplies additional evidence about this interval.

## Which physical alternatives do the records distinguish?

In the preparation sequence the three measured operators are
\[
P_1=XYY,\qquad P_2=YXY,\qquad P_3=YYX .
\]
The fourth measurement in the separate single-shot experiment is \(P_4=XXX\). These operators commute. They obey \(P_1P_2=ZZI\) and \(P_3P_4=-ZZI\), so \(P_1P_2P_3P_4=-I\). Reading their signs establishes collective properties. The states within any joint sign sector are superpositions of a computational pattern \(z\) and its complement \(\bar z\), and each \(P_i\) flips all three sites. The mathematical model here is a projective parity instrument that preserves coherence *within* each parity subspace. This is the intended operation of the published apparatus. The optical records themselves are actual reported ancilla outcomes.

Starting from \(I/8\), the ideal uninterrupted four-read sequence has a uniform distribution on the eight sign strings satisfying \(s_1s_2s_3s_4=-1\). Insert complete \(Z\)-basis projection of all three nuclear spins just after the first two parity records. In the subensemble with prefix \(s_1,s_2\), the state becomes a uniform diagonal mixture over the four computational patterns with \(Z_1Z_2=s_1s_2\). It therefore gives an unbiased subsequent \(P_3\) sign, just as the uninterrupted preparation does. The \(P_3\) instrument regenerates a coherent pair in each occupied two-pattern sector. The \(P_4\) sign must be \(-s_1s_2s_3\) in either case because \(P_3P_4=-Z_1Z_2\). As a result every full record has the same probability in both experiments. The argument works conditional on each prefix, so even a projection probability that depends on those two published signs is invisible in this four-record distribution for the stated preparation. The full projection is a model of a sharp spin choice, with no publicly available copy of that extra label.

The placement matters. A complete computational projection after read one or three makes the signed four-record product have mean zero, whereas a projection after read two can keep its mean at the ideal value. The exact equality concerns the ideal four-record protocol with maximally mixed input. It does not assert that a more complete dataset, a calibrated nonideal implementation, or a different preparation will share the ambiguity. It also does not require mistaking a recorded parity for a definite spin value.

## What the extra tomography can see

In Fig. 2, the experiment prepares with \(P_1,P_2,P_3\) and separately measures each spin correlation used for tomography. Let \(\rho_s\) be the state conditional on a recorded triple \(s\) in its calibrated analysis frame. Define
\[
F_j^{\rm rec}=\sum_s p_s s_j\,\operatorname{Tr}(P_j\rho_s).
\]
This is a signed agreement correlation between a genuinely recorded ancilla outcome and an independently analyzed nuclear observable. It uses all eight record branches, including outcomes with lower fidelity, without conditioning on the sign of the final analysis. The quantity is an expectation between \(-1\) and \(+1\), not a state fidelity.

For a sharp projection of any individual computational spin just after the third read, the selected part has zero expectation of \(P_3\). This holds even if the other two spins remain coherent, because each local \(X\) or \(Y\) is off-diagonal in the selected spin basis. If \(q_3\) is the fraction so projected and the final analyzer estimates the state at this stage, then
\[
 F_3^{\rm rec}\le 1-q_3 .
\]
Use of the actually recorded sign makes the bound valid even when that sign sometimes misassigns the intended parity. The interpretation still depends on the tomography calibration. Local basis rotations as part of measuring the Pauli product do not count as extra state preparation.

The same idea brackets earlier windows. At a fixed point just after read \(j<3\), the selected part has zero expectation of \(s_jP_j\). On summing over all later results, an ideal unread commuting parity measurement preserves \(P_j\) in the Heisenberg picture. The subsequently generated branch coherence has an unbiased sign relative to \(s_j\) on those selected trials. Hence \(q_j\le1-F_j^{\rm rec}\) for a single specified early projection at this snapshot, followed by the tested commuting operations in the tracked frame. Real phase branching and gate imperfections require an independent calibration of this continuation. If their unread map has Heisenberg deviation at most \(\varepsilon_j\) in operator norm on \(P_j\), the bound under that continuation becomes \(q_j\le1-F_j^{\rm rec}+\varepsilon_j\). Any systematic final-readout error should also enter the error budget. This earlier-window inference cannot be made from the four reported signs alone.

The verifier extracts all 56 blue bars from the vector Fig. 2 in [the arXiv PDF](https://arxiv.org/pdf/1902.08842), using the printed branch probabilities. The probability-weighted GHZ fidelity is \(0.6345\), which reproduces the paper's \(0.634(3)\). The recorded-sign correlations are about \(0.542,0.683,0.791\) for the first, second, and third reads. Their nominal conditional upper bounds on a sharp individual spin projection are \(0.458,0.317,0.209\), respectively. The first two limits assume the ideal unread continuation, and all three use tomography with final-readout correction. These are central reconstructions from the displayed data, without raw shot error estimates or independent norm calibration for the earlier continuation. The strongest direct result comes after the third record, before the final state analysis. Across the eight branches the target-pair coherence alone, reconstructed from all four transverse stabilizers, gives a weaker average upper bound about \(0.355\). Measuring agreement with the latest recorded parity improves it because a selected single site erases the full product in every pair sector.

A direct follow-up would keep the first two readouts unchanged, then randomly verify the already reported \(P_2\) after the test interval on some trials, using the original \(P_3\) on others. With ideal instruments the repeated \(P_2\) agrees always for an undisturbed state and is unbiased after a complete computational choice in that gap. The random choice and the repeated-read calibration locate the test in time. This would test whether a microscopic optical report completes the *individual* spin assignments. The data and the proposed test leave the physical process that selects the reported collective parity open.

**Verification.** Run `python nuclear_parity_record_check.py` with NumPy. Passing the linked van Dam PDF also reproduces the Fig. 2 vector extraction with PyMuPDF.
