# Can an imperfect detector distinguish collapse from missed noise?

5 September 2026. Research directed by Calvin. Status: mathematical audit of an existing measurement model, with numerical verification. No physical experiment or empirical collapse signal. Independently worked out here; novelty is not established and no human physicist has reviewed this note.

## Result in plain language

A detector sees only part of what disturbs a particle. In the model examined here, two explanations can be exactly indistinguishable: additional collapse noise, or additional ordinary noise combined with a less efficient detector. Collecting a longer record or processing its spikes cannot resolve an exact ambiguity.

A useful intervention is to change a calibrated ordinary disturbance **in the physical channel the detector monitors**. Comparing the two settings can determine efficiency and leave a measurable unmonitored residual. Simply adding an electrical signal after detection, or adding an unrelated unmonitored force, does not supply the same information.

The residual is still not uniquely collapse: a separate unobserved ordinary disturbance can imitate it. A credible test must independently bound that background and detector drift. We derive a quantitative requirement for those bounds below. This is a concrete experimental-design result within the stated model, not a solution of the measurement problem.

## Literature checked before calculation

1. [Genoni, Duarte and Serafini, 2016](https://arxiv.org/html/1605.09168v2): equations (3)–(4) describe a monitored oscillator with environmental and candidate collapse diffusion. They already include imperfect detection. Their discussion explicitly assumes knowledge of the other dynamical parameters and identifies uncertainty in environmental diffusion as a limitation. Our audit changes which parameters are treated as known; it does not demonstrate an error in their stated calculation.
2. [Li, Zippilli, Zhang and Vitali, 2016](https://arxiv.org/html/1508.00466v4): changing trap frequency or cavity geometry to separate specified noise scalings is already proposed. Controlled variation is established prior work, not a new principle discovered here. Some sources share scalings, so discrimination still depends on bounds for competing sources.
3. [Suzuki, Yang and Hayashi, 2020](https://arxiv.org/abs/1911.02790): quantum estimation with nuisance parameters provides the general background for testing whether several unknowns can be distinguished. We use elementary parameter-map rank and an explicit equivalence proof, not a new estimation bound.
4. [Jain and colleagues, 2016](https://doi.org/10.1103/PhysRevLett.116.243601): recoil reheating was measured for different optical excitation powers and particle sizes. This supports the relevance of controlled optical disturbance, but does not establish the particular calibration assumptions or precision used in our hypothetical example.
5. [Experimental Blueprint for Distinguishing Decoherence from Objective Collapse, 2025 preprint](https://arxiv.org/html/2512.02838v1): proposes calibration and scaling-based discrimination. Its existence is further reason not to claim that the broad direction is new. Its quantitative claims were not relied on or independently verified here.

The searched literature does not establish priority for our exact presentation. This note is a decision aid for the next research step, not a publication-ready novelty claim.

## 1. Model and scope

Use a dimensionless position operator X and hbar = 1. Let e be diffusion from a monitored environmental channel, c the candidate collapse contribution, u an additional unmonitored ordinary contribution, and eta the overall efficiency of the monitored channel. Rates are nonnegative, 0 < eta <= 1. All diffusion contributions have the **same operator D[X]** and Markovian time dependence. The Hamiltonian, readout gain and time calibration are otherwise known and common to both explanations.

Define

\[
T=e+c+u,\qquad M=\eta e,
\]

\[
d\rho=-i[H,\rho]dt+T\mathcal D[X]\rho\,dt
 +\sqrt M\,\mathcal H[X]\rho\,dW,
\qquad dY=2\sqrt M\langle X\rangle dt+dW.
\]

Here D[X]rho = X rho X - (X^2 rho + rho X^2)/2 and H[X]rho = X rho + rho X - 2 Tr(X rho)rho. W is a Wiener innovation process. The candidate c corresponds to an effective diffusion signature, as in QMUPL or the relevant small-displacement CSL approximation; it is not a universal description of every collapse theory.

The conditional equation describes predictions given the accessible measurement record. It is not a derivation of why a single record exists. We have not supplied a new microscopic selector.

## 2. Exact ambiguity, including the full accessible record

Take e > 0. Replace

\[
(e,c,\eta,u)\longrightarrow
\left(e+c,\ 0,\ \frac{\eta e}{e+c},\ u\right).
\]

The replacement has a physically allowed efficiency and leaves both T and M unchanged. It therefore leaves the stochastic state equation **and the record equation** unchanged for the same initial state. This is stronger than equality of average heating or a power spectrum.

Equivalently, relative to a reference Wiener measure, the unnormalized conditional state obeys

\[
d\sigma=\{-i[H,\sigma]+T\mathcal D[X]\sigma\}dt
 +\sqrt M(X\sigma+\sigma X)dY.
\]

Its trace gives the record likelihood. Equal T and M give equal likelihoods and equal conditional states. Thus every allowed record statistic, final system measurement, and common causal feedback law using this record has the same distribution. This statement assumes those controls do not introduce a separately known parameter-dependent coupling, a new environmental readout, or a source-specific intervention. Access to additional environmental degrees of freedom can invalidate the restricted equivalence.

An arbitrary extra unmonitored channel creates an even simpler ambiguity: set c to zero and increase u by c, keeping e and eta fixed. No efficiency calibration alone can resolve this second ambiguity.

## 3. Which intervention adds information?

| Change | Information gained in this model |
| --- | --- |
| Longer acquisition, spike analysis, offline reversal | No distinction between exactly equivalent parameter sets |
| Known attenuation after scattering | Changes M to a eta e; still cannot separate e, c and eta |
| Known independent unmonitored force noise | Adds known q to T; does not calibrate M/e |
| Known extra diffusion q in the same monitored physical channel | Changes T to T+q and M to eta(e+q); can determine eta if stable |
| Independent bound on all remaining unmonitored ordinary diffusion | Allows a conditional lower bound on c |

For two settings q0=0 and q1=q>0, with unchanged eta, c, u and known common dynamics,

\[
\eta=\frac{M_1-M_0}{q},\qquad
e=\frac{M_0}{\eta},\qquad
R=T_0-\frac{M_0}{\eta}=c+u.
\]

The model also requires T1-T0=q. If q is not independently calibrated, inferring q from that equality relies on the assumption that every other contribution stayed fixed. That does not provide an independent check of the assumption.

This is a sufficient algebraic design under the stated assumptions. Actual estimation of T and M, its precision, optical mode matching, drift and heating require a specific apparatus model. Recovering eta in an ideal parameter map is not proof of experimental feasibility.

For u=0 the baseline Jacobian of (T,M) with respect to (e,c,eta) has rank two. Its null direction is (1,-1,-eta/e). Adding known attenuation settings keeps rank two. Two distinct calibrated same-channel injection settings have rank three when eta>0. If u is also unknown there are four parameters and rank remains three: c and u are still inseparable.

## 4. Hypothetical example and an attack on it

All following rates are invented for a transparent calculation, in common arbitrary units. They are not measured values or a feasible-device specification.

At the baseline, e=1, c=0.2, eta=0.4 and u=0 give T=1.2 and M=0.4. A zero-collapse explanation with e=1.2 and eta=1/3 gives exactly the same observations.

After adding calibrated q=0.5 to the same monitored channel:

| Explanation | T after intervention | M after intervention |
| --- | ---: | ---: |
| Original parameters, stable efficiency | 1.7 | 0.600000 |
| Baseline-equivalent zero-collapse parameters, stable efficiency | 1.7 | 0.566667 |

The intervention separates these two previously equivalent explanations. **But** the zero-collapse model fits both settings again if efficiency changes from 1/3 to 0.352941: a relative increase of only 5.882%. More settings do not logically solve unrestricted drift: eta(q)=eta_original(e_original+q)/(e_original+c_original+q) reproduces the whole curve.

Also, e=1, c=0, u=0.2 and eta=0.4 reproduce all settings with no drift. These counterexamples identify two necessary controls: efficiency stability and an independently constrained residual background.

## 5. A quantitative calibration requirement

Suppose independently justified simultaneous bounds are

\[
T\in[T_L,T_U],\ M\in[M_L,M_U],\
\eta\in[\eta_L,\eta_U],\ 0\leq u\leq U,
\]

with positive efficiency bounds. Then every feasible parameter set satisfies

\[
\boxed{\max(0,T_L-M_U/\eta_L-U)\leq c
\leq T_U-M_L/\eta_U.}
\]

These are worst-case bounds, sharp for the stated independent rectangular uncertainty set when feasible. If the upper bound is negative, the box is inconsistent with this nonnegative-rate model. If parameters are correlated, their joint allowed region should be used; this rectangular enclosure can be conservative. Separately reported marginal 95% intervals do not automatically form a simultaneous 95% region.

Example: T in [1.18,1.22], M in [0.39,0.41], eta in [0.38,0.42], and a genuinely independent u<=0.05 imply

\[
0.05105\leq c\leq0.29143.
\]

If efficiency is only bounded by [0.35,0.45], the allowed interval becomes [0,0.35333]; zero collapse is allowed again. With the other example bounds fixed, the efficiency lower bound must exceed approximately 0.362832 for a strictly positive lower bound on c.

A positive lower bound would reject the specified bounded ordinary-noise model. It would not uniquely identify collapse rather than an omitted mechanism, a failed background bound, or a wrong coupling model. A nonzero residual also would not by itself explain quantum outcome selection.

## 6. Verification and decision

The accompanying code checks 96 parameter combinations and their zero-collapse replacements; coefficient equality survives four attenuation settings. It checks the conditional drift, innovation coefficient and record drift on 100 random eight-dimensional density matrices. The largest matrix discrepancy is 2.22e-16. These matrix checks corroborate the operator algebra; they are not physical trajectory simulations or convergence evidence for an oscillator experiment.

Rank checks verify which interventions add independent information. A separate linear-program formulation reproduces the worst-case interval endpoints. All checks passed. No empirical noise data were fitted in this step.

The next worthwhile research target is an apparatus-level realization of a monitored-channel calibration with a defensible drift budget and independently bounded unobserved noise. For example, hold trap geometry and frequency fixed while varying a weak calibrated optical scattering channel; verify that collecting its light samples the same physical noise contribution. Whether that can meet the required budget remains open in this project and must be checked against existing experimental work before further simulation.

If that budget cannot be justified, the experiment can still place an upper bound on an assumed collapse contribution, but it cannot establish its presence from excess diffusion. We should not spend further effort optimizing a signal-processing score until this distinction is resolved.
