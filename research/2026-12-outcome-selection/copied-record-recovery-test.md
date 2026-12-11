# Can the original quantum state survive several readable copies of the result?

**Result.** Chen et al. produced a six-photon state in which five photons ideally carry the same readable polarization record. The original photon had almost zero coherence on its own, while tomography of all six gave a GHZ fidelity of \(0.859\pm0.002\). This bounds a hypothesized irreversible choice of the whole branch after the copies were made to about \(28.2\%\) of that accepted ensemble, under the stated assumptions. The same tomography certifies a lower bound on Bell-pair recovery if four of the records are read in the complementary basis. Withholding just one complete, orthogonal copy would prevent that recovery in the ideal preparation, even under fully reversible microscopic dynamics.

## 1. Which physical records have to be recovered?

Entangle a system \(S\) with an isolated reference \(R\). A branch-preserving detector then gives the joint state

\[
|\Psi\rangle=\frac{|00\rangle_{RS}|e_0\rangle_{AU}+|11\rangle_{RS}|e_1\rangle_{AU}}{\sqrt2}.
\]

The register \(A\) can be controlled after the measurement interaction. The register \(U\) cannot be controlled. It can include a copy deliberately withheld from the experimenter, a record in readout electronics, or escaped degrees of freedom. An initially mixed environment can be included by adding a purification to \(U\). The two conditional environment states are unit vectors. Write \(T=\operatorname{tr}_U|e_0\rangle\langle e_1|\) and \(\rho_U^j=\operatorname{tr}_A|e_j\rangle\langle e_j|\).

