# What a selector must do to settle on one outcome

Calvin Corbett's Selector Problem project | 4 September 2026

**Status: a worked application of established continuous-measurement and filtering theory. This does not solve the quantum measurement problem, establish a new physical law, or claim literature novelty. The derivations below are supplied for review; they have not received independent human review.**

Calvin supplied the research goal and existing selector framework. The assistant supplied this analysis, derivations, source comparison, and verification code. The previous flagged PR-channel result concerns local implementability and does not imply the single-outcome result examined here.

## Plain-language result

The current framework classifies proposed mechanisms for outcome selection. Its definition already starts with realized states, and axiom A2 already supplies outcome probabilities and post-outcome updates for interventions. Those are legitimate assumptions for a classification theorem, but they cannot also be claimed as its explanation of why an outcome occurs.

We can nevertheless ask a sharper dynamical question: after specifying a stochastic mechanism, when does its conditional state actually approach one of the measurement alternatives?

In the continuous two-outcome model below, the exact answer is that the physical record must accumulate indefinitely improving evidence that distinguishes the alternatives. Interference loss alone does not suffice. Three choices of record give exactly the same average quantum evolution, yet one approaches a definite alternative, one never changes the weights of the alternatives, and one stops short of perfect resolution even after unlimited time.

“Information” means distinguishability in a physical signal; no conscious observer is required. A conditional state approaching an eigenstate, however, is a statement conditioned on a record whose actuality has already been assumed.

![Three conditional histories with the same average dynamics](measurement_histories.png)

## 1. What the existing argument does and does not supply

