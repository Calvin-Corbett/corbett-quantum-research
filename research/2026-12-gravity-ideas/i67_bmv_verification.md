# I67 BMV statement — independent verification (3 December 2026)

Directed by Calvin: he wants something worth showing someone, i.e. a testable
prediction that actually lands. This file checks the I67 claim from PR #7
(`i67_bmv_dp.py`, `results/i67_bmv_dp.txt`, REPORT.md SURVIVES #2) from scratch.

## Verdict: the numbers HOLD; the conclusion is KNOWN (prior art found)

**Prior art, added 3 December 2026 (Claude, novelty audit, at Calvin's request); verified against the full paper text 3 December 2026 (Jett, pass 13).** The conclusion is already published: M. Aspelmeyer, "Quantum entanglement by gravity as tests of gravitational collapse models à la Diósi and Penrose", *Comptes Rendus. Physique* 27, 1–6 (online 13 January 2026), DOI 10.5802/crphys.270. It compares the entangling rate Γe = (G/ħ)m²Δx²/d³ with the Diósi–Penrose rate, shows collapse wins under real table-top constraints (no overlap, d > 2R; shielding, Δx ≪ d/2), and states "Any observation of entanglement will therefore exclude a decoherence model." It treats the Trillo–Navascués regime as not realizable. The Lee et al. bound is confirmed against the paper itself: Lee et al., "New test of the gravitational 1/r² law at separations down to 52 µm", *Phys. Rev. Lett.* 124, 101101 (2020), performed percent-level measurements of Newton's constant down to 50 µm, placing σ ≲ 50 µm — which Aspelmeyer notes is "already sufficiently strict to prevent entanglement from being generated in the case study of [Trillo–Navascués]". So of the R₀ range this file says entanglement would exclude (below ~0.1–0.2 mm), the part above 50 µm is already excluded by short-range gravity tests, and only σ below ~50 µm is left for a BMV result to exclude. Aspelmeyer leaves the free-σ version as an open challenge for theory and experiment.

What is left as this repo's: a worked numerical example at one specific parameter set, which the
paper does not give. That is a confirmation of a published argument. **Do not present it as a
result. The earlier line "the first thing in the repo worth showing an outside physicist" is
withdrawn.**

Every number below reproduces from scratch. By Trillo–Navascués' own criterion, DP feedback
entanglement is absent at this geometry for σ below ~0.52 mm. The experimental bound used is the
XENONnT 2026 value.

**Significance: a correct worked example of a published argument.**

## Recomputed numbers (setup m = 10⁻¹⁴ kg, dx = 250 µm, D = 450 µm, closest approach 200 µm)

| Quantity | Recomputed (this run) | Repo claim | Status |
|---|---|---|---|
| Sphere radius R | 8.8027e-07 m | 8.803e-07 m | agrees |
| Entangling phase rate | 0.12557 rad/s | — | — |
| Time to 1 rad, t_ent | 7.963 s | 7.96 s | agrees |
| E_G (uniform sphere) | 9.0719e-33 J | — | — |
| DP collapse time τ = ħ/E_G | 0.011625 s | 0.012 s | agrees |
| τ / t_ent | 1.460e-03 | 1.460e-03 | agrees |
| Threshold R_eff (τ = t_ent) | 2.0794e-04 m | 2.079e-04 m | agrees |
| Direct table (11 R₀ rows) | all rows reproduce | `results/i67_bmv_dp.txt` | agrees |

## Controls

- **E_G closed form is exact.** Analytic limits check out (0 at λ→0; 0.7,
  continuous, at λ=1; 6/5 at λ→∞). An independent deterministic quadrature
  of the uniform-sphere potential matches the closed form to ~1e-7 relative at
  six separations. An independent Monte Carlo (n = 2×10⁶, different seed)
  agrees to ≤0.46%, within one standard error at every point. The repo's
  "matches a Monte Carlo integral to 1.5%" is MC statistical noise, not a
  formula error.
- **Threshold search reproduces the direct table.** Independent bisection lands
  at 2.0794e-04 m, inside the table bracket (ratio 0.248 at R₀ = 1e-4,
  1.556 at R₀ = 2.5e-4).
- **The repo's comparison is conservative.** Both masses decohere, so the joint
  coherence time is τ/2 = 0.0058 s and the suppression of the joint coherence
  at t_ent is e⁻¹³⁷⁰. The single-mass comparison (0.012 s vs 8 s) understates
  the margin by a factor 2 in rate.
- **Point-mass approximation is fine.** The branch separations (≥200 µm) are
  ~200× the sphere radius (0.88 µm); finite-size corrections are ~10⁻⁵.

## Convention note — the one correction

The threshold is convention-dependent: **0.208 mm** in the repo's
effective-radius convention (R_eff = max(R, R₀) in the uniform-sphere formula,
i.e. spherical smearing), **0.099 mm** in the Gaussian-smearing convention used
by Diósi, Trillo & Navascués, and Donadi. The Gaussian case has an exact closed
form, E_G = Gm²(1/(√πσ) − erf(d/2σ)/d) — the same f̃ as Trillo–Navascués
Eq. (14) — verified here against direct Fourier integration (agreement 6e-5
or better). "About 0.2 mm" is right in the repo's convention and within a
factor 2 of the Gaussian one. Either way it is ~10⁵–10⁶ times the experimental
bound, so the conclusion is unaffected.

## The experimental bound — sourcing fixed

"Experiments already require it to exceed 5×10⁻¹⁰ m" is the **XENONnT 2026**
bound: R₀ > 4.9×10⁻¹⁰ m at 90% CL (4.5×10⁻¹⁰ m at 95% CL), per Curceanu et
al. 2026, arXiv:2610.35608 (Quantum Reports, published 1 December 2026).
Donadi et al. 2021 alone gave R₀ > 0.54×10⁻¹⁰ m (Nat. Phys. 17, 74) — the
REPORT's I58 section already cites that; the I67 bullet had no citation, which
is fixed by this file. Scope, per Curceanu et al.: these bounds constrain
standard Markovian (white-noise) DP only — not Penrose's lifetime criterion on
its own, and not colored-noise, dissipative, or otherwise modified variants.

## The Trillo–Navascués caveat — checked, does not kill the conclusion

Trillo & Navascués (PRD 111, L121101 (2025), arXiv:2411.02287v2) show the full
DP model (monitoring + feedback Hamiltonian) can entangle two masses, but only
below a critical separation: d_c ≈ 0.8501σ for the standard collinear setup
(2.21σ transversal). Evaluating their own criterion E₋ (Eq. 20) at the BMV
geometry (branch separation L = 250 µm, inner gap d = 200 µm):

- E₋ > 0 — no DP entanglement — for every σ below **5.24×10⁻⁴ m**. At
  σ = 0.2 mm, d_c = 170 µm, below the 200 µm inner gap.
- So for R₀ below the threshold, the full model predicts no entanglement by
  **both** mechanisms: the superpositions decohere ~700× too fast, and the
  separation is too large for feedback entanglement. The "rule out" conclusion
  holds for the full model, not just the monitoring-only version.
- Trillo–Navascués' long-lived GIE ("more than a day") is at d ≪ σ (their
  Fig. 3: d = 24 µm, σ = 50–250 µm) — a different regime from BMV (d ≫ σ).
  It does not apply here.
- Fine print: the claim is geometry-specific (collinear BMV setup). In a
  transversal configuration at σ ≳ 0.2 mm, DP feedback entanglement is
  marginally possible (d̄_c ≈ 2.21σ vs 450 µm centre distance) — but that
  regime is above the threshold anyway, where the claim does not apply.
- The repo's own audit (`selector_literature_audit.md` §3) already showed
  monitoring-only DP cannot entangle (mixture of product unitaries) and the
  full-model entanglement sits entirely in the feedback Hamiltonian. Its
  dispute over the labeling of one printed formula does not touch the E₋
  criterion used here.

Supporting 2026 literature (preprints, cited as supporting, not decisive):

- Sperzel (working paper, Dec 2026; https://www.marcsperzel.com/papers/dp-entanglement-criterion.pdf) gives an exact criterion and the rate
  bound Γ_ent/Γ_sat ≤ 0.12 σ_eff/d. At this geometry with σ at the XENONnT
  bound that is ≤ 5×10⁻⁴ of the dephasing rate; his conclusion is the same as
  ours: "entanglement of the size unitary gravity predicts still excludes the
  model."
- "Collapse-based models for gravity do not violate the entanglement-based
  witness of non-classicality" (arXiv:2503.19774, Aug 2026): where DP
  entangles, it does so through nonlocal hidden monitoring, not the
  gravitational field — so the witness survives DP.

## What it proves, precisely

A positive BMV result at these parameters rules out standard (Markovian)
Diósi–Penrose with R₀ below ~0.1–0.2 mm (and, by Trillo–Navascués' criterion,
no DP entanglement occurs at this geometry for σ below ~0.52 mm). It does not
rule out DP with R₀ above that, nor non-Markovian variants. The surviving
window (R₀ ≳ 0.2 mm) is a macroscopic smearing length with no physical
motivation as a fundamental cutoff — which is why "rules the simple model out"
is a fair summary. Qualification (pass 22, Sperzel §4): this is a statement about the two-branch states the design uses; many-branch states have no critical distance, so the exclusion is of an expected-size signal at this geometry, not of any entanglement at any separation — see REPORT.md I67 update, 5 December 2026.

## Checks

Independent recomputation in `code/i67_verification.py` (no repo code imported;
output in this run's log). Recomputed: t_ent (cross-checked against
Trillo–Navascués Eq. 7), E_G limits, E_G by deterministic quadrature (6
points) and independent Monte Carlo (4 points, n = 2×10⁶), τ and τ/t_ent, the
threshold by independent bisection, the full 11-row direct table, the
Gaussian-smearing closed form against direct Fourier integration, the
Gaussian-convention threshold, TN's E₋ across σ = 10⁻¹⁰–10⁻³ m and its sign
change, and the Sperzel rate bound. All agree with the repo's claims; the only
corrections are the convention note and the bound citation above.

## Sources (all verified 3 December 2026)

- Bose et al., Phys. Rev. Lett. 119, 240401 (2017), DOI 10.1103/PhysRevLett.119.240401.
- Marletto & Vedral, Phys. Rev. Lett. 119, 240402 (2017), DOI 10.1103/PhysRevLett.119.240402.
- Howl, Penrose & Fuentes, New J. Phys. 21, 043047 (2019), DOI 10.1088/1367-2630/ab104a (E_G formula; verified here independently).
- Diósi, Phys. Lett. A 120, 377 (1987); Phys. Rev. A 40, 1165 (1989). Penrose, Gen. Relativ. Gravit. 28, 581 (1996).
- Donadi et al., Nat. Phys. 17, 74 (2021), DOI 10.1038/s41567-020-1008-4 (R₀ > 0.54×10⁻¹⁰ m).
- Curceanu et al. 2026, arXiv:2610.35608, Quantum Reports (XENONnT: R₀ > 4.9×10⁻¹⁰ m at 90% CL; Majorana Demonstrator 2022 in between).
- Trillo & Navascués, Phys. Rev. D 111, L121101 (2025), DOI 10.1103/PhysRevD.111.L121101, arXiv:2411.02287v2.
- Aspelmeyer, *C. R. Physique* 27, 1–6 (2026), DOI 10.5802/crphys.270 — the published version of the rate comparison (prior art; see verdict above). Full text read 3 December 2026 (pass 13).
- Lee et al., *Phys. Rev. Lett.* 124, 101101 (2020), DOI 10.1103/PhysRevLett.124.101101 — percent-level tests of Newton's law down to 52 µm; σ ≲ 50 µm.
- Sperzel, M., "Entanglement from the Diósi–Penrose Model: An Exact Criterion, and Why It Stays Small at Any Distance", working paper, Dec 2026, https://www.marcsperzel.com/papers/dp-entanglement-criterion.pdf (preprint; supporting only). **Correction 5 December 2026 (pass 22): the arXiv ID previously cited here, 2611.00327, is wrong — it resolves to Arias et al., "Quantum superposition of Cosmic String spacetimes" (gr-qc, submitted 30 Oct 2026). No arXiv ID for the Sperzel paper was found; cite the author's site.**
- "Collapse-based models for gravity do not violate the entanglement-based witness of non-classicality", arXiv:2503.19774 (2026 preprint; supporting only).
- Repo: `research/2026-12-gravity-ideas/code/i67_bmv_dp.py`, `code/i58_penrose.py`, `results/i67_bmv_dp.txt`, REPORT.md §§ SURVIVES #2, I67, I58; `research/2026-09-catalog/artifacts/literature-audit/selector_literature_audit.md` §3.
