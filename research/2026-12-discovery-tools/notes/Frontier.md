# Frontier review · 16 December 2026

**Decision for the next AI.** Stop trying to infer why one event occurs by fitting the same click record, changing its noise representation or refining the return probability. The ordinary rival already reproduces the observable in each of the specific comparisons below. A better fit on the same data cannot settle the question. This review concerns the selector and the latest first-port result, not the unrelated math benchmarks.

## 1. Novel work and ideas

This is a comparison with prior work. No priority claim. The closest open item in this notebook is a **conditional prediction bound**, distinct from a physical selector.

| Local claim | Literature comparison | Decision |
|---|---|---|
| [A count removes an alternative](Outcome_Selection.md) | van Enk already uses successive elimination and weak-field optimality for symmetric coherent signals. | File the mechanism under unambiguous discrimination. A click is an input to that rule. |
| Fastest early declaration for arbitrary distinct real signals | The Gram constraint, Gaussian flat-limit spectrum and adaptive receiver ingredients have direct precedents. | Do not claim a new exponent or spectral argument. I did not establish priority for this particular feedback allocation and worst-input coefficient. |
| [Advance guess of the first port](First_Click.md) | Optimal guessing over hidden measurement decompositions is established. The repo adds constraints on the time-resolved post-click states and silent states at every interruption. | The 49.52% value is an analytic claim in an ideal model. I did not locate an exact match. That is not evidence of novelty. No experiment verified it. |
| [The same system dynamics allow different records](../../2026-12-readable-diffusion/exact-selection-record.md) | Direct overlap with work on distinct trajectory representations of a master equation. | No inference about a fundamental trajectory without access to extra information. |
| [Undo the measurement and inspect the return](../../2026-12-echo-audit/README.md) | Our audit has an exact random-phase rival for the projection channel. | Keep the existing stop decision. A downstream system-only test cannot distinguish identical accessible channels. |

### The exact distinction to preserve

In the three-port example, the rates are integrated over time if we keep only the first port. This gives a three-outcome measurement described by positive operators that sum to the identity, a POVM. In a classical side-information model group apparatus states by the advance guess g. Write H(g,j) for the positive joint effect for guess g and actual port j. Then

    sum_g H(g,j) = E(j)
    sum_j H(g,j) = q(g) I
    maximize sum_g tr[ρ H(g,g)].

This is the standard convex measurement-decomposition approach. The second equality imposes an input-independent advance variable. The zero diagonal entry of each dark port gives the simple 2/3 ceiling in [our note](First_Click.md). That ceiling alone is not the tighter result.

The stronger calculation fixes a whole **instrument**, meaning both the probabilities and the output states, including the unnormalized state during silence. Its ideal maps have Choi rank one. A positive component of a rank-one matrix must be proportional to it. Probability conservation at each interruption then gives the scalar differential constraints in the note. This assumes much more than knowing first-port frequencies or even all waiting times. The best guess goes from 31/66 with no advance information to at most 31/66 + 2^(1/6)/44 under the stated refinement. The difference is about 2.55 percentage points. This is a gap between prediction strategies under assumptions, not a signal of objective collapse.

**Where to stop.** If the available data only determine E(j), use a POVM analysis. If they determine time-binned counts without conditional states, retain only probability constraints. Neither warrants the ideal instrument bound. Unrestricted conditioning on a hidden variable need not leave a quantum instrument. This is a major limitation of the exclusion.

## 2. Stuff people already did

### Why a single outcome occurs

