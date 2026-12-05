# Status delta -- exact-arithmetic pass

Generated against the 13 scripts as received. All 13 originals are
retained unmodified and all 13 still pass (re-run after toqito upgraded
numpy 2.2.6 -> 2.5.2; no regressions).

## Ledger rows that change

| result | was | now | backing |
|---|---|---|---|
| CM-1 ordered-box universality | float regression, 26 targets, tol 1e-12 | **PROVED (symbolic)**, all NS boxes | `ns_box_universality_exact.py` part D |
| CM-1 vertex set (24) | hard-coded assertion | **EXACT (rational)**, enumerated | `ns_polytope.py` |
| CM-2 separability preservation | CHSH + concurrence proxies, float | **PROVED (symbolic)** + exact PPT | `cm2_separability_exact.py` parts A, C |
| CM-2 cross-check | none | toqito `is_separable` agrees on all rows | `cm2_separability_exact.py` part D |
| Task-5 ladder 2 / 2sqrt2 / 4 | float, MC alongside | **EXACT** (Q and Q(sqrt2)) | `task5_ladder_exact.py` |
| AD-1, AD-1' | exact tree enumeration in float | Lean statements drafted, **UNCOMPILED** | `lean/Corbett/AD1Prime.lean` |
| Lemma D | PROVED, no citation, no machine check | **proof written** — `selector-problem/lemma-D-proof.md` (Choi-state proof + dimension-free Heisenberg version); statement in `selector-statement-v3.md` §4; still no citation and no machine check | `lean/Corbett/LemmaD.lean` (empty by design; header now points at the proof) |

Rows not listed are unchanged and remain floating-point regression
evidence. Monte Carlo checks (C4, E4, M2, V1, V2, O2) validate an
enumerator against sampling; they are not exactness claims and were not
promoted.

Count note: the exact-arithmetic runner covers 8 scripts; the per-result
ledger above is authoritative for which results are exact and which remain
float regression.

## Defects found in the existing scripts

Ordered by how much they affect what the ledger can claim.

