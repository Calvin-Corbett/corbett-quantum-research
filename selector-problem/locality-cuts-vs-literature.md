# The three locality cuts (L, H, C′) against the published classes

3 December 2026 (Claude, novelty audit follow-up). **A proposed map, to be attacked.** It was
written from the one-line definitions in `selector-statement-v3.md` §A6, not from the proofs. Where
the formal definitions differ from those one-liners, this file is wrong.

## Why this file exists

An expert reading "event locality decomposed into three independent cuts" will ask how that relates
to the classification that already exists. That mapping was not written down anywhere in the repo.

## What is already published

- **Channel classes on two regions** (Beckman, Gottesman, Nielsen & Preskill, PRA 64, 052309
  (2001); Eggeling, Schlingemann & Werner, EPL 57, 782 (2002)): *local* (a product of channels) ⊂
  *localizable* (local operations plus a shared entangled ancilla, no communication) ⊂ *causal*
  (no signaling either way). Semicausal = semilocalizable. E∧ is causal and not localizable.
- **Resource versions** *(terms from memory; standard in the nonlocality literature)*: LO (local
  operations) ⊂ LOSR (plus shared randomness) ⊂ LOSE (plus shared entanglement) = localizable.
- **Memory across time steps**: the process-tensor Markov condition. Pollock, Rodríguez-Rosario,
  Frauenheim, Paternostro & Modi, "Operational Markov condition for quantum processes",
  PRL 120, 040405 (2018), arXiv:1801.09811; framework in arXiv:1512.00589. (Titles verified by
  search; not read this pass.)

## The proposed map

| Cut (statement §A6) | Lives at the level of | Nearest published notion | What differs |
|---|---|---|---|
| **L**, branch-local action: every branch update acts by an operator local to the event's one region | each branch (Kraus operator) of an instrument | *Local* operations in BGNP's sense, required branch by branch | BGNP classify the **averaged channel**. L constrains the **individual branches**. An instrument can have a causal, even local, average and non-local branches. |
| **H**, history-independence: an event's conditional-average channel is the same along every history | the multi-time process | The operational (process-tensor) Markov condition of Pollock et al. | To check: Pollock et al. require no dependence on any earlier *intervention*; H is stated for realized *histories of selections*. These may or may not coincide. |
| **C′**, control triviality: no exogenous classical or quantum control correlates distinct events | the shared resource | The step from LOSE / LOSR down to LO: no shared entanglement, no shared randomness | BGNP's "localizable" *allows* the shared ancilla that C′ forbids. |

## Two consequences that can be checked

1. **L and C′ together put the average channel in BGNP's smallest class.** If every branch is local
   to one region and nothing correlates the regions, a two-region event's average is a product of
   local channels: local ⊂ localizable ⊂ causal. So A6 is strictly stronger than "the average is
   localizable".
2. **E∧ fails L and nothing else on the channel side.** Its average is causal. It is not
   localizable, so no choice of local branches with any shared resource reproduces it. This is why
   it works as the Claim 2 witness, and it is entirely BGNP's result.

## What this says about novelty

- The classes on the right are all published. The repo's cuts are those notions moved from the
  averaged channel to the branch level of a trajectory theory, plus a Markov-type condition.
- So "three independent cuts" is best described to an outsider as: *branch-level locality, process
  Markovianity, and no shared resource*. Said that way, an expert can judge it in a minute.
- Whether moving them to the branch level yields anything the channel-level classification does not
  is the open question. The independence proofs are the only candidates for content.

## To do

- Check the map against the formal definitions and the independence proofs.
- Decide whether H is exactly the Pollock et al. condition restricted to selection histories.
