# Is Kent (2017) a selector under A0–A5+R?

Examination pass, 2 December 2026 (Jett, pass 6). Kent read in full text
(arXiv:1608.04805v3; *Phys. Rev. A* 96, 062121 (2017)). Companion to
OPEN-ITEMS.md item 2 and to claim1-tw-comparison.md. This file settles the
candidate-separator question for Kent; it does not close the reverse
inclusion.

## Kent's construction, as written

Kent supplements quantum theory with beables — local variables at each
spacetime point — defined from a single global draw:

- The theory postulates a **final boundary condition**: a (fictitious,
  hypothetical) measurement of the late-time electromagnetic field — a
  distribution D of photodetection clicks on an asymptotically late
  spacelike surface. "Only one branch is realised, chosen randomly via
  the Born rule applied to these late time measurements" (§VI).
- The beable at a spacetime point x is a **conditional expectation value**
  ⟨A_x⟩_D of a local operator (Kent suggests the stress-energy tensor
  components T_μν(x); the charge 4-current J_μ(x) is another candidate),
  conditioned on the portion of D **outside the future light cone of x**
  (§II.1.1, §VI). The restriction is the point: the beable at x does not
  depend on what happens in x's own future.
- "The branching structure in our approach is most naturally described in
  terms of evolving expectation value beables, rather than (for example)
  sequences of orthogonal projective measurements" (§VI). There are no
  selection events and no sequence of collapses.
- The beables "do not follow local equations of motion" (§I). The theory
  is a one-world, Lorentz-covariant realist completion: the whole history
  is fixed at once by D.
