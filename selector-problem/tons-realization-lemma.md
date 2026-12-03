# The TONS realization lemma — interactive completeness proved (bipartite), split (multipartite)

**Status: PROVED (bipartite), 2 December 2026 (heartbeat pass 9).** Companion
to `interactive-completeness-statement.md`. It closes that file's §4 open
steps (a) and (b): the TONS ⇒ SNS marginalization is now a lemma with the
Eq. (2) citations pinned to exact lines, and the zero-support forcing is
written out per round. The sharpened claim of §4 — every TONS behavior
admits a classical-mediation realization — is now a theorem, not a
proof sketch. The multipartite version (§5) splits by definition: proved
under rectangular TONS, refuted under the direct RLW generalization, with
the Purves–Short behavior as the witness.

**Which side of the split.** The bipartite theorem is an internal
characterization — *inside the repo*: it says the framework's own TONS
class is covered by classical mediation, and nothing about quantum theory
(TONS includes post-quantum behaviors). The multipartite witness is a
published correlation — *touching real physics*: Purves & Short (2018)
realize it with a linear two-time state / process matrix. The verdict
about the framework's class is internal; the witness itself is not.

## 0. What this file does

- §1–§4: the bipartite theorem, in full: Lemma 1 (TONS ⇒ SNS), Lemma 2
  (zero-support forcing), the sequential realization theorem with the
  chain-rule / telescoping recombination, and the exact-arithmetic machine
  checks.
- §5: the multipartite version. Two candidate definitions are stated
  (§5.1) — the literature does not standardize a multipartite TONS, so
  both are defined here and labeled, not attributed. Under rectangular
  TONS the theorem lifts to any number of parties (§5.2, proved, machine
  checked). Under the direct RLW generalization it is FALSE already at
  n = 1 (§5.3, refuted by the Purves–Short behavior, with a no-order
  proof that covers mixtures of orders and the repo's wider realization
  class).
- §6: what remains open. §7: references, all verified this pass unless
  noted.

## 1. Setup

Two parties, A and B, n rounds, finite settings and outcomes throughout,
as in the rest of the project. The behavior is
P(**a**, **b** | **x**, **y**), **a** = (a_1, …, a_n), and so on.
Write **a**_{≤t} = (a_1, …, a_t), **a**_{<t} = (a_1, …, a_{t-1}),
**a**_{>t} = (a_{t+1}, …, a_n), and likewise for the other strings.
A *history* through round t−1 is h_{<t} = (**a**_{<t}, **b**_{<t}).

**TONS** is Ramanathan–Liu–Wu 2025, Definition 1, Eq. (2) (arXiv:2506.17020,
HTML v1, lines 115–129), with Eve's conditioning dropped: the repo works
with the Eve-free marginal behavior P(**a**, **b** | **x**, **y**). For
every i ∈ {0, …, n−1}:

- (cond 1) Σ_{**b**_{>i}} P(**a**, **b** | **x**, **y**) =
  P(**a**, **b**_{≤i} | **x**, **y**_{≤i}) — Alice's full string together
  with Bob's prefix through i does not depend on Bob's inputs after i;
- (cond 2) Σ_{**a**_{>i}} P(**a**, **b** | **x**, **y**) =
  P(**a**_{≤i}, **b** | **x**_{≤i}, **y**) — symmetrically.

The ABNS/TONS terminology comes from Bourdoncle, Pironio & Acín,
Phys. Rev. A 98, 042130 (2018), arXiv:1807.04674 — Ramanathan et al.'s
ref. [1], verified this pass (INSPIRE record: PRA 98, 042130 (2018),
DOI 10.1103/PhysRevA.98.042130).

