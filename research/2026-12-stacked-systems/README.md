# Adding components and testing predictability

## 1. Cross-system test, 15 December 2026

Reject a universal irreversible visibility threshold based on count in these models. No physical collapse test or new laboratory data. Run sh run_all.sh with NumPy. Two runs matched [output](results/scan.txt).

Two seeds × 2048 layouts × four noise models × 512 sizes = 8,388,608 nested evaluations. These are related prefixes, not independent physical objects. At each size prepare a fresh balanced two-branch state. Add signed site responses to Gaussian phases (independent, common or common within blocks of eight) or a shared binary phase. Signs are uniform positive, alternating, alternating by block or random in equal shares. Single-site RMS is log uniform from .005 to .7 radians. Visibility is the magnitude of the mean phase factor. No time reversal is implied.

At 50% visibility 870 of 1921 shared Gaussian builds that crossed below later returned to threshold or above. Independent noise gave 0 of 2194. Opposite responses cancel common shifts. Direct path guesses stay at 50% by construction. In the aligned interference basis optimal success is (1+visibility)/2. The 90% and 10% controls are in the output. A Gaussian variance model fits Gaussian examples by construction but misses binary visibility by about 0.20 mean absolute error. Equal variance alone fails. The separate center-of-mass calculation illustrates an averaging floor from common displacement, with no atomic billiard simulation.

## 2. Published evidence

[Superconducting processor, Table I](https://arxiv.org/pdf/1712.07080). Unweighted log fits trained on 1–4 qubits predict measured coherence times at 5–8 with 10.3% mean absolute percentage error for inverse size versus 63.3% for inverse square. Retrospective, four test points. [Trapped ions](https://arxiv.org/pdf/1009.6126) report quadratic short-time error scaling under shared noise. This differs from fitting inverse lifetimes.

[C70 scattering, Tables 1 and 2](https://arxiv.org/pdf/quant-ph/0307238). Leave one gas out among 12. On ten gases with published theory, mean absolute percentage errors for threshold pressure were 28.1% constant, 23.5% mass power and 15.7% published model. Published theory was not refit or blinded. The six object estimates are extrapolations for different geometry, compared with a naive mass rule. No validation on those objects.

## 3. Next decision

Predict visibility from independently calibrated noise distributions on unseen layouts before fitting thresholds. Stop if known noise explains the data. A path outcome requires separate evidence.

### Follow-up on individual transitions, 15 December

[Code](attribute.py) and [output](results/attribute.txt). Compare adjacent fresh preparations, holding all prior responses fixed. Each rise from below 0.5 to at least 0.5 counts once. Builds may cross repeatedly. Proportions depend on the sampled designs and threshold.

* Shared Gaussian (17,076 crossings) and blocks of eight (570) required opposite response in the active group. Flip only that last sign and all these crossings disappear. For prior signed sum S and new sign s, the change in log visibility is −σ²(1+2Ss)/2. This follows by subtracting the two squared sums. Independent Gaussian additions always reduce contrast.
* Shared two-valued phase ±σ gives visibility |cos(σS)|. The change in squared visibility is −sin((2S+s)σ) sin(sσ). Even with increasing |S| the two phase directions can approach each other around the circle. Of 64,661 crossings, 39,343 followed the existing direction and 25,318 opposed it. Flipping the last sign still permits 3,325 crossings. Direction counts are descriptive, not exclusive causal shares.
* Redraw only the added site's disturbance independently with identical marginal distribution. All 82,307 upward crossings disappear. For additive phases X and Y, independence gives |E exp(i(X+Y))| = |E exp(iX)| |E exp(iY)| ≤ |E exp(iX)|. Dependence is necessary here and insufficient on its own. This is an established probability identity, not a newly inferred law.

A physical test would randomize shared versus independent drives with matched spectra and strengths and measure signed fringe quadratures at fixed exposure. Check that adding a site leaves the original dynamics unchanged. No tested intervention distinguishes individual outcome selection. Two repeated runs matched.
