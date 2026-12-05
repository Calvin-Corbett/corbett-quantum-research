# Item 9 audit, part 1: C4 and E4 promoted to exact validation

Analysis pass, 3 December 2026 (Jett, pass 11). Companion to
[OPEN-ITEMS.md](OPEN-ITEMS.md) item 9 and to
[item9_c4_e4_exact.py](item9_c4_e4_exact.py). This file closes the first
two entries of the item-9 general audit: the Monte Carlo checks C4
(`adaptive_reduction.py`) and E4 (`randomized_adaptive.py`). M2, V1, V2,
O2 and the remaining float-regression originals are still open.

## What C4 and E4 were

Both checks validate the exact tree enumerator — `enumerate_dist` in
`adaptive_reduction.py`, `enum_det` in `randomized_adaptive.py` — against
trajectory Monte Carlo. The enumerator is what C1–C3 / E1 / E3 rely on,
so C4/E4 are the only evidence the enumerator itself is right. But both
ran at a single parameter point — prep angle π/8, dephasing q = 1/2,
fixed bases (Z, π/4, X), N = 2·10⁵ — and reported a total variation
distance of order 1/√N. Item 9's lesson is that a check validated only
at sampled points can be blind where it matters. C4/E4 inherited that
doubt in full: a bug in the enumerator that only shows away from the
sampled point is invisible to them.

## The blind spot, exhibited

The dephasing channel E_q(ρ) = (1−q)ρ + qZρZ satisfies E_q = E_{1−q}
exactly at q = 1/2 and nowhere else. So an enumerator that used 1−q in
place of q in the E2 step would produce *exactly* the true distribution
at the repo's parameter point — C4's TVD would be pure sampling noise,
of order 1/√N (~0.003 at N = 2·10⁵) — while being wrong everywhere else, with TVD
proportional to |1 − 2q|. This is not a hypothetical failure mode: it is
the q ↔ 1−q sabotage S3 below, which the shipped check cannot see by
construction. The single-point MC check was blind to a whole
one-parameter family of enumerator errors.

## The closed form

Protocol: prep ψ₀ = cos α|0⟩ + sin α|1⟩; E1 = dephasing q; M1 = Z → k₁;
M2 = basis angle θ_{k₁} (deterministic) or g(k₁,c) (randomized, coin
c ~ μ) → k₂; E2 = dephasing q; M3 = X → k₃. Write P_Z(k₁) for the M1
distribution, P_θ(k₂|k₁) for M2 given k₁, P₃(k₃|k₁,k₂) for M3 given the
past. Then, exactly:

- P_Z(0) = cos²α, P_Z(1) = sin²α.
- P_θ(0|0) = cos²(θ/2), P_θ(1|0) = sin²(θ/2), P_θ(0|1) = sin²(θ/2),
  P_θ(1|1) = cos²(θ/2), with θ = θ_{k₁}.
- P₃(k₃|k₁,k₂) = 1/2 + (−1)^{k₂+k₃}(1−2q)·sin θ_{k₁}/2.

Derivation (three lines, each used by the check script): after E1,
ρ₁ = [[cos²α, (1−2q)cosα sinα], [(1−2q)cosα sinα, sin²α]], so M1 sees
only the diagonal — P_Z is as stated and the post-M1 state is |k₁⟩
pure. M2 on |k₁⟩ gives the P_θ table by direct overlap. After M2 the
state is the basis vector |θ_{k₁},k₂⟩; dephasing mixes it with its
Z-flip, and the X-basis overlaps are (1 ± sin θ)/2 with the sign set by
k₂, giving P₃. The full joint is the product of the three factors.

Two consequences worth stating. First, at the repo's point q = 1/2 the
factor (1−2q) vanishes, so P₃ = 1/2 identically: the k₃ conditional
carries no information about the E2 dephasing at all there — the shipped
check's TVD is insensitive to the entire E2 dephasing strength at the
sampled point, not just to the q ↔ 1−q swap. Second, the closed form is
a theorem about the protocol, proved in the check script against an
independent implementation path (the direct Kraus/Lüders computation,
which never diagonalizes anything), not against the enumerator — so the
enumerator is validated against something that does not share its
machinery.

## What the check script does

`item9_c4_e4_exact.py` (sympy exact, own calculation, no repo code run):

