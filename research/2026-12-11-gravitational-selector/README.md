# December 11, 2026 — gravity, photons and the selector

**Status: no physical selection mechanism or experimental collapse signal established.** This project records attempted mechanisms, failures, mathematical constraints and numerical/source-data audits directed by Calvin Corbett. New calculations are unreviewed outside this AI-assisted project; no priority claim is made.

The latest [calibration and drift pass](calibration-drift-and-selection-limits.md) finds a gain-independent inconsistency among central fringe curves under the shared-state model, constructs ordinary CP drift countermodels, and separates uniform independent dephasing from mode-dependent event mixtures. It includes portable source observations and reproducible fits. No new experimental confidence limit is established.

**Current continuation.** [Random erasure of one of two probes](random-probe-erasure.md) tests the correlated-error loophole in the [weak-meter test](weak-event-probe.md). It follows the [superposed choice](coherent-choice.md) and [event extension](event-extension.md) from the [December 11 handoff](../../HANDOFF_ASTRA_6_3.md).

## 1. NOVEL WORK AND IDEAS — attempts and analyses developed here

The items below are this project's constructions and applications. They do not imply that the underlying mathematics is new; known ingredients are credited in section 2.

| Investigation | Result | Note |
|---|---|---|
| Random erasure after two independent probe interactions | At strength 0.7 the previous response fits either survivor but fails when both are read. Exact thresholds, minimum changes and a countermodel. | [Proof](random-probe-erasure.md) · [Checks](results/stdout/random_probe_erasure.txt) |
| Weak readout of a candidate event | Two strengths exclude an invariant Z calibration with independent copying errors in the sharp-marker circuit. Coupling bounds show what survives correlated errors. | [Proof and assumptions](weak-event-probe.md) · [Checks](results/stdout/weak_event_probe.txt) |
| Measurement choice in superposition | Single-control countermodel, separate reference test, sharp phase-damping threshold and high-contrast variant. Hidden calibration and conditional no signaling are extra assumptions. | [Proof](coherent-choice.md) · [Checks](results/stdout/coherent_choice_audit.txt) |
| Earlier event and delayed readouts | Every pair of three visible readouts admits the proposed calibrated event. All three exclude a common conditional qubit. A scalar alternative violates one hidden equivalence by a sharp amount. | [Proof and controls](event-extension.md) · [Output](results/stdout/event_extension_audit.txt) |
| Calibration and source drift | The central Y/Z marginal-contrast ranges are disjoint even with arbitrary positive constant port gains. Conventional CP drift fits the retained harmonic curves at both c=0 and c=0.2; complete apparatus calibration remains unresolved. | [Calibration and selection limits](calibration-drift-and-selection-limits.md) |
| Source filtering and event independence | Independent dephasing commutes through path-preserving CP filtering. Reduced source coherence cannot generally cap joint coherence when phase tags are retained. | [Filtering and independence](source-filtering-and-event-independence.md) |
| General path-diagonal event mixtures | The same supplied point matrix permits a maximum path-diagonal component near 45.66%, versus 4.23% for uniform independent dephasing. Different hypotheses; neither is a confidence limit. | [Assumptions and SDP witnesses](calibration-drift-and-selection-limits.md) |
| Conserving electron–photon–material emission | Opposite emission alternatives can have identical material recoil. Conservation does not force a path record or one outcome. | [Emission and data consistency](photon-emission-and-data-consistency.md) |
| Extra electron-path projection tested against actual tomography | Central-state compatible fraction 4.23%; unequal fixed rates 4.68%. Posterior upper tails around 10% are statistically/model dependent and are not a robust exclusion. | [Derivation, full-chain audit and limitations](photon-emission-and-data-consistency.md) |
| Scalar visibility correction | Dividing the supplied state's path coherences by 0.73 gives a nonpositive matrix. Ordinary phase-tag correlations supply a counterexample; raw visibility and normalized coherence must also be distinguished. | [Calibration test](photon-emission-and-data-consistency.md) |
| Ideal collective recoil selector | Exact unread classical-kick representation and an observable disturbance cost; fails as a universal fixed-frequency photon law. | [Collective recoil](collective-recoil-selector.md) |
| Photon parity bus and readable records | Receiver choice distinguishes informative records from unread dephasing. No unique outcome law follows. | [Photon noise](photon-noise-selector.md) |
| Transfer-event instrument | Can complete a record without the simple writing Zeno failure, but has a nonselecting unraveling and unitary dilation. | [Transfer-event note](transfer-event.md) |
| Gravitational localization, heat, clocks, memory and vacuum tests | The DP/GRW connection is investigated; several proposed shortcuts fail. The event law remains assumed. Earlier derivations retain their stated review limitations. | [Preserved earlier rounds](earlier-rounds.md) |

### Reproduction

Run `bash run_all.sh` in this directory. The new calibration pass alone is `bash run_all.sh --calibration-only`; its pinned dependencies are in [requirements-calibration.txt](requirements-calibration.txt), including CVXPY, Clarabel, SCS and matplotlib. The archive additionally uses SymPy and mpmath. The optional full-chain analysis also uses h5py. [Data provenance and instructions](data/README.md) explain the external 1.68 GB source file and the distinction between posterior samples and raw experiments.

The previous pass executed 17 archive/emission scripts. This pass executed the five new calibration/filtering scripts, including independent direct-Born and two-solver checks. Raw output and JSON are in [results](results/). Script completion does not certify every analytic/literature claim in the archive. The [calibration review](reviews/calibration-review.md) and [earlier emission review](reviews/emission-review.md) state what was checked and what remains open.

