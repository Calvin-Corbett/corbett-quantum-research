# Interactive completeness — a statement, and a verdict

**Status: RECONSTRUCTED STATEMENT, 2 December 2026 (heartbeat pass 8).**
No written statement of this conjecture exists anywhere in the repo — verified
by repo-wide search in pass 5 and again in pass 8 ("interactive completeness"
appears only in `selector-statement-v3.md` §4 and `OPEN-ITEMS.md` item 6, in
both places as a bare name). What follows is a reconstruction from the
surrounding framework: the CM-1 characterization, the axioms' adaptive
strategy trees (A0), and the multi-time comb language of the statement. **If
the original intent was different, this file is wrong and should be replaced,
not patched.** The quarantine is lifted only in the sense that the conjecture
now exists in a form that can be attacked — and, as §3 shows, the naive form
of it is false.

## 1. The characterization it completes

Theorem CM-1 (`ns_box_universality_exact.py`, v3) is one-shot: **every**
no-signaling box in the (2,2,2) scenario — the whole no-signaling polytope,
24 vertices, PR boxes included — admits a sequential A&lt;B realization by
classical mediation. A samples its outcome from a rule with no y-index (S1:
the one-way no-signaling hypothesis makes that legitimate), sends the
classical record (x, a) to B, and B samples from the conditional rule (S2:
it is a genuine probability distribution; S3: recombination reproduces the
target). The mediator carries classical records only; no quantum system
crosses between the parties.

"Interactive completeness" asks whether that characterization survives when
the parties interact — multiple rounds, adaptive strategies, records
accumulating — instead of a single shot. In the framework's own language:
A0 already allows entire adaptive strategy trees, and multi-time statistics
are quantum combs, so the interactive object is a comb, and the question is
whether every no-signaling comb has a classical-mediation realization.

## 2. Definitions

Fix two parties, A and B, and n rounds. In round t each party chooses a
setting (x_t, y_t — possibly adaptively, as a function of its own past
outcomes and the classical messages it has received) and produces an outcome
(a_t, b_t). The object is the behavior
P(a_1…a_n, b_1…b_n | x_1…x_n, y_1…y_n), finite settings and outcomes
throughout, as in the rest of the project.

**ABNS** (all bipartite no-signaling; Ramanathan–Liu–Wu 2025, Def. 1,
Eq. (1)): each party's full output string is independent of the other
party's full input string — Σ_b P(**a**, **b** | **x**, **y**) = P(**a** |
**x**), and symmetrically. This is the coarse, whole-run no-signaling
condition: the one CM-1 generalizes from.

**TONS** (time-ordered no-signaling; Ramanathan–Liu–Wu 2025, Def. 1,
Eq. (2)): for every i ∈ {0, …, n−1},

- Σ_{b_{>i}} P(**a**, **b** | **x**, **y**) = P(**a**, **b**_{≤i} | **x**,
  **y**_{≤i}) — Alice's full output string together with Bob's outputs
  through round i does not depend on Bob's inputs after round i;
- Σ_{a_{>i}} P(**a**, **b** | **x**, **y**) = P(**a**_{≤i}, **b** |
  **x**_{≤i}, **y**) — symmetrically.

In words: past measurements can influence future outcomes, but no party's
outputs through round i depend on the other party's inputs after round i —
and the condition is imposed on the joint of one party's *whole* string with
the other's prefix, not just on each party's own marginal. TONS ⊆ ABNS.
Every causally ordered quantum process satisfies TONS (no-signaling at each
step plus arrow-of-time, by construction of a quantum comb); TONS is the
class the device-independent literature uses for sequential runs.

**SNS** (sequential no-signaling — defined here, not a literature term):
for every round t and every history h_{<t} = (a_{<t}, b_{<t}) of positive
probability, the conditional distribution of the next outcome given the
history is independent of the other party's future settings:
P(a_t | h_{<t}, x_{≤t}, y_{<t}) does not depend on y_{≥t}, and
P(b_t | h_{<t}, a_t, x_{≤t}, y_{≤t}) does not depend on x_{>t}. This is the
condition the sequential construction actually consumes: it is CM-1's S1,
stated round by round, *conditioned on the realized history*.

**Classical-mediation realization** (interactive): a total order of the 2n
elementary events, and for each event a sampling rule that may depend only
on (i) the acting party's own setting at that event, (ii) that party's own
past outcomes, (iii) classical records of earlier events that the mediator
has delivered to that party — plus fresh local randomness. The mediator
carries classical records only, has unbounded classical memory, and delivers
a record only to later events. Settings are free inputs provided at event
time (A0): the mediator cannot know a setting before the party that chooses
it has chosen it. Recombination of the rules must reproduce the behavior
exactly.

## 3. Conjecture IC (naive form) — FALSE

**Conjecture IC.** Every ABNS behavior admits a classical-mediation
realization (in some fixed order of the events).

