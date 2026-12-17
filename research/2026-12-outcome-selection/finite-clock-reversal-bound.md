# How much timing blur can imitate a path choice at emission?

17 December 2026 · [Redshifted decay clock](gravity-decay-clock-selector.md) · [Protected-reference erasure](gravity-record-erasure-test.md)

The ideal decay-clock test can return an entangled state exactly when the emission time is known. Any positive-width clock bin can make exact return impossible after an ordinary emission. For the model below, the relevant laboratory test is how much entanglement returns at a specified success rate. With a finite time resolution and an 80% return rate in the worked example, ordinary dynamics allow **98.72% Bell fidelity**. A path choice at every first emission limits it to **53.11%**.

## Model what the timing electronics actually retained

Use the held-source experiment in the [decay-clock note](gravity-decay-clock-selector.md). The source begins entangled with an isolated reference. A first emission at dimensionless exposure \(u\) has density \(p_s(u)=r_s e^{-r_su}\) on source path \(s\), with no-click probability \(e^{-r_sU}\) by the deadline \(U\). The shared output writes a relative phase \(\phi(u)\). The electronics retain a history \(h\) obtained from a path-independent classical response \(k(h|u)\), such as the bin containing the arrival. The exact time and emitted field are outside the reversal. The no-click history is flagged separately. Here a timing bin collects a classical mixture of the possible true arrival records. A coherent temporal-mode projection would be a different receiver.

On the correlated source-reference basis \(|00\rangle,|11\rangle\), the unnormalized conditional state is

\[
\rho_h=\frac12\begin{pmatrix} A_h & C_h\\ C_h^* & B_h\end{pmatrix},\qquad
(A_h,B_h)=\int du\, k(h|u)(p_+(u),p_-(u)),\qquad
C_h=\int du\, k(h|u)\sqrt{p_+(u)p_-(u)}e^{i\phi(u)} .
\]

For the no-click bin, \(A_0=e^{-r_+U}\), \(B_0=e^{-r_-U}\), and \(|C_0|=\sqrt{A_0B_0}\). Define \(\gamma_h=|C_h|/\sqrt{A_hB_h}\) when both masses are positive. Cauchy–Schwarz gives \(0\le\gamma_h\le1\). Equality requires the two complex amplitude functions inside the same timing record to be proportional almost everywhere. With unequal positive \(r_+,r_-\), their magnitude ratio varies strictly over any clock bin of positive width. A relative phase that varies within the bin can also break proportionality when rates are equal. Hence such an emitted bin has \(\gamma_h<1\).

The explicit alternative law projects the source path at every first emission, with the time and path probabilities \(\pi_s p_s(u)du\) for input populations \(\pi_s\). Completed emissions have the original Born label weights. Retaining a coarse time record keeps the same measured \(A_h,B_h\), while \(C_h=0\) in every emitted bin. A later source analyzer could read the selected label. The measured clock by itself has overlapping time laws. The source projection is the extra event premise.

## Optimize the return with only the recorded bin

Allow any heralded quantum operation on the source conditioned on \(h\), leaving the reference isolated. The output is scored against the original Bell state. Let \(q_h\) be its success mass per input trial, with \(0\le q_h\le(A_h+B_h)/2\). Let \(\mu_h=\min(A_h,B_h)/2\). A phase correction and diagonal filter give the exact optimum target overlap on the successful outputs:

\[
q_h F_h^{\max}(q_h)=\frac{q_h}{2}+\gamma_h
\begin{cases}
q_h/2, & q_h\le2\mu_h,\\
\sqrt{\mu_h(q_h-\mu_h)}, & q_h>2\mu_h .
\end{cases}
\]

