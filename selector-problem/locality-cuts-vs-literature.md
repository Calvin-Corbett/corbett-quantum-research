# The three locality cuts (L, H, C′) against the published classes

3 December 2026 (Claude, novelty audit follow-up). **Checked 3 December 2026 (Jett, pass 15) —
see "What was checked" at the end.** The draft was written from the one-line definitions in
`selector-statement-v3.md` §A6, not from the proofs. Where the formal definitions differ from those
one-liners, this file is wrong. Provenance: drafted on PR #17's branch (claude/novelty-audit) as
audit change #2; checked version brought onto the working branch here.

## Why this file exists

An expert reading "event locality decomposed into three independent cuts" will ask how that relates
to the classification that already exists. That mapping was not written down anywhere in the repo.

## What is already published

- **Channel classes on two regions** (Beckman, Gottesman, Nielsen & Preskill, PRA 64, 052309
  (2001); Eggeling, Schlingemann & Werner, EPL 57, 782 (2002)): *local* (a product of channels) ⊂
  *localizable* (local operations plus a shared entangled ancilla, no communication) ⊂ *causal*
  (no signaling either way). Semicausal = semilocalizable. E∧ is causal and not localizable.
- **Resource versions**: LO (local operations) ⊂ LOSR (plus shared randomness) ⊂ LOSE (plus
  shared entanglement) = localizable. LOSR is defined in Buscemi, "All entangled quantum states are
  nonlocal", *Phys. Rev. Lett.* 108, 200401 (2012), DOI 10.1103/PhysRevLett.108.200401
  (arXiv:1106.6095). LOSE is defined as a resource theory in Schmid, Selby, Wolfe & Spekkens,
  "Postquantum common-cause channels: the resource theory of local operations and shared
  entanglement", arXiv:2004.06133. (Both pinned 3 December 2026, pass 15; the draft had them
  "from memory".)
- **Memory across time steps**: the process-tensor Markov condition. Pollock, Rodríguez-Rosario,
  Frauenheim, Paternostro & Modi, "Operational Markov condition for quantum processes",
  PRL 120, 040405 (2018), arXiv:1801.09811; framework in Pollock et al., *Phys. Rev. A* 97,
  012127 (2018), arXiv:1512.00589. (Verified 3 December 2026, pass 15: title, authors, venue,
  DOI 10.1103/PhysRevLett.120.040405; definition read.)

## The proposed map

| Cut (statement §A6) | Lives at the level of | Nearest published notion | What differs |
|---|---|---|---|
| **L**, branch-local action: every branch update acts by an operator local to the event's one region | each branch (Kraus operator) of an instrument | *Local* operations in BGNP's sense, required branch by branch | BGNP classify the **averaged channel**. L constrains the **individual branches**. An instrument can have a causal, even local, average and non-local branches. *Checked (pass 15): true, by explicit construction — the completely depolarizing channel D_A ⊗ D_B is a product channel, yet its Choi state is ∝ I, so any orthonormal basis of the doubled space gives a Kraus decomposition; choosing a basis of vectors maximally entangled across the (A_out A_in)\|(B_out B_in) cut gives branches whose Kraus operators are maximally non-local across A\|B while the average stays a product channel.* |
| **H**, history-independence: an event's conditional-average channel is the same along every history | the multi-time process | The operational (process-tensor) Markov condition of Pollock et al. | *Checked (pass 15): not equal as stated — the gap is real.* Pollock et al.'s definition requires that after a causal break at step k, the later state depend only on the fresh input state, **for all** earlier control operations A_{k-1:0} and all measurements at the break. H is stated for realized *histories of selections*: it fixes the interventions (the selection events as they happened) and varies only the realized outcomes. H is therefore a restriction of Pollock's condition to selection histories, not shown equal to it. Whether the restriction matters is the open question. |
| **C′**, control triviality: no exogenous classical or quantum control correlates distinct events | the shared resource | The step from LOSE / LOSR down to LO: no shared entanglement, no shared randomness | BGNP's "localizable" *allows* the shared ancilla that C′ forbids. |

## Two consequences that can be checked

1. **L and C′ together put the average channel in BGNP's smallest class.** If every branch is local
   to one region and nothing correlates the regions, a two-region event's average is a product of
   local channels: local ⊂ localizable ⊂ causal. So A6 is strictly stronger than "the average is
   localizable". *Checked (pass 15): this needs C′ to forbid the shared branch label itself.* With a
   shared branch index k, L alone gives only a separable (LOSR) average, Σ_k (A_k ⊗ B_k)·(A_k† ⊗
   B_k†), which can correlate the regions — e.g. branches X⊗I and I⊗X average to a channel that
   correlates |00⟩. The product form needs the branch choices to be independent per region, which
   is what "nothing correlates the regions" has to mean here.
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

## What was checked (3 December 2026, Jett, pass 15)

- Pollock et al. 2018 verified (PRL 120, 040405; framework PRA 97, 012127); definition read:
  the H row's "To check" is confirmed as a real gap — H is a restriction of Pollock's condition,
  not shown equal (see the H row).
- LOSR pinned to Buscemi 2012 (PRL 108, 200401); LOSE pinned to Schmid et al. (arXiv:2004.06133).
  The "terms from memory" flag is closed.
- L row's "local average, non-local branches" claim verified by the depolarizing-channel
  construction (see the L row).
- Consequence 1 clarified: it needs C′ to forbid the shared branch label; without that, L alone
  gives only a separable (LOSR) average.
- Consequence 2 stands on BGNP (verified in the repo, pass 3): E∧ is causal, not localizable, so
  no local-branch instrument with any shared resource reproduces it.

## To do

- Check the map against the formal definitions in `selector-statement-v3.md` §A6 and the
  independence proofs (not done — this file was still written from the one-liners).
- Decide whether H is exactly the Pollock et al. condition restricted to selection histories —
  i.e. whether varying the interventions, as Pollock does, ever changes anything H cannot see.

