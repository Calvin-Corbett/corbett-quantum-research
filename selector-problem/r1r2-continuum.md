# R1/R2 in continuous time — Belavkin nondemolition is the translation, and the granularity clause closes

Analysis run, 7 December 2026 (Jett, pass 23).
Companion to [claim1-tw-subquestion-a-continuum.md](claim1-tw-subquestion-a-continuum.md)
(the (a) closure in the regular scope), [claim1-tw-linearity.md](claim1-tw-linearity.md)
(the (b) obstruction), [continuum-markov-bridge.md](continuum-markov-bridge.md),
OPEN-ITEMS.md items 1 and 3, and selector-statement-v3.md §4 named gaps.

## The question

Item 1 (the continuum limit) says the translation of this project's
axioms into continuous time is unattempted — the machinery exists
(Hudson–Parthasarathy, Attal–Pautrat, Barchielli–Gregoratti,
Wiseman–Milburn, Tilloy–Diósi), but no one has translated R1/R2 and
the event-locality conditions into it and checked which of Claim 1,
Claim 2, and the comb machinery survive. Item 3 named R2's physical
content in discrete time (a QND observable, Braginsky–Vorontsov–Thorne
1980). The statement's named gaps list "Granularity restatement in
R1 — sketch-grade". This file does the R1/R2 translation, closes the
granularity gap, and records the survival verdicts. It does not touch
(a)'s two gaps (flow existence for general interacting fields;
convergence of the discrete Bell-jump beable processes) or the (b)
obstruction — those stand exactly as stated in
claim1-tw-subquestion-a-continuum.md §6.

## 1. R2 in continuous time is Belavkin nondemolition — two parts, both necessary

In continuous time the record is an output process Y(t) — a homodyne
current, a photon-count record — and the realized state is the
record-conditioned state, the stochastic Schrödinger equation
solution (the filtering equation). R2 says inserting the
record-reading instrument does not alter the multi-time statistics.
Translated, that is exactly Belavkin's nondemolition condition, in
two parts:

- **(a) Self-nondemolition of the output: [Y(s), Y(t)] = 0 for all
  s, t.** The output process must be a classical stochastic process
  with a joint law over any finite set of times. Without this there
  is no multi-time record statistics at all, so R2 has no content —
  the record does not exist as a classical object. In the
  Hudson–Parthasarathy / input–output setting the measured outputs
  are commuting linear combinations of output fields (homodyne
  quadratures, photon counts); the diffusive case is developed in
  Barchielli–Gregoratti 2009. A would-be reader monitoring
  non-commuting outputs has no joint record law: R2 fails at the
  first hurdle, not at the second.
- **(b) Nondemolition with respect to the system: j_t(X) ∈
  (Y_out_t)′.** Heisenberg-evolved system observables commute with
  all past observations — the conditional expectation
  π_t(X) = E[j_t(X) | Y_out_t] is well defined, and conditioning on
  the record does not disturb the statistics of the quantities being
  estimated. Belavkin's theorem, proved in the 1992 *J. Multivariate
  Anal.* paper, is that a quantum system is statistically predictable
  by a measurement procedure **if and only if** the observable
  process satisfies the nondemolition condition — "the requirement
  that past observations do not disturb the statistics of the
  quantity being estimated" (Belavkin 1992; see also Bouten, van
  Handel & James 2007 for the textbook statement, and
  Barchielli–Gregoratti 2009 for the diffusive filtering equation).

So the continuous-time form of R2 is: **the record is a
Belavkin-nondemolition output process** — self-commuting, and
commuting with future system observables. The discrete identification
in item 3 (R2 holds exactly when the record lives in a QND observable
for the dynamics) is the single-time instance of the same condition:
Braginsky et al.'s QND observable is one whose Heisenberg evolutions
commute with themselves at different times, which is (a)+(b) for a
single observable.

**Failure modes, stated exactly.** (a) fails: no joint law for the
record — there is nothing to read. (b) fails: the conditional state
(the SSE / filter) is not defined as a classical-record-conditioned
state, and reading demolishes the estimated quantity. The
continuous-time version of the R2-3 failure below is in the
literature: an external measurement intervention made on a system
during continuous monitoring perturbs the dynamics and shows up in
the readout (Gough 2019, arXiv:1904.06364 — a full analysis showing
the nondemolition principle is not actually violated by such
interventions, i.e. the disturbance is real and accounted for, not
absent). A selector whose records are not nondemolition outputs is
outside Claim 1 in continuous time, exactly as a selector whose
records cannot be read without disturbance is outside Claim 1 in
discrete time.