**Classical-mediation realization** (interactive): as in
`interactive-completeness-statement.md` §2 — a total order of the 2n
elementary events, and for each event a sampling rule depending only on
(i) the acting party's own setting at that event, (ii) that party's own
past outcomes, (iii) classical records of earlier events the mediator
has delivered — plus fresh local randomness. Records are (setting,
outcome) pairs: the mediator delivers an earlier event's setting along
with its outcome, exactly as CM-1 delivers (x, a) to B. Settings are
free inputs provided at event time (A0): the mediator cannot know a
setting before the party that chooses it has chosen it.

*Remark (Eve).* Ramanathan et al.'s Definition 1 conditions on Eve's
input–output (e, z). The Eve-free behavior is the marginal over e, and
each e-slice P(**a**, **b** | **x**, **y**, e, z) is itself a TONS
behavior, so the construction below applies slice-wise; nothing in the
proof uses the absence of Eve.

## 2. Lemma 1 — TONS ⇒ SNS

Define the three marginals the construction consumes. For t = 1, …, n:

- M^A_t(**a**_{≤t}, **b**_{<t} | **x**, **y**) :=
  Σ_{**a**_{>t}, **b**_{≥t}} P(**a**, **b** | **x**, **y**) — the joint of
  Alice's prefix through t with Bob's prefix through t−1;
- M^0_t(**a**_{<t}, **b**_{<t} | **x**, **y**) :=
  Σ_{**a**_{≥t}, **b**_{≥t}} P(**a**, **b** | **x**, **y**) — the joint of
  the two prefixes through t−1;
- M^B_t(**a**_{≤t}, **b**_{≤t} | **x**, **y**) :=
  Σ_{**a**_{>t}, **b**_{>t}} P(**a**, **b** | **x**, **y**) — the joint of
  the two prefixes through t.

**Lemma 1.** (i) M^A_t is a function of (**a**_{≤t}, **b**_{<t},
**x**_{≤t}, **y**_{<t}) only. (ii) M^0_t is a function of
(**a**_{<t}, **b**_{<t}, **x**_{<t}, **y**_{<t}) only. (iii) M^B_t is a
function of (**a**_{≤t}, **b**_{≤t}, **x**_{≤t}, **y**_{≤t}) only.

*Proof.* (i) Cond 1 with i = t−1 says
Σ_{**b**_{>t−1}} P = P(**a**, **b**_{<t} | **x**, **y**_{<t}), independent
of **y**_{≥t}; marginalizing over **a**_{>t} gives M^A_t independent of
**y**_{≥t}. Cond 2 with i = t says Σ_{**a**_{>t}} P =
P(**a**_{≤t}, **b** | **x**_{≤t}, **y**), independent of **x**_{>t};
marginalizing over **b**_{≥t} gives M^A_t independent of **x**_{>t}.
(ii) Cond 1 with i = t−1, marginalizing over **a**_{≥t}, gives M^0_t
independent of **y**_{≥t}; cond 2 with i = t−1, marginalizing over
**b**_{≥t}, gives M^0_t independent of **x**_{≥t}. (iii) Cond 1 with
i = t, marginalizing over **a**_{>t}, gives M^B_t independent of
**y**_{>t}; cond 2 with i = t, marginalizing over **b**_{>t}, gives
M^B_t independent of **x**_{>t}. ∎

The sequential rules are the conditionals these marginals define. For
round t, with h_{<t} = (**a**_{<t}, **b**_{<t}):

- q^A_t(a_t | h_{<t}, **x**_{≤t}, **y**_{<t}) := M^A_t / M^0_t where
  M^0_t > 0;
- q^B_t(b_t | h_{<t}, a_t, **x**_{≤t}, **y**_{≤t}) := M^B_t / M^A_t where
  M^A_t > 0.

By Lemma 1, q^A_t depends only on Alice's own settings through t, her
own past outcomes, and Bob's delivered past settings and outcomes — all
of which the mediator holds when A_t fires (Bob has chosen
**y**_{<t} at B_1, …, B_{t−1}; **y**_{≥t} is not needed, and the rule
does not depend on it). Likewise q^B_t needs nothing Bob has not
chosen and nothing Alice has not already delivered. These are the
interactive S1 conditionals (SNS): the conditionals the sequential
construction consumes, stated round by round, conditioned on the
realized history. This is the TONS ⇒ SNS step the statement file's §4
left as a hand-check; it is now a lemma with the Eq. (2) lines pinned.

