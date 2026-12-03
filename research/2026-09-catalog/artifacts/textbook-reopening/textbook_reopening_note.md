# Reopening the textbook dynamics: an explicit two-outcome prototype

Working research note, 5 September 2026. Calvin Corbett directed the question: treat the textbook's foundational rules as revisable, rather than requiring all candidate explanations to fit them. The assistant performed the derivations, literature checks, and computations below. No human review or claim of research priority is implied.

**Main result:** a stipulated process reaches one of two absorbing outcomes in finite time and, at a specified parameter balance, reproduces the usual two-outcome frequencies for an uninterrupted measurement. A pause that removes the system–noise coupling while allowing the noise itself to evolve changes those frequencies by an exactly calculable amount. This is a mathematical prototype, not an established physical mechanism or a complete measurement theory.

## 1. What is being questioned

We are not imposing universal unitary evolution or a primitive projective-measurement update on the proposed reduction stage. Instead, we explicitly introduce an additional physical variable and an evolution law that leads to a definite endpoint.

The empirical targets are preparation-dependent measurement frequencies and definite, stable detector records. For this first test, the familiar calibrated two-outcome weight p labels the preparation. The usual probability p is a target to match under ordinary completed operation, not the rule used to draw an outcome in the simulation.

| Choice | Status in this prototype |
|---|---|
| A scalar p between zero and one describes the two branches' relative weights | Retained as a useful preparation and state coordinate; completeness is not assumed. |
| Every isolated system evolves unitarily | Replaced during the proposed reduction process. |
| A measurement instantly samples an outcome by the Born rule | Replaced by a continuous trajectory reaching an absorbing endpoint. |
| The quantum state exhausts the physical description | Replaced by the pair consisting of p and a real two-state noise variable. |
| Every candidate must forbid signaling under textbook composition rules | Not imposed as an automatic rejection criterion. A spatial theory would have to specify and test its causal predictions. |

This model covers a fixed two-outcome basis and one apparatus. It does not yet explain interference, general measurements, entangled joint experiments, or how all ordinary quantum predictions arise. Reopening the framework does not mean those experimental obligations disappear.

