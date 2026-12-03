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

## Pass 7 — 2 December 2026, Jett (Muse Spark)

Reality-check pass: OPEN-ITEMS item 2 sub-question (b) — linearity of the
record in the hidden variables — settled in the repo's discrete scope,
shown to be a genuine obstruction in the continuum.

| Date | File / claim | Checked by | Result | Notes |
|---|---|---|---|---|
| 2026-12-02 | OPEN-ITEMS item 2 sub-question (b) — linearity, discrete case (new file claim1-tw-linearity.md) | Jett, pass 7 | verified | One-hot lemma proved in-file: every record g on a finite outcome set {1,…,d} is the linear functional ⟨g, e_k⟩ of the one-hot hidden variable; jump dynamics with rates from quantum transition probabilities is the Bell [53] / Gambetta–Askerud–Wiseman [55] form TW §6.5 itself invokes. (b) drops out of the repo's proved finite-dimensional discrete-event scope. Citations verified against TW 2021's published bibliography (v3): Bell CERN TH.4035/84 (1984), reprinted in Bell/Gottfried/Veltman eds., World Scientific 2001; Sudbery, J. Phys. A 20, 1743 (1987), DOI 10.1088/0305-4470/20/7/020; Gambetta–Askerud–Wiseman, PRA 69, 052104 (2004), DOI 10.1103/PhysRevA.69.052104. TW DOI verified: 10.22331/q-2021-11-29-594 (arXiv related-DOI + HAL). |
| 2026-12-02 | OPEN-ITEMS item 2 sub-question (b) — linearity, continuous case (claim1-tw-linearity.md §2) | Jett, pass 7 | verified | Explicit obstruction: record r = x² on one bath oscillator; ṙ = 2x·v(x,t) differs at the two preimages. Verified symbolically (sympy): ψ(x,t) = e^{−x²/2}(1 + x e^{−it}), v(x,t) = −sin t/(x² + 2x cos t + 1); at t = π/4, r = 1: ṙ = −0.4142 at x = +1 vs +2.4142 at x = −1. No closed velocity guidance law for r. Second obstruction: non-invertible records give mixed conditional states; TW's record is an invertible linear functional (Fourier-type transform, TW §2), giving pure conditional states. Coordinate-enlargement reply examined and rejected for the continuous case (no physical configuration space with a current-derived velocity field); formalization gap flagged, not hidden. (b) lives in item 1's territory. |
| 2026-12-02 | OPEN-ITEMS item 2 | Jett, pass 7 | corrected | Pass-7 (b) verdict appended; item still open, now one sub-question narrower — (a) alone in the discrete scope, (b) in the continuum. |
| 2026-12-02 | claim1-tw-comparison.md (b) bullet + verdict | Jett, pass 7 | corrected | (b) bullet replaced with the pass-7 split and a pointer to claim1-tw-linearity.md; verdict paragraph updated (Kent settled pass 6, (b) split pass 7). |
| 2026-12-02 | I40 h=0 dilution check (CALVIN_IDEAS I40; code/check_dilution_h0.py + results/check_dilution_h0.txt) | Claude Code (commit a4aef600, merged into sourcing/pass-1 via 3624d3cf); verified by Jett, pass 7 | verified | Script + results read in full. Closed form matches full state-vector simulation exactly on triangle-free graphs at J = 0.7, 1.16, 2.0 (ring 0.2851, 4×4 torus 0.0549 at J = 1.16; diffs ±0.0000); misses ~6% on the 3×4 torus (0.0549 vs 0.0585 at J = 1.16, +6.6%; 0.0455 vs 0.0484 at J = 2.0, +6.4%) — explained by the formula's no-shared-neighbor assumption; the 3×4 torus has triangles. I40's open step closed for the h = 0 closed form on triangle-free graphs; the remaining question (how h deforms the scaling) stays open. Caveat: heartbeat read the script and results but did not execute the script — verification is of the script logic and the numbers' internal consistency, not of the run itself. |

## Pass 8 — 2 December 2026, Jett (Muse Spark)

Statement pass: OPEN-ITEMS item 6 (interactive completeness) — the
conjecture is stated for the first time, the naive form is refuted with
an exact counterexample, and the sharpened TONS form is reduced to a
proof sketch.

