# Claim 1, sub-question (a): every discrete conditioned dilation admits Bell jump rates

Analysis pass, 3 December 2026 (Jett, pass 10). Companion to
[claim1-tw-comparison.md](claim1-tw-comparison.md) and to OPEN-ITEMS.md
item 2. This file closes sub-question (a) in the repo's proved scope
(finite-dimensional, finite-event); the continuum analog stays open and
lives in item 1's territory.

## The question

Tilloy–Wiseman §6.5 ask whether every consistent law for local-beable
statistics can be formulated with guiding laws derived from a quantum
probability current — "or, in the discrete case, transition rates derived
from quantum mechanical transition probabilities". In this repo's terms
([claim1-tw-comparison.md](claim1-tw-comparison.md), pass 5), the
reverse inclusion — every conditioned dilation is a Tilloy–Wiseman-class
theory — splits into:

- **(a)** a generic conditioned dilation conditions on an arbitrary
  projective measurement of the hidden ancilla, not necessarily a
  position-like one with a guidance equation. Does every such dilation
  admit transition rates from quantum transition probabilities?
- **(b)** the record must be a linear functional of the hidden variables.

Pass 7 settled (b) in the discrete scope (one-hot lemma) and showed it is
a genuine obstruction in the continuum. This file settles (a) in the
discrete scope. Together, (a) + (b) close the reverse inclusion in the
repo's proved scope: **in the finite-dimensional, discrete-event scope,
conditioned dilation and the Tilloy–Wiseman class coincide**, and Claim 1
is the iff v2 wrongly asserted — within that scope. The continuum version
of both sub-questions remains open.

## The construction

Take a conditioned dilation in the repo's scope (statement §1, §4):
finite-dimensional system S, hidden ancilla(s) A, joint unitary evolution,
the record read off a projective measurement of A at each event, the
realized state the Lüders-conditioned state. Build the Tilloy–Wiseman
representation as follows.

1. **Beable.** The hidden variable is a configuration
   $q = (s, k_1, k_2, \dots)$ where $s$ labels a basis of S and each
   $k_j$ labels the measurement basis of the ancilla of event $j$ — i.e.
   the pointer basis of that event. The record at event $j$ is the
   ancilla beable $k_j$ at the event time: a function of the hidden
   variable, exactly as TW's noise is a function of the bath
   configuration. The system's beable basis is arbitrary — any
   orthonormal basis works; the choice is gauge, not physics (see the
   remarks).
