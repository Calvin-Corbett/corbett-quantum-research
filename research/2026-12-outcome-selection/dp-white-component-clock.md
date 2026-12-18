# How much of a measured noise spectrum can supply a sharp path clock?

18 December 2026 · [Finite-band event law](dp-finite-band-event-law.md) · [Late-control record bound](dp-late-control-record-bound.md) · [Protected-reference erasure](gravity-record-erasure-test.md)

In a held two-path detector, the largest independent sharp-event rate compatible with the entire Gaussian phase process is the flat floor of its noise spectrum, provided the clock rate scales with squared path contrast. A colored component can dominate loss in a static hold while allowing a much smaller independent clock. An optimal late reversal gives a separate bound on any earlier persistent record, including a clock that is allowed to use memory. For a soft Lorentzian spectrum, this reversal has an exact finite-shape solution.

## An independent clock needs noise over the whole controlled band

Let \(y(t)\) be the prescribed real amplitude of the relative path coupling. It can be changed in sign or magnitude without mixing the two branches except for known swaps whose labels are tracked. Use a stationary Gaussian phase model with even bounded nonnegative spectrum \(g(\omega)\), in units such that

\[
Y(\omega)=\int y(t)e^{i\omega t}dt,\qquad
D[y]=\frac1{2\pi}\int_{-\infty}^{\infty}
g(\omega)|Y(\omega)|^2d\omega.
\]

