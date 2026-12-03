# Tracker — what AI has checked in this repo

A running log of every check an AI has made on this repo's math and sources:
what was checked, who checked it, when, and the result. Anyone can see at a
glance what has been verified and what hasn't.

Results: **verified** (checked against the source; stands as written),
**corrected** (was wrong; fixed in the same pass), **could-not-source**
(looked, found nothing citable — do not invent a source for it),
**still-open** (checked, not settled; needs more work or a decision).

Rules: append new rows; never rewrite history. A row records the state of
knowledge on its date — if a later pass overturns it, add a new row saying so.

## Pass 1 — 2 December 2026, Jett (Muse Spark)

Restructure + sourcing pass on branch `sourcing/pass-1` (commits d6af2c81–1aac4372).

| Date | File / claim | Checked by | Result | Notes |
|---|---|---|---|---|
| 2026-12-02 | Top README structure | Jett, pass 1 | corrected | Restructured into novel / prior-art / ideas sections (d6af2c81). |
| 2026-12-02 | Toy THEORY_SKETCH: Bell date, Wheeler attribution, Price–Wharton correction | Jett, pass 1 | corrected | Sources added (5bfce800). |
| 2026-12-02 | Toy CALVIN_IDEAS I32/I35/I37/I38 wording and counts | Jett, pass 1 | corrected | (2c7e35a3). |
| 2026-12-02 | Selector README structure + full sources | Jett, pass 1 | corrected | Restructured into novel / prior-art / ideas sections (619d9a9a). |
| 2026-12-02 | Selector §3 citations; OCB use; "13/13 sabotages" claim; foliation-control wording | Jett, pass 1 | corrected | "13/13 sabotages" withdrawn (dfb976ce). |
| 2026-12-02 | Lemma D status; OPEN-ITEMS item 7 blanket assertion, item 8 count, item 9 foliation wording | Jett, pass 1 | corrected | (25069e59). |
| 2026-12-02 | Bott-index check; Part D graded-recovery result; E2; Barrett/HJW/KSW citations; foliation + OCB + GP wording; catalog bibliography | Jett, pass 1 | corrected | Part D retracted as vacuous by construction; E2 deleted (1aac4372). |

## Pass 2 — 2 December 2026, Jett (Muse Spark)

Solve pass: pull threads from Calvin's ideas, do the math, source everything.
PR #1 fixes verified already landed (see below); nothing pushed for them.

