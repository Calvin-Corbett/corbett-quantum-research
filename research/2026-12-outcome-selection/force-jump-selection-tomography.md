# Which force jumps can actually select the source outcome?

**Result.** Branch-conditioned force statistics and joint interference measurements can reconstruct the visible jump instrument. This identifies which force marks actually rule out one source alternative and sharply bounds any additional sharp selections hidden inside the same report. Even this joint experiment leaves an ambiguity: full-rank phase kicks and hidden sharp projections can lead to exactly the same measured instrument.

## 1. Calibrate force marks and coherence together

The [matched-force experiment](matched-impulse-record-test.md) detects finite-rate jumps in a force record. A jump can still occur with positive likelihood under both source alternatives. To test whether it selects one, hold a two-branch source in a regime where jumps preserve the branch populations and the unconditional process is time-homogeneous Markovian. Let \(z\ne0\) denote the observed force impulse of one event, in calibrated units. Fix a measure dominating its mark laws and denote the corresponding densities by \(a(z)\) and \(b(z)\) on the two pinned source preparations. The physical jump can have unresolved substates. The most general population-preserving jump map at a mark is an entrywise multiplier on the source density matrix:
\[
 M(z)=
 \begin{pmatrix} a(z)&c(z)\\c(z)^*&b(z)\end{pmatrix}\succeq0,\qquad
 |c(z)|\le\sqrt{a(z)b(z)}.
\tag{1}
\]
This follows by writing a diagonal Kraus operator for each unresolved substate, so \(M\) is their Gram matrix. Conversely, any positive \(M\) has a Gram factorization and hence defines such a marked jump map. Here the entries are rates. Neither complete positivity nor a preferred Gram factorization determines which hidden substate physically occurred.

