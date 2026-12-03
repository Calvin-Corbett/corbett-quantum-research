# Physical source of collapse noise: literature audit

Date: 5 September 2026. Status: research triage; no new theory, experiment, or numerical simulation.

## Decision in plain language

The missing step is a physical mechanism that both shakes a quantum system and responds to it in precisely the way needed to produce definite outcomes with the observed odds. Writing that balance into an equation is possible and already established. Deriving it from independently specified underlying physics remains the candidate task.

This search found direct prior discussion of that task, including 2026 work. We must not claim the question, a generic noise-response balance, or a replacement noise spectrum as our discovery. None of the inspected sources supplies a verified, complete physical mechanism meeting our requirements. That is a bounded assessment of these sources, not proof that nobody has done it.

## Source comparison

| Proposal | What the inspected source supplies | What remains assumed or unfinished | Decision |
|---|---|---|---|
| Thermal/cosmological noise, including dark matter | Adler and Bassi compute consequences of specified noise correlations coupled to particle density. Section VI.4 explores a dark-matter interpretation. | That section explicitly assumes the coupling capable of reducing the state and defers its physical justification. | Reuse the phenomenology; another dark-matter spectrum alone does not fill our gap. |
| Complex fluctuations of spacetime geometry | Gasbarri and colleagues construct a collapse model and perturbative memory corrections. | The complex stochastic metric is assumed. In Section II, Eqs. (4)–(12), corrective terms are determined by requiring no faster-than-light signaling, rather than derived from independent microscopic metric dynamics. | A concrete comparison model, not the missing microscopic derivation. |
| Geometry–matter product constraint | Hossenfelder proposes a phenomenological gravitational model using a restricted state space and an all-at-once selection principle. | Section II.2 explicitly says the underlying dynamical law is unknown. The proposal changes measurement independence, so it also changes the assumptions of our earlier analysis. | A separate research direction; it does not directly complete our finite-memory mechanism. |
| Generalized trace dynamics (GTD) | Singh's May 2026 preprint computes a candidate correlator within an auxiliary construction. | The field representation, coupling, spatial structure and stochastic outcome law require extra assumptions or further derivations. | Closest candidate programme for the present source question, not an established physical theory. |

Sources for the rows:

1. [Adler and Bassi, *Collapse models with non-white noises II* (2008), Section VI.4](https://arxiv.org/html/0807.2846v3). Historical dark-matter numbers in this paper were not updated or used for a present-day prediction.
2. [Gasbarri et al., *Gravity induced wave function collapse* (2017), Sections I–II](https://arxiv.org/pdf/1701.02236). The perturbative construction does not establish arbitrary-coupling, exact finite-memory consistency.
3. [Hossenfelder, *How Gravity Can Explain the Collapse of the Wavefunction* (2025 preprint), Section II](https://arxiv.org/html/2510.11037v1). No independent validation of its claimed solution was performed.
4. [Singh, *Candidate collapse-noise correlators from Generalized Trace Dynamics* (May 2026 preprint)](https://arxiv.org/html/2605.29374v1). In particular, the structural-postulate ledger and Appendix A distinguish assumptions from computations. Its very low frequency spectral proposal is not evidence that collapse occurs in nature.

## Successor check: the closest programme already identifies the gap

[Singh's July 2026 preprint record](https://zenodo.org/records/21193650) explicitly identifies the missing projected fluctuation/response calculation and treats the required probability-preserving balance as conjectural. This is direct overlap with our proposed direction. The record's detailed abstract was read; the PDF request was rate-limited, so its proofs were not independently audited. The underlying paper is arXiv:2605.29374v1 (submitted 28 May 2026), verified Dec 2026.

The [August 9, 2026 follow-up record, version 5](https://zenodo.org/records/21858152) describes a framework and surrogate matrix-model calculations. (Record/date verified Dec 2026: record 21858152 is v5, published 9 August 2026, DOI 10.5281/zenodo.21858152; the same-title record 21795377 is the same work's v1, published 4 August 2026, DOI 10.5281/zenodo.21795377, and its page lists v5 as the newer version — the two records are versions of one work, not a contradiction. See TRACKER.md.) It expressly distinguishes those demonstrations from a derivation for GTD itself. Its stated next task is the regulated many-constituent measure and projected fluctuation kernel of the actual theory. The record was read; the linked PDF was unavailable through the retrieval attempt. Its claimed simulations and conclusions were not independently reproduced.

Consequently, a generic surrogate matrix simulation, equilibrium fluctuation–dissipation test, or subsystem-noise demonstration would repeat work already claimed in that follow-up. These are not approved as novelty-seeking experiments by this audit.

An additional screened candidate, [Wen's relativistic path-integral preprint, v3 submitted 17 April 2026 (manuscript dated 24 August 2026)](https://arxiv.org/html/2509.19377v3), uses modeled electromagnetic noise and, in Section III, a physical conditional measure with an innovation shift. Pinpoint confirmed in-text, Dec 2026: §III.2, "Conditional dynamics and the innovation superoperator" — "under the physical conditional measure the innovation has zero conditional mean, E[dW^in_μ | F_t] = 0" (a Girsanov-type shift induced by the normalization step). Section III as a whole shows the GKSL equation arising as the ensemble average of the collapse dynamics. This is relevant overlap. Its claim to derive collapse from a single physical origin requires a separate audit of that transition and the noise law; this search did not verify the claim or establish that the paper is wrong. It is not a confirmed completion on which to build predictions.

## One precise candidate task

**Within an explicitly specified microscopic interaction and statistical ensemble, derive both the effective branch-weight fluctuations and their response, then determine whether the resulting physical probability law yields Born-weighted outcome selection without an imposed probability correction.**

For the GTD candidate, this means the actual projected interaction and measure, not a freely chosen oscillator bath or an arbitrary random-matrix replacement. Calling something a projection does not specify which microscopic variables become observable branch weights. That identification must also be derived or clearly marked as an additional assumption.

This is an existing open task in the programme, not an original problem statement. We have not demonstrated that this programme is the best possible approach to the measurement problem, or that its assumptions are physically correct.

### Concrete acceptance check, using established mathematics

In a restricted two-outcome, white-noise effective description, write

\[
dp=a_S(p)\,dt+b(p)\circ dW.
\]

Here p is the weight of one outcome; the circle denotes Stratonovich integration. Standard conversion gives the Itô drift

\[
a_I(p)=a_S(p)+\tfrac12 b(p)b'(p).
\]

A microscopic derivation must compute both terms before we check whether this drift vanishes. Setting one term to cancel the other by definition simply reinstates the desired answer. Under the usual well-posedness and boundedness assumptions, zero Itô drift makes p a martingale. If outcome selection actually completes at endpoints, their probabilities then equal the initial weights. Zero drift alone does not prove that selection completes.

This is an established diagnostic, also central to the July proposal, not a new calculation. It does not replace the full finite-memory analysis: finite-memory processes may require joint hidden-state and preparation-history descriptions. Nor does a branch-weight test alone establish full no-signaling under arbitrary operations on entangled systems.

### Required physical consequence

A successful derivation must constrain something independently measurable, such as a relation between interference loss and an added force-noise or energy-transfer spectrum. The observable, size of the effect, nuisance backgrounds, and independent parameter determination must be specified. Merely choosing different hidden trajectories with unchanged accessible predictions is not a new experimental prediction.

We have no derived numerical prediction of this kind yet. If the interaction, physical-time mapping, or ensemble can be freely adjusted to fit both effects, the prediction remains underdetermined.

## Stop/go boundary

- **Go:** inspect an explicit microscopic interaction and ask whether its projected response is nonzero and actually calculable from its specified measure. Document any unresolved definition before calculating.
- **No go yet:** simulate a replacement bath, tune a compensating drift, scan spectra, or claim a discovery from a missing search result.
- **Completion condition:** a source-derived probability law plus a physical prediction, or a clearly scoped obstruction for that specific source.

No research experiment was run in this audit. No new theorem or solution to the quantum measurement problem is claimed.
