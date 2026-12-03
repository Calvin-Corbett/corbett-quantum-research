# Item 9 audit, part 2: M2 and M1 promoted to exact validation

Analysis pass, 3 December 2026 (Jett, pass 12). Companion to
[OPEN-ITEMS.md](OPEN-ITEMS.md) item 9 and to
[item9_m2_exact.py](item9_m2_exact.py). This file closes the third
entry of the item-9 general audit: the Monte Carlo check M2
(`core_note_checks.py`), and with it M1 in the same file. V1, V2, O2
and the remaining float-regression originals are still open.

## What M2 was

M2 validates the record-resolved exact tree enumerator —
`exact_record_resolved` in `core_note_checks.py` — against trajectory
Monte Carlo. The protocol: two PR events on AB with interleaved local
interventions (A measured between events, B and external C after), a
record-resolved joint distribution over (a1,b1,m1,a2,b2,m2,m3), 128
cells, N = 2·10⁵ trajectories. The enumerator is what the multi-time
comb claim rests on, so M2 is the only evidence the enumerator itself
is right. But it ran at a single parameter point — prep |+⟩_A with BC
in cos(π/8)|00⟩ + sin(π/8)|11⟩, fixed bases (π/4, Z, X) — and reported
a total variation distance of order 1/√N. Item 9's lesson is that a
check validated only at sampled points can be blind where it matters.
M2 inherited that doubt in full — and, as shown below, the blindness
here is worse than a single point: an entire leg of the protocol is
invisible to it at *every* parameter point.

## The blind spot, exhibited

The last leg, m3, measures C in the X basis. C's post-event-1 state
is a mixture diagonal in the Z basis (the PR Kraus operators are
|ab⟩⟨xy|, so C only ever inherits the classical value y). For *any*
Z-diagonal C state, the X measurement is uniform: P(m3) = 1/2
regardless of the state's Z-populations. So an enumerator that gets
C's conditional state wrong — uses the unconditional mixture instead
of the (a1,b1)-conditional one, swaps the two weights, replaces it by
|0⟩⟨0| — produces *exactly* the true 128-cell distribution. This is
not a hypothetical failure mode: it is the sabotage S3 below, in three
variants, each with TVD exactly 0 against the closed form. The shipped
M2 check cannot see C's conditional Z-populations at all — not just at
the sampled point, but anywhere, because the blindness is structural:
m3's distribution depends only on C's Z-coherence, which is zero for
every state the protocol can produce. The contrast control S3' shows
the boundary precisely: replace C's state by |+⟩⟨+|, which *has*
Z-coherence, and M2 fires with TVD 1/2. The check sees coherence
errors in C and is blind to population errors in C.

## The closed form

Protocol: ρ₀ = |+⟩⟨+|_A ⊗ (c|00⟩ + s|11⟩)_BC with c = cos(π/8),
s = sin(π/8); PR instrument Λ_PR on AB (branches (a,b), Kraus
√P_PR(x,y,a,b)·|ab⟩⟨xy|, P_PR = 1/2 iff a⊕b = x∧y); event 1 →
(a1,b1); A measured in the π/4 basis → m1; event 2 → (a2,b2); B
measured in Z → m2; C measured in X → m3. Write c² = cos²(π/8) =
(2+√2)/4, s² = sin²(π/8) = (2−√2)/4. Then, exactly:

- p1(a1,b1) = (6+√2)/16 ≈ 0.4634 if a1⊕b1 = 0, (2−√2)/16 ≈ 0.0366
  if a1⊕b1 = 1.
- q1(m1|a1) = c² if m1 = a1, s² if m1 ≠ a1.
- p2(a2,b2|b1,m1): if b1 = 0, 1/2 on a2⊕b2 = 0 and 0 otherwise; if
  b1 = 1, (1/2)·P_A(0|m1) on a2⊕b2 = 0 and (1/2)·P_A(1|m1) on
  a2⊕b2 = 1, where P_A(0|m1) = c² if m1 = 0 and s² if m1 = 1.
- m2 = b2 deterministically; m3 is uniform 1/2, independent of the
  whole history.

The full joint is the product:
P(a1,b1,m1,a2,b2,m2,m3) = p1·q1·p2·[m2=b2]·(1/2).

Derivation (each step used by the check script): the PR instrument
dephases AB in Z and outputs (a,b) with probability Σ_{x,y}
P_PR(x,y,a,b)·⟨xy|ρ_AB|xy⟩, so event 1 sees only A's uniform
Z-distribution (1/2 each, from |+⟩) and B's (c², s²) — giving p1 —
and leaves AB in |a1b1⟩ with C in the y-mixture weighted by the same
sum. The π/4 measurement on |a1⟩ gives q1 by direct overlap, and
leaves A in |u_{m1}⟩, whose Z-distribution is (c², s²) or (s², c²).
Event 2 sees that distribution against B's deterministic value b1 —
giving p2 — and leaves AB in |a2b2⟩, so the Z measurement gives
m2 = b2. C's state is untouched by event 2 and is Z-diagonal, so the
X measurement is uniform. 48 of the 128 cells are nonzero (the
b1 = 0, a2⊕b2 = 1 cells and the m2 ≠ b2 cells vanish); the largest
cell is (7+4√2)/128 ≈ 0.0989, the smallest nonzero is
1/256 − √2/512 ≈ 0.00114.

