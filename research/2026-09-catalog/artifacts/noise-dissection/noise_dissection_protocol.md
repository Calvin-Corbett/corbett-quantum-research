# Noise dissection: literature-first research protocol

5 September 2026. Directed by Calvin. Status: literature review and analysis design only. No new simulation, hardware experiment, or recorded-noise analysis was run in this step.

## Working instruction

Before each new scientific simulation or proposed experiment, check the closest published work and record: the exact question, the closest sources, what they already establish, what remains unresolved, and why the proposed calculation adds information. Label a reproduction as a reproduction. Do not infer novelty from an unsuccessful search. Carry this rule forward for the research project.

## The question

Can fluctuations be separated into recognizable event types whose shape, order and timing reveal physical mechanisms obscured by averages? Can reversal, delay and controlled interference distinguish those mechanisms? A later, separate question is whether a demonstrated mechanism affects quantum outcome selection.

Noise need not be featureless. Detecting structure rejects particular simple noise models; it does not by itself establish determinism, fundamental randomness, or a collapse mechanism.

## Closest work found

* **Individual sources inside quantum-device noise.** Ye and colleagues analyze Si/SiGe quantum-dot noise using amplitudes, switching times, Allan variance and factorial hidden Markov models. Their time traces were modeled with different numbers of two-level fluctuators. They also tested temperature and voltage dependence to constrain physical mechanisms. This closely matches the idea of dissecting a complicated trace into distinct contributors. We have not independently verified their source reconstruction. [Characterization of individual charge fluctuators in Si/SiGe quantum dots (2024)](https://arxiv.org/html/2401.14541v2).
* **Information beyond the usual noise spectrum.** Sung and colleagues experimentally reconstructed the power spectrum and a higher-order spectrum of engineered non-Gaussian noise with a superconducting qubit. Their result links noise structure that the power spectrum misses to qubit phase behavior. It does not establish objective collapse. [Non-Gaussian noise spectroscopy with a superconducting qubit sensor (2019)](https://www.nature.com/articles/s41467-019-11699-4).
* **Reversal and comparison records.** Schreiber and Schmitz discuss time-reversal asymmetry, predictive statistics and surrogate records that preserve selected ordinary statistics. They emphasize that rejecting a null model does not identify a unique mechanism; measurement distortion and nonstationarity can matter. [Surrogate time series (2000)](https://arxiv.org/abs/chao-dyn/9909037).
* **Spike definitions can create apparent patterns.** Laurson, Illa and Alava show that cutting signals at a threshold can split bursts and change waiting-time statistics. This directly affects amplitude/duration catalogues. [The effect of thresholding on temporal avalanche statistics (2008)](https://arxiv.org/html/0810.0948v1).

These are prior methods to use, not discoveries to repeat as new physics. A worthwhile next application needs a specific data source and a question not already answered for that source.

## Data status

No unexplained physical-noise recording has been supplied or analyzed. The 2024 quantum-dot study's public repository contains MATLAB figure files, while its raw data require an author request. Figure traces must not be relabeled as complete raw measurements. [Repository description](https://zenodo.org/records/10568688).

The 2019 qubit paper states that data and code may be supplied by its authors subject to sponsor permission. No author was contacted. Its engineered-noise demonstration is a literature benchmark, not a raw dataset currently in hand.

A suitable recording must include timestamps or sampling rate, units, sensor bandwidth, filtering, gain, clipping/saturation information, and experimental conditions. Preserve the untouched recording. If only processed traces are available, restrict conclusions to the information that processing retained. Mathematical white noise is not itself a finite-amplitude sampled waveform; its measured spikes depend on bandwidth and sampling.

## Event catalogue

For a calibrated baseline b(t), define an event using a specified threshold on the residual x(t)-b(t). Begin with both positive and negative excursions. Record the threshold and the original samples for every event. Treat boundary-truncated events separately. A later hysteretic detector may be useful, but must be distinguished from the symmetric threshold definition used for reversal identities.

| Feature | Definition or question |
| --- | --- |
| Time and sign | When does it start, peak and end? Is the excursion positive or negative? |
| Height | Peak residual in physical units; also keep the baseline and threshold. |
| Duration | Time above the declared threshold, with sampling uncertainty. |
| Area | Integral of the excursion above threshold; specify the sign convention. |
| Squared amplitude integral | Integral of residual squared; call it physical energy only with a justified calibration. |
| Rise and fall | Time from start to peak and peak to end, with a symmetric rule for flat peaks. |
| Internal structure | Subpeaks, ringing, oscillation frequencies and shape. |
| Neighbours | Previous and following waiting times, event heights and event types. |
| Other sensors | Coincidences and delays across independently calibrated channels. |

Keep these measurements continuous before forcing them into bins. Fit any categories on a training section and freeze their definitions for later data. A category is useful when it improves a declared prediction or distinguishes an independently controlled physical condition. Subdividing until each event has its own category explains nothing.

Telegraph signals deserve a separate representation: sustained levels, jump sizes and dwell times. Do not force long plateaus into a short-spike catalogue when a switching-source model is appropriate.

## What reversal can and cannot show

For a real sampled trace x[n], define reversal r[n]=x[N-1-n]. With the same baseline and a reversal-symmetric event definition, reversal preserves each complete event's height, duration, area and squared-amplitude integral. It swaps rise and fall and reverses event order. Consequently, comparing only height/duration histograms cannot reveal a difference between that record and its reversal.

The ordinary Fourier power spectrum is also unchanged: the reversed Fourier transform differs from the complex conjugate of the original only by a unit-modulus phase. This is an identity, not evidence that the physical source is time-reversible.

A useful directional statistic is

\[
A(\ell)=\frac{\operatorname{mean}_n[(x[n+\ell]-x[n])^3]}
{\operatorname{mean}_n[(x[n+\ell]-x[n])^2]^{3/2}}.
\]

It is undefined if the denominator is zero. Exact reversal changes its sign. That sign flip alone is also an identity. The scientific question is whether its magnitude is inconsistent with an explicit reversible reference process after accounting for finite samples, trends, sensor response and chosen lags. Zero does not prove reversibility: this statistic can miss structure, including symmetric non-Gaussian effects.

Additional directional questions include whether a large event tends to precede a cluster of smaller ones, whether rise/fall asymmetry depends on duration, and whether forward history predicts events better than the corresponding reversed histories. Quantify uncertainty and test held-out records.

## Keep the transformations distinct

| Transformation | What it does | Appropriate purpose |
| --- | --- | --- |
| x(t) -> -x(t) | Flips polarity, not time | Compare positive and negative responses; cancellation control |
| x(t) -> x(T-t) | Reverses a completed recording | Examine event order and rise/fall asymmetry |
| x(t) -> x(t-tau) | Shifts the record | Alignment and boundary control; isolated event shapes are unchanged |
| Original plus delayed copy | Changes the combined signal through known interference | Measure delay-dependent reinforcement and cancellation |
| Original plus delayed reversed recording | Mixes two correlated waveforms | Offline focusing/mixing test with an explicit reference time and overlap window |
| Re-emission into a medium | Drives a new physical response | Test the medium's dynamics; not equivalent to editing an array |

Physical playback of a reversed recording occurs after acquisition. It cannot use future values of an unknown ongoing signal. For mixing tests, declare gains, delays, duration, energy accounting and overlapping support. Do not wrap the end of a finite recording to its beginning unless the experiment is actually periodic. Peaks predicted by the known mixing/filter operation are a baseline, not evidence of a previously unknown force.

## Controls and decision criteria

1. Split data into contiguous discovery and confirmation sections before choosing event classes or promising delays. Use a guard interval longer than relevant correlations when appropriate.
2. Measure amplitude distribution, spectrum and ordinary correlations first. Check for drift, clipping, ringing, dead time and changes in apparatus state.
3. Specify the reference hypothesis. Options include independent samples with the same amplitude distribution; a fitted correlated Gaussian process; amplitude-adjusted Fourier surrogates with checked spectral mismatch; or a fitted switching-source model. These answer different questions.
4. Apply the identical detection and analysis pipeline to the record and reference records. Threshold scans and delay scans require multiplicity control; do not report only the best setting. IAAFT surrogates are approximate constrained references and their fit and assumptions must be checked.
5. Compare a baseline predictor with one using the proposed event categories and history. Confirm the improvement on untouched data, with uncertainty that accounts for temporal dependence. A visible cluster or a power-law-looking plot is insufficient.
6. Only after a reproducible discrepancy is identified, propose a physical mechanism and test a discriminating intervention. Choose the changed parameter from the mechanism: delay, coupling, temperature, drive strength or number/size of coupled elements. Recheck prior literature for that exact intervention before simulating it.

The target is an unexplained, repeatable effect with predictive value. More elaborate structure in a stochastic process can be real without making the process deterministic. No finite classification can settle every possible deterministic versus stochastic explanation.

## Connection to the measurement project

Keep three outcomes separate: discovering structure in a recorded signal, identifying what physically creates that structure, and showing that the mechanism selects a quantum outcome. A quantum-device noise source can alter interference without solving the measurement problem. A candidate mechanism must specify its coupling to the full particle–detector state and predict what changes under controlled reversal or feedback.

Immediate next work: resolve an adequately documented accessible recording, check the original analysis for the exact proposed question, then produce the event catalogue and directional tests. No new physical mechanism or empirical pattern is claimed by this protocol.