| Date | File / claim | Checked by | Result | Notes |
|---|---|---|---|---|
| 2026-12-02 | OPEN-ITEMS item 6 — interactive completeness, statement (new file interactive-completeness-statement.md) | Jett, pass 8 | verified | Reconstructed from the framework (CM-1 + A0 strategy trees + comb language); flagged as a reconstruction — the repo never stated it, and the file says to replace it, not patch it, if the original intent differed. Definitions: ABNS and TONS as in Ramanathan–Liu–Wu 2025, Def. 1, Eqs. (1)–(2) (arXiv:2506.17020, read in full text); SNS (sequential no-signaling, conditional on realized history) defined here; classical-mediation realization defined as a total event order with rules depending only on own setting, own past, and delivered classical records. Adjacent literature verified: Gallego et al., New J. Phys. 16, 033037 (2014), DOI 10.1088/1367-2630/16/3/033037, arXiv:1308.0477; Spee, J. Phys. A 54, 455303 (2021), DOI 10.1088/1751-8121/ac2aea; Purves & Short, arXiv:1809.06620 (2018) — two-party NBTS implies classically causal, three-party explicit counterexample. |
| 2026-12-02 | Conjecture IC (naive form: every ABNS behavior has a classical-mediation realization) | Jett, pass 8 | corrected | REFUTED. Counterexample, verified exactly (Fractions): two rounds, a_1,b_1 independent uniform; a_2 = b_1 ⊕ y_2, b_2 = a_1 ⊕ x_2. ABNS holds (both marginals uniform 1/4), arrow-of-time holds, TONS violated (P(a_1,a_2,b_1|x,y) support flips with y_2). No-order proof: A_2 must follow B_2 (rule would need y_2) and B_2 must follow A_2 (rule would need x_2) — a cycle; settings are free inputs at event time (A0), so the mediator cannot know them early. Conditionals P(a_2=0|a_1=0,b_1=0,y_2=0)=1 vs 0 at y_2=1 (and symmetric for b_2) are the block. |
| 2026-12-02 | Sharpened claim (every TONS behavior has a classical-mediation realization) | Jett, pass 8 | still-open | Proof sketch only: TONS ⇒ SNS by marginalizing Ramanathan et al. Eq. (2) (condition 1 gives independence from future y, condition 2 from future x), then round-by-round CM-1 (S1–S3 per step) in order A_1,B_1,A_2,B_2,…. Not a proof yet: zero-support forcing per round and the TONS ⇒ SNS lemma remain to be written out. Multipartite version open — Purves–Short obstruction warns against assuming the bipartite argument generalizes. |
| 2026-12-02 | OPEN-ITEMS item 6 | Jett, pass 8 | corrected | Pass-8 verdict appended; item no longer "unstated" — now a refuted naive form, a TONS theorem sketch, and a multipartite open question. |

## Pass 9 — 2 December 2026, Jett (Muse Spark)

Theorem pass: the TONS realization proof written out in full (new file
`selector-problem/tons-realization-lemma.md`); multipartite version
proved under rectangular TONS and refuted under the direct RLW
generalization. PR #5 is merged (2026-12-03T00:59:27Z, by
Calvin-Corbett) — the branch `sourcing/pass-1` now carries pass 8 plus
this pass beyond master. A new PR for the stack was attempted three
times and each attempt failed with a service restart before completing;
no PR was created (verified: the only open PR is #7, a different
branch). The stack is pushed and verified; the PR still needs opening.

