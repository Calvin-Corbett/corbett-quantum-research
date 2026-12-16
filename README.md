# Corbett quantum research

Calvin Corbett’s physics research notebook. It holds ideas, the math and code used to test them, and an honest record of what failed. Most of it was produced by Calvin directing AI models.

**Nothing here is peer reviewed.** No physicist has checked any of it. Treat every claim as unverified until someone with the relevant background looks at it. Most of the machinery comes from published work, and each project credits its sources.

**[AI handoff and reproducible tools](research/2026-12-discovery-tools/README.md).** Frozen math and quantum research workers, archives, failed attempts and the first-click correction. The receiver discriminates states. It does not explain why one click occurs.

**Brute-force selector search, 16 Dec.** [Every outcome rule found](research/2026-12-16-brute-selector/README.md) is Bohm-type, superdeterministic or chance, and all are empirically equivalent. Brute force on Bell statistics is retired.

**Current research question.** What physical process makes one particular detector result occur in an individual run? The [one-click detector calculation](research/2026-12-outcome-selection/one-click-detector-and-record.md) builds an explicit candidate, derives its outcome frequencies, and tests when the click can become a stable record.

**Inverse design.** [Wire response optimizer and analytic limit](research/2026-12-inverse-wire/README.md) test which parameter combinations can match the published curves.

**Material comparison.** [Matching silver to gold](research/2026-12-material-transfer/README.md) tests two different changes that agree at one temperature and separate at others. Includes iron pressure and gravity controls.

**Solids.** [Iron and comparison materials](research/2026-12-solids/README.md) separate magnetic order, nuclear beats, spin lifetimes and electron coherence lengths.

**Experimental data.** [Seven source studies and reconstruction plots](research/2026-12-experiment-atlas/README.md) separate observed crossings from fitted and simulated curves.

**Predictability.** [First and sustained crossings](research/2026-12-predictability/README.md) differ. Equal RMS can hide different outcome probabilities.

**Stacked systems.** [Adding components](research/2026-12-stacked-systems/README.md) can restore visibility under shared noise in a model. No universal cutoff inferred.

