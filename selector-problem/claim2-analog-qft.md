# Claim 2's continuous-time analog — found in QFT form (pass 25, 8 December 2026)

The question (OPEN-ITEMS item 4): Claim 2's deployment uses BGNP's
E_wedge — a causal-but-not-localizable channel — as an
axiom-independence witness in a trajectory axiomatization. Three
targeted searches found no continuous-time analog of the *channel*:
the continuous process tensor is where one would live, but no example
was known. A fourth search, with a new angle — the algebraic QFT
measurement literature (Sorkin → Fewster–Verch → Mandrysch–Simmons–
Navascués) — finds it.

## The angle

Sorkin's impossible measurements point the *opposite* way from what
was needed: they are local-but-acausal operations (R. D. Sorkin,
"Impossible measurements on quantum fields", arXiv:gr-qc/9302018
(1993)). The Fewster–Verch (FV) framework resolves Sorkin by
defining local operations as local probe couplings (C. J. Fewster &
R. Verch, "Quantum fields and local measurements", *Commun. Math.
Phys.* 378, 851–889 (2020), arXiv:1810.06512), and Jubb identified
the causality criterion such operations must satisfy — past-support
non-increasing (PSNI), also called causal transparency (I. Jubb,
"Causal state updates in real scalar quantum field theory",
*Phys. Rev. D* 105, 025003 (2022), arXiv:2106.09027; R. Oeckl,
arXiv:2409.08748). Simmons quantified how strong causality is: the
causal channels are nowhere dense among the local channels (R.
Simmons, "Causality is rare", arXiv:2603.25315 (Mar 2026)) — but that
is the local→causal axis, not the analog. The analog is in
Mandrysch, Simmons & Navascués.

## The analog: Mandrysch–Simmons–Navascués box channels

J. Mandrysch, R. Simmons & M. Navascués, "Causality and realizability
of local operations in quantum field theory", arXiv:2607.12976 (v2,
22 Aug 2026), in the free scalar field, construct *box channels*:
Weyl channels parameterized by an arbitrary non-signaling
distribution P ∈ C_ns (Definition 25, Eq. (128)):

  Ω := Σ_{a,b,α,β} P(a,b|α,β) Ω^A_α ∘ Ω^B_β ∘ D^{a f_A} ∘ D^{b f_B},

a convex mixture (weights P) of products of local Weyl instruments
and field displacements. The results that matter here:

- **Causal (Proposition 27).** Every box channel is causal — it
  satisfies the PSNI/Jubb causality condition — for any interaction
  zone containing its supports, whatever P is.
- **FV-realizable ⇒ quantum correlations only (Proposition 23).** In
  a Bell experiment around an FV-realizable channel, the outcome
  distribution must lie in C_qc (commuting-operator quantum
  correlations): the FV scattering morphism lets the whole experiment
  be rewritten as commuting local POVMs on system ⊗ probe.
- **The box channel recovers its hidden P (Proposition 29).** For a
  compatible Bell setup there are squeezed states ω_λ, Weyl POVMs and
  local displacement channels such that the Bell-experiment
  distribution tends to P(a,b|α,β) as λ → 0.
- **Hence not FV-realizable (§V.2.3).** If P ∉ C_qc (e.g. a PR box),
  the box channel cannot be approximated by any FV scheme, no matter
  how large its interaction zone is taken. The U property (Definition
  30) makes this zone-independent; the massless Klein–Gordon field in
  1+1-dimensional Minkowski spacetime has it (Proposition 31), and so
  do generic scalar QFTs under mild conditions (Proposition 32).
- **Undecidability (§V.3).** Determining whether a Weyl channel is
  FV-implementable is uncomputable, by reduction to the
  undecidability of the quantum-correlation set.

The analogy table:

| BGNP (finite-dimensional) | MSN (free scalar field) |
|---|---|
| causal (no signaling A↔B) | causal (PSNI / Jubb) |
| localizable (LOSE: local ops + shared entanglement) | FV-realizable (local probe coupling, composable in networks) |
| E_wedge (§VI.B, quant-ph/0102043) | box channel with P ∉ C_qc (Def. 25) |
| non-localizability via correlation/entanglement bounds | non-FV-realizability via P ∉ C_qc (Prop. 23 + Prop. 29) |

## Verdict — and its limits