The unread coherence is \(e^{-D[y]}\). A constant \(g=\gamma\) gives \(D[y]=\gamma\int y^2dt\). This is the ordinary filter-function relation. The calculation treats a finite pair of held paths in the channel calibrated by \(g\), without specifying a gravity field realization. [Szańkowski and Cywiński, exact Gaussian filter calibration](https://arxiv.org/abs/1708.05535) · [Adler, Bassi and Ferialdi, finite frequency cutoffs](https://arxiv.org/abs/1909.11301).

Postulate a state-independent Poisson clock with hazard \(\kappa y(t)^2\). At its first event it performs the rank-one branch projection and writes the chosen path into a physical classical mark. The conditional hazards for the two labels are \(\kappa y(t)^2p_\pm\), with the held Born weights \(p_\pm\). The probability of an event by the end of the protocol is \(q=1-\exp[-\kappa\int y^2dt]\). If the integrated hazard eventually diverges, the final labels occur in the initial Born proportions. This is an explicit outcome law. The assumed scaling with squared contrast and the stable mark are extra inputs.

For a balanced path pair entangled with an isolated reference, the model's projective event trials have Bell fidelity at most \(1/2\), even if the label is revealed. Thus matching the unread Gaussian return \((1+e^{-D[y]})/2\) requires

\[
\kappa\int y^2dt\le D[y]
\quad\text{for every permitted }y .
\tag{1}
\]

If all real smooth compactly supported control histories are permitted, this gives the sharp bound

\[
\kappa_{\max}=\operatorname*{ess\,inf}_\omega g(\omega).
\tag{2}
\]

For necessity, use a long smooth cosine envelope centered at a frequency where the spectrum is below a proposed \(\kappa\). Its normalized Fourier power concentrates on that frequency and its negative. At a Lebesgue point the weighted rate converges to the spectrum there. Such points approach the essential infimum. For sufficiency split \(g\) into a constant \(\kappa\) and the nonnegative residual \(g-\kappa\). Realize the former as the stated objective jumps, and the residual as independent Gaussian phases. The exact dark/survival part and the averaged phase loss reproduce \(D[y]\) for every control history in this class. This proves compatibility, not that the white component physically produces jumps. It could also be reversible random phases. An experimentally restricted control family bounds \(\kappa\) by its actual weighted averages in (1), without requiring extrapolation to unmeasured frequencies.

For example \(g(\omega)=\gamma_w+\gamma_c\Omega^2/(\Omega^2+\omega^2)\) has static level \(\gamma_w+\gamma_c\) and independent-clock ceiling \(\gamma_w\). If \(\gamma_w=0\), its smooth high-frequency tail goes to zero and forbids a positive rate in (2) even though it has no hard cutoff. This leaves open history-dependent selection laws, which require a different test.

## Optimize the late reversal for a soft spectrum

Take the same Lorentzian colored component with \(\gamma_w>0\). Rename the time-domain continuation \(v(t)\) to distinguish it from the spectral density. The common prefix is \(y=1\) for \(0<t<t_0\). Choose the continuation only at \(t_0\), independently of the preparation and earlier records. The white part of \(D\) is \(\gamma_w\int y^2dt\). The colored part is the positive quadratic form with kernel \(\gamma_c(\Omega/2)e^{-\Omega|t-s|}\). Minimize this over square-integrable real continuations \(v(\tau)\), \(\tau=t-t_0>0\). Let

\[
b=1-e^{-\Omega t_0},\qquad r=\sqrt{1+\gamma_c/\gamma_w}.
\]

If \(p(t)\) is \(y\) convolved with \((\Omega/2)e^{-\Omega|t|}\), stationarity of the strictly convex objective gives \(\gamma_w v+\gamma_c p=0\) on the continuation interval. The convolution solves \((-d^2/dt^2+\Omega^2)p=\Omega^2y\). The decaying continuation must therefore be exponential with rate \(r\Omega\). At \(t_0\), the past contributes \(b/2\) to \(p\), and the integral of the late exponential supplies the remaining part. Substitution gives the unique optimum

\[
v_*(\tau)=-(r-1)b\,e^{-r\Omega\tau}.
\tag{3}
\]

This needs an initial late contrast of magnitude \((r-1)b\). When that is at most one, the optimal continuation uses no greater path-coupling strength than the prefix. Strict convexity guarantees this solution is the global minimum over the stated class. The prefix and final exponents are

\[
D_{\rm prefix}=\gamma_w t_0+\gamma_c(t_0-b/\Omega),\qquad
D_* = D_{\rm prefix}
-\frac{\gamma_c b^2}{2\Omega}\frac{r-1}{r+1}.
\tag{4}
\]

The last term is the past–future noise correlation recovered by the optimal continuation. For finite duration truncate (3) at \(\tau=T\). The increase in \(D\) above \(D_*\) is a positive quadratic form in the removed tail. It is at most \((\gamma_w+\gamma_c)\int_T^\infty v_*^2d\tau\), since the spectral density never exceeds \(\gamma_w+\gamma_c\).

A positive colored contribution survives the limit \(\gamma_w\downarrow0\) with no bound on the late strength:

\[
D_*\longrightarrow\gamma_c\left[t_0-\frac{b+b^2/2}{\Omega}\right]
=\frac{\gamma_c\Omega^2t_0^3}{3}+O(t_0^4).
\tag{5}
\]

The limiting minimum is an infimum. The continuation becomes a short large pulse. In the classical Ornstein–Uhlenbeck interpretation, the future carries information about the field value at \(t_0\), but does not determine all fluctuations accumulated earlier. Conditioning on that value subtracts the \(b^2/(2\Omega)\) term, giving the same residual. In contrast, [ideal compact-band noise](dp-late-control-record-bound.md) allows arbitrarily strong smooth late controls to approximate the negative of the entire earlier phase in the controlled band. A soft spectrum can have zero independent-clock rate and a positive irrecoverable exponent when the future alone is used for cancellation.

## What an actual early mark could be

The [late-control bound](dp-late-control-record-bound.md) now gives \(q(t_0)\le1-e^{-D_*}\) for a causal history-dependent law that reproduces the full echo and leaves a stable exact early record. This step needs neither Poisson statistics nor an assumption about how the future hazard responds to the control. It only uses a protected reference, all trials and permanence of exact events.

There is an ideal coherent apparatus that can reach the bound at one fixed \(t_0\) under an additional access assumption. Realize the Gaussian overlap as that of two opposing coherent displacements in the field's modes. Let the late accessible control subspace be the closure of all displacements produced by supported late drives, with inner product defined by \(g\). The prefix's projection orthogonal to that subspace has squared displacement difference giving the exponent \(D_*\). If that orthogonal mode has already escaped by \(t_0\) and can be measured then, its two pointer states have overlap \(e^{-D_*}\). Optimal balanced unambiguous discrimination can write a conclusive \(+\) or \(-\) mark with probability \(1-e^{-D_*}\) on each prepared path. This creates a conditional single path when the receiver reports a label. On a superposition the conclusive labels have the Born proportions. The output would be a physical measurement of an emitted mode. The spectrum and the mathematical decomposition alone do not specify that an equivalent mode is available at \(t_0\) in gravity, or that it is always measured. [Eldar, unambiguous discrimination](https://arxiv.org/abs/quant-ph/0206093).

For \(\gamma_c=\Omega=1\), \(\gamma_w=0.01\), and \(\Omega t_0=0.1\), the optimized late amplitude is \(-0.8612\) at its start and then decays. The static fit alone allows an early exact-event fraction of \(0.5820\%\). The optimal reversal lowers that to \(0.2127\%\), while the independently compatible white clock itself gives \(0.1000\%\). Truncating the optimized waveform at eight late decay times changes the exponent by less than \(4.2\times10^{-10}\) in the checked example. The [checker](dp_white_component_clock_check.py) evaluates the covariance integral directly and checks the high-frequency controls and the limit of a vanishing white floor. [Numerical output](results/dp-white-component-clock.txt).

Use separately injected white and Lorentzian phase noise to calibrate these controls and check the actual frequency response. On the same prepared paths, count every trial and compare the static return with the late reference return. A broadband irreversible white part and an unread broadband phase process have identical reduced channels here. Distinguishing them also requires an independently accessible field phase or mark and the [same-record reversal](dp-flash-delayed-eraser.md). No such gravitational field or mark is identified by the spectral ceiling. The detector and its reversal remain prospective.
