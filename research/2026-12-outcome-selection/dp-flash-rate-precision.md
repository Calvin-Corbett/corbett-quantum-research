# How precisely can a fast gravity flash locate a mass?

17 December 2026 · [Flash spectrum constraint](dp-flash-spectral-limit.md) · [Continuous pointer refinement](gravity-pointer-refinement.md) · [Protected-reference erasure](gravity-record-erasure-test.md)

The smooth Diósi–Penrose (DP) channel sets an exact tradeoff between how often a position flash can occur and how precisely it locates the mass. A non-Gaussian profile can give a root-mean-square (RMS) error of \(0.944\sigma\) per coordinate at the fastest Gaussian profile's rate, where that Gaussian gives \(1.225\sigma\). But using \(99\%\) of the maximal possible rate requires a minimum error of \(5.16\sigma\) per coordinate on average. This holds within the same one-body translation-covariant model, even allowing arbitrary flash shapes. It constrains a concrete candidate process without assuming a particular shape for its position marks.

## State the event and what is being optimized

Use the [three-dimensional spectral constraint](dp-flash-spectral-limit.md) for a Gaussian mass of width \(\sigma\) held in alternative positions. Its total DP kick rate is \(C=Gm^2/(\hbar\sqrt\pi\,\sigma)\). Postulate a state-independent Poisson clock at rate \(\kappa=\alpha C\), with \(0<\alpha<1\). At a clock event, a real position mark \(\mathbf y\) is drawn from the norm-square law of \(f(\mathbf y-\hat{\mathbf x})\), and that operator updates the state. Translating the mass translates the mark law. The mark's calibrated error is \(|f(\mathbf y-\mathbf x)|^2\), with \(\int |f|^2=1\). This is a physical event only if the clock and its mark are postulated. Exposing or copying the mark requires a coupling to a real record. [Vacchini, translation-covariant dephasing](https://arxiv.org/abs/0903.0749) · [Piccione and Bassi, Poissonian mass localization](https://doi.org/10.1088/1361-6382/ae1540).

For the dimensionless momentum \(\mathbf t=\sigma\mathbf k\), define

\[
A(\mathbf t)=\sqrt\alpha\,\sigma^{-3/2}\hat f(\mathbf t/\sigma),
\qquad
|A(\mathbf t)|^2\le \frac{e^{-|\mathbf t|^2}}{2\pi^{3/2}|\mathbf t|^2},
\qquad
\int |A|^2\,d^3t=\alpha .
\tag{1}
\]

Here the Fourier transform is unitary, and the bound ensures that the rest of the DP spectrum can be implemented by independent phase kicks. After subtracting a constant mark bias, the total position variance \(V\) in squared length units satisfies \(V/\sigma^2=\int|\nabla A|^2d^3t/\alpha\). Translating the error law to zero mean is a Fourier phase shift and preserves (1). We minimize total variance, or equivalently mean variance across the three Cartesian directions. An anisotropic mark could spend its precision on one axis at the expense of the others.

The minimization can be made radial without increasing the variance. At radius \(r=|\mathbf t|\), let \(b(r)=(\int_{S^2}|A(r\mathbf n)|^2d\Omega)^{1/2}\). Replacing \(A\) by the real radial amplitude \(b(r)/\sqrt{4\pi}\) preserves the norm and the pointwise spectral constraint, drops the angular energy, and satisfies \(|b'|^2\le\int_{S^2}|\partial_r A|^2d\Omega\). With \(u(r)=rb(r)\), the radial objective is \(E=\int_0^\infty |u'|^2dr\) and \(V/\sigma^2=E/\alpha\). This follows from integrating the radial derivative term by parts. For a finite-energy \(u\), the radial boundary condition is \(u(0)=0\). For example, on \([\epsilon,\infty)\) the integration identity subtracts the nonnegative boundary term \(u(\epsilon)^2/\epsilon\) from the radial derivative energy. A nonzero trace at zero would make this term unbounded. At infinity the spectral constraint makes the term vanish. Thus we seek

\[
0\le u(r)\le w(r)=\sqrt{\frac{2}{\sqrt\pi}}\,e^{-r^2/2},
\qquad
\int_0^\infty u^2dr=\alpha,\qquad
u(0)=0 .
\tag{2}
\]

The upper bound has unit squared norm. At \(\alpha=1\) the only possible radial magnitude is \(w\), which fails the origin boundary condition and gives infinite variance. The speed–precision limit comes from enforcing this condition near zero momentum. The earlier compact-support obstruction concerns the high-momentum tail and still applies.

## Find the optimal flash for every rate

For a matching radius \(R>0\), let \(z\in(\pi/2,\pi)\) solve \(z\cot z=-R^2\), set \(k=z/R\), and define

\[
u_R(r)=
\begin{cases}
w(R)\,\sin(kr)/\sin z, & 0\le r\le R,\\
w(r), & r>R .
\end{cases}
\tag{3}
\]

