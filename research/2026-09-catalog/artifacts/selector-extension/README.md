# Continuous-time locality extension: review bundle

Prepared 4 September 2026 for Calvin Corbett's Selector Problem research.

Status: derived here in the stated finite-dimensional channel model; not
independently reviewed; literature novelty not established. The original
project and direction belong to Calvin. PR channels, Tsirelson's bound,
localizability, and semigroup theory are existing methods.

Read `flagged_semigroup_note.pdf` or its editable Markdown source. The note
proves an exact visibility threshold for a particular continuous-time
semigroup: every positive-time averaged map is nonlocalizable iff
v > 1/sqrt(2). The construction retains classical input registers and
uses a three-level local pointer. A one-use Bell experiment includes
all runs. This is not merely the earlier Poissonization of the PR jump.

Files:

- `flagged_semigroup_note.pdf`: full proof, qualifications, and references.
- `flagged_semigroup_note.md`: editable proof source with LaTeX math.
- `verify_flagged_semigroup.py`: exact structural checks and independent
  numeric Bell readout, with negative controls.
- `verification_results.json`: observed result, all 19 checks passing.
- `render_note.py`: optional PDF builder.

To reproduce the verification:

```sh
python -m pip install numpy
python verify_flagged_semigroup.py
```

The exact channel-identity checks use Python's standard-library Fraction;
NumPy is used for the independently computed quantum measurement tests.
No SymPy, SciPy, simulation sampling, or proof assistant is needed.

The renderer additionally needs ReportLab, Matplotlib, Pillow, and the
DejaVu fonts at the paths declared in the script. Running the verification
does not require these rendering dependencies.

The current result does not establish relativistic covariance, a diffusive
continuous-path model, the infinite-dimensional field-theory limit,
Claim 1's Bohmian-representation step, or a physical collapse rate.
The ideal arbitrarily-weak one-use witness assumes a Bell fallback that
attains the quantum bound; the proof note quantifies imperfect fallback.

Original repository snapshot:
https://github.com/Calvin-Corbett/corbett-quantum-research/tree/dc393a25f725a49fafa1327994c934ab77b09b57