| Date | File / claim | Checked by | Result | Notes |
|---|---|---|---|---|
| 2026-12-02 | TONS ⇒ SNS lemma (tons-realization-lemma.md §2, Lemma 1) | Jett, pass 9 | verified | M^A_t, M^0_t, M^B_t marginals; independence from future settings pinned to Ramanathan–Liu–Wu 2025, Def. 1, Eq. (2) — cond 1 first bullet (HTML v1 lines 119–121), cond 2 second bullet (lines 124–126), re-read in full text this pass. Eve's conditioning dropped (Eve-free marginal; each e-slice is itself TONS, so the construction applies slice-wise). |
| 2026-12-02 | Zero-support forcing (tons-realization-lemma.md §3, Lemma 2) | Jett, pass 9 | verified | Σ_{a_t} M^A_t = M^0_t, Σ_{b_t} M^B_t = M^A_t by marginalization, so a zero denominator forces every continuation cell to zero; the uniform convention is never exercised. Closes statement-file §4 step (a). |
| 2026-12-02 | TONS realization theorem (tons-realization-lemma.md §4) | Jett, pass 9 | verified | Round order A_1,B_1,…,A_n,B_n; induction on events, chain rule telescopes (M^0_{t+1} = M^B_t, M^0_1 = 1). Machine-checked exactly (Fractions, own calculation, not repo code): 2-round PR-box + deterministic round 2 — TONS conds 1–2, M^0_2/M^A_2 independence, chain rule == P on all 256 cells, zero-support forcing, rules delta-deterministic. Adaptive-settings case is a remark (same construction at realized settings), not a separate lemma. |
| 2026-12-02 | Bourdoncle–Pironio–Acín 2018 (TONS/ABNS terminology origin) | Jett, pass 9 | verified | B. Bourdoncle, S. Pironio & A. Acín, Phys. Rev. A 98, 042130 (2018), DOI 10.1103/PhysRevA.98.042130, arXiv:1807.04674 — INSPIRE record + arXiv abstract page. Ramanathan et al.'s ref. [1]. |
| 2026-12-02 | Multipartite rectangular TONS theorem (tons-realization-lemma.md §5.2) | Jett, pass 9 | verified | Round-robin order works for any number of parties under rectangular TONS. Machine-checked exactly (Fractions): 3-party GHZ-parity round 1 + deterministic round 2 — rectangular TONS holds, chain rule == P on all 4096 cells, round-2 rules independent of not-yet-chosen settings, zero-support forcing. |
| 2026-12-02 | Purves–Short 2018, multipartite (D)-TONS refutation (tons-realization-lemma.md §5.3) | Jett, pass 9 | verified | Read in full text (HTML v1). Behavior Eq. (15)/Table 1 reduces to closed form a uniform, b = a⊕y⊕z, c = a⊕x⊕y — verified against Table 1 on all 64 cells. Satisfies (D) at n = 1 (NBTS Eqs. (3)–(5), marginals uniform 1/2) and violates rectangular TONS (P(a,b\|x,y,z) depends on z). No-order proof: all 6 orders blocked (2nd event's conditional flips with 3rd setting, verified exactly); mixture argument via q_0+q_1=1 (z-blind rule uniform 1/2, verified). Proved against the repo's wider realization class (first event's rule may depend on its own setting), strictly stronger than Purves–Short's own classical-polytope argument. No canonical multipartite TONS found in the literature — (R)/(D) are defined here, labeled, not attributed. |
| 2026-12-02 | Guryanova et al. 2017 (two-party NBTS ⇒ classical) | Jett, pass 9 | verified | Y. Guryanova, R. Silva, A. J. Short, P. Skrzypczyk, N. Brunner & S. Popescu, "Exploring the limits of no backward in time signalling", arXiv:1708.00669 (2017; v6 2019) — arXiv abstract page. No journal version found; cited as arXiv only. |
| 2026-12-02 | OPEN-ITEMS item 6 | Jett, pass 9 | corrected | Pass-9 verdict appended: bipartite case closed (theorem proved); multipartite splits — (R) proved, (D) refuted; remaining question is terminological. Statement file §4 status (sketch → proved), §5 multipartite bullet, §6 steps 1–2 updated. |
| 2026-12-02 | Pass-8 hidden_files copies vs branch | Jett, pass 9 | corrected | hidden_files/pass8/OPEN-ITEMS.md and TRACKER.md are the pre-pass-8 bases, not the pushed versions (branch is +1648/+2801 chars: the pass-8 appendices). Pass-9 edits were based on fresh branch reads, not those copies. The pass-8 run log's "byte-identical to staged copies" claim does not hold for those two files; the branch is authoritative. |

## Pass 10 — 3 December 2026, Jett (Muse Spark)

Reverse-inclusion pass: OPEN-ITEMS item 2 sub-question (a) — whether
every discrete conditioned dilation admits transition rates from quantum
transition probabilities — settled in the repo's proved scope (new file
`selector-problem/claim1-tw-subquestion-a.md`). With pass 7's closure
of (b) in the same scope, the reverse inclusion holds in the
finite-dimensional, discrete-event scope: Claim 1 is an iff there.
Branch head before this pass verified at 7c36d8af (Pass 9). The PR for
the stack (passes 8–10) is opened after this push; its number is in the
pass-10 run log.

| Date | File / claim | Checked by | Result | Notes |
|---|---|---|---|---|
| 2026-12-03 | Pass-9 tracker intro ("a new PR is opened for the stack") | Jett, pass 10 | corrected | The PR was never opened — create_pull_request failed 3x in pass 9 with service restarts; verified this pass (only open PR is #7, a different branch). Intro replaced with the accurate wording (attempted 3x, failed, no PR created). The correction staged in pass 9 (push_args2.json) is folded into this pass's push. |
| 2026-12-03 | OPEN-ITEMS item 2 sub-question (a) — Bell jump rates (new file claim1-tw-subquestion-a.md) | Jett, pass 10 | verified | Construction: beable = system configuration + ancilla pointer values in their measurement bases; Bell jump rates from the joint Hamiltonian; record = pointer beable at event times; conditional state = conditional wavefunction. Record statistics match by equivariance + pointer correlation; conditional state equals the Lüders state for non-degenerate measurements, refines it for degenerate ones (same refinement as inside TW's own construction). Stochastic jump rates are inside the TW class exactly as TW §6.5 frame the discrete case. Adaptive strategies handled conditionally on the realized past (same move as the TONS adaptive remark). Caveats recorded: rates diverge where the source configuration's probability vanishes (jump occurs a.s. before the singularity); the generating Hamiltonian is not unique (existence is what (a) asks). |
| 2026-12-03 | Bell jump rates + equivariance, machine checks A1/A2 (single qubit, σ_x / σ_y) | Jett, pass 10 | verified | Sympy, symbolic: T₀→₁ = ω·tan(ωt/2), T₁→₀ = 0; master equations hold identically with P₀ = cos²(ωt/2); numeric spot check at ω=2, t=0.7. Own calculation, not repo code. |
| 2026-12-03 | Bell jump rates + equivariance, machine check B (CNOT interaction) | Jett, pass 10 | verified | Sympy, symbolic in the branch amplitude a: H = (π/4τ)(I−Z_S)(I−X_A) generates the CNOT over τ (Schrödinger verified component-wise); T₁₀→₁₁ = (π/τ)·tan(πt/2τ), all other rates zero, independent of a; master equations hold identically; at t=τ, ψ₁₀ = 0 exactly (pointer correlation) and ψ₁₁ = a — the CNOT output. |
| 2026-12-03 | Two-event sequential example, machine check C | Jett, pass 10 | verified | Exact Fractions: Born joint distribution (9/50, 16/50, 16/50, 9/50) equals the beable-process joint distribution cell for cell — P(k₁) from equivariance, conditional wavefunction from pointer correlation, rotation statistics from equivariance, event-2 statistics from check B. |
| 2026-12-03 | Sabotage control, machine check D | Jett, pass 10 | verified | Halving the Bell rate leaves a nonzero master-equation residual −(ω/4)·sin(ωt): the check can fail, and does. |
| 2026-12-03 | Bell 1984 journal version | Jett, pass 10 | verified | "Beables for quantum field theory", CERN-TH.4035/84 (1984); published *Phys. Rep.* 137, 49–54 (1986) (IOP record). Pass 7 verified the preprint against TW's bibliography; the journal version is confirmed this pass. |
| 2026-12-03 | Dürr–Goldstein–Tumulka–Zanghì 2005, Bell-type QFTs (jump-rate construction) | Jett, pass 10 | verified | "Bell-Type Quantum Field Theories", *J. Phys. A: Math. Gen.* 38, R1–R43 (2005), DOI 10.1088/0305-4470/38/4/R01, arXiv:quant-ph/0407116 (IOP + arXiv). §2.7 minimal jump rates. |
| 2026-12-03 | Dürr–Goldstein–Tumulka–Zanghì 2005, stochastic jumps (jump-rate theory) | Jett, pass 10 | verified | "Quantum Hamiltonians and Stochastic Jumps", *Commun. Math. Phys.* 254, 129–166 (2005), arXiv:quant-ph/0303056 (Tumulka bibliography + arXiv record). |
| 2026-12-03 | Dürr–Goldstein–Tumulka–Zanghì 2004, Bohmian mechanics and QFT | Jett, pass 10 | verified | *Phys. Rev. Lett.* 93, 090402 (2004), arXiv:quant-ph/0303156 (arXiv page + Cambridge reference list). \|Ψ\|²-distributed Markov process. |
| 2026-12-03 | Dürr–Goldstein–Zanghì 1992, conditional (effective) wavefunction | Jett, pass 10 | verified | "Quantum equilibrium and the origin of absolute uncertainty", *J. Stat. Phys.* 67, 843–907 (1992), arXiv:quant-ph/0308039 (Springer page + arXiv full text; abstract names the effective wavefunction of a subsystem as the crucial ingredient). |
| 2026-12-03 | Dürr–Goldstein–Zanghì 2004, operators as observables (measurement argument) | Jett, pass 10 | verified | "Quantum equilibrium and the role of operators as observables in quantum theory", *J. Stat. Phys.* 116, 959–1055 (2004) (Cambridge reference list). Born statistics from the beable analysis. |
| 2026-12-03 | OPEN-ITEMS item 2 | Jett, pass 10 | corrected | Pass-10 verdict appended: (a) settled in the repo's scope; reverse inclusion holds in the discrete scope; Claim 1 is an iff there. Remaining: the continuum analog of (a) + (b) in the continuum, both in item 1's territory. |
| 2026-12-03 | claim1-tw-comparison.md (a) bullet + verdict | Jett, pass 10 | corrected | (a) bullet replaced with the pass-10 closure and a pointer to claim1-tw-subquestion-a.md; verdict rewritten (item 2 closed in the discrete scope, open only in the continuum); header updated. "Do not tighten the v3 wording" replaced with the scope-qualified version. |
| 2026-12-03 | selector-statement-v3.md §1, §4, §6 | Jett, pass 10 | corrected | §1 "What is not proved" now records the discrete-scope closure with the continuum caveat; §4 named gap updated (discrete done, continuum open); §6 question 3 answered yes in the discrete scope, open in the continuum. |
| 2026-12-03 | Selector README idea range (I29–I41) | Jett, pass 10 | corrected | Stale after the I42–I43 additions (Claude Code 5953553594a0, on this branch); corrected to I29–I43. Gravity ideas I44–I71 live on PR #7's branch (claude/gravity-ideas-2026-12-02), not on this branch; that branch already updates the indexes to I71. |

## Pass 11 — 3 December 2026, Jett (Muse Spark)

Item-9 audit, part 1: C4 and E4 promoted from single-point Monte Carlo
to exact validation over the full parameter range (new files
`selector-problem/item9-c4-e4-audit.md` and
`selector-problem/item9_c4_e4_exact.py`; `verify_all_exact.py` updated).
Branch head before this pass verified at 779b5daa (Pass 10). Master has
moved since pass 10 (PR #7 and PR #10 merged; head c7cc2251); this
branch's PR #8 conflict surface grows accordingly — merge/rebase
decision stays Calvin's at review time. Cross-check recorded below:
PR #12's withdrawal of copy-and-freeze's converse does not touch
pass 10's sub-question (a) result.

| Date | File / claim | Checked by | Result | Notes |
|---|---|---|---|---|
| 2026-12-03 | Closed form for the AD-1/AD-1' joint distribution (item9-c4-e4-audit.md) | Jett, pass 11 | verified | P(k1,k2,k3) = Pz(k1)·Pt(k2\|k1)·P3(k3\|k1,k2), P3 = 1/2 + (-1)^(k2+k3)(1-2q)·sin(theta_k1)/2. Derived by hand in the audit note (E1 output diagonal in Z; M2 overlaps; E2 mixes basis vector with its Z-flip). Proved symbolically against the direct Kraus/Luders path, which never diagonalizes anything — check A in item9_c4_e4_exact.py. |
| 2026-12-03 | Exact branch enumerator vs closed form, deterministic case (item9_c4_e4_exact.py check B) | Jett, pass 11 | verified | Own exact reimplementation of the spectral-jump enumerator (sympy eigendecomposition, all branches kept) equals the closed form on 135 exact grid points x 8 histories, all differences exactly 0. Grid spans alpha, q in {0,1/4,1/2,3/4,1}, theta0/theta1 in {0,pi/4,pi/2}, including degenerate endpoints q=0,1 (pure channel output, one zero eigenvalue) and theta=0. |
| 2026-12-03 | Exact branch enumerator vs closed form, randomized case (item9_c4_e4_exact.py check C) | Jett, pass 11 | verified | Coin table g and mu; enumerator == closed form on 45 exact grid points x 8 histories, all differences exactly 0. |
| 2026-12-03 | Sabotage S1: drop the smaller E2 eig-branch (item9_c4_e4_exact.py check D1) | Jett, pass 11 | verified | Exact TVD vs closed form nonzero for every q in (0,1); exactly 0 at q=0,1 where there is no small branch to drop. Support is the whole open interval. |
| 2026-12-03 | Sabotage S2: E2 uses q/2 (item9_c4_e4_exact.py check D2) | Jett, pass 11 | verified | Exact TVD nonzero for every q in (0,1]; exactly 0 only at q=0, where E2 is the identity either way. |
| 2026-12-03 | Sabotage S3: E2 uses 1-q — the shipped check's blind spot (item9_c4_e4_exact.py checks D3-D5) | Jett, pass 11 | verified | Exact TVD is EXACTLY 0 at the repo's sampled point q=1/2 (E_q = E_{1-q} there), so the shipped C4/E4 MC check could never see this sabotage; TVD nonzero everywhere else in [0,1], equal to \|2q-1\|·sum_k1 Pz(k1)\|sin theta_k1\| in closed form (verified exactly at q=1/4). At q=1/2 the k3 conditional is 1/2 identically, so the shipped TVD is insensitive to the whole E2 dephasing strength there. |
| 2026-12-03 | OPEN-ITEMS item 9 | Jett, pass 11 | corrected | C4/E4 verdict appended: promoted to exact; M2, V1, V2, O2 and the float-regression originals still open. Naming clarified: item 9's "V2" is correlated_control.py's V2 (pr_event_witness.py's V2 is already exact). |
| 2026-12-03 | verify_all_exact.py (runner) | Jett, pass 11 | corrected | item9_c4_e4_exact.py added to EXACT ("PROVED (symbolic) + EXACT (rational)"); adaptive_reduction.py / randomized_adaptive.py STILL_FLOAT rows annotated (C4/E4 now exact-validated; the MC lines remain regression); footer updated to exclude C4/E4 from the MC-only set. |
| 2026-12-03 | PR #10 / PR #12 cross-check (copy-and-freeze vs pass 10) | Jett, pass 11 | verified | PR #10 (merged 2026-12-03, Claude Code) closed the discrete reverse inclusion by a second route (copy-and-freeze); PR #12 (open) fixes its E-wedge check (Choi-matrix comparison; the old circuit differed by 0.5 while matching the Z-basis table) and withdraws its converse ("exactly the frozen Bell-type models" — freezing sufficient, not necessary). Pass 10's sub-question (a) file makes no frozen-models converse claim (grep: no "frozen"/"necessary" claim; the iff is via Bell jump rates), so the withdrawal does not touch it. The two routes are independent closures of the same discrete-scope result. |
| 2026-12-03 | PR #8 conflict surface (master drift) | Jett, pass 11 | still open | Master moved 56c0df92 -> 86cc234b (PR #7) -> c7cc2251 (PR #10) since this branch's base. PR #8 (passes 8-10) was dirty on TRACKER.md; PR #10 also touched OPEN-ITEMS items 2/8, TRACKER.md and README index lines, so the conflict surface is wider now. Resolution needs a merge of master into sourcing/pass-1 at review time; not attempted here — merges wait for Calvin's review, and the MCP push path cannot create a merge commit. |
| 2026-12-03 | PR #9 (mediator axioms) and PR #11 (draft, diffusion) | Jett, pass 11 | noticed, not acted on | Claude Code work on other threads: PR #9 (mediator axioms, following I67; refutes R1+R2 separability claim, cites GGS 2022 Thm 1) touches item 7's territory; PR #11 (draft) adds a classical diffusion example for item 1. Neither touched here; this pass's item-9 work is independent of both. |

## How to add rows

One row per check. Date it, name the file and the claim, name the checker,
give the result, and say what happened — including the dead ends. A
"could-not-source" row is a result, not a failure; it is what stops the next
pass from inventing the same citation.

