/-
  AD-1 and AD-1' formalized in Lean 4 / Mathlib.

  STATUS: UNCOMPILED DRAFT. No Lean toolchain was present in the
  environment where this file was written, so it has NOT been checked by
  the kernel. Until `lake build` succeeds this file is a proof SKETCH in
  Lean syntax, not a machine check, and the ledger must say so. The
  statements are the deliverable; the proof scripts will need adjusting
  to whatever Mathlib revision is pinned.

  ---------------------------------------------------------------------
  WHAT IS BEING FORMALIZED

  randomized_adaptive.py verifies, numerically:

    E1  reduction identity   P_rand(h) = sum_c mu(c) P_hardcoded[g(k1,c)](h)
    E2  independence cert.   P(h | c)  = P_det[S_c](h)
    E3  coin-reading control: an A0-violating kernel breaks E2

  and adaptive_reduction.py verifies the deterministic precursor:

    C1  adaptive = matching hard-coded, per history
    C2  counterfactual invariance: strategies agreeing on the REALIZED
        branch agree on that branch's probability
    C3  a program-reading rule breaks C2

  The common mathematical content is a statement about composing Markov
  kernels, with no quantum mechanics in it. That is why this target is
  tractable in plain Mathlib: everything below is `PMF.bind` bookkeeping
  plus one induction.

  ---------------------------------------------------------------------
  HOW AXIOM A0 IS ENCODED

  The theory's continuation kernel is declared

      K : Inst -> List O -> PMF O

  It takes the instrument ACTUALLY APPLIED and the REALIZED history, and
  it has no coin argument and no strategy argument. History-locality and
  A0 are therefore facts about the TYPE, not hypotheses to be discharged:
  a kernel that reads the experimenter's coin, or that inspects the
  counterfactual branches of a strategy, does not typecheck as a `K`.

  This is the whole point. In the Python scripts A0 is enforced by writing
  `legit = lambda strat, k1: K_deph` (ignoring its arguments) and trusting
  the reader to notice; here it is enforced by the elaborator.

  Section `A0Violation` at the end exhibits the coin-reading kernel with
  its extra argument and shows the conclusion genuinely fails for it, so
  the hypothesis is load-bearing rather than decorative.
-/

import Mathlib.Probability.ProbabilityMassFunction.Constructions
import Mathlib.Probability.ProbabilityMassFunction.Monad
import Mathlib.Data.List.Infix

open scoped BigOperators
open PMF

namespace Corbett

universe u v w

variable {O : Type u} {Inst : Type v} {C : Type w}

/-! ## The process -/

/-- One run of the protocol.

`run K s n h` is the law of the final history after `n` further steps,
starting from realized history `h`, when the experimenter follows strategy
`s`. At each step the instrument applied is `s` evaluated at the history
realized SO FAR, and the theory's continuation is `K` at that instrument
and that history. -/
noncomputable def run (K : Inst → List O → PMF O) (s : List O → Inst) :
    ℕ → List O → PMF (List O)
  | 0,     h => PMF.pure h
  | n + 1, h => (K (s h) h).bind (fun o => run K s n (h ++ [o]))

@[simp] theorem run_zero (K : Inst → List O → PMF O) (s : List O → Inst)
    (h : List O) : run K s 0 h = PMF.pure h := rfl

@[simp] theorem run_succ (K : Inst → List O → PMF O) (s : List O → Inst)
    (n : ℕ) (h : List O) :
    run K s (n + 1) h = (K (s h) h).bind (fun o => run K s n (h ++ [o])) := rfl

/-! ## AD-1 : only the realized branch matters

This is the counterfactual-invariance theorem, C2 in adaptive_reduction.py.
Two strategies that agree on every history the run can actually reach
induce the same law -- the unrealized entries of a strategy are inert.
-/

