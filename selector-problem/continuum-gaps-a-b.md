# Item 1's remainder: (a)'s two gaps and (b) — pass 25, 8 December 2026

Item 1 (the continuum limit) had, after passes 23–24, exactly three
pieces left: (a)'s two gaps — (1) flow existence for general
interacting fields, (2) convergence of the discrete Bell-jump beable
processes as h → 0 — and (b), the obstruction. This note settles what
can be settled about each of the three. Nothing here is a new result
about nature: gap 2 splits in half (one half closes on prior art),
gap 1 stays open with its barrier named, and (b) is sharpened from an
example into an exact if-and-only-if criterion.

Update — pass 37, 9 December 2026: literature-watch additions below
(gap 1: the Yang–Mills existence assessment; gap 2: the nearest
existing results, stated against the missing theorem). No verdict
changes: gap 1 stays open, gap 2's beable half stays open.

## Gap 1 — flow existence for general interacting fields: still open

The (a)-closure in the continuum run assumes the probability-current
flow exists. That is a theorem for Schrödinger operators (Berndl et
al. 1995; Teufel & Tumulka 2005) and for the Bell-type QFT models
Dürr et al. exhibit (2004, 2005). For a general interacting field
Hamiltonian it is open, and the literature search this pass
(December 2026) found nothing that moves it. The reason is visible in
the qualifier Dürr et al. themselves put on their construction: "for
more or less any *regularized* quantum field theory there is a
corresponding theory of particle motion" (Dürr, Goldstein, Tumulka &
Zanghì, *Phys. Rev. Lett.* 93, 090402 (2004), abstract). The
construction needs a regularized Hamiltonian with finite jump rates —
the finiteness condition is Dürr et al., "Quantum Hamiltonians and
stochastic jumps", *Commun. Math. Phys.* 254, 129–166 (2005), §4.1 —
and the global-existence question is left open there (§4.3) and in
"Bell-type quantum field theories", *J. Phys. A* 38, R1–R43 (2005),
§6.6.

Two facts pin the barrier down:

1. There is no Bohmian-flow result even for the interacting field
   theories that *have* been constructed rigorously. The rigorous
   interacting Hamiltonians live in superrenormalizable models
   (φ⁴₂, φ⁴₃, Yukawa₂ — Glimm–Jaffe constructive field theory), and
   no flow-existence theorem for any of them was found.
2. In four dimensions, whether an interacting φ⁴ theory exists at all
   is still open: Ragin, "Could four-dimensional φ⁴ theory exist
   beyond the usual triviality arguments?", arXiv:2610.12672 (Oct
   2026): "The interacting finite-N family remains open." There is no
   Hamiltonian to define a flow on.

## Gap 1, update — December 2026: the existence side moves for pure Yang–Mills (pass 37, 9 December 2026)

Gap 1's barrier has two parts: (i) no Bohmian-flow theorem even for
rigorously constructed interacting models, (ii) in 4D, whether an
interacting theory exists at all. Part (ii) has moved for pure
Yang–Mills. OpenAI submitted a Lean formalization of a pure
Yang–Mills existence construction on 28 October 2026, and the
Yang–Mills group (chaired by David Gross; assessment prepared by
Michael R. Douglas, Arthur Jaffe, Ron Nissim, Fred Rajasekaran,
approved by the entire group) issued "Validation of the OpenAI
Yang–Mills construction" on 10 November 2026 (assessment-1.pdf,
repo yang-mills-group/YM; Lean sources in
yang-mills-group/OpenAI-YM-20261028). The judgment, quoted: "In our
judgment the submission proves that a relativistic quantum field
theory satisfying the Wightman axioms can be constructed as a scaling
limit of four-dimensional Wilson lattice gauge theory for any simple
compact gauge group. It does not prove that the infinite-volume limit
is unique or that there is a mass gap." The construction builds
continuum correlation functions as a scaling limit at fixed physical
volume; the infinite-volume step goes along a convergent subsequence.

