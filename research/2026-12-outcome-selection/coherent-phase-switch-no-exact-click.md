# Can coherent storage of the whole light pulse recover an exact path outcome?

15 December 2026 · [Time-tagged phase-switch model](switching-phase-count-error.md) · [Held-phase detector](phase-memory-first-exact-click.md) · [Protected-reference return test](noise-routing-threshold-echo.md)

Storing the outgoing light coherently does not rescue an error-free path report in the specified telegraph-phase model. The complete outgoing field has the same quantum support for both paths at every positive finite time. A receiver can still make a high-confidence report. A simple coherent temporal filter gives a calculable error on those reports, even with an ideal detector. This is an obstruction to a selection law that relies on an accessible error-free optical mark.

## Give the receiver all temporal modes

Use the same symmetric random telegraph process \(b(t)=\pm1\) with finite positive switching rate \(\kappa\) and both starting bits possible. Work in the coherent pulse description on \(0<t<T\), with finite mean photon number. A nonzero signal envelope \(a(t)\) belongs to \(L^2(0,T)\). The two fixed source paths are \(j=\pm1\), and the signal coherent amplitude on a phase history is
\[
v_{j,b}(t)=j\,a(t)\,[c+i u b(t)],\qquad
c=\cos\delta,\quad u=\sin\delta,\quad 0<\delta<\pi/2.
\]
The phase noise is applied to the field after the path write. It leaves the instantaneous intensity \(|a(t)|^2\) unchanged. Give the receiver the entire outgoing field over the interval and an independently prepared, path-independent coherent reference. It may keep amplitudes across different times and photon numbers and make any joint optical measurement. The telegraph trajectory and its purification are unavailable. The proof works at fixed common optical phase and hence also if that phase is averaged, even when the supplied reference shares it.

