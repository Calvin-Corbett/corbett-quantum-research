# Does "conditioned dilation" collapse to the Tilloy–Wiseman class?

Analysis pass, 2 December 2026 (Jett, pass 5), updated 3 December 2026
(pass 10). Tilloy & Wiseman 2021 read in full text (arXiv:2105.06115v3;
*Quantum* 5, 594 (2021)). Companion to OPEN-ITEMS.md item 2 and to *The
Selector Problem, Working Statement v3* §1 and §6. This file states the
gap precisely; pass 10 closes sub-question (a) in the repo's discrete
scope (see [claim1-tw-subquestion-a.md](claim1-tw-subquestion-a.md)) —
the gap now lives only in the continuum.

## The two classes

**Conditioned dilation (this repo, Claim 1, statement §1).** Under axioms
A0–A5 plus readability R, every selector is a *conditioned quantum
dilation* — quantum mechanics with hidden quantum parts: a system plus a
hidden quantum system, joint unitary evolution, the realized trajectory
obtained by conditioning on the hidden part's record (the record exists
by R1 and is readable without disturbance by R2). Proved in the
finite-dimensional, finite-event scope.

**Tilloy–Wiseman class (TW 2021, §§2, 5, 6.5).** A collapse model recast
as a Bohmian theory: the system plus a tailored bath of harmonic
oscillators; hidden variables are configuration variables of the bath
(linear combinations of oscillator positions and momenta) with
deterministic Bohmian guidance from the joint wavefunction; the collapse
stochastic wavefunction is exactly the system wavefunction conditioned on
the hidden variables (TW Eq. (2),
|ψ_x(t)⟩ ∝ ⟨x(t)|Ψ(t)⟩); the collapse noise is a *linear functional* of
the hidden variables (TW §5.5 dictionary); all randomness lies in the
initial conditions. Equivalently, in TW §6.5's own formulation of the
exhaustiveness question: laws for local-beable statistics formulated via
guiding laws for beable velocities derived from a quantum probability
current — or, in the discrete case, transition rates derived from quantum
transition probabilities. The precursor mapping is Gambetta & Wiseman,
"Interpretation of non-Markovian stochastic Schrödinger equations as a
hidden-variable theory", *Phys. Rev. A* 68, 062104 (2003),
DOI 10.1103/PhysRevA.68.062104 (TW ref. [14]).

## Inclusion TW ⊆ conditioned dilation: yes in the broad sense, with a scope caveat

TW Eq. (2) *is* conditioning the joint state on the hidden configuration
— a conditioned dilation with the hidden part being the bath and the
record being the hidden configuration. Every TW model is therefore a
conditioned dilation in the broad sense. Caveat: the repo's proved Claim 1
is finite-dimensional and discrete-event, while TW's bath is a continuum
of oscillators in continuous time. The inclusion does not literally sit
inside the repo's proved scope — stating it precisely needs the continuum
limit (OPEN-ITEMS item 1). The September literature audit already says
the cautious half of this: TW's construction "does not automatically
identify every conditioned dilation with their construction"
(`research/2026-09-catalog/artifacts/literature-audit/selector_literature_audit.md`).

## Reverse inclusion: open — it is TW's own §6.5 question, restated

The open direction is exactly the question TW pose in §6.5: "are there
consistent laws for statistics of local beables that cannot be formulated
using guiding laws for the velocity of beables directly derived from a
quantum mechanical probability current (or, in the discrete case,
transition rates derived from quantum mechanical transition
probabilities)?" In this repo's terms: can every conditioned dilation be
rewritten with hidden variables that (a) evolve by a guidance law derived
from a quantum probability current / transition probabilities, and (b)
make the record a linear functional of the hidden variables?

- **(a) is the crux.** A generic conditioned dilation conditions on a
  measurement outcome of the hidden ancilla — an arbitrary projective
  measurement, not necessarily a position-like one with a guidance
  equation. TW §6.5 notes the discrete analog exists — jump-dynamics of
  discrete hidden variables can define non-Markovian stochastic
  wavefunction models with discontinuous collapses (TW refs. [53–55]) —
  so discreteness alone is not the obstruction. But whether *every*
  discrete conditioned dilation admits such transition rates is unshown.
  *Reality-check pass, 3 December 2026 — settled in the repo's scope;
  full analysis in
  [claim1-tw-subquestion-a.md](claim1-tw-subquestion-a.md).* Every
  finite-dimensional discrete-event conditioned dilation admits a
  Tilloy–Wiseman-class formulation: the beable is the system
  configuration plus the ancilla pointer values in their measurement
  bases, the dynamics is Bell's jump process with rates derived from
  quantum transition probabilities (Bell 1984; Dürr et al. 2005,
  *J. Phys. A* 38, R1–R43), the record is the pointer beable at event
  times, and the conditional state is the conditional wavefunction
  (Dürr–Goldstein–Zanghì 1992). Record statistics match by equivariance
  plus pointer correlation; the conditional state equals the
  Lüders-conditioned state for non-degenerate measurements and refines
  it for degenerate ones (the same refinement inside TW's own
  construction). Machine-checked exactly: single-qubit Bell rates and
  equivariance, CNOT-interaction rates and equivariance
  (amplitude-independent), and a two-event sequential example whose
  beable-process joint distribution equals the Born joint distribution
  cell for cell (9/50, 16/50, 16/50, 9/50), with a sabotage control
  (halved rate fails the master equation). The stochastic jump process,
  not a deterministic guidance equation, is inside the TW class exactly
  as TW §6.5 frame the discrete case. The continuum analog of (a) — a
  continuous ancilla, a general non-position measurement — is closed in
  the regular scope (continuum run,
  *claim1-tw-subquestion-a-continuum.md*): the beable is the bath
  (+pointer) configuration, the dynamics is the current-derived guidance
  law, the record is a functional of the beable trajectory, and the
  conditional state is the conditional wavefunction (the SSE solution).
  Machine-checked exactly (19 checks). Open outside the regular scope
  at two named points: flow existence for general interacting fields,
  and convergence of the discrete Bell-jump processes as the step goes
  to zero.
