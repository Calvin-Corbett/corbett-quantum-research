# Did a real ion emission already choose its decay branch?

17 December 2026 · [Gravity-shifted photon proposal](redshift-emission-time-choice.md) · [Earlier remote herald analysis](photon-click-source-selection.md)

Published ion–photon counts provide a laboratory constraint on one version of the first-emission law. In this experiment the ion's later microwave pulse used the photon timestamp to correct a Zeeman phase. The data still require coherence between two radiative alternatives. A model in which the release chose a definite \(\pi\) or \(\sigma\) decay channel on every accepted shot is incompatible with the observed correlations. In an ideal polarization calibration, the phase scan bounds the fraction of such shots at **17.8%** with a one-sided 95% sampling bound. This tests an atomic decay, with no gravitational claim.

## Specify what the first emission would choose

Feng et al. excite a trapped ytterbium ion and collect one spontaneous photon in a direction perpendicular to the magnetic field. The \(\pi\) transition contributes a \(V\)-polarized photon with the ion in \(|\uparrow\rangle\). The two \(\sigma\) transitions contribute to \(H\) and two ion Zeeman levels. In the ideal collected state the alternatives are

\[
\frac{|\uparrow,V\rangle+
 (e^{i\phi}|1,-1\rangle+e^{-i\phi}|1,+1\rangle)|H\rangle/\sqrt 2}{\sqrt 2}.
\]

The Zeeman phases depend on release time. The reported protocol accepts a photon in a 60 ns window and uses the detection time in the phase of its two-tone microwave conversion of the \(H\) branch to \(|\downarrow\rangle\). These operations can make \((|\uparrow,V\rangle+|\downarrow,H\rangle)/\sqrt2\). The apparatus records a click and tests the spin and polarization in complementary bases. The average excitation lifetime is approximately 8 ns. [Feng et al., Fig. 1 and the ion–photon entanglement section](https://doi.org/10.1038/s41467-023-44220-z) · [Accessible article](https://arxiv.org/html/2306.14405).

Test the explicit candidate that a real first release projects the alternatives onto \(\pi\) or \(\sigma\), with probabilities given by their ordinary rates and the collection efficiencies upon heralding. Selecting an individual \(\sigma^+\) or \(\sigma^-\) transition at release is also a selection of the \(H\) group. The photon polarization or the atomic decay product could retain the selected label. After selecting a group the state is separable between ion and photon. A local microwave conversion using the timestamp cannot restore their lost correlation in the complementary basis. This is a constraint on the proposed projection at release. The count itself and its time alone can occur with either instrument. It assumes the reported timestamp feed-forward is local and does not use the photon analyzer outcome to program the ion readout.

## Reconstruct the witness from the authors' counts

The publisher supplies joint counts in the source workbook. In the workbook's order \((\uparrow V,\downarrow V,\uparrow H,\downarrow H)\), Figure 2a has \((650,24,55,655)\). Figure 2b has \((532,23,46,462)\), with the analogous rotated-basis labels. The latter counts are the **same shots** as the 0.2 rad setting in Figure 2c. Use them once. The scan includes 19 settings. Figure 2 totals agree with their four classification counts. Figure 4 lists different classification and total denominators in the workbook, so it is outside this reconstruction. [Publisher's source data, main text sheet](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-023-44220-z/MediaObjects/41467_2023_44220_MOESM3_ESM.xlsx).

Let \(d\) be the matched fraction in the path basis, \(x\) the matched fraction at the reported diagonal-basis phase, and \(e_1,e_2\) the two wrong-path populations. With a common heralded state and calibrated acceptance for both analyzers, \(C=2x-1\) is the complementary correlation. The Bell-state fidelity obeys

\[
F\ge\frac{d+C-2\sqrt{e_1e_2}}{2}=0.880298.
\]

