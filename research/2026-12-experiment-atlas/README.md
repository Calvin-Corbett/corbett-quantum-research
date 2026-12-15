# Experimental atlas • 15 December 2026

[Published values](results/published.csv) · [Crossings and noncrossings](results/boundaries.csv) · [Model checks](results/checks.csv) · [Fidelity components](results/contributions.csv)

![Six comparisons](results/atlas.svg)

## 1. Comparisons from Calvin's boundary question

Seven experimental papers supply 116 values, including fits, inferred parameters and theory benchmarks. The four model files contain 12,059 calculated points. No new hardware trials or raw shot data. The plots show selected curves. Continuous grids are reconstructions, including extrapolation beyond sampled points. The strongest shared observation in two platforms is that the coherence term accounts for more than half the endpoint drop in the reported fidelity estimate.

| Series | Sizes | Population contribution to drop | Coherence contribution to drop | Coherence share |
|---|---|---:|---:|---:|
| Calcium ions | 2 to 14 | 21.65 pp | 26.20 pp | 54.8% |
| Neutral atoms before correction | 4 to 20 | 15.40 pp | 24.95 pp | 61.8% |
| Same atoms after correction | 4 to 20 | 8.20 pp | 22.90 pp | 73.6% |

For the GHZ estimates F=(P+C)/2, P is combined probability of the two target strings and C is the measured coherence contribution. For adjacent sizes or endpoints, subtract final from initial and halve each term. These shares describe arithmetic contributions to a chosen estimator. They cannot isolate a cause. Different preparation protocols, fitting, readout and size all matter. Two versions of the same data are paired. No joint error covariance was available, so the shares are descriptive point estimates. At 12 to 14 ions both terms improve. The 14-ion value 0.508 ± 0.009 overlaps 0.5. Neither a definitive revival nor a physical threshold follows.

A second mathematical similarity is exponential attenuation after normalizing exposure. IBM delay divided by T2 and C70 pressure divided by p0 both give exp(−exposure) in these fits. Their half points occur at ln(2) by construction. This is a known model identity. Testing scale predictions against fits gives mean absolute percentage deviations of 9.91% across eight IBM sizes and 15.73% across ten gases with published theory. Independent calibration or prediction is more informative than refitting the scale. The power sweep below is a counterexample to monotone fading under every control.

## 2. Source models and limits

* [Monz et al., Table I and p. 3](https://arxiv.org/pdf/1009.6126) and [Omran et al., Table S1](https://arxiv.org/pdf/1905.05721) supply the two size series. Errors are as tabulated, one standard deviation for ions and 68% intervals or fit errors for atoms. GHZ fidelity above 0.5 can certify entanglement given sufficient confidence. Below 0.5 leaves this witness inconclusive. Atom raw estimates decline through 0.5 between 12 and 16. Detection-corrected estimates stay above through 20. We use published corrections, without rerunning the maximum likelihood procedure. Table rounding leaves differences up to 0.001 in reconstructed F.
* [IBM Tables I and II, Fig. 5](https://arxiv.org/pdf/1712.07080) give measured fits and calibration calculations. [Normalized delay curves](results/exponential.csv) use exp(−t/T2) on 0–40 µs. Experimental delay coverage varies by size.
* [C70 Table 1 and Eq. 11](https://arxiv.org/pdf/quant-ph/0307238) for L=22 cm, mean speed 117 m/s. [Gas curves](results/collision.csv) use exp(−p/p0), with p0=kBT/(2Lσeff). Measured scales include the apparatus response. The table has no theoretical value for CO2 or SF6. Gas mass denotes the collision partner. Lower and upper curves here and elsewhere shift one parameter by its stated error, without a joint uncertainty model.
* [L12 Fig. 3](https://arxiv.org/pdf/1310.8343) and [Hornberger et al., Eqs. 4, 7, 40–44](https://arxiv.org/pdf/0902.0234). [Power curves](results/grating.csv) use 10,123 u, 266 nm period, 110 nm slit, 105 mm separation, 945 µm waist, 532 nm light, polarizability volume 410 Å³, absorption cross section 1.7×10⁻²¹ m². Assume a Gaussian velocity distribution of FWHM 30 m/s, means 80, 85 or 90 m/s. For each speed compute ξ=Lh/(d²mv), phase argument z=Φ sin(πξ) or classical Φπξ and absorption a=n0 sin²(πξ/2). Average exp(−a)(z−a)² J₂(√u)/u with u=z²−a² using the analytic limit J₂(√u)/u→1/8, then multiply its magnitude by twice the squared normalized slit sinc. Phase-only sets a=0. Doubling quadrature resolution changes central curves by less than 10⁻⁶. At 1 W quantum 36.19%, classical 6.59%, phase-only 46.42%. Published near 1 W 33±2% and classical 8%. Preserve the discrepancy. Estimated optical constants and an assumed velocity profile limit accuracy. The modeled 30% quantum crossing reverses around 1.5 W at 85 m/s. Only the near-1-W point is transcribed.
* [Google, pp. 3–6](https://arxiv.org/pdf/2408.13687). [Memory curves](results/logical_flip.csv) assume ideal start and independent symmetric logical flips, yielding (1+(1−2ε)^cycles)/2. Compare decoders within the same distance. The distance-5 and distance-7 setups differ. Separate repetition-code data depart from the low-distance trend at distance ≥15. The approximate floor describes the high-distance regime, not a measured value at 15. No errors observed at 29 does not imply zero risk.
* [Split rubidium gas, Fig. 3 and text](https://arxiv.org/pdf/1005.1922). Only three summaries, including two approximate values. Convert dB to a variance ratio using 10^(dB/10). Independent baseline 1. No interpolated temperature curve.

## 3. Reuse and open questions

Run `sh run_all.sh` here. Tested on NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8 and pandas 2.2.3. The numeric inputs are embedded in [build.py](build.py). [compare.py](compare.py) reads the published CSV. Repeated runs matched. For published data use source, location, series, x, observable and kind together. Blank errors are missing. Signed check residuals equal reconstruction minus reference.

The 364 boundary rows include 297 downward crossings, 28 upward and 39 no-crossing cases. These mix different thresholds and sensitivity curves. They are dependent. Each bracket uses adjacent samples, with the next sample and remaining extrema recorded. Missing next sample means follow-up unknown. A noncrossing row gives domain endpoints and full extrema. Always refers only to the grid. Thresholds are exploratory benchmarks selected in the code. Crossings do not establish phase transitions. For further tests split by entire apparatus, preserve detector corrections and hold out raw curves. Keep reliability, entanglement, interference and individual outcomes separate.
