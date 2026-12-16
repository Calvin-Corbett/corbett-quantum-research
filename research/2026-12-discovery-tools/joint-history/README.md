# A unique joint history state with three detector records

**16 December 2026.** The physical relationships in this finite model determine the entire quantum state uniquely. They enforce exactly one flag in each allowed record yet leave three records with nonzero amplitudes. This falsifies the inference from a unique joint quantum solution to a single occupied record sector. It does not exclude theories with additional variables, other laws or relative outcomes.

## 1. Novel work and ideas

A receiver control for the [global consistency audit](../global-consistency/README.md). No priority claim. Calvin asked to drop the supplied final condition. ChatGPT chose the model and proof. The tools solved and checked the equations. No experimental data.

### No terminal constraint

Use three neighboring modes A,B,C holding one excitation in total and three initially blank memory bits. The 24 basis states are indexed by mode and three-bit mask. Start at A with mask 000. Couple A,B then B,C by the same rotation with rows (3/5,−4/5) and (4/5,3/5). These rational values allow exact arithmetic. This control uses a different splitter network from the earlier receiver. No final weights or winning port enter the solver.

Each detector locally flips its own bit controlled by occupation of its mode. These gates commute and may occur in any of six orders after the splitters. There are two clock vertices preceding the eight subsets of completed detector operations. There are 14 edges, two splitter steps and twelve recording steps. A clock vertex tracks completed interactions, independently of which detector is occupied. Do not confuse the clock mask with a memory value.

All gates preserve excitation number. They can be extended by number-preserving mode mixing and occupation controls. With equal mode energies and degenerate memories they preserve the bare energy proportional to total excitation. This energy check is dependent on number conservation. The graph implements causal ordering and locality of the gates. It has no dynamical spacetime metric, relativistic field, full clock energetics or realistic amplifier. It tests a logical implication within unitary quantum mechanics.

### Exact all-at-once solve

At every edge u→v require ψᵥ=Uₑψᵤ. Together with the input this gives 360 scalar equations for 240 unknowns. Rational row reduction gives rank 240 and zero residual. Without preparation the solution space has dimension 24. Equivalently, sum positive squared edge penalties and penalize the input component orthogonal to the preparation. The unique zero-energy ray is the normalized sum of all clock-labeled states divided by √10. This is a history Hamiltonian representation of the constraints, not the microscopic energy of a detector.

The final clock slice, normalized on that slice, is

    (3/5)|A,001⟩ + (12/25)|B,010⟩ + (16/25)|C,100⟩.

Thus the flag count is exactly one. No individual flag is certain. Mode and memories are entangled. Changing the completion order never changes this answer. With splitter retention probabilities x,y in (0,1), the weights are x,(1−x)y,(1−x)(1−y). All are positive. This also covers the earlier weights with x=31/66 and y=4/35, as a comparison of probabilities only. Bypassing both splitters produces just A, confirming that a definite control can pass.

### Force each proposed answer and look for contradictions

Only after solving, restrict the final memory mask to one specified flag. Keep the input fixed. Minimize the sum of squared edge mismatches divided by positive weights a,b for the two splitters and c for each recording edge. Intermediate vectors and the endpoint need not be normalized, so this is a relaxation that favors obtaining zero. This residual is a mathematical diagnostic, not a physical energy or likelihood.

Undo the accumulated unitaries at each clock vertex. This is path independent by commutation. The problem becomes scalar differences on a graph for each component. For a unit end difference the frozen modular engine recovered 6/(6a+6b+5c) from 44 queries to a graph solver. To verify it, symmetry reduces the cube to three successive layers with 3,6,3 parallel edges. Total series resistance is a+b+c/3+c/6+c/3. The closest allowed endpoint is the projection of the unconstrained solution into the chosen record. Its squared mismatch is 1−pⱼ. Hence the minimum is 6(1−pⱼ)/(6a+6b+5c).

| Sole flag required | Weight pⱼ | Minimum at a=b=c=1 |
|---|---:|---:|
| A | 9/25 | 96/425 |
| B | 144/625 | 2886/10625 |
| C | 256/625 | 2214/10625 |

All are strictly positive. Choosing the smallest residual would add a new rule and would still violate the equations. The check does not require a physical click to force the entire state vector into one sector. It shows exactly why that interpretation needs something extra here.

### Decision and reproduction

Ordinary unitary propagation reproduces every equation. In fact any connected network of consistent unitary propagation maps with a fixed input determines each vertex by transport along a path. Extra paths test agreement. They cannot remove a component of the unique propagated vector while keeping those same equations and input. An incompatible loop could exclude the input altogether. A constraint that changes dynamics or the permitted preparation is a separate hypothesis.

Retire uniqueness of the joint state as a selector. The output counts provide no separation from ordinary propagation, hence no finite discriminating sample size. No test of an independent gravitational law or measurement of hidden configurations is claimed.

Run `bash run.sh` here. [Output](results/run.txt) repeated identically. All paired banks missed the scalar formula. Modular inference succeeded. SymPy solved the joint linear system, checked all recording orders, verified endpoint projections and interior stationarity of the convex residual, and ran the bypass control. The frozen tactic scorer guided Z3 on scalar inequalities. No training.

## 2. Stuff people already did

- [Space-time circuit Hamiltonians](https://arxiv.org/abs/1311.6101) and [circuit Hamiltonian analysis](https://arxiv.org/abs/1609.08571) establish the history-state machinery.
- [Bassi and Ghirardi](https://arxiv.org/abs/quant-ph/0009020) address linear measurement dynamics and definite outcomes. [Ozawa](https://doi.org/10.1103/PhysRevLett.88.050402) studies restrictions from conservation laws. The recorded occupation here commutes with total number.
- [Quantum Measurement and Initial Conditions](https://arxiv.org/abs/1212.2601) considers restrictions on preparations. See also the repo's [conserved excitation control](../../2026-12-11-gravitational-selector/conserved-excitation-first-record.md) and [local clock checks](../../../selector-problem/page_wootters_clocks_check.py).

## 3. Just ideas I have

A distinctive prediction would require an independently supported physical relationship that changes what histories are allowed or defines an additional actual variable. No such relationship follows from the present comparison.
