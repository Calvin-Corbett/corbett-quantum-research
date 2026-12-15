# Working rules for AI models in this repo

## Research priority from Calvin, 15 December 2026

Apply this first to every research session, including ongoing branches. Truth takes priority over preserving a model. Pause new selector variants and standalone mathematical exercises. Spend the next run on the cheapest decisive test of an existing claim.

1. Name the physical claim, its observable, the strongest ordinary explanation and the result that would end the project. Check prior work before building. Prefer an existing experimental dataset when it measures the right quantity.
2. Try to break the inference first. Check for equivalent channels, hidden assumptions, inaccessible records, selection bias, loss, noise and failed reversals. If a rival exactly fits, stop optimizing precision on that observable. Retire the specific inference and record what survives.
3. Continue only if a new control or independent constraint could change the verdict. Specify the apparatus, measurable separation, error budget, required trials and published capability. Flag missing evidence explicitly. Seek independent expert review before claiming a discovery.
4. Log the claim, test, controls, reproducible output, verdict and next decision in TRACKER.md. Separate simulations, published observations and proposed lab tests. Correct algebra, more runs and extra files alone do not count as physical progress.

Current decision and reopening criteria are in the [two-click audit](research/2026-12-echo-audit/README.md). This priority supersedes conflicting research priorities. Existing sourcing, execution and Git rules still apply.

Calvin directs most of this work through AI models. These rules apply to every session.

A fuller rulebook, `AI_README.md`, is proposed in PR #5. It overlaps these rules.

## Running code locally

**Decided by Calvin, 2 December 2026:** AI may clone the repo and run its code locally, including GPU
runs, when Calvin asks for it in the session. This overrides the "never run repo code / no local
checkout" line in `AI_README.md` (PR #5). Without such a request, default to reading and editing only.
Local runs still follow the rules below: a new branch, a PR, raw output saved in `results/`, and each
script added to `run_all.sh` so the run can be reproduced.

## Work at the frontier, don't redo published work

- **Check the literature before building or running anything new.** Search for the model and the
  question first (arXiv, Semantic Scholar). If it is already answered, cite it and either move on or
  design a variant that goes past it.
- **Only re-derive or re-simulate a published result when there is a concrete reason to think it
  could be wrong**, and say what that reason is.
- Re-checking this repo's *own* earlier claims (regression gates, larger sizes, more seeds) is fine:
  those are not in the literature.
- If a result turns out to be known, say so plainly in the README and credit the source.

Example: e24 (quantum links) turned out to be close to Hamma, Markopoulou et al., "A quantum
Bose-Hubbard model with evolving graph as toy model for emergent spacetime" (arXiv:0911.5075), which
already reports matter-geometry entanglement and discusses gravitational-attraction analogues. A search
first would have pointed the work at what that paper leaves open.

## Evidence

- Every claim needs a control or a seed count. One good run is luck until repeated.
- If a result kills an idea, say so plainly at the top.
- Don't claim novelty.

## Git

- Work on a new branch, never directly on `master`, and open a pull request.
- **Decided by Calvin, 9 December 2026:** the AI merges pull requests itself. Calvin no longer
  reviews and merges each one. This replaces the old "Calvin reviews and merges" rule.