The closed form is a theorem about the protocol, proved in the check
script against an independent implementation path (the direct
Kraus/Lüders computation, which never uses the factorization and never
normalizes a state), not against the enumerator — so the enumerator is
validated against something that does not share its machinery.

## What the check script does

`item9_m2_exact.py` (exact arithmetic in Q(√2), own calculation, no
repo code run):

- **A. Closed form vs direct Kraus path.** For each of the 32
  prefixes (a1,b1,m1,a2,b2) the unnormalized state is built from
  scratch (Kraus sums, Lüders sandwiches, no normalization) and the
  m2/m3 splits are direct traces. Closed form == direct path on all
  128 cells, differences exactly 0; normalization ΣP = 1 exactly;
  48 nonzero cells. The m2 = b2 determinism and the m3 uniformity
  (P(m3=0) = P(m3=1) = P(prefix)/2 for every prefix) are asserted
  inside this check as computed facts, not assumed.
- **B. Exact branch enumerator vs closed form.** An exact
  reimplementation of the shipped algorithm (normalize at each step,
  skip exactly-zero branches) equals the closed form on all 128
  cells, differences exactly 0. A verbatim float copy of the shipped
  enumerator equals the closed form to max abs diff 2.8·10⁻¹⁷ — the
  shipped float numbers are the exact ones.
- **C. M1 promoted to exact.** The Choi matrices of Λ_PR and of each
  component E_ab are computed exactly via the shipped choi()
  definition. J(Λ_PR) is diagonal in the computational basis (proved
  by exact zero off-diagonals) with diagonal entries exactly {0,
  1/8} — hence PSD with min eigenvalue 0; Tr_out J = I/4 exactly
  (trace-preserving); each component Choi is PSD (diagonal, min 0);
  Σ_ab J(E_ab) = J(Λ_PR) exactly; and Σ K†K = I₄ exactly.
- **D. Sabotage controls** (exact TVD against the closed form):

  | sabotage | TVD |
  |---|---|
  | S1 PR table uses OR instead of AND (both events) | 35/64 + 5√2/128 ≈ 0.6021 |
  | S2 m1 measured in Z instead of π/4 | (9−4√2)/16 ≈ 0.2089 |
  | S3a C → maximally mixed I/2 | **0** |
  | S3b C conditional weights swapped (w0↔w1) | **0** |
  | S3c C → \|0⟩⟨0\| | **0** |
  | S3′ C → \|+⟩⟨+\| (Z-coherence) | 1/2 |
  | S4 A X-dephased before event 2 | √2/8 ≈ 0.1768 |
  | S5 small first-event branches (a1⊕b1=1) dropped, renormalized | (2−√2)/8 ≈ 0.0732 |
  | S6 event 2 uses the flipped B input value (1−b1) | 1/2 |

  S1, S2, S4, S5, S6 and S3′ all fire. S3a–c are exactly zero — the
  shipped M2 check's blind spot, exhibited in three variants. All
  nine TVD values were confirmed by an independent float
  reimplementation (numpy, separately written) to ~10⁻¹⁶.

## Boundary of this promotion

What is now exact: the enumerator, the closed form, and the M1
channel/instrument claims. What is not: the trajectory sampler
itself (`sample_branch`/`born` in the shipped file). The sampler
draws each step from the conditional distributions that check A
verifies cell by cell, but a coding error in the sampling loop is a
code-correctness question no distributional check can settle — it is
tested only by running the shipped script. The heartbeat does not
execute repo code, so the shipped MC line (N = 2·10⁵) was not re-run
this pass and its TVD is not recorded anywhere in the repo; the MC
line stays as float regression evidence, but it is no longer what the
enumerator stands on.

Minor note: `core_note_checks.py:99-100` still assigns the unused
`psi` placeholder (STATUS_DELTA.md minor defect, cosmetic; `RHO0` is
built correctly below it). The originals are retained unmodified, so
it is left as is.

## Verdict

M2 and M1 are promoted: the enumerator they validated is now
validated exactly (closed form proved against an independent path,
enumerator equal to it on all 128 cells, float copy agreeing to
2.8·10⁻¹⁷), the channel claims are exact, and the sabotage controls
have the support table above — with the S3 blind spot exhibited
rather than hypothesized: M2 cannot see C's conditional
Z-populations, at any parameter point. The Monte Carlo line in the
original script remains as it is — float regression evidence — but it
is no longer the evidence the enumerator stands on.

Still open (item 9 remainder): V1/V2 (`correlated_control.py`, MC vs
exact), O2 (`objectivity_tier.py`, 20000 sampled isometries), and the
remaining float-regression originals.