**Consequence for Claim 1's TW side (the repo's reading, not a
published theorem).** The Tilloy–Wiseman record is a functional of
the beable trajectory. In continuous time, for that record to be a
classical stochastic process at all — for the functional to have a
joint law over times — the output must satisfy (a). So R2-continuum
is a *precondition* for the TW representation to have a record, not
only load-bearing for the reconstruction: without a nondemolition
output there is no classical record for the beable trajectory to
carry. R2-continuum does not restore the iff: a nondemolition record
can still give mixed conditional states (non-Markovian baths,
Wiseman–Gambetta 2008; Diósi 2008), and (b) still obstructs it
(pass 7). R2-continuum is necessary for the reconstruction in the
continuum, not sufficient for the TW iff — consistent with the
verdict already recorded.

## 2. R1 granularity restatement — the sketch-grade gap closes

Discrete R1: instruments exist whose classical outcomes correlate
one-to-one with the theory's realized selections, "at the granularity
of the theory's own selection structure". In continuous time there is
no atomic selection event; the selection *is* the record process. The
granularity becomes the reader's integration time. Exact check R2-4
below, in the minimal repeated-interaction model (per-step signal
O(√dt), noise O(1)): the binned record S_n over n steps of size dt
has mean n·m·u and variance n(1 − m²u²), u = sin 2θ, m = ⟨σ_z⟩, so
SNR² = n·m²u²/(1 − m²u²). In the continuum limit u = sin(2g√(Δt/n))
and n·u² → 4g²Δt, hence SNR² → 4g²m²Δt. The selection is readable
only when

    Δt ≳ 1 / (4g²m²),

i.e. the reader must integrate for a finite time before the record
resolves the selection at all; a reader faster than that sees noise,
not selections. The upper bound is the system's own dynamical time:
the reader must also be fast enough not to merge distinct selections,
Δt ≪ τ_sys. So the granularity clause in continuous time is:

> **R1 holds at reader resolution Δt with 1/(4g²m²) ≲ Δt ≪ τ_sys,
> where the lower bound is the noise floor and the upper bound is the
> system's dynamical time.**

Attal–Pautrat's three time scales are the microscopic reason a single
event-time h is insufficient: the limit h → 0 "shows the necessity
for 3 different time scales in H", corresponding to "the normal
regime, the weak coupling limit and the low density limit"
(Attal–Pautrat 2006, abstract). The "granularity of the theory's own
selection structure" is the observation-time scale, distinct from the
interaction scale. **Caveat, recorded not hidden:** the toy has σ_z
conserved ([U, σ_z^S] = 0), so τ_sys = ∞ and only the lower bound is
exhibited; the upper bound Δt ≪ τ_sys is the general statement, not
checked here.

## 3. Exact checks — `r1r2_continuum_exact.py`

Minimal model: system qubit S in |ψ⟩ = a|0⟩ + b|1⟩ (a, b real,
a² + b² = 1), fresh pointer ancilla A_k in |0⟩ each step,
U = exp(−iθ σ_z^S ⊗ σ_y^{A_k}), pointer read in the X basis,
record r_k = ±1. The same model as the continuum file's check E
(diffusive scaling). All identities are polynomials in (a, b, c, s),
c = cos θ, s = sin θ, reduced modulo c² + s² = 1 and a² + b² = 1 —
exact, no floating point, no sampling. 8 checks, ALL PASS.

- **R2-1 — record observables commute.** [X_{A1}, X_{A2}] = 0 as an
  8×8 matrix, exactly. Discrete form of self-nondemolition (a): the
  two steps' records are jointly measurable, so a joint record law
  exists.
- **R2-2 — reading does not disturb the joint law.** The joint law
  computed with the step-1 pointer actually read (project, then step
  2) equals the joint law computed without reading it (evolve, then
  read both at the end), for all four (r1, r2) cells, and both equal
  the closed form P(r1,r2) = ¼[1 + (r1+r2)·m·u + r1·r2·u²],
  m = a² − b², u = sin 2θ. This is R2 holding in the discrete model:
  the pointer reader is a QND-matched reader. Marginal check
  (R2-2m): P(r1=+) = ½(1 + m·sin 2θ).
