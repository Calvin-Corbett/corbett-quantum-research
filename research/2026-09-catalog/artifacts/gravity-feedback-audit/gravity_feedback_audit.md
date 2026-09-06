# Audit: can a gravitational signal supply outcome selection?

5 September 2026. Status: checked mathematical benchmark and literature audit. No human review, experimental result, or novelty claim.

## Plain explanation

We examined a concrete proposal in which a noisy classical signal tracks where matter is and supplies a gravitational force. The signal influences matter, and matter influences the signal. This is a more complete interaction rule than attaching a clock to our earlier fair jumps.

The main finding is about causation. In the published Tilloy–Diósi construction, spontaneous localization is an ingredient used to source gravity. Gravity is not shown to create that ingredient. In the related two-mass feedback benchmark calculated here, the rule that reads position shrinks the alternatives; gravitational feedback alone changes their phases and does not select a branch.

There is nevertheless a physical cost to the proposal. A clearer gravitational signal produces more loss of quantum interference through monitoring. Making monitoring gentler makes the force signal noisier. We calculated both directions of the interaction and obtained a bound connecting their interference losses to their gravitational interaction strength.

This gives a conditional experimental target. It does not give a newly discovered mechanism or show that gravity-related collapse is impossible. The model treats a definite random signal as fundamental; whether that is an adequate physical postulate is separate from whether we have derived its origin.

## 1. Literature audit and scope

