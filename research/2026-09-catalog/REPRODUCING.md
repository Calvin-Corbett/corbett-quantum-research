# Verification and reproduction

This publication catalogs completed work. Historical JSON outputs are retained as reported; archiving them does not independently certify their scientific claims. The two newly extracted scripts below were rerun for this publication, and the archive was checked for syntax, JSON validity, file hashes and internal links. See [publication validation](publication-validation.json) for the actual results.

## Recent noise-model calculations

From the repository root, in an environment with Python 3, NumPy and SciPy:

```sh
python research/2026-09-catalog/reproduce/noise-revival/verify.py
python research/2026-09-catalog/reproduce/coupled-noise/verify.py
```

Each prints JSON and asserts its declared mathematical checks. Companion `recorded_results.json` files preserve the earlier outputs. Floating-point residuals can vary across library versions. The complete derivations and limitations remain in the corresponding reports under `artifacts/`.

## Earlier branch checks

The branch directories preserve their original script names and outputs. For example:

```sh
python research/2026-09-catalog/artifacts/selector-extension/verify_flagged_semigroup.py
python research/2026-09-catalog/artifacts/event-structure/verify_event_stability.py
```

Read each script and note before running it. Most earlier scripts write or replace result files beside themselves; run them in a disposable checkout if preserving the archived outputs byte for byte matters. Some scripts generate figures, use sampling or take longer than the recent analytic checks. The dependency list in `requirements.txt` describes the common Python packages; it is not a historical environment lockfile.

The noise pilot downloads a 25.9 MB third-party MATLAB figure archive when absent. Its code verifies the original archive checksum before extracting the published trace. This is published figure data, not the authors’ complete raw recording. See [source attribution](SOURCES_AND_PROVENANCE.md).

The historical selector PDF renderer additionally uses Pillow, ReportLab and locally available fonts. Its final PDF is included, so rebuilding it is optional.

## What was not reverified during publication

The complete old numerical suite and original root exact-arithmetic suite were not rerun merely to copy their files. No new physical experiment, independent human review, full literature-priority review, or Lean compilation was performed. The publication checks do not change their existing status.