2. **Dynamics: Bell jump rates.** The beable jumps as a Markov process
   with rates derived from the joint Hamiltonian $H(t)$ generating the
   joint unitary, by Bell's formula (ℏ = 1):
   $$T(q \to q') = 2\,\big[\mathrm{Im}\,
     \psi^*(q')\,\langle q'|H|q\rangle\,\psi(q)\big]^+ / |\psi(q)|^2,$$
   where $[x]^+ = \max(x, 0)$. Bell's original proposal: J. S. Bell,
   "Beables for quantum field theory", CERN-TH.4035/84 (1984),
   published as *Phys. Rep.* 137, 49–54 (1986). The general theory of
   these rates — equivariance, minimal rates (§2.7 of the J. Phys. A
  review below) — is Dürr, Goldstein,
   Tumulka & Zanghì, "Quantum Hamiltonians and Stochastic Jumps",
   *Commun. Math. Phys.* 254, 129–166 (2005), arXiv:quant-ph/0303056,
   and the construction of the |Ψ|²-distributed Markov process for a
   general Hamiltonian is Dürr, Goldstein, Tumulka & Zanghì,
   "Bell-Type Quantum Field Theories", *J. Phys. A: Math. Gen.* 38,
   R1–R43 (2005), DOI 10.1088/0305-4470/38/4/R01,
   arXiv:quant-ph/0407116; short form in "Bohmian Mechanics and Quantum
   Field Theory", *Phys. Rev. Lett.* 93, 090402 (2004),
   arXiv:quant-ph/0303156. TW §6.5 cite this discrete jump dynamics
   themselves (their refs. [53–55]: Bell 1984; Sudbery 1987;
   Gambetta–Askerud–Wiseman 2004) as the discrete analog of a guidance
   law — so a stochastic jump process, not a deterministic guidance
   equation, is inside the TW class exactly as TW frame the question.
3. **Record statistics match.** The jump process is *equivariant*: if
   the beable distribution is $|\Psi(t)|^2$ at one time, the master
   equation with Bell rates keeps it $|\Psi(t)|^2$ at all times. At an
   event time the beable distribution is therefore the Born distribution
   of the post-interaction state. The interaction correlates the pointer
   beable with the measured observable (pointer correlation: the branch
   with the wrong pointer value has zero amplitude at the event time —
   check B below), so the pointer beable at the event time *is* the
   measurement outcome, with Born probability. Chaining events, the
   joint distribution of the record sequence is the sequential Born
   distribution — check C below. This is the standard Bohmian
   measurement argument; the general form (operators as observables
   emerging from the beable analysis) is Dürr, Goldstein & Zanghì,
   "Quantum equilibrium and the role of operators as observables in
   quantum theory", *J. Stat. Phys.* 116, 959–1055 (2004).
4. **Conditional state matches.** The system's conditional state given
   the hidden variable is the *conditional wavefunction*
   $\psi^Y(x_S) = \Psi(x_S, Y)/\|\cdot\|$, where $Y$ is the environment
   (ancilla) beable — the effective wavefunction of Dürr, Goldstein &
   Zanghì, "Quantum equilibrium and the origin of absolute uncertainty",
   *J. Stat. Phys.* 67, 843–907 (1992), arXiv:quant-ph/0308039. For a
   **non-degenerate** (rank-1) ancilla measurement, $Y$ at and after the
   event encodes exactly the outcome history (pointer stability: the
   measured ancilla's beable stays at its outcome value — in the
   discrete-event idealization the ancilla is measured and the record is
   classical thereafter), so the conditional wavefunction *equals* the
   Lüders-conditioned state of the dilation. For a **degenerate**
   measurement the conditional wavefunction refines the
   record-conditioned state: it conditions on the fine beable value
   inside the degenerate subspace, while the record conditions only on
   the subspace. That refinement is not an obstruction — it is the same
   refinement present inside TW's own construction, where the noise is a
   functional of the hidden variables and the conditional state given the
   full hidden configuration is finer than the state given the noise.
   The reverse inclusion, as TW pose it, is about the *law for
   local-beable statistics* (the record statistics), and that law is
   reproduced exactly in both cases.
5. **Axioms inherited.** A0/A5 hold because the beable process is
   Markovian given $\Psi(t)$, and $\Psi(t)$ depends only on past
   interventions; instrument choices enter as inputs (the unitaries and
   measurement bases), never as functions of the noise. R holds because
   reading a beable does not disturb the process — the record is the
   actual configuration, so R2 is satisfied trivially for beables.

**Remark: adaptive strategies.** A0 allows the instrument at event $j$
to depend on the past record (a strategy tree). The construction runs
conditionally on the realized past: the Hamiltonian during event $j$
depends on the past record, which is a function of the past beable
trajectory, so the process stays Markovian given the trajectory — the
same move as the adaptive-settings remark in
[tons-realization-lemma.md](tons-realization-lemma.md).

**Remark: non-uniqueness.** The generating Hamiltonian of a unitary is
not unique (log branches, time-dependence), so the beable process is
not unique either — different generators give different jump processes
with the same record statistics, all equivariant. Sub-question (a) asks
for existence, and existence is what is shown. Bell's rates are the
*minimal* equivariant rates (Dürr et al. 2005, *J. Phys. A*, §2.7), so the canonical choice is the minimal one.

## Machine checks (own calculation, not repo code)

Script: `hidden_files/pass10/checks_pass10.py` (sympy 1.12 symbolic,
exact `Fraction` arithmetic). 29 checks, all pass, including a sabotage
control (check D: a halved rate fails the master equation).

- **A1/A2 — single-qubit Bell rates + equivariance, symbolic.** For
  $H = (\omega/2)\sigma_x$, $\psi(t) = \cos(\omega t/2)|0\rangle -
  i\sin(\omega t/2)|1\rangle$: the Bell rate is
  $T_{0\to1} = \omega\tan(\omega t/2)$, $T_{1\to0} = 0$, and the master
  equation $dP_0/dt = -T_{0\to1}P_0$ holds identically with
  $P_0 = \cos^2(\omega t/2)$; same for $H = (\omega/2)\sigma_y$ with
  $\psi(t) = \cos(\omega t/2)|0\rangle + \sin(\omega t/2)|1\rangle$.
  Numeric spot check at $\omega = 2$, $t = 0.7$ confirms both.
- **B — CNOT interaction, symbolic in the branch amplitude $a$.**
  $H = (\pi/4\tau)(I - Z_S)(I - X_A)$ generates the CNOT over time
  $\tau$ (Schrödinger equation verified component-wise). Bell rates:
  $T_{10\to11} = (\pi/\tau)\tan(\pi t/2\tau)$, all other rates zero —
  independent of $a$, so the rate formula never needs to "know" the
  Born probabilities; they emerge. Master equations hold identically:
  $|\psi_{10}|^2 = a^2\cos^2(\pi t/2\tau)$,
  $|\psi_{11}|^2 = a^2\sin^2(\pi t/2\tau)$. At $t = \tau$:
  $\psi_{10} = 0$ exactly (pointer correlation — the wrong-pointer
  branch is empty), $\psi_{11} = a$, $\psi_{00}$ unchanged: the CNOT
  output.
- **C — two-event sequential example, exact Fractions.** S starts in
  $|+\rangle$; event 1: CNOT to a fresh ancilla, measure it; a
  $R_y$ rotation with $\cos = 3/5$, $\sin = 4/5$; event 2: CNOT to a
  fresh ancilla, measure it. Born joint distribution:
  $P(0,0) = 9/50$, $P(0,1) = 16/50$, $P(1,0) = 16/50$,
  $P(1,1) = 9/50$. Beable-process joint distribution — $P(k_1)$ from
  equivariance (check B), conditional wavefunction from pointer
  correlation (check B: $|\psi_{10}(\tau)|^2 = 0$), rotation statistics
  from equivariance (check A2 form), event-2 statistics from check B
  with the conditional amplitudes — is identical, cell for cell.
- **D — control.** Halving the Bell rate leaves a nonzero master-equation
  residual $-(\omega/4)\sin(\omega t)$: the check can fail, and does.

**Caveat recorded, not hidden.** The Bell rate diverges at isolated
times where the source configuration's probability vanishes
($\tan \to \infty$ as $P \to 0$ in checks A1/A2/B). The master equation
holds throughout and the jump occurs with probability 1 before the
singularity — this is the standard structure of Bell-type processes,
not a defect of the construction — but any implementation must handle
the $0/0$ form at those times rather than evaluating the rate there.

## Verdict

Sub-question (a) is **closed in the repo's proved scope**: every
finite-dimensional, discrete-event conditioned dilation admits a
Tilloy–Wiseman-class formulation — a beable with Bell jump rates
derived from quantum transition probabilities, the record a function
of the beable trajectory, the conditional state the conditional
wavefunction. With pass 7's closure of (b) in the same scope, the
reverse inclusion holds in the discrete scope, and Claim 1 is an iff
there: under A0–A5+R a selector is a conditioned dilation is a TW-class
theory; without readability, non-dilational (hence non-TW) selectors
exist beneath every non-unitary average dynamics (statement §1).

What remains of item 2 is the **continuum**: the analog of (a) for a
continuous ancilla and a general (non-position) measurement — whether
every continuous conditioned dilation admits a current-derived guidance
law — and (b) in the continuum (pass 7's $x^2$ obstruction). Both live
in item 1's territory (the continuum limit), not in the discrete
framework. The statement file's §1 "What is not proved", §4 named gap,
and §6 question 3 are updated to record the scope split.

## References (all verified)

- J. S. Bell, "Beables for quantum field theory", CERN-TH.4035/84
  (1984); *Phys. Rep.* 137, 49–54 (1986). The jump-rate formula.
  (Verified pass 7 against TW 2021's bibliography; journal version
  confirmed this pass via IOP.)
- J. C. Vink, "Quantum mechanics in terms of discrete beables",
  *Phys. Rev. A* 48, 1808–1818 (1993), DOI 10.1103/PhysRevA.48.1808.
  Discrete-beable trajectories for all quantities, reducing to Bohm in the
  continuum limit — the discrete-beables precedent for the Bell-rate
  construction. (Added 3 December 2026, pass 15: the novelty audit's row-3
  ingredient list; verified against the APS abstract.)
- D. Dürr, S. Goldstein, R. Tumulka & N. Zanghì, "Quantum Hamiltonians
  and Stochastic Jumps", *Commun. Math. Phys.* 254, 129–166 (2005),
  arXiv:quant-ph/0303056. General theory of the jump rates; minimal
  rates §2.7.
- D. Dürr, S. Goldstein, R. Tumulka & N. Zanghì, "Bell-Type Quantum
  Field Theories", *J. Phys. A: Math. Gen.* 38, R1–R43 (2005),
  DOI 10.1088/0305-4470/38/4/R01, arXiv:quant-ph/0407116. The
  |Ψ|²-distributed Markov process for a general Hamiltonian.
- D. Dürr, S. Goldstein, R. Tumulka & N. Zanghì, "Bohmian Mechanics
  and Quantum Field Theory", *Phys. Rev. Lett.* 93, 090402 (2004),
  arXiv:quant-ph/0303156.
- D. Dürr, S. Goldstein & N. Zanghì, "Quantum equilibrium and the
  origin of absolute uncertainty", *J. Stat. Phys.* 67, 843–907
  (1992), arXiv:quant-ph/0308039. The effective (conditional)
  wavefunction of a subsystem.
- D. Dürr, S. Goldstein & N. Zanghì, "Quantum equilibrium and the role
  of operators as observables in quantum theory", *J. Stat. Phys.*
  116, 959–1055 (2004). The measurement argument: Born statistics
  from the beable analysis.
- J. M. Gambetta, T. Askerud & H. M. Wiseman, *Phys. Rev. A* 69,
  052104 (2004), DOI 10.1103/PhysRevA.69.052104 — TW ref. [55],
  discrete jump dynamics (verified pass 7).
- H. M. Wiseman & J. M. Gambetta, *Phys. Rev. A* 68, 062104 (2003) —
  TW ref. [14], the precursor mapping (verified pass 5).

