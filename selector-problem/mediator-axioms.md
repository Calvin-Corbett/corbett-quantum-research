# The mediator as a system: stating "mediation" inside the selector framework

*Pass of 3 December 2026 (Claude, Opus 5.5), following I67 in
[research/2026-12-gravity-ideas/REPORT.md](../research/2026-12-gravity-ideas/REPORT.md#i67--point-the-selector-work-at-the-gravity-test--open-with-results),
which named this as the single best next step. Checks:
[`mediator_axioms_exact.py`](mediator_axioms_exact.py), run by `verify_all_exact.py`.*

## Result first

1. **REFUTED, the statement as posed.** "If G's selection events satisfy R1 + R2 and the A–G and
   G–B interactions are the only cross-cut dynamics, a product input stays separable" is false.
   The refutation is cheap. A single-outcome identity "event" satisfies R1 and R2 trivially, so
   M1 alone already refutes the statement. Witness M5 shows the same thing with records that
   carry information. G is a qutrit whose records say only "in the {0,1} block, or in |2⟩", and
   both values occur with probability ½. The records are perfectly readable (R1), and reading them
   disturbs nothing (R2), symbolically, with an ancilla. A and B still end up entangled, both
   conditional on r = 01 (det −1/16) and on average. R1 + R2 leave a quantum block inside a
   record value, and that block does the mediating.
2. **PROVED, the corrected statement, and it is not new.** It needs three more premises:
   records that are *complete* (rank-one updates), a record event after *every* interaction
   step, and a product start. With these, A and B stay separable. So does every record-conditioned
   A–B state. Once complete records are assumed, R1 and R2 play no part in the proof: M9 is a
   complete-record event that fails R1, and the theorem still holds for it. This is the quantum-theory version of a published result. Galley, Giacomini and Selby
   (GGS 2022) prove their Theorem 1 by inserting a resolution of the identity on G in each round.
   Krisnanda et al. (2017) prove a stronger quantum statement with discord in place of complete
   records. **Cited, not claimed.** Each of the three extra premises has a control that fires
   (M3, M4, M6). So does the mediation premise itself (M7).
3. **The comparison: R2 is weaker than GGS classicality.** In finite-dimensional quantum theory,
   with the reader acting on G alone:
   - R1 holds exactly when the update operators K_r have mutually orthogonal ranges, so G's state
     after each event is block-diagonal. GGS 2023 calls such a system *reducible*.
   - R1 plus complete records makes G's post-event state lie in a commutative algebra. That is
     GGS 2022 Definition 1 restricted to quantum theory: a simplex of states with a
     non-disturbing complete measurement.

   The implications run one way (⇒). A block-diagonal state alone does not make a record
   readable. A corollary: under R1, a non-disturbing reader exists (the Lüders projections),
   so R2, read at the state level, adds content only when the reader is restricted. v3's R2 is
   stated at the level of statistics, which is weaker still, so "strictly weaker than GGS"
   holds for it too.

**Follow-ups, same day (§4a–4c).** Each is stamped in its own section.
4. **Where Diósi–Penrose / Trillo–Navascués entanglement sits** (§4a; SKETCH with exact
   witnesses). The feedback through the classical field is legitimate. The non-classical
   ingredient is the *correlated* monitoring: its record operators entangle exactly when the
   A–B cross-kernel is nonzero (N1). So any circuit for the model breaks either interleaving
   (Tilloy–Diósi's entangled detectors) or mediation (a joint instrument). The closest prior art
   is Miki et al., arXiv:2611.17642 (2026): local sensing is LOCC, and cross-object ancilla
   correlations entangle.
5. **Continuous-time feedback** (§4b; exact on two-qubit models).
   - A joint record fed back to *both* masses entangles.
   - Local records never entangle (proved modulo the cited Wiseman–Milburn limit; Kafri, Taylor
     & Milburn 2014).
   - Records that each read both masses but steer only one side did not entangle anywhere they
     were tested: proved at two parameter points, one by a computer-assisted proof (W8), and a
     witness elsewhere.
   - So correlated records are necessary but not sufficient.
6. **Simultaneous couplings** (§4c).
   - Monitoring G completely and arbitrarily fast does **not** stop non-commuting couplings from
     entangling A and B. This is a witness: negativity stays at 0.1036 as γ → ∞, while G's
     coherence falls as 1/γ. The mechanism is the commutator term surviving the Zeno
     projection.
   - Proposition Z gives a sufficient condition for the strong-monitoring limit object, when
     the first-order term P L₁ P vanishes: no G-transition driven by both A and B. The
     limit-to-dynamics step is not proved here (SKETCH for that step).
   - At finite rates, behaviour depends on the model. The threshold model's ρ_AB(t; γ) is
     explicit (one shared characteristic polynomial), and its threshold is the tangency point
     γ_c = 0.3796530067… (40-digit numerics). One model has a threshold monitoring rate,
     the other entangles transiently at every rate tested (WITNESS). For the threshold model,
     entanglement at γ = 0.379653, and separability for all time and *every* γ ∈ [0.3797, 1], are
     both PROVED (computer-assisted). So within γ ≤ 1 the threshold is bracketed in
     (0.379653, 0.3797), a width of 5 × 10⁻⁵. γ > 1 is covered only by float scans, and monotonicity is not shown.
   - A necessary-and-sufficient condition is open.

Also established: mediation (M) alone constrains nothing, since any A–B interaction fits in three
mediated steps (Ganardi et al.). All the content is in complete records, interleaving and the
product start. And R1/R2 are not needed by Theorem M (M9).

No novelty is claimed anywhere in this note. The contribution is a translation into the
selector framework, and it turns the I67 definitions table into statements that can be checked.

---

## 1. Definitions

All of this is finite-dimensional, as in `selector-statement-v3.md` §4. Axioms A0–A5, R1, R2
and A6 (L, H, C′) are used as stated there.

**Systems.** There are two regions, A and B, and a **mediator G**, a third system with its own
Hilbert space H_G. G may be spatially extended. §4 already makes spatially extended composites
licit systems. G is **inaccessible**: experimenters apply instruments to A and B only. This is
the GGS assumption ("unless one performs measurements directly on G (which we assume is not
possible)", GGS 2022 p. 5). A1 (completeness) applies to G as to any system: its dynamics is
defined when it is entangled with anything.

**Selection events of G.** The theory may supply selection events on G alone. Each one is an
instrument {K_r} on H_G ⊗ id_AB with a record r. R1 and R2 apply to G's events in the §4
wording. The reader is an instrument within the A2 class, in principle, even though no
experimenter in the BMV setting holds one.

**Mediation (M): "A and B interact only through G."** Between preparation and the final readout,
the joint evolution of A, B and G is an ordered circuit. Each step is one of the following:

- (a) a channel on AG ⊗ id_B;
- (b) a channel on BG ⊗ id_A;
- (c) an instrument or selection event local to A, or local to B (A6-L);
- (d) a selection event of G alone.

No step acts jointly on A and B. This is GGS Condition 2 word for word: "the circuit decomposes
into a sequence of transformations on AG and BG" (GGS 2022, p. 4). It is the *circuit locality*
of Di Biagio et al. (arXiv:2305.05645) and the "subsystem locality" in their p. 1 wording.

> **Name clash, recorded again (I67).** The framework's A6-L, called "event locality", is what
> Martín-Martínez & Perche (PRD 108, L101702 (2023)) call **system locality**. Their "event
> locality" is relativistic causality, which is a different property. M is also a system-locality
> statement. Nothing in M refers to spacelike separation. GGS (p. 5) make the same point: the
> theorem "does not require that A and B are space-like separated". Spacelike separation is how
> an experiment would *enforce* M, not part of M.

**M alone constrains nothing.** M allows any number of rounds. With a quantum G, *any* A–B
interaction can be built inside M: "first exchanging A and M, applying the interaction on BM and
finally swapping A and M back" (Ganardi et al., arXiv:2303.12428, §"Inaccessible mediator").
So all the content of the theorems below sits in the classicality premises (M-C and I) and the
product start (P), not in M. This is why Proposition 1 is refuted so cheaply (M1). Ganardi et
al.'s own notion, *decomposability* λ = λ_BM ∘ λ_AM, is a **single** round with a quantum
mediator. It has content without any classicality premise, and it is a different, stronger
constraint on the circuit than M.

**Product start (P).** The input is ρ_AB ⊗ γ_G with ρ_AB separable.

**Complete records (M-C).** The average channel of every selection event of G is
entanglement-breaking. Equivalently, it has *some* rank-one Kraus representation
K_r = |φ_r⟩⟨χ_r| (Horodecki, Shor & Ruskai 2003). The condition is stated for the channel, not
for one particular set of Kraus operators: {I/√2, Z/√2} and {P₀, P₁} are the same channel. This
is an extra axiom. Neither R1 nor R2 implies it, and it does not imply R1 (M9). It is a
condition on the event itself, not on reading it. The granularity clause in R1 ("at the granularity of the theory's own
selection structure") does not supply it either: a coarse selection structure read at its own
granularity passes R1.

**Interleaving (I).** A G event of type (d) occurs after every type-(a) or type-(b) step, before
G takes part in its next interaction. A final event after the last step is not needed for
ρ_AB, because tracing out G after an (a) or (b) step leaves ρ_AB separable anyway.

## 2. The refutation and the theorem

**Proposition 1 (REFUTED as posed; WITNESS).** M + P + R1 + R2 on G, with G events after every
step, do not imply that ρ_AB stays separable.

*Witness (M5).* G = ℂ³, starting in (|0⟩ + |2⟩)/√2, so both record values occur, each with
probability ½. The record events are the Lüders instrument {P₀₁, P₂}. The coupling is a CNOT
from A into the {0,1} block, then a CZ from that block onto B, then the CNOT again, with a record
event after each step. When r = 2 nothing couples, and the branch stays product. The checks
show:

- M5a: the branches have orthogonal supports, so R1 holds;
- M5b: inserting the reader leaves every post-event state of G ⊗ ancilla unchanged
  (symbolic, 36 free entries), so R2 holds;
- M5c: conditional on r = 01, det ρ_AB^{T_B} = −1/16, so A and B are maximally entangled. The
  average over both outcomes is also entangled (the det value is in the results file).

**Theorem M (PROVED; prior art, cited below).** M + P + M-C + I imply three things:
- the state of A, G and B is fully separable (A | G | B) after every G event;
- ρ_AB is separable at all times, including directly after an (a) or (b) step, when A and G (or
  B and G) can be entangled;
- every A–B state conditioned on a history of G's records is separable.

R1 and R2 are not used anywhere in the proof.

*Proof.* The set of fully separable states is preserved by type-(c) steps and type-(d) steps.
Take a fully separable state Σ_k α_k ⊗ γ_k ⊗ β_k and apply a type-(a) step. It becomes
Σ_k X_k ⊗ β_k, where each X_k is an arbitrary A–G state. By I, a complete-record event follows.
Under M-C its average channel has a rank-one Kraus form, E(Y) = Σ_r ⟨χ_r|Y|χ_r⟩ |φ_r⟩⟨φ_r|, which is a measure-and-prepare,
entanglement-breaking channel (Horodecki, Shor & Ruskai, Rev. Math. Phys. 15, 629 (2003)).
Then (id_A ⊗ E)(X_k) = Σ_r Tr_G[(1 ⊗ |χ_r⟩⟨χ_r|) X_k] ⊗ |φ_r⟩⟨φ_r| is A | G separable, so the
whole state is fully separable again. Each record-conditioned branch is one term of the sum and is
separable too. Type-(b) steps work the same way with A and B swapped. P supplies a fully
separable start. Directly after an (a) step, ρ_AB = Σ_k Tr_G X_k ⊗ β_k is separable. ∎

*Continuous record labels.* The proof uses only that each G event's average channel has the
measure-and-prepare form, with its branches as the terms. If the record is a continuous label x
(for example a Gaussian homodyne outcome) on a finite-dimensional G, the event's channel is
E(Y) = ∫ Tr[M(dx) Y] σ_x for a POVM M and prepared states σ_x. That is entanglement-breaking, and
the same argument runs with integrals in place of sums. Holevo, *Probl. Inf. Transm.* 44, 171
(2008), arXiv:0802.0235, gives this representation in infinite dimensions too (cited at record
level; the full text was not read). So Theorem M holds with continuous records. The record is a
classical label, as v3 §2 item 8 treats selection records, not a quantum register that would
make G infinite-dimensional.

**Controls, one per premise.** Each one breaks exactly one premise of Theorem M, and each one fires.

| check | premise broken | result |
|---|---|---|
| M1 | no records on G at all | det = −1/16, entangled |
| M2 | none: rank-one Z-records after every step | det = 0, separable (the theorem) |
| M3 | M-C (and R1) broken: a dephasing channel of strength p is not entanglement-breaking for p < ½. At p = ½ it is complete dephasing, so M-C holds there | det = −(1−2p)⁴/16. Negative on all of [0, ½), zero only at p = ½. The control has support across the whole range, as house rule §6 requires |
| M4 | I: one complete record, only after the last step | det = −1/16 |
| M5 | M-C: block records with R1 + R2 exact, both outcomes occurring | det(r = 01) = −1/16 |
| M9 | none of the premises: M-C, I, P and M all hold, but **R1 fails** (measure-and-reset K₀ = \|0⟩⟨0\|, K₁ = \|0⟩⟨1\|; the two branches are identical) | separable. The theorem does not need R1 |
| M6 | P: G diagonal in the ± basis at every time, only one G–B step, input correlated across G \| AB (Krisnanda et al. 2017 Eq. 7; Pal et al. 2021 Sec. 2.1) | A–B goes from separable (det 0) to maximally entangled (det −1/16) |
| M7 | M: one direct CZ(A,B), with G completely dephased throughout | det = −1/16 |

M6 is the published "localisation" effect. A classical mediator moves pre-existing correlation
into the A–B cut and creates no new entanglement (Pal et al. 2021). It is included here only as
the control for P.

**Prior art for Theorem M.** None of the following is ours.

- **GGS 2022 Theorem 1 restricted to quantum theory.** Their proof inserts "a resolution of the
  identity for G (which is possible if and only if G is classical)" in each round. In a
  quantum G, that is M-C + I. They also assume product initial conditions (P) and Condition 2 (M).
- **Krisnanda, Zuppardo, Paternostro & Paterek, PRL 119, 120402 (2017), arXiv:1607.01140.**
  Their Theorem bounds entanglement gain across the cut by the discord D_{AB|C}. Their Eq. (8)
  and the text around it state that for the uncorrelated start ρ_AB ⊗ ρ_C, a classical C gives
  no gain in A:B.
  Discord zero is weaker than M-C at every step, so their result is the stronger one. They also
  note that "in general, entanglement gain in the partition A:B does not signify the
  non-classicality of C". M6 is that remark.
- **Pal, Batra, Krisnanda, Paterek & Mahesh, Quantum 5, 478 (2021), arXiv:1909.11030.** Gain
  through a classical mediator is bounded by the initial mutual information I_{AB:M}(0)
  (their Eq. 3). This is the quantitative form of why P is needed.
- **The LOCC theorem** underneath all of these, as in Bose et al. (2017) and Lami, Pedernales &
  Plenio (PRX 14, 021022 (2024)). With M-C + I, the circuit is local operations plus
  communication through a classical register.

Marletto & Vedral (PRD 102, 086012 (2020)) and Di Biagio et al. (arXiv:2305.05645) were read
in full text for I67 (literature note D, §2b and §4.14). Those reads found no quantum-restricted
statement in this form. Marletto & Vedral work in constructor theory, and Di Biagio et al. derive
circuit locality from microcausality. Both are cited here only for definitions. This pass
verified Krisnanda et al. and Pal et al. against their arXiv full text. The GGS 2022 reference
list (Quantum journal page) cites Bose et al. 2017 [18], Marletto–Vedral 2017 [19] and Krisnanda,
Tham, Paternostro & Paterek, npj QI 6, 12 (2020) [17]. It does **not** cite Krisnanda et al.
PRL 2017.

## 3. R2 versus GGS classicality (question 2)

**Lemma R (PROVED, finite dimensions, quantum theory).** Take a G event {K_r}. R1 is read as
follows: a reader **acting on G alone** (G is inaccessible to A and B, so nothing else could
hold the reader) identifies r with certainty for every input state. R2 is read at the state
level: the reader leaves every post-event state of G ⊗ ancilla unchanged. That is stronger than
v3's statistics-level wording, and every conclusion below that R2 is *weaker* than GGS
classicality carries over to v3's R2 a fortiori.

1. *R1 ⇒ orthogonal ranges.* Feed in the maximally mixed state of G. Branch r is K_r K_r†/d,
   whose support is exactly ran(K_r). A reader on G alone can separate these with certainty only
   if the supports are orthogonal. (With a maximally *entangled* G–ancilla input and a reader
   allowed onto the ancilla, the branch vectors only need Tr K_r†K_s = 0. Measure-and-reset,
   K₀ = |0⟩⟨0| and K₁ = |0⟩⟨1|, passes that weaker test while having identical ranges; M9 is
   the G-only failure.)
2. *R1 ⇒ a non-disturbing reader exists.* Let P_r project onto ran(K_r). The Lüders instrument
   {P_r} reads r with certainty and leaves every branch state unchanged (M5b; M8 is a sanity
   check only, since its Choi-rank and idempotence parts cannot fail). So for a
   reader acting on G immediately after the event, R2 is automatic once R1 holds. R2 has extra
   content only when the reader is restricted, for example to read later, after further dynamics,
   or through an environment. This is the "which observable, and is it QND for the dynamics"
   point in OPEN-ITEMS item 3.
3. *R1 ⇒ block structure.* After the event, G's state is block-diagonal across the P_r, and G
   behaves as ⊕_r B(P_r H_G): a classical label with a quantum block under each value. The
   converse is false: two outcomes with the same range leave every state block-diagonal but are
   unreadable.
4. *R1 + rank-one K_r ⇒ a commutative algebra.* The φ_r are then orthonormal, so G's post-event
   state is diagonal in {φ_r}. The state space is a simplex, and the reader {|φ_r⟩⟨φ_r|} is a
   complete non-disturbing measurement. Conversely, a rank-one event K_r = |φ_r⟩⟨χ_r| with
   orthonormal φ_r satisfies R1, and R2 at the state level.
5. *A nontrivial reader cannot be non-disturbing on all of B(H_G).* If the average channel of an
   instrument is the identity on every state, every Kraus operator is proportional to 1. The reason
   is that the identity channel's Choi matrix has rank one (M8; unitary freedom of Kraus
   representations, Nielsen & Chuang Thm 8.2). Then every outcome probability is
   state-independent and the reader learns nothing. Non-disturbing measurements on restricted
   state sets are classified by Heinosaari & Wolf, J. Math. Phys. 51, 092201 (2010). This item is
   only the trivial edge of that.

**The comparison.**

| GGS notion | quantum restriction | selector counterpart | relation |
|---|---|---|---|
| Classical system (GGS 2022 Def. 1): simplex states, hypercube effects, tensor composition; admits non-disturbing measurements | G's states in a commutative algebra; a complete Lüders reader is non-disturbing | R1 + R2 + rank-one K_r on G's events | Matched at event times, by items 1, 2 and 4: each implies the other, in the forms stated there. GGS ask for this at each interaction round, which corresponds to **I** |
| Fully non-classical = irreducible: no non-disturbing measurements (GGS 2023 Def. 5 and gloss) | B(H_G), a full matrix algebra | G with no nontrivial records (item 5) | Equivalent |
| Reducible, neither of the above | block-diagonal ⊕_r B(H_r) | R1 + R2 **without** M-C | R1 + R2 land here (item 3, one direction only). **Strictly weaker** than GGS classicality, and M5 shows the gap is enough to entangle A and B |

The scope difference from I67 stands. GGS work in arbitrary generalized probabilistic theories,
and everything here is quantum theory (A2). So the selector reproduces only the quantum slice of
GGS. That slice was already in Krisnanda et al. (2017).

## 4. What this changes, and what it does not

- **The I67 table row "mediation premise: Weaker" can be upgraded.** The selector can now
  *state* the premise (M), and the comparison with GGS is now a lemma rather than an analogy.
  The selector's records match GGS's classicality only once M-C and I are added. R2 alone sits
  strictly between "classical" and "fully non-classical".
- **Consequence for reading a BMV result in selector terms.** Suppose a selector-type gravity
  gives G records that are readable and non-disturbing but coarse. Then it is *not* excluded by
  observed entanglement, because Proposition 1 shows coarse records can still mediate
  entanglement. Seeing entanglement under M and P rules out complete records at every round.
  That is GGS's conclusion in quantum dress, and it is not new.
- **Not touched.**
  - The continuum limit, in general. Simultaneous A–G and B–G couplings have no circuit form
    until they are Trotterized. §4b settles one two-qubit feedback model exactly. §4c shows that
    fast complete monitoring of G is not enough for simultaneous non-commuting couplings. The
    general case remains the framework's largest gap, now with a mediator in it. Di Biagio et al. derive circuit locality from microcausality for a scalar
    field. Nothing here does.
  - The Trillo–Navascués Diósi–Penrose entanglement is now placed in §4a.

## 4a. Where the Trillo–Navascués step sits in the circuit (pass of 3 December 2026, follow-up)

**Result: SKETCH, with exact witnesses.** The full Diósi–Penrose model (Trillo & Navascués, PRD 111,
L121101 (2025), arXiv:2411.02287, Eqs. 10–11, with the Tilloy–Diósi measurement-plus-feedback
reading behind it) has two steps:

1. **The feedback step is a legitimate classical-mediator step.** The classical field Φ is
   sourced by the records and acts on each mass through a local, classically controlled
   unitary. TN state that the back-reaction operator Ŵ_G "is local" and "cannot generate
   entanglement by itself". In circuit terms this is a type-(a) or type-(b) step controlled by
   a G whose state is diagonal. It satisfies M-C.
2. **The monitoring step is not.** The records come from a weak measurement of the smeared mass
   density whose noise is correlated across space. TN call it "the instruments carrying the
   prior weak measurement ... were assumed correlated". Check N1 shows, symbolically in the record
   values and kernel entries, that the record-resolved Kraus operator is entangling across A | B
   **exactly when the A–B cross-kernel is nonzero**. So, from the product input |++⟩, every
   record-conditioned A–B state is entangled. Some inputs, such as |00⟩, stay product. The
   records in N1 are continuous (Gaussian). Theorem M covers continuous record labels (see the
   remark after its proof), so the step from N1 to "no M + P + M-C + I circuit" holds. Theorem M's conditional clause says no circuit obeying M + P + M-C + I can do that.
   This holds whether or not there is feedback.

**So any circuit for the DP model must break one premise, and there are two ways to read it.**

- **Keep M, P and M-C, break I.** This is Tilloy and Diósi's own representation: the
  non-diagonal kernel "encodes the entanglement of the fictitious detectors", which are
  "initially entangled probes" (Tilloy & Diósi 2016 App. A.3 and 2017; translated in OPEN-ITEMS
  item 7, pass 4). Counting the detectors as part of G, G carries quantum correlation between its
  A-side and B-side couplings, and its complete record is taken only after both. The record
  event itself is complete (N2), so only I fails. The field Φ is
  classical, but G as a whole is not classical in the theorems' sense.
- **Treat the detectors as fictitious, as TD say.** Then the monitoring is one joint instrument on
  A and B. That is a step of neither type (a) nor type (b), so it breaks M. This is TN's
  reading: the dynamics does "not necessarily decompose into sequences of pair-wise
  interactions".

Neither reading contradicts the GGS, Marletto–Vedral or LOCC theorems. Both reproduce what
Marletto, Oppenheim, Vedral & Wilson (arXiv:2511.07348, p. 4) set aside as entanglement
"via correlated environmental noise", citing TN.

**Discrete model (N2–N5).** G is two probe qubits (the detectors). The steps are A→probe_A,
B→probe_B, a complete record of both probes, and feedback X_B controlled by the record parity.
The records reveal only a ⊕ b, which is the parity instrument of the catalog audit §4.

| check | change | det ρ_AB^{T_B} |
|---|---|---|
| N2 | entangled probes + feedback (M and P hold; I fails) | −1/16, entangled |
| N3 | same records, no feedback | 0, separable on average, the discrete counterpart of the audit's §3.1 proof for monitoring-only DP |
| N4 | classically correlated probes + feedback | 0, separable: the probes' entanglement is the resource |
| N5 | entangled probes, complete G record after the A step and after the feedback (I restored) + feedback | 0, separable (Theorem M) |

This reproduces the pattern the catalog audit found numerically in TN's own model: negativity
9.6 × 10⁻⁵ with the feedback-induced Hamiltonian and none with it removed. N3 and N2 are the
discrete versions of those two cases. The selector bookkeeping (shared noise / records /
feedback, I67) is therefore refined:

- the feedback is necessary but legitimate on its own;
- the quantum resource is the correlation of the monitoring instruments;
- in circuit language that correlation is a violation of I, or of M, depending on
  whether the detectors are counted as part of G.

**Limits.**
- The model is discrete: two-level masses and parity records rather than TN's Gaussian records
  and 1/|x−y| kernel. N1 is the exact bridge, and it holds for Gaussian Kraus operators with any
  2 × 2 kernel. It is not a derivation of TN's master equation from a circuit.
- TN's arXiv LaTeX source (v2) was read. Their master equation is the measurement-plus-feedback
  construction:
  - the mass density is measured continuously by devices with "prior correlations between the
    measurement devices", with noise ∝ ∇²δ, citing Tilloy & Diósi 2016;
  - the outcomes source the classical Φ_c, and a local back-reaction Ŵ_G is applied;
  - then "after tracing out the classical field, one arrives at" Eqs. 10–11.
  They cite this derivation (TD16) rather than re-derive it in an appendix. The "commutes with
  local operations" remark in their Appendix B is a symmetry of the Lindbladian under local
  position-diagonal maps, used to reduce to canonical input states. It is not a locality or LOCC
  claim.
- No novelty is claimed. TN identify the correlated instruments themselves. This section only
  writes their diagnosis in the M / P / M-C / I vocabulary.
- **Closest prior art for this whole section, found after it was written:** Miki, Li, Ma, Liu &
  Chen, "Linear monitoring-feedback model for linearized gravity", arXiv:2611.17642 (November
  2026). They sort monitoring-feedback models of gravity by ancilla correlations:
  - Regime II (local sensing) "is LOCC even when each ancilla is internally squeezed or
    correlated" and "cannot produce gravity-induced entanglement" (Secs. II.1, IV.3.1);
  - Regime III (cross-object quantum correlations in the ancilla inputs) "lies outside" LOCC and
    can generate entanglement, reproducing linearized quantum gravity (Sec. VI.1).

  §4a's two readings are their Regime III in this framework's words. Their DP discussion
  (Sec. V.1.1) treats DP as single-body monitoring (Regime I) and, in the part read verbatim
  (about 60% of the paper), does not discuss TN. On N1's reading, TN's two-body cross-kernel would
  sit in their Regime III. That is a consistency remark, not a correction of their paper; their
  Sec. VII and appendix were not read verbatim.

## 4b. The same split in continuous time (pass of 3 December 2026, second follow-up)

§4a used a discrete model. This section asks whether the placement survives continuous-time
measurement plus feedback, the form the DP model actually has. That is a small instance of the
framework's largest named gap, the continuum limit.

**Model.** Two qubits with "mass" operators Z_A, Z_B. Feedback follows Wiseman & Milburn
(PRL 70, 548 (1993)): a measured operator c, a feedback Hamiltonian I(t)F, and the unconditional
master equation ρ' = D[c]ρ − i[F, cρ + ρc†] + D[F]ρ.

- **Joint record.** One record of the summed "mass", c = √k (Z_A + Z_B), fed back as
  F = g (Z_A + Z_B). This is the DP/Tilloy–Diósi structure, where the monitored density at a
  point carries both masses.
- **Local records.** Each mass is monitored on its own and its record steers the other mass:
  c_A = √k Z_A → F_A = g Z_B, and c_B = √k Z_B → F_B = g Z_A. This is the structure of
  Kafri, Taylor & Milburn (NJP 16, 065020 (2014)).

**Results (exact, `mediator_axioms_exact.py` W1–W5).**

| check | statement | status |
|---|---|---|
| W1 | joint: det ρ_AB^{T_B} = −8g²k(g⁴ + 4g²k + k²) t⁴ + O(t⁵), negative for every k, g > 0. Control g = 0 gives 0 | PROVED (symbolic in k, g) |
| W3 | joint at k = g = 1, all t: det = −e^{−8t} sin²(4t) [1 + e^{−16t} − 2e^{−8t} cos²(4t)]/32. The bracket equals (1 − e^{−8t})² + 2e^{−8t} sin²(4t) > 0, so A and B are entangled at every t > 0 except t = nπ/4. At any g² = k all rates scale by k, so the same formula holds with t → kt, and the exceptional times are nπ/(4k) | PROVED (closed form; scaling argument for general g² = k) |
| W2 | local: det = (g² − k)²(g⁴ + 6g²k + k²) t⁴ + O(t⁵) ≥ 0 | PROVED (leading order) |
| W4 | local at k = g = 1 (and, scaling t → kt, at every g² = k, the only set where W2 is zero), all t: det = (cosh 8t − cos 8t)(cosh 8t + cos 8t − 2) e^{−16t}/64 ≥ 0, since cosh τ + cos τ = 2 Σ τ^{4n}/(4n)! | PROVED (closed form + scaling) |
| W5 | control: each closed form fails against the other model's determinant | control fires |

For local records at general k and g, at all times: **PROVED modulo one cited limit theorem**.
KTM 2014 state the same conclusion ("cannot create entanglement"). The argument:
- Discretize time. Each step is a weak measurement of Z_A, with a continuous record that is
  complete at once (I holds), followed by the feedback unitary exp(−i g Z_B I_A dt) on B, and the
  same with A and B swapped. Each step is a local instrument plus classically controlled local
  unitaries, so it preserves separability by Theorem M, which covers continuous labels. So does
  any finite product of steps.
- The Wiseman–Milburn feedback master equation, including its D[F] term, is the dt → 0 limit of
  exactly these steps: Wiseman & Milburn, PRL 70, 548 (1993), and *Quantum Measurement and
  Control* (Cambridge University Press, 2009). This is the cited step; it was not re-derived here.
- In finite dimensions the separable states form a closed set, so a pointwise limit of
  separability-preserving maps preserves separability.

The first review's float scan (g ∈ [0.05, 3], t ≤ 3; not committed to the repo) found no
negative determinant. That is regression evidence, not proof.

**Reading.** The discrete §4a placement survives the continuum limit in this model. What decides
the outcome is joint versus local records, not discrete versus continuous time:

- with a joint record plus feedback, A and B entangle immediately for any nonzero feedback;
- with local records plus the same kind of feedback, they do not: exact at leading order and on
  g² = k, and proved in general modulo the cited Wiseman–Milburn limit;
- the joint record alone, with g = 0, is the monitoring-only case, separable on average, as the
  catalog audit §3.1 proves.

None of this physics is new.
- Feedback from a collective (summed) QND measurement producing deterministic entanglement is
  feedback spin squeezing: Thomsen, Mancini & Wiseman, PRA 65, 061801 (2002). There, continuous
  atom-number measurement fed back yields reproducible squeezing.
- The local-record case is KTM 2014.
- The DP instance is TN 2025.

Three OpenAlex queries for a paper linking DP gravitationally induced entanglement to
feedback spin squeezing found none. The nearest work is Miki et al. 2026 (above), whose
local/non-local ancilla regimes contain §4b's local/joint split; that paper does not mention spin
squeezing in the part read. Also relevant: Tilloy, "General quantum-classical dynamics as
measurement based feedback", SciPost Phys. 17, 083 (2024), which writes general hybrid dynamics
in exactly this measurement-plus-feedback form.

**Record correlation is necessary but not sufficient (W6–W7).** Two channels:
c₁ = √k (Z_A + ε Z_B), fed back as F₁ = g Z_B, and c₂ = √k (Z_B + ε Z_A), fed back as
F₂ = g Z_A. At ε = 0 this is the local model. At ε = 1 *both* records read the summed mass, but
each record still steers only one side.

- W6 (symbolic in ε and g, k = 1): det = (ε² + g² − 1)²(ε⁴ + 2ε²g² + 6ε² + g⁴ + 6g² + 1) t⁴ + O(t⁵),
  which is ≥ 0 for every ε.
- W7 (ε = g = k = 1, all t, closed form): det = e^{−24t}[2cosh 12t − 2cosh 8t + 2cos 8t − 2]
  [2cosh 12t + 2cosh 8t − 2cos 8t − 2]/256. The second bracket is ≥ 0 because cos ≤ 1. The
  first has all Taylor coefficients positive: the t^{2n} coefficient is 12^{2n} − 2·8^{2n} for
  odd n and 12^{2n} for even n, checked for n ≤ 6 and true in general since (3/2)² > 2. So
  det > 0 for all t > 0, and **at this point** the model never entangles (PROVED).
- W8 (ε = 3/5, g = 4/5, an interior point of the circle ε² + g² = 1 where W6's leading
  coefficient vanishes): **separable for all t**, by a computer-assisted proof. Every state in
  §4b has the pattern ρ = ¼[[1,u,u,w],[ū,1,c,ū],[ū,c,1,ū],[w,u,u,1]] with u = r e^{−iφ}, and
  exactly det ρ^{T_B} = −B/256, where
  B = −(1−c)(1−w)[(1+c)(1+w) − 4r²] + 8r² sin²φ [(c+w) − 2r² cos²φ]
  (a symbolic identity, checked). At the circle point, in units τ = 4t/5, r² = e^{−10τ},
  φ = 4τ, c = e^{−4τ} and w = e^{−16τ}. The proof that B < 0 on (0, ∞) has three pieces:
  - small τ ≤ 0.02: exact Taylor coefficients b₀ … b₅ = 0 and b₆ = −640000/3, a rigorous tail
    bound (B is a sum of 13 exponentials, Σ|α| = 24, |z| ≤ 40), and interval arithmetic on
    B/τ⁶;
  - 0.02 ≤ τ ≤ ½: interval arithmetic with adaptive bisection (mpmath.iv, 50 digits);
  - τ ≥ ½: an elementary bound (0.84 > 0.015).

  Control: the same certifier, applied to the joint-record model W3, refuses to certify (B > 0
  there). This control is rejected at the certifier's first gate (sign of the leading coefficient),
so the tail-bound, box and middle-interval stages are not exercised by a failing control.
Sanity: with c = 1 the formula reproduces W3's closed form (checked by hand by the second review;
not in the script).
- For the rest of the family (WITNESS only): W6 covers leading order, and W7 and W8 cover two
  points, one on the circle and one off it. The first review's float scan (ε ∈ [−2, 2],
  g ∈ [0.05, 3], t ≤ 3; not committed) found no negative determinant. A proof over the whole family is not attempted.

