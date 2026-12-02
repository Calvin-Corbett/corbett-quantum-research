# What remains open — one page

Companion to *The Selector Problem, Working Statement v3*. Everything here
is either unproved, unverified, or unattempted. Ordered by how much damage
each could do.

> **Catalog update, 6 September 2026:** This list records the original repository status. The [new catalog](../research/2026-09-catalog/README.md) preserves subsequent work and corrections. In particular, “nothing has been done” in item 1 is now outdated: a [restricted finite-dimensional continuous-time construction](../research/2026-09-catalog/artifacts/selector-extension/flagged_semigroup_note.md) exists, without closing the general continuum gap. The blanket novelty assertion in item 7 is unsafe in light of [relevant prior models identified by the literature audit](../research/2026-09-catalog/artifacts/literature-audit/selector_literature_audit.md). The original text is retained below as history, not reaffirmed as current fact.

## 1. The continuum limit — unattempted, and the one that matters

Every theorem is finite-event and finite-dimensional. Every physically
serious collapse model is a continuous-time SDE in infinite dimensions,
where the distinction between a selection event and average dynamics
blurs. Our own triage: the independence results look continuum-robust,
the comb machinery and the reconstruction cascade look fragile. Nothing
has been done. **A physicist could end this project in an afternoon here,
and that would be a good outcome.**

## 2. Claim 1 is weaker than it sounds — the gap is named but not closed

With readability, every selector is a *conditioned dilation*. Tilloy–
Wiseman's class is *Bohmian-variable representations*. These are not shown
to be the same object. Until someone closes that step, Claim 1 is not the
iff v2 asserted, and the v3 wording should not be tightened back.

## 3. R2 is an assumption about nature and is not defended

R2 says a record can be read without disturbing the multi-time statistics.
It carries Claim 1 — without it the reconstruction does not run. A selector
leaving records that cannot be read without disturbance is simply outside
the theorem. No argument is offered that nature's selector, if any,
satisfies R2. The granularity clause in R1 is separately sketch-grade.

## 4. Whether the Claim 2 deployment is new — unknown

The channel is BGNP's E_wedge (§VI.B, quant-ph/0102043) and we claim
nothing about it. The claim is the *use*: importing a known causal-but-
not-localizable channel as an axiom-independence witness in a trajectory
axiomatization. Nobody with the relevant literature knowledge has looked.
This is the single cheapest thing a physicist could settle.

## 5. Lemma D — proved in-file; unitary case sourced, general-channel citation still open

*A channel whose restriction to a tensor factor is completely the identity
factorizes as Λ ⊗ id.* The proof is now written out in
`selector-problem/lemma-D-proof.md` (Choi-state proof for the
finite-dimensional case; a Heisenberg-picture / multiplicative-domain
version that runs dimension-free), with the hypothesis reading and the CNOT
caveat spelled out. Adjacent literature found December 2026: the
**unitary** case follows from Beckman–Gottesman–Nielsen–Preskill 2001,
Theorem 7 ("a bipartite unitary transformation is semicausal iff it is a
tensor product", Phys. Rev. A 64, 052309), via the A↔B-swapped reading —
see the proof file for the corollary. Eggeling–Schlingemann–Werner 2002
(semicausal ⟹ semilocalizable) is adjacent but does not imply the lemma.
What is still missing is a citation for the **general-channel** statement
— no published source found — and a machine check.
`lean/Corbett/LemmaD.lean` is still deliberately empty (see its header);
formalizing the Choi proof in Lean needs Choi-state machinery and is out of
scope for this pass.

## 6. Interactive completeness — quarantined conjecture

The last open conjecture in the classical-mediation characterization.
Neither proved nor refuted. Explicitly walled off; nothing depends on it.

## 7. Unbuilt model space — never attempted

The old blanket assertion that every existing collapse model has classical
shared control is unsafe: the September catalog literature audit (R03)
identifies relevant prior models with correlated-signal / shared-control
structure — Tilloy & Diósi (2016), Appendix A.3, and their 2017 paper,
Eqs. 6–9. The framework permits a class with *quantum* shared control;
whether that class is already covered by those models needs precise
translation into this project's resource and event definitions. Either
answer is a result. Needs no laboratory and no physicist.

## 8. Scope limits on what was verified this revision

- **Foliation result**: two regions, one event, probes one per site. The
  split into local parts is CM-1's sequential realization — the L-compliant
  one, but *a* decomposition. It tests order-of-parts invariance as a
  **proxy** for foliation invariance; no Lorentz transformation appears
  anywhere in it. **Not a covariance proof.**
- **Adversarial test of the witness**: shows the checks detect broken
  physics. It does not re-derive the theorem and cannot tell you the
  axioms are the right axioms.
- **Objectivity rebuild**: two branches, qubit fragments, N ≤ 4.
- The exact-arithmetic runner covers 8 scripts; the remaining originals
  are floating-point regression evidence only, never sabotage-tested. (An
  earlier version of this item said "six of the thirteen"; that count is
  not reconcilable with the STATUS_DELTA.md ledger and is withdrawn — the
  ledger there is authoritative.)

## 9. Standing methodological debt

The audit rule — every numeric gets a control — was shown this revision to
be **necessary but not sufficient**. A control can fire at the sampled
points and still be blind where it matters: the narrow foliation control
was checked only at probe bases Z and X, and the symbolic form of the
joint-cell difference it reports, −sin³(θ/2)·cos(θ/2)/4, vanishes at θ=0
and θ=π — both the Z basis, labels swapped at π — and is nonzero at X
(θ=π/2). Every check in this codebase that was validated only at sampled
parameter values inherits that doubt. None have been re-examined under the
stronger standard.

---

**Nothing above is a plan.** Work stopped here by decision, not because
these closed.