- The late-time measurements are **fictitious** — a postulate, not an
  experiment anyone performs (Kent 2015, *Phil. Trans. R. Soc. A* 373,
  20140241, is the postulates paper; Kent 2017 §VI calls them "fictitious
  late time measurements" and "hypothetical asymptotically late time
  measurements").

Secondary literature confirms this reading: Butterfield & Marsh,
"Non-locality and quasiclassical reality in Kent's formulation of
relativistic quantum theory", *J. Phys.: Conf. Ser.* 1275, 012002 (2019),
DOI 10.1088/1742-6596/1275/1/012002, arXiv:1902.01294: "postulate a final
boundary condition... Nature selects this final boundary condition with
the orthodox late-time Born probability; and this defines the probability
space of events." Marsh, "Depictions of quantum reality in Kent's
interpretation of quantum theory", arXiv:1811.08950 (2018), is an
introductory exposition (ABL-rule derivation, toy models). Neither
critical paper addresses free choice or the selector question; the axiom
verdicts below are this pass's translation, not Kent's or his critics'
claims. Kent 2017 itself contains no discussion of free choice or
retrocausation (verified: neither term appears in the paper).

## Translation into the framework, axiom by axiom

**Structural mismatch, before the axioms.** A trajectory theory in the
repo's sense assigns a stochastic process of realized quantum states,
punctuated by selection events, with interventions as exogenous inputs.
Kent's theory has none of that: no selection events, no realized quantum
state at a time, no interventions as inputs. One global draw D fixes a
field of conditional expectations for all of spacetime at once. Kent's
theory is not a trajectory theory in the repo's sense at all — it is a
whole-history theory. The axiom verdicts below are therefore about the
closest translation, not about a theory that fits the framework's shape.

**A0 Free choice — FAILS.** A0 requires instrument choices — including
entire adaptive strategy trees fixed before the run — to be statistically
independent of the theory's noise and initial conditions. In Kent, the
theory's randomness is the single draw D, and an instrument choice is
itself a beable: the apparatus pointer's position is mass/energy density
in a region, i.e. ⟨T_μν⟩_D at that location — a function of D. A
non-constant function of the noise is not independent of it. The
dependence runs both ways: choices shape the unitary evolution and hence
the distribution P(D), while the realized choice is determined by D. In
the repo's modeling terms, Kent has no exogenous variables except the
initial state |ψ₀⟩ and D; instrument choices are endogenous to D. A0 as
stated cannot hold.

**A5 No retrocausation — FAILS under the natural translation.** A5: "The
kernel does not depend on instruments not yet applied." The beable at a
point x at time t is defined by conditioning on photodetection outcomes
realized at late time T ≫ t — measurements not yet performed at time t.
Kent's restriction (condition only on clicks outside x's future light
cone) removes dependence on x's *own* future; it does not remove
dependence on future measurements. The law assigning beables at time t
is a function of randomness realized only in the future, and the beables'
dynamics is not a Cauchy problem — which is exactly the structure TW
§6.5 flags ("the beables' dynamics is not a Cauchy problem and depends
on the future") and exactly what A5 is meant to exclude.
*Caveat, recorded honestly:* Kent's late-time measurements are fictitious
postulates, not instruments any experimenter applies. A defender can
argue A5 does not literally apply because no instrument is applied at
all. But the dependence structure A5 is about — the trajectory law at t
depending on future randomness — is present regardless of the label. The
verdict stands on the dependence structure, with the caveat noted.

**R Readability — FAILS.** R1 requires instruments whose classical
outcomes are correlated one-to-one with the theory's realized selections,
at the granularity of the theory's own selection structure. Kent's only
"selection" is the single draw D, realized at late time; no instrument at
time t can read it, and the beable at x is defined only once D is known —
retrospectively, at the end of time. R2 requires reading a record without
disturbing the multi-time statistics; there is nothing to read at time t.
The beables are expectation values, not outcomes of a measurement
performed at x. Kent's theory has records only in the retrospective
sense, not in the readable-at-the-time sense R demands.

**A1 Completeness — does not map.** A1 requires continuations to be
defined after any intervention, and when the system is entangled with
arbitrary external systems. Interventions are not exogenous inputs in
Kent: everything, including interventions and experimenters, is a beable
determined by D. The framework's intervention concept has no counterpart
to apply A1 to.

**A2 Born interface — partially maps, does not apply as stated.** Kent
reproduces Born statistics for pointer readings: the beables give the
correct Born probabilities for pointer outcomes (§II.1.1). But there is
no "realized state" at time t that probing yields Born statistics from,
with standard post-outcome updates — the realized object is a
conditional-expectation field, and there are no intermediate post-outcome
updates. A2's content (probing the realized state, merging labels) has no
clean translation.

**A4 No-signaling — not the pressure point.** Kent's theory is built to
be Lorentz covariant with no-signaling observable statistics; Butterfield
& Marsh examine its verdicts on Outcome Independence and Parameter
Independence. A4 was not separately verified here because the failures
are elsewhere (A0, A5, R).

## Verdict

**Kent (2017) is not a selector under A0–A5+R.** It fails A0 (choices are
functions of the theory's noise), A5 (beables at t depend on future
measurement outcomes), and R (no readable selection events at a time),
and structurally it is not a trajectory theory at all. Kent therefore
**cannot serve as a separator** for the reverse inclusion — conditioned
dilation vs the Tilloy–Wiseman class — *within the repo's framework*.
The framework excludes final-boundary-condition theories by axiom design:
A0, A5, and R jointly bake in a temporal direction (Cauchy-problem
dynamics, exogenous choices, records readable when they occur). That is
a finding about the framework's scope, not a refutation of Kent's theory
as physics — nothing here says Kent's theory is wrong; it says Kent's
theory does not fit this axiom system.

Two consequences follow:

1. **The reverse inclusion remains open, with no remaining named candidate
   separator.** TW §6.5's question ("are there consistent laws for
   local-beable statistics that cannot be formulated with guiding laws?")
   is broader than the repo's question: TW ask about consistent laws in
   general, while the repo asks within A0–A5+R. Within the axioms, Kent
   is out; outside the axioms, the question is not this repo's to answer
   without first deciding whether the axioms are the right ones.
2. **Kent is not a conditioned dilation in the repo's sense either.** A
   conditioned dilation produces a stochastic process of realized quantum
   states by conditioning on a hidden record. Kent produces a single
   global conditional-expectation field, not a trajectory of quantum
   states. So Kent is orthogonal to the framework — outside both
   classes — not a counterexample inside it.

## What would change the verdict

Weakening the axioms, not new physics: replace A5 with Kent's own
restriction (no dependence on the future light cone of the event;
spacelike-separated future dependence allowed), weaken A0 to allow
choices endogenous to the theory's randomness, and weaken R to
retrospective readability (records defined once the final boundary
condition is known). Under those weakened axioms Kent would enter as a
candidate — and the reverse-inclusion question would then be live again,
with Kent as the test case. Whether the repo's axioms *should* be
weakened that way is a decision about the framework's scope, not a
result. It is recorded here as an open framework question, not pursued
in this pass.