| Date | File / claim | Checked by | Result | Notes |
|---|---|---|---|---|
| 2026-12-02 | PR #1 README CKW downgrade (toy README, "Why only 1D survives") | Jett, pass 2 | verified | Already landed in commit 30db916d (1 Dec 2026, one minute after Codex's review) and merged to master 2 Dec 2026; the corrected text (CKW bounds squared concurrence, not mutual information; GHZ pairwise MI ln 2 at any size; reason open) is on master and on `sourcing/pass-1`. Nothing to push. |
| 2026-12-02 | PR #1 toy3.py RUN 3 converged flag | Jett, pass 2 | verified | `converged=False` before the loop, set only on the actual `if key==prev:` break, printed as `fixed_point={converged}` — byte-identical on master, the PR branch, and `sourcing/pass-1`. Nothing to push. |
| 2026-12-02 | Konopka–Markopoulou–Severini 2008 citation (toy README §2) | Jett, pass 2 | verified | Phys. Rev. D 77, 104029 (2008), DOI 10.1103/PhysRevD.77.104029, arXiv:0801.0861. The "not re-verified" flag is removed. |
| 2026-12-02 | Trugenberger papers (toy README §2) | Jett, pass 2 | verified | JHEP 09, 045 (2017), DOI 10.1007/JHEP09(2017)045, arXiv:1610.05934; Diamantini & Trugenberger arXiv:1710.00221; Kelly & Trugenberger arXiv:1811.12905 (authors added — the repo named none); Universe 9, 499 (2023), DOI 10.3390/universe9120499, arXiv:2311.17526 (ID confirmed; review read at full-text level, abstract + introduction). |
| 2026-12-02 | Tsirelson 1980 page numbers (catalog bibliography) | Jett, pass 2 | verified | B. S. Cirel'son, Lett. Math. Phys. 4(2), 93–100 (1980), DOI 10.1007/BF00417500. The repo's "93–100" was already right. |
| 2026-12-02 | Kretschmann–Schlingemann–Werner 2008 (KMS) | Jett, pass 2 | verified | IEEE Trans. Inf. Theory 54(4), 1708–1717 (2008), DOI 10.1109/TIT.2008.917696, arXiv:quant-ph/0605009. Repo citation correct. |
| 2026-12-02 | Lewis 1996 full citation (R06/R07 survival audit) | Jett, pass 2 | verified | A. S. Lewis, "Derivatives of Spectral Functions", Math. Oper. Res. 21(3), 576–588 (1996), DOI 10.1287/moor.21.3.576; Theorem 1.1, p. 577. Added to the catalog bibliography. |
| 2026-12-02 | Palmer invariant set theory (I32 superdeterminism prior art) | Jett, pass 2 | verified | T. N. Palmer, Proc. R. Soc. A 465, 3165–3185 (2009), DOI 10.1098/rspa.2009.0080, arXiv:0812.1148. Pages resolved: 3165–3185 (Royal Society contents page: Palmer starts 3165, next article starts 3187). The arXiv journal-ref field "3187–3207" is wrong — it is the next article's range. |
| 2026-12-02 | Tilloy & Diósi 2017 full citation (OPEN-ITEMS item 7) | Jett, pass 2 | verified | "Principle of least decoherence for Newtonian semi-classical gravity", Phys. Rev. D 96, 104045 (2017), DOI 10.1103/PhysRevD.96.104045, arXiv:1706.01856 (submitted 6 Jun 2017). |
| 2026-12-02 | Feng, Vedral & Marletto v3 date (monitoring note) | Jett, pass 2 | corrected | arXiv:2503.19774v3 submitted 16 April 2026 (manuscript dated 17 April 2026); journal published 26 May 2026 (Phys. Rev. D 113, 104055). The earlier note's "24 August 2026" v3 header date is withdrawn — it appears nowhere in the v3 record (it matches the manuscript date of Wen arXiv:2509.19377v3, most likely a mix-up). |
| 2026-12-02 | Wen §III pinpoint (collapse source audit) | Jett, pass 2 | verified | arXiv:2509.19377v3, §III.2 "Conditional dynamics and the innovation superoperator": "under the physical conditional measure the innovation has zero conditional mean" (Girsanov-type shift from the normalization step). §III as a whole shows the GKSL equation as the ensemble average of the collapse dynamics. v3 submitted 17 April 2026; manuscript dated 24 August 2026. |
| 2026-12-02 | Piccione gloss, collapse-memory comparison §1 table + §4 | Jett, pass 2 | verified | Full text checked (arXiv:2607.08955v1): Eq. 13 defines the χ₀ initial-correlation object; §VI is "Flash Probabilities"; §VII is "Discussions and Conclusions"; Eq. 59 sits in §VII with the Markovian-limit discussion after it. The "finite-duration auxiliary interactions" are the τ_C collapse-point–qubit interactions (§II); the "initial correlations" are the generally entangled σ₀ of matter and future collapse-point qubits (§III). Gloss stands — no withdrawal. |
| 2026-12-02 | Snoke & Maienshein in-text sentence (textbook-reopening note §7) | Jett, pass 2 | verified | Exact wording now quoted in the note (Entropy 25, 1489 (2023), §5, "Universal fluctuations from a novel source"): dark matter is one of three named candidate universal sources ("gravity noise, dark matter, or some other fundamental field"). The "verify before quoting" flag is removed. |
| 2026-12-02 | Singh Zenodo follow-up records 21193650 / 21858152 (collapse source audit) | Jett, pass 2 | could-not-source | arXiv paper verified (arXiv:2605.29374v1, submitted 28 May 2026). The Zenodo dating is not resolved: record 21858152 is cited as "9 Aug 2026, v5", but a same-title record 21795377 dated 4 Aug 2026, v1, was found instead, and Zenodo record pages returned 403 in this pass. Still open — do not cite a date for the August follow-up until a Zenodo page loads. |
| 2026-12-02 | "Fernald 2006" | Jett, pass 2 | could-not-source | No such citation exists anywhere in the repo, and no matching quantum-foundations paper by that name surfaced in search. Possibly a misremembered name. Left as an open flag — do not invent a citation. |
| 2026-12-02 | Lemma D citation | Jett, pass 2 | could-not-source | No citation found in three earlier literature sweeps or this pass. The proof itself is now written out (`selector-problem/lemma-D-proof.md`): Choi-state proof (finite-dimensional) plus a Heisenberg-picture / multiplicative-domain version that runs dimension-free. Citation still open; no machine check yet. |
| 2026-12-02 | Dilution mechanism, toy e15 (h=0 limit) | Jett, pass 2 | verified | Closed-form derivation in `research/2026-12-spacetime-toy/DILUTION_DERIVATION.md`, numerically checked from the closed form (MI 0.285 at degree 2, 0.055 at degree 4, 0.012 at degree 6, at τJ = 1.16). The h=0 limit reproduces the direction and size of e15's measured drop (0.220 ring vs 0.055 grid, h=0.5) — but it is the h=0 limit, not a derivation of e15's numbers. Still open: run e15 with h=0 and compare against the closed form (prediction I40). |
| 2026-12-02 | New ideas I39–I41 filed (toy CALVIN_IDEAS.md) | Jett, pass 2 | verified | I39 (Lemma D "complete" reading), I40 (h=0 dilution prediction), I41 (I33 weak-measurement bound question; Fuchs–Peres/Banaszek tradeoff citation not yet sourced — do not cite until verified). |

## Pass 3 — 2 December 2026, Jett (Muse Spark)

Heartbeat pass: I41 tradeoff sourced and quantified, Lemma D adjacent
literature, dilution numbers independently recomputed, Singh Zenodo dates
resolved, Fernald flag closed.