Caveats, all load-bearing: it is a preliminary group assessment, not
peer review; the assessment says of itself "We do not claim to fully
understand the proof yet"; uniqueness, universality and the mass gap
remain open; a second OpenAI submission dated 4 November 2026 is
unassessed — do not conflate it with the 10 November assessment of
the 28 October submission. On 25 November 2026 the committee
released the remaining OpenAI materials for public examination and
withheld endorsement pending review: the original test was too weak
to identify Yang–Mills theory, the construction passed the group's
stronger tests, and earlier work underlying the construction had
received insufficient credit (ai.qft.org Wilson-limit page: first
published 20 Nov 2026, scientific update 26 Nov 2026). The OpenAI
science-blog Standard-Model extension claim (Craig, 15 Nov 2026 —
the YM existence proof supplying the missing piece for a continuum
limit of a candidate lattice Standard Model) is OpenAI's claim only;
the committee statement covers pure Yang–Mills, and no independent
expert statement on the extension was found.

What it means for gap 1: part (ii) has moved for pure YM — there is
now a candidate rigorous interacting 4D QFT object, if the
assessment holds up. Part (i) is completely untouched: no flow
theorem for this construction, and the construction is a
correlation-function / Wightman object, not a Hamiltonian with a
current flow. Gap 1 stays open; for pure YM the flow question is now
the whole of gap 1.

Adjacent routes, none gap-moving (literature watch):

- Yannick Meurice, "Roadmap for proving the Yang–Mills gap with the
  Tensor Renormalization Group", arXiv:2612.06189 (3 Dec 2026): a
  roadmap, not a proof. TRG gives an exact coarse-graining /
  transfer-matrix reformulation; the gap would be established by
  showing partition-function (Fisher) zeros do not pinch the real
  axis at infinite volume. First practical step proposed: numerical
  TRG tests for the 2D O(3) model, then SU(2). The paper is explicit
  that maintaining the gap at arbitrarily small coupling and infinite
  volume, and reaching a continuum limit, is "a more difficult task".
  Cites the 10 Nov assessment.