Within measure-and-feedback models of this kind, records correlated with both masses are
*necessary*, by the local-record argument above (Miki et al. 2026, Regime II, state the same for
their linear models). They are not *sufficient*: W7 proves that at one
point. Necessity outside measure-and-feedback models is not shown. In this family, entanglement
appeared only with one joint record that steers **both** masses (W1/W3). That is the DP structure: the field Φ_c sourced
by the records acts on every mass. Section 4a's placement refines accordingly. The non-classical
ingredient is a correlated record **and** its feedback to both sides. Neither alone is enough
(N3: correlated records without feedback; W7: correlated records each fed back to one side).

*Merge note, 9 December 2026.* The next paragraphs come from Jett's `sourcing/pass-1` branch,
which was written in parallel with this branch. Two things to keep straight:

- **Check labels collide.** The "W8" and "W9" named in the two W6-circle paragraphs below are the
  check IDs inside `w6_circle_exact.py` (W8a–W8d) and `w6_circle_allt_exact.py` (W9). They are
  not the W8 (computer-assisted proof at ε = 3/5, g = 4/5), W9 or W10 defined earlier in this note.
  The all-t circle proof below supersedes the single circle point that this note's W8 covers.
- **Ganardi et al. was read in full on both branches** and both reached the same verdict: the
  measure does not separate the joint and cross-talk models. The fuller pass-1 write-up is kept
  below. Two points from this branch's read (LaTeX source) that it does not repeat: their
  single-round non-decomposability is the closest published counterpart of TN's "not pair-wise",
  while this note's M is multi-round and needs M-C + I to say anything (§1); related earlier
  work is Krisnanda, Ganardi, Lee, Kim & Paterek, arXiv:1804.09925, "Detecting
  non-decomposability of time evolution via extreme gain of correlations".

