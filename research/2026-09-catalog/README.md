# Quantum research catalog — September 2026

**Start here for the accumulated research and Calvin’s ideas.** This catalog adds the available September 4–6 working notes to the original selector repository. It preserves both promising calculations and failed branches. Nothing here establishes a solution of quantum measurement, a newly observed physical effect, or independently confirmed research priority.

- [Calvin’s 28 ideas, questions and research instructions](CALVIN_IDEAS.md)
- [AI mathematical-pattern search tool proposal](AI_PATTERN_SEARCH.md)
- [Findings in machine-readable form](findings.json)
- [Artifact inventory, provenance and hashes](artifact-manifest.json)
- [Verification and reproduction guide](REPRODUCING.md)
- [Source attribution and third-party data](SOURCES_AND_PROVENANCE.md)
- [Original selector statement](../../selector-problem/selector-statement-v3.md)

## Current assessment

The original ambition remains an account of one actual outcome and a search for mathematical structure that existing descriptions may lack. The work produced restricted proof drafts, useful model failures, literature corrections and applications of known methods. The most recent branches show that an autonomous additive-noise mechanism fails a quantum-oscillator benchmark, that a jointly evolving environment can evade that particular failure, and that recovering excited-state statistics then requires changing or justifying the detector-readout assumptions. Arbitrary feedback or detector maps can fit a target while leaving its origin unexplained.

**Numerical agreement checks algebra in a model; it is not an experiment or independent expert review.** “Proof draft” means an argument is supplied for review, not that the catalog has certified it. “Unverified novelty” never means “new.” Many calculations intentionally reuse established work and are labeled accordingly.

## How this catalog is organized

This catalog is split into three sections, per the repo structure:

### 1. Novel work and ideas — Calvin's original contributions

Candidate-novel work in this catalog, each with its honest status (none peer reviewed, priority unverified unless stated):

- R01 — the restricted finite-dimensional continuous-time semigroup construction (proof draft).
- R04 — the correction candidate for Feng, Vedral & Marletto's Eq. 13 (the printed negativity is nonnegative and cannot be a negativity; corrected conditional mean derived). The error identified is in a third-party paper; the correction itself is this project's candidate contribution, unreviewed.
- R11 — the absorbing two-outcome prototype with its beta-law outcome formula and pause identity (conditional toy model).
- R29/R30 — the noise-revival obstruction and coupled-noise derivations (scoped proof candidates).
- R15/R16 — the joint-state and gravity-clock calculations (toy-model results).
- The research-novelty gate itself (R24): a methodological correction, not a physics result.

Everything else in the findings table is an application, audit, or benchmark of known methods — see §2.

### 2. Stuff people already did — prior art

The consolidated bibliography for this catalog is in [SOURCES_AND_PROVENANCE.md](SOURCES_AND_PROVENANCE.md). The load-bearing prior work includes: Lewis (1996) spectral optimization (R06/R07); Tilloy & Wiseman (2021) Bohmian recasting of non-Markovian collapse models (R03/R28); Tilloy & Diósi (2016) shared-control structure (R03); Feng, Vedral & Marletto (2026) monitoring calculation (R03/R04); the Ye et al. figure dataset (R19); and the collapse-model, filtering, and stochastic-electrodynamics literature cited per-note. When a note's result turned out to be established mathematics, that narrowing is recorded in the findings table (notably R06/R07) rather than hidden.

### 3. Just ideas I have — the raw backlog

Calvin's 28 ideas, questions and research instructions (I01–I28) are in [CALVIN_IDEAS.md](CALVIN_IDEAS.md). Ideas live here until developed: when one becomes a project it moves to §1 with its results (e.g. I10/I21/I22 developed into the December spacetime toy), and anything that turns out to be someone else's result moves to §2 with a source (e.g. the shared-control novelty premise, narrowed by R03).

## Findings and branch outcomes