- Hexagon 2610.00341, v7 (4 Nov 2026): v7 adds §XIII (labels of the
  blocks, islands of bad blocks, obstructions to the remaining routes,
  effective action across one scale) and §§X F–X S, and proves by hand
  every constant v6 took from computer certificates. The abstract
  still states: "The estimate along the whole tuning remains open."
  The paper states it does not prove the cube estimate along the whole
  continuum tuning or the existence of a nontrivial continuum limit,
  so it does not solve the Clay Millennium problem. Citation
  correction: 2610.00341 is Hexagon's own preprint number, NOT an
  arXiv ID — arXiv:2610.00341 is an unrelated CS paper — cite
  hexagonmath.org/2610.00341. Formalization now at
  github.com/anaxia-research/4Y-M (was creelie/4Y-M; the hexagon
  landing page's formalization link is stale), release v4.37.0
  (Zenodo doi:10.5281/zenodo.23992883). Still conditional, still
  unvetted.
- Bhattacharjee et al., "Proof of the Yang–Mills Mass Gap from a
  Finite-Volume Bound", preprints.org 202611.1282, v4 (8 Dec 2026):
  the mass gap follows from one inequality (bound (P)) on partition
  functions of two finite tori at one physical scale; the inequality
  is proved only at strong coupling (β_W ≤ 0.3626) and remains open
  above it. The continuum mass gap is not proved.
- The Stapleton cluster (Dec 1–5, 2026, Zenodo): a one-person
  Lean-formalized YM-bounds program producing several items a week,
  e.g. doi:10.5281/zenodo.24879615 — exact infinite-volume brackets
  P_3(β) at β ∈ {0.5, …, 6.0}, 31/31 Lean theorems, 0 sorry, with the
  honest boundary stated in the abstract itself: "fixed lattice
  spacing a > 0; proving a strictly positive continuum mass gap
  (a → 0) remains open." None of it is vetted, none of it takes the
  continuum limit, and every item states that boundary itself.

What would close gap 1: a global-existence theorem for the current
flow of an interacting QFT Hamiltonian (not a regularized
approximant), or a proof that the regularized Bell-type flows converge
as the cutoff is removed. Failure looks like this: if the
cutoff-removed limit has no flow (jump rates diverging, no
equivariant process), then (a) stays open outside the regular scope
and the repo's (a)-closure is exactly the regularized case — which is
what it already claims to be.

## Gap 2 — convergence of the Bell-jump beable processes: split in half

Attal–Pautrat prove the *unitary* dynamics converges as h → 0. The
question was whether the *beable* processes converge too. The answer
splits: the state half and the record half are closed by prior art;
the beable half is still open, and is now stated precisely enough to
be attacked.

**Closed — the state half.** Clément Pellegrini proved that the
discrete quantum trajectories — the conditional-state Markov chains
produced by repeated interactions plus measurement — converge in
distribution to the Belavkin stochastic Schrödinger equations:
- the diffusive case, "Existence, uniqueness and approximation of a
  stochastic Schrödinger equation: the diffusive case", *Ann.
  Probab.* 36, 2332–2353 (2008), arXiv:0709.1703 (existence and
  uniqueness of the diffusive Belavkin equation, plus approximation by
  repeated quantum interaction models; the convergence uses
  Kurtz–Protter weak convergence of stochastic integrals);
- the jump (Poisson) case, "Existence, uniqueness and approximation
  for stochastic Schrödinger equation: the Poisson case",
  arXiv:0709.3713 (random-measure formulation; existence and
  uniqueness of weak solutions; the discrete trajectories converge to
  the jump Belavkin equation).

So the conditional-state process has its h → 0 limit as a theorem, in
both the diffusive and the jump regimes. The record half is closed
inside the same theorems: the driving noise of the discrete
trajectories converges to the Wiener / Poisson noise of the Belavkin
equations. Recent extension: Jacquier, Kardaras & Viot,
"Stochastic limits of Quantum repeated measurements",
arXiv:2512.11462 (Dec 2025) — repeated interactions converge to
Volterra stochastic differential equations, i.e. the memory case.

**Still open — the beable half.** No theorem was found that the
Bell-jump *beable* process — the configuration trajectory guided by
the conditional wavefunction — converges in law on path space to the
continuous guidance flow. It does not follow from Pellegrini, for
three reasons: (i) Pellegrini's object is the conditional-*state*
process, not the configuration process; (ii) the map from conditional
wavefunction to guidance flow is singular at nodes, so convergence of
the state process does not imply convergence of the beable process
driven by it; (iii) the limit object itself — the continuous flow —
is exactly gap 1's missing theorem. Gaps 1 and 2 interlock: gap 2's
beable limit needs gap 1's flow to exist as the limit object.

**The nearest existing results — and why none of them is the missing
theorem (pass 37, 9 December 2026).** The missing theorem is about
the *joint* (conditional state, beable configuration) process in the
repeated-interaction limit. Six adjacent results were checked; each
misses it on a different axis, and the note records them so the
"missing theorem" is stated against the nearest existing work:

- *Colin 2008 — the closest beable-convergence theorem.* S. Colin,
  "The continuum limit of the Bell model", arXiv:quant-ph/0301119
  (1 Feb 2008). Bell's lattice model — a stochastic jump process on
  fermion-number-density configurations — becomes *deterministic* in
  the continuum limit (lattice spacing a → 0), under the assumption
  the universe's state is obtained from the positronic sea (all
  positron states occupied) by creating a finite number of negative
  charges. Worked in 1+1 with staggered fermions; the author claims
  the 3D extension is straightforward and that the continuum model can
  also be established directly. It shows the *pattern* is provable in
  at least one QFT setting, which supports the plausibility of gap 2's
  missing theorem in the regular scope. Why it is not the missing
  theorem: different limit (a → 0 at fixed time-continuous dynamics,
  not h → 0 of a discrete-time repeated-interaction process);
  different beable (fermion number density, not the configuration
  guided by the conditional wavefunction); free-fermion sector only,
  fixed fermion number, under a state assumption about the universe.
