# Lean formalization -- Corbett theorem project

## Status: UNCOMPILED

There was no Lean toolchain in the environment where these files were
written. **Nothing here has been checked by the Lean kernel.** Treat the
contents as proof sketches written in Lean syntax until `lake build`
succeeds, and record them in the gap ledger that way. A file that has not
compiled is not a machine check, and the distinction is the whole reason
the Lean targets were chosen.

| module | target | status |
|---|---|---|
| `Corbett/AD1Prime.lean` | AD-1, AD-1' (E1, E2, E3) | statements written, proofs drafted, **unverified** |
| `Corbett/LemmaD.lean` | Lemma D | **not started** -- statement not available, see file header |

## To build

Install elan, then from this directory:

    lake update
    lake exe cache get
    lake build

`lean-toolchain` currently pins `leanprover/lean4:v4.24.0`. That pin was
chosen without a Mathlib revision to check it against, so expect
`lake update` to want a different one; take whatever Mathlib's own
`lean-toolchain` specifies at the revision that gets resolved, and update
both together. Mismatched toolchain and Mathlib revision is the single
most common cause of a build that fails before reaching any of this code.

## What AD1Prime.lean establishes

`run_congr` / `run_apply_congr`
  AD-1. Strategies agreeing along the realized branch assign that branch
  the same probability. The counterfactual entries of an adaptive strategy
  are inert. This is C2 in `adaptive_reduction.py`.

`runJoint_apply`
  AD-1' E2, the independence certificate. The joint law of (coin, history)
  factorizes as mu(c) times the deterministic-strategy law, so
  conditioning on the coin returns exactly the deterministic prediction.

`runRand_apply`, `runRand_congr_hardcoded`
  AD-1' E1, the reduction identity, in both mixture and hard-coded form.

`A0Violation.conditional_ne_blind_account`
  E3. A coin-reading kernel breaks the conclusion, so A0 is load-bearing
  rather than decorative.

## Where axiom A0 lives

In the type. The kernel is declared

    K : Inst -> List O -> PMF O

taking the instrument actually applied and the realized history, with no
coin argument and no strategy argument. A kernel that reads the
experimenter's coin does not typecheck as a `K`; it needs the extra
argument given to `BadKernel`. In the Python scripts the same constraint
is expressed by writing a lambda that ignores its arguments and trusting
the reader to notice.