| ID | Branch | Status | What it establishes or leaves unresolved |
|---|---|---|---|
| R01 | [Continuous-time locality witness](artifacts/selector-extension/flagged_semigroup_note.md) | Proof draft; priority unverified | Flagged finite-dimensional semigroup with a claimed exact visibility threshold. It does not settle the full infinite-dimensional continuum gap. |
| R02 | [Single-outcome convergence](artifacts/measurement-step/measurement_step.md) | Established-method application | Conditional continuous-measurement convergence; does not independently explain why an actual outcome exists. |
| R03 | [Prior-art and monitoring audit](artifacts/literature-audit/selector_literature_audit.md) | Literature audit; correction candidate | Identifies familiar filtering results and a possible inconsistency in a printed monitoring equation; revises the shared-control novelty premise. |
| R04 | [Monitoring-only entanglement correction](artifacts/monitoring-correction/corrected_monitoring_note.md) | Correction candidate; unreviewed | Restricted two-position-qubit calculation; not the entire gravity-plus-feedback theory. |
| R05 | [Event-structure stability](artifacts/event-structure/event_structure_note.md) | Proof draft; priority unverified | Bounded self-adjoint stability construction in von Neumann algebras; actual event occurrence remains open. |
| R06 | [Imperfect single-state survival](artifacts/record-survival/record_survival_technical_note.md) | Application; originality narrowed by later audit | Entropy/survival estimate with extremal examples; read the spectral audit before assessing novelty. |
| R07 | [Spectral audit of survival bound](artifacts/survival-audit/survival_audit.md) | Known-method reduction | Shorter proof via standard spectral optimization; no outcome-selection result. |
| R08 | [Whole-family measurement stability](artifacts/measurement-composition/measurement_composition_note.md) | Proof draft; priority unverified | Aggregate-error bound and dimension-dependent counterexample; individually good tests can miss collective failure. |
| R09 | [Readable copies and calibration](artifacts/readable-records/readable_records_note.md) | Known-method application | Many agreeing, repeatable records do not repair a misidentified measurement basis. |
| R10 | [Disturbing readers and state memory](artifacts/assumption-audit/assumption_audit_note.md) | Scoped toy-model audit | Destructive readout can still leave informative records; proposed moment-only state fails a continuation-closure test. |
| R11 | [Alternative finite-time reduction rule](artifacts/textbook-reopening/textbook_reopening_note.md) | Conditional toy model | Endpoint selection at a tuned balance; pause protocols alter the predicted frequencies. |
| R12 | [Reuse of the same influence](artifacts/reuse-audit/reuse_audit.md) | Toy-model failure | Memory of the previous result changes later frequencies, even at the tuned rate balance. |
| R13 | [Fresh-reservoir repair](artifacts/reservoir-audit/reservoir_audit.md) | Known-method conditional repair | Independent unbiased incoming components can reset memory; this does not derive the special balance or initial law. |
| R14 | [Powered copying amplifier](artifacts/powered-copy-audit/powered_copy_audit.md) | Known-method conditional model | Copying dynamics can amplify a definite initial population; its quantum initialization remains unexplained. |
| R15 | [Joint-state collapse jumps](artifacts/joint-state-audit/joint_state_audit.md) | Toy-model failure | Correct final frequencies coexist with preparation-dependent intermediate predictions. |
| R16 | [Gravity and event timing](artifacts/gravity-clock-audit/gravity_clock_audit.md) | Known-method conditional repair | State-dependent event rates repair the chosen average evolution; a gravity timescale does not explain the jump law. |
| R17 | [Gravity sourced by a monitored signal](artifacts/gravity-feedback-audit/gravity_feedback_audit.md) | Literature audit and benchmark | In the inspected construction localization is supplied to source gravity; feedback alone is not its derivation. |
| R18 | [Noise-event analysis protocol](artifacts/noise-dissection/noise_dissection_protocol.md) | Literature-grounded proposal | Spike/dwell classification, reversal, delay, controls and source attribution; not a discovery claim. |
| R19 | [Published-figure noise pilot](artifacts/noise-dissection/noise_pilot_report.md) | Negative result on limited data | Selected event features worsen held-out prediction MSE by 25.69%; no collapse signal or full raw-data analysis. |
| R20 | [Collapse versus missed-noise calibration](artifacts/collapse-calibration-audit/calibration_audit.md) | Model-specific identifiability audit | An exact ambiguity requires a calibrated physical intervention; a longer record alone cannot resolve it. |
| R21 | [Levitated apparatus assessment](artifacts/levitated-apparatus-audit/apparatus_assessment.md) | Conditional experimental-design assessment | Published efficiency is not the independent calibration required by the preceding calculation. |
| R22 | [Pointer collapse budget](artifacts/collapse-pointer-budget/pointer_budget.md) | Conditional CSL benchmark | Accumulate branch-dependent mass arrangement over the measurement history; no physical source derived. |
| R23 | [Recoil of the pointer force source](artifacts/recoiling-pointer/recoiling_pointer.md) | Conditional CSL benchmark | Correlated motion changes the collapse estimate; not a new collapse theory. |
| R24 | [Research novelty gate](artifacts/research_novelty_gate_2026-09-05.md) | Methodological correction | Literature checks must affect go/no-go decisions; parameter changes and reproductions do not establish novelty. |
| R25 | [Finite-memory collapse equation comparison](artifacts/collapse_memory_comparison_2026-09-05.md) | Scoped equation audit | Fresh-start derivative obstruction in the specified model; known history-dependent constructions remain distinct. |
| R26 | [Explicit colored-noise response](artifacts/colored_noise_response_equation.md) | Established-method specialization | State-dependent response can produce Born-weight endpoint concentration in the declared setting; physical source is assumed. |
| R27 | [Physical source of collapse noise](artifacts/collapse_source_audit_2026-09-05.md) | Bounded literature audit | No inspected source supplied a verified complete mechanism meeting the project requirements; not a universal absence proof. |
| R28 | [Assumption dependency map](artifacts/assumption_dependency_audit_2026-09-06.md) | Conceptual and mathematical audit | Separates R2 readability, wavefunction completeness and universal unitarity; keeps theorem premises explicit. |
| R29 | [Autonomous-noise revival obstruction](artifacts/noise_revival_obstruction_and_repair_2026-09-06.md) | Scoped proof candidate; novelty unverified | Fresh OU innovations prevent the target ground-state distribution in the stated limit; feedback and node-sector repairs audited. |
| R30 | [Coupled noise and detector boundary](artifacts/coupled_noise_and_detector_boundary_2026-09-06.md) | Known-method application and scope check | Joint bath fixes ground-width stability; finite-angle statistics obstruct direct linear readout; arbitrary detector fits remain circular as derivations. |