## 3. Lemma 2 — zero-support forcing

**Lemma 2.** Σ_{a_t} M^A_t = M^0_t and Σ_{b_t} M^B_t = M^A_t, by
marginalization. Hence M^0_t = 0 implies M^A_t = 0 for every a_t, and
M^A_t = 0 implies M^B_t = 0 for every b_t.

*Proof.* Summing M^A_t over a_t removes the last round-t outcome of
Alice's prefix, leaving the joint of the two (t−1)-prefixes, which is
M^0_t. Summing M^B_t over b_t likewise leaves M^A_t. Both sums are
sums of non-negative terms, so a zero total forces every term to zero. ∎

So where a rule's denominator vanishes, the target assigns probability
zero to *every* continuation through that history. The rule may then be
fixed by any convention (uniform, say) without affecting recombination:
the convention is never exercised on any path the target — or, by the
induction in §4, the process — can take. This is the CM-1 S2 argument
applied per round, which the statement file's §4 listed as unwritten.

## 4. Theorem — every TONS behavior has a classical-mediation realization

**Theorem.** Let P(**a**, **b** | **x**, **y**) be TONS. Then the
sequential procedure in round order A_1, B_1, A_2, B_2, …, A_n, B_n,
sampling each event from its rule q^A_t / q^B_t above (with the uniform
convention where a denominator vanishes), reproduces P exactly.

*Proof.* By induction on the events. Claim: after A_t fires, the
process's joint over (**a**_{≤t}, **b**_{<t}) given (**x**_{≤t},
**y**_{<t}) equals M^A_t; after B_t fires, the joint over
(**a**_{≤t}, **b**_{≤t}) given (**x**_{≤t}, **y**_{≤t}) equals M^B_t.
Base, A_1: M^0_1 = 1 (empty history), so q^A_1(a_1 | x_1) = M^A_1 =
P(a_1 | x_1). Step, A_t: the induction hypothesis after B_{t−1} says
the process reaches h_{<t} with probability M^B_{t−1} = M^0_t (the
same joint: (**a**_{<t}, **b**_{<t}) = (**a**_{≤t−1}, **b**_{≤t−1})).
Sampling a_t from q^A_t multiplies by M^A_t / M^0_t where M^0_t > 0,
giving M^A_t; where M^0_t = 0 the hypothesis says the process reaches
that history with probability 0, and Lemma 2 says M^A_t = 0 there, so
the branch contributes 0 = M^A_t either way. Step, B_t: identical,
with M^B_t / M^A_t and Lemma 2. At t = n the process joint is
M^B_n = P(**a**, **b** | **x**, **y**). ∎

In telescoped form, the product of the 2n rules is
Π_t q^A_t · q^B_t = M^B_n / M^0_1 = P, using M^0_{t+1} = M^B_t and
M^0_1 = 1 — the chain rule, with each ratio well defined exactly where
it is exercised.

*Remark (adaptive settings).* A0 allows each party's setting to be
chosen adaptively, as a function of its own past outcomes and the
records delivered to it. The construction absorbs this: a strategy is a
function of information the mediator already holds at the event, so the
mediator evaluates the rules at the realized settings, and the TONS
independence in Lemma 1 is exactly what guarantees the rule never
needs a setting not yet chosen. This is a remark, not a separate lemma:
the theorem is proved for fixed settings, and the adaptive case is the
same construction evaluated at realized settings.