Tilloy and Diósi explicitly introduce spontaneous mass-density monitoring and its classical white-noise signal, then use that signal in the Newtonian Poisson equation and feed the resulting potential back into matter dynamics. Section III distinguishes a formal measurement description from actual observers; Section IV specifies the noise and backreaction. Their framework therefore supplies a candidate coupled matter–gravity law while assuming localization. [Sourcing semiclassical gravity from spontaneously localized quantum matter, Physical Review D 93, 024026 (2016), Sections III–IV and Appendix A](https://arxiv.org/html/1509.08705v2).

For an explicitly calculable reciprocal two-mass protocol, the closer reference is Kafri, Taylor and Milburn: each mass's position is monitored, and its classical record controls a force on the other. Their work already connects classical mediation with decoherence and heating. [A classical channel model for gravitational decoherence (2014)](https://arxiv.org/abs/1401.0946).

These models must not be conflated. Gaona-Reyes, Carlesso and Bassi show that TD does not reduce to KTM under the latter's defining approximations. They also find that straightforward many-particle extensions of KTM are inconsistent or experimentally excluded. The calculation below is a finite KTM-style benchmark, not a numerical implementation of the full TD field model or a viable universal many-particle extension. [Gravitational interaction through a feedback mechanism (2021)](https://arxiv.org/abs/2007.11980).

Decoherence–diffusion trade-offs are established more generally in classical–quantum hybrid dynamics. Our explicit identities below specialize a monitoring/feedback setup, and are not offered as a new general theorem. [Oppenheim et al., Gravitationally induced decoherence vs space-time diffusion (2023)](https://arxiv.org/abs/2203.01982).

## 2. Explicit reciprocal model

Let A be a massive detector record with two narrow, approximately orthogonal position sectors x_A=a*Z_A, and let B be a second mass with sectors x_B=b*Z_B. Both Z operators have eigenvalues +1 and -1. An additional quantum particle S may be entangled with A, for example sqrt(p)|+, +>_(SA)+sqrt(1-p)|-, ->_(SA); all operators below act as identity on S and on any other spectators.

The classical gravitational influence is represented by two real signal records. In this Newtonian benchmark the field is slaved to those records; there is no independently propagating relativistic field degree of freedom. Over an interval t, introduce

\[
M_A(r_A)=(2\pi S_A t)^{-1/4}
\exp[-(r_A-Z_A t)^2/(4S_A t)],
\]

and the corresponding M_B(r_B). Noise strengths S_A,S_B are positive and have units of time because Z is dimensionless and r has units of time. The full operator associated with a pair of classical records is

\[
K(r_A,r_B)=\exp\left[-\frac{i\lambda}{\hbar}(Z_B r_A+Z_A r_B)\right]
M_A(r_A)M_B(r_B).
\]

The stipulated law says that the records occur with density ||K Psi||^2 and the conditional joint state becomes K Psi/||K Psi||. This is the exact place where definite random records and their probabilities enter the theory. Normalization follows by integrating K-dagger K over both real records.

For small displacements about a center separation R, the Newton potential supplies the cross interaction

\[
H_{\rm int}=K_N x_Ax_B=\lambda Z_AZ_B,
\quad K_N=\frac{2Gm_Am_B}{R^3},\quad \lambda=K_Nab.
\]

Constant, linear and local quadratic terms in the expansion can be calibrated or included in the individual trapping dynamics. The benchmark holds position sectors fixed during the interval and neglects their kinetic mixing. It is not a treatment of overlapping packets, arbitrary driving, relativistic causality, or a mass's internal constituents.

## 3. Full average evolution, derived from the record law

Set g=lambda/hbar. Gaussian integration gives

\[
\dot\rho=-ig[Z_AZ_B,\rho]
-C_A[Z_A,[Z_A,\rho]]-C_B[Z_B,[Z_B,\rho]],
\]

where

\[
C_A=\frac1{8S_A}+\frac{g^2S_B}{2},\qquad
C_B=\frac1{8S_B}+\frac{g^2S_A}{2}.
\]

The first contribution to C_A is A's monitoring disturbance; the second is feedback of B's noisy signal onto A. The roles reverse for C_B. Including both directions recovers one interaction Hamiltonian lambda*Z_A*Z_B, not twice that Hamiltonian.

More explicitly, a density-matrix element between labels (u,v) and (u',v'), with u,v in {-1,+1}, is multiplied after time t by

\[
\exp\{-t[C_A(u-u')^2+C_B(v-v')^2]
-igt(uv-u'v')\}.
\]

This finite-time map, its record probabilities and its continuation are defined on the full joint state including spectators. It is a completely positive, trace-preserving quantum channel after averaging the classical records. The records themselves are ordinary instrument outputs in this mathematical construction: two actual preparations with the same density matrix give identical record statistics. We checked the earlier A/B preparation example explicitly. The previous hidden event-counter problem does not arise for this specified record law.

## 4. Does the interaction select one outcome?

The feedback exponential is diagonal and unitary. It preserves the magnitudes of all amplitudes. Removing the monitoring factors while retaining those phase kicks leaves the branch weights unchanged, whatever the realized signals. This isolates the amplitude-changing part of the specified model; it is not a proposed physical switch that automatically preserves the rest of its dynamics.

For a binary monitored record initially weighted p, with an initially independent probe, conditioning on the integrated A record gives

\[
\log\frac{p_r}{1-p_r}=\log\frac{p}{1-p}+\frac{2r_A}{S_A}.
\]

The record distribution is the Gaussian mixture p*N(t,S_A*t)+(1-p)*N(-t,S_A*t). Consequently E[p_r]=p. With continued QND monitoring, p_r converges almost surely to 0 or 1, with those initial probabilities. The code uses this exact mixture to sample the stipulated law; sampling its component label does not independently derive the Born rule.

There is an important finite-time qualification. Every finite record has a nonzero Gaussian likelihood for both initial sectors, so an initially nonzero amplitude does not become exactly zero at finite time in this model. It becomes arbitrarily small asymptotically. The classical record is definite by postulate at each time. Thus this does not reproduce the earlier fair-jump model's exact finite-step absorption.

For p=0.2 and t/S_A=10, simulations put approximately 99.42% of runs above 99% confidence in one branch, while retaining mean p near 0.2. That is a quantified practical localization statement, not proof of exact finite-time elimination.

Postulating a stochastic fundamental law is a legitimate theoretical option. The audit result is narrower: the selected construction does not derive spontaneous localization from an independently specified gravitational cause.

## 5. A test that eliminates the unknown monitoring strengths

Define the local dephasing coefficients Gamma_A=4*C_A and Gamma_B=4*C_B. If the other mass is held in a definite Z sector, these are the exponential rates of visibility loss of each individual interferometer. They obey

\[
\Gamma_A\Gamma_B=
\frac1{4S_AS_B}+2g^2+4g^4S_AS_B\ \geq\ 4g^2.
\]

Equality holds when S_A*S_B=1/(4g^2). The symmetric minimum chooses S_A=S_B=1/(2|g|) and Gamma_A=Gamma_B=2|g|. This is a consequence of the chosen reciprocal protocol, not a bound on every possible classical-gravity theory.

For two reciprocal calibration runs with the same geometry, duration and model parameters, let V_A,V_B be the unconditioned visibility fractions and let Phi=2|g|t be the magnitude of the calibrated gravitational relative phase. Then

\[
\boxed{\sqrt{[-\ln V_A][-\ln V_B]}\ \geq\ |\Phi|.}
\]

At the symmetric minimum, accumulating one radian of this phase reduces each visibility to exp(-1), about 37%. If a future controlled experiment instead obtained one radian with both visibilities at 90%, it would violate this benchmark's inequality: the left side would be approximately 0.105, below 1. This is a hypothetical discriminator, not measured data.

The test assumes the interaction phase is genuinely attributed to the proposed gravitational coupling, the reciprocal runs use the same coupling/noise parameters, and the signals are averaged without additional record-conditioned correction. Independent ordinary dephasing reduces visibility further and does not invalidate the lower bound. Uncontrolled coherent forces or a different protocol require a fresh analysis.

The symmetric 37% example must not be advertised as an individual visibility bound for asymmetric monitoring: one mass can lose less visibility while the other loses more. The product inequality is the applicable statement.

## 6. Force noise and heating

To interpret a mechanical force, explicitly extend the probe coordinate to a continuous position X_B. The A record controls a potential proportional to f*X_B, with f=K_N*a the magnitude of half the branch-dependent force difference. Its stochastic momentum increment has variance rate

\[
\frac{d\,\mathrm{Var}(P_B)_{\rm feedback}}{dt}=f^2S_A.
\]

The monitoring-only dephasing rate of A is Gamma_A,mon=1/(2S_A). Therefore

\[
\Gamma_{A,\rm mon}\,
\frac{d\,\mathrm{Var}(P_B)_{\rm feedback}}{dt}
=\frac{f^2}{2}=\frac{(\Delta F)^2}{8}.
\]

This equation uses the momentum **variance growth rate**, not a spectral-density convention or half that rate. It cleanly exposes the noise/disturbance trade-off. Other noise terms add in the reciprocal model.

With monitoring of X_B/b, the probe's total momentum variance rate in this continuous extension is

\[
D_{P_B}=\frac{\hbar^2}{4b^2S_B}+f^2S_A,
\qquad \dot E_{B,\rm noise}=\frac{D_{P_B}}{2m_B}.
\]

The heating expression belongs to the continuous mechanical extension, not to a literal two-level system with no momentum operator. It describes noise injection before friction, cooling or other energy exchange is added. Dissipative extensions of gravity-through-feedback models already exist and cannot be dismissed by this nondissipative heating calculation. [Di Bartolomeo, Carlesso and Bassi, Gravity as a classical channel and its dissipative generalization (2021)](https://arxiv.org/abs/2106.13305).

A dimensional illustration uses m_A=m_B=1e-14 kg, a=b=1 micrometre and R=100 micrometres. At the symmetric minimum:

| Quantity | Calculated value |
| --- | ---: |
| g=lambda/hbar | 1.26578e-4 s^-1 |
| Each local dephasing rate | 2.53157e-4 s^-1 |
| Time for visibility to fall to 1/e | 3,950 s |
| Half the probe force difference | 1.33486e-32 N |
| Probe noise heating in the continuous extension | 7.03853e-47 W |

These are stipulated effective centers and separations, not a validated apparatus. The tiny heating number is not a claim that a current instrument can detect it. Applying the protocol to actual extended bodies requires a justified microscopic coupling and is precisely where known many-particle extensions encounter problems.

## 7. What was established and what remains

Established for this specified benchmark: reciprocal influence, a normalized and consistent classical-record law, full joint-state evolution, asymptotic localization, unchanged weights under feedback alone, and explicit interference/force-noise consequences. These calculations reproduce and specialize known monitoring/feedback physics.

Not established: a gravitational origin of the stochastic monitoring law; exact finite-time elimination; a viable universal mass-density theory; an experimentally observed collapse signature; a new theorem or a refutation of the cited authors.

The physical research gap is now explicit. A further candidate must either accept a definite stochastic classical signal as fundamental and defend its full observable dynamics, or explain how that signal and its probabilities arise from additional physics. Merely attaching gravity to a pre-existing selector does not resolve that gap. This audit does not select between all possible collapse, hidden-variable, or other replacement theories.

## Reproducibility

Run `python3 check_gravity_feedback.py` with NumPy and SciPy. Results are in `gravity_feedback_checks.json`.

* Nine exact finite-time kernels checked against independent 64-node Gaussian Kraus integration; maximum entry error 4.45e-16. Positivity errors were within floating-point precision.
* Ninety random complex joint states, including spectator dimensions, checked for normalization, output positivity and feedback-only population preservation.
* Equivalent-preparation record densities checked at 101 points; maximum difference 5.56e-17.
* 600,000 conditional localization samples checked against the stipulated record law and conserved mean weight; deviations within 1.34 Monte Carlo standard errors.
* The reciprocal dephasing product checked over 2,601 noise pairs and at its exact symmetric minimum.
* 800,000 Gaussian impulse samples checked against the analytic variance law.

The code verifies the mathematics under its assumptions. It provides no laboratory evidence.