The continuous-time/field analog of the *channel* is **found**. Item
4's status now splits:

- **Channel analog: found.** A causal-but-not-locally-implementable
  channel exists in the field setting, proven by the same style of
  argument as BGNP (a correlation separation: locally implementable
  ⇒ quantum correlations; the channel realizes P outside them).
- **Deployment novelty: still unknown.** Nobody has deployed such a
  channel as an axiom-independence witness in a trajectory
  axiomatization. That was item 4's actual question, and it is
  untouched by MSN — they work in AQFT measurement theory, not in
  trajectory axiomatizations.

Four caveats, recorded so the analogy is not overstated:

1. **The separation mechanism differs.** E_wedge is a genuine quantum
   channel that is causal yet not LOSE-implementable — the
   non-localizability lives *inside* quantum theory. A box channel
   fails FV-realizability by encoding a post-quantum box P ∉ C_qc:
   the correlations it would generate in a Bell experiment are
   super-quantum. The structural position matches (causal, not
   locally implementable, proven by a correlation argument); the
   reason is stronger in MSN than in BGNP.
2. **FV-realizability ≠ LOSE-localizability as definitions.** FV
   schemes use probe QFTs and causal factorization; LOSE uses shared
   entanglement and local operations. The translation between the two
   notions of "locally implementable" still needs a careful
   statement; this note records the analogy, not the translation.
3. **MSN themselves argue the non-realizable box channels are
   unphysical** (§VI, abstract): a scalar QFT in which all causal
   operations were realizable would admit Bell correlations violating
   information causality and other physical principles (Linden et
   al. 2007; Pawłowski et al. 2009; Navascués & Wunderlich 2009;
   Fritz et al. 2013), so "the set of causal instruments is too large
   to be the basis for a QFT measurement theory". As a *physical*
   witness the box channel is suspect in a way E_wedge is not — the
   moral in both cases is the same (causality ≠ localizability), but
   the box channel buys its separation with post-quantum resources.
4. **Setting.** Free scalar field, infinite-dimensional AQFT; the
   repo's Claim 2 is about finite-dimensional bipartite channels.
   The box channel is a unital CP map on the field algebra, so it is
   a legitimate global quantum operation — the same status E_wedge
   has as a global superoperator — but the field setting is not the
   repo's setting.

What would settle the deployment question: a paper — or a repo
construction — that imports a causal-but-not-localizable channel into
a trajectory axiomatization as an independence witness. Still
unknown. What would *break* the channel analogy: a proof that
FV-realizability and LOSE-localizability coincide once translated, or
that the box channels' post-quantum character disqualifies them as
analogs at all — either would be a result, and is left open.

## Adjacent results on the realizability axis (pass 37, 9 December 2026)

The channel analog is found; the deployment question is still open.
Six adjacent results sharpen what "realizable" and "deployable" could
mean. None of them closes deployment novelty (tenth search angle,
9 December 2026).

- **Mandrysch & Navascués 2025 — the positive counterweight.**
  J. Mandrysch & M. Navascués, "Quantum field measurements in the
  Fewster–Verch framework", *Lett. Math. Phys.* 115, 115 (2025),
  arXiv:2411.13605, doi:10.1007/s11005-025-02001-3.
  Gaussian-modulated measurements of a locally smeared field ARE
  FV-realizable, and the probe measurement that induces one can itself
  be chosen Gaussian-modulated — so Gaussian field measurements have a
  movable "FV-Heisenberg cut" (the probe regress closes for this
  class); projective field measurements are also FV-modelable. Same
  authors as MSN; precursor paper (arXiv Nov 2024, journal Oct 2025).
  It sharpens the picture: the FV-realizable class is non-trivial
  (Gaussian + projective field measurements in), but box channels are
  out — the boundary runs between them, not around all of QFT
  measurement.