*Machine check (exact arithmetic, Fractions, no floating point).*
A 2-round TONS behavior with genuine round-dependence: round 1 a PR
box, P(a_1, b_1 | x_1, y_1) = 1/2 if a_1 ⊕ b_1 = x_1·y_1 else 0;
round 2 deterministic given round 1, a_2 = a_1 ⊕ x_2,
b_2 = b_1 ⊕ y_2. Verified: (A1) normalization on all 16 setting
tuples; (A2) TONS cond 1 for i = 0, 1; (A3) TONS cond 2 for i = 0, 1;
(A4) M^0_2 independent of x_2, y_2; (A5) M^A_2 independent of y_2;
(A6) the chain-rule product q^A_1·q^B_1·q^A_2·q^B_2 equals P on all
256 cells; (A7) zero-support forcing, M^0_2 = 0 ⇒ M^A_2 = 0 and
M^A_2 = 0 ⇒ P = 0; (A8) q^B_1 = δ(b_1 = a_1 ⊕ x_1·y_1);
(A9) q^A_2 = δ(a_2 = a_1 ⊕ x_2) where M^0_2 > 0;
(A10) q^B_2 = δ(b_2 = b_1 ⊕ y_2) where M^A_2 > 0. The check script is
the author's own calculation (not repo code); it lives with this pass's
bookkeeping, not in the repo.

*Consequence.* The statement file's §4 "proof sketch" is now a proof.
The TONS version of Conjecture IC is a theorem. The bipartite case of
item 6 is closed: the classical-mediation characterization is complete
for TONS processes, not for ABNS ones (§3 of the statement file is the
witness for the gap). What the theorem does *not* say: it says nothing
about quantum realizability — TONS behaviors include post-quantum ones,
and the construction is classical mediation, not a quantum process.

## 5. Multipartite — the theorem splits by definition

### 5.1 Two candidate definitions

No canonical multipartite TONS was found in the literature this pass:
Ramanathan et al. (2025) and Bourdoncle et al. (2018) are bipartite.
Two natural generalizations are stated here, labeled, not attributed.

- **(R) Rectangular TONS.** For every tuple of prefix lengths
  (i_1, …, i_N), the marginal over the first i_p outputs of each party
  p depends only on the first i_p inputs of each party p:
  P(**a**^1_{≤i_1}, …, **a**^N_{≤i_N} | **x**^1, …, **x**^N) =
  P(**a**^1_{≤i_1}, …, **a**^N_{≤i_N} |
  **x**^1_{≤i_1}, …, **x**^N_{≤i_N}).
- **(D) Direct RLW generalization.** For each party p and each
  i ∈ {0, …, n−1}, the joint of p's full string with every other
  party's prefix through i is independent of the other parties' inputs
  after i — the literal N-party reading of Ramanathan et al. Eq. (2).

(R) implies (D): (D)'s joints are prefix marginals with one party's
prefix taken to the full length n. The converse fails: (D) constrains
only joints in which one party is taken whole, never a joint in which
two parties are both cut at an intermediate round.

### 5.2 Theorem under (R) — proved, any number of parties

**Theorem (R).** Every (R)-TONS behavior with N parties admits a
classical-mediation realization in round-robin order
A^1_1, …, A^N_1, A^1_2, …, A^N_2, ….

*Proof.* The same marginal argument as Lemma 1, with (R) in place of
Eq. (2). The numerator marginal for party p's round-t event is a
prefix marginal — parties earlier in the round taken through t,
parties later in the round taken through t−1, party p through t — so
by (R) it depends only on the corresponding input prefixes, i.e. on
nothing any party has not yet chosen. Denominators are the previous
event's numerator marginals, so the ratios telescope to the full
behavior; zero-support forcing is Lemma 2 with N parties. ∎

*Machine check (exact arithmetic).* Three parties, two rounds. Round 1
a GHZ-parity box, setting-independent: P(a_1, b_1, c_1 | x_1, y_1, z_1)
= 1/4 if a_1 ⊕ b_1 ⊕ c_1 = 0 else 0. Round 2 deterministic given
round 1: a_2 = a_1 ⊕ x_2, b_2 = b_1 ⊕ y_2, c_2 = c_1 ⊕ z_2. Verified:
(C1) rectangular TONS holds — every prefix marginal depends only on
the corresponding input prefixes (checked one beyond-prefix input bit
at a time, which suffices for independence); (C2) the round-robin
chain rule A_1, B_1, C_1, A_2, B_2, C_2 reproduces P on all 4096
cells; (C3) the round-2 rules are independent of not-yet-chosen
settings (q^A_2 of y_2, z_2; q^B_2 of z_2); (C4) zero-support forcing
for the q^C_1 and q^A_2 denominators.

