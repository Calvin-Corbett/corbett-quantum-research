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

## Pass 7 (Claude track; number also used by Jett above) — 2 December 2026, Claude (Opus 5.5)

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
| 2026-12-03 | selector-problem/mediator-axioms.md: mediator G + "interact only through G" (M) inside the selector axioms | Claude (Opus 5.5), mediator pass | corrected | Statement as posed (R1+R2 on G + M ⇒ separable) REFUTED by a block-record witness (M5). Corrected form (complete records after every step + product start) PROVED but is prior art: GGS 2022 Thm 1 quantum case; Krisnanda et al. PRL 119, 120402 (2017), arXiv:1607.01140 (verified, full text, discord bound). Exact checks `mediator_axioms_exact.py`, 10/10 pass, each premise has a firing control. |
| 2026-12-03 | Pal, Batra, Krisnanda, Paterek & Mahesh, Quantum 5, 478 (2021) | Claude (Opus 5.5), mediator pass | verified | arXiv:1909.11030; classical mediator localises pre-existing correlation, gain ≤ I_{AB:M}(0) (Eq. 3). Used as the source for control M6 (product-start premise). |
| 2026-12-03 | R2 vs GGS classicality | Claude (Opus 5.5), mediator pass | verified | In finite-dim quantum theory R1+R2 ⇔ block-diagonal (reducible) G; + complete records ⇔ commutative/simplex G = GGS 2022 Def. 1 quantum case. R2 strictly weaker. Heinosaari & Wolf, J. Math. Phys. 51, 092201 (2010) cited for nondisturbance (record verified via OpenAlex, not full text). |
| 2026-12-03 | Ganardi et al., "Quantitative Nonclassicality of Mediated Interactions", PRX Quantum 5, 010318 (2024) | Claude (Opus 5.5), mediator pass | still-open | Found as relevant prior art (OpenAlex record); full text blocked (APS 403), arXiv id not found. Not used in the note. Whether GGS 2022 cites Krisnanda 2017: unchecked (reference list not reached). |
| 2026-12-03 | Trillo–Navascués DP step placed in the mediator circuit language (mediator-axioms.md §4a) | Claude (Opus 5.5), mediator pass | still-open | TN arXiv:2411.02287v2 Eqs. 10–11 read verbatim; TN attribute GIE to correlated instruments + outcome-dependent back-reaction and call Ŵ_G local (verified quotes). Monitoring Kraus entangling iff cross-kernel ≠ 0 (N1, symbolic); discrete probe model N2–N5 reproduces audit pattern. Placement: violates I/M-C (detectors in G) or M (detectors fictitious). TN appendices not read; discrete model is a SKETCH, not a derivation of TN's master equation. |
| 2026-12-03 | Continuous-time joint vs local record feedback (mediator-axioms.md §4b) | Claude (Opus 5.5), mediator pass | verified | W1–W5 exact: joint record + WM feedback entangles (t⁴ coeff −8g²k(g⁴+4g²k+k²); closed form at g²=k); local records + cross feedback never entangles (closed form at g²=k; general case by Trotter + KTM NJP 16, 065020 (2014)). Sources checked as records via OpenAlex: Wiseman & Milburn PRL 70, 548 (1993); Thomsen, Mancini & Wiseman PRA 65, 061801 (2002); KTM 2014 (abstract: 'cannot create entanglement'). DP–spin-squeezing link: one search, not found; not claimed. |
| 2026-12-03 | TN appendices / derivation of DP Eq. 11 commutator term | Claude (Opus 5.5), mediator pass | verified | arXiv LaTeX source v2 read: master eq. from continuous measurement with 'prior correlations between the measurement devices' (∇²δ noise, TD16), outcomes source classical Φ_c, local back-reaction Ŵ_G, field traced out. Derivation cited to TD16, not redone in appendices. App. B 'commutes with local operations' = symmetry under local position-diagonal maps, not a locality claim. Closes the §4a limit. |
| 2026-12-03 | Whether GGS 2022 cites Krisnanda et al. PRL 2017 | Claude (Opus 5.5), mediator pass | verified | Quantum journal reference list: cites Bose 2017 [18], Marletto–Vedral 2017 [19], Krisnanda et al. npj QI 6, 12 (2020) [17]; does NOT cite Krisnanda et al. PRL 119, 120402 (2017). |
| 2026-12-03 | Ganardi et al. PRX Quantum 5, 010318 (2024) | Claude (Opus 5.5), mediator pass | still-open | Second attempt: arXiv API title search returns 0; APS DOI 403; OpenAlex lists only the APS PDF. Content still unread; not used. |
| 2026-12-03 | Record cross-talk family (mediator-axioms.md §4b, W6–W7) | Claude (Opus 5.5), mediator pass | verified | Exact: t⁴ coefficient (ε²+g²−1)²(…) ≥ 0 for all ε, g; at ε=g=k=1 closed form > 0 for all t (Taylor-coefficient argument). Correlated records necessary, not sufficient; the entangling case needs a joint record fed back to both masses. |
| 2026-12-03 | Ganardi et al. PRX Quantum 5, 010318 (2024) | Claude (Opus 5.5), mediator pass | verified | Abstract read via Semantic Scholar (DOI 10.1103/PRXQuantum.5.010318): inequalities certifying non-commutativity / non-decomposability of mediated interactions, with quantitative lower bounds. Cited as related, abstract level only; full text still blocked. Supersedes the earlier still-open rows for this paper. |
| 2026-12-03 | Independent review of mediator-axioms.md | Claude (Opus 5.5) fresh subagent + mediator pass | corrected | 14 statement-level findings, no errors in the computed results. Corrected: Lemma R item 1 proof (it now uses a maximally mixed input and a reader on G alone; the ancilla-assisted counterexample is measure-and-reset); item 3/4 '⇔' → '⇒' (this supersedes the earlier 'R2 vs GGS' row's ⇔ wording); W3/W4 formulas are valid at k=g=1 and, scaled t→kt, at every g²=k; W6/W7 family claim downgraded to WITNESS; general local-record claim marked SKETCH with its premises listed; M-C restated at channel level (entanglement-breaking); Theorem M wording fixed (fully separable after G events; ρ_AB separable always); R1/R2 shown unused by Theorem M (new check M9); M5 rebuilt so both outcomes occur (P=½ each; conditional det −1/16, average −1/128); N2 relabelled (only I fails); N5 now ends with a G event; N1 scope limited to input |++⟩ and continuous records flagged; novelty-adjacent search sentence removed. 23 exact checks. |

## Pass 11 (Claude track; number also used by Jett above) — 3 December 2026, Claude (session with Calvin)

Numbered 11 to avoid clashing with PR #8 (Jett, passes 8–10), which was open
when this was written.

Hunt for an open item that is not already published: literature check
first, then the math. Two new results are numerically checked with
controls; one side check is a restatement of known work.

| Date | File / claim | Checked by | Result | Notes |
|---|---|---|---|---|
| 2026-12-03 | OPEN-ITEMS item 2: reverse inclusion, discrete case (new file `selector-problem/copy-and-freeze.md`) | Claude, pass 11 | still-open (narrowed) | Copy-and-freeze: every finite conditioned dilation is a Bell-type beable model with frozen record registers. Checks: Bell vs quantum read-out agree to integration error (8.7e-5, 4.4e-5, 2.2e-5 at dt 4e-4, 2e-4, 1e-4); TW Eq. (2) state agrees to 4e-14. Control (register re-touched) fires at 0.03–0.10 over 7 models; copy-and-freeze restores agreement below 1e-4. A first test design used an uninformative write (Z⊗Y), so its control could not fire; it was found and replaced. No published statement found (3 searches); ingredients are Bell 1984, Vink 1993 (PRA 48, 1808) and Gambetta–Wiseman 2003/quant-ph/0306145. Not claimed novel. Item 2 now reduces to item 1 (continuum). Independently corroborates PR #8 (Jett, claim1-tw-subquestion-a.md), and removes that PR's pointer-stability assumption: without copying, a re-touched ancilla can break Bell's record statistics (control C1). |
| 2026-12-03 | Foliation / order-of-parts result: prior-art risk | Claude, pass 11 | verified (as known) | Page–Wootters check (`page_wootters_clocks_check.py`): the order of local selection ticks is unobservable (6e-16 over 200 trials). This is standard local-operation commutation, shown in a timeless setting by Giovannetti–Lloyd–Maccone, PRD 92, 045033 (2015). Prior-art note added to OPEN-ITEMS item 8. With local clocks only, an optimizer reaches CHSH 2.828427 (Tsirelson); the E∧ witness needs a shared tick (Schmidt rank 2, CHSH 4). That is a reformulation, not a derivation. |
| 2026-12-03 | Spacetime toy LITERATURE_OPEN Q2: stability map (e26) | Claude, pass 11 | verified | Ring: weak symmetric fixed point (J=0.69) has 9 growing modes (dimerization); strong one (J=1.16) has 0, and the loop reaches it from 3 starts. 4×4 torus: one symmetric fixed point from 2 starts, nearly all-to-all (0.57 neighbor, 0.30 farthest), 27 growing modes, led by direction anisotropy. 3×4 torus: lopsided before any kick, 11 growing modes. One setting (h=0.5, τ=1, k=4); symmetric starts only. Generic rich-get-richer mechanism, so it is new only because the loop is unpublished. |
| 2026-12-03 | Codex review of PR #10 (two P2 findings, both verified real) | Claude, pass 11 | corrected | (1) The Page–Wootters "E∧" circuit used an entangled Φ+ as shared randomness, so it reproduced only the PR correlation table, not the channel. New check (d): with inputs and outputs dephased and a classical shared bit, Choi matrix equals `pr_event_witness.py`'s E∧ to 1e-16; the old circuit differs by 0.5. (2) The copy-and-freeze converse ("conditioned dilations = exactly the frozen Bell-type models") was unsupported. Freezing is sufficient, not shown necessary (counterexample: a deterministic |0⟩→|1⟩ rotation moves the beable and still agrees). Converse withdrawn; necessary condition open. |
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
| 2026-12-03 | [Readable Weyl field records](research/2026-12-readable-diffusion/weyl-record-instrument.md) | Codex | verified | Bounded diagonal Weyl instruments on a common free field give exact outcome-map commutation for spacelike supports and passive reads of emitted probe marks. Checked the timelike Weyl phase as a negative control. Distinguished the ideal algebraic dilation from the cited asymptotic probe-field realization. |
| 2026-12-03 | [Exact finite field-probe coupling for the mark observable](research/2026-12-readable-diffusion/weyl-record-instrument.md#4-exact-finite-coupling-for-the-mark-probabilities) | Codex | verified | Fewster's compact quarter-turn transfers the effects exactly in the protected region. The same rotation yields a product of mark probability and transferred probe expectation there, separating its conditional update from the ideal two-Kraus instrument. Exact compact realization of that particular full instrument remains open. |

## Continuum run — 3 December 2026, Jett (Muse Spark)

Continuum analog of Claim 1 sub-question (a), directed by Calvin. New file
`selector-problem/claim1-tw-subquestion-a-continuum.md`; OPEN-ITEMS item 2,
comparison file, and statement §§1/4/6 updated. PR #8 is merged (see row),
so this commit lands on `sourcing/pass-1` past the merge, with no new PR.

| Date | File / claim | Checked by | Result | Notes |
|---|---|---|---|---|
| 2026-12-03 | PR #8 status | Jett, continuum run | verified | Merged by Calvin 2026-12-03T13:27:29Z (head fcb2a0d5); the TRACKER.md conflict is gone. This run's commit lands on `sourcing/pass-1` past that merge. |
| 2026-12-03 | Berndl et al. 1995 global existence (continuum (a) flow existence) | Jett, continuum run | verified | Commun. Math. Phys. 173, 647–673 (1995), arXiv:quant-ph/9503013. Singularities and infinity not reached in finite time for typical initial values; conditions tied to self-adjointness of H. |
| 2026-12-03 | Teufel & Tumulka 2005 global existence | Jett, continuum run | verified | Commun. Math. Phys. 258, 349–365 (2005), DOI 10.1007/s00220-005-1302-0, arXiv:math-ph/0406030. Current-field conditions sufficient for almost-sure global existence; covers spin, magnetic fields, Dirac. |
| 2026-12-03 | Wiseman & Gambetta 2008, pure-state non-Markovian trajectories do not exist | Jett, continuum run | verified | Phys. Rev. Lett. 101, 140401 (2008), DOI 10.1103/PhysRevLett.101.140401, arXiv:0806.3101. NMSSE solution at each time is a conditioned state; joining them as a trajectory is a fiction. |
| 2026-12-03 | Diósi 2008, retarded observables (reply to Wiseman–Gambetta) | Jett, continuum run | verified | Phys. Rev. Lett. 100, 080401 (2008), arXiv:0710.5489; Erratum PRL 101, 149902 (2008). True single-system trajectories of a retarded functional, with delay and retrodiction; concession explicit: generically mixed-state, not pure. |
| 2026-12-03 | Barchielli & Gregoratti 2009, continuous measurement (diffusive case) | Jett, continuum run | verified | Lect. Notes Phys. 782 (Springer, 2009), DOI 10.1007/978-3-642-01298-3. SSE as the a-posteriori state; measurement-output distribution. |
| 2026-12-03 | Hudson & Parthasarathy 1984, quantum Itô formula | Jett, continuum run | verified | Commun. Math. Phys. 93, 301–323 (1984), DOI 10.1007/BF01258530. Quantum stochastic calculus; unitary QSDEs on boson Fock space. |
| 2026-12-03 | Attal & Pautrat 2006, repeated to continuous interactions | Jett, continuum run | verified | Ann. Henri Poincaré 7, 59–104 (2006), DOI 10.1007/s00023-005-0242-8, arXiv:math-ph/0311002. h → 0 limit is a quantum Langevin equation; three time scales; any Lindblad generator as a limit of CP maps. |
| 2026-12-03 | Gisin & Percival 1992, quantum state diffusion | Jett, continuum run | verified | J. Phys. A 25, 5677–5691 (1992), DOI 10.1088/0305-4470/25/21/023. Continuous stochastic nonlinear pure-state equation whose mean reproduces the master equation. |
| 2026-12-03 | Continuum (a): regular continuous conditioned dilation admits current-derived guidance law | Jett, continuum run | verified | Construction in `claim1-tw-subquestion-a-continuum.md` §§1–2; mechanism machine-checked exactly (19 checks: continuity/equivariance, Gaussian Bayes, sabotage controls, diffusive scaling). Scope is the regular class; outside it, (a) is open (gap 1). |
| 2026-12-03 | Continuum (a) gap 1: flow existence for general interacting fields | Jett, continuum run | still-open | Bell-type QFT program (Dürr et al. 2004/2005) is a framework with exhibited models, not a theorem for every Hamiltonian. Named as the precise point where the closure stops. |
| 2026-12-03 | Continuum (a) gap 2: convergence of Bell-jump beable processes as h → 0 | Jett, continuum run | still-open | Attal–Pautrat prove the unitary dynamics converges, not the beable processes. Check E verifies the scaling mechanism (diffusive drift 2g⟨σ_z⟩, Wiener variance, Poisson rate g²), not the theorem. Same limit step PR #15 named as open. |
| 2026-12-03 | Continuum (a) does not restore readability; (b) still obstructs the iff | Jett, continuum run | verified | TW record is a beable functional, not in general a readable record for non-Markovian baths (Wiseman–Gambetta 2008; Diósi 2008). Reverse inclusion as a whole still fails in the continuum because of (b) (pass 7). |

## I67 BMV verification — 3 December 2026, Jett (Muse Spark)

Directed by Calvin: land a testable prediction. Independent verification of the
I67 BMV statement from PR #7 (`i67_bmv_dp.py`, `results/i67_bmv_dp.txt`,
REPORT.md SURVIVES #2). Verdict: HOLDS — first verified statement in the repo
about what a real experiment would rule out. Full record in
`research/2026-12-gravity-ideas/i67_bmv_verification.md`; recomputation in
`research/2026-12-gravity-ideas/code/i67_verification.py`. Rides on PR #16.

| Date | File / claim | Checked by | Result | Notes |
|---|---|---|---|---|
| 2026-12-03 | I67 numbers: t_ent 7.96 s, DP tau 0.012 s, threshold 0.208 mm, direct table | Jett, I67 verification | verified | Recomputed from scratch (CODATA 2018): t_ent 7.963 s, tau 0.011625 s, threshold 2.0794e-04 m; all 11 table rows reproduce. |
| 2026-12-03 | E_G closed form (Howl et al. 2019) | Jett, I67 verification | verified | Analytic limits (0, 0.7 continuous at lam=1, 6/5); deterministic potential quadrature matches to ~1e-7; independent MC (n=2e6) agrees to <=0.46% within 1 sigma. The "1.5%" is MC noise, the formula is exact. |
| 2026-12-03 | Threshold convention: 0.208 mm vs 0.099 mm | Jett, I67 verification | verified | Gaussian-smearing convention (Diosi/TN/Donadi) gives 0.099 mm via exact closed form E_G = G m^2 (1/(sqrt(pi) sigma) - erf(d/2 sigma)/d), verified against Fourier integration. "About 0.2 mm" stands in the repo's convention; either way ~1e5-1e6x the bound. |
| 2026-12-03 | Experimental bound R0 > 5e-10 m | Jett, I67 verification | verified | XENONnT 2026: R0 > 4.9e-10 m at 90% CL (4.5e-10 m at 95%), Curceanu et al. 2026, arXiv:2610.35608. Donadi et al. 2021 alone gave 0.54e-10 m (Nat. Phys. 17, 74) — already cited in REPORT I58; the I67 bullet had no citation, fixed here. |
| 2026-12-03 | Trillo & Navascués caveat (PRD 111, L121101 (2025)) | Jett, I67 verification | verified | TN's own E_- criterion evaluated at the BMV geometry: E_- > 0 (no DP entanglement) for all sigma below 5.24e-04 m. At sigma = 0.2 mm, d_c = 170 um < 200 um inner gap. Their long-lived GIE is at d << sigma, a different regime. Caveat does not kill the conclusion; claim is geometry-specific (collinear). |
| 2026-12-03 | Sperzel 2026 rate bound; 2026 witness paper | Jett, I67 verification | verified | Sperzel (arXiv:2611.00327, preprint): Gamma_ent/Gamma_sat <= 0.12 sigma_eff/d; at this geometry with sigma at the XENONnT bound, <= 5e-4. "Collapse-based models do not violate the witness" (arXiv:2503.19774, preprint): DP entanglement comes from nonlocal hidden monitoring, not the field. Supporting only. |
| 2026-12-03 | Bose et al. PRL 119, 240401 (2017); Marletto & Vedral PRL 119, 240402 (2017) | Jett, I67 verification | verified | Confirmed via APS Physics, Warwick WRAP, Glasgow eprints, and TN's reference list. |
| 2026-12-03 | Scope: standard Markovian DP only | Jett, I67 verification | still-open | Bounds and the rule-out apply to standard white-noise DP. Colored-noise, dissipative, and otherwise modified variants are untouched (Curceanu et al. 2026). |

## Pass 12 — 3 December 2026, Jett (Muse Spark)

Item-9 audit, part 2: M2 and M1 promoted from single-point Monte
Carlo / float to exact validation (new files
`selector-problem/item9-m2-audit.md` and
`selector-problem/item9_m2_exact.py`; `verify_all_exact.py` updated).
Branch head when this pass started: fcb2a0d5 (Claude's merge of
master into `sourcing/pass-1`, 13:27:17Z). PR #8 has been merged by
Calvin (master 70942a42, 13:27:29Z), so passes 8–11 are on master and
this branch's conflict surface is resolved; PRs #9, #11, #12, #13
also merged in the last hour. While this pass ran, a directed
continuum run landed on the same branch (560cb1c4, PR #16). The first
push attempt for this pass was interrupted by a service restart and
did not land (verified: `item9_m2_exact.py` absent on the branch);
the restart also wiped /tmp, so the staged files were reconstructed
from the run transcript in the persistent workspace, the checks
re-run with an identical result (ALL CHECKS PASS, same values), and
the commit rebased onto 560cb1c4. It rides on PR #16's stack (same
branch); no separate PR was opened. The shipped MC line was not
re-run: the heartbeat does not execute repo code, and its TVD is not
recorded anywhere in the repo.

| Date | File / claim | Checked by | Result | Notes |
|---|---|---|---|---|
| 2026-12-03 | Closed form for the M2 joint distribution (item9-m2-audit.md) | Jett, pass 12 | verified | P(a1,b1,m1,a2,b2,m2,m3) = p1·q1·p2·[m2=b2]·1/2; p1 = (6+√2)/16 or (2−√2)/16 by parity; q1 = (2+√2)/4 or (2−√2)/4; p2 = 1/2 on a2⊕b2=0 when b1=0, (1/2)P_A when b1=1. Derived by hand (PR instrument dephases AB in Z; C inherits the classical y-mixture). Proved against the direct Kraus/Lüders path, which never uses the factorization and never normalizes a state — check A in item9_m2_exact.py. |
| 2026-12-03 | Exact enumerator vs closed form, all 128 cells (item9_m2_exact.py check B1) | Jett, pass 12 | verified | Own exact reimplementation of the shipped tree algorithm (normalize per step, skip exactly-zero branches) in Q(√2) equals the closed form on all 128 cells, differences exactly 0. 48 nonzero cells; largest (7+4√2)/128 ≈ 0.0989, smallest nonzero 1/256−√2/512 ≈ 0.00114. |
| 2026-12-03 | Shipped float enumerator vs closed form (item9_m2_exact.py check B2) | Jett, pass 12 | verified | Verbatim float copy of the shipped exact_record_resolved equals the closed form to max abs diff 2.8e-17. The shipped float numbers are the exact ones. |
| 2026-12-03 | M1 exact: Choi matrices of Λ_PR and E_ab (item9_m2_exact.py check C) | Jett, pass 12 | verified | J(Λ_PR) diagonal in the computational basis (exact zero off-diagonals), diagonal entries exactly {0, 1/8} — PSD, min eigenvalue 0; Tr_out J = I/4 exactly (TP); each component Choi PSD (diagonal, min 0); Σ_ab J(E_ab) = J(Λ_PR) exactly; Σ K†K = I₄ exactly. |
| 2026-12-03 | Sabotage S1: PR table OR instead of AND (item9_m2_exact.py check D1) | Jett, pass 12 | verified | Exact TVD 35/64 + 5√2/128 ≈ 0.6021. Fires. Confirmed by an independent float reimplementation to ~1e-16. |
| 2026-12-03 | Sabotage S2: m1 in Z instead of π/4 (item9_m2_exact.py check D2) | Jett, pass 12 | verified | Exact TVD (9−4√2)/16 ≈ 0.2089. Fires. Hand-derived value confirmed by the machine. |
| 2026-12-03 | Sabotage S3: C's conditional state replaced — the blind spot (item9_m2_exact.py checks D3-D5) | Jett, pass 12 | verified | Three variants, all TVD EXACTLY 0: maximally mixed I/2, swapped conditional weights (w0↔w1), |0⟩⟨0|. M2 cannot see C's conditional Z-populations at any parameter point: m3 is uniform for every Z-diagonal C state. The shipped check's blind spot, exhibited, not hypothesized. Confirmed by an independent float reimplementation (~1e-16). |
| 2026-12-03 | Sabotage S3': C replaced by |+⟩⟨+| (item9_m2_exact.py check D6) | Jett, pass 12 | verified | Exact TVD 1/2. Fires: the check sees Z-coherence errors in C, not population errors. The boundary of the blind spot, stated exactly. |
| 2026-12-03 | Sabotage S4: A X-dephased before event 2 (item9_m2_exact.py check D7) | Jett, pass 12 | verified | Exact TVD √2/8 ≈ 0.1768. Fires. Hand-derived value confirmed by the machine. (A Z-dephased before event 2 would be a no-op — the PR instrument only sees A's Z-diagonal — so it is not used as a sabotage; recorded here so the next pass does not mistake it for one.) |
| 2026-12-03 | Sabotage S5: small first-event branches dropped (item9_m2_exact.py check D8) | Jett, pass 12 | verified | Exact TVD (2−√2)/8 ≈ 0.0732. Fires. Hand-derived value confirmed by the machine. |
| 2026-12-03 | Sabotage S6: event 2 uses flipped B input (item9_m2_exact.py check D9) | Jett, pass 12 | verified | Exact TVD 1/2. Fires. Hand-derived value confirmed by the machine and by the float cross-check (a first float cross-check gave 0.927 due to a double-counting bug in the throwaway verification script, not the pushed script; fixed and re-run, 0.5000000000000002). |
| 2026-12-03 | OPEN-ITEMS item 9 | Jett, pass 12 | corrected | M2/M1 verdict appended: promoted to exact; V1, V2, O2 and the float-regression originals still open. |
| 2026-12-03 | verify_all_exact.py (runner) | Jett, pass 12 | corrected | item9_m2_exact.py added to EXACT ("EXACT (Q(sqrt2))"); core_note_checks.py STILL_FLOAT row annotated (enumerator now exact-validated; MC line remains regression); footer updated to exclude M2 from the MC-only set. |
| 2026-12-03 | Shipped MC line (core_note_checks.py, N=2e5) | Jett, pass 12 | still open | Not re-run: the heartbeat does not execute repo code, and the shipped TVD is not recorded anywhere in the repo (verified by code search). The promotion rests on the exact validation of the enumerator and the closed form. The sampler itself (sample_branch/born) is validated only by the shipped run: it draws each step from the conditional distributions check A verifies, but a coding error in the sampling loop is a code-correctness question no distributional check can settle. |
| 2026-12-03 | PR #8 merged; branch state; first push attempt | Jett, pass 12 | verified | PR #8 merged by Calvin 13:27:29Z (master 70942a42); passes 8–11 on master. The sourcing/pass-1 branch head fcb2a0d5 is a merge commit (Claude, 13:27:17Z) that resolved the TRACKER/OPEN-ITEMS/verify_all_exact conflicts by keeping both sides. First push attempt for this pass was interrupted by a service restart and did not land (verified by file absence); staged files were reconstructed from the run transcript and the commit rebased onto 560cb1c4 (continuum run). It rides on PR #16's stack; no separate PR opened. |
| 2026-12-03 | PRs #14, #15, #16 (open) | Jett, pass 12 | noticed, not acted on | #14 (draft, Codex): finite-detector Weyl meter, follow-up to merged PR #11. #15 (Claude Code): continuum Markov bridge for item 1 — frozen records vs bath memory, R2 violation ~ ε^0.99. #16 (Jett, continuum run): Claim 1 sub-question (a) closed in the continuum in the regular scope; this pass's commit rides on its stack. All are other threads except the shared branch; this pass's item-9 work is independent of each. |
| 2026-12-03 | TRACKER.md I67 rows clobbered by the pass-12 push, restored | Jett, pass 12 | corrected | The pass-12 push (e99a5fcf) was staged from the 560cb1c4 base and overwrote the I67 run's TRACKER.md rows (commit 9e74e581 had appended the I67 BMV verification section 30 seconds earlier). This repair restores the I67 section verbatim from the I67 run's staged copy and keeps the pass-12 section after it; no I67 content was lost anywhere else (REPORT.md and the new I67 files were untouched by the pass-12 push). |

## Pass 13 — 3 December 2026, Jett (Muse Spark)

Novelty-audit follow-through (PR #17, Claude, at Calvin's request) plus
independent verification of the audit's citations. Branch head when this
pass started: ffa1ea5d. PR #17 (novelty audit) is open on its own branch
(claude/novelty-audit); the audit's actionable items that touch this
branch are applied here, and its checkable claims are verified row by
row at citation level. The I67 conclusion is confirmed KNOWN: Aspelmeyer,
C. R. Physique 27, 1–6 (2026), was read in full this run — same rate
comparison, same conclusion, same Trillo–Navascués handling — and
REPORT.md now moves I67 out of SURVIVES. No new PR opened: the stack
rides on PR #16 (same branch).

| Date | File / claim | Checked by | Result | Notes |
|---|---|---|---|---|
| 2026-12-03 | Aspelmeyer 2026 (I67 prior art) | Jett, pass 13 | verified | Full paper read (6 pp.): Γe = (G/ħ)m²Δx²/d³ vs DP Γd; "If Γd > Γe no entanglement can be generated"; Δx ≪ R gives Γd > 4Γe; shielding Δx ≪ d/2 gives Γd ≫ Γe for all Δx; TN dc ≈ Δx + 0.85σ (2.21σ transversal) not realizable under d > 2R plus shielding. Same conclusion as I67. |
| 2026-12-03 | Lee et al. 2020 short-range bound | Jett, pass 13 | verified | PRL 124, 101101 (2020): percent-level G tests down to 52 µm → σ ≲ 50 µm; Aspelmeyer: "already sufficiently strict to prevent entanglement from being generated in the case study of [TN]". Resolves the i67 file's "check that bound" caveat. |
| 2026-12-03 | REPORT.md I67 SURVIVES → KNOWN | Jett, pass 13 | corrected | Summary row, SURVIVES section, I67 section, and "What Calvin should know" item 2 updated. The selector-translation work in I67 stays OPEN; only the rate-comparison calculation moved. Commit 3d772f47 had fixed only i67_bmv_verification.md; REPORT.md still listed I67 under SURVIVES. |
| 2026-12-03 | Ozawa 1984 | Jett, pass 13 | verified | J. Math. Phys. 25, 79–87 (1984), DOI 10.1063/1.526000 (AIP abstract plus independent bib records). Cited in selector-statement-v3.md §1 and §3 as the single-time ancestor of Claim 1's dilation step. Paper not read line by line. |
| 2026-12-03 | Krönke & Strunz arXiv:1109.1338 | Jett, pass 13 | verified | J. Phys. A 45, 055305 (2012), DOI 10.1088/1751-8113/45/5/055305; abstract confirms the necessary criterion and "realizable only in the Markovian limit". Citation already added to continuum-markov-bridge.md on PR #15's branch by the novelty audit itself — no edit needed from this pass. |
| 2026-12-03 | Gallego et al. PRL 109, 070401 (2012) | Jett, pass 13 | verified | "An operational framework for nonlocality", published 17 Aug 2012 (APS). The repo cited the 2014 NJP follow-up; the original PRL citation is now added to interactive-completeness-statement.md references. |
| 2026-12-03 | Unraveling-metric neighbors | Jett, pass 13 | verified | arXiv:2312.03452 (Piñol et al., PRResearch 6, L032057 (2024)); arXiv:2402.05352 (Keys & Wehr); arXiv:1703.10773 (Benoist et al., PTRF 2018). Abstracts verified. None constructs a metric on the unraveling fiber; note added to unraveling_metric.py header. |
| 2026-12-03 | Lin arXiv:2401.04018 | Jett, pass 13 | verified | "Almost commuting self-adjoint operators and measurements", Huaxin Lin; now published Can. Math. Commun. 1 (2026), e3. Audit item 11 citation correct. |
| 2026-12-03 | Item-16 noise papers | Jett, pass 13 | verified | arXiv:2605.26215 (Li, Miki & Chen, "Universal Bound for Entanglement Generation", May 2026) and arXiv:2611.21546 (Panwar & Chaturvedi, "The speed limit of gravitational entanglement and the cost of noise", Nov 2026) both exist with matching abstracts. Audit item 16 IDs correct. |
| 2026-12-03 | Novelty audit rows not re-checked | Jett, pass 13 | still open | Rows 3, 4, 6, 7, 8, 9, 12, 14, 15, 17, 18 of NOVELTY_AUDIT.md (PR #17) were not independently re-verified this run; several rest on the auditor's memory and say so. README §1 rename (audit change #4) is left for Calvin, not changed. |
| 2026-12-03 | PR #17 (novelty audit) | Jett, pass 13 | noticed, not acted on | Open on claude/novelty-audit; this pass verifies and applies its actionable items on sourcing/pass-1 but does not merge or close it. PRs #14, #15, #16 remain open. |

## Pass 14 — 3 December 2026, Jett (Muse Spark)

Item 9 audit, part 3: V1, V2, V2b and V3 promoted to exact validation.
Branch head when this pass started: 61dc6842. No new PR opened: the
stack rides on PR #16 (same branch). The full exact suite was not
re-run locally: toqito is not installed in this VM, so
cm2_separability_exact.py cannot run here; only the new script was
run (29 checks, all pass, ~7 s).

| Date | File / claim | Checked by | Result | Notes |
|---|---|---|---|---|
| 2026-12-03 | V1 per-fiber channel outputs sigma(lam, side) (item9_v1_v2_exact.py check A) | Jett, pass 14 | verified | Exact sympy computation in Q(sqrt(2), sqrt(26)): dephasing fibers diag(c², 0, 0, s²), spectrum {(2±sqrt(2))/4, 0, 0}; depolarizing fibers spectrum {3/8 ± sqrt(26)/16, (2±sqrt(2))/16}. Each Hermitian, trace 1, PSD (exact spectrum, all >= 0). |
| 2026-12-03 | V1 spectral-jump average identity (item9_v1_v2_exact.py check A, c rows) | Jett, pass 14 | verified | sum_j w_j \|v_j><v_j\| = sigma exactly, from sympy's exact eigendecomposition, for all four fibers/sides. The V1 average is the spectral theorem checked instance by instance; the depolarizing fibers leave Q(sqrt(2)) (sqrt(26) appears) and still close exactly. |
| 2026-12-03 | V2 Bob marginal (item9_v1_v2_exact.py check B2) | Jett, pass 14 | verified | P_B(0) = 1/2 + 3*sqrt(2)/16 ≈ 0.765165 exactly, flat across Alice's Z/X/skip. The no-signaling flatness is an exact equality, not a 1/sqrt(N) coincidence. |
| 2026-12-03 | V2 per-fiber marginals (item9_v1_v2_exact.py checks B0/B1) | Jett, pass 14 | verified | Flat fiber by fiber: lam=0 gives 1/2 + sqrt(2)/8 ≈ 0.676777, lam=1 gives 1/2 + sqrt(2)/4 ≈ 0.853553, each flat across Z/X/skip. The two fibers pull Bob's marginal in opposite directions; the mixture lands exactly between them. |
| 2026-12-03 | V2 A0-violation control (item9_v1_v2_exact.py check B4) | Jett, pass 14 | verified | If lam were tied to Alice's setting, Bob's marginal would read 1/2 + sqrt(2)/8 under Z and 1/2 + sqrt(2)/4 under X — moves by sqrt(2)/8 exactly. The flatness check genuinely tests no-signaling; the shipped MC would have caught the violation. |
| 2026-12-03 | V2b two-step average (item9_v1_v2_exact.py checks C1-C3) | Jett, pass 14 | verified | Linearity step checked exactly against the exact spectral projectors: sum_j w_j E_B(\|v_j><v_j\|) = E_B(sigma_A) per fiber. Mixed two-step average equals corr_exact(rho0) = diag(3/8 + 3*sqrt(2)/16, 1/8, 1/8, 3/8 - 3*sqrt(2)/16) exactly. |
| 2026-12-03 | V2b state-level controls (item9_v1_v2_exact.py checks C4-C5) | Jett, pass 14 | verified | \|\|corr - indep\|\|²_F = \|\|corr - prod\|\|²_F = 1/512 at rho0 (exact nonzero); indep == prod at rho0 exactly. |
| 2026-12-03 | V3 Choi gap (item9_v1_v2_exact.py check D1) | Jett, pass 14 | verified | \|\|J(corr) - J(prod)\|\|²_F = 9/4096 exactly, so the gap is 3/64 ≈ 0.0469. The shipped float printout is the exact number. |
| 2026-12-03 | V3 independent-control control (item9_v1_v2_exact.py check D2) | Jett, pass 14 | verified | \|\|J(indep) - J(prod)\|\|²_F = 0 exactly. |
| 2026-12-03 | V1 blind spot: degenerate 0-eigenspace (item9-v1-v2-audit.md) | Jett, pass 14 | verified | V1 validates the average, not the jump distribution. In the dephasing fibers the 0-eigenspace is two-dimensional, so any distribution over it averages to the same sigma — the check cannot see which 0-eigenvector is drawn. Invisible and irrelevant to the average claim; the depolarizing fibers have no degeneracy, so their jump distributions are pinned by their averages. |
| 2026-12-03 | Shipped MC lines (correlated_control.py, N=20000 / 1e5) | Jett, pass 14 | still open | Not re-run: the heartbeat does not execute repo code, and the shipped TVDs are not recorded anywhere in the repo. The promotion rests on the exact validation of the averages, marginals and Choi gap. The sampler itself (spectral_jump/born_measure) is validated only by the shipped run: it draws each step from the distributions whose means checks A-C verify, but a coding error in the sampling loop is a code-correctness question no distributional check can settle. |
| 2026-12-03 | OPEN-ITEMS item 9 | Jett, pass 14 | corrected | V1/V2/V2b/V3 verdict appended: promoted to exact; O2 and the float-regression originals still open. |
| 2026-12-03 | verify_all_exact.py (runner) | Jett, pass 14 | corrected | item9_v1_v2_exact.py added to EXACT ("EXACT (sympy)"); correlated_control.py STILL_FLOAT row annotated (V1/V2/V2b/V3 now exact-validated; MC lines remain regression); footer updated to exclude V1/V2 from the MC-only set. |

## Pass 15 — 3 December 2026, Jett (Muse Spark)

Novelty-audit follow-through, part 2: the 11 rows pass 13 left unverified
(rows 3, 4, 6, 7, 8, 9, 12, 14, 15, 17, 18 of NOVELTY_AUDIT.md, PR #17)
independently re-verified at citation level. Two rows corrected rather than
confirmed as written (8 and 12); the rest stand. Branch head when this pass
started: d059a3b9. No new PR opened: the stack rides on PR #16 (same branch).
No solve this run — this is source verification (touching real physics at the
citation level), not a new result about nature.

| Date | File / claim | Checked by | Result | Notes |
|---|---|---|---|---|
| 2026-12-03 | Novelty audit row 3 (Claim 1 reverse inclusion, discrete) | Jett, pass 15 | verified | Ingredients all exist: Bell 1984 (CERN-TH.4035/84; Phys. Rep. 137, 49–54 (1986), verified in repo pass 7/10); Vink 1993 (PRA 48, 1808–1818, DOI 10.1103/PhysRevA.48.1808, verified this pass via APS abstract); Gambetta–Wiseman 2003 (PRA 68, 062104, verified pass 5); Gambetta–Askerud–Wiseman 2004 (PRA 69, 052104, verified pass 7). Verdict "NOT FOUND; likely a short corollary" stands; no counterexample found. |
| 2026-12-03 | claim1-tw-subquestion-a.md References | Jett, pass 15 | corrected | Vink 1993 added — it was in the audit's row-3 ingredient list but not cited in the file. |
| 2026-12-03 | Novelty audit row 4 (Claim 1 (a) in the continuum) | Jett, pass 15 | verified | Berndl et al. 1995 (CMP 173, 647–673) and Teufel–Tumulka 2005 (CMP 258, 349–365) verified in the continuum run (PR #16); DGZ 1992 (J. Stat. Phys. 67, 843–907, DOI 10.1007/BF01049004) verified this pass — abstract confirms the effective (conditional) wavefunction of a subsystem. The note cites exactly the Bohmian machinery the "RESTATEMENT" verdict names. |
| 2026-12-03 | Novelty audit row 6 (Claim 2 E∧ deployment) | Jett, pass 15 | verified (as far as checkable) | BGNP 2001 verified in repo (pass 3, full text); E∧ is BGNP §VI.B per OPEN-ITEMS item 4. Second independent search this pass ("causal but not localizable" + axiom-independence witness) returned only BGNP itself and the LOSE resource-theory literature — no deployment found. Status stays "unknown", not "verified new". |
| 2026-12-03 | Novelty audit row 7 / locality-cuts-vs-literature.md | Jett, pass 15 | verified + corrected | BGNP 2001 + ESW 2002 verified in repo; Pollock et al. 2018 verified this pass (PRL 120, 040405, DOI 10.1103/PhysRevLett.120.040405; framework PRA 97, 012127 (2018), arXiv:1512.00589); LOSR in Buscemi 2012 (PRL 108, 200401); LOSE defined in Schmid et al. (arXiv:2004.06133). Mapping checks: L-row "local average, non-local branches" TRUE by explicit construction (depolarizing channel D⊗D with maximally-entangled Kraus basis); H ≠ Pollock as stated (Pollock quantifies over all earlier controls, H over realized selection histories) — the file's "To check" confirmed as a real gap; consequence 1 needs C′ to forbid the shared branch label (else only a separable/LOSR average). Checked version of the file brought onto this branch. |
| 2026-12-03 | Novelty audit row 8 (Lemma D) | Jett, pass 15 | corrected | KSW 2008 verified (IEEE Trans. Inf. Theory 54, 1708–1717, DOI 10.1109/tit.2008.917696, arXiv:quant-ph/0605009) — abstract/intro checked: continuity bound for Stinespring dilations, no exact factorization stated. Koashi–Imoto 2002 verified (PRA 66, 022318, DOI 10.1103/PhysRevA.66.022318, arXiv:quant-ph/0101144) — about operations preserving a known family of states; pass 5's "does not imply it" stands. The audit's "(from memory)" parenthetical — Lemma D as "the exact, zero-disturbance case" of these two papers — is NOT verified; loose analogy, not a stated result. "FOLKLORE; corollary" rests only on the Choi-1974 anchor. |
| 2026-12-03 | lemma-D-proof.md | Jett, pass 15 | corrected | Citation sweep #6 paragraph added (KSW + Koashi–Imoto full citations and assessment). General-channel statement still has no direct citation after six sweeps. |
| 2026-12-03 | Novelty audit row 9 (foliation-gauge) | Jett, pass 15 | verified | Giovannetti–Lloyd–Maccone, "Quantum Time", PRD 92, 045033 (2015), arXiv:1504.04215 — Page–Wootters-based timeless description reproducing sequential-measurement statistics. (Note: PRA 92, 032108 is NOT this paper's venue; the published venue is PRD.) OPEN-ITEMS item 8 already cited it correctly; arXiv ID added. |
| 2026-12-03 | Novelty audit row 12 (CM-1) | Jett, pass 15 | corrected (verdict stands) | Toner–Bacon 2003 verified (PRL 91, 187904 — 1 bit + shared randomness simulates singlet correlations exactly) — but that is the quantum case, not the general-box claim. The general (2,2,2) claim needs no literature: the repo's own CM-1 proof sends (x,a) and samples conditionally — elementary, machine-checked (ns_box_universality_exact.py v3). The audit's "PR-box simulation literature (from memory)" pointer is imprecise; the correct anchor is the repo's own proof. Verdict "KNOWN / trivial" stands. |
| 2026-12-03 | Novelty audit row 14 (I47 2/3 rate peak) | Jett, pass 15 | verified | Lloyd 2000 (Nature 406, 1047–1054, DOI 10.1038/35023282; 5.4258×10⁵⁰ ops/s per kg confirmed in the paper text) and Hsu (arXiv:hep-th/0607082; Phys. Lett. B 641, 99–100 (2006), DOI 10.1016/j.physletb.2006.08.018; V^{1/3} processing-rate bound) both match REPORT.md's citations exactly. Verdict "NOT FOUND; small" stands. |
| 2026-12-03 | Novelty audit row 15 (spacetime loop) | Jett, pass 15 | verified | Hamma–Markopoulou–Prémont-Schwarz–Severini 2009 (PRL 102, 017204, DOI 10.1103/PhysRevLett.102.017204, arXiv:0808.2495) and Cao–Carroll–Michalakis 2017 (PRD 95, 024031, DOI 10.1103/PhysRevD.95.024031, arXiv:1606.08444) both exist with matching abstracts. Verdict "Ours, and closed" stands — nearest literature is adjacent, not the same model. |
| 2026-12-03 | Novelty audit row 17 (mediator axioms) | Jett, pass 15 | verified | mediator-axioms.md line 373 says "None of this physics is new." No claim made — correct as stated. |
| 2026-12-03 | Novelty audit row 18 (testing discipline) | Jett, pass 15 | verified (as stated) | A practice, not mathematics; no external claim to source. The controls / sabotage / retraction-log practice is the repo's own. |
| 2026-12-03 | Novelty audit rows 3, 4, 6, 7, 8, 9, 12, 14, 15, 17, 18 | Jett, pass 15 | verified | All 11 rows pass 13 left open are now independently re-verified; rows 8 and 12 corrected rather than confirmed as written (see their rows). README §1 rename (audit change #4) still left for Calvin, not changed. |

## Pass 16 — 3 December 2026, Jett (Muse Spark)

Codex review follow-up on merged PR #6 (e25, "matter" defect in the spacetime
loop). Codex left three unresolved P2 findings on the merged PR; this pass
verified all three independently from the committed code and result files
(checks in the pass-16 run log, recomputed from results/e25_pairs_n16_h0.txt
and results/e25_pairs_n16_h025.txt) and fixed what was real. No new PR
opened: the stack rides on PR #16 (same branch). No solve this run — this is
verification and correction of the repo's own record (inside the repo), not a
new result about nature. The repo code itself was not executed (heartbeat
rule); the re-run of e25 with the fixed script is an open item below.

| Date | File / claim | Checked by | Result | Notes |
|---|---|---|---|---|
| 2026-12-03 | Codex finding 1: convergence never checked (PR #6 review, e25.py) | Jett, pass 16 | verified | scaled.py loop() returns (J, iterations, last max change d), tol=1e-7, 400-iter cap; e25.settle() returns all three, main() captured it/d and never checked or printed them, pair_scan() used settle(...)[0] and discarded them. No committed e25 result file records it or d, so the outlier seeds (+1.745 at sep 2 h_d=0.25; +0.737 at sep 8; +5.479 / -1.694 at h_d=0.0) cannot be distinguished from runs that hit the cap unconverged. |
| 2026-12-03 | research/2026-12-spacetime-toy/code/e25.py (convergence) | Jett, pass 16 | corrected | TOL=1e-7 constant; every settle call now reports iterations + residual, and runs with d >= TOL are reported and excluded from settled statistics in main() §1/§2 and pair_scan() (base/single baselines too). |
| 2026-12-03 | Codex finding 2: additive baseline is seed-100-only (PR #6 review, e25.py main §2) | Jett, pass 16 | verified | single.setdefault(hd, J) sits inside `for s in SEEDS`, so single[hd] is the seed-100 geometry only, while §2 pair values average 3 seeds. Recorded single-defect seed spreads: h_d=0.0: 2.5e-01 (n16), 2.3e-01 (n20); h_d=0.25/0.75/1.0: ~1e-9. The h_d=0.0 §2 excesses (+0.2207 @sep 4, +0.1452 @sep 8, spreads 0.20/0.022; n20 +0.9671 @sep 10, spread 0.69) are the same size as the baseline's own seed spread — not trustworthy as stated. |
| 2026-12-03 | research/2026-12-spacetime-toy/code/e25.py (baseline) | Jett, pass 16 | corrected | §1 now stores per-seed single-defect distance matrices; §2 computes the additive baseline per seed (a0 + a1, the rotation-based construction pair_scan already used) and prints per-seed excesses instead of only the mean. |
| 2026-12-03 | Codex finding 3: "no attraction / exactly additive" vs the pair-scan data (PR #6 review, LITERATURE_OPEN.md) | Jett, pass 16 | verified | Recomputed from the committed files: h_d=0.25 sep 2 pull in 9/10 seeds (median -0.009, mean +0.1663 is one +1.745 outlier); sep 8 pull in 8/10 (median -0.010, mean +0.1397 is two +0.737 outliers); sep 3 is +0.01 in all 10 seeds; zero exactly-zero excesses anywhere. h_d=0.0 sep 2 is a genuine push in 10/10 (mean +1.7161); sep 8 is scattered (mean +0.2741 +- 0.2920, range [-1.694, +1.632]). The PR body claim "each seed compared with its own single-defect runs" is true of pair_scan but false of main §2. |
| 2026-12-03 | README M5b / M5 / intro / "What it shows" / closing section; LITERATURE_OPEN.md Q5 status | Jett, pass 16 | corrected | M5b rewritten with the seed-dependent account; M5 "seed-independent" qualified (false for h_d=0.0, spread ~0.25); intro, bullet and closing "no attraction" softened to "no clean attraction signal". LITERATURE_OPEN Q5 status rewritten. The merged PR #6 body still carries the old headline — historical record, not edited. |
| 2026-12-03 | README M5 "identical at 16 and 20 particles" (single-defect dent) | Jett, pass 16 | verified | e25_n20_single.txt (h_d=0.25/0.75 at n=20) matches the n=16 profiles to 4 decimals; h_d=1.0 matches exactly in e25_n20.txt. The identity claim stands for the dent. |
| 2026-12-03 | e25 re-run with fixed script (convergence + per-seed baseline) | Jett, pass 16 | still open | Needed to (a) say whether the outlier seeds were unconverged or genuine different settled states, and (b) recompute the h_d=0.0 main §2 excesses with per-seed baselines. The heartbeat does not execute repo code, so this waits for a run with code execution. |

## Pass 17 — 3 December 2026, Jett (Muse Spark)

Item 9 general audit, last named entry: O2 (`objectivity_tier.py`, 20000
sampled isometries) promoted from Monte Carlo to proved. Branch head when
this pass started: 88bfd29b. No new PR opened: the stack rides on PR #16
(same branch). No solve this run — this is verification promotion (inside
the repo), not a new result about nature. The repo code itself was not
executed (heartbeat rule); the independent check script is Jett's own
calculation, run locally.

| Date | File / claim | Checked by | Result | Notes |
|---|---|---|---|---|
| 2026-12-03 | O2 monotonicity floor f_k >= c, `objectivity_tier.py` | Jett, pass 17 | verified | Floor is a theorem, not a sampled fact: Nielsen & Chuang, Theorem 9.6 (monotonicity of the fidelity, 10th anniversary ed., 2010), via Uhlmann's theorem (Rep. Math. Phys. 9, 273–279 (1976), DOI 10.1016/0034-4877(76)90060-4). Proof in `item9-o2-audit.md`: joint branch states are purifications of the reduced states, so Uhlmann gives F >= |<Psi_0\|Psi_1>| = c for every subsystem. |
| 2026-12-03 | O2 tightness (floor is sharp) | Jett, pass 17 | verified | Isometry V\|x> = \|x>_{F1} (x) \|0>_{rest} attains f_1 = c exactly; verified in sympy for c = 3/10, 3/5 (V is an isometry, f_1 = c, other subsystems \|0>). |
| 2026-12-03 | O2 independent re-run (20000 draws/cell) | Jett, pass 17 | verified | Own script, seed 20261203, extended cells N = 1..4, c = 0.0/0.3/0.6/0.9, minimum over ALL subsystems (S + fragments), fresh fidelity implementation: no violations. Closest approach N=1, c=0.9: min f = 0.900012. One cell (N=2, c=0.6) cross-checked with a polar-factor Haar construction, seed 777: no violations. Note: sampled minima sit far above the floor at larger N (N=4, c=0.3: min 0.8067) — random isometries spread distinguishability, so the sampling was weak evidence where it looked strong; the theorem is now what the floor stands on. c = 0.0 cells are vacuous (floor 0). |
| 2026-12-03 | O2 controls E2/E3 | Jett, pass 17 | verified | E2 mismatched pairs violate the floor in 408/5000 cases at N=1, c=0.6 (min f = 0.1581) — the comparison has teeth. E3 non-isometric branch map (branches sent to orthogonal images) collapses f_1 to 0 exactly, sympy, c = 3/10 and 3/5 — the isometry hypothesis is load-bearing. |
| 2026-12-03 | O1 SBS product identity; O3 trade; O4 ceiling table | Jett, pass 17 | corrected | O1 (c^(1/N))^N = c verified exactly in sympy (N = 1..4, c = 0/3/10/3/5); the tightness isometry shows an isometry realizing the SBS branch vectors exists, closing the STATUS_DELTA "no isometry is ever built" gap in principle. O3 f_1*f_2 = c verified symbolically; D = sqrt(1-F^2) derived from the trace-norm definition, not assumed; table entries recomputed exactly. O4 ceiling table recomputed at 50-digit precision; every printed float correct to its printed precision. |
| 2026-12-03 | `verify_all_exact.py` runner (O2 entry) | Jett, pass 17 | corrected | `item9_o2_exact.py` added to the EXACT list ("PROVED (theorem) + EXACT (sympy)"); `objectivity_tier.py` STILL_FLOAT entry updated; footer updated (O2 now in the promoted list). |
| 2026-12-03 | OPEN-ITEMS.md item 9; item9-c4-e4-audit.md; STATUS_DELTA.md | Jett, pass 17 | corrected | Item 9 tail updated: O2 closed, only the float-regression originals remain; every named entry of the general audit (C4, E4, M2, M1, V1, V2, V2b, V3, O2) is now backed by something exact. The part-1 audit file's stale "still open" paragraph gets an appended Pass 17 update (not rewritten). STATUS_DELTA gets a Pass 17 addendum; `objectivity_redteam.py` A1 remains unfixed (constant 1.0, still unsupported). |
| 2026-12-03 | Item 9 general audit as a whole | Jett, pass 17 | verified | All named entries closed. Still open: the unnamed float-regression originals; e25 re-run (pass 16); Lemma D general-channel statement still has no direct citation (proof anchored to Choi 1974 — unchanged); item 7 collapse-model-with-quantum-mediator piece; I40 transverse-field follow-up; item 6 terminology watch. |

## Pass 18 — 4 December 2026, Jett (Muse Spark)

Novelty-audit action item 1 (Ozawa 1984) closed, and the pass-17 O2 stack
verified; its push has since landed (commit ba34c124, see row below).
Branch head when this pass started: 88bfd29b (pass 17 has since landed as
ba34c124; this stack follows it). No new PR opened: the stack rides on PR #16
(same branch). No solve this run — citation verification (touching real
physics: the cited theorem is confirmed as stated), not a new result.

| Date | File / claim | Checked by | Result | Notes |
|---|---|---|---|---|
| 2026-12-04 | Pass-17 O2 stack (staged, unpushed) | Jett, pass 18 | verified | Re-verified before pushing: N&C Theorem 9.6 confirmed against the text ("Monotonicity of the fidelity", F(E(rho), E(sigma)) >= F(rho, sigma)); Uhlmann 1976 confirmed (Rep. Math. Phys. 9, 273-279, DOI 10.1016/0034-4877(76)90060-4); proof logic sound (partial trace is a TPQO; joint branch states are purifications); tightness and E3 controls re-checked by hand; `item9_o2_exact.py` logic read and its output file consistent with it; staged edits diff clean against the branch (pure additions). Fidelity definition matches `objectivity_tier.py`'s `fid2`. Push landed this run as commit ba34c124 (approved after a long wait; first attempt interrupted by a service restart, verified no effect before retrying). |
| 2026-12-04 | Ozawa 1984, Claim 1 single-time ancestor | Jett, pass 18 | verified | Full citation confirmed: M. Ozawa, "Quantum measuring processes of continuous observables", J. Math. Phys. 25(1), 79-87 (1984), DOI 10.1063/1.526000. Abstract read: one-to-one correspondence between CP instruments (Davies-Lewis) and state changes determined by measuring processes. Realizability-theorem framing confirmed via Ozawa's own summary (RIKEN iTHEMS lecture II). Statement's verification note upgraded from "title/venue/abstract verified by search" to abstract-read + theorem-confirmed. |
| 2026-12-04 | Ozawa scope caveat (NEP) | Jett, pass 18 | verified | On arbitrary von Neumann algebras the CP-instrument/measuring-process correspondence needs the normal extension property; CP instruments without NEP exist, but every CP instrument on an atomic von Neumann algebra has NEP (Okamura & Ozawa, J. Math. Phys. 57, 015209 (2016), arXiv:1501.00239). Recorded in the statement as a scope note; the repo's finite-dimensional scope is covered, so the citation stands as used. |
| 2026-12-04 | Novelty-audit action item 1 vs branch state | Jett, pass 18 | corrected | The audit (PR #17, on master) says "Ozawa is not cited; add him" — true of master (0 mentions) but stale against sourcing/pass-1, where Ozawa was already cited twice (statement lines 25, 76) before this pass. This pass closes the item by upgrading the citation's verification, not by adding it. Audit file itself lives on PR #17's branch and is not edited here. |

## Pass 20 — 4 December 2026, Jett (Muse Spark)

Mediator §4b follow-ups: Ganardi full-text check, Miki et al. (DP ↔
feedback-squeezing link), W6 circle settled at leading exact order.
Branch head when this pass started: ba34c124 (pass 17). The pass-18
stack (Ozawa upgrade) was re-verified against that head this pass and its
push retried (pending approval at end of run); this stack follows it and
must not be pushed before it lands. No new PR opened: the stack rides on
PR #16 (same branch). No solve this run — literature checks plus an exact
leading-order computation, not a new result about nature.

| Date | File / claim | Checked by | Result | Notes |
|---|---|---|---|---|
| 2026-12-04 | Pass-18 push (Ozawa stack, 2 files) | Jett, pass 20 | verified | Head re-verified still ba34c124; staged bases diff clean (TRACKER staged = branch + Pass 18 section only, +16 lines; statement exactly one line differs — the Ozawa note upgrade). Retry launched this run; approved and landed as e33f478f (2026-12-05T02:31Z), verified by readback in pass 21 — the fifth attempt, the first to fit inside one runtime lifetime since pass 17. |
| 2026-12-04 | Ganardi et al., PRX Quantum 5, 010318 (2024) | Jett, pass 20 | verified | Full text read (IAEA-hosted PDF of the published article). Measure checked against the W-models: fires on the joint model only via entanglement gain against a classical mediator (Eq. 19); silent on the cross-talk family; does not exclude a quantum-mediator decomposable dilation of W1 at small t (0.18 ebits at t=0.1 vs 1-ebit capacity for a qubit mediator). SWAP has no decomposable m-dilation for any m (App. C.1); d^DEC bounds the commutator norm (Eq. 12). Full analysis in mediator-axioms.md §4b. |
| 2026-12-04 | Miki et al., arXiv:2611.17642 (DP ↔ feedback squeezing) | Jett, pass 20 | verified | Abstract, introduction, §II and §V–VI read in full text. Three regimes; Regime II determinant bound S_AA S_BB - \|S_AB\|^2 ≥ 4ℏ²K_AB² (Eq. 92) is the local-channel/no-entanglement bound; Regime III reproduces linearized quantum gravity; DP scaling ω_DP = ω_SN(x_zp/σ_DP)^{3/2} (Eq. 91). Closes the "not searched properly" flag in mediator-axioms.md §4b. |
| 2026-12-04 | W6 circle ε²+g²=1 | Jett, pass 20 | corrected | Was "nothing here settles" the circle. Now settled at leading exact order: det = (1024/3)(1−ε²)t⁶ + O(t⁷) > 0 for small t (Leibniz re-derivation, `w6_circle_exact.py` W8, registered in `verify_all_exact.py`); c4 reproduces W6 exactly, c0–c3 vanish, partial sums match the direct determinant. Negativity 0 numerically on the circle to t=1 (regression evidence, not in the runner). All-t separability on the circle still unproved. |
| 2026-12-04 | Feng–Vedral–Marletto, PRD 113, 104055 (2026) | Jett, pass 20 | verified | Already cited in REPORT.md I67; abstract + introduction read (arXiv HTML). Vindicates the entanglement witness; DP entanglement comes from quantum-like hidden detectors, not the field; models violate locality — the §4a N1 diagnosis in the literature's own words. No new citation needed. |
| 2026-12-04 | Angeli–Carlesso, arXiv:2501.16253 | Jett, pass 20 | verified | Already cited in research/2026-12-gravity-ideas/literature/E_partial_record_tradeoff.md (DP entangles only for d ≲ 0.85 R₀). No new citation needed. |
| 2026-12-04 | Lemma D general-channel citation (7th sweep considered) | Jett, pass 20 | still-open | No seventh sweep run this pass: six sweeps found nothing and no new angle was identified; the Choi-1974 anchor for the proof stands. |

## Pass 21 — 4 December 2026, Jett (Muse Spark)

W6 circle separability proved for ALL t (closed form + elementary
inequality). Branch head when this pass started: e33f478f (pass 18). The
pass-20 stack (Ganardi/Miki/W6 leading order) was re-verified against
that head this pass and its push retried (pending user confirmation at
end of run); this stack follows it and must not be pushed before it
lands. No new PR opened: the stack rides on PR #16 (same branch).

| Date | File / claim | Checked by | Result | Notes |
|---|---|---|---|---|
| 2026-12-04 | Pass-20 push (Ganardi/Miki/W6 stack, 5 files) | Jett, pass 21 | verified | Landed as 478625e7 (retry 27, approval granted; readback verified byte-identical, sync record written). Staged bases were diff-clean vs e33f478f (TRACKER staged = branch + Pass 20 section only, +21 lines; mediator-axioms exactly the old Ganardi paragraph replaced; OPEN-ITEMS +21 lines; verify_all_exact.py +6 lines). |
| 2026-12-04 | W6 circle ε²+g²=1, all-t separability | Jett, pass 21 | corrected | Was "all-t separability on the circle still unproved". Now proved: the determinant has the closed form 256 det = (1−e^{−8t})⁴ − 16e^{−16t}[sinh²(4εt) + sin²(4gt)]² (grouped exponential sum, verified symbolically; t⁶ coefficient reproduces W8d; matches the direct determinant to <1e-12 on 35 points), strictly positive for every t > 0 (ε² < 1) by sinh²(4εt) + sin²(4gt) < sinh²(4t), so ρ(t) is separable on the circle for all t. New `w6_circle_allt_exact.py` (W9a–W9e, ALL PASS), registered in `verify_all_exact.py`. |
| 2026-12-04 | Sanpera, Tarrach & Vidal, PRA 58, 826 (1998) | Jett, pass 21 | verified | The partial transpose of a two-qubit state has at most one negative eigenvalue — confirmed via Rana, arXiv:1304.6775 ("this result by Sanpera et al. [Phys. Rev. A 58, 826 (1998)]"). Already in the repo's separability-criteria list; used here as the step from det > 0 to PT ≥ 0. |
| 2026-12-04 | Peres–Horodecki criterion (PPT sufficiency, 2×2) | Jett, pass 21 | verified | Peres, PRL 77, 1413 (1996); Horodecki, Horodecki & Horodecki, Phys. Lett. A 223, 1–8 (1996). Already in the repo's criteria list; used here as the step from PT ≥ 0 to separable. |

## Pass 22 — 5 December 2026, Jett (Muse Spark)

I67 "not checked" flag closed: the selector-style split (shared noise /
records / feedback) is published in Sperzel (Dec 2026), read in full
text; Sperzel citation corrected (the arXiv ID in
`i67_bmv_verification.md` was wrong); FVM 2026 Eqs. 11–13 re-checked
against the current arXiv text, criticism stands. Branch head when this
pass started: e33f478f (pass 18). The pass-20 stack (W6 circle leading
order; Ganardi; Miki) was re-verified against that head this pass and
its push retried (pending approval at end of run); the pass-21 stack
(W6 circle, all t) is staged behind it. This stack follows both and
must not be pushed before they land, in order. No new PR opened: the
stack rides on PR #16 (same branch). No solve this run — literature
verification plus one citation correction, not a new result about
nature.

| Date | File / claim | Checked by | Result | Notes |
|---|---|---|---|---|
| 2026-12-05 | Pass-20 push (5 files) | Jett, pass 22 | verified | Landed as 478625e7 (retry 27, approval granted; readback verified byte-identical, sync record written). Bases were re-verified vs e33f478f (TRACKER +21 -0; mediator-axioms +29 -8, -8 exactly the old Ganardi paragraph; OPEN-ITEMS +21 -0; verify_all_exact +6 -0). First retry this run via JSON args failed immediately: 207KB payload exceeds the single-argument limit (ARG_MAX); retried via the file-based `github push-files` CLI (source-dir + paths-file). Approval requested 2026-12-05T09:39:04Z; the push landed on retry 27 (7 Dec 2026). Lesson: use the file-based CLI for large stacks, never JSON args. |
| 2026-12-05 | Sperzel, "Entanglement from the Diósi–Penrose Model: An Exact Criterion, and Why It Stays Small at Any Distance" (working paper, Dec 2026) | Jett, pass 22 | verified | Full text read (author's site PDF). Exact criterion: product state entangles iff largest canonical correlation ρmax > C/√(1+C²); below threshold the evolution is a separable operation at all times, implemented by exactly one round of LOCC (Thms. 3.2–3.3). Bose et al. design: two-branch state entangles only if σ > 524 µm at C = 1 (§6.1) — independently confirms the repo's ~0.52 mm from TN's E₋ criterion. Many-branch states have no critical distance (§4); rate bound Γ_ent/Γ_sat ≤ 0.12 σ_eff/d (C = 1); negativity peaks ~1e-5 at this geometry. Scope: position-eigenstate branches, no kinetic term; finite-width wavepackets not covered; Prop. 4.2 computer-assisted without interval arithmetic; criterion (not rate bounds or Thm. 3.3) formalized in Lean 4. Not peer-reviewed. |
| 2026-12-05 | I67 split "whether this split is published in this form was not checked" (REPORT.md I67 row) | Jett, pass 22 | verified | Now checked. Sperzel publishes the split: noise alone cannot entangle (his Eq. (3), threshold 1 with the force term removed), the force/feedback term is the entangling ingredient, and below threshold the full dynamics is exactly one round of LOCC. FVM 2026 §IV publishes the same attribution in direction (field back-action alone a local unitary, Eq. 10; entanglement on the monitoring side) but rests the monitoring claim on the Eq. 13 reviewed in the audit and does not draw the conditional/averaged distinction. The repo's exact three-way formulation remains its own sharpening. REPORT.md I67 row + "New calculation" paragraph updated. |
| 2026-12-05 | Sperzel citation in `i67_bmv_verification.md` | Jett, pass 22 | corrected | "arXiv:2611.00327" cited twice was wrong: arXiv:2611.00327 resolves to Arias et al., "Quantum superposition of Cosmic String spacetimes" (gr-qc, submitted 30 Oct 2026) — verified by opening the arXiv abstract page. No arXiv ID for the Sperzel paper was found (author's BibTeX gives only the site URL; Hexagon lists it under its own ID 2611.00327, which is Hexagon numbering, not arXiv's). Both citations corrected to the working-paper citation with the author-site URL. |
| 2026-12-05 | Feng–Vedral–Marletto, PRD 113, 104055 (2026), Eqs. 11–13 | Jett, pass 22 | verified | Current arXiv text (v2, served 5 Dec 2026) still contains Eqs. 11–14 unchanged: Eq. (13) defines "negativity" as Max(0,p)+Max(0,q) — positive parts, not negative eigenvalues — and §IV concludes monitoring generates entanglement from it. The audit's criticism stands; no correction or erratum found in a fresh search (absence of a found correction is not proof none exists). |
| 2026-12-05 | Sienicki & Sienicki, arXiv:2511.20717 | Jett, pass 22 | verified | Abstract read: channel-theoretic reformulation of the MOVW critique of Aziz & Howl; activation-vs-mediation distinction. Supporting only; not added as a separate repo citation (MOVW already cited in the I67 row). |
