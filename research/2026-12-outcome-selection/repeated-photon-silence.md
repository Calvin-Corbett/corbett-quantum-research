# Can a detector's silence reveal whether it already chose an outcome?

**Result.** After four photons the optimal tetrahedral reader makes an exact declaration with probability \(8/9\). On the remaining \(1/9\) its quantum memory is independent of the source label, and the silent source is restored by a known phase correction alone. The entire reader can then start another four-photon block while preserving the optimum at every intermediate count. This gives an experiment for an irreversible early choice under a model in which that choice leaves the calibrated photon marks intact.

## 1. A sharp report or an exactly reversible silent branch

Use the [repeated-photon reader](repeated-photon-outcome.md). Its four source projectors are \(P_j=|j\rangle\langle j|\). The Gram matrix of the conditional photon states after \(n\) copies is \(G_n\). The optimum uniform exact-report probability is \(s_n=\lambda_{\min}(G_n)\), with residual Gram matrix \(X_n=G_n-s_nI\). At \(n=4\) the controlled photon phases of the [explicit tetrahedral states](repeated-photon-outcome.md) give
\[
 G_4=\frac89I+\frac19{\bf 1}{\bf 1}^\dagger,\qquad
 X_4=\frac19{\bf 1}{\bf 1}^\dagger .
\]
The residual matrix is rank one, so the four unnormalized pending memory vectors coincide and have norm \(1/3\). A different phase convention can leave a known diagonal unitary \(D\) on the source. Thus the four-photon instrument on the source is
\[
 \mathcal I_j(\rho)=\frac89P_j\rho P_j,\qquad
 \mathcal I_{?}(\rho)=\frac19D\rho D^\dagger .
\]
On a silent trial, record the absence of a report and apply \(D^\dagger\). The source, including any entanglement with an isolated reference, is restored. No access to the four emitted photons or reversal of the earlier coherent interactions is needed. The memory factors from the source and can be reset. The effects of the instrument are proportional to \(P_j\) in the reported branches and to the identity in the silent branch.

The failure probability obeys \(1-s_{n+4}=(1-s_n)/9\). A finite four-step controller can therefore reinitialize at each silent fourth count. Conditional on remaining silent it starts with the original source and a fresh memory. The overall probability of still waiting after \(4m+r\) photons is \(9^{-m}(1-s_r)\), so identical blocks achieve the same optimal law as the indefinitely programmed reader. They preserve the Born label weights and the same per-photon report schedule.

There are also exact recovery opportunities at other counts if the surviving memory is still accessible. Write \(C_n=X_n/(1-s_n)\) for the Gram matrix of the normalized silent memory vectors. At \(n\equiv2\pmod4\), rephasing the outer three labels puts \(C_n=(4/3)I-(1/3){\bf1}{\bf1}^\dagger\). Its three Fourier components with nonzero wavenumbers give a rank-three realization in which measuring the memory returns one of three known diagonal phase unitaries. Feedforward then restores the source on all those silent trials. At odd \(n\) the residual memory qubit carries the tetrahedral marks or their complex conjugates. Its deterministic feedback fidelity and exact heralded success probability are the [tetrahedral optima](four-label-photon-eraser.md), \(93.30\%\) and \(2/3\), conditional on silence. The fourth count is special because it needs no further memory measurement.

## 2. When exact silent recovery needs no memory measurement

For \(d\) pure conditional marker states let \(G\) be their Gram matrix, with every diagonal entry one, and request a common probability \(s\in(0,1)\) of an exact report. Full recovery by a known phase correction on the source alone is possible precisely when \(G-sI\) is positive and rank one. Sufficiency follows from collinear equal-norm memory vectors. Necessity follows because a coherent superposition of any two labels can remain pure under the silent channel only if their residual memory vectors are collinear. The nonzero off-diagonal magnitudes must all equal \(1-s\), and the phase around each triangle of indices must add to zero modulo \(2\pi\).

For repeated equiangular marks with pairwise overlap magnitude \(0<r<1\), write the nonzero directed overlaps as \(G_{ij}=r e^{i\theta_{ij}}\) for \(i\ne j\). The rank-one condition at count \(n\) holds exactly when every triangle obeys
\[
 n(\theta_{ij}+\theta_{jk}+\theta_{ki})=0\pmod{2\pi}.
\]
If the condition holds, fixing all phases relative to the first index supplies the diagonal gauge, \(s=1-r^n\) is the optimal report probability, and the silent memory can be reset. In particular a phase pattern with an irrational triangle phase divided by \(2\pi\) has no exact memory-free reset at any finite positive count. The tetrahedron has a common period of four. This criterion explains why repeated signals with shrinking pairwise overlaps can alternate between very different silent branches.