### 5.3 Refutation under (D) — false already at n = 1

The witness is the Purves–Short behavior (T. Purves & A. J. Short,
arXiv:1809.06620 (2018), §IV, Eq. (15), Table 1 — read in full text
this pass): three parties, one round, binary inputs and outputs,

> p(a, b, c | x, y, z) = ½[δ_{b, a⊕x} δ_{c, b⊕y} δ_{a, c⊕z}
> + δ_{b, a⊕x̄} δ_{c, b⊕ȳ} δ_{a, c⊕z̄}],

where x̄ = x ⊕ 1. In closed form (verified against Table 1 on all 64
cells, check B1): a is a uniform bit, b = a ⊕ y ⊕ z, c = a ⊕ x ⊕ y.

*It satisfies (D).* At n = 1, (D) is exactly the NBTS conditions of
Purves–Short §II, Eqs. (3)–(5): each party's marginal independent of
its own input. All three marginals are uniform 1/2 (check B2). So the
behavior is (D)-TONS.

*It violates (R).* P(a, b | x, y, z) depends on z (check B3): e.g.
P(a = 0, b = 0 | x, y, z) = 1/2 if z = y, else 0. So (R) excludes it
and (D) does not — the two definitions genuinely differ, and the
behavior sits in the gap.

*No classical-mediation realization exists — in any order, and not as
a mixture of orders.* The argument is the §3-style cycle, now with
three parties in a single round. Whichever party fires first samples a
uniform bit (its marginal is uniform; its rule sees only its own
setting). Whichever fires second is blocked: its target value is a
deterministic function of the third party's setting, which has not been
chosen. Verified exactly (check B4), one case per order:

- A, B, C: B second needs z — P(b = 0 | a = 0, x, y, z = 0) = 1 but 0
  at z = 1;
- A, C, B: C second needs y;
- B, A, C: A second needs z;
- B, C, A: C second needs x;
- C, A, B: A second needs y;
- C, B, A: B second needs x.

Cyclic symmetry (Purves–Short Eq. (17)) makes the six cases one
argument. Mixtures do not help: fix an order with positive weight in
which B fires before C, and condition on (a, x, y). The target requires
b = a ⊕ y ⊕ z with probability 1 for both z = 0 and z = 1, while that
component's rule for B is z-blind, so its probabilities q_0, q_1 of
hitting the target value at z = 0, 1 satisfy q_0 + q_1 = 1 (they are
complementary events under a z-independent rule). The mixture gives
1 = λ·q_z + (1 − λ)·r_z with r_z ≤ 1, forcing q_z ≥ 1 for both z —
impossible. The premise that the z-blind rule is uniform
(P(b | a, x, y) = 1/2) is check B5. Every order has a blocked second
event, so no mixture works either.

*Stronger than Purves–Short's own conclusion, for this purpose.*
Purves–Short prove the behavior lies outside their classical polytope —
mixtures of deterministic classical orderings in the NBTS scenario,
where the first party's output is a *constant* bit because in that
scenario the output precedes the input (§II, Eqs. (7)–(8)). The
no-order proof above does not use that restriction: it allows the
first event's rule to depend on its own setting (the repo's wider
class), and still no order works. So the behavior has no
classical-mediation realization in the repo's sense, not only in
Purves–Short's narrower sense.

