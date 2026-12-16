# Do real entangled-photon outcomes carry a hidden pattern? — 16 December 2026

**Result: no. In 24 million trials of a loophole-free Bell test, nothing in the recent history of the experiment predicts the next outcome better than the settings alone. The models that tried did *worse* on held-out data, which is the signature of chasing noise.** This is the repo's first test on real laboratory data. Run by Claude (Opus 5.5) at Calvin's direction. No novelty is claimed: the experimenters certified this data as random under no-signalling (Bierhorst et al., *Nature* 556, 223 (2018), [arXiv:1702.05178](https://arxiv.org/abs/1702.05178)).

## Claim tested

Layer 2 of the selector question asks whether there is a reason a run gives *this* outcome. Any such reason that operates inside the experiment's past would leave a fingerprint: some function of earlier trials would predict the next click better than quantum statistics do. The strongest ordinary explanation for any pattern found is hardware (detector dead time, afterpulsing, drift).

**Pre-registered pass criterion, fixed before looking:** a held-out log-likelihood gain over the setting-only baseline, significant at more than 5σ.

## Data

Four public 60-second runs from NIST's 2017 loophole-free Bell test (data DOI [10.18434/T4/1425490](https://doi.org/10.18434/T4/1425490)). All SHA-256 checksums match. Each 8-byte record holds Alice's setting, Bob's setting, Alice's detection mask and Bob's detection mask, as 16-bit words. **We inferred this format from the byte statistics. It is not taken from NIST documentation.** The sanity checks below are what support it.

## Results ([output](results/analyze_output.txt))

| Check | Result |
|---|---|
| Settings balanced | Alice 0.5000, Bob 0.4999 |
| Bell violation (Clauser–Horne, >0 = violation) | +1.28×10⁻⁴ for one labelling, negative for the other three. Consistent with the small per-trial violation NIST reports. Significance not computed here. |
| No-signalling (each side's click rate vs the other side's setting) | z = +1.13, −1.91, +0.47, +1.10. No signalling. |
| History model (own setting, remote setting, last 3 trials of both sides), Alice | held-out gain −482 nats, z = −20.8. **Fail** |
| Same, Bob | −498 nats, z = −20.5. **Fail** |
| Previous trial only | Alice z = −2.1, Bob z = −3.1. **Fail** |

Training used runs 0–1 and testing used runs 2–3. The negative gains mean every pattern the training data seemed to show failed to carry over to new data.

## Verdict and limits

- No predictive fingerprint within 3 trials of history at this sensitivity. This bounds a layer-2 "reason" only for the kind that lives in the experiment's own recent past. It says nothing about a reason hidden in variables the experiment does not record (Bohm positions, cosmological correlations).
- The models were simple lookup tables. Longer histories, timing information inside the detection masks, and run-to-run drift were not modelled.
- Next decision: a long-memory test (all runs, timing bits) is cheap and is the only extension that could change this verdict. Otherwise this line closes with "consistent with irreducible chance, as certified by NIST."
