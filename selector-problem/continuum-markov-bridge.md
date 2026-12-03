# Continuum, first step: "frozen records" is the memoryless-bath condition

3 December 2026 (Claude, session with Calvin; Claude-track pass 12). Companion to
[OPEN-ITEMS.md](OPEN-ITEMS.md) item 1, [copy-and-freeze.md](copy-and-freeze.md) and
[claim1-tw-subquestion-a.md](claim1-tw-subquestion-a.md). **Unreviewed. Not claimed novel.**

## What this is, stated first

This does **not** close the continuum limit. It is two small steps: it says where the discrete
Claim 1 result should and should not carry over, and checks the dividing line numerically.

**Proposed reading (a conjecture with one supporting check, not a theorem):**

1. **Memoryless (Markovian) baths: the discrete result should carry over.** In the
   repeated-interaction picture of a Markovian bath (Attal & Pautrat 2006), each time-slice of the
   bath meets the system once and never again. So each record register is frozen at birth, and the
   copy step is unnecessary. The discrete theorem (Bell jump rates on the pointer registers) applies
   at every step size. Tilloy & Wiseman §6.3 say their construction "still works in the Markovian
   limit". Step 2 below checks the step -> 0 limit numerically in one model.
2. **Baths with memory: R2 fails, and so does the uncopied Bell representation, at the same
   order.** A bath with memory is a record that the system touches again. The check below shows both
   the R2 violation and the Bell mismatch grow linearly in the memory strength.
3. **Consequence for the framework.** Tilloy–Wiseman's non-Markovian models keep working in this
   regime because their hidden variables are bath configurations, not readable records; Wiseman &
   Gambetta showed such trajectories have no measurement-record reading (PRL 101, 140401 (2008),
   arXiv:0806.3101). So in the continuum the two classes should come apart exactly where R2 fails:
   R2 looks like the selector framework's name for "the record sector is memoryless".

## Check (`markov_bridge_check.py`, output in `results/markov_bridge_check.txt`)