## Corrections and dependencies to read together

- **Survival:** read R06 together with R07. Its central optimization step was recognized as established mathematics; the later audit narrows the originality assessment.
- **Continuous time:** R01 supplies a restricted finite-dimensional continuous-time construction. It does not close the original general continuum/infinite-dimensional gap.
- **Claim 1:** a conditioned-dilation argument is not by itself an identification with every proposed Bohmian-variable representation. The gap in the original statement remains.
- **Shared-control novelty:** the old blanket assertion in OPEN-ITEMS item 7 is unsafe. R03 identifies relevant existing models; the project still needs precise translation into its own resource and event definitions.
- **Collapse prototypes:** R11 → R12 → R13 → R14 records initialization, reuse-memory and source-law problems. R15 → R16 → R17 records preparation dependence and what gravity feedback actually supplies.
- **Detector studies:** R18–R23 are protocols, a limited published-data pilot, calibration audits and conditional benchmarks. They contain no experimental collapse detection.
- **Latest noise path:** R29’s additive-noise obstruction does not apply to every coupled environment. R30 explicitly demonstrates this and separately states the direct-readout premise of its known finite-angle obstruction.

## Scope of the archive

The 30 index entries link the principal notes; additional plain-language summaries, code, historical JSON results, derived data and final figures live beside them. Two recent reports retain their full inline reproduction code and also have [standalone companion scripts](reproduce/).

The notes are historical snapshots, with their own dates and qualifiers. Phrases such as “not published” or “no repository changed” inside them refer to when that research was performed; this catalog is the later publication step. Existing mathematical claims were not silently rewritten or upgraded during publication. Conversation-local links were converted to repository-relative links, with edits recorded in the manifest.

The available conversation supplies the idea catalog. The older full historical-discovery/Claude comparison transcript was not recovered. No missing dialogue, proof, experiment or priority date has been invented. Unrelated documents surfaced by retrieval are excluded.

Duplicate ZIP packages, temporary render pages and downloaded third-party papers are not mirrored. The relevant original source links, project notes, final project figures, code and selected derived datasets are retained. The full third-party figure archive can be retrieved by the pilot script from its credited source.

The original selector statement, verification scripts and Lean drafts remain in their original locations. Their historical verification status has not been upgraded by adding this archive.