| Date | File / claim | Checked by | Result | Notes |
|---|---|---|---|---|
| 2026-12-02 | I41 Fuchs–Peres + Banaszek citations | Jett, pass 3 | verified | Fuchs & Peres, Phys. Rev. A 53, 2038–2045 (1996), DOI 10.1103/PhysRevA.53.2038, arXiv:quant-ph/9512023 (APS abstract + PubMed PMID 9913105); Banaszek, Phys. Rev. Lett. 86, 1366 (2001), DOI 10.1103/PhysRevLett.86.1366, arXiv:quant-ph/0003123 (arXiv journal ref + APS). Fuchs 1998, Fortschr. Phys. 46(4–5), 535–565, arXiv:quant-ph/9611010, also verified (author CV + SEP bibliography). |
| 2026-12-02 | I41 quantitative answer (Banaszek d=2 bound) | Jett, pass 3 | verified | New file `research/2026-12-spacetime-toy/I41_TRADEOFF.md`. Bound endpoints checked from the formula: G=1/2 → F≤1; G=2/3 → F≤2/3. Small-ε expansion F ≤ 1−6ε² confirmed numerically (ε=10⁻³ → F≤0.999994). Forced disturbance is second order in information gain; a weak neutrino probe is nowhere near the bound. I33 stands quantitatively. No numerical ε invented for neutrinos — the result is parametric; computing an actual ε needs a concrete interaction model. |
| 2026-12-02 | Dilution derivation numbers (DILUTION_DERIVATION.md) | Jett, pass 3 | verified | Independently recomputed from the closed-form ρ_ab: MI 0.285 (d=2), 0.055 (d=4), 0.012 (d=6) at τJ=1.16; d=2 eigenvalues 0.025, 0.134, 0.134, 0.707; MI→0 as θ→0 (0.0018 at θ=0.01). Pass 2's numbers confirmed, not taken on trust. |
| 2026-12-02 | Lemma D adjacent literature (BGNP Thm 7) | Jett, pass 3 | verified | Beckman–Gottesman–Nielsen–Preskill, Phys. Rev. A 64, 052309 (2001), DOI 10.1103/PhysRevA.64.052309, arXiv:quant-ph/0102043, §VII Thm 7: semicausal unitary ⟺ tensor product (read in the paper's full text; the proof shows signaling in both directions for non-product unitaries). Unitary case of Lemma D follows as a corollary — written in lemma-D-proof.md. General-channel citation still open. |
| 2026-12-02 | Lemma D adjacent literature (Eggeling et al.) | Jett, pass 3 | verified | Eggeling–Schlingemann–Werner, Europhys. Lett. 57, 782–788 (2002), DOI 10.1209/epl/i2002-00579-4, arXiv:quant-ph/0104027. Semicausal ⟹ semilocalizable. Does NOT imply Lemma D: semilocalizable operations may change B's marginal. Recorded as adjacent, not a citation for the lemma. |
| 2026-12-02 | Singh Zenodo records 21858152 / 21795377 | Jett, pass 3 | verified | Both record pages read in the live browser (earlier 403s were fetcher-side): 21858152 is v5, published 9 Aug 2026, DOI 10.5281/zenodo.21858152; 21795377 is v1, published 4 Aug 2026, DOI 10.5281/zenodo.21795377; the v1 page lists v5 as the newer version. The "9 Aug 2026, v5" dating in the audit was correct. Flag in collapse_source_audit_2026-09-05.md corrected. |
| 2026-12-02 | "Fernald 2006" | Jett, pass 3 | could-not-source | Repo-wide code search for "Fernald" returns 0 hits — the name appears nowhere in the repo — and a second web search finds no quantum-foundations paper of that name (nearest hits are unrelated: a Cognition 2006 citation list and a CS-education paper). Nothing in the repo to correct. Flag closed as unresolvable; do not invent a citation. |

## Pass 4 — 2 December 2026, Jett (Muse Spark)

Reality-check pass: I41's neutrino ε computed from a concrete interaction
model; OPEN-ITEMS items 1, 3, 4, 5, 7 worked against real physics and
literature; selector README idea range corrected.

| Date | File / claim | Checked by | Result | Notes |
|---|---|---|---|---|
| 2026-12-02 | I41 neutrino ε (new file I41_NEUTRINO_EPSILON.md) | Jett, pass 4 | verified | Concrete model: 1 MeV neutrino on one electron, σ(ν_e e) ≈ 10⁻⁴⁴ cm² (LAMPF measured (10.0±1.5±0.9)×10⁻⁴⁵ cm²·E(MeV), Allen et al. PRD 47, 11 (1993); SM theory 9.5×10⁻⁴⁵ cm² from G_F²m_eE/2π×2.21; review Formaggio & Zeller RMP 84, 1307 (2012)). p = σ/w²; de Broglie limit w = ℏc/E gives p ≤ 2.6×10⁻²³, ε ≤ p/6 ≈ 4.3×10⁻²⁴, forced infidelity 6ε² ≤ 1.1×10⁻⁴⁶. Realistic w (1 Å–100 μm): ε ≲ 10⁻²⁹–10⁻³⁷. Reactor flux at 10 m computed 4.5×10¹³ cm⁻² s⁻¹ → one scatter per ~7×10²² yr; CνB (56 cm⁻³/species, 1.95 K) → one per ~10³³ yr. CEνNS robustness bound (COHERENT Science 357, 1123 (2017); CsI (165⁺³⁰₋₂₅)×10⁻⁴⁰ cm²) still negligible. I41's open step closed; I33 stands with ≥46 orders of magnitude of margin. |
| 2026-12-02 | I41_TRADEOFF.md scope section | Jett, pass 4 | corrected | "No numerical ε" scope note replaced with a pointer to the companion file and the headline numbers. |
| 2026-12-02 | CALVIN_IDEAS.md I41 status | Jett, pass 4 | corrected | "One step remains open" replaced with the closed result and numbers. |
| 2026-12-02 | OPEN-ITEMS item 1 (continuum limit) | Jett, pass 4 | verified | Continuum machinery exists and is now cited: Hudson & Parthasarathy, Commun. Math. Phys. 93, 301–323 (1984), DOI 10.1007/BF01258530 (unitary dilations of QDSs; 1986 follow-up states it explicitly); Attal & Pautrat, Ann. Henri Poincaré 7, 59–104 (2006), DOI 10.1007/s00023-005-0242-8, arXiv:math-ph/0311002 (repeated interactions → continuous limit, quantum Langevin equation); continuous measurement theory as the record-resolved continuum analog. What is unattempted is the translation of R1/R2 and event-locality into that machinery. Triage still conjecture. |
| 2026-12-02 | OPEN-ITEMS item 3 (R2 assumption) | Jett, pass 4 | verified | R2's physical content identified: the record must live in a QND observable for the dynamics (Braginsky, Vorontsov & Thorne, Science 209, 547–557 (1980), DOI 10.1126/science.209.4456.547). Still undefended whether nature's selector satisfies it, but the condition is now named. |
| 2026-12-02 | OPEN-ITEMS item 4 (Claim 2 deployment novelty) | Jett, pass 4 | still-open | Targeted search found no prior deployment of BGNP's E_wedge (or any causal-but-not-localizable channel) as an axiom-independence witness in a trajectory axiomatization. Status stays "unknown", not "verified new". |
| 2026-12-02 | OPEN-ITEMS item 5 (Lemma D citation) | Jett, pass 4 | still-open | Fourth targeted search found no general-channel citation. Adjacent, not implying: Mestoudjian et al., arXiv:2511.09494 (causal decomposition for one-way-signalling channels) — semicausal neighborhood, not the identity-marginal factorization. |
| 2026-12-02 | OPEN-ITEMS item 7 (unbuilt model space) | Jett, pass 4 | verified | Tilloy & Diósi translated in full text (2016 App. A.3; 2017 Eqs. 6–9): realized system = matter + classical Φ; auxiliary = initially entangled probes; records = classical signal field ϱ_t(x). Verdict: shared control is classical, NOT the framework's quantum-shared-control class — the entanglement is in auxiliary probes consumed by measurement. Open question sharpened: a model where the mediator stays quantum. |
| 2026-12-02 | Selector README idea range (I29–I38) | Jett, pass 4 | corrected | Stale after pass 3 (ideas now run to I41); corrected to I29–I41. |

## Pass 5 — 2 December 2026, Jett (Muse Spark)

Reality-check pass: OPEN-ITEMS items 2, 5, 6, 7, 9 worked — Tilloy &
Wiseman read in full text, Lemma D citation sweep #5 (Choi 1974 anchor),
BMV/Oppenheim quantum-mediator translation, foliation F-1 control
verified symbolically, interactive-completeness conjecture found
unstated.

| Date | File / claim | Checked by | Result | Notes |
|---|---|---|---|---|
| 2026-12-02 | OPEN-ITEMS item 2 (Claim 1 gap) — Tilloy & Wiseman 2021 read in full text | Jett, pass 5 | verified | New file `selector-problem/claim1-tw-comparison.md`. TW Eq. (2) is conditioning on the bath's hidden configuration, so TW ⊆ conditioned dilation in the broad sense (modulo item 1's continuum scope). Reverse inclusion open — it is TW §6.5's own question restated, with Kent 2017 (PRA 96, 062121) as the candidate separator and linearity of the noise as a sub-question. Corrected a first-glance error in-run: Markovian models are NOT outside the TW class — TW §6.3 says the construction "still works in the Markovian limit". Gambetta & Wiseman 2003 (PRA 68, 062104) verified as the precursor mapping. Item 2 stays open, now precisely stated. |
| 2026-12-02 | OPEN-ITEMS item 5 — Lemma D citation sweep #5 | Jett, pass 5 | still-open | No paper stating Lemma D found (new angles: multiplicative-domain / fixed-point-algebra literature, Koashi–Imoto — about states, not channels fixing a factor). Found instead: the dimension-free proof is a short corollary of Choi's multiplicative-domain theorem, M.-D. Choi, Illinois J. Math. 18, 565–574 (1974), DOI 10.1215/ijm/1256051007 — verified via multiple bibliographic sources. Proof file now cites Choi 1974 for that step. Choi–Johnston–Kribs 2009 (J. Phys. A 42, 245303) recorded as adjacent. Statement still without direct citation; proof now grounded in a published theorem. |
| 2026-12-02 | OPEN-ITEMS item 6 (interactive completeness) | Jett, pass 5 | still-open | Repo-wide search returns only the name — no written statement of the conjecture exists anywhere in the repo. Cannot be attacked until stated. Quarantine stands. |
| 2026-12-02 | OPEN-ITEMS item 7 — quantum mediator (BMV / Oppenheim) | Jett, pass 5 | verified | Bose et al., PRL 119, 240401 (2017), arXiv:1707.06050, and Marletto & Vedral, PRL 119, 240402 (2017), DOI 10.1103/PhysRevLett.119.240402, arXiv:1707.06036, verified (arXiv abstract pages + PRL records). Marletto–Vedral theorem: any mediator of entanglement must itself be quantum. Translated into the framework's definitions: mediator-stays-quantum half is realized (BMV), but not as a collapse model — no continuous records, no selection events; both are proposals, not performed experiments. Oppenheim, PRX 13, 041040 (2023), DOI 10.1103/PhysRevX.13.041040, verified as the classical-mediator foil. Remaining unbuilt piece is specifically a collapse model with a quantum mediator and continuous records. |
| 2026-12-02 | OPEN-ITEMS item 9 — foliation F-1 control support | Jett, pass 5 | verified | Independent sympy check of f(θ) = −sin³(θ/2)·cos(θ/2)/4: f(π/2) = −1/16 = −0.0625 (matches statement); zeros only at θ = 0, π, 2π on [0, 2π]; max \|f\| = 3√3/64 ≈ 0.0812 at θ = 2π/3, 4π/3. F-2 (1/8) exceeds F-1 max, so the controls separate in magnitude. Named instance closed; the general sampled-only audit (MC checks C4, E4, M2, V1, V2, O2 + float-regression originals per STATUS_DELTA.md) still open. |