- **Oeckl 2025 — causal continuous-outcome measurements via
  regularized POVMs.** R. Oeckl, "Spectral decomposition of field
  operators and causal measurement in quantum field theory",
  *J. Math. Phys.* 66, 042302 (2025), DOI 10.1063/5.0245368,
  arXiv:2409.08748v2. A one-parameter family of Gaussian-regularized
  POVMs for a field observable with continuous outcomes: inherits the
  field's locality, causally transparent (no superluminal signalling,
  a possible measurement in Sorkin's sense), converges weakly to the
  spectral measure of the field operator (explicit form Theorem 3.18,
  free bosonic QFT). A detector-model route to causal
  continuous-outcome measurements — adjacent on the realizability
  axis.
  - *Caveat — the ε→0 limit.* The follow-up, R. Oeckl, "Causal
    measurement in quantum field theory: spacetime", *Phys. Rev. D*
    113, 085002 (2026), DOI 10.1103/5gl8-3j6p, arXiv:2511.06566v2
    (2 Apr 2026), completes the covariant spacetime extension
    (regularized joint measurement of spacetime-localized observables;
    probes causally transparent, Theorem 4.3) — and states the price:
    the ε→0 limit does exist for the operators Π_A^ε[f] but NOT for
    the quantum operations A^ε(q) or A^ε[f]; the limit exists only
    "under the trace", i.e. for outcome probabilities / expectation
    values (Eq. (21), via Lemma 4.8 of Oeckl 2025). So the Oeckl route
    gives causal measurements only as regularized families, with the
    ideal limit living at the level of probabilities, not operations.
- **Simmons et al. 2026 — the sharpness bound.** R. Simmons,
  M. Papageorgiou, M. Christodoulou & Č. Brukner, "Factorisation
  conditions and causality for local measurements in QFT",
  *Phys. Rev. D* 114, 085013 (2026), arXiv:2511.21644v3 (25 Sep 2026).
  From an explicit pointer model based on local S-matrices: the
  sharpness of any physical measurement of a smeared field φ(f) is
  bounded below by Δ_R(f,f)^{1/2}, the square root of the retarded
  propagator smeared against f — a constraint absent from the
  abstractly constructed measurement maps, which their channels
  otherwise reproduce. A concrete realizability constraint on what a
  deployed local measurement can be, complementary to MSN's
  FV-realizability criterion. (Hierarchy of factorisation conditions
  excluding superluminal signalling and retrocausality; continuous
  additivity of the local S-matrix sufficient.)
- **Vilasini & Renner 2024 — the deployment no-go.** V. Vilasini &
  R. Renner, "Embedding cyclic causal structures in acyclic
  spacetimes: no-go results for process matrices",
  arXiv:2203.11245v4 (Oct 2024). Impossible to physically implement
  indefinite causal order processes with spacetime-localized systems;
  any physical implementation fine-grains to a fixed acyclic
  information-theoretic causal order compatible with the spacetime
  order. Directly constrains what "deployment" of a
  causal-but-not-localizable channel could mean physically — the
  strongest adjacent no-go for the deployment question so far. Does
  not close deployment novelty (it constrains indefinite-order
  processes, not the MSN box-channel analog directly), but the note
  cites it as the boundary.
- **Steffinlongo & Dourdent 2026 — SHIFT via switch.** A.
  Steffinlongo & H. Dourdent, "Simulating Noncausality with Quantum
  Control of Causal Orders", arXiv:2502.15579v3 (24 Aug 2026);
  *Phys. Rev. Research*, doi:10.1103/9jss-yf1c. The SHIFT measurement
  (nonlocality without entanglement; via Kunjwal–Baumeler, *Phys. Rev.
  Lett.* 131, 120201 (2023), corresponds to the Lugano process) can be
  implemented using a quantum switch of classical communications with
  quantum inputs; successful SHIFT discrimination witnesses causal
  nonseparability rather than noncausality. Closest yet to a physical
  realization of an indefinite-order structure — the quantum switch
  itself is experimentally realized (Procopio et al., *Nat. Commun.*
  6, 7913 (2015); Rubino et al., *Sci. Adv.* 3, e1602589 (2017)) —
  but it simulates the Lugano structure via a switch; it does not
  deploy a causal-but-not-FV-realizable box channel in QFT. Does not
  close deployment novelty.
- **Pauwels et al. 2025 — localization cost.** J. Pauwels,
  A. Pozas-Kerstjens, F. Del Santo & N. Gisin, "Classification of
  joint quantum measurements based on entanglement cost of
  localization", *Phys. Rev. X* 15, 021013 (2025),
  doi:10.1103/PhysRevX.15.021013, arXiv:2408.00831. Adjacent on the
  localization axis: which joint measurements can be localized with a
  finite amount of entanglement (finite-resource teleportation-based
  schemes; all two-qubit measurements classified at the first levels
  of the hierarchy). Not a QFT deployment.

