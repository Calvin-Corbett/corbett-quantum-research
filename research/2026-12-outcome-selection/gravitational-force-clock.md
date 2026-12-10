# Can a force probe tell when a mass outcome becomes definite?

**Result.** If the gravitational force tracks the outcome probabilities in the local record, two separated probes reconstruct how much that record knows by the earlier probe time. A four-probe statistic distinguishes a single sharp switch from a gradual change in those probabilities. A protected-reference echo supplies an independent consistency condition for a candidate that assigns the force to a physical choice. The test needs a calibrated force transducer and does not require collecting the hypothetical collapse field.

## What the force is assumed to read

Consider a mass held in two stationary alternatives with a balanced initial superposition. Calibrate the mean of the two endpoint forces and their half-difference \(F_*>0\) with definite preparations. Subtract the mean and divide by \(F_*\). Use retarded source time and restrict to a plateau response, or calibrate the transient separately. Let \(\eta=\pm1\) be the final label. In the candidate tested here the normalized force is
\[
X_t=\mathbb E[\eta\mid{\cal F}_t],
\]
where \({\cal F}_t\) contains just the physical records whose influence has reached the probe. This is the force from the local probability weights in a two-profile approximation. It is motivated by local semiclassical gravity, which sources the field from the locally conditioned state. The model studied here omits collapse-shell transients during the measurement windows and assumes the probes are weak enough to leave the clock law fixed. [Fedida and Kent](https://arxiv.org/abs/2611.24227) [Gravitational force correlations in cat-state tests](https://arxiv.org/abs/1504.03103) [Comparison with collapse models](https://arxiv.org/abs/1609.01711)

The posterior mean \(X_t\) is a bounded martingale with \(X_0=0\). In particular, setting \(q(t)=\mathbb E X_t^2\) gives
\[
\mathbb E[X_s X_t]=q(s),\qquad 0\le s\le t,
\]
and \(q\) is nondecreasing. With an unbiased sharp clock, the field is zero until an actual choice at \(\tau\) and \(\eta\) afterward. Then \(q(t)=\Pr(\tau\le t)\). In a gradual information process, \(q(t)\) instead measures mean-square knowledge of the label. A clock with different survival probabilities for the two labels can also provide information through its silence, so its force before the first click need not stay at the initial mean. The martingale formula includes that conditional update.

## Read the earlier probability with two probe windows

Give two force probes independently calibrated normalized time weights \(w_I,w_J\) with nonoverlapping supports and \(I\) entirely earlier than \(J\) in retarded source time. For signed force readings \(X_I=\int w_I(s)X_sds\) and \(X_J=\int w_J(t)X_tdt\),
\[
\mathbb E[X_I X_J]=\int_I w_I(s)q(s)\,ds.
\]
The result is independent of the placement of the later window as long as it remains later. Independent zero-mean readout noise drops out of the cross moment. If there is an additive correlated background independent of the routing, reversing the sign of the calibrated force response in one arm and taking half the difference cancels that background contribution. Any change in the force law caused by the routing must be calibrated separately.

For a Ramsey probe initialized along \(+X\), a force phase \(\theta X_I\) gives mean \(Y_I=\sin(\theta X_I)\) when read along \(Y\). With pointlike windows and a sharp unbiased switch, the force is in \(\{-1,0,1\}\), so
\[
\frac{\langle Y_IY_J\rangle}{\sin\theta_I\sin\theta_J}=q(t_I)
\]
holds at finite sensitivity, provided both sine factors are nonzero. For a general posterior process, weak calibrated phases recover the linear cross moment. For \(0<\theta\le\pi/2\) the replacement of \(X\) by \(\sin(\theta X)/\sin\theta\) has uniform absolute error at most \(\theta/\sin\theta-1\) on \([-1,1]\). The error in a normalized cross moment is at most the sum of the two probe errors.

For a finite early window \([a,b]\) and a later window beyond it, a sharp step during the early window fills a fraction of its response. The expectation normalized by the two sine factors then lies between \(q(a)\) and \(q(b)\). For a later window long enough after the early one to contain the settled response, a known smooth rise in the force simply changes the early fill function. An uncalibrated radiation or shell impulse can break the step model. Repeating the measurements with shifted and shortened windows tests the timing and the role of that impulse.

## Four probes test whether the force really switches all at once

Two-time data alone cannot distinguish a one-step choice from gradual conditioning. For example a zero-mean Gaussian process with covariance \(q(\min(s,t))\), obtained by running Brownian motion with parameter \(q(t)\), matches all the balanced sharp clock's force covariances. At four ordered times \(t_1<t_2<t_3<t_4\), the sharp clock has
\[
\mathbb E[X_1X_2X_3X_4]=q(t_1),
\]
while the covariance-matched Gaussian gives \(q(t_1)[2q(t_2)+q(t_3)]\) by Wick pairing. The Gaussian is a comparison noise process and need not be a bounded posterior.

A more direct comparison uses four short probes of the same output at one time. Conditional on the force, their sensor outputs are independent. For a common phase angle \(\theta\in(0,\pi/2]\) define \(W=\sin(\theta X_t)/\sin\theta\). The normalized two-probe and four-probe correlations give \(\mathbb E W^2\) and \(\mathbb E W^4\) exactly. Their difference
\[
{\cal G}_\theta(t)=\mathbb E[W^2(1-W^2)]
\]
is positive precisely when the force has nonzero probability of being partially informative, \(0<|X_t|<1\). At an ideal instantaneous readout that probability is at least \(4{\cal G}_\theta(t)\). It vanishes for an unbiased sharp switch. This uses no small-\(\theta\) approximation. The statistic can also be nonzero if the *only* event is sharp but its waiting law gives information through survival. It tests whether the force itself stays at the original mean until an exact choice. At a fixed time the even moments of \(W\) decrease to \(\Pr(|X_t|=1)\) as their order tends to infinity. Finite noisy moments give upper bounds on that exact fraction.

For a common finite window \([a,b]\), a sharp unbiased switch that lands inside the window can also give an intermediate probe reading. If the retarded force has already settled on the scale of that window, its contribution is bounded by
\[
0\le {\cal G}_\theta([a,b])\le \tfrac14\,[q(b)-q(a)] .
\]
Only runs switching within the window contribute and \(W^2(1-W^2)\le1/4\). The same bound extends to a known finite rise if the interval on the right is enlarged to include onsets that could yield intermediate responses. Window scans are needed to distinguish a gradual force from pulse averaging.

As a dimensionless example, take \(q_i=(0.10,0.15,0.25,0.40)\) and four point probes at angle \(\pi/4\). The raw four-\(Y\) expectation for a single switch is \(0.025000\). The matched Gaussian gives \(0.0142285\), computed by summing \(\mathbb E[e^{i\sum_i s_i\theta X_i}]\prod_i s_i/16\) over the 16 choices \(s_i=\pm1\). This is a finite-response comparison at the same force covariance. It does not set the available gravitational phase angle in a real detector.

## Check that the force tracks a physical choice

Keep a reference entangled with the source alternatives, and use independent probe and echo runs with the same interaction schedule. An instrument that preserves the two source labels and actually obtains the posterior \(p_\pm=(1\pm X_t)/2\) through a classical record can preserve conditional cross amplitude no greater than \(2\sqrt{p_+p_-}\). This is Cauchy–Schwarz applied to the two conditional branch vectors. Averaging over all trials, including those without a completed record, and allowing optimal correction using the record, the recovered coherence \(V=2F_{\rm Bell}-1\) then obeys
\[
V\le\mathbb E\sqrt{1-X_t^2}\le\sqrt{1-q(t)}.
\]
For a sharp switch with unchanged weights before the event, the first bound becomes \(V\le1-q(t)\). In that case the calibrated force covariance predicts a minimum irreversible loss of reference coherence. These bounds assume that the force tracks the probabilities in a real classical record compatible with the source instrument. A deterministic nonlinear mean-field readout that reveals a state without such an instrument is a different hypothesis.

A coherent controlled force provides a useful comparison in the stationary-source limit. Let the two force probes acquire rotations controlled by the source operator \(Z_S\), leaving the alternatives in place. If the probes are measured separately their normalized joint force signal has \(q=1\), because tracing out the source gives the mixture of the two endpoint responses. If the same probe interactions are coherently undone instead, the protected reference can return with \(V=1\). No classical selection with a resolved force in every run has those two properties. Use identical interactions before choosing whether to read the probes or to undo their coupling. This excludes a change in early source preparation and distinguishes a recoverable force correlation from a final choice.

Ordinary gravity measurements calibrate the scale of possible probes. Westphal et al. used roughly \(90\,\mathrm{mg}\), millimetre-radius gold spheres and obtained their precision by periodic modulation and about 350 hours of integration. With the same order of source mass at \(2.4\,\mathrm{mm}\) center separation and the alternative source far away, the illustrative half-contrast acceleration is \(5.34\times10^{-10}\,\mathrm{m\,s^{-2}}\). Over \(1\,\mu\mathrm{s}\) a cesium-scale probe with \(100\,\mu\mathrm m\) arm separation would acquire only \(1.12\times10^{-10}\) radians of half-contrast phase. The classical measurement calibrates only the force scale. A coherent source of that mass and the probe sensitivity in that time window remain unverified. [Westphal et al.](https://arxiv.org/abs/2009.09546)

The [reproduction](gravitational_force_clock_check.py) verifies 100 step and timing-window cases, 84 conditioned force processes and 64 finite-angle Gaussian and quantum-force cases. The proposed comparison has not been run on a coherent gravitational source.