Indeed \(C/2\) is the sum of the target and the other opposite-corner real coherences. Positivity bounds the latter by \(\sqrt{e_1e_2}\). This count-based value recovers the published bound. If fully selected histories are separable and constitute fraction \(\alpha\) of the accepted trials, \(F\le1-\alpha/2\). Thus the point-estimate ceiling is **23.94%**, even allowing arbitrary local states on the selected histories. A more conservative 95% bound is **32.29%**. For it, use \(F\ge d+x-1\), a binomial lower confidence bound for \(d\), and another for \(x\) with the phase scan included. Allocate 2.5% one-sided failure probability to \(d\) and 2.5% split across the 19 candidate phases for \(x\).

The specified \(\pi/\sigma\) model has a stronger bound. If a selected photon still has definite \(H\) or \(V\) when the diagonal analyzer acts, it gives zero expectation of the transverse polarization operator. The contribution of every selected trial to \(C\) is then zero, and

\[
\alpha\le 1-C .
\]

The counted \(C=0.870179\) gives **12.98%** at the observed proportions. A one-sided exact binomial interval for the matched fraction, with 5% failure probability split across the 19 phase settings, gives **17.76%**. At the point estimates, this bound is tight for the four path-basis populations and the one complementary correlator alone. A Bell component of weight \(C\) supplies the observed coherence, with a positive path-diagonal remainder supplying the excess populations. The bound does not require assigning the unmatched detected trials to one cause.

If a selected branch has at most \(\epsilon\) wrong-polarization population in the calibrated \(H,V\) basis, its transverse signal can be as large as \(\mu=2\sqrt{\epsilon(1-\epsilon)}\) for \(0\le\epsilon\le1/2\). The ceiling with the same calibrated correlation is \((1-C)/(1-\mu)\) when \(\mu<1\). For example, a separately established 1% leakage bound would raise the 95% ceiling to **22.18%**. The 1% is illustrative. These count data do not supply that calibration.

There is also a check allowing unequal and unknown efficiencies for the two photon analyzer ports. If acceptance within either port is independent of the spin result, the true complementary correlation is a convex average of the two conditional spin contrasts. It is at least the smaller of them. The source counts then give a **27.02%** ceiling at 95% for a definite \(H,V\) branch, accounting for two ports at each of 19 phases. This statement still requires the conditional sample in each output to represent that output and says nothing about photon emissions lost before the analyzed ensemble.

## Separate an imperfect timing correction from a real choice

The workbook gives aggregate counts by measurement phase. It does not give the per-shot photon timestamps or a timing-correction-off arm. An additional experiment could sweep a controlled phase error \(\delta\) in the reported two-tone conversion while holding the collected photons and their time gate fixed.

Under ordinary dynamics the wrong phase recovers the symmetric \(H\) branch with amplitude \(\cos\delta\). The rest is an orthogonal ion state. If that leakage is resolved, the resulting \(H\)-conditional conversion population is \(\langle\cos^2\delta\rangle\), while the phase-aligned joint coherence is \(\langle\cos\delta\rangle\). Independent centered Gaussian phase error of variance \(v\) gives \((1+e^{-2v})/2\) and \(e^{-v/2}\), respectively. A real group selection on a fraction \(\alpha\), with the same ion conversion on both selected and ordinary histories, leaves the first signature and multiplies the second by \(1-\alpha\). A controlled group projection and an independent calibration of timing jitter and polarization leakage would measure the two effects separately within the model.

The ion measurements support the use of a timestamp correction as in the gravity proposal. They constrain a selection of these atomic decay branches within the accepted sample. The gravity receiver, a source initially entangled with an independent protected reference, and the injected-phase comparison remain separate proposed experiments.

The [checker](feng_ion_emission_selection_check.py) reads the publisher's workbook, verifies the duplicate row and denominators, reconstructs both bounds, and verifies the timing-control model against explicit state vectors. It uses NumPy, SciPy and openpyxl. Run it directly with an optional path to a saved workbook or with the [shell runner](run_all.sh) to fetch the pinned public source. [Saved check output](results/feng-ion-emission-selection.txt).
