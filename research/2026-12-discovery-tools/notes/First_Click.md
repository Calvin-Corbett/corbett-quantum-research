# Can advance detector information predict the first port?

**The first event is still assumed.** The earlier [receiver calculation](Outcome_Selection.md) solves an unambiguous discrimination problem. Its elimination and posterior updates require a click. They cannot explain what makes the click happen. Here is a narrower exclusion argument from this session, offered for review. It is conditional on a very specific experiment. It does not establish a law of nature, a novel result, or an experimental bound.

## A criterion a proposed solution can fail

Specify the physical state and dynamics before the run. Define the first event, its port and time independently of the recorded answer. Expose every random source, seed, initial distribution and hidden label. For a deterministic account derive a unique first record given complete data. For a stochastic account identify the primitive event law and distinguish postulation from derivation. Derive frequencies and conditional dynamics across inputs and settings, including controls where paths are recombined before measurement. State how the model handles entangled systems, contextuality, Bell correlations and no signalling. Give a rival explanation and an observable on which they disagree, with a feasible error budget, before claiming empirical preference. Empirically equivalent interpretations can still differ conceptually.

A simple failure criterion for the proposed apparatus-only account is to ask whether its supposedly determining information would let a predictor supplied with it name the first port. We can exclude that under specific assumptions. Bell constraints on a general theory use further premises including locality and setting independence. Kochen–Specker addresses noncontextual assignments. Neither justifies excluding all hidden-variable models for this single instrument.

## Minimal argument

Use the three dark ports in the earlier note with signals −1,0,1. Choose an equal coherent superposition of the three input labels. The detector may have arbitrarily detailed advance classical information λ, independent of the prepared input. For each λ assume the first-port responses on *all* inputs form a quantum POVM. Port j has probability zero on input j on average. Nonnegativity forces its probability to be zero for almost every λ. A positive effect with this zero annihilates basis vector j. Since it is bounded above by identity, its expectation in the equal superposition is at most 2/3. Even the best λ-dependent guess therefore succeeds at most 2/3 of the time. In the binary dark-port version the same argument gives 1/2.

This argument makes a strong assumption. A deterministic response that depends nonlinearly on the wavefunction at fixed hidden state need not be a POVM. A hidden input configuration also falls outside the detector-only premise. This result cannot exclude Bohmian mechanics or solve the measurement problem.

## Sharp bound if the entire ideal instrument is fixed

**Claim to review.** With the stronger constraints below, the best advance first-port guess has success probability

    31/66 + 2^(1/6)/44 ≈ 0.49520747079491.

Ignoring advance information gives 31/66 ≈ 0.46970. These are probabilities of naming the *first port before the trial*, not the last surviving label. Without the time and state constraints use only the simpler bound above.

Assume that conditional on the advance information the process is a causal quantum instrument. Its average must reproduce the exact unnormalized no-click state map at every possible interruption time, and the exact first-click state maps resolved by port and time, on all inputs. The interruption is externally chosen without advance notice. All probabilities refer to the original ensemble with no rejection. No access to the actual waiting time is granted to the predictor. This idealization is much stronger than matching count frequencies.

With inputs as rows and ports as columns, the matrix of rates is

    M = [[0,     1/6,  5/3],
         [5/12,  0,    5/12],
         [5/3,   1/6,  0  ]].

Write R=M1=(11/6,5/6,11/6). The no-click operator has diagonal exp(−Rᵢt/2). Each first-click operator is that diagonal multiplied by the diagonal of signed displaced amplitudes for the chosen port. Every resulting map has Choi rank one, so any positive completely positive submap is proportional to it. This follows by restricting its Choi matrix to the support of the rank-one matrix. The density statement follows almost everywhere by domination of the observed measures.

Group together all λ for which the predictor guesses the middle port. Let q be the initial mass of this group. Its subnormalized silent map is f(t) times the original silent map, f(0)=q. Its first-click maps have factors hⱼ(t). All factors lie between zero and one because the complement is also completely positive. Probability conservation up to each interruption, differentiated on each basis input, gives

    M h = f R − f′ 1.

Indeed the group survival probability on input i is f exp(−Rᵢt). It is absolutely continuous because the click probabilities are dominated by the original densities. Inverting M gives

    h_left = h_right = f − 6 f′/5,      h_middle = f + 6 f′.
    f′ ≤ min(5f/6, (1−f)/6).

The frozen paired and modular workers both recovered the two forms from the supplied conservation system. This was algebraic recovery. The paired worker found both in the enumerated forward table. Neural guidance was unnecessary.

The same edge equality holds separately in each predictor group, so the two edge guesses are interchangeable on the symmetric input. Let I=∫₀^∞ f(t) exp(−11t/6) dt. The joint probability of being in the group and seeing the middle port equals

    J = ∫₀^∞ (f+6f′) exp(−11t/6) dt /9 = (4I−2q)/3.

The unconditional middle probability is 2/33. Success is J + (1−q−2/33+J)/2 = 31/66 + 2I − 3q/2.

For fixed q take f as large as possible by attaining the derivative upper bound. Scalar comparison applies because the right-hand side is Lipschitz. For q≥1/6 this gives f=1−(1−q)exp(−t/6), with gain decreasing in q. For 0<q≤1/6 set q=exp(−5T/6)/6. Then

    f = q exp(5t/6)                         for t≤T
    f = 1−(5/6)exp(−(t−T)/6)               for t≥T.

Both h and 1−h are nonnegative. The gain is exp(−5T/6)/12 − (5/66)exp(−11T/6), maximized at T=log 2. The limit q=0 gives zero gain.

For attainability take the two groups with initial weights q and 1−q. Within the first use jump amplitudes scaled by √(hⱼ/f), and within the other by √((1−hⱼ)/(1−f)). The corresponding no-click survival factors relative to the base instrument are f/q and (1−f)/(1−q), respectively, from the conservation equation. At the optimum the denominators are positive at every finite time. The original first-click and silent maps return upon averaging. Resume the ordinary instrument after a click. This establishes attainability for the permitted instrument decompositions, not for a specified optical implementation. It does not postulate that a lab detector actually has these subgroups.

## Decision

The mathematical exclusion assumes quantum-linear response even after conditioning. It locates a premise a deterministic model must escape. It does not derive the first event. The earlier record likelihood admits the same classical explanation throughout the fixed readout protocol. Do not keep optimizing that record to distinguish these stories. No experimental data, robust tolerance for imperfect maps, independent review or priority determination is available. [Symbolic checks](../first_click/bound.py) cover conservation, integration and optimization only.

For context see [measurement randomness](https://arxiv.org/abs/2203.08624), [Bell](https://plato.stanford.edu/entries/bell-theorem/), [Kochen–Specker](https://plato.stanford.edu/entries/kochen-specker/) and [decoherence](https://plato.stanford.edu/entries/qm-decoherence/).