**The W6 circle, settled at leading order (pass of 4 December 2026).**
W6 leaves one point open: on the circle ε² + g² = 1 the t⁴ coefficient
vanishes, and "nothing here settles" what happens there. It is now
settled at leading exact order, by an independent re-derivation of the
determinant series (Leibniz formula over the 24 permutations; check
`w6_circle_exact.py`, new W8 checks, registered in
`verify_all_exact.py`): on the circle,
det ρ_AB^{T_B} = (1024/3)(1 − ε²) t⁶ − (16384/3)(1 − ε²) t⁷
+ (131072/45)(1 − ε²)(ε² + 15) t⁸ + O(t⁹),
so for small t > 0 the determinant is strictly positive whenever
ε² < 1, and identically zero only at ε = ±1 (g = 0, the no-feedback
control, where det ≡ 0 exactly). The t⁴ zero on the circle is not the
onset of entanglement — the next order is positive, not negative.
Controls: the same computation reproduces c₀ = c₁ = c₂ = c₃ = 0 and c₄
equal to the W6 formula exactly, and the partial sum to t¹² at
(ε, g) = (1/√2, 1/√2), t = 0.05 agrees with the direct full-exponential
determinant to < 1e-9. Numerically (not exact): the negativity is zero
at every sampled circle point (θ = 0°–90° in 15° steps, t = 0.05–1.0)
and in a fine scan at t = 0.1, 0.3, so no entanglement is seen on the
circle out to t = 1. What is still not proved is separability on the
circle for all t: the exact statement is the leading order only, and
the numeric scan is regression evidence. The circle does not entangle
at leading order, and nothing here suggests it does later.