- *The two-continuum nuance.* Colin's limit is not *the* continuum
  generalization of Bell's model — it is one of two (W. Struyve,
  "Pilot-wave approaches to quantum field theory", *J. Phys.: Conf.
  Ser.* 306, 012047 (2011)): (1) Dürr et al. (2002–2005): stochastic,
  particle creation/annihilation; (2) Colin (2003, 2004), Colin &
  Struyve (2007): deterministic, Dirac-sea picture, fixed particle
  number. The two differ exactly on the point gap 2 cares about
  (stochastic jumps vs deterministic flow). The TW beable limit would
  be a *third* distinct limit (h → 0 of a discrete-time
  repeated-interaction process, conditional wavefunction as guide), not
  an instance of either.
- *Colin & Struyve 2007 — deterministic continuum model with a
  cut-off.* S. Colin & W. Struyve, "A Dirac sea pilot-wave model for
  quantum field theory", arXiv:quant-ph/0701085v2 (3 Jul 2007),
  *J. Phys. A* 40, 7309 (2007). Deterministic pilot-wave model taking
  the Dirac sea seriously; particle trajectories for all fermions
  including the sea; applies in the fermion-number superselected
  regime; cut-off regularization studied; "a possible continuum
  generalization of a lattice model by Bell." A continuum-side
  construction with a cut-off — not a convergence theorem for the Bell
  jump processes as h → 0, and no bridge to the repeated-interaction
  (Belavkin) limit.
- *Struyve 2007 — the beable set is a choice.* W. Struyve, "A
  minimalist pilot-wave model for quantum electrodynamics",
  arXiv:0707.3487v2 (21 Dec 2007). Beables introduced only for the
  bosonic degrees of freedom (field beables for the EM field, as in
  Bohm's free-EM model); no beables for the fermionic degrees of
  freedom — sufficient to reproduce the quantum predictions. The
  beable *set* itself is a choice: a model can be complete while
  leaving whole degrees of freedom unbeabled. The TW beable (bath +
  pointer configuration) is likewise a partial-beable choice, and
  gap 2's question is about convergence of *that* beable process, not
  about whether a beable ontology exists at all.
- *Georgii & Tumulka 2004 — the lattice-side existence anchor.*
  H.-O. Georgii & R. Tumulka, "Global existence of Bell's
  time-inhomogeneous jump process for lattice quantum field theory",
  arXiv:math/0312294; *Markov Processes Relat. Fields* 11, 1–18
  (2005). Existence of a unique jump process for all times, under
  suitable assumptions on the Hamiltonian or the initial state vector
  Ψ₀; the proof of non-explosion takes advantage of the special role
  of the |Ψ_t|² distribution (unbounded jump rates favour global
  existence rather than preventing it). The process whose convergence
  is at issue exists on the lattice — but existence on the lattice is
  not convergence as h → 0.
- *Vink 2017 — the bosonic lattice side, worked out.* J. C. Vink,
  "Particle Trajectories for Quantum Field Theory",
  arXiv:1711.09240 (28 Nov 2017). Elaborates Bell's formulation with
  full technical detail for a bosonic lattice QFT; explicit
  (stochastic) trajectories for massive and massless particles,
  creation/annihilation included. Lattice trajectories only — says
  nothing about continuum-limit convergence of the beable processes.
  The bosonic counterpart to Colin's fermionic continuum analysis;
  confirms the lattice side is worked out while the limit is not.
- *Gluza & Kosek 2026 — discrete time first, not a limit.* M. Gluza
  & J. Kosek, "Pilot-wave quantum theory in discrete space and time
  and the principle of least action", arXiv:1606.02883 (revised
  24 Aug 2026). A pilot-wave model on a lattice configuration space
  in discrete time: the configuration follows a |Ψ|²-distributed
  Markov chain whose stochastic matrices are chosen by a discrete
  least-action principle (framed as optimal transport);
  stochasticity minimized; double-slit example for a single massive
  particle. The paper itself notes that a genuine analog of Bell's
  process does not exist in discrete time, and builds a replacement
  rather than a limit. A discrete-time-first construction — the
  opposite direction from the missing theorem.

