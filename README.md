# The Selector Problem

**December 2026:** [Spacetime-from-entanglement toy and numerical runs](research/2026-12-spacetime-toy/README.md) (only a 1D space survives; nothing new predicted).

**September 2026 research archive:** [Findings and branch index](research/2026-09-catalog/README.md) · [Calvin’s idea catalog](research/2026-09-catalog/CALVIN_IDEAS.md) · [AI pattern-search proposal](research/2026-09-catalog/AI_PATTERN_SEARCH.md). Includes later audits, unsuccessful models, code and recorded results. The original statement below is historical; later notes do not constitute a solution of measurement.

**Two claims, in three sentences.** Under a stated set of operational axioms plus a "readability" condition, every mechanism that could select a definite outcome from a quantum measurement turns out to be mathematically equivalent to ordinary quantum mechanics with hidden quantum parts — not something stranger (Claim 1). Those same axioms, even with readability, do not force outcome-selection events to be local: a specific channel is readable, no-signaling, and still has no local implementation (Claim 2). Both are finite-dimensional mathematical results with named open gaps, not verified physical theories — see [OPEN-ITEMS.md](OPEN-ITEMS.md).

**This work is unreviewed.** No physicist has checked any of it. It was produced by one person directing an AI. Treat every claim here as unverified until someone with the relevant background looks at it.

**Almost none of the machinery is original.** The Claim 2 witness is not a new construction — it is E_wedge, from Beckman, Gottesman, Nielsen and Preskill, section VI.B of [quant-ph/0102043](https://arxiv.org/abs/quant-ph/0102043) (PRA 64, 052309, 2001). Their paper supplies the channel, the non-localizability proof via the Tsirelson bound, and an implementation this project's own constructions resemble. This project's contribution, if any, is only the deployment of that channel as an axiom-independence witness. The ghost/selector constructions behind Claim 1 are Diósi's. Full attribution is in the statement below.

---

## Read next

- [selector-statement-v3.md](selector-statement-v3.md) — the working statement itself, including what has already been retracted (§2) and full derivations
- [OPEN-ITEMS.md](OPEN-ITEMS.md) — everything unproved, unverified, or unattempted, ordered by how much damage each gap could do
- [STATUS_DELTA.md](STATUS_DELTA.md) — the exact-arithmetic verification pass: which results moved from float regression to symbolic/exact proof, and the defects that pass found in the original scripts

## Running the verification suite

The scripts are independent — each one checks a single result and prints its own pass/fail. `verify_all_exact.py` runs the exact-arithmetic subset and prints a summary table.

```bash
pip install numpy sympy scipy toqito
python verify_all_exact.py
```

`toqito` is used only as an independent cross-check in one script (`cm2_separability_exact.py`) and is optional — that check is skipped, not faked, if it isn't installed.

Individual scripts can be run directly, e.g. `python ns_polytope.py` or `python cm2_separability_exact.py`.

## Lean

`lean/` contains draft Lean statements for two of the results (`AD1Prime.lean`, `LemmaD.lean`). Neither compiles yet — see the status table in STATUS_DELTA.md.