Every step function taking the values \(\pm1\) on finitely many intervals belongs to the waveform support of the Markov phase histories. The switch times have positive density in every sufficiently small open neighborhood of the target change times. This is why strictly positive switching matters even at arbitrarily small \(\kappa T\). If a positive effect has zero probability on one branch, its square root annihilates every such coherent signal vector in that branch, by continuity of coherent vectors in the amplitude norm. We next identify the closed linear span of these vectors. [Cited support criterion for exact discrimination](https://arxiv.org/abs/quant-ph/0303071).

## Common support without measuring any photon timestamps

Let \(\operatorname{Exp}(v)=\bigoplus_{N\ge0}v^{\otimes N}/\sqrt{N!}\) be an unnormalized exponential vector. If \(v_k\) converges weakly to \(v\) in the one-particle space and its norms are bounded, then \(\operatorname{Exp}(v_k)\) converges weakly to \(\operatorname{Exp}(v)\). Test first against finite sums of simple tensors and then approximate general test vectors using the uniform bound \(\|\operatorname{Exp}(v_k)\|=\exp(\|v_k\|^2/2)\). The norm of \(v_{j,b}\) is fixed across histories, so the passage from normalized to unnormalized coherent vectors causes no branch-dependent scaling. [Exponential vectors in bosonic Fock space](https://arxiv.org/abs/1408.5686).

For any bounded real step function \(m(t)\) with \(|m|\le1\), construct rapidly alternating step paths \(b_k(t)\) that spend fractions \((1+m)/2\) and \((1-m)/2\) at \(+1\) and \(-1\) in finer subintervals. Their weak limit against integrable test functions is \(m(t)\). In particular \(v_{j,b_k}\) converges weakly in \(L^2\) to \(j a(c+i u m)\). The closed annihilator of the report effect is weakly closed. It must contain the exponential vectors at all these relaxed amplitudes. The construction uses limits of field vectors to bound exact discrimination and does not replace the physical Markov process by an averaged path.

Suppose \(\psi\) is orthogonal to the resulting span. For a finite collection of real bounded step functions \(m_\ell\), consider
\[
F(z_1,\ldots,z_d)=
\left\langle\psi,\operatorname{Exp}\!\left(j a c+i j a u\sum_{\ell}z_\ell m_\ell\right)\right\rangle .
\]
It is entire in the finitely many complex variables and vanishes on an open real cube around zero by the preceding construction. Successively applying the one-variable identity theorem shows it vanishes identically. The complex span of \(a m_\ell\) is dense in \(L^2\) on the support of \(a\), since any one-particle vector \(h\) orthogonal to every step test has \(\overline{h(t)}a(t)=0\) almost everywhere. Varying the finite family therefore gives every exponential vector of the active signal modes in the closure. Their totality implies the closed branch span is the entire Fock space on those modes, with unused modes in vacuum.

An independent reference tensor factor cannot give the branches different support. For a shared but unobserved common phase, condition first on that phase, apply the result, and then use positivity to average. Thus for either choice of source sign a proposed zero-error marked effect must vanish on the support of the other sign as well. This excludes a first exact report at any finite deadline for these field states, including a receiver that delays operational time tagging. It does not exclude exact reports from additional phase information. A passive finite-band optical filter downstream of this model cannot restore exactness, since its adjoint pulls any conclusive effect back to an effect on the original field. A modulator that imposes a hard minimum dwell time changes the *preparation* support and needs a separate analysis.

## A coherent mode filter with a calibrated false-report rate

For a concrete receiver use a flat pulse and equal mean signal and reference occupations \(\lambda_0/2\) before phase noise. Coherently collect the flat temporal mode of the signal together with the reference. Keep the orthogonal temporal modes out of the declaration circuit and calibrate their power separately. On a trajectory with occupation average \(m=T^{-1}\int_0^T b(t)dt\), the collected signal has relative amplitude \(j z\), where
\[
z=c+i u m,\qquad
\lambda(m)=\tfrac{\lambda_0}{2}\left(1+|z|^2\right).
\]
The mode filter has rejected \(\lambda_0 u^2(1-m^2)/2\) mean photons into orthogonal signal modes. The total incoming power remains unchanged.

Use the [optimal held-phase two-photon effects](phase-memory-first-exact-click.md) on this two-mode output. Declare a label only in its total-two-photon sector. The effect for a positive report is determined by the polynomial \(P(z)=z^2+2c z+1\). For a real negative input, the wrong-mark amplitude satisfies \(P(-z)=u^2(1-m^2)\). The wrong and correct probabilities for a definite path, unconditioned on photon number, are
\[
w(m)=\frac{\lambda_0^2}{32}e^{-\lambda(m)}u^4(1-m^2)^2,\qquad
r(m)=\frac{\lambda_0^2}{32}e^{-\lambda(m)}|P(z)|^2.
\tag{1}
\]
The same values apply to the two path signs. These follow by taking the reciprocal-vector effects on the unnormalized two-photon component of the collected coherent states. At \(m=\pm1\) the wrong effect vanishes and the good probability is \(e^{-\lambda_0}\lambda_0^2 c^2/2\).

The number of switches \(K\) is Poisson of mean \(k_0=\kappa T\). Conditional on \(K=1\), the switch time is uniform and \(m\) is uniform on \([-1,1]\). For \(K\ge1\) and a positive starting bit, \((1+m)/2\) has a beta distribution with parameters \(\lceil(K+1)/2\rceil,\lfloor(K+1)/2\rfloor\). The switching intervals are the spacings of uniform order statistics, and the positive occupation is the sum of alternating spacings. The functions in (1) are even in \(m\), so the starting sign does not alter their averages. These beta averages and Poisson weights give the whole false-report law. In the small-\(k_0\), small-\(\lambda_0\) limit the conditional error among reports is
\[
\epsilon=\frac{k_0 u^4}{30c^2}+O(k_0^2+k_0\lambda_0).
\tag{2}
\]
The leading coefficient uses \(\tfrac12\int_{-1}^1(1-m^2)^2dm=8/15\). This is a prediction of the specified coherent filter and two-photon receiver. An error-free optical trigger cannot be recovered by substituting another measurement of the same output.

At \(\delta=\pi/4,\ \lambda_0=1,\ \kappa T=0.1\), this filter reports on \(9.2163\%\) of trials, with \(0.1964\%\) wrong among those reports. The held-phase receiver reports on \(9.1970\%\) with no wrong label in the ideal model. Thus a nearly unchanged click frequency can conceal an ordinary wrong-report mechanism. For an initial path weight \(p\), the positive label frequency among declared trials is \(p(1-\epsilon)+(1-p)\epsilon\). A physically exact selection on a separate branch would need a new rule to produce Born frequencies and could disagree with a detector label.

## Separate the report from an irreversible event

In a [protected-reference test](noise-routing-threshold-echo.md), retain the complete field, including the orthogonal temporal modes, and keep the phase generator and detector writes coherent before reversing them. Calibrate the phase switch process and rejected optical power on separate trials using the same signal preparation. Ordinary coherent evolution predicts unit direct return-weighted coherence in the ideal reversal. A model that projects the true path whenever this filter reports, even if its public label is wrong, adds a different source-update rule. With the no-event map retaining just the still-unreported apparatus subspace, it predicts \((1-Q)^2\), where \(Q=\mathbb E[r(m)+w(m)]\) is the symmetric declaration fraction. The example gives \(0.82417\). This candidate retains the forward photon statistics on each fixed path. Its exact source projection and the absence of unintended record leakage must be tested independently. The optical analysis does not supply an additional microscopic outcome process, and a gravitational implementation remains prospective. [DiMario and Becerra, optical phase tracking experiment](https://arxiv.org/abs/2007.02796).

The [checker](coherent_phase_switch_no_exact_click_check.py) tests weak pulse convergence and the two-photon effect formulas, and verifies the occupation-time averages and echo calculation.