**The W6 circle, settled for all t (pass of 4 December 2026).**
The leading-order result above left one point open: separability on the
circle for all t. It is now proved, exactly. Grouping the 24 Leibniz
terms of det PT(rho(t)) by their exponent on the circle (same L matrix as
W8, reduced mod g^2 = 1 - eps^2) gives 13 distinct exponents, and the sum
collapses to a closed form (check `w6_circle_allt_exact.py`, new W9
checks, registered in `verify_all_exact.py`):
256 det rho_AB^{T_B} = (1 - e^{-8t})^4
    - 16 e^{-16t} [sinh^2(4 eps t) + sin^2(4 g t)]^2.
Positivity for every t > 0 with eps^2 < 1 is then one elementary
inequality: sinh^2(4 eps t) + sin^2(4 g t) < sinh^2(4 t). Indeed
(1 - e^{-8t})^2 / (4 e^{-8t}) = sinh^2(4t), and
sinh^2(4t) - sinh^2(4 eps t) = sinh(4(1+eps)t) sinh(4(1-eps)t)
    > 16(1-eps^2) t^2 = (4 g t)^2 >= sin^2(4 g t),
using sinh(x) > x for x > 0 and sin^2(x) <= x^2. At eps = +/-1 (g = 0)
both sides are equal and det == 0 identically, the no-feedback control.
Since det PT(rho(t)) > 0 for every t > 0, and the partial transpose of a
two-qubit state has at most one negative eigenvalue (Sanpera, Tarrach &
Vidal, Phys. Rev. A 58, 826-830 (1998)), PT(rho(t)) has no negative
eigenvalue at all, so rho(t) is separable on the circle for all t by the
Peres-Horodecki criterion (Peres, Phys. Rev. Lett. 77, 1413-1415 (1996);
Horodecki, Horodecki & Horodecki, Phys. Lett. A 223, 1-8 (1996)) — the
same det-PT certificate this note already uses. The W6 cross-talk
analysis is now complete: correlated records fed back cross-wise never
entangle, at any time, on or off the circle. What this does not do: it is
a statement about this two-qubit toy model only. It says nothing about
continuous records, field mediators, or the continuum limit (OPEN-ITEMS
item 1), where Miki et al. are the literature's version, not the repo's.

