# Gravity, event timing, and the fair-collapse rule

5 September 2026. Mathematical working note; no human review, novelty claim or experimental validation.

## In plain language

Gravity could supply a proposed timescale: alternatives that place more mass in different places could collapse faster. That idea is already well developed in gravity-related collapse research. Adding such a clock to our previous rule does not explain why its particular random transfers occur.

We did establish a more precise result for our rule. The previous preparation-dependent prediction can be removed by making the random events occur at a particular state-dependent speed. The individual state still ends with one outcome. Its average behavior then becomes exactly ordinary dephasing at a specified rate: loss of interference without a change in the two outcome populations.

That creates a useful distinction. Experiments on the quantum system could test the proposed extra dephasing rate, but could not identify this particular hidden sequence of jumps over other realizations with the same average dynamics and the same intervention rules. A hypothetical device that reveals the hidden event times would change that conclusion and requires its own physical theory.

This is a conditional repair of a toy model, not a physical explanation of measurement. The hidden events, their specially chosen speed, the preferred alternatives and the gravitational coupling have not been derived from a common mechanism.

## 1. What the literature already supplies

The Diósi–Penrose program connects collapse times to a gravitational energy associated with differing mass distributions. Donadi and colleagues performed an underground radiation test and excluded the particular natural parameter-free version they examined. Their analysis found a 95% lower bound R0 > 0.54e-10 m on that model's mass-density cutoff. This does not exclude every gravity-related collapse model. [Underground test of gravity-related wave function collapse, Nature Physics 17, 74–78 (2021)](https://arxiv.org/html/2111.13490v1).