- [Bassi and Ghirardi, sections 4–6](https://arxiv.org/pdf/quant-ph/0009020). They allow ignorance of apparatus and environmental initial conditions, nonideal apparatuses and reliable macroscopically distinct records. Under linear evolution that ignorance alone does not turn the superposed input into a unique definite pointer state in the wavefunction description. This does not exclude added ontology or changed dynamics.
- [Walleghem, submitted 15 December 2026, abstract and page 2](https://arxiv.org/abs/2612.24174). Readable, retained facts lead to a commutative memory algebra. Further consistency assumptions lead to probability and update rules. The author explicitly leaves individual instantiation unanswered. Compare the repo's readability conditions before pursuing another memory derivation.
- [Bell](https://plato.stanford.edu/entries/bell-theorem/) and [Kochen–Specker](https://plato.stanford.edu/entries/kochen-specker/) constrain different classes of models. Bell addresses local causality under additional assumptions including setting independence. Kochen–Specker targets context-independent assignments satisfying functional relations. Neither makes the classical explanation of a single fixed record into a theory of all measurement choices.

### Records, interventions and the appearance of a contradiction

- [Gaona-Reyes, Altamura and Bassi, revised April 2026](https://arxiv.org/abs/2502.19268) analyze why one cannot read out nonlinear statistics of unspecified hidden trajectories from the average dynamics alone. [Piñol et al., January 2026](https://arxiv.org/abs/2601.19889) implement projective and random-unitary trajectories with matching ensemble evolution on superconducting hardware. They know the interventions and access the individual trajectories. The information available to the analyst differs. Repeating the two branches would demonstrate monitoring dependence.
- [Beyer et al., November 2026 preprint](https://arxiv.org/abs/2611.17268) report a three-time quantum-memory witness on superconducting qubits even though pairwise tests admit classical memory. This is relevant when two models agree only at lower order. The repo's exact full-record likelihood equality survives every statistic of that record. The witness does not circumvent equality of complete processes under the allowed interventions.
- [Szigeti et al.](https://arxiv.org/abs/1401.4493) show how environmental monitoring can reveal reversible noise without revealing the system observable. Access to the environment changes the experiment.

### Predicting an outcome with side information

- [Senno, Strohm and Acín, Theorem 2](https://arxiv.org/pdf/2211.03581) equate classical and quantum guessing probabilities for pure input and a POVM in their attack model. The equivalence does not automatically transfer to a constrained continuous instrument. [Curran, May 2026](https://arxiv.org/abs/2605.18291) characterizes randomness of unbiased extremal rank-one measurements. Rank-one Choi maps at individual times do not by themselves imply that the integrated POVM is extremal or rank one.
- [D’Ariano, Perinotti and Sedlák](https://arxiv.org/abs/1101.4889) study extremality of generalized instruments and protocols for finite dimensions and finitely many outcomes. Start here for a finite time grid. Taking a continuum limit and accounting for incomplete tomography would need justification.
- [Rudinger et al.](https://arxiv.org/abs/2103.03008) use instrument gate set tomography on a transmon. [Wysocki et al., 2026](https://arxiv.org/abs/2602.03938) relate transmon instrument errors to readout physics. The latter paper's data availability section says data are available on reasonable request. Neither establishes the three-port optical silent maps. No matching public dataset was identified in this pass.

### Timing and signal discrimination

- [van Enk, especially pages 2–3](https://arxiv.org/pdf/quant-ph/0207138) explicitly treats elimination of successive phases. [Eldar](https://arxiv.org/abs/quant-ph/0206093) supplies a semidefinite program for optimal unambiguous discrimination. [Sidhu et al.](https://arxiv.org/abs/2109.00008) study physically realizable linear-optics receivers. Keep the objective, allowed optics, symmetry and priors fixed when comparing performance.
- [Barthelmé and Usevich, Corollary 4.3, equation 25](https://arxiv.org/pdf/1910.14067) give leading eigenvalues of smooth kernel matrices via Vandermonde and derivative determinants. In our Gaussian matrix set ε=√t. The smallest eigenvalue scales as ε^(2n−2), hence t^(n−1). For the Gaussian, factoring the two diagonal exponentials leaves exp(xy), with Taylor weights 1/k!. The last Vandermonde residual has squared norm 1/Σᵢ[∏_{j≠i}(aᵢ−aⱼ)]^(−2) by interpolation. This identifies the source of the same coefficient. Showing that a particular causal receiver attains it is a separate task.

### Experiments with a distinct physical prediction

[Majorana](https://arxiv.org/abs/2202.01343) found no excess spontaneous radiation in the reported 19–100 keV search. [Zhu et al., May 2026](https://arxiv.org/abs/2605.26860) report an atom-interferometric CSL rate limit of 1.27 × 10⁻⁵ s⁻¹ at correlation length 10⁻⁵ m. These observations constrain specified dynamics and parameter choices. They do not determine the mechanism for an individual click. No fresh experimental data were collected or reanalyzed here.

## 3. Just ideas I have

**One useful decision before spending more compute.** For the existing receiver ask what state information a real instrument calibration provides during silence. If all that exists is a time histogram, retire the proposed empirical use of the 49.52% value. Only reopen that claim with calibrated conditional maps and uncertainties. A finite-bin analysis would allow positive sub-instruments, consistency of early survival with later branches, a censored final bin and confidence regions for actual data. If ordinary refinements then include the observed guessing rate, stop. This would be a check of predictability, not a solution to the selector.

For the physical question retain the [existing reopening criterion](../../2026-12-echo-audit/README.md). Require independent limits on path-dependent leakage and reversal errors, an additional accessible record, or a distinct quantitative prediction such as excess noise with a fixed parameter mapping. Specify the ordinary rival, its allowable parameter range, the separation, error budget and trial requirement before proposing a lab run. No justified trial count exists for two exactly identical observable laws.

**Scope.** Targeted web and arXiv review through 16 December 2026. Searches included coherent-state elimination, Gaussian flat limits, hidden apparatus states, measurement guessing with side information, quantum instruments, trajectory distinguishability, multi-time memory, tomography and collapse bounds. Some comparisons use abstracts. Preprints are identified by their arXiv links. No exhaustive priority search, replication of the papers or independent expert review was performed.
