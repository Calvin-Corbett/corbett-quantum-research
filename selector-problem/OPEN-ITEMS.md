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

*Reality-check pass, 2 December 2026:* the continuum *machinery* exists — what is unattempted is the translation of this project's axioms into it. Hudson & Parthasarathy's quantum stochastic calculus gives unitary dilations of quantum dynamical semigroups (R. L. Hudson and K. R. Parthasarathy, "Quantum Itô's formula and stochastic evolutions", Commun. Math. Phys. 93, 301–323 (1984), DOI 10.1007/BF01258530; the 1986 follow-up states explicitly that these evolutions dilate quantum dynamical semigroups). Attal & Pautrat take the discrete repeated-interaction picture to the continuous limit and derive the quantum Langevin equation as the limit (S. Attal and Y. Pautrat, Ann. Henri Poincaré 7, 59–104 (2006), DOI 10.1007/s00023-005-0242-8, arXiv:math-ph/0311002). Continuous measurement theory (A. Barchielli and M. Gregoratti, Quantum Trajectories and Measurements in Continuous Time, Springer, 2009; H. M. Wiseman and G. J. Milburn, Quantum Measurement and Control, Cambridge Univ. Press, 2009) supplies the record-resolved conditional dynamics — the stochastic Schrödinger equation — as the continuum analog of a conditioned dilation, and Tilloy & Diósi (2016, 2017) build continuous-time collapse models on exactly that machinery. So "nothing has been done" now means: no one has translated R1/R2 and the event-locality conditions into continuous time and checked which of Claim 1, Claim 2, and the comb machinery survive. The triage above (independence robust, comb fragile) is still a conjecture, not a result. The restricted finite-dimensional continuous-time construction in the catalog (flagged_semigroup_note.md) is a first step in that translation, not a closure.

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

*Reality-check pass, 2 December 2026:* R2's physical content can now be named. R2 holds exactly when the record is encoded in an observable that is quantum-nondemolition for the dynamics in question — readable repeatedly without disturbing the statistics that matter (V. B. Braginsky, Y. I. Vorontsov, and K. S. Thorne, "Quantum nondemolition measurements", Science 209, 547–557 (1980), DOI 10.1126/science.209.4456.547). A readout of a generic observable disturbs conjugate observables, and multi-time statistics involve non-commuting observables at different times, so R2 is not a generic fact about nature — but it is a precise condition: the selector's records must live in a QND observable for the subsequent evolution. Whether nature's selector, if any, satisfies that condition is still undefended; what changed is that the condition itself is identified, so the gap is now a concrete question (which observable, and does it commute with the dynamics?) rather than an unnamed assumption.

## 4. Whether the Claim 2 deployment is new — unknown

The channel is BGNP's E_wedge (§VI.B, quant-ph/0102043) and we claim
nothing about it. The claim is the *use*: importing a known causal-but-
not-localizable channel as an axiom-independence witness in a trajectory
axiomatization. Nobody with the relevant literature knowledge has looked.
This is the single cheapest thing a physicist could settle. *Reality-check pass, 2 December 2026:* a targeted literature search found no prior deployment of BGNP's E_wedge — or any causal-but-not-localizable channel — as an axiom-independence witness in a trajectory axiomatization. Status remains "unknown", not "verified new"; the search narrows the question but does not settle it.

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
scope for this pass. *Reality-check pass, 2 December 2026 — citation sweep #4:* no general-channel citation found in a fourth targeted search. Adjacent, not implying: Mestoudjian, Wilson, Vanrietvelde & Arrighi, "Picturing causality and localisability on non-factor subsystems" (arXiv:2511.09494), prove a causal decomposition for one-way-signalling channels between general subsystems — the semicausal neighborhood again, not the identity-marginal factorization. General-channel citation still open.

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
translation into this project's resource and event definitions. Either answer is a result. Needs no laboratory and no physicist.

*Reality-check pass, 2 December 2026 — translation done, in full text:* Tilloy & Diósi (2016), App. A.3, and Tilloy & Diósi (2017), Eqs. 6–9, translated into this project's definitions:

- **Realized system:** the matter plus the classical Newtonian field Φ — the shared control.
- **Auxiliary resource:** the hidden detectors/probes, initially entangled across spacetime points (non-diagonal monitoring kernel γ⁻¹; 2016 App. A.3: "initially entangled probes in the repeated interaction picture"; 2017: "the deviation of the kernel from a Dirac delta encodes the entanglement of the fictitious detectors").
- **Accessible records:** the classical signal field ϱ_t(x) = ⟨ϱ̂(x)⟩_t + δϱ_t(x) (2017 Eq. 6) — a c-number stochastic field. The record is classical.
- **Verdict: Tilloy & Diósi do NOT construct the framework's quantum-shared-control class.** The shared control (Φ, sourced by the classical signal) is classical by construction — that is the point of semiclassical gravity. The quantum entanglement lives in the auxiliary probes, which are measured (consumed) to produce the classical signal, and the probes are explicitly "fictitious" representation devices. So the old blanket claim ("nobody has constructed anything in this direction") is doubly dead, but the specific open question survives in sharpened form: is there a model where the mediator *stays* quantum — probes not measured, their quantum state carrying the correlation, records read only later or never? No such model was found in this pass. The test that would distinguish it from Tilloy–Diósi's class is the audit's §2 point: a record-resolved instrument whose conditional dynamics cannot be reproduced by any classically-correlated-signal model. These are Newtonian models; the relativistic/spacelike conditions of the selector framework are untouched by them.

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