- **R2-3 — failure mode, exhibited not hypothesized.** Insert a
  projective σ_x measurement on S between the steps (outcomes
  averaged). Then P(r2=+) = ½ exactly, versus ½(1 + m·sin 2θ)
  without the intervention — difference (½)·m·sin 2θ. A reader that
  touches the system demolishes the selection's signature in the
  later record: R2 fails for that reader, exactly. The control fires:
  the check distinguishes the QND-matched reader (R2-2) from the
  system-touching one.
- **R2-4 — granularity.** (a) E[S_n] = n(2p−1), Var(S_n) = 4np(1−p)
  for the binned record, general n, via the moment-generating
  function (exact derivatives at 0). (b) With p = ½(1 + m·u):
  E[S_n] = n·m·u, Var(S_n) = n(1 − m²u²). (c) lim n·sin²(2g√(Δt/n))
  = 4g²Δt, so SNR² → 4g²m²Δt and SNR > 1 needs Δt ≳ 1/(4g²m²).
- **R2-5 — wrong-basis control.** Reading the pointer in the Z basis
  learns nothing: P(z1=0) = cos²θ, P(z1=1) = sin²θ, independent of
  (a, b). The reader must be matched to the interaction; "a reader
  exists" is not "any reader works". (The Z reader's record is
  uncorrelated with the selection — the same point as R2-2's
  converse: R1 requires the *right* instrument in the A2 class.)

The script is registered in `verify_all_exact.py` as a PROVED
(symbolic) entry.

## 4. Survival verdicts for item 1

- **Claim 1 — survives in the regular scope, iff still fails.**
  Conditioned-dilation form survives ((a) closed, continuum file
  §6); the iff fails in the continuum because of (b) (pass 7). New
  here: R2-continuum is a precondition for the TW side to have a
  record at all (§1), which sharpens but does not change the verdict.
- **Claim 2 — no continuous-time analog found; the question is now
  precise.** The deployment (BGNP's E_wedge as an axiom-independence
  witness) is a discrete channel. A continuous-time analog would be
  a continuous process that is causal but not localizable; no example
  was found in this pass. The language for stating one now exists —
  the continuous process tensor (§4, below) is where such an example
  would live — but no example is known, so the status stays
  "unknown", narrowed to a precise question. Not a substitute:
  Giacomini, Castro-Ruiz & Brukner (2016, *New J. Phys.* 18, 113026,
  arXiv:1510.06345) develop process matrices for
  continuous-variable systems, but about *indefinite causal order*
  (causal nonseparability), a different axis from
  causal-but-not-localizable. Do not cite it as the analog.
- **Comb machinery — survives in translated form; the repo's use is
  untranslated.** The discrete comb's continuous analog is the
  process tensor (Pollock, Rodríguez-Rosario, Frauenheim, Paternostro
  & Modi, *Phys. Rev. A* 97, 012127 (2018), arXiv:1512.00589 — "our
  framework closely resembles the quantum combs programme"). And the
  fully continuous version now exists: Wassner, Fuksa, Eisert &
  White, "An operational continuum limit of quantum combs",
  arXiv:2601.16974 (submitted 23 Jan 2026, v3 1 Oct 2026) — the
  discrete multi-partite Choi state becomes a vector in bosonic Fock
  space, "intrinsically and rigorously defined in the continuum",
  with continuous matrix product state representatives. So the
  triage's "comb machinery is fragile" is now half-answered: the
  machinery exists in continuous time. What is **not** done is
  translating the repo's specific use — record-resolved statistics as
  comb data feeding the reconstruction cascade (R2 → comb data →
  dilation) — into continuous-process-tensor language. That
  translation is the precise remaining piece of item 1's comb half.
  Note the scope: the continuous process tensor is a bosonic-field
  (Fock space) construction; the repo's finite-dimensional discrete
  setting maps onto it through the Attal–Pautrat limit, not directly.

**Item 1 status after this pass.** R1/R2 are translated; the
granularity gap is closed; Claim 1's verdict is unchanged and
sharpened; Claim 2's analog is unknown but precisely stated; the comb
machinery exists in continuous form and the repo's use of it is the
remaining translation. What is still open, exactly: (a) gap 1 (flow
existence for general interacting fields), (a) gap 2 (convergence of
the discrete Bell-jump beable processes as the step goes to zero),
(b) (the obstruction), and the cPT translation of the reconstruction
cascade.

## 5. Adjacent work noted, not adopted

- Sonderegger, "Released records: nondemolition relative to the
  accessible future as a criterion for quantum events" (Oct 2026,
  anchoredcausality.org) — an independent attempt that takes
  Belavkin's nondemolition principle as the carrier of actuality and
  defines *release* of a record as commutation with the system's
  physically accessible future. Non-peer-reviewed working paper on a
  personal site; not load-bearing here. Its "release" condition is
  stronger than nondemolition (it asks about the accessible future
  through every return path, including delayed and scrambled ones),
  and it is noted, not adopted: the repo needs nondemolition, not
  release, for R2.