## Pass 6 — 2 December 2026, Jett (Muse Spark)

Reality-check pass: Kent 2017 examined as a selector under A0–A5+R
(full text); the candidate separator is settled — Kent is not a selector.

| Date | File / claim | Checked by | Result | Notes |
|---|---|---|---|---|
| 2026-12-02 | OPEN-ITEMS item 2 — Kent 2017 as a selector (new file kent-2017-selector-status.md) | Jett, pass 6 | verified | Kent read in full text (arXiv:1608.04805v3; PRA 96, 062121 (2017)). Verdict: NOT a selector under A0–A5+R — fails A0 (instrument choices are beables, hence functions of the theory's single random draw D, the late-time click distribution), A5 (beables at t defined by conditioning on late-time photodetection outcomes), R (only selection is D, realized at late time; nothing readable at t); structurally not a trajectory theory ("evolving expectation value beables, rather than sequences of orthogonal projective measurements", §VI). Kent demoted from candidate separator; reverse inclusion still open, no named candidate remains. Caveat recorded: Kent's late-time measurements are fictitious postulates, so A5's literal wording is arguable — verdict rests on the dependence structure. |
| 2026-12-02 | Kent 2017 critical literature | Jett, pass 6 | verified | Butterfield & Marsh, J. Phys.: Conf. Ser. 1275, 012002 (2019), DOI 10.1088/1742-6596/1275/1/012002, arXiv:1902.01294 — confirms the final-boundary-condition reading ("Nature selects this final boundary condition with the orthodox late-time Born probability"). Marsh, arXiv:1811.08950 (2018) — introductory exposition (ABL rule, toy models). Neither addresses free choice or the selector question; Kent 2017 itself contains no discussion of free choice or retrocausation (verified by full-text search). |
| 2026-12-02 | claim1-tw-comparison.md Kent bullet | Jett, pass 6 | corrected | "Unexamined" status replaced with the pass-6 verdict and a pointer to kent-2017-selector-status.md; DOI normalized to canonical case (10.1103/PhysRevA.96.062121). |
| 2026-12-02 | OPEN-ITEMS item 2 | Jett, pass 6 | corrected | Pass-6 Kent verdict appended; item still open, now with no remaining named candidate separator. |

## Pass 7 — 2 December 2026, Claude (Opus 5.5)

Gravity-ideas pass on branch `claude/gravity-ideas-2026-12-02`: Calvin's I44–I71 run (literature + code). Full detail in `research/2026-12-gravity-ideas/REPORT.md`; how each source was checked is in its `literature/` notes. Local runs at Calvin's request (CLAUDE.md).

| Date | File / claim | Checked by | Result | Notes |
|---|---|---|---|---|
| 2026-12-02 | I44 time = process count (relational time) | Claude (Opus 5.5), pass 7 | verified | RESTATEMENT of Barbour / Rovelli / Page–Wootters (records + abstracts). Non-uniform-slowdown variant bounded by Lange et al. PRL 126, 011102 (2021), arXiv:2010.06620 (abstract/summary). |
| 2026-12-02 | I45 GPS +45 / −7 µs/day; local-density reading | Claude (Opus 5.5), pass 7 | verified / corrected | Computed: +45.72, −7.21, net +38.51 µs/day (`i45_clocks.py`). Ashby's printed decimals could-not-source (full text blocked). Local-energy-density reading killed by Bothwell et al. Nature 602, 420 (2022) (abstract; gradient value not read). |
| 2026-12-02 | I46 arrow of time | Claude (Opus 5.5), pass 7 | verified | KNOWN: past hypothesis (Albert 2000, catalog only); Carroll & Chen hep-th/0410270 (abstract). Penrose Weyl-curvature sources not tool-verified. |
| 2026-12-02 | I47 Margolus–Levitin 5.4e50 ops/s/kg; Lloyd 2000 attribution | Claude (Opus 5.5), pass 7 | verified | 5.426e50 recomputed; Lloyd Nature 406, 1047 (2000) read in full text (ar5iv): 1 kg laptop, black-hole computer, ops per light-crossing ~ bits. |
| 2026-12-02 | I47 peak r_s/R = 2/3, M = 4.5e26 kg, 1.4e77 ops/s, ratio ~10 | Claude (Opus 5.5), pass 7 | corrected | Peak and numbers confirmed; ratio is exactly pi^2. GR-consistent counting moves the peak to 0.671 (interior Schwarzschild) or removes it (Killing energy). Nearest prior art Hsu PLB 641, 99 (2006) (record). |
| 2026-12-02 | I47 'gravity from the speed limit' literature | Claude (Opus 5.5), pass 7 | still-open | Lloyd quant-ph/0501135, Jacobson 1995, Verlinde 2011/2017, Padmanabhan 2010, Ng 2008, Pikovski et al. 2015 checked at record/abstract level; no derivation of redshift from Margolus–Levitin found. |
| 2026-12-02 | I48 zero-energy universe | Claude (Opus 5.5), pass 7 | verified | Tryon 1973, Vilenkin 1982 (records). Faraoni & Cooperstock 2003 SUPPORTS E=0 (brief had it as a critique; corrected). Specific peer-reviewed critique: could-not-source. |
| 2026-12-02 | I49 kugelblitz (Alvarez-Dominguez et al. PRL 133, 041401 (2024)) | Claude (Opus 5.5), pass 7 | still-open | Full text: Schwinger effect prevents formation for radii 1e-29 to 1e8 m (no mass range). Page PRL 135, 261402 (2025) contests in idealized cases. Crude Schwinger-field estimate here gives ~1e9 m upper scale. |
| 2026-12-02 | I50 photon 'in just space' | Claude (Opus 5.5), pass 7 | verified | KILLED as stated; null geodesics. Twistors (Penrose 1967), causal sets (Bombelli et al. 1987) records. 'Photon point of view' paper: could-not-source. |
| 2026-12-02 | I52 classical gravity status (Oppenheim 2023; Janse et al. PRR 6, 033076 (2024)) | Claude (Opus 5.5), pass 7 | still-open | Records/abstracts. No BMV experiment performed. Decisive 2025-26 constraint on Oppenheim: could-not-source. |
| 2026-12-02 | I53 smallest gravity source | Claude (Opus 5.5), pass 7 | corrected | 90 mg (Westphal 2021) superseded by 7.6 mg Si wafers, An et al. Nat. Commun. 17, 11425 (2026) (journal page). |
| 2026-12-02 | I53 equivalence principle (MICROSCOPE) | Claude (Opus 5.5), pass 7 | verified | Touboul et al. PRL 129, 121102 (2022): eta = [-1.5 ± 2.3 ± 1.5]e-15 (arXiv abstract). |
| 2026-12-02 | I53 fact 6 'gravity only adds up' | Claude (Opus 5.5), pass 7 | corrected | Caveat: negative-pressure dark energy makes gravity repulsive at cosmic scales. |
| 2026-12-02 | I54 two 80 kg people touch in 2-3 h | Claude (Opus 5.5), pass 7 | corrected | 3.0 h as points; 2.4-2.8 h to contact for finite bodies (`i54_drift.py`, analytic vs numeric agree). |
| 2026-12-02 | I55 person 6e-26, Earth 7e-10, clocks 1e7 short | Claude (Opus 5.5), pass 7 | corrected | 6e-26 and 7e-10 confirmed; best clocks now ~1e-19 (Lu+, Nature 658, 60 (2026), journal page), so 1.7e6 short. No optical-clock lab-mass proposal found (could-not-source). |
| 2026-12-02 | I56 Planck/weak ~1e17 | Claude (Opus 5.5), pass 7 | verified | 1.5e17 vs W mass; 4.2e16 vs 1/sqrt(G_F). |
| 2026-12-02 | I57 heaviest superposition ~25 kDa (Fein 2019) | Claude (Opus 5.5), pass 7 | corrected | Superseded: >170 kDa Na clusters, Pedalino et al. Nature 649, 866 (2026), arXiv:2507.21211. Gap now 16.4 orders. Chart + straight-line guess (~2158-2174) labelled as a guess. |
| 2026-12-02 | I58 Diósi–Penrose status (Donadi et al. Nat. Phys. 17, 74 (2021)) | Claude (Opus 5.5), pass 7 | verified | Full text: R0 > 0.54e-10 m, Penrose prescription ruled out in white-noise form; XENONnT PRL 136, 120201 (2026) improves ~5x (numeric R0 from Curceanu et al. arXiv:2610.35608). Colored-noise / dissipative / criterion-only versions survive. |
| 2026-12-02 | I59 'cosmological constant 1e120' range | Claude (Opus 5.5), pass 7 | corrected | Planck cutoff 1e123 (1e120 reduced), TeV 1e59, EW 1e55 (Martin 2012 full text), QCD 1e43-1e45 (brief said 1e41-1e44). |
| 2026-12-02 | I59 Calvin's 'vacuum has no processes so doesn't gravitate' rule | Claude (Opus 5.5), pass 7 | verified | Written via Margolus–Levitin's E - E0; direct form killed (ground-state matter gravitates; MICROSCOPE); repaired form = unimodular gravity. |
| 2026-12-02 | I60 Verlinde emergent gravity | Claude (Opus 5.5), pass 7 | verified | Hees, Famaey & Bertone PRD 95, 064019 (2017) (brief had MNRAS 470, 1; corrected): perihelia off by 1e7. Ettori et al. is MNRAS Lett. 470, L29 (corrected). Chaichian et al. reply is PLB 702, 419 (corrected). |
| 2026-12-02 | I61 'player and stage' | Claude (Opus 5.5), pass 7 | verified | RESTATEMENT of background independence; Isham gr-qc/9210011, Kuchar IJMPD 20, 3 (2011 reprint; 1992 original could-not-source). |
| 2026-12-02 | I62 electron force ratio 1e42; Cold Atom Lab | Claude (Opus 5.5), pass 7 | verified | 4.166e42 computed; Aveline et al. Nature 582, 193 (2020); Williams et al. Nat. Commun. 15, 6414 (2024). Calogero PLA 228, 335 (1997): DOI suffix is 00107-2 (corrected). |
| 2026-12-02 | I63 fusion vs star | Claude (Opus 5.5), pass 7 | verified | Solar core from Yang & Tian 2024 (arXiv:2405.10472); NIF PRL 132, 065102 (2024); TFTR triple-product record 7.9e20 (Wurzel & Hsu). Solar triple product: could-not-source. |
| 2026-12-02 | I64 Penrose 10^(10^123); CMB 1e-5 | Claude (Opus 5.5), pass 7 | verified | S_BH = 7.4e122 k recomputed; COBE 30 µK rms (Smoot 1992) / 2.72548 K. Penrose book page: could-not-source. |
| 2026-12-02 | I65 Bell / no-signalling citations | Claude (Opus 5.5), pass 7 | corrected | GRW 1980 no-signalling DOI is 10.1007/BF02817189 (brief's DOI was another paper). |
| 2026-12-02 | I66 selector ↔ spacetime merge | Claude (Opus 5.5), pass 7 | verified | Only link is CM-2 = LO + shared randomness cannot entangle (LOCC theorem); toy receives nothing. |
| 2026-12-02 | I67 selector vs BMV definitions (21 papers, full text) | Claude (Opus 5.5), pass 7 | still-open | Table in REPORT.md. Same on LOCC core; weaker on mediation; sharper only in noise/records/feedback split. Kent & Pitalúa-García is arXiv:2109.02616 (brief had 2109.09813; corrected). Anastopoulos–Hu v2 withdrawn by arXiv; v1 used. Christodoulou et al. journal ref and 'Hanif, Das, Bose 2024': could-not-source. |
| 2026-12-02 | I67 DP self-decoherence vs BMV entangling phase | Claude (Opus 5.5), pass 7 | still-open | New calculation (`i67_bmv_dp.py`): 0.012 s vs 8 s at 1e-14 kg; DP survives a positive BMV result only if R_eff > ~0.2 mm. One search found no published side-by-side; uniform-sphere simplification. |
| 2026-12-02 | I68 fully quantum links | Claude (Opus 5.5), pass 7 | still-open | No J <- f(MI) model with quantum links found; not built (nonlinearity argument; Gisin 1990, Polchinski 1991). |
| 2026-12-02 | I69 magic numbers | Claude (Opus 5.5), pass 7 | verified | No power relations among 1e17, 4.2e42, 1e120; random baseline 31%. 4.2e42 = alpha (M_P/m_e)^2 identity. Weyl 1919 1e40 remark and Zel'dovich 1967: could-not-source. |
| 2026-12-02 | I70 3 October 1999 | Claude (Opus 5.5), pass 7 | could-not-source | No physics event found that day; 1999 Nobel announced 12 Oct 1999. |

## Pass 11 — 3 December 2026, Claude (session with Calvin)

Numbered 11 to avoid clashing with PR #8 (Jett, passes 8–10), which was open
when this was written.

Hunt for an open item that is not already published: literature check
first, then the math. Two new results are numerically checked with
controls; one side check is a restatement of known work.

| Date | File / claim | Checked by | Result | Notes |
|---|---|---|---|---|
| 2026-12-03 | OPEN-ITEMS item 2: reverse inclusion, discrete case (new file `selector-problem/copy-and-freeze.md`) | Claude, pass 11 | still-open (narrowed) | Copy-and-freeze: every finite conditioned dilation is a Bell-type beable model with frozen record registers. Checks: Bell vs quantum read-out agree to integration error (8.7e-5, 4.4e-5, 2.2e-5 at dt 4e-4, 2e-4, 1e-4); TW Eq. (2) state agrees to 4e-14. Control (register re-touched) fires at 0.03–0.10 over 7 models; copy-and-freeze restores agreement below 1e-4. A first test design used an uninformative write (Z⊗Y), so its control could not fire; it was found and replaced. No published statement found (3 searches); ingredients are Bell 1984, Vink 1993 (PRA 48, 1808) and Gambetta–Wiseman 2003/quant-ph/0306145. Not claimed novel. Item 2 now reduces to item 1 (continuum). Independently corroborates PR #8 (Jett, claim1-tw-subquestion-a.md), and removes that PR's pointer-stability assumption: without copying, a re-touched ancilla breaks Bell's record statistics (control C1). |
| 2026-12-03 | Foliation / order-of-parts result: prior-art risk | Claude, pass 11 | verified (as known) | Page–Wootters check (`page_wootters_clocks_check.py`): the order of local selection ticks is unobservable (6e-16 over 200 trials). This is standard local-operation commutation, shown in a timeless setting by Giovannetti–Lloyd–Maccone, PRD 92, 045033 (2015). Prior-art note added to OPEN-ITEMS item 8. With local clocks only, an optimizer reaches CHSH 2.828427 (Tsirelson); the E∧ witness needs a shared tick (Schmidt rank 2, CHSH 4). That is a reformulation, not a derivation. |
| 2026-12-03 | Spacetime toy LITERATURE_OPEN Q2: stability map (e26) | Claude, pass 11 | verified | Ring: weak symmetric fixed point (J=0.69) has 9 growing modes (dimerization); strong one (J=1.16) has 0, and the loop reaches it from 3 starts. 4×4 torus: one symmetric fixed point from 2 starts, nearly all-to-all (0.57 neighbor, 0.30 farthest), 27 growing modes, led by direction anisotropy. 3×4 torus: lopsided before any kick, 11 growing modes. One setting (h=0.5, τ=1, k=4); symmetric starts only. Generic rich-get-richer mechanism, so it is new only because the loop is unpublished. |
| 2026-12-03 | Open PRs #8, #9 | Claude, pass 11 | still-open | Not reviewed or merged in this pass (PR #7 was merged by Calvin while this pass ran). #8 also appends to TRACKER and OPEN-ITEMS, so it will need a small conflict fix. |

## How to add rows

One row per check. Date it, name the file and the claim, name the checker,
give the result, and say what happened — including the dead ends. A
"could-not-source" row is a result, not a failure; it is what stops the next
pass from inventing the same citation.

## 3 December 2026 — Codex continuum pass

| Date | File / claim | Checked by | Result | Notes |
|---|---|---|---|---|
| 2026-12-03 | [Passive records in a classical diffusion](research/2026-12-readable-diffusion/README.md) | Codex | verified | Analytic check of local Brownian path laws, passive reads, and endpoint CHSH 4 in the degenerate case. Independent noise gives CHSH 0. The Gaussian angle calculation also gives strictly positive definite cases above the quantum bound. Ketterer et al. verified against the APS abstract for Gaussian no-signalling prior art. Quantum selector extension and exact priority remain open. |
| 2026-12-03 | [Shared-state local realizability of readable Brownian records](research/2026-12-readable-diffusion/README.md#3-the-locality-assumption-and-its-exact-threshold) | Codex | verified | Raw-increment moment positivity gives the necessary bound r ≤ 1/√2. Shared Brownian streams attain it for full fixed-setting paths and settings adapted on a deterministic grid. Sign binning is strictly weaker as a diagnostic. General quantum instrument consistency across refinements remains open. |
| 2026-12-03 | [Time-grid consistency and adapted readers](research/2026-12-readable-diffusion/time-grid-consistency.md) | Codex | verified | Applied the POVM extension theorem to normalized Choi measures for finite-dimensional terminal instruments. A delayed free control gives continuous and CP-compatible terminal records whose proposed early reader violates temporal causality. Verified the intervention identity rule in Milz et al., Eq. (7). Local adapted quantum dilation remains open. |
| 2026-12-03 | [An adapted quantum reader](research/2026-12-readable-diffusion/adapted-quantum-reader.md) | Codex | verified | Exact CP subdivision for diffusive qubit monitoring and passive output copying with finite local control schedules. Finite-time latent eigenvalue is not exactly readable. Shared entanglement yields an endpoint Bell violation even with zero cross quadratic variation. The application to endogenous records and arbitrarily accumulating controls remains open. |
| 2026-12-03 | [Exact selection records](research/2026-12-readable-diffusion/exact-selection-record.md) | Codex | verified | Marked projective jumps at rate λ and phase flips at λ/2 give identical finite system-only intervention statistics via equal CPTP propagators, while the marked process supplies an exact passive event reader. The deadline and timing-only controls delimit the accessibility claim. |
| 2026-12-03 | [Completeness with missed selection events](research/2026-12-readable-diffusion/exact-selection-record.md#4-missed-events-can-be-invisible-even-to-a-joint-qubit-and-record-experiment) | Codex | verified | Thinned marked jumps and visible marked jumps plus hidden phase flips have the same joint qubit-and-visible-record instrument under finite adaptive grid controls. A record-only decoder of exact latent timestamps succeeds optimally with probability exp(−(1−η)λT). Exact visibility of the underlying selections is an additional assumption. |
| 2026-12-03 | [Detector calibration](research/2026-12-readable-diffusion/detector-calibration.md) | Codex | verified | Full-column-rank calibrated responses recover the declared CP jump-rate maps. With a Markovian positive Lindblad residual, 2d−1 exact pure-state leakage tests suffice to exclude additional state-disturbing jumps. Blind identity events remain unidentifiable. This is an analytic model result, not a completed hardware calibration. |
| 2026-12-03 | [Finite-precision bound after calibration](research/2026-12-readable-diffusion/detector-calibration.md#3-a-finite-precision-bound-on-hidden-dissipative-dynamics) | Codex | verified | Used the average fidelity-loss identity to upper-bound residual dissipative diamond norm by 2(d+1) times average leakage under the positive Markov residual hypothesis. Short-step bias and a rank-one jump control delimit the bound. Effective Hamiltonian shifts and silent jump counts are outside its scope. |
| 2026-12-03 | [Hidden-event counts above a trace-distance threshold](research/2026-12-readable-diffusion/detector-calibration.md#4-counting-hidden-events-above-a-stated-effect-threshold) | Codex | verified | An average leakage upper bound U implies conditional significant-jump rate at most (d+1)U/ε², with corresponding expected count and first-event bounds. Opposite phase rotations at rate γ/sin²θ realize the same residual generator at arbitrarily high rates of nonidentity weak jumps. |
| 2026-12-03 | [Spacelike ordering of marked records](research/2026-12-readable-diffusion/spacelike-record-order.md) | Codex | verified | Outcome-map swap criterion checked against Fewster–Verch Theorem 3.5. Commuting local maps and proper-time Poisson clocks realize continuous timestamp records with passive reads in noninteracting laboratories. Commuting averaged X/Z dephasings show the weaker test can miss order dependence of a joint record. Interacting field dynamics and endogenous collapse readers remain open. |
| 2026-12-03 | [Accumulated record-order errors](research/2026-12-readable-diffusion/spacelike-record-order.md#4-approximate-commutation-has-to-survive-accumulation) | Codex | verified | Retained-record diamond errors sum over reversed incomparable pairs. In a tagged rare-click X/Z control, O(h²) pair costs do not suffice across n² reversals, with a positive limiting record probability gap (λT)² exp(−2λT)/4. Limit existence and physical field localization remain separate hypotheses. |
