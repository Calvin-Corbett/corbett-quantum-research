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
    until they are Trotterized. §4b settles one two-qubit feedback model exactly. The general
    case remains the framework's largest gap, now with a mediator in it. Di Biagio et al. derive circuit locality from microcausality for a scalar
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
   records in N1 are continuous (Gaussian), which is outside the finite-dimensional framework.
   The step from N1 to Theorem M therefore assumes the theorem carries over to a continuous
   record register; that is not proved here. Theorem M's conditional clause says no circuit obeying M + P + M-C + I can do that.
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

For local records at general k and g, at all times, the argument is a citation plus a SKETCH, not
a computation. KTM show that such a channel "cannot create entanglement". The sketch: each Trotter
step is a weak local measurement whose record is complete at once (I holds), followed by
classically controlled local feedback. Each step then preserves separability by Theorem M, and
the set of separable states is closed. Its unproved premises:
- the record is continuous, so G is not finite-dimensional as Theorem M assumes;
- the Wiseman–Milburn equation, including its D[F] term, is the limit of discrete
  measure-then-feedback steps;
- the limit preserves separability.

The review's float scan (g ∈ [0.05, 3], t ≤ 3) found no negative determinant. That is regression
evidence, not proof.

**Reading.** The discrete §4a placement survives the continuum limit in this model. What decides
the outcome is joint versus local records, not discrete versus continuous time:

- with a joint record plus feedback, A and B entangle immediately for any nonzero feedback;
- with local records plus the same kind of feedback, they do not: proved at leading order and on
  g² = k, and sketched in general;
- the joint record alone, with g = 0, is the monitoring-only case, separable on average, as the
  catalog audit §3.1 proves.

None of this physics is new.
- Feedback from a collective (summed) QND measurement producing deterministic entanglement is
  feedback spin squeezing: Thomsen, Mancini & Wiseman, PRA 65, 061801 (2002). There, continuous
  atom-number measurement fed back yields reproducible squeezing.
- The local-record case is KTM 2014.
- The DP instance is TN 2025.

Whether the literature already draws the link between DP gravitationally induced entanglement
and feedback spin squeezing was **not searched properly** (one OpenAlex query only). It is listed
as a search to do, not as a finding.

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
- For the rest of the family (WITNESS only): W6 is leading order, and its coefficient vanishes on
  the circle ε² + g² = 1, which nothing here settles. The review's float scan (ε ∈ [−2, 2],
  g ∈ [0.05, 3], t ≤ 3) found no negative determinant.

Within measure-and-feedback models of this kind, records correlated with both masses are
*necessary*, by the local-record sketch above. They are not *sufficient*: W7 proves that at one
point. Necessity outside measure-and-feedback models is not shown. In this family, entanglement
appeared only with one joint record that steers **both** masses (W1/W3). That is the DP structure: the field Φ_c sourced
by the records acts on every mass. Section 4a's placement refines accordingly. The non-classical
ingredient is a correlated record **and** its feedback to both sides. Neither alone is enough
(N3: correlated records without feedback; W7: correlated records each fed back to one side).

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

## 5. Evidence

`mediator_axioms_exact.py`: 23 checks (M1–M9, N1–N5, W1–W7), sympy, exact rational or symbolic. Separability is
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
