# Henke electron–photon calibration and drift source audit

Audit date: 2026-12-11. Scope: the public source artifacts for Henke, Jeng,
Sivis and Ropers, DOI [10.1038/s41567-026-03508-9](https://www.nature.com/articles/s41567-026-03508-9),
and dataset [10.5281/zenodo.22145272](https://doi.org/10.5281/zenodo.22145272).
No supplied notebook or MATLAB program was executed. Numeric artifacts were
read by our own code; source plotting code was inspected as text.

## Finding

The source files support a reproducible **descriptive joint fit of processed
fringes and photon polarimetry**, and contain useful retained drift summaries.
They do not identify a complete calibrated sampling likelihood for all settings.
Raw integer coincidence images exist for one photon setting, but the corresponding
background images, image-transformation weights, setting chronology, and complete
per-event data are absent from this archive. A physical-state least-squares fit is
therefore an honest model-consistency exercise; its residuals cannot automatically
be converted into a statistical confidence interval for collapse or dephasing.

### Portable outputs

- [henke_calibration_data.json](data/henke_calibration_data.json) (163 kB): all three phase/intensity vectors,
  separate fitted curves, exact ideal waveplate projectors, both display
  normalizations, selected left/right polarimetry arrays, and source hashes.
- [henke_drift_summaries.json](data/henke_drift_summaries.json) (41 kB): retained 17-entry X and 80-entry Z
  count/amplitude/phase arrays and descriptive diagnostics. Acquisition-entry
  meanings are explicitly unresolved.
- Optional parser output `henke_retained_pattern_summaries.json` (not committed; 878 kB): the full numeric contents of
  the selected SI4 dictionaries and aggregate coincidence-lag histogram.
- [npy_schema.json](data/npy_schema.json) and [coincidence_image_schema.json](data/coincidence_image_schema.json): data inventories.
- [extract_calibration_data.py](data/extract_calibration_data.py) and [inspect_pattern_data.py](data/inspect_pattern_data.py): our parsing and
  diagnostic code. The latter restricts the NumPy pickle reader to the four
  numeric-array construction classes used in these source files.

## 1. Actual observations and derived curves

`Data/Figure3d_interference_pattern.mat` contains:

| Setting label | QWP, HWP | Phase field | Number of spatial samples | Port-intensity fields |
|---|---|---|---:|---|
| X | 30°, 28° | `phiX` | 201 | `photonX1`, `photonX2` |
| Y | 74°, 80° | `etaY` | 101 | `photonY1`, `photonY2` |
| Z | 30°, 95° | `phiZ` | 251 | `photonZ1`, `photonZ2` |

Every intensity is noninteger, already processed. The phase vectors retain
spatial order and wrap repeatedly through one cycle; they are not a chronological
series. The `t` field has 100 equally spaced values from zero to 2π and is the
coordinate of the six `fit*` curves. **It is not acquisition time.** The fitted
curves are derived observations and must not be included as independent data.

`SI_Figure6_fitted_interference_patterns.mat` contains exactly the same numeric
arrays as the Figure3d file. Treating it as another measurement would double-count
the data. Neither file contains observation variances, a covariance matrix,
per-pixel counts before subtraction, or exposure information.

The read-only `Figure_2+3.ipynb` divides both ports by the largest value of their
two fitted curves to draw the main figure. `SI_Figure6.m` instead uses

$$
  z_{sj}=\frac{y_{sj}}{2\,\operatorname{mean}_i(y_{s1,i}+y_{s2,i})}.
$$

The three denominators are 41.1027182563 (X), 213.3384186844 (Y), and
110.9308007276 (Z). This is one shared, data-estimated denominator per setting,
not a separate conditional normalization at every phase sample. It produces
correlated uncertainty between ports and samples. Preserve unnormalized arrays
and fit a scale nuisance where possible.

## 2. Measurement operators and basis conventions

The source `SI_Figure6.m` specifies ideal Jones matrices with angles in radians:

$$
 U_H(h)=\begin{pmatrix}\cos 2h&\sin 2h\\\sin 2h&-\cos 2h\end{pmatrix},
\quad
 U_Q(q)=\begin{pmatrix}
 \cos^2q+i\sin^2q&(1-i)\cos q\sin q\\
 (1-i)\cos q\sin q&\sin^2q+i\cos^2q
 \end{pmatrix}.
$$

For detector ports j=1,2,

$$
 P_{sj}=U_Q(q_s)^\dagger U_H(h_s)^\dagger |j\rangle\langle j|
 U_H(h_s)U_Q(q_s).
$$

The electron phase operator and joint prediction in that same script are

$$
 E_\phi=\frac12\begin{pmatrix}1&e^{i\phi}\\e^{-i\phi}&1\end{pmatrix},
 \qquad p_{sj}(\phi)=\operatorname{Re}\operatorname{Tr}[(E_\phi\otimes P_{sj})\rho].
$$

The tensor ordering is electron path, then laboratory photon polarization. Its
electron Bloch vector is (cosφ, −sinφ, 0). The photon projectors exported here
must be paired with a state in this laboratory basis; the Figure4a plotted state
has an additional photon-basis rotation. The labels X, Y, Z describe approximately
orthogonal photon settings, not exact Cartesian Pauli measurements.

| Setting | Port-1 photon Bloch vector |
|---|---|
| X | (0.53317848, −0.78801075, 0.30783074) |
| Y | (−0.52476213, −0.13917310, 0.83979495) |
| Z | (0.66341395, 0.64278761, 0.38302222) |

Our exported operators obey projector idempotence and port completeness to
2.3×10⁻¹⁶. This verifies the transcription of the ideal operators. It does not
measure angle-zero errors, wavelength-dependent retardance, extinction ratios,
or the actual instrument calibration.

## 3. Polarimetry maps

`SI_Figure6_CL_maps_allAngles.mat` stores `detector1` and `detector2` arrays of
shape (10,10,30,25), ordered (QWP,HWP,y,x). Both angle vectors are 0°,10°,…,90°.
The selected path pixels are left (y=3,x=10), right (y=20,x=21), using MATLAB's
one-based indexing. Our export converts these to (2,9) and (19,20).

The SI6 figure labels these as photon count rates; the stored arrays are mostly
noninteger. The source script consumes them directly as weights in a conditional
photon reconstruction. It does not provide an inverse transformation back to
raw counts, map uncertainty, or detector-efficiency correction history. The
selected maps give 100 angle pairs × two detector ports × two paths. They are
useful relative polarization observations; their absolute Poisson exposure
cannot be inferred simply by renaming the numbers as counts.

For the path projections, the script uses left=diag(1,0) and right=diag(0,1).
The stated initial path fractions are 0.64 and 0.36. These fractions concern
the incident beam; an accepted-pair path mixture can additionally depend on
emission and collection efficiencies.

## 4. Processing and acquisition evidence

The [supplement](https://static-content.springer.com/esm/art%3A10.1038%2Fs41567-026-03508-9/MediaObjects/41567_2026_3508_MOESM1_ESM.pdf)
describes subtracting the average of ten equal-width accidental-coincidence
windows before rotating the image. Elastic-fringe maxima define multiples of
2π; interpolation assigns the remaining spatial phases. The supplied SI4
plotting notebook illustrates cubic interpolation of the elastic profile,
peak finding, then linear interpolation between maximum locations. It does
not contain the earlier event clustering/background/image-generation pipeline.

The main article reports 100-ms polarimetry pixels and at least 440 seconds of
coincidence collection per setting, an energy-loss window of 1.5–2.0 eV,
and port-dependent optical transmission. It says the Y measurement was taken
later, and proposes carbon deposition as a likely reason for its reduced
visibility. It does not supply a calibrated deposition trajectory or dated
setting-by-setting drift record. No uncertainty budget for the quoted optical
efficiencies appears in the selected data.

### Partial genuine raw counts

`SI_Figure3_patterns_HWP=95.npy` contains two integer-valued 1028×1028
uncorrected coincidence images (stored in float arrays). Their totals are
135,116 and 114,003 events. Two further arrays are background-subtracted,
rotated images and contain negative/noninteger pixels. The source also stores
1029 bin edges on each axis.

It does **not** store the ten background images or their aggregate, rotation
angle and interpolation operator, or equivalent raw images for X and Y.
Thus “no raw count data exist” would be incorrect; “the complete joint
count-level experiment is not recoverable from this archive” is supported.

`SI_Figure3_coincidence_HWP=95.npy` contains two integer lag histograms with
599 bins. The plotting notebook identifies their time coordinate as microseconds.
Stored coincidence centers are 0.556761269 and 0.557762938 µs. Its plotted
half-widths are 0.005800579 and 0.004302148 µs. These histograms aggregate over
position and do not recover spatial background covariance.

## 5. Retained amplitude and phase summaries

The SI4 X and Z dictionaries retain `counts_el`, `counts_tdc1/2`,
`amplitude_el`, `amplitude_tdc1/2`, and `phase_el`, `phase_tdc1/2` arrays
with respectively 17 and 80 entries. Both store `n_bins=50`; their `t_max`
fields are 881 and 4001. Y stores `t_max=5000` but none of these entry arrays.
The archive's plotting notebook does not document how these arrays were
generated, their entry exposure, or whether all phases use the same signed
Fourier peak. Although their shapes suggest a segmented acquisition, we retain
the field names without converting them to asserted seconds or timestamps.

Stored `avg_amp` and `std_amp` values reproduce the arithmetic means and
population standard deviations across entries exactly. They are not standard
errors or a fitted covariance matrix. Stored phase summaries also use ordinary
arithmetic statistics on wrapped angles. X port1 crosses ±π, causing its raw
phase SD of 2.068 radians to be inappropriate as a Gaussian small-angle error.

The stored profiles have 300 samples, whereas the main MAT arrays have
201/101/251 samples. There is no supplied transformation establishing their
exact relationship. A direct contiguous affine-scaled-crop comparison fails
to match them. This is not evidence that the measurements conflict: differing
image resolutions, spatial sums and selection windows could cause that failure.
It means the SI4 summaries cannot simply be attached as errors to the MAT points.

### Descriptive diagnostics, not inferential tests

| Setting | Entries | Correlation of elastic amplitude with port1 / port2 amplitude | Correlation of centered elastic phase with port1 / port2 phase |
|---|---:|---|---|
| X | 17 | 0.530 / 0.376 | 0.307 / −0.120 |
| Z | 80 | 0.199 / 0.253 | 0.838 / 0.847 |

For phases we subtract each circular mean and wrap the resulting residuals
before computing these descriptive correlations. In Z, the elastic-phase SD
is 0.196 rad and port SDs are 0.248/0.236 rad. Subtracting each matched elastic
phase reduces the residual SDs to 0.136/0.126 rad. This supports a common
phase-reference component in those stored entries. It does not establish a
time-dependent causal model, solve the absent Y calibration, or quantify the
uncertainty of the main tomography fit.

The stored elastic Fourier amplitudes are approximately 0.026 in X and 0.014
in Z. They must not be equated to the separate off-sample input-coherence
measurement. A Fourier coefficient, its normalization, and a fringe visibility
are different quantities until their definitions and acquisition conditions
are matched.

## 6. A justified likelihood extension and its missing inputs

The following covariance propagation is ordinary counting statistics, not a
new physical selection mechanism. Suppose independent raw pixels satisfy

$$
 N_{\rm on}\sim\mathrm{Poisson}(S+B),\quad
 N_{{\rm off},r}\sim\mathrm{Poisson}(B),\quad r=1,\ldots,K.
$$

For the background-subtracted pixel

$$
 D=N_{\rm on}-\frac1K\sum_rN_{{\rm off},r},\qquad
 \operatorname{Var}D=S+B+\frac BK.
$$

An unbiased empirical variance estimate is
$N_{\rm on}+\sum_r N_{{\rm off},r}/K^2$, not D. Here K=10 according to the
supplement. If a known linear image/summing operator W is subsequently applied,
then

$$
 \operatorname{Cov}(WD)=W\operatorname{diag}(\operatorname{Var}D)W^T.
$$

Interpolation generally creates off-diagonal covariance. Uncertain elastic
phase calibration requires another nuisance model and shared covariance term;
normalizing by a sample mean adds further dependence through its Jacobian.
These formulas become a calibrated Gaussian likelihood only with the original
counts, background exposures and transformation metadata. Those inputs are
not recoverable for the complete experiment from the supplied plots alone.

A least-squares physical-state fit to the exported processed observations can
still test whether a common state plus constrained setting-dependent scale,
phase and contrast can reproduce their shapes. Fitting or profiling an assumed
Gaussian residual scale is possible, provided the resulting likelihood is
called a working model. It cannot supply an experimental confidence level that
accounts for omitted instrument or source-state systematics. An unrestricted
setting-specific contrast can trade off against physical dephasing, so agreement
after adding that nuisance does not identify either cause.

## 7. Coherence convention and source-version cautions

For an incident path state with populations p and 1−p, define normalized
coherence $\mu=|\rho_{LR}|/\sqrt{p(1-p)}$. An ideal balanced readout has
visibility $V=2\sqrt{p(1-p)}\,\mu$. For p=0.64 the population factor is
0.96; V=0.73 corresponds to μ≈0.7604. The supplement's SI1 description gives
approximately 0.75 after accounting for imbalance. Keep visibility and
normalized coherence separate; do not call their small numerical difference
a physical anomaly.

There is also a source-version discrepancy worth recording: the main article
states corrected Bell fidelity 0.61(0.01), whereas SI7's caption states 0.64.
The public SI7 MATLAB script hard-codes `coh=0.73`. Its correction is an
expectation-value extrapolation and is not proof that every extrapolated
density matrix remains positive. Any stronger consistency claim must specify
which source artifact, convention and uncertainty model it uses.

## Provenance

Source archive: `Dataset_Henke_Entanglement.zip` via the observed
[public download URL](https://zenodo.org/api/records/22145272/files/Dataset_Henke_Entanglement.zip/content).
Selected members were downloaded by HTTP byte range, their ZIP CRC32 values
verified, and their decompressed SHA256 digests stored. The archive-wide MD5
has not been verified because the whole ZIP was not downloaded in this audit.

| Artifact | SHA256 |
|---|---|
| Figure3d MAT | `caed894db86554c8593c1ed8d3f5c1c05906f72923860349b58c2ef24a504b2f` |
| SI6 fringe MAT | `e76547d7b67306a7ecf76eb8315e3032f0f70b760629433ae6a48b0412c1fa73` |
| SI6 CL maps MAT | `d262f5f8191b99c4c43f660faad9a80d7d3f0b1e77ce3e034ff849b7d7f396ec` |
| SI3 coincidence images NPY | `8bdbcf98305369d249bf9a460682cf997517ae5af9b95ab02dca91f3d568a58a` |
| Supplement PDF | `eacd3b552f22bb1f692883cd591b6798e041bff461d50a801fbfb1a0da94a8c6` |

Other selected-member hashes and retrieval ranges are in
`additional_source_provenance.json`, [henke_calibration_data.json](data/henke_calibration_data.json),
[henke_drift_summaries.json](data/henke_drift_summaries.json), and the earlier
`../source_data/henke_selected_provenance.json`.

These findings advance data provenance, model consistency, and the design of a
future calibration-aware analysis. They supply no evidence for a new collapse
mechanism or a physical rule selecting one measurement outcome.
