# Research novelty audit and continuation rule

Date: 2026-09-05. Project: Calvin's quantum measurement research.

## Decision

Pause new detector/collapse simulations. The recent pointer-budget and recoiling-pointer calculations are applications or checks of established methods, with no established original physical contribution. Preserve their provenance and numerical results, but do not use different parameters, a new example, or an extra simulated component as evidence of novelty.

Calvin's standing instruction is to pursue work that remains undone, after checking the literature. The failure in the recent workflow was that literature searches identified overlap but did not change the decision to calculate. Search must determine whether a direction proceeds.

## What the audit established

| Proposed direction | Closest work and inspected evidence | Project decision |
|---|---|---|
| Show how a microscopic measurement yields a localized pointer and Born-distributed outcomes | Bassi and Salvetti, 2007, QMUPL measurement analysis, sections III–IV | Established within that model; do not repeat as a new explanation |
| Add pointer spreading and stochastic motion, then estimate collapse time | Same paper: equation 27 treats Gaussian widths; equations 28–35 treat random centers; section IV treats branch weights and reduction timing | The generic next step is already covered; a different complete two-body model is not automatically a substantive research gap |
| Include finite detector buildup | Bajoni et al., 2021, section V, equations 31–40 | Established topic; the project's deadline examples are benchmarks |
| Include spatially correlated collapse noise and cancellation in relative motion | Carlesso et al., 2016, arXiv v3 January 2017, equations 10–13 | Established mechanism; the project's 67-fold example is a known-kernel application |
| Reverse a force-driven mesoscopic pointer and examine residual loss | Renkel, arXiv:2606.22707, retrieved PDF v5, 20 August 2026; force-driven branches and thermal covariance in section 2 and appendix A.1, CSL benchmark in appendix A.2 | Existing proposal closely overlaps; no feasibility or correctness endorsement implied |

Sources:

1. [Bassi and Salvetti, The quantum theory of measurement within dynamical reduction models](https://arxiv.org/pdf/quant-ph/0702011). QMUPL is not identical to full finite-range CSL. Coverage of its measurement mechanism does not prove every extension is solved.
2. [Bajoni et al., Collapse dynamics and Hilbert-space stochastic processes](https://arxiv.org/html/2112.14580v1).
3. [Carlesso et al., Experimental bounds on collapse models from gravitational wave detectors](https://arxiv.org/pdf/1606.04581).
4. [Renkel, Can a Measurement Be Undone?](https://arxiv.org/pdf/2606.22707). The retrieved current PDF has a changed title relative to earlier versions. Its quantitative claims have not been independently audited here.

This is an overlap audit of the recent detector branch. It is not a novelty judgment on every claim in the original readable-selector theorem project.

## Mandatory decision before another research calculation

Write a short candidate statement containing all of the following:

1. **Exact question:** a mathematical or physical question with a defined system, assumptions, and observable or claim.
2. **Closest existing answer:** primary papers, inspected sections or equations, and what their results actually cover. Follow relevant references and newer versions where they may change the assessment.
3. **Specific missing feature:** an assumption, mechanism, or result absent from those analyses. Explain why it could change a physical conclusion. Absence from one paper is not sufficient evidence of a literature-wide gap.
4. **Why this is more than a substitution:** establish why changing numbers, thresholds, geometry, or adding a standard covariance calculation does not simply reproduce an existing result.
5. **Go/no-go:** proceed only when a defensible candidate gap survives the comparison. If covered, reuse and cite the result. If novelty remains uncertain, continue the literature check rather than launch another simulation.

Useful counterexamples, stronger theorems, or materially different predictions can qualify; a problem need not introduce an entirely new mathematical framework. A literature mistake only qualifies as a target when there is a specific demonstrated error, not disagreement with a paper's assumptions. Do not redirect the entire project into correcting a paper without relevance to the measurement goal.

Replication may be needed to verify a prerequisite, but must be brief, explicitly labeled, and tied to an already identified research question. It must not become the default output of successive continuation turns.

## Current status and next action

No candidate on this recent detector branch has yet passed this decision rule. In particular, the exact combination of a recoiling source, finite-range CSL, and evolving branch widths has not been shown here to be either wholly solved or materially novel. Treat it as unresolved literature status, not as newly discovered open physics.

The physical origin of collapse remains a major issue: [Carlesso's 2025 account, section 3.5](https://arxiv.org/html/2508.18822v1) explicitly distinguishes postulated GRW/CSL collapse from an explanation of its origin. But “find the origin” is too broad to authorize another arbitrary model as novel work. The next activity is to formulate and compare precise candidate questions, preserving Calvin's original goal of understanding outcome selection.

No new physics simulation was run for this audit. This record changes the continuation decision; it is not a promise that a bounded search can prove universal novelty.