## References (all verified this pass)

- R. D. Sorkin, "Impossible measurements on quantum fields",
  arXiv:gr-qc/9302018 (1993); in *Directions in General Relativity*,
  vol. 2 (Cambridge Univ. Press, 1993), pp. 293–305. Abstract read.
  Local-but-acausal: the opposite direction from the analog.
- C. J. Fewster & R. Verch, "Quantum fields and local measurements",
  *Commun. Math. Phys.* 378, 851–889 (2020), arXiv:1810.06512.
  Abstract read (FV framework; induced observables localized in the
  causal hull of the coupling region).
- I. Jubb, "Causal state updates in real scalar quantum field
  theory", *Phys. Rev. D* 105, 025003 (2022), DOI
  10.1103/PhysRevD.105.025003, arXiv:2106.09027. Abstract read (PSNI
  is necessary and sufficient for causality in real scalar QFT).
- R. Simmons, "Causality is rare: some topological properties of
  causal quantum channels", arXiv:2603.25315 (Mar 2026). Abstract
  read (causal channels nowhere dense in local channels).
- J. Mandrysch, R. Simmons & M. Navascués, "Causality and
  realizability of local operations in quantum field theory",
  arXiv:2607.12976 (v2, 22 Aug 2026). Abstract read; §I
  (introduction) and §§V.2.1–V.2.3 (Props. 23, 27, 29; Defs. 25, 28,
  30; Props. 31–32) read in full text.
- D. Beckman, D. Gottesman, M. A. Nielsen & J. Preskill, "Causal and
  localizable quantum operations", *Phys. Rev. A* 64, 052309 (2001),
  arXiv:quant-ph/0102043. E_wedge, §VI.B. Already cited in the repo.

Pass 37 additions (all verified 9 December 2026):

- J. Mandrysch & M. Navascués, "Quantum field measurements in the
  Fewster–Verch framework", *Lett. Math. Phys.* 115, 115 (2025),
  arXiv:2411.13605, doi:10.1007/s11005-025-02001-3. Abstract + §1
  read (Springer page + arXiv record).
- R. Oeckl, "Spectral decomposition of field operators and causal
  measurement in quantum field theory", *J. Math. Phys.* 66, 042302
  (2025), DOI 10.1063/5.0245368, arXiv:2409.08748v2. arXiv record
  read; Gaussian-kernel details confirmed from the ar5iv HTML text
  (Π_ξ^ε(q); A_ξ^ε(q)(σ) = √(2π) ε Π_ξ^ε(q) σ Π_ξ^ε(q)).
- R. Oeckl, "Causal measurement in quantum field theory: spacetime",
  *Phys. Rev. D* 113, 085002 (2026), DOI 10.1103/5gl8-3j6p,
  arXiv:2511.06566v2 (2 Apr 2026). Abstract + §3.2 read in full text:
  the ε→0 limit does not exist for the quantum operations A^ε(q) or
  A^ε[f]; it exists under the trace (Eq. (21), Lemma 4.8 of Oeckl
  2025); probes causally transparent (Theorem 4.3).
- R. Simmons, M. Papageorgiou, M. Christodoulou & Č. Brukner,
  "Factorisation conditions and causality for local measurements in
  QFT", *Phys. Rev. D* 114, 085013 (2026), arXiv:2511.21644v3
  (25 Sep 2026). Abstract read (arXiv record + APS page).
- V. Vilasini & R. Renner, "Embedding cyclic causal structures in
  acyclic spacetimes: no-go results for process matrices",
  arXiv:2203.11245v4 (Oct 2024). Abstract read.
- A. Steffinlongo & H. Dourdent, "Simulating Noncausality with
  Quantum Control of Causal Orders", arXiv:2502.15579v3 (24 Aug 2026);
  *Phys. Rev. Research*, doi:10.1103/9jss-yf1c. Abstract read (arXiv
  record + APS page).
- J. Pauwels, A. Pozas-Kerstjens, F. Del Santo & N. Gisin,
  "Classification of joint quantum measurements based on entanglement
  cost of localization", *Phys. Rev. X* 15, 021013 (2025),
  doi:10.1103/PhysRevX.15.021013, arXiv:2408.00831. Abstract read
  (APS page + arXiv record).
