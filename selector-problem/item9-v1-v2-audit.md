# Item 9 audit, part 3: V1, V2, V2b and V3 promoted to exact validation

Analysis pass, 3 December 2026 (Jett, pass 14). Companion to
[OPEN-ITEMS.md](OPEN-ITEMS.md) item 9 and to
[item9_v1_v2_exact.py](item9_v1_v2_exact.py). This file closes the
fourth and fifth entries of the item-9 general audit: the Monte Carlo
checks V1/V2/V2b (`correlated_control.py`) and the float Choi check V3
in the same file. O2 (`objectivity_tier.py`, 20000 sampled isometries)
and the remaining float-regression originals are still open.

## What V1/V2/V2b/V3 were

`correlated_control.py` builds an explicit correlated-control
counterexample class for axiom A6: a shared classical variable
λ ~ Bernoulli(1/2), drawn once per run and independent of settings
(A0), picks the fiber — λ=0: (dephasing q=1/2 on A, depolarizing
q=1/2 on B); λ=1: (depolarizing on A, dephasing on B) — and validates:

- **V1.** Per-fiber spectral-jump event averages equal their channels
  (MC, N=20000, trace distance ~ 1/√N).
- **V2.** Multi-time statistics = classical mixture of fiber combs
  (MC, N=1e5); Bob's marginal flat across Alice's intermediate
  intervention (Z-measure / X-measure / skip) — statistics-level
  no-signaling.
- **V2b.** Joint two-event trajectory average matches the exact mixture
  channel (MC, N=20000).
- **V3.** The joint two-event average is a fixed bipartite channel that
  does NOT factorize: ||J(corr) − J(prod of marginals)||_F > 0
  (float Choi computation). Realizable control: independent-control
  theory (λ_A, λ_B drawn independently) gives
  ||J(indep) − J(prod)||_F = 0 (float).

All four were validated only at one parameter point — prep
cos(π/8)|00⟩ + sin(π/8)|11⟩, q = 1/2, Bob measuring Z — and V1/V2/V2b
only to Monte Carlo accuracy. Item 9's lesson is that a check
validated only at sampled points can be blind where it matters.

## The exact results

Setup: ρ₀ = |φ⟩⟨φ|, φ = cos(π/8)|00⟩ + sin(π/8)|11⟩. All numbers
below are exact sympy expressions in Q(√2, √26).

### V1: the four per-fiber channel outputs

| fiber, side | σ = E(ρ₀) | spectrum |
|---|---|---|
| λ=0, A (dephasing) | diag(c², 0, 0, s²), c² = (2+√2)/4, s² = (2−√2)/4 | (2±√2)/4, 0, 0 |
| λ=0, B (depolarizing) | 2×2 block on {00,11} + s²/4, c²/4 on {01},{10} | 3/8 ± √26/16, (2±√2)/16 |
| λ=1, A (depolarizing) | same block, s²/4 and c²/4 swapped | 3/8 ± √26/16, (2±√2)/16 |
| λ=1, B (dephasing) | diag(c², 0, 0, s²) | (2±√2)/4, 0, 0 |

Each σ is Hermitian, trace 1, PSD (exact spectrum, all ≥ 0), and
the spectral-jump average identity Σ_j w_j |v_j⟩⟨v_j| = σ is verified
exactly from sympy's exact eigendecomposition for all four. So the
V1 average is not an estimate: it is the spectral theorem, checked
instance by instance. The depolarizing fibers are where the work is —
their spectra leave Q(√2) (√26 appears) — and the identity still
closes exactly.

### V2: Bob's marginal is 1/2 + 3√2/16, flat, exactly

| | Alice Z | Alice X | skip |
|---|---|---|---|
| λ=0 | 1/2 + √2/8 ≈ 0.676777 | same | same |
| λ=1 | 1/2 + √2/4 ≈ 0.853553 | same | same |
| mixture (λ averaged) | **1/2 + 3√2/16 ≈ 0.765165** | same | same |

