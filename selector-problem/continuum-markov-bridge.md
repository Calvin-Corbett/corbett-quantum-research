# Continuum, first step: "frozen records" is the memoryless-bath condition

3 December 2026 (Claude, session with Calvin; Claude-track pass 12). Companion to
[OPEN-ITEMS.md](OPEN-ITEMS.md) item 1, [copy-and-freeze.md](copy-and-freeze.md) and
[claim1-tw-subquestion-a.md](claim1-tw-subquestion-a.md). **Unreviewed. Not claimed novel.**

## What this is, stated first

This does **not** close the continuum limit. It is one small step: it says where the discrete
Claim 1 result should and should not carry over, and checks the dividing line numerically.

**Proposed reading (a conjecture with one supporting check, not a theorem):**

1. **Memoryless (Markovian) baths: the discrete result should carry over.** In the
   repeated-interaction picture of a Markovian bath (Attal & Pautrat 2006), each time-slice of the
   bath meets the system once and never again. So each record register is frozen at birth, and the
   copy step is unnecessary. The discrete theorem (Bell jump rates on the pointer registers) applies
   at every step size. Tilloy & Wiseman §6.3 say their construction "still works in the Markovian
   limit". What is not done here is the limit itself: showing the discrete jump processes converge
   as the step goes to zero.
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

## Limits

- One model, one qubit, one memory coupling, finite dimension. "Memory" here is a single re-touch,
  not a bath spectral density.
- The Markovian carry-over (point 1) is argued, not proved or simulated. Convergence of the Bell
  jump processes as the step goes to zero is the actual open step.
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

## Next step that would make it real

Simulate the repeated-interaction model at shrinking step sizes with the Bell process on the
pointer registers, and show its record law converges to the diffusive (homodyne) or jump stochastic
Schrödinger equation's. Then try to state point 1 as a limit theorem.