1. **CM-1's witness was vacuous.** `ns_box_universality.py:85` computes
   `Q = pa * (P / pa)`. The factor cancels, so `Q` is identically `P` and
   the headline metric `U1 = max|Q - P|` measured only IEEE round-trip
   error. It reports 0 even on a signaling box, which the theorem
   excludes. The realization claim -- that `qB = P/qA` is a genuine
   conditional distribution -- was never checked at all. `U2` does catch
   signaling, but `U2` tests the hypothesis, not the conclusion.
   Porting this expression to `Fraction` would have produced a flawless
   `U1 = 0` proving nothing. Fixed in `ns_box_universality_exact.py`,
   which checks S1 (y-independence of A's marginal) and S2 (normalization
   and nonnegativity of B's rule) as the load-bearing steps, and adds
   negative controls that fire.

2. **Task-5's no-signaling checks do not test no-signaling.**
   `task5_ladder.py:72` (`ns_dev`) contains the dead term
   `((0,1)[ha]) * 0`, reads `p` leaked from the final loop iteration
   rather than per-setting, and is never printed or asserted -- dead code.
   `task5_ladder.py:76-79` (`marg_dev`) computes `tr(PA[0] rho)`, which is
   ALICE's marginal, loops over `y` although `PA` does not depend on `y`,
   and prints the result as "B marginal deviation". Both yield 1/2 for the
   Bell state so nothing looked wrong, but setting-independence -- the
   actual no-signaling condition -- is never evaluated. Sector A is the
   case that separates the two properties: its marginals are
   deterministic, not uniform, yet it is no-signaling.

3. **CHSH understates the CM-2 red team.** `le_certification_attack.py`
   uses `CHSH_max > 2` as the genesis trigger. CHSH violation is
   sufficient for entanglement but far from necessary. At q = 1/10 the
   realized state becomes genuinely entangled (det rho^{T_B} < 0) at
   t = 3pi/64, while CHSH only exceeds 2 at t = 3pi/16 -- a factor of 4 in
   interaction strength. For t in [3pi/64, 3pi/16) the state is entangled
   while the test reports "no genesis". The exported criterion is unsound
   over a strictly wider range than X2 reports.

4. **Concurrence computed from a non-Hermitian matrix.**
   `le_certification_attack.py:40-44` calls `np.linalg.eigvals` on
   `rho . (YY rho* YY)`, whose eigenvalues are real only on mathematical
   grounds. `.real` silently discards residues and the sort can scramble
   near degeneracy. For 2 qubits `concurrence = 0` is equivalent to
   separability (Wootters), so the quantity is the right one -- but exact
   PPT via `det(rho^{T_B})` is a single scalar and decides the same
   question without an eigendecomposition.

5. **Dead code.** `entanglement_genesis.py:64-65` assigns
   `S2max = (...) if False else 0`; `S2max` is never read again. The
   analytic reduction below it does the real work.

6. **Portability landmine.** `gauge_empirical_split.py:130` nests
   same-type quotes inside an f-string (`f"...{D["MP_Z'"]}..."`). This is
   PEP 701, valid only on Python 3.12+. It compiles here (3.12.10) and
   is a SyntaxError on 3.11 and earlier -- the file will not even parse.

7. **Duplicate file (withdrawn).** An earlier version of this note claimed
   a byte-identical `adaptive_reduction (1).py` was left in place. No such
   file exists in the directory listing; the note was stale and is withdrawn.

8. **`randomized_adaptive.py` E2 is tautological.** `enum_rand` defines
   `joint[c] = MU[c]·enum_det(...)`, so comparing `joint[c]/MU[c]` to
   `enum_det(...)` returns 0 by construction and the check could never fail.
   E2 carries no content; only E1 and the E3 coin-reading control do. E2 was
   deleted in the December 2026 sourcing pass.

## New files

| file | role |
|---|---|
| `ns_polytope.py` | exact NS polytope: 8-parameter chart, 16 facets, complete vertex enumeration |
| `ns_box_universality_exact.py` | CM-1 exact witness v3: vacuity demo, exact vertices, negative controls, symbolic universality, Tsirelson in Q(sqrt2) |
| `cm2_separability_exact.py` | CM-2: product-state proof, explicit decompositions, symbolic theorem, toqito cross-check, red-team sharpening |
| `task5_ladder_exact.py` | exact ladder with corrected no-signaling audit |
| `verify_all_exact.py` | runner; prints the evidence-strength table |
| `lean/` | Lean 4 project, UNCOMPILED (no toolchain in environment) |

## Outstanding

- **Lemma D**: the statement IS present in `selector-statement-v3.md` §4
  ("a channel whose restriction to a tensor factor is completely the
  identity factorizes as Λ ⊗ id"). The proof is now written in
  `selector-problem/lemma-D-proof.md`; it is not referenced by any script
  and has no citation and no machine check. Formalization still needs the
  Lean statement written from §4 and the proof file.
- **Lean toolchain**: not installed, so `lean/` has never been through the
  kernel. The AD-1' proofs are drafts.
- **`operative_threshold()`** in `cm2_separability_exact.py` is left as a
  deliberate `NotImplementedError`: which threshold the paper should quote
  is a reporting decision, not a coding one. See its docstring.

---

# Audit: which checks can actually fail?

Method: for every headline number, ask whether it can move when the thing
under test is wrong. Where the answer was unclear, the check was
SABOTAGED -- the physics deliberately broken -- to see whether it noticed.
A check that stays green after sabotage is not a check.

## Cannot fail (no evidential value)

| where | what it claims | what it computes |
|---|---|---|
| `ns_box_universality.py:85` | CM-1 realization, `U1` | `pa*(P/pa)`; factor cancels. Reports 0 even on signaling boxes |
| `task5_ladder.py:72` | no-signaling, `ns_dev` | dead term, leaked loop var, never printed |
| `task5_ladder.py:76-79` | "B marginal deviation" | Alice's marginal; tests uniformity, not setting-independence |
| `objectivity_tier.py:54-63` | SBS product identity O1 | `(c**(1/N))**N == c`. Exponent arithmetic. No isometry is ever built |
| `objectivity_redteam.py:73-74` | "perfect redundancy at every N" | trace distance of two fixed basis vectors. Constant 1.0. Never touches `broadcast()` |
| `objectivity_tier.py:81-94` | O3, O4 | printed tables; no comparison, no assert |
| `entanglement_genesis.py:54,78` | G1 = 2sqrt2, G3 = 4 | textbook constants from hardcoded states/angles |

`objectivity_redteam.py` A1 is the most consequential: it is the headline
of an attack ON Theorem OBJ, and the number is a constant. Run with branch
overlap 0.6, 0.99 and 0.0 it prints 1.000000 every time. The refutation is
not supported by the code offered in its support.

## Verified to have teeth

| where | test | how confirmed |
|---|---|---|
| `access_boundary.py` A1-A3 | gauge invisible at record level | sabotage: non-unitary V moved A2 from 0.000000 to 0.040000 |
| `correlated_control.py` V3 | A6 violation w/ realizable control | sabotage: correlating the control moved it from 0.000000 to 0.046875 |
| `gauge_empirical_split.py` L1-L4 | gauge/empirical split | pattern discriminates: 0 / 1.000 / 0 / 0.750 |
| `adaptive_reduction.py` C1-C3 | AD-1 | own violating control fires: C3 = 0.106694 |
| `randomized_adaptive.py` E1, E3 | AD-1' | own violating control fires: E3 = 0.128791 (E2 was tautological and is deleted; see defects) |
| `entanglement_genesis.py` G2 | separable ceiling = 2 | genuine maximization over angles |
| `pr_event_witness.py` V2 | exact no-signaling invariances | genuine exact computation |
| `core_note_checks.py` M1, M2 | CPTP + record-resolved comb | genuine; M2 is MC-vs-exact |

## The pattern

Every check that ships with a CONTROL -- a second quantity that must come
out the OTHER way -- turned out to be real. Every check without one turned
out to be vacuous, a table, or a restatement of a textbook constant.

That is the rule to apply to anything added from here: a number that can
only come out one way is decoration. State what would falsify it, compute
that too, and show it separating.

## Minor defects

- `core_note_checks.py:99-100` assigns `psi` marked "placeholder, build
  properly below" and never reads it; the expression there is also
  unnormalized. Cosmetic -- `RHO0` is built correctly below.
- `pr_event_witness.py` V1 is near-tautological (spectral sampling
  reproduces the matrix it sampled from) but would still catch a bug in
  `jump()`. Weak, not vacuous.

## Pass 17 addendum — 3 December 2026 (O2 promoted; O1/O3/O4 now asserted)

The "Cannot fail" rows for `objectivity_tier.py` above are superseded as
follows (original rows retained as history):

- O2 is no longer Monte Carlo evidence: the monotonicity floor f_k >= c is
  a theorem (Nielsen & Chuang, Theorem 9.6, via Uhlmann 1976), proved in
  [item9-o2-audit.md](item9-o2-audit.md) and checked in
  [item9_o2_exact.py](item9_o2_exact.py) — tightness attained exactly,
  independent 20000-draw re-run over extended cells and all subsystems
  with no violations, mismatched-pair and broken-isometry controls fire.
  Theorem OBJ's load-bearing lemma is now proved, not sampled.
- O1's product identity is verified exactly in sympy (N = 1..4), and the
  tightness isometry shows an isometry realizing the SBS branch vectors
  exists — the "no isometry is ever built" gap is closed in principle.
- O3/O4 are now asserted, not just printed: the pure-state trace-distance
  formula D = sqrt(1 - F^2) is derived from the trace-norm definition,
  the O3 trade is verified symbolically, and the O4 ceiling table is
  recomputed at 50-digit precision.
- `objectivity_redteam.py` A1 ("perfect redundancy at every N", constant
  1.0) is NOT fixed by this pass — it remains unsupported by the code
  offered for it, as stated above.
