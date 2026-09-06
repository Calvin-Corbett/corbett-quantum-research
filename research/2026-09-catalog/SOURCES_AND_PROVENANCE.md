# Sources, provenance and publication scope

## Project work

Calvin Corbett directed the project, supplied its motivating questions and analogies, and required literature checks, adversarial testing and preservation of failed attempts. The assistant prepared the September notes, equations, computations and this catalog. Earlier multi-model contributions remain attributed in the original repository and source notes. Multiple AI checks are not independent human review.

The archive was assembled from the available project workspace and current conversation. Retrieval also located earlier project notes but did not recover the complete historical-discovery/Claude comparison dialogue. The catalog does not claim exhaustive access to every conversation Calvin has ever had.

`artifact-manifest.json` records each imported artifact’s source-relative path, hashes, size and publication edits. The only edits to historical Markdown are conversion of conversation-local links to repository-relative links. Standalone scripts/results extracted from the two recent notes are marked as extractions. The catalog, metadata and README annotations are new publication material dated 6 September 2026.

Historical line endings and intentional Markdown hard breaks are preserved; Git attributes prevent automatic normalization of archived artifacts.

The two historical `SHA256SUMS.json` files retain their original scope and values. The publication manifest is the broader inventory; neither kind of checksum proves scientific correctness.

## Third-party figure data used in the noise pilot

Source: Feiyang Ye, Ammar Ellaboudy, Dylan Albrecht, Rohith Vudatha, Tobias Jacobson and John Nichol, *Figure files for Characterization of individual charge fluctuators in Si/SiGe quantum dots*, version 1, 25 January 2024. [Dataset DOI: 10.5281/zenodo.10568688](https://doi.org/10.5281/zenodo.10568688).

The source record’s API identifies the license as [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/); checked 6 September 2026. The authors provide figure files and say full raw data require a request. No author was contacted for this project.

The pilot extracted one stored figure trace into `published_trace.csv`; it is not a new measurement. `dwell_catalogue.csv`, `heldout_predictions.csv`, the result JSON and the plot contain this project’s analysis/transformations of that trace. The source, extraction choices, limitations and transformations are documented in [the pilot report](artifacts/noise-dissection/noise_pilot_report.md) and script. Preserve this attribution and the source license when reusing the underlying data. No endorsement by the source authors is implied.

The source ZIP is not mirrored; the script retrieves it directly and verifies its MD5. The original source link and checksum remain in the code and report.

## Other publications

Primary research papers are cited in the individual notes. Their downloaded PDFs and page images are not republished in this archive. The included `flagged_semigroup_note.pdf` and project plots were generated for this project. Duplicate downloadable bundles and temporary render intermediates are omitted; their substantive project contents are represented by the extracted notes, code, results and final assets.

No new general license is assigned to the repository by this catalog. Source-specific rights, especially those of the credited figure data, remain distinct from project authorship.
