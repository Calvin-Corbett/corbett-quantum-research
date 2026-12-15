# Which combinations can imitate a gold wire?

## 1. Inverse test

Within this fitted model, matching the Pierre gold sample to 5% over 0.05–3 K requires a stronger temperature-dependent loss term than any of four silver fits provides. This does not rule out other silver preparations or additional mechanisms. No new material has been made.

[Scores](results/scores.csv) · [Temperature curves](results/curves.csv) · [All 240 runs](results/runs.csv) · [Equivalent geometries](results/family.csv) · [One-temperature ambiguity](results/one_point.csv) · [Analytic bounds](results/necessary_bounds.csv) · [External comparison](results/external.csv)

Run sh run_all.sh with the adjacent solids directory present, using Python, pandas, NumPy and SciPy. Two executions matched all seven CSVs. Four Ag samples as sources, each matched to three other Ag samples and one common Au target. Fits use four temperature points at 0.08, 0.2, 0.5 and 1 K. The six evaluation points are 0.05, 0.1, 0.15, 0.3, 2 and 3 K. These are model curves from previously seen coefficients. Holding out temperatures tests extrapolation within those equations. It does not supply independent physical validation.

| Allowed B, ns⁻¹ K⁻³ | Ag to Ag within 5% | Ag to Au within 5% |
|---|---:|---:|
| Source fixed | 9/12 | 0/4 |
| Observed Ag range 0.044–0.050 | 12/12 | 0/4 |
| Free 0.020–0.100 | 12/12 | 4/4 |

Minimize summed squared log ratios for time and length over five seeded starts. Choose by training error only. Pass requires both quantities within 5% at every test point. Bounds are diffusion D 70–185 cm²/s, cross section S 1500–8000 nm² and added effective spin scattering c 0–0.15 ppm. These are sensitivity bounds. Fabrication does not guarantee separate control. The best numerical silver-range matches to Au6 missed by up to 18.2% in time. The four comparisons share a target and overlapping parameter ranges.

### Why the constraint survives a different search algorithm

Use the [earlier model](../2026-12-material-transfer/README.md). Rate R=1/τ=A T^(2/3)+B T³+c K(T). K is the positive Nagaoka–Suhl rate per ppm, decreasing above 0.04 K. The geometry law A=A₀(D₀/D)^(1/3)(S₀/S)^(2/3) fixes a combination of variables. Length squared is Dτ in consistent units.

Put x=T^(7/3). Then R/T^(2/3)=A+Bx+c K(T)/T^(2/3). For nonnegative c, the increase from low to high temperature is at most B times the increase in x. The target normalized rate is g(x)=0.67+0.069x. Relative time error at most ε requires a normalized rate between g/(1+ε) and g/(1−ε). Therefore

B ≥ [g(x_high)/(1+ε) − g(x_low)/(1−ε)] / (x_high−x_low).

With 0.05 and 3 K, a 5% match requires B≥0.06054. Capping B at 0.050 forces at least one endpoint time error of 11.41% or more. This necessary bound uses central fitted values without experimental uncertainty. A different temperature law, negative effective correction, or extra temperature-dependent term could change it.

Unrestricted matching recovers the target coefficients by construction. Three independent temperature basis columns constrain A, B and c, and length constrains D. Width and thickness enter only through their product. For Ag6c to Au6, 92.48 × 30 and 46.24 × 60 nm both work in the free model. That degeneracy follows from omitted shape effects. It is not experimental evidence that the wires are equivalent.

## 2. Prior work and external checks

* [Pierre et al., Tables I–III and Eqs. 3–8](https://arxiv.org/abs/cond-mat/0302235) already compare the rate contributions and deliberately vary magnetic impurities. Credit those terms and coefficients to the source.
* [Controlled photonic dephasing](https://doi.org/10.1038/s41467-018-05817-x) demonstrates engineered emulation of a target environment. [Identifiability of open quantum systems](https://arxiv.org/abs/1401.5240) treats model equivalences under specific Markovian and rank assumptions. Neither establishes this wire design. No priority claim follows from this search.
* [Bauerle et al., Table I and Fig. 3 discussion](https://arxiv.org/abs/cond-mat/0601162) report 0.42 for the pure Au1 fitted A above 100 mK versus 0.41 theory. Multiplying each published theoretical A by the median fitted/theoretical ratio from silver alone yields 0.489 for Au1 (+16.4%) and 0.477 for Pierre Au6 (−28.8%). The correction makes Au1 worse. The silver median B is 0.046 versus Pierre gold 0.069. No verified independent phonon prediction emerged. This retrospective check excludes gold fitted coefficients from calibration but uses published gold theoretical inputs.
* [Schopfer et al.](https://arxiv.org/abs/cond-mat/0212420) give B=0.04 in two AuFe fits. [Karvonen et al.](https://arxiv.org/abs/cond-mat/0311031) find fourth-power electron–phonon scattering from heating measurements in disordered Cu and Au films. Energy relaxation data cannot simply replace coherence rates. A cubic coefficient is not a universal metal identifier.

## 3. What would change the verdict?

Require independent dephasing measurements on a new wire with calibrated geometry and diffusion, especially at the highest temperatures. Check for changing powers of temperature before declaring a missing interaction. Do not keep tuning free B on the same target. This exercise concerns transport, not individual measurement outcomes.
