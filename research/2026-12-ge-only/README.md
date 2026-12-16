# Does removing every shielding contribution rescue the 5 pm prediction?

**No, under the published white-noise rate and even 1% net acceptance.** This is a robustness check of [Claude's §7 and PR 58](../2026-12-16-brute-selector/README.md), following the [link-memory null](../2026-12-discovery-tools/link-memory/README.md). No claim of priority.

## 1. Novel work and ideas

Calvin's question concerns the physical cause of the first record. A specific collapse dynamics predicts radiation independently of whether anyone reads a path record. A possible loophole in using the full apparatus is that the Germanium nuclear spread need not describe copper or lead. Drop all other material, even inactive Ge. Count only 1–2 MeV emissions from the active crystal against **all** 576 reported 1–3.8 MeV counts. Set ordinary background to zero, although the authors simulated 506. Extra independent backgrounds only tighten this test.

For a Ge width of 5 pm, integrating Donadi et al. Eq. 4 gives 432,856 emitted photons (rounded). The frequency integral is ln 2. Net acceptance means the 1/E weighted probability that an emitted photon registers in the full analysis window. With Poisson counting, the one-sided 95% upper mean is half the 95th percentile of chi-square with 1154 degrees of freedom, or 617.07. This is a new conditional calculation, separate from the paper's Bayesian bound.

| Assumed acceptance | Expected counts | Above upper mean |
|---|---:|---|
| 10% | 43,286 | yes |
| 1% | 4,329 | yes |
| 0.1% | 433 | no |

Break-even is 0.1426%. The Ge crystal curve in Fig. 6 lies well above 1% across this band. The efficiencies are simulated. The three scenarios are stress tests, not a fit or a certified systematic interval. At 10% acceptance a uniform rate multiplier must be at most 0.01426 for this subset alone. A shaped spectrum requires response weighting. Passing this screen cannot establish viability.

Assume approximately 62 live days, 375 cm³ active volume, natural Ge at 5.323 g/cm³ and 72.63 g/mol, liquid nitrogen cooling and the paper's independent-photon rate convention. Exact material assay, live fraction and response covariance were not used. The threshold scales inversely with exposure and as the cube of the width. No extrapolation to xenon or low-frequency force noise.

Run `bash run_all.sh` with Python, SciPy, NumPy, g++ and libz3.so.4. [Output](results/run.txt). The frozen first_click scorer orders Z3 tactics for two conditional inequalities. The solver does not validate the physical inputs or Poisson model. No training or Monte Carlo.

## 2. Stuff people already did

- [Donadi et al.](https://arxiv.org/pdf/2111.13490), Eqs. 4–6, Figs. 3, 4, 6 and the Debye–Waller estimate. Their full-apparatus exclusion already answers the standard question.
- [NIST density](https://physics.nist.gov/cgi-bin/Star/compos.pl?matno=032&mode=text&refer=ap) and [atomic weight](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ele=Ge).
- [2026 reassessment](https://arxiv.org/abs/2610.35608) distinguishes a lifetime criterion from the radiation-producing dynamics. [XENONnT](https://arxiv.org/abs/2506.05507) independently constrains the common-cutoff model.

## 3. Just ideas I have

Retire the shielding objection for this rate. A lifetime alone supplies no detector outcome. Reopen only with a fixed spectrum and coupling predicting both localization and independently measured noise, or evidence of a response failure large enough to cross the threshold. No new apparatus proposed.