One system qubit; a record written into register R1; then a memory coupling ε·X_S X_R1 lets the
system touch R1 again; two more records follow. "R2 violation" is the change in the final-time
law of all three registers caused by reading each record at its write time (same observable with
and without the reader; corrected after Codex review on PR #15). Exact forward-equation computation, dt = 5e-4.

| ε (memory) | R2 violation | Bell mismatch, no copy | Bell mismatch, copy-and-freeze |
|---|---|---|---|
| 0 (control) | 0.00000 | 0.00011 | 4.0e-05 |
| 0.05 | 0.0154 | 0.0087 | 4.0e-05 |
| 0.1 | 0.0307 | 0.0174 | 3.9e-05 |
| 0.2 | 0.0609 | 0.0341 | 3.9e-05 |
| 0.4 | 0.1170 | 0.0633 | 3.5e-05 |
| 0.8 | 0.1983 | 0.0997 | 5.2e-05 |

- Small-ε scaling: R2 violation ~ ε^0.99, Bell mismatch ~ ε^0.98. Both are first order in memory.
- Control: at ε = 0 both vanish up to integration error, which halves with dt (2.2e-4 at 1e-3,
  1.1e-4 at 5e-4).
- Copy-and-freeze removes the mismatch at every ε. It does so by adding a fresh register, i.e. by
  making the record sector memoryless again.

## Step 2: the step -> 0 limit for a memoryless bath (`markov_limit_check.py`)

Added 3 December 2026, same pass. Output in `results/markov_limit_check.txt`.

Model: a driven, decaying qubit (Ω = 1.5, γ = 1, T = 2, start excited). Each step dt a **fresh**
ancilla couples with strength √(γ/dt) and is then measured: Z basis (click / no click) or X basis
(±1, a diffusive homodyne-like signal). A fresh ancilla is a record frozen at birth.

| Check | Result |
|---|---|
| A. Bell pointer process, window by window, vs the Born law (dt = 0.05, 20 trajectories × 40 windows, both bases) | Agree to 5e-14. This is an identity (equivariance), so it tests the code, not nature. **Control:** with the rates halved it fails by 0.024 (Z) and 0.052 (X) |
| B. Law of the click count N in [0, T] at step dt vs the continuum counting statistics (exact, tilted Lindblad generator) | Total-variation distance 0.0100, 0.0053, 0.0027, 0.0014, 0.0007 at dt = 0.2 … 0.0125. It halves each time dt halves (ratios 1.88 → 1.99): first-order convergence. **Control:** distance to a continuum with γ 10% off stays near 0.029 |
| C. Integrated diffusive signal, mean and variance | Mean error vs continuum √γ∫⟨Q⟩dt: 0.0173 → 0.0020, halving with dt. Variance changes between successive dt halve too (0.186, 0.086, 0.041, 0.020), heading to about 3.12 |

So in this model the picture holds at every step size and the records converge to the continuum
ones at first order: **the discrete Claim 1 representation carries over to a memoryless bath here.**

What this does not show:
- It is one qubit model, not a theorem. The general statement is the known collision-model limit
  (Attal & Pautrat 2006; Brun, Am. J. Phys. 70, 719 (2002)) combined with the discrete result.
- Convergence is shown for the *record law*. The Bell pointer process itself has no nice limit:
  the number of pointer registers grows without bound, which is what Tilloy & Wiseman §6.3 mean by
  "a continuously infinite number of erratically-moving particles".
- A first version of check C compared against the wrong quadrature (σ_x). The ancilla reads
  Q = −iσ₋ + iσ₊. Fixed before commit; noted here for the record.

## Limits

- One model, one qubit, one memory coupling, finite dimension. "Memory" here is a single re-touch,
  not a bath spectral density.
- The Markovian carry-over (point 1) is simulated in one model (step 2), not proved.
- Point 3 is an interpretation. "R2 fails for every non-Markovian model" is not shown; Diósi's
  reply to Wiseman–Gambetta (retarded observables, arXiv:0710.5489) argues some non-Markovian
  trajectories do have a measurement reading.
- Jett's linearity obstruction (claim1-tw-linearity.md) is separate and untouched.

## Prior art

Attal & Pautrat, Ann. Henri Poincaré 7, 59 (2006), arXiv:math-ph/0311002. Ciccarello et al.,
"Quantum collision models", arXiv:2106.11974. Gambetta & Wiseman, PRA 68, 062104 (2003). Wiseman &
Gambetta, PRL 101, 140401 (2008), arXiv:0806.3101. Diósi, arXiv:0710.5489. Tilloy & Wiseman 2021
§6.3. Searched: 2 queries; no paper stating the R2 ⇔ memoryless reading in these terms was found,
and the ingredients are all standard.

## Point 1 as a statement (by citation, unreviewed)

**Proposed corollary.** Take a finite-dimensional system and a memoryless bath modeled by repeated
interactions with fresh two-level ancillas, each measured after its step. Then:

1. At every step size, the conditioned dilation has a Bell-type representation whose pointer
   beables reproduce the record law exactly (the discrete result; no copy step is needed, because
   each ancilla is touched once).
2. As the step goes to zero, the record-conditioned state process converges in distribution to the
   solution of the diffusive or the jump stochastic Schrödinger equation. This is Pellegrini's
   theorem: Ann. Probab. 36, 2332 (2008), arXiv:0709.1703 (diffusive case), and arXiv:0709.3713
   (Poisson case); with control, arXiv:0803.2643.

So the continuum Markovian quantum trajectories are limits of models that each satisfy the discrete
iff. **What this does not give:** a Bell-type process *in* the limit (the beable space has no
limit object here), any non-Markovian statement, or more than two-level ancillas. Pellegrini's
papers were checked at title and abstract level only. Whether (1)+(2) counts as "Claim 1 holds in
the Markovian continuum" depends on how the continuum class is defined, which is item 1's real
open question.

## Next step

Decide the continuum definition of "selector" (records as a classical process adapted to a
filtration, R2 as non-demolition in the Bouten–van Handel–James sense), then test point 3 against
Diósi's retarded-observable counterexample.