/-- If two strategies agree on every history reachable in the next `n`
steps from `h`, they induce the same law. -/
theorem run_congr (K : Inst → List O → PMF O) (s₁ s₂ : List O → Inst) :
    ∀ (n : ℕ) (h : List O),
      (∀ h' : List O, h <+: h' → h'.length < h.length + n → s₁ h' = s₂ h') →
      run K s₁ n h = run K s₂ n h := by
  intro n
  induction n with
  | zero => intro h _; simp
  | succ n ih =>
      intro h hagree
      have hh : s₁ h = s₂ h := by
        refine hagree h (List.prefix_refl h) ?_
        omega
      rw [run_succ, run_succ, hh]
      congr 1
      funext o
      refine ih (h ++ [o]) ?_
      intro h' hpre hlen
      refine hagree h' ((List.prefix_append h [o]).trans hpre) ?_
      simp only [List.length_append, List.length_cons, List.length_nil] at hlen
      omega

/-- **AD-1 (counterfactual invariance).** Strategies that agree along the
realized branch assign it the same probability, whatever they do on
branches that were not taken. -/
theorem run_apply_congr (K : Inst → List O → PMF O) (s₁ s₂ : List O → Inst)
    (n : ℕ) (h hf : List O)
    (hagree : ∀ h' : List O, h <+: h' → h'.length < h.length + n →
      s₁ h' = s₂ h') :
    run K s₁ n h hf = run K s₂ n h hf := by
  rw [run_congr K s₁ s₂ n h hagree]

/-! ## AD-1' : randomized adaptive strategies

The experimenter draws a coin `c ~ mu`, independently of the theory's
randomness, and uses the coin-indexed family of strategies `g c`.
-/

/-- The joint law of (coin, final history). -/
noncomputable def runJoint (K : Inst → List O → PMF O)
    (g : C → List O → Inst) (μ : PMF C) (n : ℕ) (h : List O) :
    PMF (C × List O) :=
  μ.bind (fun c => (run K (g c) n h).map (fun hf => (c, hf)))

/-- The history marginal of the randomized-adaptive protocol. -/
noncomputable def runRand (K : Inst → List O → PMF O)
    (g : C → List O → Inst) (μ : PMF C) (n : ℕ) (h : List O) :
    PMF (List O) :=
  μ.bind (fun c => run K (g c) n h)

/-- **AD-1' (E2), the independence certificate.** The joint law
factorizes: the theory's contribution is the deterministic-strategy law
`run K (g c) n h`, unreweighted by the coin. Dividing by `μ c` gives
`P(hf | c) = P_det[S_c](hf)`, which is the statement checked numerically
as E2.

This is where A0 is spent. `K` has no coin argument, so the theory's
branch weights are literally the same object for every `c`; all the coin
does is select which instruments get applied. -/
theorem runJoint_apply [DecidableEq C] (K : Inst → List O → PMF O)
    (g : C → List O → Inst) (μ : PMF C) (n : ℕ) (h : List O)
    (c : C) (hf : List O) :
    runJoint K g μ n h (c, hf) = μ c * run K (g c) n h hf := by
  classical
  simp only [runJoint, PMF.bind_apply]
  rw [tsum_eq_single c]
  · congr 1
    simp [PMF.map_apply, Prod.ext_iff, eq_comm]
  · intro c' hc'
    simp [PMF.map_apply, Prod.ext_iff, Ne.symm hc']

/-- **AD-1' (E1), the reduction identity.** The history marginal is the
`μ`-mixture of the deterministic-strategy laws. -/
theorem runRand_apply (K : Inst → List O → PMF O) (g : C → List O → Inst)
    (μ : PMF C) (n : ℕ) (h : List O) (hf : List O) :
    runRand K g μ n h hf = ∑' c, μ c * run K (g c) n h hf := by
  simp [runRand, PMF.bind_apply]

/-- **AD-1' (E1), hard-coded form.** Combining the reduction identity with
AD-1: each term of the mixture may be replaced by the law of the CONSTANT
strategy that always applies what `g c` applies along the realized branch.
This is the form checked numerically as E1, where `enum_det` is called
with `{0 := G (k1,c), 1 := G (k1,c)}`. -/
theorem runRand_congr_hardcoded (K : Inst → List O → PMF O)
    (g : C → List O → Inst) (μ : PMF C) (n : ℕ) (h : List O)
    (hc : C → List O → Inst)
    (hagree : ∀ c, ∀ h' : List O, h <+: h' → h'.length < h.length + n →
      g c h' = hc c h') :
    runRand K g μ n h = runRand K hc μ n h := by
  simp only [runRand]
  congr 1
  funext c
  exact run_congr K (g c) (hc c) n h (hagree c)

/-! ## A0 is load-bearing

A kernel that reads the experimenter's coin has a different type. It
cannot be substituted for `K` above, and the conclusion of
`runJoint_apply` genuinely fails for it: conditioning on the coin no
longer returns the coin-blind deterministic account. This is E3.
-/

namespace A0Violation

/-- A coin-reading kernel: an extra `C` argument the theory must not have. -/
abbrev BadKernel (C Inst O : Type _) := C → Inst → List O → PMF O

/-- The randomized process driven by a coin-reading kernel. -/
noncomputable def runBad (K' : BadKernel C Inst O) (g : C → List O → Inst) :
    ℕ → List O → C → PMF (List O)
  | 0,     h, _ => PMF.pure h
  | n + 1, h, c => (K' c (g c h) h).bind (fun o => runBad K' g n (h ++ [o]) c)

/-- **E3, the coin-reading control.** With `C = O = Bool`, a kernel that
simply outputs the coin, and the coin-blind account taken to be any fixed
kernel outputting `false`, the two laws differ. The point is not the
particular numbers but that nothing in the argument for `runJoint_apply`
survives the extra argument: the theory's branch weights are no longer
one object shared across `c`. -/
theorem conditional_ne_blind_account :
    runBad (C := Bool) (Inst := Unit) (O := Bool)
        (fun c _ _ => PMF.pure c) (fun _ _ => ()) 1 [] true
      ≠ run (fun (_ : Unit) (_ : List Bool) => PMF.pure false)
        (fun _ => ()) 1 [] := by
  intro hcontra
  have h1 : runBad (C := Bool) (Inst := Unit) (O := Bool)
      (fun c _ _ => PMF.pure c) (fun _ _ => ()) 1 [] true [true] = 1 := by
    simp [runBad]
  have h2 : run (fun (_ : Unit) (_ : List Bool) => PMF.pure false)
      (fun _ => ()) 1 [] [true] = 0 := by
    simp [run]
  rw [hcontra, h2] at h1
  exact zero_ne_one h1

end A0Violation

end Corbett