The reference is the [Working Statement v3](https://github.com/Calvin-Corbett/corbett-quantum-research/blob/dc393a25f725a49fafa1327994c934ab77b09b57/selector-statement-v3.md), particularly the definition preceding A0, axiom A2, and the qualified statement of Claim 1. Claim 1 concerns representing a readable selector by a conditioned quantum dilation. It does not select one particular dilation, noise law, physical variable, or actual history.

Writing an instrument with outcomes is not yet an observer-independent explanation of those outcomes. A unitary dilation represents the same probabilities using a larger quantum system. To use that representation as a single-world theory, one must specify what is actual in addition to, or instead of, the unconditioned wavefunction, and how it evolves. This note leaves that foundational choice open. It also leaves the project's conditioned-dilation versus Tilloy–Wiseman representation gap open.

## 2. One continuous family with identical averages

Consider a qubit with a fixed pointer observable

$$Z=|0\rangle\langle0|-|1\rangle\langle1|.$$

Assume no Hamiltonian that mixes these two alternatives, no feedback, a deterministic nonnegative locally integrable coupling rate $\kappa(t)$, deterministic monitoring angle $\phi(t)$, and efficient monitoring. The state need not initially be pure. The stochastic master equation is in the Itô convention:

$$d\rho_t=\kappa(t)(Z\rho_tZ-\rho_t)dt+\sqrt{\kappa(t)}\,\mathcal H[e^{-i\phi(t)}Z](\rho_t)dW_t,$$

where $W_t$ is a real innovation Wiener process and

$$\mathcal H[A](\rho)=A\rho+\rho A^\dagger-\operatorname{Tr}[(A+A^\dagger)\rho]\rho.$$

This is the standard homodyne family, specialized to a nondemolition qubit. Jacobs–Steck [1] describes continuous-measurement equations; Szigeti et al. [2] gives the informative/no-knowledge quadrature distinction used here. The angle changes which environmental signal is monitored. Treating an analogous stochastic law as fundamental would be an additional physical postulate.

Define

$$K(t)=\int_0^t\kappa(s)ds.$$

For every angle schedule, averaging removes the innovation term and gives

$$\bar\rho_{00}(t)=\rho_{00}(0),\qquad\bar\rho_{01}(t)=e^{-2K(t)}\rho_{01}(0).$$

Thus a fixed constant $\kappa$ gives the same dephasing semigroup for the entire family. Every trajectory law used here has continuous sample paths. This is a finite-dimensional example, not the infinite-dimensional continuum reconstruction sought in the original project.

### A finite-interval instrument verifies physical consistency

For constant parameters over an interval, put $u=\kappa\Delta t$, $c=\cos\phi$, $s=\sin\phi$. Relative to the standard normal measure $d\mu(r)$, define the Kraus density

$$M(r)=\exp\left[\sqrt u(c-is)Zr-uc^2 I\right].$$

The physical record probability is $\operatorname{Tr}[M(r)\rho M(r)^\dagger]d\mu(r)$. Gaussian integration gives

$$\int M(r)^\dagger M(r)d\mu(r)=I.$$

For either diagonal matrix unit the averaged map is identity. For the off-diagonal unit, the multiplier is

$$e^{-2uc^2}\int e^{-2i\sqrt u s r}d\mu(r)=e^{-2u(c^2+s^2)}=e^{-2u}.$$

These are CPTP maps with CP outcome submaps and normalized conditional updates. Tensoring the Kraus operators with an arbitrary reference identity supplies reference-stable continuations. Their nonselective local action preserves the remote reduced state. Intermediate ordinary quantum interventions can be composed with them; the convergence theorem below concerns uninterrupted fixed-basis nondemolition evolution, not arbitrary basis-changing interventions.

The continuous instrument is the standard limit of this family. The finite formula also makes clear that the record probabilities and conditional updates are assumed quantum measurement rules. It cannot manufacture an explanation of their actuality by algebra alone.

## 3. Exact criterion for approaching an outcome

Let

$$q_t=\operatorname{Tr}(|0\rangle\langle0|\rho_t),\qquad 0<q_0<1.$$

Taking a diagonal matrix element gives

$$dq_t=4\sqrt{\kappa(t)}\cos\phi(t)q_t(1-q_t)dW_t.$$

The drift vanishes. Hence $q_t$ is a bounded martingale. It converges almost surely, but that fact alone does not force its limit to be 0 or 1.

Define the dimensionless accumulated signal quantity

$$I(t)=4\int_0^t\kappa(s)\cos^2\phi(s)ds.$$

**Proposition, within the assumptions of Section 2.** The conditional state approaches one of the two pointer eigenstates almost surely if and only if $I(t)\to\infty$. If $I(\infty)<\infty$, then $0<q_\infty<1$ almost surely. In the latter case the full density operator need not converge, because its phase may continue fluctuating.

### Proof by likelihoods

Set $h(t)=2\sqrt{\kappa(t)}\cos\phi(t)$. The record has an equivalent classical probability representation

$$dY_t=h(t)Jdt+dB_t,\qquad\Pr(J=+1)=q_0,\quad\Pr(J=-1)=1-q_0,$$

where $B_t$ is independent Wiener noise. This auxiliary $J$ is a representation of the record law. It is not a derived physical hidden variable and is not evidence that a quantum value existed before measurement.

The two Gaussian likelihoods have log ratio $2\int_0^t h(s)dY_s$. Therefore

$$\log\frac{q_t}{1-q_t}=\log\frac{q_0}{1-q_0}+2J I(t)+2B_{I(t)},$$

where the last Brownian motion is written in information time; this time change is valid because $h$ is deterministic. Bayes' rule yields the same conditional weights as the Kraus instrument. Equivalently, its innovation equation is the SDE for $q_t$ above.

If $I(t)\to\infty$, then $B_I/I\to0$ almost surely. The log odds tend to $+\infty$ when $J=+1$ and to $-\infty$ otherwise. Thus $q_t$ tends to the appropriate endpoint. Positivity gives $|\rho_{01}|^2\leq q_t(1-q_t)$, so the full conditional state tends to its pointer eigenstate.

If $I(t)\to I_*<\infty$, Brownian continuity gives a finite log-odds limit almost surely. The logistic function of a finite number lies strictly between 0 and 1. This proves the converse.

Since $q_t$ is bounded, its mean is preserved in the limit. When convergence to endpoints holds,

$$\Pr(q_\infty=1)=q_0,\qquad\Pr(q_\infty=0)=1-q_0.$$

This establishes consistency with Born weights under the stipulated stochastic instrument. It is not an independent derivation of the Born rule: Born probabilities were used in defining the record law and conditional update.

### No exact finite-time collapse in this regular diffusive family

Local integrability makes $I(t)$ finite at every finite time. Consequently $q_t$ stays strictly between 0 and 1 at each finite time for an interior initial weight. The proposition is asymptotic. Near-certainty can be reached in finite time; exact finite-time selection would require a different model or additional assumption. Apparent exact endpoints in floating-point plots do not change this fact.

## 4. Equal interference loss, unequal selection behavior

Use time units in which $\kappa=1$.

| Record choice | Accumulated information $I(t)$ | Conditional outcome weights | Averaged interference |
|---|---|---|---|
| $\cos\phi=1$ | $4t$ | Approach 0 or 1 almost surely | $e^{-2t}$ |
| $\cos\phi=0$ | $0$ | Stay at their initial values | $e^{-2t}$ |
| $\cos\phi=(1+t)^{-1}$ | $4t/(1+t)$ | Converge to interior values almost surely | $e^{-2t}$ |
| $\cos\phi=(1+t)^{-1/2}$ | $4\log(1+t)$ | Approach 0 or 1, more slowly | $e^{-2t}$ |

The second row is the standard no-knowledge/random-phase example [2]. The third row gives a particularly explicit test for the project: interference vanishes completely in the infinite-time average, while the total record distinction stays finite and the conditional branch weights never become exactly definite.

For $q_0=1/2$, the smallest average error in guessing the auxiliary alternative from the full record up to time $t$ is

$$P_{\rm err}(t)=\Phi(-\sqrt{I(t)}),$$

where $\Phi$ is the standard normal cumulative distribution function. To see this, the sufficient statistic $\int h\,dY/\sqrt I$ has distributions $N(\sqrt I,1)$ and $N(-\sqrt I,1)$ with equal prior weights. The optimal dividing point is zero. In the finite-information example $I(\infty)=4$, the error approaches $\Phi(-2)\approx0.0227501$ even though the average interference tends to zero. This is an average statistical error, not a universal per-run residual weight.

Also $I(t)\leq4K(t)$. If $V(t)=e^{-2K(t)}$ is normalized ensemble interference, then within this family

$$P_{\rm err}(t)\geq\Phi\left(-\sqrt{-2\log V(t)}\right).$$

This relation is a consequence of this particular Gaussian monitoring model. It is not a universal bound on all measurements or all objective-collapse theories.

### A finite-time selecting rule with exactly the same average

The finite-time limitation above belongs to the regular diffusive model. It does not prohibit collapse at a finite time in a different stochastic theory. A direct comparison makes this restriction explicit.

Let $P_0=|0\rangle\langle0|$, $P_1=|1\rangle\langle1|$, and $\Delta(\rho)=P_0\rho P_0+P_1\rho P_1$. For constant $\kappa$, compare:

- At rate $2\kappa$, a Poisson trigger applies the projective instrument $\{P_0,P_1\}$. Between triggers nothing changes. The first trigger occurs after a finite random time almost surely and selects an exact pointer state with Born probabilities. Subsequent triggers retain it in the absence of interventions.
- At rate $\kappa$, a Poisson trigger applies $Z$. Each history merely changes relative phase; its two pointer weights never change.

The first average generator is $2\kappa(\Delta-\mathrm{id})$. Since $\Delta=(\mathrm{id}+\mathcal Z)/2$, with $\mathcal Z(\rho)=Z\rho Z$, this is exactly $\kappa(\mathcal Z-\mathrm{id})$, the second generator. Both equal the average generator of the diffusive models above.

This is a standard quantum-jump unravelling comparison, not a newly discovered collapse law. It provides an explicit finite-time selecting toy model if its trigger and one realized projective result are postulated as physical. The postulate supplies the single outcome. The average master equation does not tell us to choose that postulate, the phase-jump law, or one of the diffusive laws. The pointer basis and rate are also supplied rather than explained.

No experiment confined to the system and ignoring the respective records can distinguish these Markovian descriptions: at each intervention interval the same averaged channel enters the probability calculation. Access to differently specified records changes the experimental question. A fundamental collapse theory would additionally need to distinguish its predictions from ordinary environmental dephasing and specify its physical ontology and coupling.

## 5. More than two alternatives: distinguish every relevant pair

There is a direct finite-alternative extension at the level of the nondemolition record law. Suppose a fixed alternative $j$ has positive prior $p_j$ and a deterministic signal vector $h_j(t)$, with

$$dY_t=h_J(t)dt+dB_t.$$

For each pair define

$$D_{jk}(t)=\int_0^t\|h_j(s)-h_k(s)\|^2ds.$$

**Pairwise criterion.** The posterior concentrates on one individual alternative almost surely if and only if $D_{jk}(t)\to\infty$ for every pair with positive initial weights. Coefficients are deterministic and square integrable on finite intervals; the number of alternatives is finite.

Condition on $J=j$. Gaussian likelihoods give

$$\log\frac{p_k(t)}{p_j(t)}=\log\frac{p_k(0)}{p_j(0)}+\int_0^t(h_k-h_j)\cdot dB-\frac12D_{jk}(t).$$

The stochastic integral has quadratic variation $D_{jk}$. If this diverges, it grows sublinearly in $D_{jk}$ almost surely and the ratio tends to zero. If it stays finite, the likelihood ratio tends to a finite strictly positive number. Thus indistinguishable pairs cannot both be resolved into definite individual alternatives. Finitely many pairs allow these almost-sure statements to hold simultaneously.

Finite-distance pairs form equivalence classes: transitivity follows from $\|h_j-h_k\|^2\leq2\|h_j-h_l\|^2+2\|h_l-h_k\|^2$. The record can identify a class while leaving positive posterior weights inside it. The Gaussian representation alone does not assert pre-existing quantum alternatives or select an ontology.

For example, monitoring $Z_A+Z_B$ gives the same signal for $|01\rangle$ and $|10\rangle$. A superposition inside that shared eigenspace survives. A proposal must specify a coupling that distinguishes the competing macroscopic outcomes it seeks to resolve. Calling the interaction “measurement” does not establish that property.

## 6. What this contributes to the measurement question

This replaces a vague requirement that a mechanism “causes collapse” with an exact convergence test for a declared class of dynamics. It distinguishes three tasks:

1. Specify the physical alternatives and coupling. The fixed $Z$ basis was supplied here, not derived.
2. Establish that the proposed record separates those alternatives strongly enough. The information criterion solves this mathematical task for the present family.
3. Explain or postulate why one record is actual. Neither the criterion nor the earlier PR example supplies that explanation.

A candidate objective theory would need to give physical meaning and a law to its stochastic variables or additional actual configuration, recover laboratory probabilities, handle macroscopic stability, and survive experimental constraints. This note does not choose such a theory. It does not show that all solutions must use a readable classical record: that restriction belongs to the present approach, and other interpretations or hidden-variable models are not excluded.

There is no new messaging mechanism in this analysis. The model's local averaged quantum channels are no-signalling in the ordinary sense. Its obstacle is the explanatory status of a unique realized history, not a missing communication channel.

## 7. Prior art and verification

The broad fact that the same master equation has collapsing and non-collapsing conditional descriptions is established, and the repository already discusses unraveling freedom. The martingale and information-based approach to convergence is established by Bauer–Bernard [3] and its continuous-time development [4]. This note is a transparent specialization and application to Calvin's unresolved question, with explicit time-dependent schedules and a likelihood proof. It should not be promoted as a novel theorem without a specialist priority assessment.

The accompanying script checks the actual finite-interval Gaussian Kraus maps on every qubit matrix unit over a parameter grid, independent Choi positivity, normalization, conditional probabilities, an entangled reference, the posterior mean, and the average error formula. It includes corruptions of Kraus normalization, phase disturbance, and a likelihood factor, plus no-information and degenerate-observable controls. It also checks the projective-jump versus phase-jump comparison so the finite-time restriction cannot silently become a claim about every stochastic model. **All 16 checks passed in the completed run.** The observed results and environment are in `verification_results.json`.

Numerical quadrature is supporting evidence, not a proof of a continuum of parameters. The all-time and infinite-time claims depend on the algebra and probability argument above. The plotted histories are exact samples at the chosen time grid of the posterior law; they are not Euler approximations or experimental observations. The sampler's auxiliary label $J$ is a statistical construction, not a discovered hidden variable.

### Sources

[1] Kurt Jacobs and Daniel A. Steck, *A Straightforward Introduction to Continuous Quantum Measurement*, Contemporary Physics 47, 279–303 (2006). [Paper](https://arxiv.org/abs/quant-ph/0611067).

[2] Stuart S. Szigeti, Andre R. R. Carvalho, James G. Morley, Michael R. Hush, *Ignorance Is Bliss: General and Robust Cancellation of Decoherence via No-Knowledge Quantum Feedback*, Physical Review Letters 113, 020407 (2014). The Hermitian-coupling no-knowledge quadrature appears in the main text and qubit equations in the supplement. [Paper](https://arxiv.org/abs/1401.4493).

[3] Michel Bauer and Denis Bernard, *Convergence of repeated quantum nondemolition measurements and wave-function collapse*, Physical Review A 84, 044103 (2011). The derivation explicitly uses measurements on probes. [Paper](https://arxiv.org/abs/1106.4953).

[4] Michel Bauer, Tristan Benoist, Denis Bernard, *Repeated quantum non-demolition measurements: convergence and continuous-time limit*, Annales Henri Poincare 14, 639–679 (2013). [Paper](https://arxiv.org/abs/1206.6045).

[5] Antoine Tilloy and Howard M. Wiseman, *Non-Markovian wave-function collapse models are Bohmian-like theories in disguise*, Quantum 5, 594 (2021). Relevant to the separate representation gap, which is not closed here. [Paper](https://arxiv.org/abs/2105.06115).