The recoverable coherence from partial access is the trace norm \(\|T\|_1\), the root fidelity \(f_U=\|\sqrt{\rho_U^0}\sqrt{\rho_U^1}\|_1\) by [Uhlmann's theorem](https://doi.org/10.1016/0034-4877(76)90060-4). The partial-environment trace-norm formula is known from [Miatto et al.](https://doi.org/10.1103/PhysRevA.92.062331), with complementary-measurement recovery discussed by [Buscemi et al.](https://arxiv.org/abs/quant-ph/0611070). For this protected-reference experiment the corresponding optimum Bell fidelity, counting all recovery attempts and keeping \(R\) untouched, is

\[
F_{\rm rec}^{\max}=\frac{1+f_U}{2}.
\tag{1}
\]

For attainability, extend the polar factor of \(T\) to a unitary. Measure \(A\) in its eigenbasis and correct the phase on \(S\) for each result. In that basis, the absolute diagonal entries of \(T\) sum to \(\operatorname{tr}\sqrt{T^\dagger T}\). For the upper bound, even an arbitrary trace-preserving recovery on \(S,A\) has two diagonal Bell terms at most \(1/4\) each. Its off-diagonal term is controlled by an adjoint channel applied to \(|1\rangle\langle0|\), a contraction in operator norm. Duality of trace and operator norms bounds the two off-diagonal Bell terms by \(\|\,|0\rangle\langle1|\otimes T\,\|_1/2=\|T\|_1/2\). Equation (1) therefore does not require implementing joint coherent control of \(S,A\) when the optimal measurement on \(A\) is available.

If a retained register alone can identify the path with optimal equal-prior success \(P_{\rm guess}=(1+\Delta)/2\), with \(\Delta=\|\rho_U^0-\rho_U^1\|_1/2\), then

\[
(2F_{\rm rec}^{\max}-1)^2+(2P_{\rm guess}-1)^2\le1 .
\tag{2}
\]

This uses the [fidelity–trace-distance inequality](https://arxiv.org/abs/quant-ph/9712042). A perfectly readable retained copy gives \(F_{\rm rec}^{\max}=1/2\). If all branch records are controlled and there is no other leakage, \(f_U=1\). For independent pure records left in \(U\), \(f_U\) is the product of their branch overlaps in modulus. This factorization cannot be inferred from individual copy calibrations alone. For example, the classical distributions equally supported on \(00,11\) and \(01,10\) have identical marginals in each copy and disjoint joint supports. The joint register can hold a complete record even when each copy alone looks uninformative.

An irreversible branch projection is a different physical description of lost coherence. For a projection event that destroys the cross term while preserving the branch populations, there is no complementary record measurement that recovers the original Bell state on the selected trajectories. In the special case of an independent probability \(q\) of this event and ordinary copying modeled by \(T\), the observed recovered Bell contrast \(2F_{\rm rec}-1\) is \((1-q)f_U\) under the optimal ideal eraser. A single failed recovery gives the same contrast for many pairs \((q,f_U)\). A calibrated setting in which the known copies are all controlled can distinguish the two mechanisms. The inference still depends on ordinary leakage outside those controls.

## 2. Apply the distinction to six measured photons

[Chen et al.](https://doi.org/10.1016/j.scib.2019.03.032) used three photon pairs and postselected polarization fusions to prepare a system photon and five simulated environmental fragments. In setting \(A\), all five records are orthogonal in the target preparation, and the six ideal photons are in \(|{\rm GHZ}_6\rangle=(|0^6\rangle+|1^6\rangle)/\sqrt2\). In their [Fig. 3 and tomography results](https://arxiv.org/pdf/1808.07388#page=4) the global target fidelity is \(F_6=0.859\pm0.002\); the reported relative entropy of coherence of the system photon alone is \(0.001\pm0.004\), in bits. These are different observables on the same preparation. The first diagnoses the global superposition and the second its locally accessible coherence. Fidelity is taken here as target-state population.

Reserve one record photon as an untouched reference for the recovery step. Suppose a candidate event selects an entire \(0^6\) or \(1^6\) branch after all records have been formed, with no later operation crossing the reserved-photon partition or rebuilding entanglement before analysis. Every such selected trajectory is separable across that partition and its fidelity with the target is at most \(1/2\), by the equal Schmidt coefficients of the target across that cut. If fraction \(q\) of the accepted tomographic ensemble has selected a branch, \(F_6\le 1-q/2\). The published central value gives \(q\le0.282\). The paper's quoted fidelity uncertainty would shift this calculation by \(0.004\) per reported standard deviation. It is a bound on the accepted sixfold-coincidence tomography, not the fraction among every source trigger or a new confidence interval. It addresses physical selection of the full branch, not a model with definite hidden variables and coherence still present in the joint state.

For the ideal eraser, read the other four records in \(X\), keep every result, and correct the phase of \(S\) by their parity. No two-photon interaction or measurement of the reserved photon occurs before the final joint analysis. On an actual input state the resulting Bell fidelity is

\[
F_{\mathrm{parity}}=
\frac{1+\langle Z_R Z_S\rangle+
\langle X_R X_S K\rangle-\langle Y_R Y_S K\rangle}{4},
\qquad K=\prod_{i=1}^{4}X_i .
\tag{3}
\]

This requires three correlator settings, with marginalization over the other record channels for \(Z_RZ_S\). Its pullback is the joint projector onto \(Z_RZ_S=+1\) and \(X_RX_SK=+1\). The GHZ vector lies in that subspace, so \(F_{\mathrm{parity}}\ge F_6\) even for nonideal reconstructed input states, if the eraser itself is ideal. The lower bound from the published data is \(0.859\), with the quoted source uncertainty. The original experiment performed tomography; this describes what the tomography implies about a subsequent ideal phase-recovery operation. Leaving any one of the four perfect copies unobserved gives \(F_{\rm rec}^{\max}=1/2\) on the ideal GHZ state.

There is a graded control in the same experimental encoding. Setting \(B\) has three strong records and two weak records with the published rotations \(72^\circ\) and \(100^\circ\). Keep a strong record as the reference. Their ideal conditional weak-record overlaps are \(\cos(36^\circ)\) and \(\cos(50^\circ)\). If the remaining strong copies are all controlled, equation (1) predicts fidelities of \(0.905\) when only the \(72^\circ\) record is unobserved, \(0.821\) when only the \(100^\circ\) record is unobserved, and \(0.760\) when both are unobserved. These are ideal target-state controls, distinct from the measured preparation fidelity and ordinary loss in setting \(B\).

## 3. Carry the test back to the threshold detector

In the [optical threshold test](optical-gain-and-threshold-choice.md), the public record is a coarse bin \(y\), and the finer memory is the photon number \(n\). Assume the coarse bin is measured first. In the cavity version write the four binary digits \(b_i(n)\), \(i=0,\ldots,3\), into separate coherent registers for \(n=0,\ldots,15\). The remaining photon numbers are an overflow outcome. A complementary \(X\) measurement of each available memory bit gives a phase \((-1)^{s_i b_i(n)}\) on a number component, with a known uniformly random sign bit \(s_i\). Apply the same phase once more to cancel it. This restores within-bin coherence without changing the previously issued threshold bit. A destructive measurement of the actual number or an inaccessible orthogonal copy cannot be canceled this way. The number-dependent controls build on the binary photon-number measurement of [Curtis et al.](https://doi.org/10.1103/PhysRevA.103.023705). Keeping the number memory coherent until the choice of read basis is an extra requirement.

If a subset \(J\) of the four bits is inaccessible, trace those memories out. The cavity is left with an incoherent sum over patterns \(z=b_J(n)\) within the same public threshold bin. Let \(\Pi_{y,z}\) project onto their common Fock support and \(G_{y,z}=V^\dagger\Pi_{y,z}V\) be its compression to the encoded qubit. The optimum exact Bell-pair recovery probability, including failed trials and overflow, is

\[
P_{\rm exact}(J)=\sum_{y,z}\lambda_{\min}(G_{y,z}) .
\tag{4}
\]

The public bit is left untouched. For attainability, resolve \(z\) in the cavity without measuring \(n\) inside its support and use the optimal conditional filter in that sector. For optimality, write the inaccessible memory as the Kraus label \(z\). Any successful channel on the logical input to recovered \(S\) that restores the Bell state with untouched \(R\) has rank-one Choi matrix. Every recovery Kraus operator composed with any of the sector operators must therefore be a scalar times the identity on the encoded input. Positivity and trace nonincrease bound the total success contribution of sector \(y,z\) by \(\lambda_{\min}(G_{y,z})\), even if the recovery did not explicitly report \(z\). The measurement attaining this bound respects the earlier threshold outcome.

For \(V=D(2)\) on the vacuum and one-photon inputs and threshold \(n>4\), the exact ideal predictions are

| Inaccessible bit or bits | Exact Bell recovery per original trial |
|---|---:|
| none | 19.44% |
| \(b_0\), parity of \(n\) | 18.86% |
| \(b_1\) | 19.25% |
| \(b_2\) | 7.54% |
| \(b_3\) | 15.63% |
| all four | 0% |

The public threshold probabilities are the same in all cases. Which bit is inaccessible matters more than simply counting the number of missing records. Keeping the live number register and choosing its read basis only after the public click lets the experiment test a whole-branch selection tied to the moment the extra record was written. The ideal ordinary prediction is recovery even after a perfectly readable number record has existed in coherent memory. If a real branch selection has occurred by then, later local operations cannot recreate entanglement with the isolated reference. For a laboratory comparison, independently calibrate dephasing of the memory and leakage to every other readout port. Failure to recover by itself leaves both explanations in play.

### Checks

The polar-basis recovery and independent singular-value fidelity agreed within \(1.3\times10^{-15}\) for 320 seeded correlated environments. Direct oscillator displacement verified the Fock amplitudes; explicit bit-basis measurements and phase corrections checked all 16 subsets of copied bits and the 32 inclusions between subsets. Exact Bell-restoration errors were below \(7\times10^{-16}\). Direct six-register evolution tested the complete-copy eraser, a missing perfect copy, and an already pinched branch. The Bell-fidelity pullback was also checked against 32 directly decoded pure states. Numerical seed 20261210. The six-photon numbers in §2 use the paper's printed summaries rather than reconstructed raw counts.
