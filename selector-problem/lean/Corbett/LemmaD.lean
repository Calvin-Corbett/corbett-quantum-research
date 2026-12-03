/-
  Lemma D -- PLACEHOLDER. The statement is not yet transcribed.

  STATUS: NOT STARTED. This file deliberately contains no theorem.

  UPDATE (Dec 2026): the informal proof is now written in
  `selector-problem/lemma-D-proof.md` (Choi-state proof for the
  finite-dimensional case, plus a Heisenberg-picture / multiplicative-domain
  version that runs dimension-free). Items 1-3 above are answered there;
  item 4 (the setting decision) still stands - the proof is about channels
  on Hilbert space, so the Mathlib cost note still applies. This file stays
  empty until someone formalizes that proof; do not write a theorem here
  from memory of it.

  Why it is empty rather than guessed
  -----------------------------------
  Lemma D is identified in the work order as the only PROVED result in the
  project carrying neither a citation nor a machine check. That is exactly
  the situation in which inventing a plausible-looking formal statement is
  worse than leaving a gap: a Lean file that compiles but formalizes the
  wrong proposition converts an acknowledged hole into a hidden one, and
  the ledger would then record a machine check that does not back the
  claim the paper makes.

  The statement of Lemma D lives in the source document, which was not
  present in this working directory (only the 13 scripts were). Nothing in
  the scripts references it: a grep for "Lemma D" across all Python files
  returns nothing, so it cannot be reconstructed from the code either.

  What is needed to fill this in
  ------------------------------
  1. The verbatim statement of Lemma D, with every quantifier explicit.
  2. Its hypotheses, separated into those actually used in the proof and
     those inherited from the surrounding section. The Lean version should
     take only the former; anything else weakens the result silently.
  3. The informal proof, so the formalization can be checked to follow the
     same route rather than an accidentally easier one.
  4. Whether it is a statement about probability kernels (in which case it
     joins AD1Prime.lean in the PMF setting), about operators on a Hilbert
     space (which needs a different and much heavier Mathlib import set),
     or about the axiom system as syntax.

  Item 4 decides tractability. AD-1' was flagged as tractable precisely
  because it is measure theory rather than quantum; if Lemma D turns out
  to quantify over states or channels, the Mathlib cost is a different
  order of magnitude and that should be re-scoped before starting.
-/

namespace Corbett

-- Intentionally empty. See the header before adding anything here.

end Corbett