There is substantial prior work on modifying evolution to address measurement. [Mukherjee and van Wezel's work on spontaneous unitarity violation](https://arxiv.org/html/2405.01077v1) introduces physical noise beyond ordinary quantum environmental averaging and obtains Born statistics under a fluctuation–dissipation relation in a white-noise limit. It also identifies difficulties at finite noise correlation times. Our prototype is not their equation, nor a demonstrated completion of their programme.

## 2. A particularly simple physical law to examine

Postulate an autonomous classical variable S taking values +1 and −1. It flips sign at Poisson rate lambda, independently of p and the preparation. Initially its signs are equally likely. Its correlation is

\[
\mathbb E[S(t)S(0)]=e^{-2\lambda t}.
\]

While the detector's proposed amplification coupling is active, let

\[
\dot p=\kappa\left[p-\frac{1-S}{2}\right],\qquad 0<p<1.
\]

Thus the two possible velocities are

\[
v_+(p)=\kappa p,\qquad v_-(p)=-\kappa(1-p).
\]

**Absorption is part of the new law:** on first reaching p=0 or p=1, the state stays there for this measurement. These endpoints label the two definite records. No extra outcome draw occurs at the boundary.

Between noise flips, the solutions are elementary:

\[
p(t+u)=p(t)e^{\kappa u}\quad(S=+1),
\]

\[
p(t+u)=1-[1-p(t)]e^{\kappa u}\quad(S=-1),
\]

up to the first boundary. A continuously positive sign reaches the upper boundary after \(-\log p/\kappa\); a negative sign reaches the lower boundary after \(-\log(1-p)/\kappa\). The event simulation compares these times with the next independently sampled noise-flip time.

This is a piecewise deterministic stochastic process with absorbing boundaries. It uses existing mathematics. Its physical content is postulated: the noise is taken to be real, the gain law is chosen, and absorption is specified. None has been derived from detector microphysics or from dark matter.

## 3. Exact outcome probabilities and the rate balance

Absorption occurs almost surely for every positive pair of rates, with finite mean time. For an elementary uniform bound, set delta=log(3/2)/kappa and T=log(6)/kappa. If the current sign points toward the nearer boundary, no flips during T guarantee absorption. If it points toward the farther boundary, exactly one flip during the first delta and none afterward also guarantee absorption: before that flip the state remains within three quarters of the unit interval from the newly targeted boundary, unless it has already been absorbed. In either case the conditional probability of absorption within T is at least c=exp(-lambda T) min(1,lambda delta)>0. Iterating over blocks gives P(T_hit>nT)≤(1-c)^n and a finite mean bound T/c.

Write r=lambda/kappa. Let h_+(p) and h_-(p) be the probabilities of eventual absorption at the upper boundary, conditional on the current noise sign. Their backward equations in the interior are

\[
\kappa p h_+'+\lambda(h_--h_+)=0,
\]

\[
-\kappa(1-p)h_-'+\lambda(h_+-h_-)=0.
\]

For the difference D=h_+−h_-,

\[
D'=r\frac{1-2p}{p(1-p)}D,
\qquad D=C[p(1-p)]^r.
\]

Using h_-(0)=0 and h_+(1)=1 gives

\[
h_-(p)=I_p(r+1,r),\qquad h_+(p)=I_p(r,r+1),
\]

where I is the regularized incomplete beta function. Averaging over the two initially equiprobable signs yields

\[
\boxed{P(\text{upper}\mid p)=I_p(r,r)}.
\]

The beta-integral identity follows because the equally weighted densities with parameters (r+1,r) and (r,r+1) sum to the density with parameters (r,r).

At the balanced rate **lambda=kappa**, this reduces to

\[
h_+(p)=2p-p^2,\qquad h_-(p)=p^2,
\]

\[
\boxed{P(\text{upper}\mid p)=p.}
\]

This match is sensitive to the rate relation. For initial p=0.2, a ratio r=1/2 gives probability approximately 0.29517, r=1 gives 0.2, and r=2 gives 0.104. The fifty–fifty preparation alone would not expose this sensitivity because symmetry preserves its probability at one half for every r.

**We have engineered a law to match the Born target at one rate balance. This is not an independent derivation of the Born rule from established microscopic physics.** A successful physical theory would need to explain that balance or constrain departures from it using experiments.

### Finite-time completion, not just an asymptotic endpoint

At lambda=kappa, the conditional expected times to absorption, measured in units 1/kappa, are

\[
m_+(p)=1-p-p(2-p)\log p-(1-p)^2\log(1-p),
\]

\[
m_-(p)=p-p^2\log p-(1-p)(1+p)\log(1-p).
\]

Both are bounded and nonnegative in the interior. They vanish at their respective outgoing absorbing boundaries. Using dimensionless time kappa t, direct substitution into its backward generator gives Lm=-1. Applying the stopped Dynkin identity gives a finite upper bound on the mean first-passage time, hence absorption occurs almost surely. The same identity, followed to absorption, gives the displayed mean times in these dimensionless units.

With equally likely initial signs, the average is particularly simple:

\[
\boxed{\mathbb E[T_{\rm hit}]=\frac{-p\log p-(1-p)\log(1-p)+1/2}{\kappa}},\quad 0<p<1.
\]

It is at most (log 2+1/2)/kappa. A process started exactly at an absorbing endpoint has zero completion time; the interior mean need not approach zero there, since the unfavorable sign can require waiting for a flip.

The absorbing boundary makes finite-time completion possible. It is an explicit extra postulate with a discontinuity in the boundary velocity for an outward-pointing noise sign. It has not been justified by a smooth microscopic amplitude equation. That is a physical weakness to address, not a hidden assumption to omit.

## 4. The pause experiment

At the balanced rate, define

\[
q(p,S)=p+S p(1-p).
\]

The generator satisfies Lq=0, and q equals the final outcome at absorption. Thus q is a bounded martingale, and for a stationary independent initial sign,

\[
\mathbb E[q(p_t,S_t)]=p_0.
\]

The mean of p alone generally changes during reduction. The missing information resides in correlations with S.

Specify the following intervention completely:

1. Activate the proposed coupling for time t.
2. Turn that coupling off for a time w. Hold p fixed, while the autonomous noise keeps flipping at rate lambda. Assume no other evolution changes p during this interval.
3. Restore the same coupling and allow the process to reach an absorbing endpoint.

This is not a noise reset. Conditional on its pre-pause sign,

\[
\mathbb E[S_{t+w}\mid S_t]=e^{-2\lambda w}S_t.
\]

The resulting final upper-outcome probability is exactly

\[
\begin{aligned}
P_{\rm upper}(t,w)
&=\mathbb E[p_t+e^{-2\lambda w}S_t p_t(1-p_t)]\\
&=\boxed{p_0+(1-e^{-2\lambda w})(\mathbb E[p_t]-p_0)}.
\end{aligned}
\]

With no pause, the answer is p0. A pause much longer than the noise correlation time changes it to the intermediate mean of p. If both the coupling and noise are frozen, the uninterrupted probability is preserved. These are distinct physical interventions.

### A case with no numerical approximation in the prediction

Take lambda=kappa=1, p0=0.2, and t=0.2. All times here are dimensionless; the physical time unit is 1/kappa. This first stage is shorter than either possible uninterrupted boundary-hitting time, so no path has yet been absorbed. Since the noise remains marginally symmetric,

\[
\frac{d}{dt}\mathbb E[p_t]=\mathbb E[p_t]-\frac12,
\]

\[
\mathbb E[p_t]=\frac12+(p_0-\frac12)e^t=0.13357917255\ldots.
\]

| Pause w | Predicted final upper probability | Event simulation, 100,000 runs per pause |
|---:|---:|---:|
| 0 | 0.200000 | 0.20177 |
| 0.25 | 0.173865 | 0.17511 |
| 0.5 | 0.158014 | 0.16068 |
| 1 | 0.142568 | 0.14212 |
| 3 | 0.133744 | 0.13426 |

One point (w=0.5) sits ~2.3σ from the prediction; the remaining points are consistent with sampling errors. The simulations integrate to actual absorbing endpoints; they do not use the target probabilities to select outcomes.

For an ideal textbook measurement of the same observable, with no population-changing operation inserted, merely withholding the interaction for a while does not create this frequency shift. That comparison follows from the diagonal populations being preserved by the usual unread measurement of that observable. A laboratory test would have to control ordinary relaxation, detector drift, imperfect preparation, and changes introduced when switching the interaction.

The prototype does not establish that its coupling can physically be paused independently of its noise. It explicitly assumes this ability. A candidate physical implementation must justify it and assign a measurable timescale. It would be premature to claim an existing experiment excludes or confirms the formula without doing that work.

## 5. A smooth comparison and the role of memory

Before taking the absorbing prototype, we constructed a smooth interior family with 0<epsilon<1. Set d(p)=epsilon p(1-p) and define

\[
v_S(p)=\frac{2\lambda S d(p)}{1+S d'(p)}.
\]

For this family q=p+Sd(p) also satisfies Lq=0. The denominator is bounded away from zero. Its trajectories approach the endpoints almost surely, rather than hitting them in finite time. One way to see convergence is that the bounded martingale has expected quadratic variation bounded by a constant, so the time integral of d(p)^2 is finite. Bounded velocities make this integrand uniformly continuous along a path; hence d(p) tends to zero, and the martingale limit fixes one endpoint.

The same pause identity holds, with d(p) replacing p(1-p) in the intermediate correlation. Thus the memory effect is not an artifact of the absorbing boundary. The epsilon-to-one interior limit gives the velocities in section 2; imposing absorption at that limit is still an additional boundary prescription.

This family was checked separately in `check_memory_reduction.py`. At epsilon=0.6, lambda=1, p0=0.2, and first active time 1, its simulated intermediate mean is 0.17207 with standard error 0.00064. Its uninterrupted eventual probability remains 0.2. These numbers are for a different model and must not be mixed with the finite-time example's 0.13358 intermediate mean.

## 6. Relation to existing research and limits of novelty

[Mukherjee, Lenstra, Mertens and van Wezel (2025)](https://arxiv.org/html/2410.08844v2) already show that correct terminal statistics need not prevent intermediate ensemble changes in correlated-noise reduction models. Their analysis connects those changes to signaling under their stated bipartite measurement interface. We therefore do not claim to have discovered the general distinction between terminal Born frequencies and intermediate dynamics.

The specific absorbing law, its beta-distributed outcome formula, and the pause identity were derived here as a concrete exploration. The tools—backward generators, absorbing processes, beta integrals, and martingales—are standard. Targeted searches did not establish the priority of this combination, and absence of an exact search match is not proof of novelty.

[Văn, Maienshein and Snoke's work on quantum telegraph behavior](https://arxiv.org/html/2508.20837v1) is also relevant prior art. It studies telegraph-like output from a continuously pumped, decaying, measured two-level system. Our input noise is itself a two-state classical process, so similar vocabulary does not establish equation-level equivalence.

No-signaling was not used to reject the prototype. If one combines its changing branch-weight averages with an otherwise textbook bipartite readout, the known signaling issue arises. That is a consequence requiring a complete spatial theory and confrontation with evidence. We have not supplied such a theory, altered spacetime dynamics, or shown a usable faster-than-light device.

Other major gaps are the microscopic origin of the noise, the rate relation, energy exchange, basis selection by a real apparatus, many-outcome composition, and behavior under general interventions. The prototype offers one definite trajectory and record under declared replacement rules; it does not yet explain why nature should follow those rules.

## 7. Could dark matter supply the missing physical ingredient?

Calvin asked during this work whether a video reporting possible dark matter could be relevant. The video, person, candidate, and observation have not been identified. No assessment of that specific discovery claim is possible from the description alone.

A new field could be investigated as a source for additional dynamics, but identifying a dark-matter particle would not identify the noise S above or prove that it causes reduction. One would need a coupling law, the field's time correlations, its spatial behavior and energy budget, and predictions agreeing with both astronomical and laboratory evidence. An ordinary quantum interaction with an extra field can add entanglement; within universal unitary evolution that alone does not produce the absorbing single-outcome law postulated here.

The possible source connection is already in the literature. [Snoke and Maienshein (2023), Experimental Predictions for Norm-Conserving Spontaneous Collapse](https://doi.org/10.3390/e25111489), discuss dark matter as a speculative universal source of fluctuations in a proposed nonunitary collapse model. Exact wording verified in-text, Dec 2026 (their §5, "Possible Sources of Fluctuations and Experimental Implications", first possibility, "Universal fluctuations from a novel source"): "The first possibility we consider is that the fluctuations in ω_{R,n} are unrelated to the local environment of the state n, and come from some universal source, such as gravity noise, dark matter, or some other fundamental field. This noise source would presumably still act locally in spacetime but would not be directly related to the presence of regular matter or energy." That establishes prior discussion of the idea, not evidence for it or validation of their broader model. Separately, [Helfer (2018), Quantum measurement and fuzzy dark matter](https://arxiv.org/abs/1809.04946), argues that hypothetical ultralight dark matter would make certain idealized measurement-theory problems macroscopically significant. His thought experiment does not establish that dark matter drives collapse.

There is also an experimental connection: [the XENON Collaboration's 2026 paper](https://doi.org/10.1103/2jm3-4976) uses the XENONnT dark-matter detector to constrain spontaneous x-ray emission predicted by particular collapse models. It sets limits on Markovian CSL and Diósi–Penrose parameters. This is a test of collapse using a dark-matter instrument, not evidence that dark matter causes collapse. Its radiation bounds cannot be transferred directly to our scalar prototype, which has no specified coupling to charged matter or radiation spectrum.

The constructive next physical question is whether a proposed field produces an instability and a finite noise memory with the required relation between rates. The pause calculation tells us one consequence to look for if such a mechanism is identified. Labeling an unexplained mathematical noise variable “dark matter” would not supply that missing derivation.

## 8. Verification and files

`check_finite_reduction.py` uses exact between-event solutions and independent exponential waiting times. Fifteen preparation/rate combinations, each with 40,000 paths, test the beta-law prediction. Five balanced cases additionally check the exact mean completion time. The pause experiment uses 100,000 paths for each of five delays. Frozen-noise and biased-initial-noise controls produce their different predicted probabilities.

All declared checks passed. The outcome-generator residual is 1.11e-16, and the mean-time-generator residual is 8.88e-16. Monte Carlo comparisons use their sampling uncertainty rather than machine precision; the largest deviation among the displayed rate cases is about 2.94 standard errors. These are numerical checks of stipulated equations, not experimental measurements.

For the smooth comparison, all checks also passed, with an independent ODE comparison error of 3.82e-12. Its long but finite trajectories retain small tails, as its theory predicts.

Reproducible files:

- [check_finite_reduction.py](check_finite_reduction.py)
- [finite_reduction_checks.json](finite_reduction_checks.json)
- [check_memory_reduction.py](check_memory_reduction.py)
- [memory_reduction_checks.json](memory_reduction_checks.json)
- [textbook_reopening_plain.md](textbook_reopening_plain.md)