The noise spectrum matters: Vinante and Ulbricht explain that the radiation constraint assumes white noise extending to X-ray frequencies, and examine heating-based constraints using different experimental conditions. A rate estimate alone does not specify this spectrum. [Gravity-related collapse of the wave function and spontaneous heating: revisiting the experimental bounds (2021)](https://arxiv.org/abs/2109.14980).

There is also recent work beyond mass density. Pietsch, Petruzziello and Plenio's May 2026 preprint introduces mass-current and rotational channels in a classical–quantum hybrid framework motivated by linearized gravity. It leaves noise correlators to be specified and further tested. Thus adding rotation or mass current would not by itself be a new research direction. Its full mathematical validity has not been audited here. [A post-Newtonian Gravitational Collapse Model from Linearized Gravity](https://arxiv.org/html/2605.12172v1).

The nonuniqueness of stochastic paths producing a given master equation is established research, including state-dependent constructions. Our clock calculation belongs in that context; its exact priority has not been established. [Chruściński et al., How to design quantum-jump trajectories via distinct master equation representations (2022)](https://arxiv.org/abs/2009.11312); [Settimo et al., Generalized Rate Operator Quantum Jumps via Realization-Dependent Transformations (2024)](https://arxiv.org/html/2402.12445v1).

## 2. A definite gravity-inspired clock to test

Take two fixed, orthogonal record sectors P0 and P1, with specified mass profiles mu0(x) and mu1(x). These are branch profiles, not the probability-weighted average mass density. Define, by convention for this note,

\[
E_G=\frac G2\int d^3x\,d^3y\,
\frac{[\mu_0(x)-\mu_1(x)][\mu_0(y)-\mu_1(y)]}{|x-y|},
\qquad \gamma=E_G/\hbar.
\]

The energy is nonnegative for these smooth profiles, as follows from the positive Fourier kernel 4*pi/k^2. Using gamma as a frequency is a phenomenological choice, not a derivation of a stochastic law from Einstein's equations.

For translated Gaussian densities of total mass m and coordinate standard deviation sigma, separated by d,

\[
E_G=Gm^2\left[\frac1{\sqrt\pi\sigma}-\frac{\operatorname{erf}(d/(2\sigma))}{d}\right].
\]

At d=0 the continuous limit is zero. At small d, E_G = G*m^2*d^2/(12*sqrt(pi)*sigma^3) plus higher powers; at large d the energy tends to G*m^2/(sqrt(pi)*sigma). The code independently checks the formula using its Fourier integral.

Numerical examples below are stipulated smooth densities, not actual experimental devices. The orthogonality of the record sectors is a separate assumption: two overlapping Gaussian center-of-mass wavefunctions cannot simply be declared orthogonal. Additional records may distinguish sectors while contributing identical mass profiles.

| Mass (kg) | Gaussian width and displacement (m) | gamma (s^-1) | 1/gamma |
| --- | --- | ---: | ---: |
| 1e-17 | sigma = d = 1e-7 | 2.76509e-5 | 36,165 s |
| 1e-15 | sigma = d = 1e-6 | 0.0276509 | 36.165 s |
| 1e-12 | sigma = d = 1e-5 | 2,765.09 | 0.00036165 s |

Normalization warning for comparisons: Eq. (2) of Donadi et al. uses an energy 8*pi times the energy defined here for the same translated profiles. These illustrative numbers do not reproduce that paper's convention or its nuclear regularization. Its cutoff bound cannot be imported into this finite two-sector model, whose position dynamics and radiation have not been defined. Nor does omission of radiation from this model establish that it physically avoids the bound.

If both sectors have identical mass profiles, this clock has gamma=0 and produces no collapse. A mass-only mechanism would then require amplification into different spatial records to select those alternatives. This is a limitation of the specified coupling, not a theorem that gravity can never distinguish such states.

## 3. Why attaching a constant clock is insufficient

Recall the previous full-state update, for p=||P1 Psi||^2 and d_p=min(p,1-p): choose a fresh fair sign, set p'=p +/- d_p, and rescale the two projected branches to their new weights. Endpoints remain unchanged.

One averaged jump preserves each diagonal density-matrix block and multiplies both off-diagonal blocks by

\[
c(p)=\sqrt{\frac{1-2a}{2(1-a)}},\qquad a=\min(p,1-p).
\]

For a state-independent event rate nu, the instantaneous coherence decay is nu*[1-c(p)]. This depends on p. Substituting a gravity-inspired constant nu=gamma leaves that dependence intact. The previous 71.0% versus 61.0% prediction at gamma*t=1 remains valid for that original constant-clock model.

## 4. Exact compensated clock

Instead postulate the state-dependent event hazard

\[
\boxed{\nu(p)=\frac{\gamma}{1-c(p)}}.
\]

Waiting times are exponential at the current hazard, and the hazard is recomputed after every jump. They do not form a homogeneous Poisson process. The sign at each event remains a fresh independent fair draw. The pure state is constant between events in this calculation.

Write J(Psi) for the average density matrix immediately after one event. For every pure joint state, including states entangled with arbitrary spectators,

\[
\nu(p)[J(\Psi)-|\Psi\rangle\langle\Psi|]
=\gamma\big(P_0\rho P_0+P_1\rho P_1-\rho\big).
\]

This follows because the diagonal-block difference is zero and nu(p)*(c(p)-1)=-gamma on each off-diagonal block. Linearity of the right-hand side closes the ensemble evolution:

\[
\frac{d\bar\rho}{dt}=\gamma(P_0\bar\rho P_0+P_1\bar\rho P_1-\bar\rho).
\]

Thus the exact fixed-time map is

\[
\bar\rho(t)=P_0\rho(0)P_0+P_1\rho(0)P_1+
e^{-\gamma t}[P_0\rho(0)P_1+P_1\rho(0)P_0].
\]

This is the ordinary completely positive dephasing channel, with Lindblad operators sqrt(gamma)*P0 and sqrt(gamma)*P1. The particular hidden trajectory rule is an unraveling of this channel.

For interior states, gamma <= nu(p) < (2+sqrt(2))*gamma, so the hazard is bounded and cannot cause infinitely many events in finite time. The embedded sequence of weight jumps is unchanged: it reaches an endpoint almost surely with the original Born probabilities, and E[number of steps] <= 2. For fixed gamma>0, E[completion time] <= 2/gamma. Absorbed states can have their events switched off because their quantum state never changes.

These claims assume fixed sectors and no competing noncommuting Hamiltonian during reduction. A fixed, state-independent Hamiltonian can be added to the averaged generator, but permanent absorption is no longer guaranteed when it repopulates sectors. Arbitrary state-dependent gamma or changing branch profiles can spoil the closure and require a new calculation.

The clock formula is the unique choice within this specified pure-jump family that gives the specified constant coherence decay gamma for every interior p. It is not uniquely required by physics, and it was designed to enforce the desired average behavior.

## 5. Same quantum readout, different hidden event records

Use the earlier preparations: A is a 50/50 mixture of sqrt(.9)|0>+sqrt(.1)|1> and its reflected state; B is an 80/20 mixture of |+X> and |-X>. Both begin at rho=[[.5,.3],[.3,.5]]. Their quantum readouts under the compensated clock now agree exactly:

\[
P_A(+X,t)=P_B(+X,t)=\tfrac12+0.3e^{-\gamma t}.
\]

At gamma*t=1 both give 0.6103638. This repairs the former fixed-time preparation dependence for the modified law; it does not retract the earlier calculation for the different, constant-clock law.

However, A begins with nu=3*gamma and B begins with nu=gamma. Before the first event the state does not change, so

\[
P_A(N_t=0)=e^{-3\gamma t},\qquad P_B(N_t=0)=e^{-\gamma t}.
\]

At gamma*t=1 these are 4.9787% and 36.7879%. If an independent physical counter could reveal those events without changing the stipulated dynamics, it would expose preparation dependence again. Such a counter has not been supplied.

This cannot simply be labeled an ordinary quantum measurement record: a standard instrument assigns each record probability linearly in the input density matrix, whereas the above probabilities differ for the same density matrix. Under the usual steering and readout assumptions a readable record would therefore reintroduce the signaling issue. This is a conditional consequence, not an automatic veto on every alternative theory. A nonstandard reader or spacetime law would need explicit dynamics.

With the event record inaccessible, the joint-state channel and any sequence of ordinary quantum interventions have the same probabilities as the corresponding Markovian dephasing description, provided those intervention rules are stipulated. This claim does not cover access to a proposed underlying field or all possible microscopic environments. It also does not independently explain the occurrence of the intervention outcomes.

## 6. What this says about a physical mechanism

Even successful measurement of gamma would not prove that these fair jumps are real. A different example, projection to P0 or P1 at constant rate gamma with Born-distributed outcomes, has the same averaged generator. Ordinary phase noise can also produce that generator. These realizations make different claims about the individual state while agreeing on the specified unobserved-event quantum statistics.

Gravity has therefore supplied a candidate scale and a spatial distinction, but not evidence for the fair jump mechanism or its compensating hazard. Genuine additional content would require a specified coupling to a physical field, a complete account of that field's observables and backreaction, and a derivation of its experimentally distinguishable consequences. The finite two-sector model does not determine heating, radiation, relativistic consistency, or many-outcome branch selection.

Research decision: retain the compensated model as a mathematical benchmark. Do not advertise its specially chosen rate as a discovered law. The next physical calculation should concern a field-plus-matter model with specified observable records; further arbitrary changes to the jump probabilities or rate would not fill the causal gap.

## 7. Reproducibility

Run `python3 check_gravity_clock.py` with NumPy and SciPy. Output: `gravity_clock_checks.json`.

* Exact generator identity checked on 160 random complex joint states in dimensions 2, 4, 8 and 16; maximum numerical error 2.82e-15.
* 1,080,000 continuous-time trajectories across two ensembles and three durations checked against the exact quantum readouts and no-event probabilities. Quantum readout estimates were within 2.74 Monte Carlo standard errors of theory.
* 500,000 completion trajectories across five initial weights checked: endpoint frequencies within 1.91 binomial standard deviations of their starting weights, with finite completion in every simulated run.
* Gaussian gravity energy independently checked against Fourier quadrature at five separation ratios, with small-separation and coincident-profile limits checked.

The numerical checks validate the implementation against the stated mathematical results. They do not establish that nature implements the model.
