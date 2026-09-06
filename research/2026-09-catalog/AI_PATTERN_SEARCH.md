# Proposal: an AI tool for mathematical connections

6 September 2026. **Concept only: no tool has been built or benchmarked.** Calvin proposed a dedicated mathematical pattern-finding AI after the noise-model branches reached their limits. The workflow below was proposed by the assistant. It is cataloged for possible future development, not adopted as a proven route to quantum measurement.

## What would be different from an ordinary conversation?

A model could generate candidate connections, but the system would maintain a persistent collection of problems, assumptions, candidate translations, failed attempts, sources and verification results. It would search for shared mathematical structure behind different names and applications.

A candidate connection should specify:

1. The objects in the two fields and an explicit proposed map between them.
2. Which operations, constraints and predictions the map preserves.
3. Which assumptions it introduces, drops or changes.
4. A counterexample search or proof obligation that can reject it.
5. Closest existing literature and a bounded novelty assessment.
6. What a successful translation actually advances in the target problem.

A useful output is a checkable conjecture or translation with its failure conditions, not a persuasive analogy alone.

## Existing systems already cover parts of this idea

- [The Ramanujan Machine](https://ramanujanmachine.com/) searches for mathematical formulas and conjectures; discovering a conjecture and proving it remain distinct tasks.
- [AlphaEvolve](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/) combines language-model candidate generation with automated evaluation and iterative improvement. The [technical report](https://arxiv.org/abs/2506.13131) describes the system, and its [results repository](https://github.com/google-deepmind/alphaevolve_results) includes verification material.

These are examples of overlap, not evidence that an unrestricted cross-field discovery engine or a quantum-measurement solver already exists. No claim of uniqueness is made for this proposal.

## First evaluation proposed in conversation

Before spending heavily on open-ended discovery, test whether a small prototype can recover established connections from deliberately separated material while rejecting plausible false connections. Separate search and evaluation material, check for memorization and training contamination where possible, and record uncertainty when contamination cannot be excluded. Recovering a known connection would validate a limited capability, not demonstrate a new discovery.

The hardest unresolved design issue is the evaluator. Many algorithm-search tasks have a measurable score. 'Find the missing understanding behind quantum measurement' has no comparably reliable score supplied here. The system must not reward elegant language, numerical curve fits, or novelty claims unsupported by literature checking.

## Lessons imported from this research

- Matching one state is not sufficient evidence that a universal law has been found.
- A proof applies to its assumptions; an escape must say which assumption changed.
- A detector response can hide the target probabilities inside a successful-looking fit.
- A noncommuting representation alone does not establish the physical probability rule.
- A candidate's rejection and its reason should be retained so later searches do not repeat it.
- Independent expert review remains separate from multiple AI checks.

No implementation, autonomous scheduled search, training run or new repository was authorized or created as part of cataloging this proposal.
