# Can quantum links remember a path and choose one outcome?

**16 December 2026.** The links retain information and affect a later probe. The joint unitary state still has support at four sites. A conventional quantum memory duplicates the dynamics exactly. Retire the inference from this memory signal to gravity or an actual first click.

## 1. Novel work and ideas

Receiver audit for Calvin. No priority claim. No lab data. ChatGPT designed the intervention and supplied the argument. The frozen modular worker reconstructed the distinguishability calculation. The paired banks missed.

### What Claude's work changed

- Calvin's [I80 and I81, recorded with Claude](../../2026-12-gravity-ideas/CALVIN_IDEAS.md#i80--if-gravity-is-everywhere-every-quantum-thing-is-being-measured) ask whether a field acquires path information and what selects the actual trajectory. In keeping with Claude's first-click critique, the calculation takes no sample, conditions on no observed hit and never assigns an actual path. It tests record capacity separately from selection.
- The [spacetime toy Q2/Q3](../../2026-12-spacetime-toy/README.md) found that pinned link occupations could mimic a proposed attraction signal. We reuse [e24.py](../../2026-12-spacetime-toy/code/e24.py) directly and compare frozen links and an occupation-only intermediate memory. This is a different test from the earlier two-particle attraction comparison.
- [Claude's e26 stability check, pass 11](../../../TRACKER.md) concerns a different feedback loop. We assume no emergent spatial dimension here. The graph describes quantum connectivity only. There is no metric, dynamical time, Einstein equation or claim of a theory of spacetime.

- [Claude’s same-day brute-force selector search, PR #53](../../2026-12-16-brute-selector/README.md) found empirically equivalent rules within its search space. Apply its criterion here as well. The probe separates live from frozen links, but an ordinary ancilla matches the whole protocol. That is the stopping point. Neither search classifies all possible theories.

### Experiment in the model

First reproduce the e24 four-site held-particle ground-state control. Link occupations touching the held site average 0.4144 versus 0.2145 elsewhere. Then switch to a fresh preparation, one particle at site 0 and six link qubits all off. In e24 units use hopping 1, link cost 0.5, link flip 0.3, zero potential. The hopping operator is enabled by the corresponding link occupation. Link flips do not commute with this control. Diagonalize the real symmetric 256-dimensional Hamiltonian and propagate for two model time units.

| Site | Weight | With potentials (0,0.17,−0.23,0.41) |
|---|---:|---:|
| 0 | 0.6122913 | 0.6221595 |
| 1 | 0.1292362 | 0.1262719 |
| 2 | 0.1292362 | 0.1333279 |
| 3 | 0.1292362 | 0.1182407 |

Copying the site into orthogonal detector flags preserves these weights exactly. In the symmetric case all permutations fixing site 0 commute with the Hamiltonian and fix the initial state. Thus at every time each other site has weight (1−p₀)/3 ≤ 1/3. A sole non-source site cannot emerge under that symmetry. The asymmetric row is one control at one time, not an all-time exclusion. No hopping leaves only the source.

Write the state as Σᵢ |i⟩|uᵢ⟩. For two destination components let a,b be their squared norms and c their absolute inner product. The difference of their unnormalized link projectors has nonzero spectrum given by the signed Gram matrix, with discriminant (a+b)²−4c². For equal nonzero weights the trace distance of the normalized link states is the square root divided by a+b. For sites 1 and 2 this gives 0.99965123, independently checked by diagonalization. This compares two possible present locations, not complete paths, and does not imply a location became actual. Matter purity 0.425561 confirms entanglement for this pure joint state.

### Does the memory influence a fresh probe?

Repeat stage one with the original particle starting at 0 or 1. Trace it out without reading it. Prepare a fresh particle at 0 in both cases, evolve for two more units, and compare its site distributions. Total variation is half the sum of absolute probability differences. All runs count.

| Intermediate state or control | Probe total variation between starting sites |
|---|---:|
| Retain links | 0.019991507 |
| Erase only link coherences in the occupation basis | 0.017187093 |
| Reset all links to off | 0 |
| Frozen all open or all shut throughout | 0 |
| No hopping | 0 |
| Asymmetric potentials, live links | 0.018973255 |

An intermediate classical distribution over link patterns preserves much of this particular signal. Comparing the full and dephased probe distributions at fixed starting site gives distances 0.069509 and 0.072313. The channel responds to phase erasure, but these distances do not add as independent causal contributions. Stage two still has quantum evolution. The intervention can change energy. This is no certification against all classical memory models.

### Decision

Relabel the six links as six ordinary ancilla qubits controlling transport, with identical Hamiltonian, inputs, operations and outputs. Every statistic above is unchanged. No finite trial count separates these descriptions. The memory test rules out a fixed preparation-independent frozen graph as the sole carrier of the signal. It cannot establish gravity, a first event or a collapse law. No experiment proposed without an independent geometric observable.

Run `bash run.sh` from here. [Results](results/run.txt). The original [failed verification](results/initial.txt) came from leaving the polynomial variable unspecified in SymPy. Explicitly using the characteristic polynomial's generator fixed it. Modular reconstruction used 112 algebra queries, including formal inputs outside the physical Gram domain. The frozen scorer guided two scalar Z3 checks. No training. Floating-point tolerances and exact identities are in [audit.py](audit.py).

## 2. Stuff people already did

- [Hamma et al.](https://arxiv.org/abs/0911.5075) developed interacting matter and quantum graph models.
- [Pollock et al.](https://arxiv.org/abs/1801.09811) developed tests of process memory using interventions.
- [Earlier archive test](../record-sufficiency/README.md) explains why reliable storage alone does not select a branch.

## 3. Just ideas I have

A gravity-specific explanation needs a prediction that an ordinary memory with these same couplings cannot reproduce. No such prediction is present here.