Let \(Q_t=\sum_{j:t_j\le t}z_j\) be the accumulated impulse. In each pinned preparation, measure the characteristic function \(\chi_j(k,t)=\operatorname E_j e^{ikQ_t}\). Under a compound Poisson calibration their derivatives at zero time are
\[
 \partial_t\chi_+(k,0)=\int(e^{ikz}-1)a(z)dz,\qquad
 \partial_t\chi_-(k,0)=\int(e^{ikz}-1)b(z)dz .
\tag{2}
\]
Now prepare the source coherently with a protected reference. Measure the source–reference off-diagonal, normalized to its value at preparation, jointly with the Fourier weight \(e^{ikQ_t}\), and call the complex result \(C(k,t)\). This can be implemented by resolving the force signal and recording both phase quadratures, or by using a coherent force counter for the two Fourier quadratures together with source–reference tomography. The counted map must act as the calibrated marked instrument on the source. Full counting statistics and Ramsey characteristic-function measurements are established techniques. Here the Fourier weighting is also applied to the off-diagonal matrix element of the source, not just to the probability of the mark. [Lebedev, Lesovik and Blatter on Ramsey counting statistics](https://arxiv.org/abs/1603.03896). [Landi et al. on the link between continuous measurements and tilted generators](https://arxiv.org/abs/2303.04270).

Writing \(\lambda_a=\int a,\ \lambda_b=\int b\), its derivative has the form
\[
 \partial_t C(k,0)=-\tfrac12(\lambda_a+\lambda_b)-\gamma_0+i\omega_0
                    +\int e^{ikz}c(z)dz.
\tag{3}
\]
The constant includes the no-event update and any extra dephasing or phase shift independent of the resolved marks. To derive (3), retain the zero-jump and one-jump terms in a time bin. Higher jump counts are \(O(dt^2)\). Over longer time in this stationary diagonal model the same coefficient is the logarithmic generator of \(C\). Taking the \(k=0\) difference removes the constant. The Fourier transform then determines \(c\) on nonzero marks, with any zero-force event absorbed into the offset. Equations (2)–(3) give a complete-positivity check at each measured mark. A calibrated deterministic force offset or extra noise in the force meter can be deconvolved only if independently measured. Exact support identification requires the idealized resolved laws. Finite records give uncertainty intervals for rare marks and do not establish exact zero likelihood in an unobserved channel.

If the entire record is retained and only conditional phases are corrected, the greatest possible visibility from the scalar jump coherences is
\[
 V(t)=\exp\!\left[-t\left(\tfrac12(\lambda_a+\lambda_b)+\gamma_0
                                     -\int |c(z)|dz\right)\right].
\tag{4}
\]
Each record contributes a product of off-diagonal factors. Their phases can be aligned, and the compound Poisson expansion sums their absolute values with the same no-event factor. The part obtained by replacing \(|c|\) with \(\sqrt{ab}\) is forced by the amount of information in the reported marks. The remaining loss is compatible with a hidden selection or with additional phase information that a refinement of the report kept.

## 2. When a force mark is an exact source declaration

Under a pinned branch the reported marks form a finite-rate Poisson process. A finite waiting time has strictly positive probability density or survival under both hypotheses if the respective total rates are finite. A finite record of marks in the common support likewise has positive likelihood on both branches. A reported jump can therefore declare an exact label only if it is exclusive. For example, on a set with \(a>0\) and \(b=0\), (1) forces \(c=0\) and the source conditional state is supported on the first branch.

For source weights \(p_+,p_-\), let \(\lambda_+^{\rm exc}=\int_{b=0}a\) and \(\lambda_-^{\rm exc}=\int_{a=0}b\). The probability of a visible exact declaration by deadline \(T\) is
\[
 P_{\rm visible}(T)=p_+(1-e^{-\lambda_+^{\rm exc}T})
                  +p_-(1-e^{-\lambda_-^{\rm exc}T}).
\tag{5}
\]
This is the thinning law in each calibration branch. It describes what the mark itself can establish. An unobserved refinement can select earlier and leave a reported mark whose likelihood remains positive under both branches. [Dark counts and loss of an exclusive mark](phase-click-stopping.md).

## 3. Bound additional sharp projections from the reconstructed instrument

At a fixed mark let \(s_+,s_-\) be the subrates of hidden Kraus events proportional to the two branch projectors. They do not contribute to the off-diagonal. Subtract them from (1). A feasible refinement therefore satisfies
\[
 0\le s_+\le a,\quad 0\le s_-\le b,\quad
                 (a-s_+)(b-s_-)\ge |c|^2.
\tag{6}
\]
These conditions are sufficient as well: use the two sharp Kraus operators at those rates and factor the positive residual matrix. This gives the exact set of rates in a stationary Markov refinement of the visible instrument. It constrains projections assigned to the observed jumps. A separate source-only clock with zero outgoing force needs its own calibration.

With equally likely initial branches, the maximum instantaneous hidden selection rate is \((a+b-x-y)/2\), where, for \(p=|c|>0\),
\[
 x=\min\{a,\max\{p,p^2/b\}\},\qquad y=p^2/x.
\tag{7}
\]
For \(p=0\) take \(x=y=0\). The optimization minimizes \(x+y\) over \(xy\ge p^2,\ x\le a,\ y\le b\). A minimizer uses equality, and \(x+p^2/x\) has its minimum at \(x=p\) if that is in the interval \([p^2/b,a]\), or at the nearest endpoint. The bound is attained by the residual Gram factor and explicit branch projections. The exact feasible set (6) also gives the cumulative deadline range in homogeneous refinements: for chosen subrates, their branchwise integrals enter the same survival expression as in (5).

On a shared mark with \(a,b>0\) no hidden zeroing event is forced by the instrument. A refinement with two invertible diagonal Kraus operators can use the same moduli \(\sqrt{a/2},\sqrt{b/2}\) and two relative phases with mean phasor \(c/\sqrt{ab}\). For example take conjugate offsets about the phase of \(c\) with cosine \(|c|/\sqrt{ab}\). Every hidden mark then leaves both source amplitudes nonzero when both were initially present. This construction applies to all the common marks, while exclusive marks still have the effect identified in section 2.

## 4. A force click with two distinct physical histories

For a single shared force mark at unit rate in both branches, take \(c=0.8\). One implementation uses an identity mark at rate \(0.8\) and two branch projectors at rate \(0.2\) per allowed branch. Another uses equal-rate diagonal unitary phase marks with opposite phase offsets \(\pm\arccos(0.8)\) between the branch amplitudes. The visible force mark and conditional source map are identical, including with interventions on the source, because the instrument at each reported event is identical. In the second implementation no hidden event permanently selects the source. In the first the probability of a hidden sharp selection by \(T=1\) is \(1-e^{-0.2}=18.1269\%\). This is also the maximum for that deadline at equal priors by (6) and convexity of \(e^{-sT}\); the total two-branch subrate is at most \(0.4\), and splitting it equally minimizes the mean survival. The measured record and its coherence therefore constrain the proposed selection mechanism sharply. Choosing one of these two interpretations requires access to a further physical output or dynamics beyond the common marked instrument.

Run [the numerical check](force_jump_selection_check.py) with Python, NumPy, and SciPy. It verifies 796 cases for Fourier reconstruction, positive jump decompositions, the exact subrate bound, and distinct hidden outcomes.
