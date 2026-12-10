# Claim 1, sub-question (a), continuum analog: every regular continuous conditioned dilation admits a current-derived guidance law

Analysis run, 3 December 2026 (Jett, continuum run, directed by Calvin).
Companion to [claim1-tw-subquestion-a.md](claim1-tw-subquestion-a.md)
(the discrete closure, pass 10), [claim1-tw-linearity.md](claim1-tw-linearity.md)
(the (b) obstruction, pass 7), [continuum-markov-bridge.md](continuum-markov-bridge.md)
(the memoryless/memory split, PR #15), and OPEN-ITEMS.md item 2.

## The question

Tilloy–Wiseman §6.5 ask whether every consistent law for local-beable
statistics can be formulated with guiding laws derived from a quantum
probability current — "or, in the discrete case, transition rates derived
from quantum mechanical transition probabilities". Pass 10 settled the
discrete case: every finite-dimensional, discrete-event conditioned
dilation admits Bell jump rates. This file settles the continuum analog
of (a) — a continuous ancilla and a general measurement — in the scope
where the current flow is a theorem. The fully general statement stays
open at exactly two named points (§5), and the reverse inclusion as a
whole still fails in the continuum, because (b) is a genuine obstruction
(pass 7). Nothing here changes that.

## 1. The regular scope — stated first, so the closure means something

A continuous conditioned dilation is **regular** when:

- (i) the bath admits a configuration representation: a choice of
  commuting "position" observables with a joint spectral measure, so the
  joint wavefunction is a function Ψ(q) on a configuration space. For a
  bosonic field this is the field-configuration (functional Schrödinger)
  representation; for particles it is ordinary position.
- (ii) the joint Hamiltonian generates a probability current J on that
  configuration space whose flow exists for |Ψ|²-almost all initial
  configurations — the velocity field v = J/|Ψ|² is singular only on a
  null set of trajectories.

Where (ii) is a theorem, not an assumption:

- **Schrödinger operators** (particles, Coulomb-type potentials):
  Berndl, Dürr, Goldstein, Peruzzi & Zanghì, "On the global existence
  of Bohmian mechanics", *Commun. Math. Phys.* 173, 647–673 (1995),
  arXiv:quant-ph/9503013 — for a large class of potentials the
  singularities of the velocity field and infinity are not reached in
  finite time for typical initial values; the conditions are tied to the
  self-adjointness of the Hamiltonian. Teufel & Tumulka, "Simple proof
  for global existence of Bohmian trajectories", *Commun. Math. Phys.*
  258, 349–365 (2005), DOI 10.1007/s00220-005-1302-0,
  arXiv:math-ph/0406030 — a shorter proof, extended to spin, magnetic
  fields and Dirac wavefunctions, with conditions on the current vector
  field sufficient for almost-sure global existence. Almost-sure global
  existence gives equivariance of the |Ψ|² distributions as a
  by-product.
- **Free bosonic fields and Bell-type QFT models**: Dürr, Goldstein,
  Tumulka & Zanghì, "Bohmian mechanics and quantum field theory",
  *Phys. Rev. Lett.* 93, 090402 (2004), arXiv:quant-ph/0303156, and
  "Bell-type quantum field theories", *J. Phys. A* 38, R1–R43 (2005),
  DOI 10.1088/0305-4470/38/4/R01, arXiv:quant-ph/0407116 — the
  |Ψ|²-distributed Markov process (deterministic flow plus jumps where
  the Hamiltonian has a jump part) is constructed for free fields and
  for Hamiltonians with a specified jump structure. The general theory
  of the jump rates is Dürr, Goldstein, Tumulka & Zanghì, "Quantum
  Hamiltonians and stochastic jumps", *Commun. Math. Phys.* 254,
  129–166 (2005), arXiv:quant-ph/0303056.

Where (ii) is **not** a theorem: a general interacting field
Hamiltonian. The Bell-type QFT program is a framework with exhibited
models, not a theorem that every Hamiltonian admits a |Ψ|²-distributed
current flow. That is gap 1 (§5), and it is the precise point where
this closure stops.

The regular scope is not a toy restriction: it contains the cases TW
themselves care about — Schrödinger particles, free bosonic baths, and
the Markovian limit in which TW §6.3 say their construction "still
works". What it excludes is the fully general statement for arbitrary
interacting fields.

## 2. The construction

Take a regular continuous conditioned dilation: system S, hidden bath
(field) A, joint unitary evolution, the record read off a continuous
measurement of A, the realized state the record-conditioned state (the
stochastic Schrödinger equation solution). Build the Tilloy–Wiseman
representation as follows — the same five steps as the discrete case
(pass 10), with Bell jumps replaced by the current flow.

1. **Beable.** The hidden variable is the bath configuration φ in its
   configuration representation, plus the system configuration and the
   configuration y of the measurement pointer (every continuous
   instrument has a Naimark dilation: a unitary coupling to a pointer
   plus a projective read-out of the pointer, so the pointer is part of
   the beable exactly as the ancilla pointer values were in the
   discrete case). The record at time t is a functional of the beable
   trajectory: the homodyne current is a linear functional of the field
   configuration (TW §2, §5.5: the noise is a linear functional of the
   bath hidden variables, invertible by a Fourier-type transform); the
   photon-count record is the jump times of the number beable. A
   general record functional is a function of the beable trajectory,
   exactly as TW's noise is a function of the bath configuration.
2. **Dynamics: current-derived guidance.** The beable flows along the
   velocity field v = J/|Ψ|² derived from the joint wavefunction's
   probability current (ℏ = 1), with Bell jump rates where the
   Hamiltonian has a jump part (Dürr et al. 2005, *Commun. Math.
   Phys.*). Where the flow exists — the regular scope — it is the
   continuum analog of the discrete Bell rates, and TW §6.5 frame the
   question in exactly these terms ("guiding laws for the velocity of
   beables directly derived from a quantum mechanical probability
   current"). The nodes, where |Ψ|² = 0 and v is singular, are the
   continuum form of the discrete case's tan → ∞ caveat: the flow
   exists for |Ψ|²-almost all initial configurations (Berndl et al.;
   Teufel & Tumulka), and the set of trajectories reaching a node in
   finite time is null.
3. **Record statistics match.** The flow is *equivariant*: if the
   beable distribution is |Ψ(t)|² at one time, the continuity equation
   keeps it |Ψ(t)|² at all times (checks A–B below). The measurement
   interaction correlates the pointer beable with the measured
   observable — the pointer wave packets separate, so the branch with
   the wrong pointer value has zero amplitude at the read-out — and the
   pointer beable at that time *is* the measurement outcome, with Born
   probability. This is the standard Bohmian measurement argument; the
   general form is Dürr, Goldstein & Zanghì, "Quantum equilibrium and
   the role of operators as observables in quantum theory", *J. Stat.
   Phys.* 116, 959–1055 (2004). Chaining over time, the joint law of
   the continuous record is the record law of the conditioned dilation:
   the diffusive record is the homodyne/heterodyne current (Barchielli
   & Gregoratti 2009, below), the jump record is the counting process.
   The conditional state given the beable is the *conditional
   wavefunction* ψ^Y(x_S) = Ψ(x_S, Y)/‖·‖ — and that is exactly the
   stochastic Schrödinger equation solution: Gambetta & Wiseman,
   "Interpretation of non-Markovian stochastic Schrödinger equations as
   a hidden-variable theory", *Phys. Rev. A* 68, 062104 (2003),
   DOI 10.1103/PhysRevA.68.062104 (TW ref. [14]) — the non-Markovian
   SSE is the conditional wavefunction given the bath's hidden
   variables. For a coarse or non-invertible record functional the
   record-conditioned state is mixed while the conditional wavefunction
   is pure: the same refinement as in the discrete case, and the same
   refinement inside TW's own construction — see §4, which is where
   (b) bites.
4. **Conditional state matches.** As in the discrete case, for a sharp
   (invertible, linear) record the conditional wavefunction equals the
   record-conditioned state; for a coarse record it refines it. The
   reverse inclusion, as TW pose it, is about the *law for local-beable
   statistics* (the record statistics), and that law is reproduced
   exactly in both cases.
5. **Axioms inherited.** A0/A5 hold because the beable process is
   Markovian given Ψ(t), and Ψ(t) depends only on past interventions;
   instrument choices enter as inputs, never as functions of the noise.
   R holds because reading a beable does not disturb the process — the
   record is the actual configuration.

**Remark: adaptive strategies.** As in the discrete case, the
construction runs conditionally on the realized past: the Hamiltonian
during an interval depends on the past record, which is a function of
the past beable trajectory, so the process stays Markovian given the
trajectory.

**Remark: non-uniqueness.** The configuration representation is a
choice (position vs. momentum vs. quadrature representation of the
bath), and different choices give different beable processes with the
same record statistics, all equivariant. Sub-question (a) asks for
existence, and existence is what is shown — in the regular scope.

## 3. The discrete-to-continuum bridge

The repeated-interaction (collision-model) picture is the bridge, and
its unitary side is a theorem: Attal & Pautrat, "From repeated to
continuous quantum interactions", *Ann. Henri Poincaré* 7, 59–104
(2006), DOI 10.1007/s00023-005-0242-8, arXiv:math-ph/0311002 — the
h → 0 limit of repeated interactions with a chain of exterior systems
is a quantum Langevin equation on a continuous field of exterior
systems, with three time scales (normal regime, weak coupling, low
density); any Lindblad generator arises as the limit of completely
positive maps. The Hudson–Parthasarathy quantum stochastic calculus
(R. L. Hudson & K. R. Parthasarathy, "Quantum Itô's formula and
stochastic evolutions", *Commun. Math. Phys.* 93, 301–323 (1984),
DOI 10.1007/BF01258530) is the limit's language: unitary QSDEs on the
boson Fock space, with the Fock space's Guichardet picture making the
noise a configuration (a finite set of points in time — the jump
record's natural home).

What the bridge does to the discrete (a) construction: at each step of
size h, pass 10's construction applies exactly — Bell jump rates on
the pointer registers. In the weak-coupling scaling the two record
types emerge from the *same* jump process (check E): measuring the
pointer in the X basis gives a diffusive record whose scaled cumulative
sum is a Wiener process with drift 2g⟨σ_z⟩, while the pointer's Z
beable flips with probability g²h per step — a Poisson process of rate
g² in the limit. The diffusive (homodyne/heterodyne) and jump
(photon-counting) unravelings are the two faces of one beable process,
and the diffusive SSE itself is Gisin & Percival's quantum state
diffusion (N. Gisin & I. C. Percival, *J. Phys. A* 25, 5677–5691
(1992), DOI 10.1088/0305-4470/25/21/023) — a continuous, stochastic,
nonlinear equation for a pure state whose mean reproduces the master
equation — which Wiseman showed is the heterodyne quantum trajectory.
The continuous measurement theory that supplies the record-resolved
conditional dynamics is Barchielli & Gregoratti, *Quantum Trajectories
and Measurements in Continuous Time: The Diffusive Case*, Lect. Notes
Phys. 782 (Springer, 2009), DOI 10.1007/978-3-642-01298-3: the
stochastic Schrödinger equation is the a-posteriori state, and the
theory gives the distribution of the measurement output.

What is **not** shown here is the convergence of the beable processes
themselves as h → 0 — Attal–Pautrat prove convergence of the unitary
dynamics, not of the associated Bell-jump processes. Check E verifies
the scaling mechanism (the diffusive drift, the Wiener variance, the
Poisson rate) in the repeated weak-measurement model; the convergence
theorem is gap 2 (§5) and is the limit step PR #15 named as open.

## 4. The readability distinction — what (a)'s closure does and does not buy

The TW record is a functional of the hidden bath configuration. For a
**memoryless (Markovian)** bath that functional is a readable
measurement record — the homodyne current — and the construction above
is a measurement procedure as well as a hidden-variable theory. For a
**non-Markovian** bath it is not, and the published record on this
point is a dispute with a concession:

- Wiseman & Gambetta, "Pure-state quantum trajectories for general
  non-Markovian systems do not exist", *Phys. Rev. Lett.* 101, 140401
  (2008), DOI 10.1103/PhysRevLett.101.140401, arXiv:0806.3101: the
  solution of the non-Markovian SSE at any particular time can be
  interpreted as a conditioned state, but joining up these solutions as
  a trajectory creates a fiction — there is no continuous measurement
  whose record is the SSE's noise.
- Diósi, "Non-Markovian continuous quantum measurement of retarded
  observables", *Phys. Rev. Lett.* 100, 080401 (2008), arXiv:0710.5489
  (with Erratum, *Phys. Rev. Lett.* 101, 149902 (2008)): the
  trajectories *are* true single-system trajectories — of a *retarded*
  functional, with delay and retrodiction — but the concession is
  explicit: the given continuous measurement schemes cannot yield pure
  state trajectories, only mixed-state ones, because the continuous
  readout cannot provide sufficient information for a pure state.

Two consequences, stated carefully because they are easy to blur:

- (a)'s closure is about the TW *formulation*, not about measurement
  procedures. The beable trajectory is real (it is the hidden
  configuration); the fiction Wiseman–Gambetta identify is interpreting
  the SSE's noise as a *measurement record*. The construction in §2
  does not make that claim: it conditions on the hidden configuration,
  which is Gambetta–Wiseman 2003, and which Wiseman–Gambetta 2008
  leave standing ("the solution ... at any particular time can be
  interpreted as a conditioned state").
- Readability (R2) is a separate, strictly stronger demand than (a),
  and it fails exactly where PR #15 says it does: for baths with
  memory. The TW representation's record is a beable functional, not in
  general a readable record. Diósi's delayed/retarded reading is the
  measurement-side salvage, and it gives *mixed* conditional states —
  which is the same phenomenon as pass 7's (b) obstruction (a
  non-invertible record gives mixed conditional states), seen from the
  measurement side. So (a) closing does not restore readability, and
  the (b) obstruction and the Wiseman–Gambetta/Diósi dispute are two
  views of one fact: coarse records mix.

## 5. Machine checks (own calculation, not repo code)

Script: `hidden_files/continuum-run/checks_continuum.py` (sympy 1.12
symbolic, exact fractions where applicable, mpmath for one Gaussian
integral). 19 checks, all pass, including two sabotage controls.

- **A — free Gaussian packet, continuity equation.** ℏ = m = 1.
  ρ(x,t) = (2πs(t)²)^(−1/2) exp(−(x−p₀t)²/2s(t)²),
  s(t)² = σ₀² + t²/4σ₀²; Bohmian velocity
  v(x,t) = p₀ + (x−p₀t)t/(4σ₀⁴+t²). The continuity equation
  ∂ρ/∂t + ∂(ρv)/∂x = 0 holds identically (symbolic), and the Bohmian
  trajectory x(t) = p₀t + x₀√(1+t²/4σ₀⁴) obeys dx/dt = v(x(t),t)
  (symbolic). Numeric spot check of the residual at a point: < 10⁻¹².
  This is equivariance for the continuous flow — the mechanism §2
  step 3 runs on.
- **B — pass-7 oscillator wavefunction, continuity holds where (b)
  fails.** ψ(x,t) = e^(−x²/2)(1 + x e^(−it)) (ℏ = m = ω = 1),
  ρ = e^(−x²)(1 + 2x cos t + x²),
  v = −sin t/(x² + 2x cos t + 1). The continuity equation holds
  identically (symbolic) — so (a)'s guidance law exists in the very
  example where (b) is obstructed. The (b) numbers are recomputed as a
  cross-check: at t = π/4, r = 1, ṙ = −0.4142 at x = +1 vs +2.4142 at
  x = −1 — same record value, different record velocities, so no closed
  velocity law for r exists, while the velocity law for x exists. The
  two sub-questions come apart in one example.
- **C — Gaussian Bayes: the posterior is the conditional state's
  density, and the record-averaged posterior is the prior.** Prior
  Q ~ N(μ₀, σ²), record y = Q + ε, ε ~ N(0, σ_ε²). Completing the
  square (symbolic): the posterior is N(μ_post, σ_post²) with
  μ_post = (σ_ε²μ₀ + σ²y)/(σ²+σ_ε²),
  σ_post² = σ²σ_ε²/(σ²+σ_ε²), and the remainder is exactly the
  y-marginal exponent −(y−μ₀)²/2(σ²+σ_ε²). The record-averaged
  posterior variance is σ_post² + (σ²/(σ²+σ_ε²))²(σ²+σ_ε²) = σ²
  (symbolic) — the averaged conditional density is the Born density.
  Numeric full integral at (μ₀, σ, σ_ε, q) = (0.3, 1.2, 0.7, 0.5):
  E_y[p(q|y)] = 0.32786643008494992 vs prior 0.32786643008494998.
  This is the one-time-slice form of §2 step 3–4: the record
  statistics match, and the conditional state is the conditional
  wavefunction's density. The continuous-time form is the filtering
  equation (Barchielli–Gregoratti 2009).
- **D — controls.** Halving the Bohmian velocity leaves a nonzero
  continuity residual (−0.00478 at the sampled point): the check can
  fail, and does. A wrong posterior (no variance reduction) leaves an
  averaged variance σ²(2σ²+σ_ε²)/(σ²+σ_ε²) ≠ σ²: the averaging check
  can fail, and does.
- **E — diffusive scaling of the repeated weak measurement (the
  bridge's mechanism).** System qubit α|0⟩+β|1⟩, pointer |0⟩,
  U = exp(−iθ σ_z^S ⊗ σ_y^A), θ = g√dt, pointer read in the X basis.
  P(±) = ½[1 ± ⟨σ_z⟩ sin 2θ] (exact); series:
  P(+) = ½ + g⟨σ_z⟩√dt − (2/3)g³⟨σ_z⟩dt^{3/2} + O(dt^{5/2}).
  Record increment r = ±1: E[r] = ⟨σ_z⟩ sin(2g√dt); the scaled
  cumulative record √dt·Σr over T/dt steps has mean → 2g⟨σ_z⟩T and
  variance → T — a Wiener process with drift (the homodyne record).
  Pointer-Z flip probability per step: sin²(g√dt) = g²dt + O(dt²) —
  a Poisson process of rate g² (the jump record). One jump process,
  two record faces.

**Caveat recorded, not hidden.** Check C is the one-time-slice form
of the record/conditional-state matching; the continuous-time form
(the filtering equation and the record law over an interval) is cited
to Barchielli–Gregoratti, not re-derived. Check E verifies the
scaling mechanism of the bridge, not the convergence of the beable
processes as h → 0. Both gaps are named in §6, not hidden.

## 6. Verdict

Sub-question (a) is **closed in the continuum in the regular scope**:
every regular continuous conditioned dilation — bath with a
configuration representation, joint Hamiltonian generating a
well-defined probability-current flow — admits a Tilloy–Wiseman-class
formulation: the beable is the bath (+pointer) configuration, the
dynamics is the current-derived guidance law (flow plus Bell jumps
where the Hamiltonian has a jump part), the record is a functional of
the beable trajectory, and the conditional state is the conditional
wavefunction, i.e. the SSE solution. The mechanism is machine-checked
exactly (19 checks: continuity/equivariance for the free Gaussian and
for pass 7's oscillator, Gaussian-Bayes record matching, sabotage
controls, diffusive scaling).

What remains is precise, and it is two points, not a fog:

- **Gap 1 — flow existence for general interacting fields.** The
  construction assumes the current flow exists. That is a theorem for
  Schrödinger operators (Berndl et al. 1995; Teufel & Tumulka 2005)
  and for the Bell-type QFT models Dürr et al. exhibit (2004, 2005);
  for a general interacting field Hamiltonian it is open. Outside the
  regular scope, (a) is open.
- **Gap 2 — convergence of the beable processes.** Attal–Pautrat prove
  the unitary dynamics converges as h → 0; the convergence of the
  associated Bell-jump beable processes to the continuous flow is not
  proved. Check E verifies the scaling; the theorem is open.

And the reverse inclusion as a whole **still fails in the continuum**,
because (b) is a genuine obstruction (pass 7, claim1-tw-linearity.md):
a non-invertible record functional like r = x² has no closed velocity
guidance law and gives mixed conditional states, while TW's record is
an invertible linear functional giving pure ones. (a) closing does not
touch (b). So Claim 1's iff does not extend to the continuum — now
for exactly one reason, (b), instead of two. The statement file's §1
"What is not proved", §4 named gap, and §6 question 3 are updated to
record the scope split.

## References (all verified)

- J. S. Bell, "Beables for quantum field theory", CERN-TH.4035/84
  (1984); *Phys. Rep.* 137, 49–54 (1986). (Verified pass 7/10.)
- K. Berndl, D. Dürr, S. Goldstein, G. Peruzzi & N. Zanghì, "On the
  global existence of Bohmian mechanics", *Commun. Math. Phys.* 173,
  647–673 (1995), arXiv:quant-ph/9503013. Flow existence for
  Schrödinger operators. (Verified this run.)
- S. Teufel & R. Tumulka, "Simple proof for global existence of
  Bohmian trajectories", *Commun. Math. Phys.* 258, 349–365 (2005),
  DOI 10.1007/s00220-005-1302-0, arXiv:math-ph/0406030. Current-field
  conditions sufficient for almost-sure global existence. (Verified
  this run.)
- D. Dürr, S. Goldstein, R. Tumulka & N. Zanghì, "Bohmian mechanics
  and quantum field theory", *Phys. Rev. Lett.* 93, 090402 (2004),
  arXiv:quant-ph/0303156; "Bell-type quantum field theories",
  *J. Phys. A* 38, R1–R43 (2005), DOI 10.1088/0305-4470/38/4/R01,
  arXiv:quant-ph/0407116; "Quantum Hamiltonians and stochastic jumps",
  *Commun. Math. Phys.* 254, 129–166 (2005), arXiv:quant-ph/0303056.
  (Verified pass 10.)
- D. Dürr, S. Goldstein & N. Zanghì, "Quantum equilibrium and the role
  of operators as observables in quantum theory", *J. Stat. Phys.*
  116, 959–1055 (2004). (Verified pass 10.)
- J. Gambetta & H. M. Wiseman, "Interpretation of non-Markovian
  stochastic Schrödinger equations as a hidden-variable theory",
  *Phys. Rev. A* 68, 062104 (2003), DOI 10.1103/PhysRevA.68.062104.
  The SSE is the conditional wavefunction. (Verified pass 5/7.)
- H. M. Wiseman & J. M. Gambetta, "Pure-state quantum trajectories
  for general non-Markovian systems do not exist", *Phys. Rev. Lett.*
  101, 140401 (2008), DOI 10.1103/PhysRevLett.101.140401,
  arXiv:0806.3101. The NMSSE trajectory as a measurement record is a
  fiction; the conditioned state at each time is real. (Verified this
  run.)
- L. Diósi, "Non-Markovian continuous quantum measurement of retarded
  observables", *Phys. Rev. Lett.* 100, 080401 (2008),
  arXiv:0710.5489; Erratum, *Phys. Rev. Lett.* 101, 149902 (2008).
  True single-system trajectories of a retarded functional, with delay
  and retrodiction; generically mixed-state. (Verified this run.)
- A. Barchielli & M. Gregoratti, *Quantum Trajectories and
  Measurements in Continuous Time: The Diffusive Case*, Lect. Notes
  Phys. 782 (Springer, 2009), DOI 10.1007/978-3-642-01298-3. The
  diffusive SSE as the a-posteriori state; the measurement-output
  distribution. (Verified this run.)
- R. L. Hudson & K. R. Parthasarathy, "Quantum Itô's formula and
  stochastic evolutions", *Commun. Math. Phys.* 93, 301–323 (1984),
  DOI 10.1007/BF01258530. Quantum stochastic calculus; unitary QSDEs.
  (Verified this run.)
- S. Attal & Y. Pautrat, "From repeated to continuous quantum
  interactions", *Ann. Henri Poincaré* 7, 59–104 (2006),
  DOI 10.1007/s00023-005-0242-8, arXiv:math-ph/0311002. Repeated
  interactions → quantum Langevin equation; three time scales.
  (Verified this run.)
- N. Gisin & I. C. Percival, "The quantum-state diffusion model
  applied to open systems", *J. Phys. A* 25, 5677–5691 (1992),
  DOI 10.1088/0305-4470/25/21/023. The diffusive SSE. (Verified this
  run.)
- A. Tilloy & H. M. Wiseman, "Non-Markovian wave-function collapse
  models are Bohmian-like theories in disguise", *Quantum* 5, 594
  (2021), DOI 10.22331/q-2021-11-29-594, arXiv:2105.06115v3. §2
  (invertible linear map), §5.5 (dictionary), §6.3 (Markovian limit),
  §6.5 (the open question). (Verified pass 5.)