*Why this matters.* The obstruction is a genuinely non-classical
correlation, not a definitional artifact: the behavior is an extreme
point of the NBTS polytope, realized by a linear two-time state /
process matrix with indefinite causal order (Purves–Short §IV–V; the
two-party NBTS case, by contrast, always admits a classical causal
order — Guryanova, Silva, Short, Skrzypczyk, Brunner & Popescu,
"Exploring the limits of no backward in time signalling",
arXiv:1708.00669 (2017)). The bipartite TONS theorem does not lift to
(D)-multipartite because (D) is too weak to pin the intermediate
marginals: the joint of two parties' round-t outcomes with the third's
prefix is unconstrained by any single (D) condition, and the
Purves–Short behavior exploits exactly that joint.

### 5.4 Verdict

- Bipartite: closed — the TONS theorem is proved (§4).
- Multipartite under (R): proved (§5.2) — round-robin works for any N.
- Multipartite under (D): refuted (§5.3) — false already at n = 1.
- The remaining multipartite question is terminological, not
  mathematical: which of (R) or (D) — if either — is the "right"
  multipartite TONS. No canonical literature definition was found this
  pass; if one surfaces, the verdict follows it. The repo should not
  state a multipartite TONS claim without naming which definition it
  means.

## 6. Open steps

1. ~~Write out the TONS ⇒ realization proof as a lemma file, including
   the zero-support forcing per round~~ — done, this file (§2–§4).
2. ~~Multipartite: state the three-party version and check whether the
   Purves–Short obstruction (or a TONS analogue) blocks it~~ — done
   (§5): it blocks (D) and does not block (R).
3. The statement file's §6 step 3 stands: if the original "interactive
   completeness" meant something else — e.g. completeness under
   interactive *proofs*, or under adaptive choice of the order itself —
   the statement file should be replaced, and the §3 counterexample and
   this file re-examined under that reading.
4. Terminology: watch for a canonical multipartite TONS definition in
   the literature; the (R)/(D) split is stated here, not settled
   there.

## 7. References (all verified this pass unless noted)

- R. Ramanathan, Y. Liu & Y. Wu, "Accumulation of Device-Independent
  Quantum Randomness against Time-Ordered No-Signalling Adversaries",
  arXiv:2506.17020 (submitted 20 Jun 2025). TONS and ABNS, Definition 1,
  Eqs. (1)–(2) — read in full text (HTML v1, lines 100–129). The TONS
  definition quoted in §1 is theirs, Eve's conditioning dropped.
- B. Bourdoncle, S. Pironio & A. Acín, "Quantifying the randomness of
  copies of noisy Popescu-Rohrlich correlations", Phys. Rev. A 98,
  042130 (2018), DOI 10.1103/PhysRevA.98.042130, arXiv:1807.04674.
  Origin of the ABNS/TONS terminology (Ramanathan et al.'s ref. [1]);
  verified via the INSPIRE record and the arXiv abstract page.
- T. Purves & A. J. Short, "Tripartite non-classical correlations
  without backwards in time signalling", arXiv:1809.06620 (submitted
  18 Sep 2018). NBTS conditions §II, Eqs. (3)–(5); the tripartite
  protocol §IV, Eq. (15), Table 1; extreme-point argument §IV;
  discussion §V — read in full text (HTML v1). No journal version
  found; cited as arXiv only.
- Y. Guryanova, R. Silva, A. J. Short, P. Skrzypczyk, N. Brunner &
  S. Popescu, "Exploring the limits of no backward in time
  signalling", arXiv:1708.00669 (2017; v6 2019). Two-party NBTS ⇒
  classical causal order — cited by Purves–Short as ref. [18];
  verified via the arXiv abstract page. No journal version found;
  cited as arXiv only.
- Theorem CM-1, `selector-problem/ns_box_universality_exact.py` (this
  repo, v3): the one-shot characterization this lemma generalizes to
  n rounds.
- `interactive-completeness-statement.md` (this repo): the statement
  this file proves (bipartite) and splits (multipartite); its §3
  two-round ABNS counterexample is the bipartite analogue of the §5.3
  argument.
