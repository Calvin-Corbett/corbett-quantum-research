# Source data and reproducibility

## Henke et al. tomography

Source: Jan-Wilke Henke, Hao Jeng, Murat Sivis and Claus Ropers, *Observation of quantum entanglement between free electrons and photons*, Nature Physics (9 December 2026), [paper](https://doi.org/10.1038/s41567-026-03508-9).

Dataset version 1.0: [DOI 10.5281/zenodo.22145272](https://doi.org/10.5281/zenodo.22145272). Dataset license: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), as recorded in the retrieved metadata. The repository contains a converted numerical mean state and derived results, with authorship retained. These are not new measurements.

Observed archive URL:

https://zenodo.org/api/records/22145272/files/Dataset_Henke_Entanglement.zip/content

The archive is 368,087,761 bytes. Its advertised MD5 is 92610782b5675ac89394f941f199ff03. The audit downloaded selected members by HTTP byte range, verified their ZIP CRC32 and computed decoded SHA256. It did not verify the advertised whole-archive MD5.

| Source member | Decoded bytes | SHA256 |
|---|---:|---|
| Data/Figure4a_rho_avg.mat | 659 | 63169c565eb43830c261c6ea7744cfe788f4dddf012183e51e2dcd700be8c617 |
| Data/Figure4_Bayesian_rec_chain.mat | 1,682,163,380 | 8445befd3f15d0d41d5250ede746245444c2ac492a2a3690c2fb87aa4a9cbb72 |

The original mean-state MATLAB variable is 'rho', not 'rho_avg'. [henke_mean_state.json](henke_mean_state.json) preserves its real and imaginary entries and the provenance. The rotation shown in the source figure acts on the photon only, leaving the tested physical electron-path basis unchanged.

The chain file is MATLAB HDF5. Its 'rec_rho' dataset has shape (6,1000000,4,4) and compound real/imaginary fields in h5py. Transpose the last two dimensions to recover the MATLAB matrix convention. Python chain 0 is the source's MATLAB chain 1. The 100,000-step burn-in leaves 900,000 draws per chain. These are correlated posterior samples, not independent experimental trials.

## Run the checks

The default suite uses Python 3, NumPy, SciPy, SymPy and mpmath. The calibration scripts additionally use CVXPY, Clarabel, SCS and matplotlib; see the pinned [calibration requirements](../requirements-calibration.txt). It runs the archived and new mathematical checks using included portable JSON. Raw output goes to results/stdout.

~~~bash
cd research/2026-12-11-gravitational-selector
bash run_all.sh
~~~

The original environment used Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, matplotlib 3.10.8, mpmath 1.3.0 and h5py 3.16.0. Minor numerical differences across supported versions are expected.

To reproduce the posterior transformation, download the archive from the observed URL, extract Data/Figure4_Bayesian_rec_chain.mat, and install h5py and matplotlib in the chosen environment. Keep the large source data outside the git tree.

~~~bash
python scripts/emission_dephasing_data_audit.py \
  --chain /absolute/path/to/Data/Figure4_Bayesian_rec_chain.mat \
  --plot
~~~

Or run the full suite and posterior together:

~~~bash
bash run_all.sh --with-posterior /absolute/path/to/Data/Figure4_Bayesian_rec_chain.mat
~~~

The script verifies the decoded chain SHA256 before reading. It does not run the source authors' notebooks. It creates the mean-state result, transformed posterior statistics, a thinned diagnostic trace and plots. Committed posterior statistics were calculated from all 5.4 million retained samples, not only the thinned trace.

The 95th percentile of the transformed functional is not a posterior probability for collapse or a new frequentist limit. The [main note](../photon-emission-and-data-consistency.md) explains the model, source-systematics and convergence limitations.

## Preimesberger et al. source images

Source: Preimesberger et al., *Experimental demonstration of electron–photon entanglement*, Nature Physics (9 December 2026), [paper](https://doi.org/10.1038/s41567-026-03506-x).

[preimesberger_source_provenance.json](preimesberger_source_provenance.json) records the observed Springer URLs, sizes and SHA256 of the supplement and three workbooks. [preimesberger_image_audit.json](preimesberger_image_audit.json) records image shapes, totals and negative-pixel counts.

The workbooks are processed image-level source data. They do not replace the original event timestamps, detector model, calibration record or complete no-click accounting. No raw-event likelihood was fitted in this pass.

## Attribution and retention

The mean-state JSON is a format conversion of the cited dataset, with checks added by this project. Posterior summaries and figures are new analyses of that dataset under a stated hypothetical channel. Data providers have not endorsed these conclusions. No correspondence was sent to them.

The provenance JSON files preserve retrieval evidence. Source HTML, third-party notebooks, full workbooks and the 1.68 GB chain are not duplicated into this repository.


## Calibration and drift pass — 11 December 2026

[henke_calibration_data.json](henke_calibration_data.json) converts the processed
Figure3d/SI6 phase/intensity data and selected photon-polarimetry pixels into a
portable numerical format. It includes exact source Jones projectors, both source
plot normalizations, and decoded SHA256 values. The source measurements remain
attributed to Henke et al. under CC BY 4.0; JSON conversion, checks and derived
fits are this project's work. They are not new experiments or author-endorsed
conclusions.

[henke_drift_summaries.json](henke_drift_summaries.json) retains the small X/Z
entry arrays and descriptive diagnostics. The entry timing/generation conventions
are unresolved. These standard deviations are not assigned as error bars to the
main phase observations. [Additional provenance](additional_source_provenance.json),
[NPY inventory](npy_schema.json) and [image inventory](coincidence_image_schema.json)
record the supplemental files inspected.

The SI3 image file contains partial genuine integer coincidence counts, but not
the full background/processing information needed for a calibrated joint
likelihood. The [source audit](../calibration-source-data.md) and
[main calibration note](../calibration-drift-and-selection-limits.md) state the
limits precisely. Source `t` denotes a fitted phase coordinate, not time.

To regenerate the portable conversion from an extracted public archive:

~~~bash
python data/extract_calibration_data.py /absolute/path/to/extracted/source
python data/inspect_pattern_data.py /absolute/path/to/extracted/source/Data \
  --output-dir /absolute/path/to/optional-inspection-output
~~~

The first parser requires the six source members listed in its provenance table.
It reads the numerical MATLAB files and hashes the inspected plotting scripts;
it never executes those scripts. The second parser uses a restricted NumPy
pickle reader allowing only the numeric construction classes observed in these
files. It produces larger optional exports and diagnostics. Keep those source
images and optional full exports outside the git tree.

To reproduce only the new calculations and chart:

~~~bash
python -m pip install -r requirements-calibration.txt
bash run_all.sh --calibration-only
~~~

The five new scripts were executed in Python 3.12.16 with NumPy 2.5.5,
SciPy 1.18.1, CVXPY 1.9.4, Clarabel 0.11.1, SCS 3.3.2 and matplotlib 3.10.8.
The numerical source-filter checks retain seed 20261212 as a reproducibility
identifier; it is not an acquisition or publication date. The two SDP solvers'
statuses, warnings and explicit witnesses are retained. A narrow numerical
primal/dual bracket describes optimization precision, not experimental uncertainty.

The sensitivity fits normalize by fitted harmonic DC rather than the finite
sample mean; both factors are saved, and the independent check converts back to
the source SI6 normalization. The equal-port integrated residual metric is
descriptive. No covariance, Poisson likelihood, significance or confidence level
is synthesized from the processed intensities.
