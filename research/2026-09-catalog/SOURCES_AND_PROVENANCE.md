# Sources, provenance and publication scope

## Project work

Calvin Corbett directed the project, supplied its motivating questions and analogies, and required literature checks, adversarial testing and preservation of failed attempts. The assistant prepared the September notes, equations, computations and this catalog. Earlier multi-model contributions remain attributed in the original repository and source notes. Multiple AI checks are not independent human review.

The archive was assembled from the available project workspace and current conversation. Retrieval also located earlier project notes but did not recover the complete historical-discovery/Claude comparison dialogue. The catalog does not claim exhaustive access to every conversation Calvin has ever had.

`artifact-manifest.json` records each imported artifact’s source-relative path, hashes, size and publication edits. The only edits to historical Markdown are conversion of conversation-local links to repository-relative links. Standalone scripts/results extracted from the two recent notes are marked as extractions. The catalog, metadata and README annotations are new publication material dated 6 September 2026.

Historical line endings and intentional Markdown hard breaks are preserved; Git attributes prevent automatic normalization of archived artifacts.

The two historical `SHA256SUMS.json` files retain their original scope and values. The publication manifest is the broader inventory; neither kind of checksum proves scientific correctness.

## Third-party figure data used in the noise pilot

Source: Feiyang Ye, Ammar Ellaboudy, Dylan Albrecht, Rohith Vudatha, Tobias Jacobson and John Nichol, *Figure files for Characterization of individual charge fluctuators in Si/SiGe quantum dots*, version 1, 25 January 2024. [Dataset DOI: 10.5281/zenodo.10568688](https://doi.org/10.5281/zenodo.10568688).

The source record’s license is stated here as [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/) (checked 6 September 2026 via the record API); a later fetch of the record page did not show the license field, so re-confirm it on the record page before republishing the figure data. The authors provide figure files and say full raw data require a request. No author was contacted for this project.

The pilot extracted one stored figure trace into `published_trace.csv`; it is not a new measurement. `dwell_catalogue.csv`, `heldout_predictions.csv`, the result JSON and the plot contain this project’s analysis/transformations of that trace. The source, extraction choices, limitations and transformations are documented in [the pilot report](artifacts/noise-dissection/noise_pilot_report.md) and script. Preserve this attribution and the source license when reusing the underlying data. No endorsement by the source authors is implied.

The source ZIP is not mirrored; the script retrieves it directly and verifies its MD5. The original source link and checksum remain in the code and report.

## Other publications

Primary research papers are cited in the individual notes. Their downloaded PDFs and page images are not republished in this archive. The included `flagged_semigroup_note.pdf` and project plots were generated for this project. Duplicate downloadable bundles and temporary render intermediates are omitted; their substantive project contents are represented by the extracted notes, code, results and final assets.

No new general license is assigned to the repository by this catalog. Source-specific rights, especially those of the credited figure data, remain distinct from project authorship.

## Consolidated bibliography

The load-bearing primary sources for this catalog. Per-note citations in the individual notes remain authoritative for anything not listed here. Discovery aids (e.g. the Consensus search tool) are not sources; every substantive claim in the catalog rests on a primary paper or on a calculation in the notes.

- Beckman, Gottesman, Nielsen & Preskill, *Phys. Rev. A* 64, 052309 (2001), arXiv:quant-ph/0102043 — the E_wedge channel and its non-localizability.
- Diósi, *Phys. Lett. A* 112, 288–292 (1985) — orthogonal-jump unravelings.
- Settimo et al., *Phys. Rev. A* 109, 062201 (2024), arXiv:2402.12445 — modern rate-operator work.
- Tilloy & Wiseman, *Quantum* 5, 594 (2021), arXiv:2105.06115 — non-Markovian collapse models as Bohmian-type theories.
- Tilloy & Diósi, *Phys. Rev. D* 93, 024026 (2016), arXiv:1509.08705 — shared-control structure (Appendix A.3).
- Tilloy & Diósi, *Phys. Rev. D* 96, 104045 (2017), arXiv:1706.01856, DOI 10.1103/PhysRevD.96.104045 — principle of least decoherence; the monitoring-kernel discussion behind OPEN-ITEMS item 7.
- Feng, Vedral & Marletto, *Phys. Rev. D* 113, 104055 (2026), arXiv:2503.19774v3 — the monitoring calculation audited in R03/R04 (v3 submitted 16 April 2026; journal published 26 May 2026).
- Wiseman & Vaccaro, *Phys. Rev. Lett.* 87, 240402 (2001), arXiv:quant-ph/0112115 — the preferred ensemble fact.
- Zurek, *Nat. Phys.* 5, 181–188 (2009) — einselection and quantum Darwinism.
- Korbicz, Horodecki & Horodecki, *Phys. Rev. Lett.* 112, 120402 (2014) — spectrum broadcast structures.
- Ghirardi, Rimini & Weber, *Phys. Rev. D* 34, 470–491 (1986) (GRW); Ghirardi, Pearle & Rimini, *Phys. Rev. D* 42, 78–89 (1990) (CSL); Diósi, *Phys. Lett. A* 120, 377–381 (1987) and Penrose, *Gen. Relativ. Gravit.* 28, 581–600 (1996) (Diósi–Penrose); Kafri, Taylor & Milburn, *New J. Phys.* 16, 065020 (2014), arXiv:1401.0946.
- Lin, in *Operator Algebras and Their Applications*, Fields Inst. Commun. 13, AMS, 1997, pp. 193–233; Voiculescu, *Acta Sci. Math. (Szeged)* 45, 429–431 (1983); Exel & Loring, *Proc. AMS* 106, 913–915 (1989) — the almost-commuting dichotomy.
- Kretschmann, Schlingemann & Werner, *IEEE Trans. Inf. Theory* 54, 1708–1717 (2008), arXiv:quant-ph/0605009 — the Stinespring continuity modulus.
- Chiribella, D'Ariano & Perinotti, *Phys. Rev. A* 80, 022339 (2009), arXiv:0904.4483 — quantum combs.
- Hughston, Jozsa & Wootters, *Phys. Lett. A* 183, 14–18 (1993); Barnum, Caves, Fuchs, Jozsa & Schumacher, *Phys. Rev. Lett.* 76, 2818–2821 (1996); Popescu & Rohrlich, *Found. Phys.* 24, 379–385 (1994); Cirel'son, *Lett. Math. Phys.* 4, 93–100 (1980); Eggeling, Schlingemann & Werner, *EPL* 57, 782–788 (2002); Oreshkov, Costa & Brukner, *Nat. Commun.* 3, 1092 (2012).
- Peres, *Phys. Rev. Lett.* 77, 1413–1415 (1996); Horodecki, Horodecki & Horodecki, *Phys. Lett. A* 223, 1–8 (1996) and *Phys. Lett. A* 200, 340–344 (1995); Sanpera, Tarrach & Vidal, *Phys. Rev. A* 58, 826–830 (1998); Augusiak, Demianowicz & Horodecki, *Phys. Rev. A* 77, 030301(R) (2008); Wootters, *Phys. Rev. Lett.* 80, 2245–2248 (1998).
- Eissler, Lesanovsky & Carollo, *Phys. Rev. A* 111, 022205 (2025), arXiv:2406.04869 — unraveling-dependent entanglement transitions.
- Snoke & Maienshein, *Entropy* 25, 1489 (2023), DOI 10.3390/e25111489; Helfer, arXiv:1809.04946 (2018) — dark-matter / collapse connections discussed in the textbook-reopening note. Snoke & Maienshein §5 verified in-text, Dec 2026: dark matter is named as one of three candidate universal fluctuation sources ("gravity noise, dark matter, or some other fundamental field").
- Palmer, T. N., "The Invariant Set Postulate: A New Geometric Framework for the Foundations of Quantum Theory and the Role Played by Gravity", *Proc. R. Soc. A* 465, 3165–3185 (2009), DOI 10.1098/rspa.2009.0080, arXiv:0812.1148 — superdeterministic-adjacent prior art for I32. Pages resolved Dec 2026: 3165–3185 (Royal Society contents page; the arXiv journal-ref field "3187–3207" is the next article's range, not this paper's).
- Vogelsberger & Spehner (2010), arXiv:1006.1317v3; Guevara & Viviescas (2014), arXiv:1404.1959v1 — conditional-trajectory entanglement.
- Singh, *Candidate collapse-noise correlators from Generalized Trace Dynamics* (May 2026 preprint), arXiv:2605.29374v1 (submitted 28 May 2026); Zenodo records 21193650 and 21858152 (July/August 2026 follow-ups) — screened preprint records, not peer-reviewed papers. The August follow-up's record/date is unresolved: record 21858152 is cited as 9 Aug 2026, v5, but a same-title record 21795377 dated 4 Aug 2026, v1, was found instead, and Zenodo record pages returned 403 in the Dec 2026 pass — still open, see TRACKER.md.
- Wen, "Relativistic Path-Integral Origin of the Dirac Equation, Quantum Collapse, Decoherence and Non-Hermitian Phenomena", arXiv:2509.19377v3 (submitted 17 April 2026; manuscript dated 24 August 2026) — screened preprint. §III.2 ("Conditional dynamics and the innovation superoperator") verified in-text, Dec 2026.
- Lewis, A. S., "Derivatives of Spectral Functions", *Math. Oper. Res.* 21(3), 576–588 (1996), DOI 10.1287/moor.21.3.576 — spectral optimization used in R06/R07 (Theorem 1.1, p. 577).
- Ye, Ellaboudy, Albrecht, Vudatha, Jacobson & Nichol, *Figure files for Characterization of individual charge fluctuators in Si/SiGe quantum dots*, v1, 25 January 2024, DOI 10.5281/zenodo.10568688 — the figure dataset used in the noise pilot (see above).