**Ganardi et al. — full text read, measure checked (pass of 4 December 2026).** Ray Ganardi, Ekta Panwar, Mahasweta Pandit, Bianka Wołoncewicz & Tomasz Paterek, "Quantitative Nonclassicality of Mediated Interactions", PRX Quantum 5, 010318 (2024), DOI 10.1103/PRXQuantum.5.010318 (full text read — IAEA-hosted PDF of the published article; the APS page was blocked earlier). Classical mediated interaction means [H_AM, H_BM] = 0; a unitary is decomposable if U = U_BM U_AM, a map if λ = λ_BM ∘ λ_AM (their Eq. 2); the degree of non-decomposability d^DEC(λ) is the distance to the set DEC (Eq. 5), lower-bounded by violation of the correlation bound Q_{A:MB} ≤ sup Q_{A:M} + I_{AM:B}(ρ₀) (Eqs. 4, 7). For an inaccessible mediator, DEC(m) is the set of AB maps with a decomposable dilation using a mediator of dimension ≤ m, and the A–B-only bound is Q_{A:B}(ρ_t) ≤ sup Q_{X:M} + I_{A:B}(ρ₀) for λ ∈ DEC(m) (Eq. 14), with the violation lower-bounding D^DEC(m)(Λ_AB) (Eq. 18). In the gravity application (Sec. IV.D, Eq. 19) with Q the relative entropy of entanglement, classical (zero-discord) states plus decomposable maps cannot grow E_{A:B} — and entanglement must exceed sup E_{X:M}, a dimension-dependent threshold, to prove nonclassical *interactions* rather than nonclassical states. **Verdict on the question this section left open: the measure does not separate the joint and cross-talk models beyond what W1–W7 already prove.** It fires on the joint model (W1/W3) exactly where det-PT fires: entanglement gain from a product start violates Eq. (19) (the sup is 0 for a classical mediator), so the joint map has no decomposable dilation with a classical mediator — the quantitative form of the exclusion M5/GGS already give. It stays silent on the cross-talk family (W6/W7): no entanglement gain, so Eq. (19) is never violated, and with Q the mutual information the bound is loose (the sup is the 2-bit maximum for a qubit mediator). And it does not exclude a *quantum*-mediator decomposable dilation of the joint map at small t: Eq. (14) allows E_{A:B} up to sup E_{X:M} = log d_M = 1 ebit for a qubit mediator, while the joint model's entanglement at t = 0.1 is negativity 0.065 (≈0.18 ebits of log-negativity, from the W3 closed form) — far below capacity. Two adjacent results worth recording: SWAP has no decomposable m-dilation for any m (their App. C.1), and d^DEC_∞ is bounded by the commutator norm ||[H_AM, H_BM]||_∞ (Eq. 12), the Trotter-step form of the non-decomposability the continuum limit (OPEN-ITEMS item 1) is about. Scope note: Ganardi's framework posits a mediator system M with its own Hilbert space; the W-models' "mediator" is a measurement apparatus plus a classical feedback loop, and the joint measurement in W1 is itself nonlocal — the check above is about what the paper's bounds say given the W-models' A–B correlations, not a claim that the W-models sit inside the paper's setting.

