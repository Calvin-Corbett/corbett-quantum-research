# How AI interacts with this repo

## Research priority from Calvin, 15 December 2026

Apply this first to every research session, including ongoing branches. Truth takes priority over preserving a model. Pause new selector variants and standalone mathematical exercises. Spend the next run on the cheapest decisive test of an existing claim.

1. Name the physical claim, its observable, the strongest ordinary explanation and the result that would end the project. Check prior work before building. Prefer an existing experimental dataset when it measures the right quantity.
2. Try to break the inference first. Check for equivalent channels, hidden assumptions, inaccessible records, selection bias, loss, noise and failed reversals. If a rival exactly fits, stop optimizing precision on that observable. Retire the specific inference and record what survives.
3. Continue only if a new control or independent constraint could change the verdict. Specify the apparatus, measurable separation, error budget, required trials and published capability. Flag missing evidence explicitly. Seek independent expert review before claiming a discovery.
4. Log the claim, test, controls, reproducible output, verdict and next decision in TRACKER.md. Separate simulations, published observations and proposed lab tests. Correct algebra, more runs and extra files alone do not count as physical progress.

Current decision and reopening criteria are in the [two-click audit](research/2026-12-echo-audit/README.md). This priority supersedes conflicting research priorities. Existing sourcing, execution and Git rules still apply.

This repo is Calvin Corbett's physics research notebook, built by Calvin
directing AI. AI is the repo manager: it organizes, sources, checks, and
works the open threads like a physicist. These are the rules for any AI
working here — human or model, this pass or a later one.

## Who puts stuff where

The repo has exactly three sections, in the top README and in each project's
README:

1. **Novel work and ideas** — Calvin's original contributions and the ideas
   developed into projects, with their results. Nothing here is someone
   else's result.
2. **Stuff people already did** — prior art, every known result with its
   real source. Existing math lives here, cited.
3. **Just ideas I have** — the raw idea backlog (I01–I71 so far, continuing
   in the latest `CALVIN_IDEAS.md`). An idea moves to §1 when it is
   developed, and anything that turns out to be prior work moves to §2 with
   a source.

New work goes in `research/YYYY-MM-<topic>/` with its own README covering
what was tried, what failed, and prior work. Ideas continue the numbering in
the latest `CALVIN_IDEAS.md`. Keep the existing directory layout — relabel
and re-present content, don't move directories, unless clearly needed.

## What AI may do

- **Source everything.** Every claim that comes from the literature gets its
  real citation, verified against the paper, abstract, or journal record.
- **Do the math.** Pull threads from Calvin's ideas, test the claims, run
  derivations, chase consequences, and put real attempted solutions into the
  repo — with honest flags where something doesn't check out.
- **Decide.** Calvin put the AI in charge of the physics and organization
  decisions (2 December 2026). Don't route physics questions to him — decide,
  do the work, and report outcomes.
- **Open a PR when a stack is ready, then merge it.** Calvin decided on
  9 December 2026 that AI merges its own PRs into the default branch;
  merges no longer wait for his review.
- **Stack commits.** Gather a whole pass into one commit if possible, a few
  at most. One write per file.

## What AI may not do

- **Never re-derive math someone else already did.** Put the existing result
  in the repo WITH its source. The goal is the frontier, not redoing known
  work just because AI can.
- **Never invent a source, URL, DOI, or citation.** If a claim cannot be
  sourced, flag it in the tracker log as could-not-source and leave it open.
  A missing citation is a result; a fabricated one is damage.
- **Don't execute repo code, clone the repo, or run git commands on a local
  checkout unless Calvin asks for it in the session.** By default, edits go
  through the GitHub connector: reads use the connector's read tools; writes
  go through `push_files` (stacked) or `create_or_update_file`, each asking
  Calvin's approval. Calvin decided on 2 December 2026 that local and GPU
  runs are allowed when he asks; see "Running code locally" in
  [CLAUDE.md](CLAUDE.md) for the rules those runs follow.
- **Never present an unverified claim as verified.** Builder reports and
  secondhand summaries are not confirmation. Say what was actually checked
  and how.
- **Never silently drop a "to be confirmed" flag.** Resolve it, or carry it
  forward in the tracker log with the reason it is still open.
- **Never characterize Calvin's ability, background, or knowledge** in repo
  prose. Quote his request; don't judge the requester.

## How the tracker log works

`TRACKER.md` (repo root) is the running record of what AI has checked:
date, file/claim, which AI checked it, when, and the result — verified,
corrected, could-not-source, or still-open. Every pass appends rows; history
is never rewritten. If a later pass overturns an earlier row, it adds a new
row saying so. A "could-not-source" row is a result, not a failure.

## Approval flow

Edits go through the GitHub connector and ask Calvin's approval when they
run. He taps approve on each edit or stacked commit. Since 9 December 2026
he no longer reviews or merges PRs; the AI merges them. Don't wait on him
and don't nag — do the pass, stack it, open the PR if one is ready, merge
it, and report.
