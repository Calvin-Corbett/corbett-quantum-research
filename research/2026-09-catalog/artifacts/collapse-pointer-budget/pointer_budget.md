# From an assumed collapse disturbance to a detector outcome

Date: 2026-09-05. Status: conditional mathematical benchmark, not experimental evidence. No novelty established. This continues Calvin's measurement-problem project; it does not establish a physical source of collapse noise.

## Plain-language result

A proposed collapse mechanism has to do more than shake an object or blur interference. It must drive the competing outcomes toward one dominant outcome before the detector finishes recording. We can calculate that requirement without first proving the mechanism exists.

The relevant quantity is the difference between the two possible arrangements of matter, accumulated over time. A heavy casing whose arrangement is identical in both possibilities contributes nothing to this difference. A growing signal cannot be credited with its final strength from the beginning.

For an explicitly specified two-outcome model, we calculated a deadline criterion: at least 99% of runs must have one branch carrying at least 99% of the state weight. A toy detector that just meets this criterion with immediate amplification meets it in only 68.48% of runs when the branch mass-density difference instead grows linearly over the same interval to the same final value. This is a conditional calculation, not a measured detector failure.

## Literature checked before the calculation

- [Carlesso, 2023, equations 1–2](https://arxiv.org/html/2303.05284v2): the normalized stochastic collapse equation and Gaussian mass-density correlation kernel used here. Amplification and microscopic suppression are established CSL features.
- [Bajoni, Nicrosini, Rimini and Rodini, 2021](https://arxiv.org/html/2112.14580v1): studies stochastic detector collapse, threshold convergence, and finite apparatus reaction time. This directly overlaps our direction; detector buildup is not a new research idea.
- [Adler, Bassi and Ferialdi, arXiv v2, 2020](https://arxiv.org/html/1909.11301v2): relates collapse effectiveness to measurement duration and colored-noise cutoff. Our white-noise threshold calculation neither reanalyzes nor revises their colored-noise bounds.

The contribution of this checkpoint is a reproducible benchmark for this project's conditional branch, with its approximations and deadline criterion explicit. It is not a claim to have solved previously undone physics.

## Assumptions

1. The calibrated disturbance is provisionally taken to be real; this remains unverified.
2. Separately, adopt the usual mass-proportional, Gaussian, white-noise CSL trajectory law. Extra heating alone does not imply this law.
3. The joint system–detector state has two orthogonal, narrow branches with prescribed mass-density profiles. Work in their co-moving basis; Hamiltonian evolution does not transfer probability between them. Deterministic branch motion and deterministic amplification may change their profiles.
4. Ignore environmental complications, profile fluctuations, and feedback of the collapse on the prescribed motion. Include all branch-dependent matter if applying this to a real detector.
5. Numerical deadline examples start with equal branch weights. The chosen 99%/99% criterion is illustrative, not a universal definition of measurement or exact collapse.

## Geometry determines the strength

Write the mass-density difference as delta_mu(x,t) = mu_1(x,t) - mu_0(x,t). From the CSL kernel, the off-diagonal decay rate is

\[
\gamma(t)=\frac{\lambda}{2m_0^2}\int d^3x\,d^3y\,
\delta\mu(x,t)\,e^{-|x-y|^2/(4r_C^2)}\,\delta\mu(y,t).
\]

This nonnegative quadratic form vanishes for identical profiles. Adding the same profile to both branches cancels exactly. For a point mass M occupying two narrow positions separated by d,

\[
\gamma=\lambda(M/m_0)^2[1-e^{-d^2/(4r_C^2)}].
\]

Thus N equal constituents moving together in a cluster much smaller than r_C have approximately N squared amplification relative to one constituent with the same displacement. This does not apply to an arbitrarily large detector: its full geometry and correlations must be integrated. For an ideal point cluster, the code checks the million-fold ratio at N=1000. This is a dimensionless scaling example, not a material or apparatus specification.

## A trajectory law, not just interference decay

Let P project onto branch 1, p = <P>, and use the following two-branch reduction of the normalized CSL equation, omitting branch-preserving Hamiltonian phases:

\[
d|\psi\rangle=\left[\sqrt{2\gamma}(P-p)dW
-\gamma(P-p)^2dt\right]|\psi\rangle.
\]

Ito's rule gives

\[
dp=\sqrt{8\gamma(t)}p(1-p)dW.
\]

The state norm is conserved. The branch weight is a bounded martingale, so its expectation remains p(0). Averaging the density operator gives 2 gamma D[P] rho and hence off-diagonal decay at rate gamma. If the integrated strength diverges, the weight converges to 0 or 1 almost surely, with terminal branch-1 probability p(0). These properties follow from the adopted dynamics; they are not a derivation of that dynamics from the measured disturbance. Finite integrated strength does not give exact endpoint absorption.

A random unitary phase process can produce the same ensemble dephasing while leaving p unchanged on every run. Consequently, even a measured interference-decay rate would not by itself identify this particular collapse trajectory law.

## Exact deadline distribution

Define dimensionless exposure tau = integral_0^T gamma(t) dt and log odds L = log[p/(1-p)]. For deterministic gamma and 0 < p0 < 1, the exact physical-measure one-time distribution is

\[
L\sim p_0\,\mathcal N(L_0+4\tau,8\tau)
 +(1-p_0)\,\mathcal N(L_0-4\tau,8\tau),
\qquad L_0=\log\frac{p_0}{1-p_0}.
\]

One way to verify this representation is to use an auxiliary binary variable B with probability p0 and a Gaussian record with means plus/minus sqrt(2) times tau and variance tau. Its log likelihood ratio adds plus/minus 4 tau and variance 8 tau. The posterior obeys the displayed martingale SDE under its innovation process. B is a mathematical representation of the probability law, not evidence of a hidden preselected physical outcome or an accessible collapse-noise record.

For p0=1/2 and a = log[(1-epsilon)/epsilon], the probability of strong branch dominance at the deadline is

\[
F(\tau)=1-\Phi\!\left(\frac{a-4\tau}{\sqrt{8\tau}}\right)
+\Phi\!\left(\frac{-a-4\tau}{\sqrt{8\tau}}\right).
\]

Here Phi is the standard normal cumulative distribution. This is occupancy outside the interval (epsilon,1-epsilon) at T, not a first-passage probability and not a guarantee of staying there forever.

For epsilon=0.01, numerical root-finding gives F(tau)=0.99 at tau=4.7179810178. At tau=1, only 41.7863% of runs satisfy this same criterion. The ensemble coherence ratio at the stricter threshold is exp(-tau)=0.00893320. These figures are not interchangeable definitions of collapse time.

Independent Gaussian quadrature checked normalization, E[p]=p0, and E[sqrt(p(1-p))]=sqrt(p0(1-p0)) exp(-tau) in nine cases; maximum numerical discrepancy was 4.44e-16.

## Include the detector's buildup

As a controlled toy example, set delta_mu(x,t)=(t/T) delta_mu_final(x) during 0 <= t <= T. This is a prescribed, mass-conserving branch difference when the final profile integrates to zero, not a complete microscopic model of a working detector. The quadratic form then implies

\[
\gamma(t)=\gamma_f(t/T)^2,\qquad
\tau(T)=\gamma_f T/3.
\]

An immediate full-strength profile has tau=gamma_f T. Choose gamma_f T=4.7179810178: the immediate version reaches our 99% deadline target, while the ramp version has tau=1.5726603393 and F=0.6847538650. For this ramp family, the same target requires gamma_f T >= 14.1539430534. This factor of three concerns integrated exposure for the specified profile; it is not a universal threefold delay for real detectors.

The microscopic-survival/macroscopic-selection requirement can therefore be stated concretely. For example, demanding at least 99% retained microscopic coherence gives tau_micro <= -log(0.99)=0.01005034, while the illustrative detector criterion needs tau_detector >= 4.71798102. Those two design requirements demand exposures differing by at least about 469.44. Different durations, profiles, and geometry all contribute; this is not simply a required mass ratio. Existing CSL amplification can in principle provide such scale separation, but no empirically allowed parameter choice and real apparatus pair has been established in this checkpoint.

## What this leaves to solve

The next substantive theoretical target is a physical model of signal amplification that supplies delta_mu(x,t) dynamically, then meets both survival and selection requirements using the same kernel. A colored disturbance requires a consistent memory-dependent trajectory law; substituting a colored-noise decoherence exponent into this white-noise deadline formula is not justified. The source of the proposed noise and the justification for nonunitary trajectory dynamics remain open in this project.

Reproduction: run check_pointer_budget.py with NumPy and SciPy. It produces pointer_budget_results.json. No hardware experiment or new analysis of experimental data was performed.