## 2. STUFF PEOPLE ALREADY DID — prior art and actual experiments

- The [random erasure comparison](random-probe-erasure.md#6-reproduction-and-limits) credits earlier work on feedback correction, sequential weak probes and conditional independence.
- The [weak-meter comparison](weak-event-probe.md#5-evidence-attribution-and-next-question) credits earlier work on measurement disturbance, qubit compatibility, binary couplings and contextuality.
- Quantum delayed choice, implementation-dependent interference, chained randomness bounds and Hardy ladders are prior work. See the [coherent choice references](coherent-choice.md#7-prior-work-verification-and-the-open-question).
- The [event literature map](event-frontier.md) credits qubit compatibility, steering, Helly's theorem, histories, single-device contextuality and Wigner's friend results. The finite test makes no priority claim.

- GRW/CSL/DP localization, momentum diffusion and heating are established collapse-model frameworks. The original repo's [sharp stationary-position heat theorem](../2026-12-outcome-selection/spontaneous-localization-heat-bound.md) specifies a restricted candidate class, not a universal price of every kind of selection.
- Translation-covariant dephasing has random-kick representations; quantum channels do not uniquely select a trajectory interpretation. The [earlier rounds](earlier-rounds.md) and [collective-recoil note](collective-recoil-selector.md) give the sources and limitations.
- Electron–photon recoil, coherent cathodoluminescence pair-state calculations and quantum erasure are already studied. The [latest note's primary-source table](photon-emission-and-data-consistency.md) credits Preimesberger et al. (2025), Yuge et al. (2026 preprint), Henke et al. (2025) and the two December 9, 2026 experiments.
- The positive-block contraction theorem behind the tomography test is established mathematics (Moslehian, Kian and Xu, 2019). The project applies it to a stated hypothesis and dataset; it does not claim to have invented it.
- Environment-assisted coherence, block coherence/asymmetry weights and tomography drift are established topics. The [calibration note references](calibration-drift-and-selection-limits.md#references) credit Chitambar et al. (2016), Bu et al. (2018), van Enk and Blume-Kohout (2013), and Proctor et al. (2020).
- [Published-summary bounds](electron-photon-data-audit.md) remain an earlier, broader audit. Their original no-data-access statement has been superseded by the actual-data pass.
- [Historical, external-code and frontier survey](research-directions.md) is a research map, not evidence that an independent GitHub proposal solves the measurement problem.

## 3. JUST IDEAS I HAVE — directions still open

Calvin asked whether gravity makes an unavoidable measurement (I80), asked to solve the selector itself (I81), suggested an expanding cosmic record, and clarified that his original intuition involved photons and noise. These questions motivate the attempted models; they do not establish their equations as laws of nature. See [I80–I81 and attribution](../2026-12-gravity-ideas/CALVIN_IDEAS.md).

The physical question remains: what local, conserving dynamics produces one actual event, fixes its sectors and timing, and has operational consequences beyond an ordinary environment record? The present pass identifies a concrete calibration inconsistency, establishes which filtering operations preserve the candidate test, and exposes event-independence assumptions. A calibrated joint likelihood and the physical rule selecting one outcome remain open.

### Four-path follow-up (prospective experiment)

[Four-path photon noise and selection witness](four-path-selector-witness.md) moves beyond the two-path calibration bottleneck: an exact classical-phase boundary for a known SIC marker geometry, measurement-only erasure ceiling under standard QM, all-trial loss-aware selector constraint and synthetic power calculation. No physical selector, experimental result or novelty claim. Prior-art context: Buscemi et al., Helm–Strunz and Kayser–Luoma–Strunz (see references in the note).

### Single-photon pair follow-up

[Single-photon circuit and loss-calibrated pair test](photon-pair-selector-test.md): explicit four-path analyzer; a sharp all-trial antisymmetric-weight bound for independent projection followed by common passive attenuation; matched on/off HOM overlap and delay tests. Conventional fresh phase kicks remain exactly equivalent to the proposed additional dephasing. Synthetic verification only; no experimental bound or physical selector claimed.

### Readable-noise and Bell randomness follow-up

[Can the noise know the outcome?](readable-noise-bell-tradeoff.md) develops a sharp finite-cycle tradeoff between predictor success, chained Bell mismatches and record-conditioned marginal setting dependence; explicit saturation, linear programming checks and setting-leakage extension. Established Bell randomness/relaxed Bell literature credited. Includes May 2026 randomness amplification context; no raw-data fit, physical event law, priority or observed anomaly.

### Born-rule race follow-up

[Born probabilities from competing clocks?](born-race-refinement-and-causality.md) distinguishes a conditional proportional-hazard derivation from a physical mechanism. Finite bins with uniform ties violate refinement; simple Brownian hitting times violate Born statistics. Spacelike antibunching defeats independent local actual-click races. A conditional latent-power inequality quantifies the cost of restoring anticorrelation by preallocating power. Source count arithmetic and synthetic checks, not a new experimental fit or novelty claim.

### Conserved-excitation transport follow-up

[Conserved excitation, first departure and stable outcome](conserved-excitation-first-record.md) compares the established minimal Bell first-exit law, unmonitored finite-band scattering weights, and projectively monitored detections in one autonomous local hopping model. Strong coupling separates near-certain first departure from tiny escape; asymmetric leads reverse the favored first and final labels. Known resolvent, trajectory and detection prior art credited. Synthetic checks only; no physical selector, experimental fit or verified novelty.
