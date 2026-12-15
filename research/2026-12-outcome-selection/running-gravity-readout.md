# Can a detector keep the best gravity readout at every instant?

14 December 2026 · [Finite-interval readout](finite-interval-gravity-readout.md) · [Protected-reference erasure](gravity-record-erasure-test.md) · [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11)

Optimal single-deadline quadratures of an outgoing coherent field have the same means and symmetrized covariances as a classical Brownian readout of the source. They do not commute. A detector that writes the optimal early quadrature into a classical register loses some of the information it could have obtained later. In an explicit two-stage Gaussian receiver, the loss remains after optimizing the late quadrature and keeping all early and late data. This tests a proposed selection mechanism in which an undisturbed running gravity record crosses a confidence threshold and irreversibly chooses a path.

## A classical first-click model with the right single-deadline data

Use the same one-profile chiral vacuum current as in the [finite-interval calculation](finite-interval-gravity-readout.md). The two source paths have constant difference news \(A\) over the windows under comparison, \(0<s<T\). The relative news can return to zero later. Set the common mean to zero. Branch-conditioned current quadratures \(J(g)\) with smearing \(g\) have mean \(\pm(A/2)\int g(t)dt\) and vacuum fluctuations
\[
\operatorname{Cov}_{\rm sym}[J(g),J(h)]=\frac{\hbar}{4}\langle g,|D|h\rangle,\qquad
[J(g),J(h)]=\frac{i\hbar}{2}\int g(t)h'(t)dt .
\]
Here \(|D|\) acts by multiplication by \(|k|\) in frequency space. These conventions follow by taking the real and imaginary parts of the vacuum positive-frequency two-point function. They use flux-normalized news. No classical near-field force channel is included.