The matching equation makes the value and first derivative continuous. Inside the interval the logarithmic derivative of \(u_R/w\) is \(k\cot(kr)+r\). It is positive up to \(kr=\pi/2\). Beyond that point it is concave and reaches zero at \(R\), so it stays positive until the boundary. Hence \(u_R\le w\). The mass \(\alpha_R=\int u_R^2dr\) is continuous, decreases from 1 to 0 as \(R\) runs from 0 to infinity, and selects a unique \(R\) for every \(\alpha\). To see the monotonicity, differentiating \(k\cot(kR)+R=0\) gives \(k'(R)<0\). The two partial derivatives are both negative at a solution, using \(k^2+R^2\ge 2z>1\). At fixed \(r<R\), the derivative of \(\log u_R(r)\) with respect to \(R\) is \(k'(R)[r\cot(kr)-R\cot(kR)]<0\), since \(x\cot x\) decreases on \((0,\pi)\). As \(R\to\infty\), the inside amplitude is bounded by a polynomial in \(R\) times \(e^{-R^2/2}\), so its squared norm goes to zero as well.

To verify global optimality, set \(U_R=-u_R''/u_R\). It equals \(k^2\) inside and \(1-r^2<k^2\) outside. Integration by parts gives the following exact difference for any finite-energy \(u\) with the same norm:

\[
E[u]-E[u_R]
=\int_0^\infty u_R^2\left|\left(u/u_R\right)'\right|^2\,dr
+\int_0^\infty (U_R-k^2)(u^2-u_R^2)\,dr .
\tag{4}
\]

The boundary term at zero vanishes because \(u^2(r)/r\to0\) for \(u\in H^1\) with zero trace. The Gaussian envelope gives decay at infinity. The second integral is zero inside, and nonnegative outside because \(u_R=w\) there. This proves the minimum over radial amplitudes, and the radial reduction proves the bound for the original three-dimensional problem. Equality in the radial minimization requires \(u/u_R\) constant. The inverse Fourier transform of \(u_R(r)/(\sqrt{4\pi}\,r)\), normalized and rescaled by (1), is a valid real flash amplitude. Unused spectral weight gives the residual phase kicks.

Near the maximal rate put \(w_0=w(0)\). Then \(z\to\pi/2\), \(1-\alpha_R\sim w_0^2R/2\), and \(E[u_R]\sim w_0^2\pi^2/(8R)\). Consequently the sharp limiting law is

\[
\lim_{\alpha\uparrow 1}(1-\alpha)\frac{V_{\min}(\alpha)}{\sigma^2}
=\frac{\pi}{4}.
\tag{5}
\]

For the isotropic optimum the coordinate RMS error is \(\sqrt{V_{\min}/3}\). Increasing the rate fraction from \(0.90\) to \(0.99\) raises the minimum coordinate RMS from \(1.742\sigma\) to \(5.158\sigma\). At \(0.999\) it is \(16.193\sigma\). RMS is sensitive to rare remote marks and is a separate observable from the usual error in classifying two well separated paths. [Independent integrations and comparisons](results/dp-flash-rate-precision.txt).

## Read out the event and compare it with reversible dephasing

The probability of a first mark by hold time \(H\) is \(1-e^{-\alpha C H}\). Conditioned on that mark, the update weights each held branch by its mark likelihood. Every finite sequence of marks from (3) leaves competing held paths possible almost surely. The Gaussian high-momentum bound makes \(f\) analytic and its zero set has measure zero. For finitely many distinct held positions, their translated mark laws are distinct. A nonzero, integrable position density cannot be periodic under a nonzero translation. The mark sequences can therefore distinguish the prepared branches asymptotically by their empirical distributions, with unconditional label frequencies given by the input Born weights. In this candidate a mark is a definite event in a single trial, while precise path choice takes accumulated evidence.

On separate prepared-position trials, calibrate \(\alpha C\) from first-mark wait times and the centered mark variance from their positions. Estimate \(C\) independently from the DP visibility curve over a range of separations, with the many other sources of decoherence controlled. A variance below the curve at that calibrated \(\alpha\) would contradict the independently marked DP model. A protected-reference reversal is a separate check on whether those fluctuations genuinely update the source. For a balanced path separation \(d\), the frozen-source flash rate contributing to the unread coherence is

\[
\Gamma_{\rm flash}(d)=C\int_0^\infty u_R^2(r)
\left[1-\frac{\sin(rd/\sigma)}{rd/\sigma}\right]dr .
\tag{6}
\]

With the ordinary phase kicks corrected and the flash record itself ignored, the Bell return at \(H\) is \((1+e^{-H\Gamma_{\rm flash}(d)})/2\). The phase-only realization of the full DP channel returns fidelity 1 if that phase record is fully corrected. At \(\alpha=0.90\), \(CH=1\) and \(d=4\sigma\), the predicted returns in that protocol are \(0.7862\) and \(1\) respectively. Both have unread return \(0.7859\). Equation (6) describes this particular correction protocol, without optimizing a separate operation on the flash marks. Independent injected phase noise, receiver-off data and matched opening and closing ramps are needed to test that phase correction and calibrate ordinary coherence loss.

The numerical checks integrate (3), verify the matching and the signs in (4), and compute both reference returns. These are predictions for the Gaussian-smoothed, one-body DP channel. For a closed experimental detector, recoil and the actual apparatus densities must enter the comparison. A gravitational record carrying the marks or phase tags in this construction remains hypothetical, and the proposed experiment has not been run.
