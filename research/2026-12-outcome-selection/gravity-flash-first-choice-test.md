# Can the event that selects a path also make the gravitational force?

**Candidate.** A location in spacetime registers one random mass-dependent event. The event localizes the source near that location and sends a gravitational impulse to a nearby probe. With separated compact mass profiles, the first such event makes exactly one source path actual, arrives at a finite random time, and has the Born probabilities. This is a two-path specialization of published gravitational Poissonian localization proposals, using compact support for exact selection. The test below ties loss of source coherence to the statistics of the same impulses. Measuring the probe at twice its phase sensitivity tests those statistics even when an ordinary Gaussian noise model matches its first measurement. [Tilloy, massive flashes](https://doi.org/10.1103/PhysRevD.97.021502). [Piccione, spontaneous collapse points](https://arxiv.org/abs/2308.04415). [Piccione and Bassi, Poissonian Newtonian gravity](https://arxiv.org/abs/2502.04996).

## 1. Specify what happens in a single run

A source mass $M$ occupies two stationary configurations $a=+,-$, with projections $P_a$ and compact smeared mass densities $\mu_a(x)$. Assume equal total mass $\int\mu_a=M$ and disjoint density supports. Hold the two paths without tunnelling. A second system $B$ is a two-path probe with $Z_B$ having eigenvalues $+1,-1$. In this one-way benchmark the source's putative event at location $x$ applies the jump operator density

$$
J(x)=\sqrt{\frac{\lambda}{M}}
 \left(\sqrt{\mu_+(x)}P_+ + \sqrt{\mu_-(x)}P_-\right)
 \otimes U_x,\qquad
 U_x=\exp[-i\Theta(x)Z_B/2] .
$$

The actual-event law postulates the jump probability $\operatorname{tr}[J(x)\rho J(x)^\dagger]\,d^3x\,dt$ and the normalized state update for that jump. Since $\int J(x)^\dagger J(x)\,d^3x=\lambda I$, the event times are Poisson with common rate $\lambda$. Between events the normalized state can follow the specified branch-preserving free evolution. With disjoint supports, only one source projector can be present in a jump at $x$. Thus the event selects the source branch by its physical location. For source weights $w_a=\operatorname{tr}[(P_a\otimes I)\rho]$,

$$
\Pr(T_1>t)=e^{-\lambda t},\qquad
\Pr(T_1\le t,A=a)=(1-e^{-\lambda t})w_a .
$$

The exact choice is finite almost surely for $\lambda>0$, and later events remain in the same source branch while the source is held. The branch basis is set by which mass profiles the apparatus correlates with its output, so a degree of freedom such as spin needs a physical transducer to generate those profiles. The first event can be registered by its phase impulse if the receiver can resolve it. In a symmetric narrow-profile geometry the two source locations give opposite phase shifts. A resolving detector could archive the time and sign. The derivation supplies the timing and label conditional on the event law. The existence of one objective event, its intensity rule, and the physical production and detection of the impulse are premises or experimental questions.

If the profiles have common support, the event can narrow the source without excluding either branch. In particular Gaussian smearings are strictly positive and any finite list of ordinary marks leaves both initially positive weights nonzero. Exact one-click selection here depends on the compact disjoint profiles, and, with full-support smearing, the outcome remains approximate at finite times. [Position jump support and exact choice](spontaneous-localization-heat-bound.md).

For a narrow probe at positions $y_0,y_1$ and well-separated source and probe, one possible Newtonian impulse is

$$
\Theta(x)=-\frac{G M m_B}{\hbar\lambda}
  \left(\frac{1}{|y_0-x|}-\frac{1}{|y_1-x|}\right).
$$

Close-range feedback can use a specified finite spatial kernel. For a definite source path, $x$ is distributed as $\mu_a/M$, so the mean unwrapped phase rate $\lambda\,\mathbb E_a[\Theta]$ is the corresponding Newtonian differential phase rate. Its interferometrically measured phase rate involves $\sin\Theta$ and agrees to leading order for small kicks. The benchmark treats the probe as a calibrated receiver. [The two-body extension](gravity-flash-probe-self-localization.md) includes probe-generated flashes and bounds individual readout. Recoil and full mutual propagation remain open. The one-way toy coupling can assign a fixed propagation delay in a static geometry. The following formulas use the hold interval shifted by that delay at the receiver. A [conserved-source calculation](gravity-flash-conserved-source.md) shows what local energy and momentum conservation would require of the delayed impulse. The averaged model is linear and completely positive. A protected reference choice whose result is discarded cannot change its statistics. [The no-signalling obstruction for pure-state mean-field sourcing](gravity-mean-field-first-event.md).

## 2. Derive a joint test of the force and the selection rate

Use a definite source path in a probe calibration. One impulse now gives a random real phase $\Theta$ drawn from a fixed distribution, independently at successive events. Let $C_m(t)$ be the relative complex receiver coherence at sensitivity $m$ to the same phase. In particular $m=2$ means a twice-sensitive coherence over the *same* hold. Conditional on $n$ Poisson events, the characteristic factor is $(\mathbb E e^{-im\Theta})^n$. Therefore

$$
C_m(t)=\exp\{\lambda t[\mathbb E(e^{-im\Theta})-1]\},\qquad
\Gamma_m=-t^{-1}\log |C_m|=\lambda\mathbb E(1-\cos m\Theta).
$$

Write the signed phase rate at unit sensitivity as $g=-\operatorname{Im}\log C_1/t=\lambda\mathbb E(\sin\Theta)$, using the continuously unwrapped phase or its slope. A fixed additional drift can be subtracted by calibration. The fact that the mean of unit phasors has modulus at most one gives

$$
(1-\Gamma_1/\lambda)^2+(g/\lambda)^2\le 1.
$$

Consequently $|g|\le\lambda$ and the smallest possible attenuation at a given pulse phase rate is

$$
\Gamma_1\ge\lambda-\sqrt{\lambda^2-g^2}.
$$

A deterministic kick angle with $\sin\Theta=g/\lambda$ and nonnegative $\cos\Theta$ achieves equality. Spreading the kick phase over an unknown range cannot beat it.

Now let $D_{\rm vis}=4\Gamma_1-\Gamma_2$. Using $1-\cos(2\Theta)=4(1-\cos\Theta)-2(1-\cos\Theta)^2$ gives the key condition

$$
\boxed{
D_{\rm vis}
=2\lambda\,\mathbb E(1-\cos\Theta)^2
\ \ge\ \frac{2\Gamma_1^2}{\lambda}
\ \ge\ \frac{2}{\lambda}
   \big(\lambda-\sqrt{\lambda^2-g^2}\big)^2 .
}
\tag{1}
$$

The first inequality is tight at fixed $\Gamma_1$ if the cosine of the kick is constant. This applies to arbitrary stationary independent kick amplitudes, including spread from the collapse-location distribution. It ties a possible physical force to the clock that selects a path, using the same $\lambda$ in both tests. For this one-way fixed-source model an ordinary Gaussian differential phase gives $\Gamma_m=m^2\Gamma_1$, even for Gaussian noise with finite correlation time at a common hold. Its contribution cancels from $D_{\rm vis}$ if it is independent of the impulses. In that case the last lower bound still applies with $g$ the phase rate from the proposed impulses, and the middle expression uses only their $\Gamma_1$ contribution. An experiment can use an independently bounded $\lambda$ to test the link before it can reconstruct the distribution of impulse sizes.

For a model example, let $\lambda=2|g|$, use a fixed kick with magnitude $\pi/6$, and take $t=1/\lambda$. An ordinary Gaussian phase with adjusted mean and variance can match the full complex $C_1$. The second-sensitivity visibility then differs. The pulse model gives $e^{-1/2}=0.60653$, while the matched Gaussian gives $e^{-4(1-\sqrt3/2)}=0.58514$. The comparison is for an ideal model. A gravitational implementation would need sufficient phase sensitivity and coherence. With uniformly small kicks, $D_{\rm vis}=\lambda\,\mathbb E[\Theta^4]/2+O(\lambda\,\mathbb E|\Theta|^6)$. At fixed geometry the impulse formula scales as $1/\lambda$, so the distinguishing statistic falls as $\lambda^{-3}$ in the fast-event regime.

## 3. Look for the same event in the source and the probe

An ideal source echo can measure $\lambda$ independently of the probe harmonics. Prepare the source entangled with the untouched reference used in the [protected-reference test](gravity-record-erasure-test.md). Any history with a conclusive event leaves the reference separable from the source and all receiver registers. Even arbitrary recovery on that side has Bell fidelity at most $1/2$ on those histories. The history with no event can be recovered perfectly in the ideal apparatus. Therefore

$$
F_{\rm Bell}^{\rm opt}(t)=\frac{1+e^{-\lambda t}}{2}
$$

in this compact fixed-path model. The upper bound is attained by retaining the correlated source path on the event histories and correcting deterministic phases. The ordinary loss of reference coherence must be calibrated independently to turn this into a constraint on $\lambda$. For an ideal coherent interaction $H=(\hbar g/2)Z_A Z_B$ with no extra path-selection process, reversing the controlled phase recovers the initial Bell pair. That coherent interaction gives the same linear phase at definite source input as the tuned pulse model. Adding independent probe Gaussian phase noise can match the first probe coherence without changing the ideal source recovery after reversing the interaction, since the noise commutes with the controlled phase.

Use one- and two-sensitivity probe records with matched hold and an independently calibrated ratio of responses to the *same* field. Independent noise on different receivers generally fails the common-phase assumption and requires separate calibration. Interleave ordinary force, motion, readout, and reference controls, including those for [ordinary path-dependent leakage](gravity-erasure-leakage-controls.md). If a detector can resolve individual impulses, also test whether their waiting time and sign match the predicted source clock. The pulse model would fail if its required phase rate and source-selection rate imply a larger deviation in (1) than the independently controlled probe data allow. An ordinary Poisson disturbance can produce a similar visibility signature. Evidence for this particular selection mechanism would require the link to the source and exclusion of competing disturbances. A coherent simulation with an inaccessible record can reproduce the same reduced jump channel.

Published gravitational Poissonian localization work constrains its parameters using observed heating and other data. Those constraints concern the full models and their specified smearing. They are distinct from a measurement of the event correlation and probe harmonics proposed here. [Piccione, energy increase and experimental bounds](https://doi.org/10.1088/1361-6382/ae92e5).

**Checks.** For 100 seeded mark distributions and phase-kick quantum channels, the harmonic identity agreed with direct characteristic-function calculations to $3.6\times10^{-15}$. Exact matrix exponentiation reproduced the receiver coherence to $2.8\times10^{-16}$ and the predicted source cross block to displayed precision. A 600,000-run Poisson sample at the example parameters reproduced the second complex coherence within $5.1\times10^{-4}$. These are calculations of the candidate law. The gravitational pulse and source-selection signals are predictions for a proposed experiment.