**Miki et al. — the DP ↔ feedback-squeezing link, now searched properly (pass of 4 December 2026).** Daisuke Miki, Alfred Li, Yiqiu Ma, Yubao Liu & Yanbei Chen, "Linear monitoring-feedback Model for Linearized gravity", arXiv:2611.17642 (13 November 2026); abstract, introduction, §II and §V–VI read in full text. One linear input–output framework containing KTM, DP and linearized quantum gravity: auxiliary systems monitor positions, records feed back through a chosen gravitational response kernel. Three regimes by ancilla correlations: (I) independent ancillas → single-mass classical-gravity noise floor S_F^min = 2ℏMω_SN²; (II) arbitrary local sensing–back-action correlations, ancillas independent across objects → single-mass floor removable by local squeezing, but the joint force-noise matrix obeys S_AA S_BB − |S_AB|² ≥ 4ℏ²K_AB² (their Eq. 92), the local-classical-channel/no-entanglement bound of Kafri–Taylor and Fabiano et al., derived in their Appendix A — "correlated force noise alone is not evidence for a quantum mediator"; (III) cross-object correlations plus a common nonlocal mediator → the commuting force noises can be jointly squeezed, the masses can entangle, and with a retarded response and suitable input state the scheme reproduces the noise and commutators of linearized quantum gravity. DP is the same structure with ω_DP = ω_SN(x_zp/σ_DP)^{3/2} (their Eq. 91). Reading for this framework: Regime II's determinant bound is the field version of W2/W6 (local records plus cross feedback cannot entangle); Regime III is the W1 joint-record structure lifted to fields — one joint record steering both masses; and the framework locates the "quantumness" precisely — in Regime III it sits in the correlated ancilla input state, not necessarily in the mediator ("this dilation does not, by itself, turn the gravitational channel into a quantum mediator", §II). The earlier "not searched properly" flag on this link is closed.

**Feng–Vedral–Marletto, cross-reference.** Feng, Vedral & Marletto, "Collapse-based models for gravity do not violate the entanglement-based witness of non-classicality", PRD 113, 104055 (2026), arXiv:2503.19774 — already cited in REPORT.md I67 — vindicate the entanglement witness against the DP claim: the entanglement in collapse-based models comes from quantum-like hidden detectors, not the gravitational field, and the models violate locality. That is the §4a placement (N1) in the literature's own words. (Abstract and introduction read, arXiv HTML.)

**Limits.** This is a two-qubit model with commuting diagonal operators and ideal detection
efficiency. TN's continuum kernel and Gaussian wave packets are not modelled. The g² = k point is
where the joint model's ZZ rate 2g√k equals its decoherence rate k + g² (AM–GM). That is the
analogue of the minimal-decoherence condition, which is why both closed forms were taken there.

## 4c. Simultaneous coupling: fast monitoring of G is not enough (pass of 3 December 2026)

**Result: WITNESS (floating-point, with controls that fire) plus an exact algebraic mechanism.**
Script: [`research/2026-12-gravity-ideas/code/i67_mediator_zeno.py`](../research/2026-12-gravity-ideas/code/i67_mediator_zeno.py),
output in `results/i67_mediator_zeno.txt`, run by that folder's `run_all.sh`.

Theorem M needs a *circuit*: A–G steps and B–G steps, with complete records between them. Real
couplings act at the same time. The question here is whether monitoring G ever faster, which
makes its records complete in the limit, recovers the theorem's conclusion. In general it does
not.

- **Model.** Qubits A, G, B. H = g(Z_A Z_G + Y_G Z_B), input |+++⟩. G is dephased at rate γ in
  the X, Y or Z basis.
- **With X-basis records, entanglement survives arbitrarily fast monitoring.** The maximum
  negativity is 0.1036 at γ = 64 and at γ = 256. Second-order adiabatic elimination of G (the
  Zeno limit) gives the same 0.1036. Meanwhile G's coherence in its record basis falls as 1/γ:
  γ times that coherence is 1.01. So a mediator that is classical up to O(1/γ) still produces
  order-one entanglement, over times of order γ/g².
- **With Y- or Z-basis records, it vanishes in the limit γ → ∞** (control; below 10⁻⁶ at
  γ = 256). C3's printed 0 comes from a coarse time grid; on a fine grid the transient at
  γ = 256 is about 6.5 × 10⁻¹⁰. W9 proves the Z-record case entangles at every finite γ.
- **With commuting couplings, there is never any entanglement** (control; H = g(Z_A Z_G +
  Z_G Z_B) at γ ∈ {0, 4, 64}). These are Ganardi et al.'s "classical interactions".