The no-signaling flatness is an exact equality, not a 1/√N
coincidence — and it holds fiber by fiber, not only in the mixture.
The per-fiber values are the informative part: the two fibers pull
Bob's marginal in opposite directions (√2/8 vs √2/4 above 1/2), and
the mixture lands exactly between them.

### V2b: the two-step average is the mixture channel, exactly

The check runs in two steps, so the linearity it relies on is itself
checked, not assumed: (i) the outer jump's average over the inner
jump's spectral distribution equals the outer channel applied to the
inner average, Σ_j w_j E_B(|v_j⟩⟨v_j|) = E_B(σ_A), verified exactly
against the exact spectral projectors from V1, for each fiber;
(ii) the mixed two-step average equals the exact mixture channel,
whose value at ρ₀ is diag(3/8 + 3√2/16, 1/8, 1/8, 3/8 − 3√2/16).
State-level control: corr differs from the independent-control and
product maps at ρ₀ by ||corr − indep||²_F = ||corr − prod||²_F = 1/512,
while indep == prod at ρ₀ exactly.

### V3: the Choi gap is 3/64, exactly

||J(corr) − J(prod)||²_F = 9/4096 exactly, so the gap is 3/64
(≈ 0.0469, vs the shipped float printout). The realizable control is
||J(indep) − J(prod)||²_F = 0 exactly. The shipped float numbers are
the exact ones.

## Sabotage controls (exact)

| sabotage | exact value | fires? |
|---|---|---|
| Wrong channel: fiber 1's A-channel where fiber 0's belongs (V1) | \|\|σ(0,A) − σ(1,A)\|\|²_F = 5/32 | yes |
| A0 violation: λ tied to Alice's setting (V2) | Bob's marginal moves by √2/8 (0.6768 under Z vs 0.8536 under X) | yes |
| Joint average replaced by indep/prod map (V2b) | \|\|corr − indep\|\|²_F = 1/512 at ρ₀ | yes |
| Independent control vs product (V3 control) | \|\|J(indep) − J(prod)\|\|²_F = 0 | control: exactly 0, as it must be |

The A0-violation control is the important one for V2: it shows the
flatness check genuinely tests no-signaling. If the shared variable
depended on Alice's setting, Bob's marginal would move by √2/8 —
far above any MC noise — so the shipped MC check would have caught
it. What the MC could not do is certify the flatness; the exact
equality does that now.

## Boundary of this promotion

What is now exact: the per-fiber averages, the multi-time marginals,
the two-step average, and the Choi gap. What is not: the trajectory
sampler itself (`spectral_jump` / `born_measure` in the shipped
file). The sampler draws each step from the distributions whose means
checks A–C verify, but a coding error in the sampling loop is a
code-correctness question no distributional check can settle — it is
tested only by running the shipped script. The heartbeat does not
execute repo code, so the shipped MC lines (N = 20000 / 1e5) were not
re-run this pass and their TVDs are not recorded anywhere in the
repo; the MC lines stay as float regression evidence, but they are no
longer what V1/V2/V2b stand on.

One bounded blind spot, exhibited: V1 validates the *average* of the
spectral jump, not the jump distribution itself. In the dephasing
fibers the 0-eigenspace is two-dimensional, so any distribution over
it averages to the same σ — the check cannot see which 0-eigenvector
is drawn. That is invisible *and* irrelevant to the average claim
(the 0-eigenvectors contribute nothing to it), but it is the precise
limit of what V1 establishes about the sampler. (The depolarizing
fibers have no degeneracy — all four eigenvalues distinct — so their
jump distributions are pinned by their averages.)

## Verdict

V1, V2, V2b and V3 are promoted: the averages, marginals, two-step
composition and Choi gap they validated are now validated exactly
(29 checks in `item9_v1_v2_exact.py`, all pass, ~7 s), the sabotage
controls have the support table above — with the V1 blind spot
exhibited rather than hypothesized: the average cannot see the
distribution inside a degenerate eigenspace. The Monte Carlo lines in
the original script remain as they are — float regression evidence —
but they are no longer the evidence V1/V2/V2b stand on.

Still open (item 9 remainder): O2 (`objectivity_tier.py`, 20000
sampled isometries), and the remaining float-regression originals.