No theorem bridges the two limits: no paper found connects Bell's
lattice jump process to the repeated-interaction / Attal–Pautrat
limit, and no beable-process convergence theorem for interacting
fields was found (tenth search angle, 9 December 2026).

What would close gap 2: a weak-convergence theorem for the *joint*
process (conditional state, beable configuration) in the
repeated-interaction limit, in the regular scope where the flow
exists. Failure looks like this: if the beable process has no limit,
or a different limit object than the guidance flow (e.g. the jump
rates' scaling produces extra diffusion that the flow does not have),
then the discrete and continuous Tilloy–Wiseman formulations are not
the same theory in the limit, and (a)'s continuum closure would need
a separate beable-side argument. Check E in the continuum run
verified the scaling mechanism (diffusive drift, Wiener variance,
Poisson rate), not the theorem; that stands.

### Restricted counted-detector result, 10 December 2026

For a fixed finite configuration graph, diagonal count probes give a proved [joint continuum limit of the conditional wave, Bell configuration and detector record](../research/2026-12-outcome-selection/counted-detector-continuum.md). The proof controls near-node intensity by Born weighting and includes first-click times and labels. The derivation addresses the time-step limit for this counted model. General conditional guidance in an interacting field, simultaneous spatial cutoff removal, and the choice of the underlying configuration law remain open.

The [one-dimensional spatial extension](../research/2026-12-outcome-selection/spatial-counted-detector.md) removes the position mesh after the time-cell limit for a Dirichlet box with smooth diagonal sensors. It gives joint conditional-wave, position and marked-clock convergence, with uniform position recovery under a full-support condition. It also exhibits a different equivariant spatial limit with identical first-count statistics. This is an iterated limit in one spatial dimension.

A [smooth periodic extension](../research/2026-12-outcome-selection/multidimensional-counted-detector.md) gives the simultaneous time-step and spatial mesh limit in every fixed finite configuration dimension. It bounds the probability of visiting low-density regions by the variation of the logarithmic density along the actual path.

The [Coulomb extension](../research/2026-12-outcome-selection/coulomb-counted-detector.md) admits fixed finite particle number, genuine inverse-distance poles and smooth count probes constant near collision sets. It proves joint convergence by controlling the Born-weighted drift in \(L^1\). Two different continuum position laws give the same full public count record in this class. Cutoff-free interacting fields and empirical selection among competing trajectory laws remain open.

## (b) — the fiber-constancy criterion

Pass 7's obstruction was an example: for the record r = x² on one
bath oscillator, with ψ(x, t) = e^{−x²/2}(1 + x e^{−it}), ṙ takes
different values at the two preimages (at t = π/4, r = 1: ṙ = −0.4142
at x = +1 vs +2.4142 at x = −1), so no closed velocity guidance law
for r exists. The example is now a criterion.

**Lemma (fiber constancy).** Let x(t) follow the guidance law
ẋ = v_ψ(x, t) with v_ψ = j_ψ/ρ_ψ, and let r(t) = g(x(t)) for smooth
g. Then ṙ = ∇g(x)·v_ψ(x, t) by the chain rule. A closed guidance law
ṙ = F(r, t) exists **iff** ∇g·v_ψ is constant on each fiber g⁻¹(r)
(for all r in the range, all t). Proof: (⇒) if F exists, ṙ at any two
preimages of r both equal F(r, t); (⇐) define F(r, t) as the common
fiber value. (Existence as a function is what is claimed; smoothness
of F is a further regularity question.)

**Consequence: (b) is ψ-dependent, not g-dependent.** The same record
admits a closed law for some wavefunctions and not others:

- *Positive case (check B1).* For the symmetric wavefunction
  ψ_sym(x, t) = e^{−x²/2}(1 + x²e^{−it}) the velocity field is odd,
  so 2x·v(x, t) is even and hence constant on the fibers {±√r} of
  g(x) = x²: the diagnostic D(t) = ṙ(+1, t) − ṙ(−1, t) is
  identically 0, and at t = π/4 both preimages give
  ṙ = 2 − 2√2. The record x² *does* admit a closed guidance law
  here.
- *Negative case (check B2).* For pass 7's ψ the diagnostic is
  D = 2√2 ≠ 0 at t = π/4 (ṙ = 1 − √2 vs 1 + √2, the exact forms of
  −0.4142 and +2.4142). No closed law exists for that ψ.
- *Time-dependence control (check B3).* Pass 7's ψ is real at t = 0,
  so v ≡ 0 and D(0) = 0: the obstruction switches on with time; the
  diagnostic is genuine, not vacuous.
- *Injective records (check B4).* For g(x) = x³ the fibers are
  singletons, so fiber-constancy holds vacuously — any injective
  record admits a closed law (the fiber condition is empty).
- *Sabotage control (check B5).* Adding an odd perturbation
  ε·x·e^{−it} to the symmetric ψ makes D nonzero exactly in
  proportion to the asymmetry: D(0, t) ≡ 0, D(1, π/4) =
  (12 + 2√2)/17 ≠ 0.

Exact checks in `claim1_tw_b_exact.py`, B0–B5 ALL PASS (symbolic).
B0 proves the current formula used throughout: for
ψ = e^{−x²/2}(1 + q(x)e^{−it}), j = −e^{−x²} sin(t) q′(x) for
generic q.

The second half of (b) stands unchanged: a non-invertible record
gives mixed conditional states, while TW's invertible linear record
(TW §2, Fourier-type transform) gives pure ones. What changes is the
first half: the obstruction is no longer "r = x² has no closed law"
but "a record admits a closed law iff the current-projected velocity
is fiber-constant — which depends on ψ". The reverse inclusion still
fails in the continuum for exactly one reason, (b); now (b) itself
has an exact if-and-only-if form. A record that is injective always
admits a law; a non-injective record admits one exactly for the
wavefunctions whose velocity field respects its fibers.

## References (all verified this pass)

- C. Pellegrini, "Existence, uniqueness and approximation of a
  stochastic Schrödinger equation: the diffusive case", *Ann.
  Probab.* 36, 2332–2353 (2008), arXiv:0709.1703. Abstract read;
  theorem statement (existence, uniqueness, approximation by
  repeated quantum interactions) verified from the full text.
- C. Pellegrini, "Existence, uniqueness and approximation for
  stochastic Schrödinger equation: the Poisson case",
  arXiv:0709.3713. Abstract read (random-measure formulation;
  discrete trajectories converge to the jump Belavkin equation).
- A. Jacquier, K. Kardaras & A. Viot, "Stochastic limits of Quantum
  repeated measurements", arXiv:2512.11462 (submitted 12 Dec 2025).
  Abstract read (repeated interactions → Volterra SDEs).
- D. Dürr, S. Goldstein, R. Tumulka & N. Zanghì, "Bohmian mechanics
  and quantum field theory", *Phys. Rev. Lett.* 93, 090402 (2004),
  arXiv:quant-ph/0303156. "For more or less any regularized quantum
  field theory" — already cited in the repo; the *regularized*
  qualifier is the new point here.
- D. Dürr, S. Goldstein, R. Tumulka & N. Zanghì, "Quantum
  Hamiltonians and stochastic jumps", *Commun. Math. Phys.* 254,
  129–166 (2005), arXiv:quant-ph/0303056, §4.1 (finiteness
  condition) and §4.3 (global existence left open). Already cited in
  the repo.
- A. Ragin, "Could four-dimensional φ⁴ theory exist beyond the usual
  triviality arguments?", arXiv:2610.12672 (Oct 2026). Abstract read
  ("The interacting finite-N family remains open").

Pass 37 additions (all verified 9 December 2026):

- S. Colin, "The continuum limit of the Bell model",
  arXiv:quant-ph/0301119 (1 Feb 2008). Abstract + introduction read
  (full text via archive.org copy); the closest beable-convergence
  theorem; different limit (a → 0, not h → 0) and different beable.
- S. Colin & W. Struyve, "A Dirac sea pilot-wave model for quantum
  field theory", arXiv:quant-ph/0701085v2 (3 Jul 2007), *J. Phys. A*
  40, 7309 (2007), DOI 10.1088/1751-8113/40/26/015. Abstract read.
- W. Struyve, "Pilot-wave approaches to quantum field theory",
  *J. Phys.: Conf. Ser.* 306, 012047 (2011),
  doi:10.1088/1742-6596/306/1/012047. Abstract read; frames the two
  continuum generalizations of Bell's lattice model.
- W. Struyve, "A minimalist pilot-wave model for quantum
  electrodynamics", arXiv:0707.3487v2 (21 Dec 2007). Abstract +
  introduction read.
- H.-O. Georgii & R. Tumulka, "Global existence of Bell's
  time-inhomogeneous jump process for lattice quantum field theory",
  arXiv:math/0312294; *Markov Processes Relat. Fields* 11, 1–18
  (2005). Abstract + introduction read (arXiv record + full text).
- J. C. Vink, "Particle Trajectories for Quantum Field Theory",
  arXiv:1711.09240 (28 Nov 2017). Abstract read.
- M. Gluza & J. Kosek, "Pilot-wave quantum theory in discrete space
  and time and the principle of least action", arXiv:1606.02883
  (revised 24 Aug 2026). Abstract + §§I–III read.
- Yang–Mills group, "Validation of the OpenAI Yang–Mills
  construction", 10 Nov 2026 (assessment-1.pdf, repo
  yang-mills-group/YM). Assessment text read; ai.qft.org Wilson-limit
  page (https://ai.qft.org/research/wilson-limit-yang-mills/)
  re-read 9 Dec 2026 (first published 20 Nov 2026, scientific update
  26 Nov 2026). Existence judged proved; uniqueness and mass gap
  open; second (4 Nov) submission unassessed.
- Y. Meurice, "Roadmap for proving the Yang–Mills gap with the
  Tensor Renormalization Group", arXiv:2612.06189 (3 Dec 2026).
  Abstract + introduction read.
- Hexagon, 2610.00341, v7 (4 Nov 2026),
  https://hexagonmath.org/2610.00341 (NOT an arXiv ID).
  Landing page + abstract read; formalization
  github.com/anaxia-research/4Y-M, release v4.37.0 (Zenodo
  doi:10.5281/zenodo.23992883).
- D. Stapleton, "Direct Infinite-Volume (L = ∞) 4D SU(3) Yang-Mills
  Bounds Inside the Crossover Canyon (β in [0.5, 6.0]) via Exact
  Finite-N=3 Makeenko-Migdal Loop Equations, Osterwalder-Schrader
  Reflection Positivity, and Rational Cholesky SOS Dual Certificates
  in Pure Seeded Omega and Lean 4", Zenodo, 5 Dec 2026,
  doi:10.5281/zenodo.24879615. Abstract read via OpenAlex search
  result (the Zenodo record page returned HTTP 403 on fetch).
- Bhattacharjee et al., "Proof of the Yang–Mills Mass Gap from a
  Finite-Volume Bound", preprints.org 202611.1282, v4 (8 Dec 2026).
  Abstract read.