- **(b) linearity.** In TW's construction the noise is a linear
  functional of the hidden variables (§5.5). A generic conditioned
  dilation's record is an arbitrary function of the hidden outcome.
  *Reality-check pass, 2 December 2026 — settled in the repo's scope, open
  in the continuum; full analysis in
  [claim1-tw-linearity.md](claim1-tw-linearity.md).* In the
  finite-dimensional discrete-event scope — the repo's proved scope — (b)
  is closed by a one-hot lemma: every function g on a finite outcome set
  {1, …, d} is the linear functional ⟨g, e_k⟩ of the one-hot hidden
  variable, and the hidden variables jump with rates from quantum
  transition probabilities (Bell [53]; Gambetta–Askerud–Wiseman [55]).
  Linearity never blocks the reverse inclusion there. In the continuous
  case (b) is a genuine obstruction: for the record r = x² on one bath
  oscillator, ṙ = 2x·v(x, t) takes different values at the two preimages
  (verified: at t = π/4, r = 1, ṙ = −0.4142 at x = +1 vs +2.4142 at
  x = −1), so no closed velocity guidance law for r exists; and a
  non-invertible record gives mixed conditional states, while TW's
  invertible linear record gives pure ones. The coordinate-enlargement
  reply (adjoin g(x) as a coordinate) fails in the continuous case because
  it produces no physical configuration space with a current-derived
  velocity field. So (b) lives in item 1's territory — the continuum
  limit — and the discrete question is now (a) alone.
- **Candidate separator: Kent's final-boundary-condition theory.** TW
  §6.5 names one serious attempt at a non-guiding-law theory: Kent fixes
  the beables all at once, taking the wavefunction for all time up to the
  end of the universe and defining the beables for earlier times a
  posteriori; the beables' dynamics is not a Cauchy problem and depends
  on the future. A. Kent, "Quantum reality via late-time photodetection",
  *Phys. Rev. A* 96, 062121 (2017), DOI 10.1103/PhysRevA.96.062121.
  Critical literature: B. Marsh, "Depictions of quantum reality in
  Kent's interpretation of quantum theory", arXiv:1811.08950 (2018);
  J. Butterfield & B. Marsh, "Non-locality and quasiclassical reality in
  Kent's formulation of relativistic quantum theory", *J. Phys.: Conf.
  Ser.* 1275, 012002 (2019), DOI 10.1088/1742-6596/1275/1/012002.
  Whether Kent's theory is even a *selector* under this repo's axioms is
  now examined — see [kent-2017-selector-status.md](kent-2017-selector-status.md)
  (pass 6, Kent read in full text, arXiv:1608.04805v3). Verdict: it is not
  a selector. It fails A0 (instrument choices are beables, hence functions
  of the theory's single random draw — the late-time click distribution),
  A5 (beables at time t are defined by conditioning on late-time
  photodetection outcomes), and R (the only "selection" is that single
  draw, realized at late time; nothing is readable at time t); and
  structurally it is not a trajectory theory at all. Kent is demoted from
  candidate separator to outside the framework by axiom design, and the
  reverse inclusion remains open with no remaining named candidate.
- **What is NOT a separator: the Markovian / non-Markovian split.** A
  first-glance reading of the TW abstract ("foundational differences
  between 'true' (Markovian) collapse models and non-Markovian models")
  suggests Markovian models sit outside the TW class. They do not. TW
  §6.3 states explicitly: "The construction we presented still works in
  the Markovian limit, where the noise field driving the collapse model
  becomes white" — the Bohmian rewriting then needs a continuously
  infinite number of erratically-moving particles, so the advantage in
  simplicity flips to the collapse description, but the construction
  holds. Markovian collapse models (GRW/CSL) are inside the TW class too.
  The Markovian difference is about simplicity and ontology, not about
  the construction failing.

## Verdict

Item 2 is closed in the repo's proved scope and open only in the
continuum. The inclusion TW ⊆ conditioned dilation holds in the broad
sense (modulo item 1's continuum scope); the reverse inclusion now holds
in the finite-dimensional, discrete-event scope — sub-question (a)
settled this pass (Bell jump rates + conditional wavefunction,
claim1-tw-subquestion-a.md) and sub-question (b) settled in the same
scope in pass 7 (one-hot lemma, claim1-tw-linearity.md) — with Kent
(2017) settled as not a selector (pass 6). So within the repo's proved
scope, Claim 1 is the iff v2 asserted: a selector is a conditioned
dilation is a Tilloy–Wiseman-class theory. What remains is (b) in the
continuum — a genuine obstruction (pass 7) — plus (a)'s two named gaps
outside the regular scope. The reverse inclusion as a whole still fails
in the continuum, now for exactly one reason, (b), instead of two.
The statement file's §1 "What is not proved", §4 named gap, and §6
question 3 are updated to record the scope split. Do not read the iff
outside the discrete scope.