To see optimality for general local filters, write their successful Kraus matrices as \(M_j\). The correct-output masses from each path are \(x=A_h\sum_j|(M_j)_{00}|^2/2\) and \(y=B_h\sum_j|(M_j)_{11}|^2/2\). Wrong-path outputs contribute to the success mass but do not overlap the target. Cauchy–Schwarz bounds the target numerator by \((x+y)/2+\gamma_h\sqrt{xy}\). The total per-path masses, including wrong outputs, still fit the caps \(A_h/2,B_h/2\). A single diagonal filter can attain those same masses in the correct outputs and align the cross term. Hence an optimal filter can be diagonal with \(x+y=q_h\). Balancing the masses is optimal until the weaker path is exhausted. If a bin has support on just one path, take its cross term to be zero. This is a special case of local two-qubit filtering with an explicit rate constraint and no operations on the reference. [Verstraete, Dehaene and De Moor](https://arxiv.org/abs/quant-ph/0011111).

For any prescribed all-trial success probability \(Q=\sum_h q_h\), maximize the sum of these per-bin target numerators subject to the success caps and the sum constraint. The cross term is concave in \(q_h\). The optimum allocates success where its marginal gain is largest, until the target \(Q\) is reached. A measured success flag and fidelity together specify the experimental score. Arbitrary selection of a small surviving sample cannot increase the score at a fixed measured \(Q\).

Each click bin with \(\gamma_h<1\) has \(F_h^{\max}<1\) at any nonzero success mass, even under optimal postselection. Thus both the ordinary and fully projected models can return an exact Bell state only from the no-click bin for a clock with such finite-width bins. Their exact-return ceilings coincide at \(\min(A_0,B_0)\). The distinction from the [ideal exact-timestamp calculation](gravity-decay-clock-selector.md) is singular at perfect fidelity. The gap at a fixed positive tolerance still survives.

## Use the returned fraction as part of the test

For equal-width bins of width \(\Delta\) in exposure and a phase \(\phi(u)=\omega u\), the ordinary click value of \(\gamma_h\) is independent of the bin center. With \(r_++r_-=2\) it is

\[
\gamma(\Delta)=
\frac{\sqrt{r_+r_-}|1-e^{(-1+i\omega)\Delta}|}
{\sqrt{1+\omega^2}\sqrt{(1-e^{-r_+\Delta})(1-e^{-r_-\Delta})}} .
\]

At small width \(\gamma(\Delta)=1-[\omega^2+(r_+-r_-)^2/4]\Delta^2/24+O(\Delta^4)\). It quantifies ordinary timing loss from both phase blur and unresolved differences in emission rate.

For the controllable benchmark \(r_+=1.2\), \(r_-=0.8\), \(U=3\), and \(\omega=4\) radians per unit exposure, 15 time bins give \(\gamma=0.973534\). At \(Q=0.80\) the optimal conditional Bell fidelity is **98.72%**. At the same \(Q\) a projection at every emission gives at most \(1/2+e^{-U}/(2Q)\), or **53.11%**, since all coherence comes from silence and \(Q\) exceeds that entire bin's mass. The strict exact-return ceiling is **2.73%** for both. At the same overall success probability, deliberately combining the 15 clock bins into one ordinary emission flag reduces the optimum fidelity to **64.33%** without changing the photon source. The separate effects of binning and projection can therefore be large in the same detector.

With a fixed calibrated diagonal filter, let \(G_0\) and \(G_{\rm click}\) be the ordinary contributions to the target numerator above \(Q/2\), from silence and clicks. A path projection on a constant fraction \(\alpha\) of emitted histories leaves the same success rate and predicts \(Q(F-1/2)=G_0+(1-\alpha)G_{\rm click}\). This uses a fraction independent of release time, input path and filter. A measured deficit can constrain that candidate once the ordinary phase and hidden records have been calibrated.

The proposed test calibrates the two time laws on held paths and calibrates the phase response in an independent reversible run. Randomly keep either the fine or deliberately coarsened timestamps and use only the assigned record for the echo. Record all success and failure flags, sweep the timing bin size at fixed success probability, and compare with a deliberately applied source projection at a registered click. This conditional model requires accounting for unobserved path-sensitive outputs. Timestamp feed-forward and probabilistic measurement reversals have been demonstrated in separate systems. The finite-resolution comparison for the redshifted detector is a prediction. [Feng et al.](https://doi.org/10.1038/s41467-023-44220-z) · [Katz et al.](https://arxiv.org/abs/0806.3547) · [Hidden-output calibration](first-emission-leakage-calibration.md).

The [checker](finite_clock_reversal_bound_check.py) reconstructs the conditional density matrices, compares the optimal filters with general local contractions, and verifies the benchmark success-rate bounds. [Saved check output](results/finite-clock-reversal-bound.txt).
