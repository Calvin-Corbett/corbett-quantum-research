# Corbett quantum research

Calvin Corbett's physics research notebook. It holds ideas, the math and code used to test them, and an honest record of what failed. Most of it was produced by Calvin directing AI models.

**Nothing here is peer reviewed.** No physicist has checked any of it. Treat every claim as unverified until someone with the relevant background looks at it. Most of the machinery comes from published work, and each project credits its sources.

## Projects

| When | Project | What it is | Where it stands |
|---|---|---|---|
| Aug 2026 | [The selector problem](selector-problem/README.md) | Whether anything outside standard quantum mechanics picks which measurement outcome happens. Working statement, verification scripts, draft Lean proofs | Two finite-dimensional claims with named open gaps; key witness is prior work (Beckman–Gottesman–Nielsen–Preskill) |
| Sep 2026 | [Research catalog](research/2026-09-catalog/README.md) | Audits, follow-up models and corrections to the selector work, plus [Calvin's idea catalog](research/2026-09-catalog/CALVIN_IDEAS.md) (I01–I28) | Archive; several earlier claims narrowed or retracted |
| Dec 2026 | [Spacetime-from-entanglement toy](research/2026-12-spacetime-toy/README.md) | Can entanglement fed back into the forces that create it build space? 26 numerical experiment scripts; ideas I29–I38, I42–I43 | Closed: only 1D survives, and the one 2D rescue came from graph rules, not entanglement. Rechecked at 16–24 particles (e23, e24): nothing changes with size. A matter defect leaves a local dent but no attraction (e25). Open questions in its [LITERATURE_OPEN.md](research/2026-12-spacetime-toy/LITERATURE_OPEN.md) |

## Layout

```
README.md                 this index
selector-problem/         August 2026 working statement, scripts, Lean drafts
  README.md               claims, attribution, how to run the suite
  selector-statement-v3.md / .pdf
  OPEN-ITEMS.md           known gaps, worst first
  STATUS_DELTA.md         exact-arithmetic verification pass
  verify_all_exact.py     runs the exact-arithmetic checks
  lean/                   draft Lean statements (do not compile yet)
research/
  2026-09-catalog/        September archive, audits, idea catalog I01–I28
  2026-12-spacetime-toy/  December toy: code/, results/, ideas I29–I38
```

New work goes in `research/YYYY-MM-<topic>/` with its own README covering what was tried, what failed, and prior work. Check the literature before starting: don't redo published work unless there is a reason to think it is wrong (see [CLAUDE.md](CLAUDE.md) for the full working rules). Ideas continue the numbering in the latest `CALVIN_IDEAS.md`.

## Running things

- Selector suite: `cd selector-problem && python verify_all_exact.py` (needs numpy, sympy, scipy; toqito optional)
- December toy: `cd research/2026-12-spacetime-toy/code && ./run_all.sh` (needs numpy, scipy)
- September catalog: see [REPRODUCING.md](research/2026-09-catalog/REPRODUCING.md)