- **Mechanism.** The identity [Z_A Z_G, Y_G Z_B] = −2i Z_A X_G Z_B is exact: a genuine
  three-body term that no circuit of A–G and B–G steps contains. Its G-part, X_G, is diagonal in
  the X record basis, so the Zeno projection keeps it. *Interpretation*, not a computed
  statement: it acts as an effective A–B interaction controlled by G's record. The computed
  effective generator is the dissipator with jumps K = Z_A ∓ iZ_B (Proposition Z's form). In the Y or Z basis it is off-diagonal and is projected out. The general mechanism,
  Zeno dynamics and strong-damping limits, is known: Facchi & Pascazio, PRL 89, 080401 (2002);
  Burgarth, Facchi, Nakazato, Pascazio & Yuasa, Quantum 3, 152 (2019).

**Proposition Z: a sufficient condition for the strong-monitoring limit object.** PROVED for the
limit generator below. The step from that generator to the actual dynamics at large γ is cited
or sketched, not proved here.

*Setting.* G is monitored completely in a basis {|g⟩} at rate γ, and we assume **P L₁ P = 0**:
the couplings have no diagonal part in the record basis. This holds for C7 and for the threshold
model, where T₀₁ and T₁₂ have zero diagonals. Rescaling time by γ, second-order adiabatic
elimination gives, on G-diagonal states, the generator

L_eff = (2/γ) Σ_{g≠g′} D[K_{g′g} ⊗ |g′⟩⟨g|],  K_{g′g} = (H_AG + H_BG)_{g′g} = A_{g′g} + B_{g′g}.

The algebraic form, including the extra P L₁ P term when it is nonzero, is checked numerically for
X, Y and Z records (C6, relative residual about 10⁻¹⁶). C6 checks the algebra only. That L_eff
approximates the true dynamics on times of order γ needs a second-order strong-damping result.
Burgarth et al. (Quantum 3, 152 (2019)) give the first-order limit e^{tPL₁P}; for the
second-order statement this note relies on the standard adiabatic-elimination argument, which is
not proved here. When P L₁ P ≠ 0 the two time scales mix, and the slow limit involves a secular
average. The proposition is not claimed in that case. (The second review checked that the qubit
Z-record example still stays separable after secular averaging, but no general claim is made.)

*Condition: no shared transitions.* For every g ≠ g′, A_{g′g} = 0 or B_{g′g} = 0. That is, no
transition of G is driven by both A and B.

*Claim.* Under this condition, ρ_AB stays separable.

*Proof.* Let 𝒞 = {Σ_g σ_g ⊗ |g⟩⟨g| : each σ_g a separable positive operator on A ⊗ B}, a
closed convex cone. Under the condition, each jump operator K_{g′g} acts on A alone or on B
alone. Then each term's semigroup maps 𝒞 into itself: its no-jump part is a local operator in
each sector, and its jump part moves a local image into sector g′, adding a separable operator.
(The set with a single product per sector, Σ_g p_g ρ_A^g ⊗ ρ_B^g ⊗ |g⟩⟨g|, is *not* invariant;
an earlier version of this proof used it.) The Lie–Trotter product formula for Lindbladians
(finite dimensions), together with closedness of 𝒞, carries this over to the sum. ∎

*Checks.*
- Converse witness: the qubit X-record case has a shared transition (+ ↔ − is driven by both
  Z_G and Y_G) and does entangle (C2).
- Not necessary: commuting couplings also share a transition but never entangle (C4).
- Non-trivial example (C7): a qutrit G with **non-commuting** couplings on disjoint transitions
  (A drives 0↔1, B drives 1↔2; ‖[H_AG, H_BG]‖ = 2.83). Unmonitored it entangles (0.095). With
  level-basis records it gives 0 at γ = 64 and 256.

This is the continuum counterpart of "complete records after every step". In the
strong-monitoring limit, a G jump may be caused by A or by B, but never by both together. It is
a statement about the limit object only. W9 and C9 show that the qubit Z-record model satisfies
"no shared transitions" yet entangles at every finite γ. (That model has P L₁ P ≠ 0, so it is
outside the restricted proposition anyway.)

**Finite monitoring rates are model-dependent** (WITNESS, float; C8, C9). Proposition Z is a
statement about the limit γ → ∞ only.

- *Qutrit, disjoint transitions:* a finite threshold, γ_c ≈ 0.37965 g. Here γ_c means
  sup{γ : entangled at some t}. The value comes from the committed bisection C11, a float
  computation; the second review's independent float runs agree. Below it, A and B entangle
  (minimum partial-transpose eigenvalue −1.4 × 10⁻² at γ = 0.30; C8). Above it:
  - the committed scan C10 covers 18 values of γ from 0.38 to 8 on a fine early-time grid, for
    t ≤ 60, and finds no entanglement (worst minimum −1.1 × 10⁻¹⁶, numerical zero);
  - its control at γ = 0.36 goes to −3.2 × 10⁻³.

  This is float evidence that the set of separable γ is upward-closed (monotone) on [0.38, 8].
  It is not a proof.
- *Qubit, Z records* (also no shared transition; A's coupling is diagonal in the record basis):
  no threshold up to γ = 64. A transient entanglement appears at early times: at γ = 64 the
  minimum is near γt ≈ 2.75 and it stays negative up to γt ≈ 3.7; the minimum eigenvalue at γ = 64 is −1.65 × 10⁻⁷. It vanishes only in
  the limit.

**Why the two models differ at early times (PROVED, exact short-time expansion; W9, W10).**
Expanding ρ(t) = Σ tⁿ Lⁿρ₀/n! exactly through t¹⁰ with γ symbolic gives:
- qubit, Z records: det ρ_AB^{T_B} = −t⁸ + (7γ/5) t⁹ + O(t¹⁰). The entangling term arrives at
  order t⁸, before the monitoring can act (t⁹). So A and B are entangled at short times for
  **every** γ, and there is no threshold.
- qutrit, disjoint transitions: det = (4γ/135) t⁹ − ((371γ² + 120)/9720) t¹⁰ + O(t¹¹). Here the
  monitoring term (t⁹, positive for γ > 0) comes *before* the entangling term. So for every
  γ > 0 A and B start out separable, and whatever entanglement exists below γ_c appears only at
  later times. Control: at γ = 0 the t¹⁰ coefficient is −120/9720 < 0, entangling.

In these two models, which comes first, the entangling order or the monitoring order, decides
whether there are early transients. No general claim is made.

**Threshold, lower side rigorous** ([`mediator_threshold_cert.py`](mediator_threshold_cert.py)).
At γ = 3796/10000 and t = 117/100, the exact rational series for ρ(t), summed to order 45, gives
det ρ_AB^{T_B} = −2.451 × 10⁻⁷. A rigorous bound on the remainder moves it by at most
9.9 × 10⁻¹². So A and B are provably entangled at γ = 0.3796, and **γ_c > 0.3796**, within
0.00005 of the float estimate 0.37965. (A first version certified γ = 0.379, with det
−3.083 × 10⁻⁶; that is superseded.) Control: at
γ = 0.4 the same certifier gives det = +9.4 × 10⁻⁵ and does not certify. The remainder uses the
closed bound x^{N+1}/(N+1)!·(N+2)/(N+2−x). Separability for all time is proved separately at
γ = 0.4 and γ = 1 (below).

*Tightened (T3).* The same certifier at γ = 379653/10⁶ and t = 11686/10000 (near the tangency
time t\*) gives det = −3.165 × 10⁻¹¹, against a remainder bound of 9.4 × 10⁻¹². So
**γ_c > 0.379653** is proved, 6.7 × 10⁻⁹ below the numerical tangency value 0.3796530067… (below).
Control T4: at γ = 379654/10⁶, just above that value, det = +4.7 × 10⁻⁹ and the certifier does not
certify.

**Threshold, upper side at γ = 1: PROVED (computer-assisted;
[`mediator_threshold_upper.py`](mediator_threshold_upper.py)).** At γ = 1, ρ_AB(t) is
separable for **all** t > 0. The time axis splits into three pieces:
- **(0, ½]:** the exact determinant of the order-120 Taylor polynomial. Its first nonzero
  coefficient is 4γ/135 at t⁹. The remainder is bounded rigorously, using ‖L‖ ≤ 2‖H‖ + γ = 4 + γ.
- **[½, 5]:** 868 grid points, each with an interval LDLᵀ certificate of PT(t_j) − c_j I ≻ 0,
  stepped using Weyl's inequality and the Lipschitz bound ‖ρ̇‖_F ≤ 4 + γ.
- **[5, ∞):** the generator is non-expanding in Frobenius norm and ρ_∞ is a fixed point.
  ρ_∞^{T_B} = I/4 + (J − I)/36 exactly, with eigenvalues 2/9 (three times) and 1/3; exact
  Sylvester minors certify it is above I/5; and √3·‖ρ(5) − ρ_∞‖_F ≤ 0.079 < 1/5.

Controls, all of which must and do fail:
- the same certifier at γ = 3/10, below the threshold and entangling, fails at the grid stage near
  t ≈ 0.753 (float shows entanglement first at t ≈ 0.7545);
- a short window T = 2 fails the long-time contraction margin;
- the steady-state check with m = 1/4 > 2/9 fails its Sylvester minors.

The det stage on (0, ½] has no failing control of its own.

Rigour notes:
- The series tails use the closed bound x^{N+1}/(N+1)!·(N+2)/(N+2−x). (The first version used
  mpmath.nsum, a heuristic summation; the second review checked that its values were below the
  closed bound.)
- Scalar margin comparisons use 60-digit floating point without directed rounding. The margins
  exceed rounding by tens of orders of magnitude.

**Also at γ = 2/5: PROVED.** The same script, run as
`python mediator_threshold_upper.py 2/5 12 300` (window T = 12, series order 300, about 13
minutes), certifies separability for all t > 0:
- a degree-1200 exact determinant on (0, ½];
- 3930 interval grid points on [½, 12];
- √3·‖ρ(12) − ρ_∞‖_F ≤ 0.088 < 1/5 after that. The slowest decay rate is γ/2 = 0.2, and the
  steady state is the same, with eigenvalues 2/9 and 1/3.

**And at γ = 77/200 = 0.385: PROVED**, 0.005 above the float estimate of γ_c. The command is
`python mediator_threshold_upper.py 77/200 12 300` and the run takes about 32 minutes:
- a degree-1200 exact determinant on (0, ½];
- 5210 interval grid points on [½, 12];
- √3·‖ρ(12) − ρ_∞‖_F ≤ 0.096 < 1/5 after that, with τ(12) = 1.5 × 10⁻⁹⁹.

The m = 1/4 control fails as required. Raw output:
`results/mediator_threshold_upper_gamma0.385.txt`. At this γ the exact rationals exceed Python's
default 4300-digit string limit, so the script now lifts it.

**And at γ = 381/1000 = 0.381: PROVED**, 0.0014 above the float estimate. The command is
`python mediator_threshold_upper.py 381/1000 12 300` and the run takes about 46 minutes:
- 8381 interval grid points on [½, 12];
- contraction margin 0.099 < 1/5 after that.

The m = 1/4 control fails as required. Raw output:
`results/mediator_threshold_upper_gamma0.381.txt`.

Raw output: `research/2026-12-gravity-ideas/results/mediator_threshold_upper_gamma0.4.txt`.
The run is too slow for the default suite, which certifies γ = 1 and runs the control.

(C10, a float scan over 18 values of γ in [0.38, 8], supports upward-closure but does not
prove it.)

**The threshold as a tangency point** (high-precision numerical, 40 digits, *not*
interval-verified; [`research/2026-12-gravity-ideas/code/i67_threshold_tangency.py`](../research/2026-12-gravity-ideas/code/i67_threshold_tangency.py)).

All 16 sector generators share one characteristic polynomial, for every γ:

λ(λ + γ)(λ² + γλ + 2)((λ + γ)² + 2)(λ³ + 2γλ² + (γ² + 8)λ + 6γ).

The factors (λ + γ)((λ + γ)² + 2) cancel from every ρ_AB entry. So each entry is an explicit sum of
residues over the roots of λ(λ² + γλ + 2)·(cubic): the conserved part, a pair decaying at rate γ/2
with frequency √(8 − γ²)/2, and the three roots of the cubic. The Laplace transforms are derived
exactly (sympy, symbolic γ).

The threshold is where min_t det ρ_AB^{T_B} first touches zero, i.e. the tangency system
det = 0, ∂_t det = 0. Solved at 40 digits:

**γ_c = 0.37965300672820561237833…**, at t\* = 1.16860298306245727938…

Checks:
- K1: the closed form reproduces the exact-rational certificate value −2.450946 × 10⁻⁷ to 12
  digits.
- K2: it is a minimum (∂²_t det = 0.0055 > 0), and the other three partial-transpose eigenvalues
  are 0.19, 0.37 and 0.44.
- K3: the local minimum near t\* is −1.79 × 10⁻⁹ at γ_c(1 − 10⁻⁶) and +1.79 × 10⁻⁹ at
  γ_c(1 + 10⁻⁶) (control pair), and a full scan of (0, 60] at γ_c(1 + 10⁻⁶) stays positive.
- K4: consistent with the rigorous bracket 0.379653 < γ_c < 0.3797 (T3 and the range certificate).

This pins the value but does not prove it. That needs an interval-Newton (Krawczyk) enclosure of
the tangency, plus the monotonicity question below.

**A whole γ-range: PROVED (computer-assisted) for γ ∈ [0.3797, 1].**
[`mediator_threshold_range.py`](mediator_threshold_range.py) certifies that ρ_AB(t; γ) is separable
for *every* t > 0 and *every* γ ∈ [GA, GB]. There are three stages.

- *Stage 1, 0 < t ≤ 1, uniform in γ.* For two qubits, ρ^{T_B} has at most one negative eigenvalue,
  so det ρ^{T_B} > 0 implies separability. The determinant equals t⁹ q(t, γ). The exact Taylor
  coefficients d_n(γ), n ≤ 80, are polynomials in γ with rational coefficients. They are generated by
  [`mediator_threshold_coeffs.py`](mediator_threshold_coeffs.py), take about 9 minutes, and are stored
  in `data/mediator_threshold_dn_K80.json`. The tail beyond t⁸⁰ is bounded by a Cauchy estimate on
  |t| ≤ 4, using |det| ≤ ‖PT‖_F⁴/16 ≤ 9e^{20·4}/16. Adaptive interval boxes in (t, γ) then show
  q > tail.
- *Stage 2, 1 ≤ t ≤ 20, a γ-grid instead of γ-intervals.* At a grid point γ₀, the closed form
  Σ_k c_k e^{λ_k t} is evaluated over interval roots. The poles of each entry are chosen exactly (a
  sympy remainder against each factor of the characteristic polynomial) and asserted simple. Interval
  LDLᵀ certifies PT(a; γ₀) − sI > 0. Two Lipschitz bounds then cover a box [a, a + w] × [γ₀ − δ, γ₀ + δ]:
  - in t: ‖Lρ‖₁ ≤ 2‖H‖ + 2γ ≤ 4 + 2γ;
  - in γ: ‖PT(t; γ) − PT(t; γ₀)‖_op ≤ 2t|γ − γ₀|. This follows from Duhamel's formula: e^{Lt} is CPTP
    and so contracts the trace norm, ‖𝒟ρ‖₁ ≤ 2, and ‖Y^{T_B}‖_op ≤ ‖Y‖₁.
- *Stage 3, t ≥ 20.* The residue bound Σ|c_k| e^{Re λ_k · 20} over 64 γ-boxes, against
  PT_∞ > I/5 (Weyl's inequality).

Two runs:
- [2/5, 1]: 72 513 stage-1 boxes, 76 γ-pieces, 207 750 t-steps, about 71 minutes;
- [381/1000, 2/5]: 90 765 stage-1 boxes, 30 γ-pieces, 231 406 t-steps, about 87 minutes. The
  margin near 0.381 is about 10⁻⁴, so the t-steps are short;
- [3797/10000, 381/1000]: 156 935 stage-1 boxes, 37 γ-pieces, 1 078 525 t-steps, about 230 minutes.
  The lower end is 4.7 × 10⁻⁵ above γ_c, so the walk crosses the near-tangent dip at t ≈ 1.17 in
  many short steps. The cost grows like 1/√(γ − γ_c), not 1/(γ − γ_c), because the margin is
  quadratic in t − t\* near the dip.

Raw output: `research/2026-12-gravity-ideas/results/mediator_threshold_range_0.4_1.txt` and
`…/mediator_threshold_range_0.381_0.4.txt` and `…/mediator_threshold_range_0.3797_0.381.txt`.

Controls, run in the script's driver mode, which also certifies [9/10, 1]. Both must fail:
- the range [0.379, 0.38], which contains γ_c, fails in stage 2 at γ = 0.379, t ≈ 1.135, inside the
  entangled dip;
- stage 1 truncated at K = 45 fails, because the tail bound is too weak at t = 1. So the tail bound
  is doing real work.

A first version that carried γ-intervals through the residue formula was abandoned for two reasons.
Wrapping made it impractically slow: more than 45 000 boxes and not finished on [0.9, 1]. It also
chose poles by "the denominator interval contains 0", which is not sound on wide γ-boxes.

So, rigorously: **γ_c > 0.379653** (T3), and the model is **separable for all time and every
γ ∈ [0.3797, 1]**. Within γ ≤ 1 this is a proved bracket: the last entangling rate in [0, 1] lies in
(0.379653, 0.3797), and the numerical tangency 0.3796530067… sits inside it. Re-entrance of entanglement for γ > 1 is not excluded rigorously. Stage 1's tail
uses γ ≤ 1, and above 1 there is only the float scan C10 up to γ = 8 and the proved point γ = 1.
Monotonicity in γ in general is not shown. γ_c = 0.3796530067… is known to 40 digits numerically
(tangency, above), not rigorously. The raw
output file for γ = 0.4 was produced before a label fix: it prints "tau(5)", but the value shown
is τ(12).

*Earlier attempt at the upper side, a dead end (kept for the record).* Z_A and Z_B are conserved, so ρ_AB = I/4 + E, and
‖E‖_F < 1/4 would certify separability. Each coherence is the trace of a 9 × 9 G-sector block
whose Frobenius norm never increases (the Hamiltonian part is anti-Hermitian, the dephasing
part ≤ 0). But the resulting bound does not fall below 1/4: it plateaus at exactly
1/(2√3) ≈ 0.2887, at γ = 1 and γ = 4 and for t up to 200, because some block components are
conserved. The true margin is comfortable (minimum partial-transpose eigenvalue ≥ 0.16 for
t ≥ 2 at γ = 1), so a proof would need the exact spectral decomposition of the block generators
(conserved part plus decay rates) together with interval enclosures on the middle window. Not
done. *Scoping numbers for that proof* (γ = 1, float):
- the 144-dimensional generator has a 16-dimensional kernel and no purely oscillating modes;
- the slowest decaying mode has rate 0.5 (= γ/2);
- the eigenvector condition number is 13.8;
- ρ(t) converges to a steady state whose minimum partial-transpose eigenvalue is 0.2222
  (apparently 2/9), so separable with a large margin.

So the late-time part should follow from an exact kernel projector plus a rational Lyapunov
certificate for decay at rate ≈ ½. The early part is W10's series. Only the middle window needs
interval stepping. (This was later done by a different route, without the Lyapunov step; see
the upper-side certificate above.)

An early run of the threshold search skipped the first ten time steps and wrongly reported a
threshold for the qubit model. Re-running with a fine early-time grid removed it. The qutrit
threshold survived the same re-check.

**What this says about the continuum limit of M.** For simultaneous couplings, "G is monitored
completely and arbitrarily fast" does **not** imply separability. A continuum version of Theorem
M needs at least one more condition. Proposition Z gives a general sufficient one in the
strong-monitoring limit: no shared transitions. Commuting couplings are a separate sufficient
case. A necessary-and-sufficient condition is not known. The Trotterized circuit, with
complete records between each A–G and B–G sub-step, is separable by Theorem M for every step
size. The two limits (Trotter step → 0 versus monitoring rate → ∞) do not commute here.

One OpenAlex search found no paper stating this for mediated-entanglement tests. The nearest is
Wang, Pedernales & Plenio, arXiv:2611.05044 (2026), on whether entanglement weakened by
decoherence can be recovered, which is a different question. No novelty claimed.

## 5. Evidence

`mediator_axioms_exact.py`: 26 checks (M1–M9, N1–N5, W1–W10), sympy, exact rational or symbolic. Separability is
certified by det ρ^{T_B} ≥ 0 for 2 × 2 systems (Augusiak, Demianowicz & Horodecki, PRA 77,
030301(R) (2008)). The A–B marginal is 2 × 2 in every case, including M5, where G is a qutrit.
Every claimed zero (M2, M3 at p = ½, M5b, M9) comes with a nonzero control from the same code
path (M1, M3 on [0, ½), M4, M5c, M6, M7). M8's Choi-rank and idempotence parts cannot fail and are
sanity checks only. An independent review of this note (3 December 2026, a fresh Claude
subagent) found 14 problems of statement: one wrong proof step (Lemma R item 1), one false
converse (item 3), mislabelled closed forms (W3/W4), overstated stamps (W6/W7, the general local
case), a representation-dependent M-C, a trivial M5 and a mislabelled N2. All are fixed above.
It found no errors in the computed results. Per the §6 rule,
the zeros are the trustworthy direction, and none of the nonzero results is a "kill" that
relies on simplifier output: each is a rational number or a factored polynomial. The first run
of M3 failed to simplify because `conjugate(sqrt(1-p))` was left symbolic. It was fixed by giving
the Kraus weights positive symbols. The failure was in the simplifier, not the physics, which is
the direction §6 warns about.