**Reversal audit.** [Two-click reversal](research/2026-12-echo-audit/README.md) cannot identify collapse by itself. Ordinary randomized phases reproduce the proposed channel. See [known dephasing theory](https://arxiv.org/abs/0910.5364).

**Previous test.** [Two probes and a delayed random erasure](research/2026-12-11-gravitational-selector/random-probe-erasure.md) let the [previous hidden response](research/2026-12-11-gravitational-selector/weak-event-probe.md) survive either retained record at strength 0.7. Reading both rules out that fixed response. A modified response still fits. No hidden event has been identified.

## 1. NOVEL WORK AND IDEAS — Calvin’s original contributions only

Nothing in this section is someone else’s result. Results and work actually done here by Calvin directing AI, plus the novel ideas developed into projects. Anything that turns out to be prior art moves to §2 with a source.

| When | Project | Novel work | Where it stands |
|---|---|---|---|
| Aug 2026 | [The selector problem](selector-problem/README.md) | CM-1: every no-signaling box is realizable by sequential A<B reading, proved exactly in-file; the BGNP E∧ witness identified as the non-localizable operation; exact-arithmetic verification suite | Two finite-dimensional claims with named open gaps; key witness is prior work (Beckman–Gottesman–Nielsen–Preskill). Dec 2026 sourcing pass: the graded-recovery Part D result was retracted as vacuous by construction, the "13/13 sabotages" audit claim was corrected, and the Bott-index check was fixed — see selector-problem/OPEN-ITEMS.md. 3 Dec 2026: the discrete form of Claim 1's missing reverse direction checked via copy-and-freeze, so the gap reduces to the continuum limit (unreviewed; [copy-and-freeze.md](selector-problem/copy-and-freeze.md)) |
| 11 Dec 2026 | [Gravity, photons and the selector audit](research/2026-12-11-gravitational-selector/README.md) | Project-specific countermodels, actual-data consistency tests and CP drift fits using established quantum-information tools | No physical selector found. Central curves fail a shared-marginal test even with constant gain freedom; independent-dephasing and general event-mixture hypotheses have different bounds. [Calibration audit](research/2026-12-11-gravitational-selector/calibration-drift-and-selection-limits.md); no new confidence limit. |
| Dec 2026 | [Continuous outcome selection](research/2026-12-outcome-selection/README.md) | Conditional dephasing budget and a finite-time absorbing control with the same one-time channel | Constraint on a class of candidate mechanisms. The binary equality case uses a known first-passage law. |
| Sep 2026 | [Research catalog](research/2026-09-catalog/README.md) | Audits, follow-up models and corrections to the selector work | Archive; several earlier claims narrowed or retracted |
| Dec 2026 | [Spacetime-from-entanglement toy](research/2026-12-spacetime-toy/README.md) | 26 numerical experiment scripts testing whether entanglement fed back into the forces that create it can build space; GPU rerun at 16–24 particles; matter-defect test | Closed: only 1D survives, and the one 2D rescue came from graph rules, not entanglement. Rechecked at 16–24 particles (e23, e24): nothing changes with size. A matter defect leaves a local dent but no attraction (e25). Open questions in its [LITERATURE_OPEN.md](research/2026-12-spacetime-toy/LITERATURE_OPEN.md) |
| Dec 2026 | [Calvin's gravity ideas, I44–I71](research/2026-12-gravity-ideas/REPORT.md) | 28 ideas from one conversation, each checked against the literature and, where possible, computed (11 scripts). Includes a line-by-line comparison of the selector's "classical go-between" with the two-mass gravity-test papers (I67) | Killed: I50, I62, I64 and the literal forms of I45 and I59. Most others known or restatements. Open: I52, I67, I68. No novelty claimed |

## 2. STUFF PEOPLE ALREADY DID — prior art this repo builds on

Every known result the repo builds on or references, with its real source. Existing math lives here, cited — never re-derived in §1. Full citations are in each project’s README (§2 there); the pillars are:

- No-signaling boxes, PR box, Bell/CHSH/Tsirelson bounds, BGNP localizability — Barrett et al., PRA 71, 022101 (2005); Popescu & Rohrlich, Found. Phys. 24, 379 (1994); Bell (1964); Clauser et al. (1969); Cirel’son (1980); Beckman et al., PRA 64, 052309 (2001).
- Pilot-wave theory, Bell jump processes, entanglement distance, emergent spacetime — Bohm (1952); Bell (1984/1987); Cao, Carroll & Michalakis, PRD 95, 024031 (2017); Van Raamsdonk (2010); Maldacena & Susskind (2013); Page & Wootters (1983); Lieb & Robinson (1972); Coffman, Kundu & Wootters, PRA 61, 052306 (2000).
- Graphity / combinatorial quantum gravity — Konopka, Markopoulou & Severini (2008); Hamma et al. (2010); Wilkinson & Greentree (2014); Trugenberger (2017–2023).
- Coherence assistance, positive block matrices, asymmetry weights and tomography drift — Chitambar et al., PRL 116, 070402 (2016); Moslehian et al., Banach J. Math. Anal. 13, 726 (2019); Bu et al., PRA 97, 032342 (2018); van Enk and Blume-Kohout, NJP 15, 025024 (2013). Applications and exact references: [calibration audit](research/2026-12-11-gravitational-selector/calibration-drift-and-selection-limits.md).
- Gravity-entanglement tests, collapse models, retrocausality — Bose et al. (2017); Marletto & Vedral (2017); Diósi (1989); Penrose (1996); Price & Wharton (2015).

## 3. JUST IDEAS I HAVE — raw idea backlog, untested

Calvin’s idea catalog, numbering I01–I81 so far, continuing in the latest CALVIN_IDEAS.md:

- I01–I28: [research/2026-09-catalog/CALVIN_IDEAS.md](research/2026-09-catalog/CALVIN_IDEAS.md)
- I29–I43: [research/2026-12-spacetime-toy/CALVIN_IDEAS.md](research/2026-12-spacetime-toy/CALVIN_IDEAS.md)
- I44–I81: [research/2026-12-gravity-ideas/CALVIN_IDEAS.md](research/2026-12-gravity-ideas/CALVIN_IDEAS.md)

Ideas live here until they become projects; when one is developed, it moves to §1 with its results, and anything it turns out someone already did moves to §2 with a source. Ideas already developed: I10 (noise → toy N1/N2), I21/I22 (memory → toy M1/M2), I35 (light speed → toy speed-limit thread), I40 (dilution mechanism → DILUTION_DERIVATION.md, h = 0 limit, checked against simulation: exact without triangles, ~6% off on the 3×4 torus; see code/check_dilution_h0.py).

## Layout

```
README.md                 this index
TRACKER.md                running log of what AI has checked (verified / corrected / could-not-source / still-open)
AI_README.md              how AI interacts with this repo (sections, rules, tracker, approvals)
selector-problem/         August 2026 working statement, scripts, Lean drafts
  README.md               claims, attribution, how to run the suite
  selector-statement-v3.md / .pdf
  OPEN-ITEMS.md           known gaps, worst first
  STATUS_DELTA.md         exact-arithmetic verification pass
  lemma-D-proof.md        Lemma D proved in-file (Choi + Heisenberg versions); citation still open
  verify_all_exact.py     runs the exact-arithmetic checks
  lean/                   draft Lean statements (do not compile yet)
research/
  2026-09-catalog/        September archive, audits, idea catalog I01–I28
  2026-12-spacetime-toy/  December toy: code/, results/, ideas I29–I43, DILUTION_DERIVATION.md
  2026-12-gravity-ideas/  gravity ideas I44–I81: REPORT.md, code/, results/, literature/
```

New work goes in `research/YYYY-MM-<topic>/` with its own README covering what was tried, what failed, and prior work. Check the literature before starting: don't redo published work unless there is a reason to think it is wrong (see [CLAUDE.md](CLAUDE.md) for the full working rules). Ideas continue the numbering in the latest `CALVIN_IDEAS.md`.

## Running things

- Selector suite: `cd selector-problem && python verify_all_exact.py` (needs numpy, sympy, scipy; toqito optional)
- December toy: `cd research/2026-12-spacetime-toy/code && ./run_all.sh` (needs numpy, scipy)
- September catalog: see [REPRODUCING.md](research/2026-09-catalog/REPRODUCING.md)