**Verdict: false.** Counterexample — two rounds, binary settings and
outcomes, verified exactly (Fractions, no floating point) in pass 8:

> Round 1: a_1, b_1 independent uniform bits.
> Round 2: a_2 = b_1 ⊕ y_2, b_2 = a_1 ⊕ x_2.
>
> P(a_1, b_1, a_2, b_2 | x_1, y_1, x_2, y_2)
> = (1/4) · δ(a_2 = b_1 ⊕ y_2) · δ(b_2 = a_1 ⊕ x_2).

Checks (all exact):

- Normalization: sums to 1 for every setting tuple.
- ABNS: P(a_1, a_2 | **x**, **y**) = 1/4 for every (a_1, a_2), independent
  of **y**; P(b_1, b_2 | **x**, **y**) = 1/4, independent of **x**.
- Arrow-of-time: P(a_1, b_1 | **x**, **y**) = 1/4, independent of x_2, y_2.
- TONS violated: P(a_1, a_2, b_1 | **x**, **y**) depends on y_2 — at
  y_2 = 0 its support is {(0,0,0), (0,1,1), (1,0,0), (1,1,1)} (each 1/4);
  at y_2 = 1 it is {(0,0,1), (0,1,0), (1,0,1), (1,1,0)}. (So the example
  is also outside the quantum class, since every quantum behavior is TONS.)
- The conditionals that block the construction: P(a_2 = 0 | a_1 = 0,
  b_1 = 0, y_2 = 0) = 1 but P(a_2 = 0 | a_1 = 0, b_1 = 0, y_2 = 1) = 0;
  symmetrically P(b_2 = 0 | a_1 = 0, b_1 = 0, x_2 = 0) = 1 but
  P(b_2 = 0 | a_1 = 0, b_1 = 0, x_2 = 1) = 0.

**Why no order works.** Suppose a sequential realization exists, in some
total order. Consider whichever of A_2, B_2 fires first. If A_2 fires
first, its sampling rule can depend only on information available then:
its own setting x_2, its own past a_1, delivered records (including b_1
if B_1 has fired) — but not y_2, which Bob freely chooses only when B_2
fires and which is independent of everything available (A0). The target
requires a_2 = b_1 ⊕ y_2 with probability 1, i.e. a_2 is determined by y_2
given b_1; a rule independent of y_2 cannot produce that for both values
of y_2. Symmetrically, if B_2 fires first, its rule cannot depend on x_2
while the target requires b_2 = a_1 ⊕ x_2. So A_2 must come after B_2 and
B_2 must come after A_2 — a cycle. No total order works, so no
classical-mediation realization exists.

The mechanism is the one-round phenomenon spread across two rounds: in a
PR box, P(a | x, y, b) already depends on y while P(a | x, y) does not —
conditioning on the other party's outcome exposes setting-dependence that
the marginal hides. Here each party's round-2 outcome launders its
dependence on the other's round-2 setting through the other's round-1
outcome, and the laundering is symmetric, so the two dependencies block
each other in every order. ABNS constrains marginals only; the sequential
construction consumes conditionals given the realized history; the gap
between the two is exactly where the counterexample lives.

## 4. The sharpened claim — TONS, not ABNS (proof sketch)

**Claim (TONS version).** Every TONS behavior admits a classical-mediation
realization, in round order A_1, B_1, A_2, B_2, ….

*Proof sketch.* TONS ⇒ SNS: from Eq. (2), condition 1, marginalizing over
a_{>t}, the joint P(a_{≤t}, b_{<t} | **x**, y_{<t}) is independent of
y_{≥t}; from condition 2 with i = t, marginalizing over b_{≥t}, it is
independent of x_{>t}; and the denominator P(a_{<t}, b_{<t} | …) is
independent of both by the same marginalizations one step earlier. Hence
the conditional P(a_t | h_{<t}, x_{≤t}, y_{<t}) is well defined — the
interactive S1. The same argument with the conditions swapped gives the
interactive S1 for b_t. Then S2 is automatic (a conditional distribution
normalizes) and S3 is the chain rule: sampling each event from its
conditional given the realized history reproduces the behavior exactly.

*Status: PROVED, 2 December 2026 (heartbeat pass 9) — see
`tons-realization-lemma.md` (§2–§4).* The two steps are now written out:
(a) the zero-support forcing is Lemma 2 there (Σ_{a_t} M^A_t = M^0_t,
so a zero denominator forces every continuation cell to zero, and the
convention is never exercised); (b) the TONS ⇒ SNS marginalization is
Lemma 1 there, with the Eq. (2) citations pinned to the exact lines
(cond 1, Ramanathan et al. Eq. (2) first bullet; cond 2, second bullet).
The TONS version is a theorem: every TONS behavior admits a
classical-mediation realization in round order A_1, B_1, A_2, B_2, …,
proved by induction on the events with the chain rule telescoping to the
target. Machine-checked exactly (Fractions) on a 2-round PR-box example
with round dependence (lemma file §4, checks A1–A10).

