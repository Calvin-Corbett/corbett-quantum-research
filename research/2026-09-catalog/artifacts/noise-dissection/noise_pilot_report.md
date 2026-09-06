# Noise dissection: first measured-data pilot

5 September 2026. Directed by Calvin. Status: completed analysis of a published **figure trace**, not a new experiment, discovery, or analysis of the authors' complete raw recording.

## Plain-language result

Dissecting noise is a reasonable way to investigate what creates it. This first attempt found **no extra predictive value from the selected event features**. It provides no evidence that the noise selects a quantum measurement outcome.

The trace mostly jumps between two levels. We catalogued how long each stay lasted and its amplitude. A predictor using those event details plus recent signal values had **25.69% higher mean squared prediction error** on a later part of the recording than a predictor using recent values alone. It improved in only 2 of 8 coarse time blocks. This is a result about these two predictors on this short record, not proof that event analysis cannot work.

Adding a delayed reversed copy increased the peak by approximately 26.4%, and increased RMS amplitude too. The output is fully accounted for by the specified addition operation; a larger peak is not a new force or evidence of collapse.

## Literature check completed before scoring

The nearest source is Ye and colleagues' [Characterization of individual charge fluctuators in Si/SiGe quantum dots](https://arxiv.org/html/2401.14541v2). They already analyze switching noise using Allan variance and factorial hidden Markov models. Their reconstruction of individual contributors is prior work, not our discovery. The [public repository](https://zenodo.org/records/10568688) supplies MATLAB figure files. It predates the revised paper, so archive figure numbers differ from the revised article. Full raw data require an author request.

The method background includes Schreiber and Schmitz's [Surrogate time series](https://arxiv.org/abs/chao-dyn/9909037), which discusses prediction, reversal and the limits of interpreting noise tests. A newer [2026 RTS characterization paper](https://arxiv.org/html/2510.10752v2) also uses level identification and dwell statistics; its data require an author request. No authors were contacted.

The scoped question for this pilot was whether a simple causal event representation improves later-value prediction beyond a linear history model on the first transport-peak figure trace. This is a calibration and reproducibility exercise using established methods. Neither this literature search nor the calculation establishes that this exact comparison is novel.

## Data and provenance

- Archive: `figRepo.zip`, from https://zenodo.org/api/records/10568688/files/figRepo.zip/content
- Archive MD5 verified against repository: `315ae1687875f62cec7a09eaa3f4b51b`.
- Member: `fig1c_tseries_1st.fig`.
- Member SHA256: `08720985548cce777399392c0426988b6833b4e63c38cbc2dcb688acc910711f`.
- 4,096 samples; stored time spacing 0.0166665 seconds, approximately 60 Hz; 68.266 seconds of sample coverage.
- Numerical line data were recovered from MATLAB's MCOS subsystem. The blue measured series was used; the separate red fitted series was excluded from fitting and scoring. This is numerical extraction, not visual digitization.
- Values are retained in the figure's stored reflectometry signal coordinates. Absolute units, conversion to electrochemical potential, instrument filtering and clipping history were not independently verified. The main paper describes downconverted RF reflectometry, approximately 60 Hz sampling and a cryogenic Si/SiGe device. Stored coordinates must not be relabeled as microelectronvolts merely because a converted secondary axis exists.
- Public figure selection and earlier author processing limit inference. This is not an independently acquired or fully blind replication.

## Frozen comparison and catalogue

The analysis script specified the first transport peak, split, features, lag choices and scoring procedure before prediction errors were computed. No settings were changed after inspecting those scores.

First 2,048 samples: fit all parameters. Reserve a 120-sample guard before later prediction origins. Predict the value 60 samples (about one second) ahead. Training targets remain entirely within the first half. There are 1,868 later predictions, but overlapping horizons make their errors dependent.

The baseline is ridge linear regression on current and past signal values at offsets 0, 1, 2, 4, 8, 16, 32, 64 and 120 samples. The event model adds the current threshold-defined level, logarithm of elapsed dwell time, their interaction, logarithm of the previous completed dwell length and its mean amplitude. All features are causal: no future dwell duration or author-supplied inferred trajectory enters prediction. Both models standardize features using training data only, use ridge penalty 1 and leave the intercept unpenalized. This is a simple baseline, not a fitted physical switching model or an exhaustive spectrum-matched null test.

A two-means fit on the first half produced levels 0.07598999 and 0.08345075, with threshold 0.07972037. No smoothing was added. Contiguous threshold-defined runs yield 19 dwell intervals, of which 17 are complete and 2 are record-boundary censored. A very brief threshold excursion is retained rather than silently removed. These labels describe signal levels, not independently verified microscopic states. Threshold sensitivity and alternative classifications were not tuned on the confirmation segment.

| Later prediction metric | Linear history | History plus event features |
| --- | ---: | ---: |
| Mean squared error, stored signal units squared | 0.00000921158 | 0.00001157808 |
| Relative error change | Reference | 25.69% worse |

Four-second blocks were used only to show temporal consistency; the final block is shorter. No independent-sample p-value or reliable confidence interval is claimed. Seventeen complete dwells are too few for a strong test of subtle event memory, particularly with several fitted features. Overfitting and changes over time are plausible explanations of the worse performance, not established causes. This one negative model comparison does not rule out all useful event representations.

## Reversal and mixing

Direct reversal preserved dwell lengths and extrema in reverse order. Fourier power differed only by floating-point error, with relative maximum difference 3.43 × 10⁻¹⁶. These are expected identities.

The normalized cubic increment statistic was −0.4383, −0.1788 and +0.0344 at lags 1, 6 and 60 samples. Reversal changed each sign exactly as expected. **These values were not calibrated against a fitted reversible null**, so no statistically established time asymmetry is claimed. A nonzero value in one short record is insufficient.

For a fixed offline mixing example, subtract the training mean, reverse the full captured trace, delay that copy by 60 samples and add over the shared support with each gain 1/√2. No circular wrapping is used. Original peak magnitude over the comparison support was 0.00716456; mixed peak was 0.00905489. RMS changed from 0.00321266 to 0.00346535. Equal coefficient norm does not mean equal output energy when the copies are correlated. The mean-square identity including the interference cross-term held to machine precision. This edits a completed recording; it neither predicts its future nor measures a medium responding to physical replay.

## Decision and next useful step

Continue only as a bounded investigation of noise mechanisms. The user's education level does not determine whether an idea survives a test. The burden is on the analysis to state a prediction and show that it works.

This record does not justify more categories, searches for a best delay, or a claim about fundamental randomness. A useful next empirical test requires longer independent recordings with many more switching events and documented sensor response, ideally across controlled temperature or voltage changes. Compare against a fitted switching-source model and reserve independent records for confirmation. Check the exact source's previous analyses before doing so.

The measurement-problem bridge remains missing: specify how a demonstrated noise mechanism couples to the particle and detector, then predict a measurable difference between loss of interference and selection of one outcome. Offline signal processing alone does not supply that bridge.

## Reproduction

Run `analyze_noise_pilot.py` using Python with NumPy, SciPy and Matplotlib. It downloads the unchanged source archive if needed and verifies its checksum. It writes `published_trace.csv`, `dwell_catalogue.csv`, `heldout_predictions.csv`, `pilot_results.json` and `noise_pilot.png`. The accompanying ZIP contains the script, extracted trace, results, catalogue, predictions and plot. The 25 MB source archive is reproducibly downloadable from the recorded URL.