- **A. Closed form vs direct Kraus path, symbolic.** The closed form
  above equals the direct computation
  P = tr(P_X(k₃)·E(P_{θ}(k₂)·P_Z(k₁)·E(ρ₀)·P_Z(k₁)·P_{θ}(k₂))) for
  symbolic (α, q, θ₀, θ₁), difference identically zero on all 8
  histories; normalization ΣP = 1 identically.
- **B. Exact branch enumerator vs closed form, exact grid.** An exact
  reimplementation of the spectral-jump enumerator (sympy
  eigendecomposition, all branches kept) equals the closed form on a
  grid spanning the range (α ∈ {π/8, π/6, π/4},
  q ∈ {0, 1/4, 1/2, 3/4, 1}, θ₀, θ₁ ∈ {0, π/4, π/2}) — all
  differences exactly zero. The grid includes the degenerate endpoints
  q = 0 and q = 1 (pure channel output, one zero eigenvalue) and
  θ = 0 (M2 = Z), where a branch-dropping bug would bite.
- **C. Randomized case (E4).** Same, with the coin table g and μ:
  enumerator == closed form on a grid over (α, q, μ), all exact.
- **D. Sabotage controls with support across the range** (exact TVD
  against the closed form, α = π/8, θ₀ = π/2, θ₁ = π/4):

  | q | S1 drop small E2 branch | S2 E2 uses q/2 | S3 E2 uses 1−q |
  |---|---|---|---|
  | 0 | 0 | 0 | 1/4 + √2/2 ≈ 0.957 |
  | 1/4 | 3/16 + √5/32 − √10/32 − √2/32 ≈ 0.114 | 1/32 + √2/16 ≈ 0.120 | 1/8 + √2/4 ≈ 0.479 |
  | 1/2 | 5/16 − √2/16 ≈ 0.224 | 1/16 + √2/8 ≈ 0.239 | 0 |
  | 3/4 | 3/16 + √5/32 − √10/32 − √2/32 ≈ 0.114 | 3/32 + 3√2/16 ≈ 0.359 | 1/8 + √2/4 ≈ 0.479 |
  | 1 | 0 | 1/8 + √2/4 ≈ 0.479 | 1/4 + √2/2 ≈ 0.957 |

  S1 fires on the whole open interval (0,1) and is silent exactly at
  the pure endpoints, where there is no small branch to drop. S2 fires
  on (0,1] and is silent only at q = 0, where E2 is the identity either
  way. S3 is exactly zero at the repo point q = 1/2 — the shipped
  check's blind spot — and fires everywhere else, with TVD
  |2q−1|·Σ_{k₁} P_Z(k₁)|sin θ_{k₁}|, verified in closed form at
  q = 1/4.

## Verdict

C4 and E4 are promoted: the enumerator they validated is now validated
exactly over the full parameter range, by a symbolic identity plus an
exact grid including the degenerate endpoints, with sabotage controls
whose difference functions have support across the range. The
Monte Carlo lines in the original scripts remain as they are — float
regression evidence — but they are no longer the evidence the enumerator
stands on.

Still open (item 9 remainder): M2 (`core_note_checks.py`, MC-vs-exact
comb), V1/V2 (`correlated_control.py`, MC vs exact), O2
(`objectivity_tier.py`, 20000 sampled isometries), and the remaining
float-regression originals. Note on naming: item 9's "V2" is
`correlated_control.py`'s V2 (MC vs exact); `pr_event_witness.py`'s V2
is already an exact computation per STATUS_DELTA.md and was never in
the sampled-only set.

## Pass 17 update — 3 December 2026 (O2 promoted; this file's "still open" paragraph is superseded)

The verdict paragraph above lists M2, V1/V2 and O2 as still open. All three
have since closed: M2/M1 in part 3 ([item9-m2-audit.md](item9-m2-audit.md)),
V1/V2/V2b/V3 in part 4 ([item9-v1-v2-audit.md](item9-v1-v2-audit.md)), and
O2 in part 5 ([item9-o2-audit.md](item9-o2-audit.md)) — the monotonicity
floor is a theorem (Nielsen & Chuang, Theorem 9.6), tight, independently
re-verified. Item 9's general audit now has no named entries left open;
only the unnamed float-regression originals remain. This section is
appended, not edited in place: the verdict above records the state of
knowledge on 3 December 2026 (part 1).