This exact condition is sensitive to preparation. After calibrating phases, suppose the actual fourth-photon Gram matrix differs from \(G_4\) by a Hermitian perturbation of operator norm at most \(\eta<1/9\), and the receiver implements the corresponding optimum uniform unambiguous operation. Its silent weight differs from \(1/9\) by at most \(\eta\) by the eigenvalue perturbation bound. On the \(d=4\) maximally entangled calibration input, the silent fidelity in that calibrated phase gauge obeys \(1-F\le\eta/(1/9-\eta)\). To see this, put \(s=s_4+\delta_s\), \(q=1-s\), \(e=\langle+|(G-G_4)|+\rangle\), and \(|+\rangle={\bf1}/2\). The fidelity is \(\langle+|(G-sI)|+\rangle/(4q)\), with \(4q[1-F]=-3\delta_s-e\le4\eta\). This accounts for source-mark errors in the stated operation. Gate, measurement and collection errors have separate calibrations.

## 3. Test a proposed first choice before the report

Prepare \(|\Phi_4\rangle=\tfrac12\sum_j|j,j\rangle\) between source and isolated reference. Feed the reader four collected photons or stop on its first exact report. On a trial with no report after four, apply the known source phase correction and measure the source–reference correlations. Compare that with a physical model in which an event before the earliest conclusive port can act as a sharp projection onto one \(P_j\). It must remove coherence with the other labels to be tested by this procedure. No access to the reference is used in the detector dynamics.

In such a selected subensemble, the source and reference are separable and their attainable overlap with \(|\Phi_4\rangle\) is at most \(1/4\). If fraction \(f_?\) of the silent trials had an early sharp event, then \(F_?\le1-3f_?/4\). The report and no-report probabilities are identical to the coherent case when the early projection leaves the subsequent calibrated marks unchanged and the source populations average to their original values. Even branch-dependent sharp-event probabilities do not bias the silent cohort if the conditional photon stream for each label is unchanged: the silence probability is \(1/9\) for every definite label, and the optical reduced state ignores any remaining source off-diagonal terms. Under that premise \(f_?\) equals the early-event fraction across the test cohort before heralding. If there is only a lower bound \(q_{\min}\) on silence probability conditional on an early event, the preselection fraction instead obeys \(f\le f_?\,\Pr(?)/q_{\min}\). Without such calibration the direct bound concerns the silent trials.

No full tomography is required for a conservative limit. After the silent flag, choose uniformly between the matched label basis and the Fourier basis with conjugate settings at the two stations. Let \(P_Z=\sum_j|j,j\rangle\langle j,j|\) and \(P_F=\sum_k|u_k,u_k^*\rangle\langle u_k,u_k^*|\), with \(u_k\) the Fourier vectors. Their product in either order is \(|\Phi_4\rangle\langle\Phi_4|\), since every overlap of a basis correlation vector from the two sets equals \(1/4\). Hence \(P_Z+P_F\le I+|\Phi_4\rangle\langle\Phi_4|\). For the observed average pass probability \(p_{\rm pass}\), this gives
\[
 F_?\ge 2p_{\rm pass}-1,\qquad f_?\le \frac83(1-p_{\rm pass}) .
\]
The choice of verification basis is after the silent flag, and accepted runs must be counted for both settings under the same readout calibration. [Hofmann, complementary fidelity estimates](https://doi.org/10.1103/PhysRevLett.94.160504). [Bavaresco et al., high-dimensional certification](https://doi.org/10.1038/s41567-018-0203-z).

For independent identically distributed accepted trials with the verification settings chosen independently, 160 passes out of 160 silently accepted trials would give an exact one-sided \(95\%\) upper bound of \(4.95\%\) on \(f_?\), from \(p_{\rm pass}\ge0.05^{1/160}\). The ideal acceptance rate requires about 1440 prepared four-photon sequences on average for that sample. These figures describe the statistical part of a proposed test and assume calibrated basis readout. No such runs have been collected here. The experiment targets a physically irreversible early choice while holding fixed the later observable report counts.

Run `python repeated_photon_silence_check.py` to check the residual states, repeated blocks, perturbation estimate and verification probabilities.