## 5. What this means for the framework

- The classical-mediation characterization is complete for **TONS**
  processes, not for **ABNS** ones. Any repo claim that classical mediation
  covers "the" interactive no-signaling class must name TONS; ABNS is too
  wide, and §3 is the witness.
- The gap ABNS ∖ TONS is a precise, named phenomenon (conditioning on a
  realized record exposes future-setting dependence), not a vague
  incompleteness. It is the interactive analogue of the one-round fact
  that a PR box's conditional P(a | x, y, b) depends on y.
- The A0 strategy-tree language is compatible with the TONS realization:
  the mediator's rules depend on the realized history, and adaptive
  strategies are functions of that history — the construction consumes
  exactly what A0 supplies.
- The multipartite case splits by definition (proved/refuted in
  `tons-realization-lemma.md` §5, pass 9). Under **rectangular** TONS
  (every prefix marginal depends only on the corresponding input
  prefixes) the theorem lifts to any number of parties in round-robin
  order, machine-checked on a 3-party GHZ-parity example. Under the
  **direct RLW generalization** (one party's full string plus the
  others' prefixes) it is FALSE already at n = 1: the Purves–Short
  behavior (a uniform, b = a ⊕ y ⊕ z, c = a ⊕ x ⊕ y) is (D)-TONS yet
  admits no classical-mediation realization in any order, or as a
  mixture of orders. The bipartite TONS ⇒ SNS argument in §4 does not
  lift to (D) because (D) never constrains a joint in which two parties
  are both cut at an intermediate round. Any multipartite TONS claim
  must name which definition it means.

## 6. Open steps

1. ~~Write out the TONS ⇒ realization proof (§4) as a lemma file in the
   CM-1 style, including the zero-support forcing per round.~~ Done in
   pass 9: `tons-realization-lemma.md` (§2–§4) — Lemma 1 (TONS ⇒ SNS),
   Lemma 2 (zero-support forcing), the realization theorem, machine
   checked exactly.
2. ~~Multipartite: state the three-party version and check whether the
   Purves–Short obstruction (or a TONS analogue of it) blocks it.~~ Done
   in pass 9: `tons-realization-lemma.md` §5 — it blocks the direct RLW
   generalization (refuted at n = 1 by the Purves–Short behavior) and
   does not block rectangular TONS (proved for any number of parties).
3. If the original "interactive completeness" meant something else — e.g.
   completeness under interactive *proofs*, or under adaptive choice of
   the order itself — this file should be replaced, and the §3
   counterexample re-examined under that reading.

## References (all verified in pass 8)

- R. Ramanathan, Y. Liu & Y. Wu, "Accumulation of Device-Independent
  Quantum Randomness against Time-Ordered No-Signalling Adversaries",
  arXiv:2506.17020 (submitted 20 Jun 2025). TONS and ABNS, Definition 1,
  Eqs. (1)–(2) — read in full text (HTML v1). The TONS definition quoted
  in §2 is theirs.
- R. Gallego, L. E. Würflinger, R. Chaves, A. Acín & M. Navascués,
  "Nonlocality in sequential correlation scenarios", New J. Phys. 16,
  033037 (2014), DOI 10.1088/1367-2630/16/3/033037, arXiv:1308.0477.
  The sequential-scenario framework; operational definition of sequential
  nonlocality.
- R. Gallego, L. E. Würflinger, A. Acín & M. Navascués, "An operational framework for nonlocality", *Phys. Rev. Lett.* 109, 070401 (2012), DOI 10.1103/PhysRevLett.109.070401. The original time-ordered no-signaling framework; the NJP 2014 paper above is the sequential-scenario follow-up. (Added 3 December 2026, pass 13: the novelty audit's from-memory citation checked — title, authors, volume and year verified against APS.)
- C. Spee, "Signaling between time steps does not allow for nonlocality
  beyond hidden nonlocality", J. Phys. A: Math. Theor. 54, 455303 (2021),
  DOI 10.1088/1751-8121/ac2aea. No-signaling within a time step plus
  arrow-of-time constraints; extreme points of the sequential polytope.
- T. Purves & A. J. Short, "Tripartite non-classical correlations without
  backwards in time signalling", arXiv:1809.06620 (2018). Two-party NBTS
  ⇒ classically causal; three-party explicit counterexample.
- Theorem CM-1, `selector-problem/ns_box_universality_exact.py` (this
  repo, v3): the one-shot characterization this statement generalizes.
- Oreshkov, Costa & Brukner, Nat. Commun. 3, 1092 (2012),
  arXiv:1105.4464 (already cited in the statement §3): process matrices
  and indefinite causal order — the background for why the realization
  must be in a fixed total order, and why causally non-separable processes
  are outside this statement's scope.