With support in \(0<t<u\), the best real quadrature for this displacement uses \(g_u(t)=\sqrt{t(u-t)}\) on the interval and zero outside. The fractional Laplacian identity \(|D|g_u=1\) holds on this interval. The identity and Cauchy–Schwarz in the vacuum covariance norm maximize the squared difference in means divided by four times the variance. These quadratures can be approached by smooth smearings. Set \(X_u=J(g_u)\), \(m_u=\int g_u=\pi u^2/8\), and \(I_u=A^2m_u/\hbar\). \(I_u\) agrees with the negative log squared fidelity of the window states. The error of the midpoint quadrature test at equal priors is \(\Phi(-\sqrt{I_u})\), with \(\Phi\) the standard normal cumulative distribution. [Dyda, fractional Laplacian of power functions](https://arxiv.org/abs/1103.3387) · [Gaussian fidelity](https://arxiv.org/abs/1507.01941).

For \(s<T\), the symmetrized cross covariance is \(\hbar m_s/4\) because \(|D|g_T=1\) on the early support. Therefore the classical process
\[
x_u=\pm (A/2)m_u+\sqrt{\hbar/4}\,B_{m_u}
\]
with standard Brownian motion \(B\) matches all of the Gaussian symmetrized covariance and drift data. If the sign is fixed but hidden and the starting weights are equal, the running log odds are \(4Ax_u/\hbar\). An irreversible latch added to this classical model could declare the sign at first hitting log odds \(\pm L\). Its posterior wrong-label probability at the hit is \(1/(1+e^L)\). For news held open until the first threshold crossing, the click time in the variable \(m\) has mean \(\hbar L\tanh(L/2)/(2A^2)\), from the absorbing drift-diffusion equation. This is a threshold classifier with a prescribed latent sign. A finite \(L\) does not project the conditional source state exactly. Treating that crossing as an objective branch projection is an additional rule, and the calculation assumes the running classical record exists.

## Why the optimal quadratures cannot be a single passive record

For the actual quantum field put \(c_{sT}=\int g_s g_T'\). Then
\[
[X_s,X_T]=i\hbar c_{sT}/2,\qquad
c_{sT}=\frac12\int_0^s(T-2t)\sqrt{\frac{s-t}{T-t}}dt>0 .
\tag{1}
\]
For positivity integrate by parts using \(t(T-t)\) as the primitive of \(T-2t\). The weight \(\sqrt{(s-t)/(T-t)}\) decreases strictly, and the boundary term vanishes. Thus every pair of distinct finite deadlines has incompatible exact optimal quadratures. A classical record whose marginals read both sharp quadrature observables would be a joint measurement of their spectral projections, which requires those projections to commute. This is an obstruction to identifying the Brownian construction with the physically measured optimal field quadratures in a single run. It does not exclude measuring a different set of commuting field observables or fitting a Brownian model to these two input distributions alone. [Holevo, structure of Gaussian observables](https://arxiv.org/abs/2007.02340).

## A sharp bound for the two-stage Gaussian receiver

First couple the early quadrature \(X_s\) to an independent Gaussian meter with canonical coordinates \(Q,P\) and \([Q,P]=i\) via \(U=\exp(-iX_sP)\). At time \(s\), read and keep the meter coordinate \(M_s=X_s+Q\). After this classical readout, allow any late real field quadrature and Gaussian processing of all the retained classical data. The remaining quantum meter is unavailable. Let \(b=4\operatorname{Var}(Q)/\hbar\).

For the original optimal late quadrature \(X_T\), the early interaction adds \(-(\hbar/2)c_{sT}P\). It exactly cancels the commutator between the two classical record outputs. The product of their added noise variances is at least \((\hbar c_{sT}/4)^2\). An undisturbed ideal late read is incompatible with a finite-noise early read of that same calibrated observable.

The bound can also include readout optimization. For a real late smearing \(g\), write \((g,h)_D=\langle g,|D|h\rangle\) and \(\ell(g)=\int g_s g'\). A linear combination of a late reading and \(M_s\) is equivalent to replacing its field smearing by \(g\) and leaving a tunable multiple of \(Q\) in the added noise. Indeed \(\ell(g_s)=0\), so this redefinition does not change the meter kick \(-\hbar\ell(g)P/2\). Optimizing over that multiple leaves at least \(\hbar^2\ell(g)^2/[16\operatorname{Var}(Q)]\) of added variance by the meter uncertainty relation. A pure squeezed Gaussian meter with suitable processing attains that noise. The two branch distributions are multivariate normal with equal covariance, so their optimal likelihood statistic is linear in the complete Gaussian data. This argument also bounds multiple jointly read late quadratures with extra independent meter noise, since a linear combination of their field observables is another real smearing.

In the norm \((\, ,\, )_D\) on functions supported in the late window, let \(w\) represent the bounded form \(\ell\), so \(\ell(g)=(w,g)_D\) and \(d=(w,w)_D\). It is bounded because on the full line the Hilbert transform is an isometry in this norm and \(|\ell(g)|^2\le m_s (g,g)_D\), giving \(d\le m_s\). Also \((w,g_T)_D=c_{sT}\). The optimization is now the inverse of \(I+|w\rangle\langle w|/b\) in this Hilbert space. Substituting the rank-one inverse gives the early and best late discrimination parameters
\[
I_{\rm early}=\frac{A^2}{\hbar}\frac{m_s^2}{m_s+b},\qquad
I_{\rm late}^{\rm best}=\frac{A^2}{\hbar}
\left(m_T-\frac{c_{sT}^2}{b+d}\right).
\tag{2}
\]
The best late smearing is proportional to \(g_T-c_{sT}w/(b+d)\). A squeezed meter and this quadrature attain (2) in the idealized receiver. In particular, even without evaluating \(d\),
\[
\boxed{\quad
\frac{I_T-I_{\rm late}^{\rm best}}{I_T}
\ \ge\
\frac{c_{sT}^2}{m_s m_T}\frac{I_{\rm early}}{I_s}.
\quad}\tag{3}
\]

At \(s=T/2\), \(c_{sT}/\sqrt{m_sm_T}=0.39149\). If the early measurement obtains half the ideal early discrimination exponent, the late exponent loses at least \(7.66\%\). This compares the late optimum with the late measurement performed on fresh trials without the early meter. Evaluating \(d\) gives a loss of about \(8.8\%\) for the ideal receiver. For that calculation, the prior [finite-interval sine series](finite-interval-gravity-readout.md) for the inverse covariance applies to the late-window profile \(-g_s'\). Its weak edge singularity is handled by \(t=s(1-\cos\psi)/2\), since then \(g_s'(t)\,dt=(s/2)\cos\psi\,d\psi\). This is a bound for the specified Gaussian receiver and calibrated displacement encoding.

## Separate ordinary readout disturbance from irreversible selection

Interleave a late-only read with a weak early read followed by the optimized late read, holding the branch-prepared current waveforms fixed. The signal in (3) is expected in ordinary unitary theory with a measured meter. Calibrate the probe variance and late phase response with branch-prepared trials and include the early readout even on trials below threshold. A cold-line experiment can approximate the smeared current interaction with a coherent meter, subject to its mode bandwidth and vacuum calibration. The finite-window calculation uses the chiral current, and replacement by a carrier-envelope model needs a separate covariance check. [Eichler et al., measured itinerant microwave quadratures](https://arxiv.org/abs/1101.2136).

For the [protected-reference test](gravity-record-erasure-test.md), run the same early coupling coherently, keeping the meter quantum and no classical copy of \(Q\). The inverse coupling now erases the early write. A complementary meter read of \(P\) also leaves a branch-independent probability and tells which unitary phase to undo. With full control, the coherent version recovers the input reference entanglement. By contrast, a real sharp projection in fraction \(q\) of trials reduces the ideal recovered Bell fidelity to \(1-q/2\). If a classical \(Q\) value is retained in a separate run, it alone reduces maximal recovered coherence to \(\exp(-I_{\rm early}/2)\) for this Gaussian record. This follows by integrating \(\sqrt{p_+(M_s)p_-(M_s)}\) over the retained outcome, and is attained in the pure fully controlled model by conditional alignment of the two branch states. The comparison should therefore control both the monitor backaction and any unreversed field or meter records independently. Ordinary backaction or incomplete erasure cannot establish a new selection law.

The [numerical checker](running_gravity_readout_check.py) tests six deadline ratios, 24 direct covariance solves and four absorbing first-passage means. These are calculations for an ideal current and an explicit quantum meter. The protected-reference gravitational test is prospective.