- The R2-3 failure mode's continuous-time literature form is Gough
  2019 (above): external interventions during monitoring perturb the
  dynamics and appear in the readout.

## References (all verified this run unless marked)

- V. P. Belavkin, "Quantum stochastic calculus and quantum nonlinear
  filtering", *J. Multivariate Anal.* 42, 171–201 (1992),
  DOI 10.1016/0047-259X(92)90042-E, arXiv:math/0512362. The
  nondemolition output processes are characterized; the filtering
  equation is derived; "a quantum system is statistically predictable
  by a measurement procedure if and only if the observable process
  satisfies the nondemolition condition".
- L. Bouten, R. van Handel & M. R. James, "An introduction to quantum
  filtering", *SIAM J. Control Optim.* 46, 2199–2241 (2007),
  DOI 10.1137/060651239. Textbook statement of the nondemolition
  condition and the filtering equations.
- A. Barchielli & M. Gregoratti, *Quantum Trajectories and
  Measurements in Continuous Time*, Springer, 2009. (Verified pass 2
  Dec 2026; the diffusive SSE as the a-posteriori state.)
- S. Attal & Y. Pautrat, *Ann. Henri Poincaré* 7, 59–104 (2006),
  DOI 10.1007/s00023-005-0242-8, arXiv:math-ph/0311002. Abstract
  re-read this run: "the passage to the limit shows the necessity
  for 3 different time scales in H", "the three time scales
  correspond to the normal regime, the weak coupling limit and the low
  density limit". (Verified pass 2 Dec 2026.)
- F. A. Pollock, C. Rodríguez-Rosario, T. Frauenheim, M. Paternostro
  & K. Modi, "Non-Markovian quantum processes: complete framework and
  efficient characterization", *Phys. Rev. A* 97, 012127 (2018),
  DOI 10.1103/PhysRevA.97.012127, arXiv:1512.00589. The process
  tensor; "our framework closely resembles the quantum combs
  programme".
- C. Wassner, J. Fuksa, J. Eisert & G. A. L. White, "An operational
  continuum limit of quantum combs", arXiv:2601.16974 (v3, 1 Oct
  2026). Abstract read this run: the discrete multi-partite Choi
  matrix "becomes a vector in bosonic Fock space, which is
  intrinsically and rigorously defined in the continuum".
- F. Giacomini, E. Castro-Ruiz & C. Brukner, "Indefinite causal
  structures for continuous-variable systems", *New J. Phys.* 18,
  113026 (2016), DOI 10.1088/1367-2630/18/11/113026,
  arXiv:1510.06345. CV process matrices; indefinite causal order,
  not causal-but-not-localizable.
- J. E. Gough, "How to estimate past measurement interventions on a
  quantum system undergoing continuous monitoring",
  arXiv:1904.06364 (2019). Abstract read this run.
- K. Sonderegger, "Released records: nondemolition relative to the
  accessible future as a criterion for quantum events" (Oct 2026,
  anchoredcausality.org). Non-peer-reviewed working paper; adjacent
  only, flagged above.
- V. B. Braginsky, Y. I. Vorontsov & K. S. Thorne, "Quantum
  nondemolition measurements", *Science* 209, 547–557 (1980).
  (Verified pass 2 Dec 2026; item 3's QND identification.)
- H. M. Wiseman & J. M. Gambetta, *Phys. Rev. Lett.* 101, 140401
  (2008); L. Diósi, *Phys. Rev. Lett.* 100, 080401 (2008).
  (Verified continuum run; nondemolition records can give mixed
  conditional states.)
