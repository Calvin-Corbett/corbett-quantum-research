# Can a gravitational horizon choose one detector outcome?

**Result.** A horizon can carry progressively better information about a mass superposition held open. In the coherent radiation model, that information cannot supply a zero-error outcome on any nonzero fraction of trials by a finite horizon cut. The two statements are compatible. For a held-open mass history and a closed control with the same difference energy and power profile, the calculation below separates how well the horizon can actually distinguish the two branches from how much relative entropy it accumulates. It also gives an error prediction for a specified quadrature receiver.

## 1. A horizon can acquire information without making a definite record

[Calvin's question about gravity as a measurement](https://github.com/Calvin-Corbett/corbett-quantum-research/blob/06e382385059ecff9c633b7d45173dc65c11660a/research/2026-12-gravity-ideas/CALVIN_IDEAS.md#i80--if-gravity-is-everywhere-every-quantum-thing-is-being-measured) has a concrete case in weak-field theory. In flat spacetime, a uniformly accelerated laboratory has a Rindler horizon. Two prescribed mass histories that separate and stay stationary relative to that lab can settle to different horizon shears. The growing low-frequency part of their linearized gravitational radiation can suppress the laboratory's interference. The linear model treats the field quantum mechanically and each branch's conserved source history as prescribed. [Danielson, Satishchandran and Wald, Killing horizons](https://doi.org/10.1103/PhysRevD.108.025007).

Grant a reader all gauge-invariant radiative news before the affine cut \(V=V_c\) on the complete null plane used to model the horizon. Including the part before the physical Rindler future horizon can only help the reader. Grant arbitrary measurements of this past algebra, including an adaptive record and branch-independent ancillas. The two branches induce coherent shifts of the same affine vacuum covariance. Write \(f(V)\) for their difference news in flux units, so \(\int |f(V)|^2\,dV\) is the positive affine energy of that waveform difference. Use one real transverse polarization profile normalized to unit flux norm. Additional orthogonal profiles enter by summing the quadratic expressions below. Access to a global zero-frequency memory operator or to the source mass is a separate physical coupling.

For a finite cut and a pulse beginning at a finite affine time, the two branch states both assign positive probability to every nonzero positive effect of the past algebra. On the ordinary radiation algebra one can see this by smoothly completing the two waveforms after the cut to finite-norm coherent displacements that give the original local statistics. Conjugation by a displacement multiplies each Weyl generator by a phase, so it preserves the past algebra. The vacuum is separating for that algebra. If \(\Pr(M\mid j)=0\) for an effect \(M\) on branch \(j\), the displaced square root of \(M\) annihilates the vacuum and must be zero. Danielson and Satishchandran also establish the separating property for their infrared extension of the horizon-cut algebra. Their extension grants some Weyl elements with memory but excludes the global memory operator itself, and conjugation by a coherent shift still acts on the Weyl generators by phases. [Horizons and Soft Quantum Information, sections III and IV.2](https://arxiv.org/html/2512.20754v2).

Thus every finite-cut record announcing a label with positive probability on one branch has positive probability on the other. The conclusion applies to a random stopping time too. An error-free declaration at a finite time with nonzero probability would have nonzero probability before some finite deadline. This is a stronger constraint on zero-error labels than a nonzero upper bound from fidelity. It concerns a record read from the field. A proposed law that makes one path actual without that record has to supply a different stochastic rule and an observation capable of testing it.

## 2. A quantitative receiver for approximate labels

Set \(x=V_c-V>0\), \(u=\log(x/\ell)\) for an arbitrary reference length \(\ell\), and \(h(u)=x f(V_c-x)\). The Jacobian makes \(h\) the news in the logarithmic coordinate. The affine vacuum on the past half-line has thermal covariance for translations in \(u\), with dimensionless positive modular frequency \(k\) and occupation \(n(k)=1/(e^{2\pi k}-1)\). The displacement in these modes has squared norm density \(|\widehat h(k)|^2/(\pi\hbar k)\) in the affine flux convention. This follows from the null symplectic form and the positive-frequency convention \(\widehat h(k)=\int e^{iku}h(u)du\). The temperature factor and normalization can also be obtained by expanding in modes on the two sides of the cut. [Danielson et al., equations (18)–(22)](https://arxiv.org/html/2501.04773v2).

Let \(F\) denote squared Uhlmann fidelity of the two restricted states. In this ordinary radiative mode model,
\[
I=-\log F
=\frac{1}{\pi\hbar}\int_0^\infty
\frac{\tanh(\pi k)}{k}|\widehat h(k)|^2\,dk .
\tag{1}
\]
One way to establish (1) is to optimize the coherent completion on the other side of the cut. For a fixed displacement \(\alpha\) in a mode on the past side, the optimum has squared affine norm \(|\alpha|^2\tanh(\pi k)\). The best such pair of coherent purifications therefore has squared overlap \(e^{-I}\), giving a lower bound on \(F\). A measurement of the linear quadrature along the covariance-inverse displacement has squared classical fidelity \(e^{-I}\), giving the reverse bound by data processing. In a finite set of modes, write the shift as a real mean vector \(d\), with covariance \(C\), and measure the quadrature with weights \(C^{-1}d\). The difference between the two means, divided by twice the standard deviation, is \(\sqrt{d^\mathsf{T}C^{-1}d}/2=\sqrt I\). Smooth band and time smearing give the corresponding supremum whenever the integral in (1) converges. The quadrature is a smeared real field observable. A controlled laboratory mode can approximate it.

For equal prior probabilities, the midpoint threshold then has error \(P_{\rm quad}=\Phi(-\sqrt I)\), with \(\Phi\) the standard normal cumulative distribution. The best possible error over all readers of these radiative modes obeys
\[
\frac{1-\sqrt{1-e^{-I}}}{2}
\ \le\ P_{\rm error}^{\rm best}\ \le\ \Phi(-\sqrt I).
\tag{2}
\]
The error in (2) is for a reader returning a label on every trial. For a symmetric reader that labels a fraction \(Y\) of the trials, with conditional error \(\varepsilon\), the classical root fidelity of the three reports is \(1-Y+2Y\sqrt{\varepsilon(1-\varepsilon)}\). It is at least \(e^{-I/2}\). The resulting necessary bound is
\[
Y\bigl(1-2\sqrt{\varepsilon(1-\varepsilon)}\bigr)\le 1-e^{-I/2}.
\]
Section 1 supplies the stronger conclusion \(Y=0\) at \(\varepsilon=0\) for finite cuts. [Fidelity and trace-distance inequalities](https://arxiv.org/abs/quant-ph/9712042).

To evaluate (1) in affine time, the cosine transform of \(\tanh(\pi k)/k\), in its Abel-regularized sense, is \(\log\coth(|u-u'|/4)\). Indeed its derivative for positive \(|u-u'|\) is \(-1/[2\sinh(|u-u'|/2)]\), from the Fourier transform of \(\mathrm{sech}^2(\pi k)\). The transform vanishes at large separation. Changing back to \(V,W\) gives the integrable logarithmic kernel
\[
I=\frac{1}{\pi\hbar}\int^{V_c}\!\!dV\int^{V_c}\!\!dW\,
f(V)f(W)\,
\log\frac{\bigl(\sqrt{V_c-V}+\sqrt{V_c-W}\bigr)^2}{|V-W|}.
\tag{3}
\]
There is no sharp low-frequency cutoff. The thermal denominator at small \(k\) makes (1) finite even for a finite pulse whose integral is nonzero.

## 3. Match the power and change whether the record accumulates

Take a difference waveform that is \(A/\Delta\) over an affine interval of duration \(\Delta\) and vanishes elsewhere before the cut. It leaves an accumulated shear difference \(A\). As a control, change the sign in the second half of the same interval, bringing the difference back to zero. These are prescribed radiative profiles. The rectangular shapes can be approached by smooth pulses. A pair with exactly matched instantaneous power can be smoothed with a common zero at the sign reversal. A future reset placed after the largest cut under study does not affect the predictions at those cuts.

Write \(s=(V_c-V_{\rm end})/\Delta\) and \(\eta=A^2/(\pi\hbar)\). Both schedules have the same difference energy \(A^2/\Delta\) and the same relative entropy for every cut after the pulse:
\[
D=\frac{2\pi}{\hbar}\int_{-\infty}^{V_c}(V_c-V)f(V)^2\,dV
=2\pi^2\eta(s+1/2).
\tag{4}
\]
This is the published horizon modular energy expression for coherent states. It is a comparison of the two branch states under each schedule. [Horizon relative entropy, equation (105)](https://arxiv.org/html/2512.20754v2#S4.SS5).

For the held-open pulse, (3) gives \(I/\eta=\log(4s)+3/2+O(s^{-1})\) as \(s\to\infty\). In dimensionless affine units the kernel has a nearly constant term \(\log(4s)\) and the term \(-\log|v-w|\) on a unit square. The latter integrates to \(3/2\). For the closed pulse the constant term cancels because the two halves have opposite integrated news. The same logarithmic integration with opposing signs gives \(I/\eta=\log 2+O(s^{-2})\). The order \(s^{-1}\) contribution cancels as well because it is a sum of terms depending on one integration variable at a time. Since \(V_c\) grows exponentially with laboratory time for the uniformly accelerated lab, the held-open \(I\) ultimately grows linearly in that time, consistent with the published soft-radiation behavior.

| Cut delay \(s\) | Equal relative entropy \(D\) | Held-open quadrature error | Closed quadrature error |
|---:|---:|---:|---:|
| 0 | 1.974 | 26.35% | 36.04% |
| 10 | 41.45 | 15.30% | 35.48% |
| 10,000 | 39,480 | 5.99% | 35.48% |

These values use an illustrative \(\eta=0.2\), with no assumed laboratory graviton sensitivity. At the final cut the closed control still has at least \(32.01\%\) error under *any* radiative readout that returns a label on every trial, from (2). At a target of 1% conditional error the closed control can label at most 8.36% of trials. The same large entropy budget applies to both examples, while it is the memory-bearing signal that keeps lowering the achievable single-trial error. The two schedules also have zero error-free yield at every finite cut.

## 4. Test the record and the outcome separately

The electromagnetic version can use a propagating current pulse in a cold transmission line as a chiral field analog. Calibrate its vacuum covariance in the accessible time window, send either sign schedule with interleaved branch preparations, and fit the covariance-weighted quadrature using the archived waveform and a common noise calibration. Sort trials by the cut at which the reader had to report. Preserve rejected trials when measuring the fraction of reports and the wrong-label rate. To compare with the half-line calculation, enlarge the pre-pulse observation window and check convergence. Ordinary laboratory counts can certify an error bound, with uncertainty set by the number of trials and readout noise. A direct gravitational test would need a calibrated difference waveform and sensitivity to the horizon modes. The calculation supplies no claim of present-day sensitivity to those modes.

For an outcome-law test, keep a protected reference entangled with the two source paths and interleave the reader calibration with a joint recovery measurement. A record already made certain by the horizon requires an outcome-specific mark available at the same cut. A smooth, gradually improving signal can account for the predicted interference loss, while a finite-cut record with a reproducible excess of correct declarations at a given wrong-label rate would test the field model and its readout assumptions. The protected reference experiment tests for early destruction of recoverable coherence independently of the reported labels. The calculation concerns a physical channel that carries path information, and leaves open which additional process, if any, produces one actual detector event.

### Reproduction

Run python horizon_record_check.py with NumPy and SciPy. The checker compares the affine-time logarithmic integral with independent modular-frequency integration on 16 cases and tests both large-cut limits. It uses exact logarithmic contributions from the diagonal singularity and an explicit frequency-tail estimate. The entries are predictions for prescribed waveforms.
