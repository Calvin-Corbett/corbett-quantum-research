# Independent calibration and identifiability review

Date: 2026-12-11. Scope: Henke et al., *Observation of quantum entanglement between free electrons and photons*, [article](https://www.nature.com/articles/s41567-026-03508-9), [source archive](https://doi.org/10.5281/zenodo.22145272). This review uses the public processed interference data and read-only source conventions. It does not supply a new confidence interval, disprove the published entanglement analysis, or identify objective collapse.

## 1. The strongest deterministic result

The source's Y and Z fitted interference curves cannot have one common electron marginal under the following model: a common joint state, complementary photon projectors, one electron phase measurement up to a setting-dependent phase origin, and arbitrary positive **constant** efficiency factors for each photon port. The conclusion survives unknown port-efficiency ratios. It is a consistency failure of that restricted central-curve model, not a statistical significance claim.

Write each fitted port intensity as

$$
I_{jb}(\phi)=a_{jb}+u_{jb}\cos\phi+v_{jb}\sin\phi,
\qquad z_{jb}=\frac{u_{jb}+iv_{jb}}{a_{jb}},\quad a_{jb}>0.
$$

Here j labels the photon setting and b its two complementary ports. Suppose the observed signal is a positive constant gain $g_{jb}$ times the Born probability for that port. Correcting the gains and summing the ports gives

$$
\frac{I_{j1}}{g_{j1}}+\frac{I_{j2}}{g_{j2}}
\propto \operatorname{Tr}[(E_\phi\otimes I)\rho],
$$

where the proportionality scale can differ across settings. The normalized complex harmonic must therefore equal a common marginal phasor, apart from an allowed phase-origin rotation. For any positive gains that phasor lies on the segment

$$
z_j(w)=wz_{j1}+(1-w)z_{j2},\qquad 0<w<1,
$$

with $w=(a_{j1}/g_{j1})/(a_{j1}/g_{j1}+a_{j2}/g_{j2})$. The closed segment gives conservative infimum/supremum bounds, allowing limiting arbitrarily large gain ratios.

Let $d=z_{j1}-z_{j2}$. Its smallest radius is attained at

$$
w_*=\operatorname{clip}_{[0,1]}
\left[-\frac{\operatorname{Re}(z_{j2}^*d)}{|d|^2}\right],
\qquad V_{j,\min}=|z_{j2}+w_*d|,
$$

with the equal-endpoint case handled directly. Convexity gives

$$
V_{j,\max}=\max\{|z_{j1}|,|z_{j2}|\}.
$$

Multiplying both endpoints by an arbitrary unit-modulus phase leaves this radial interval unchanged. Thus disjoint radial intervals rule out a shared marginal even if the separate phase origins are unknown. Overlapping radial intervals are only a necessary consistency condition; they do not by themselves prove a shared physical joint state exists.

### Source-data results

`phasor_segment_check.py` reads `Data/Figure3d_interference_pattern.mat`, first extracting the coefficients of the supplied fitted curves, then independently fitting the processed phase-binned intensities by ordinary least squares. The two routes agree to a maximum absolute coefficient discrepancy of 3.994e-8. The source MAT SHA256 is `caed894db86554c8593c1ed8d3f5c1c05906f72923860349b58c2ef24a504b2f`.

| Photon setting | Port-1 visibility | Port-2 visibility | Possible marginal visibility for arbitrary positive constant port gains |
|---|---:|---:|---:|
| X | 0.216155251 | 0.685459642 | [0.216155251, 0.685459642] |
| Y | 0.145234165 | 0.167198159 | [0.111504803, 0.167198159] |
| Z | 0.522965412 | 0.687406967 | [0.494450372, 0.687406967] |

The Z minimum exceeds the Y maximum by **0.327252213**. Constant gain corrections cannot remove this gap. The source paper already discusses reduced contrast in the later Y acquisition and a conventional contamination explanation; this audit is a quantitative necessary-condition check, not discovery of an unexplained anomaly.

Two conditional descriptions follow:

1. If all differences are attributed to a scalar contrast multiplier on one common marginal, its Y/Z magnitude ratio must be at most $0.167198159/0.494450372=0.338149526$. Using the displayed port weights without gain changes gives 0.251966415.
2. If all differences are attributed instead to distinct physical electron states and the assumed phase POVM is correct, their trace distance is at least half the radial gap, 0.163626106. This uses $D(\rho,\sigma)=|\mathbf r-\mathbf s|/2$ for qubits and the fact that a transverse Bloch-vector difference cannot exceed the full difference.

Neither statement assigns the discrepancy to a particular physical cause. Phase-dependent acceptance, mode-dependent photon loss, different electron phase POVMs, background/envelope errors, or source drift can invalidate the restricted common-marginal model. The processed samples have correlations and noninteger values. They are not raw independent Poisson counts, and neither coefficient agreement nor the gap is a calibrated significance calculation.

## 2. Review of the physical-state fits

`scripts/calibration_physical_fit.py` uses the exact Jones-projector convention exported from the source, not exact Cartesian Pauli axes. Its electron phase convention agrees with

$$
E_\phi=\tfrac12\begin{pmatrix}1&e^{i\phi}\\e^{-i\phi}&1\end{pmatrix}.
$$

For a complex path multiplier $\eta=u+iv$, its cosine and sine operators are respectively $(u\sigma_x+v\sigma_y)/2$ and $(v\sigma_x-u\sigma_y)/2$. The implementation's sine sign and conjugation are correct. Dividing the two-port harmonic coefficients by twice their summed fitted DC yields the intended Born-probability normalization. Weighting cosine and sine residuals by $1/\sqrt2$ gives the phase-integrated squared curve residual. This is a deterministic metric, not a sampling likelihood.

The one-state model without contrast drift gives an integrated port RMS of approximately 0.032499 in this normalization. A common positive 4-by-4 prestate with common A/B blocks free relative to the separate cathodoluminescence calibration, and setting-specific complex path multipliers, reproduces all 18 retained harmonic coefficients. The multipliers, anchored to X, are

$$
\eta_X=1,\qquad
\eta_Y=0.243857539+0.002322917i,\qquad
\eta_Z=0.967700252+0.017668635i.
$$

Their moduli are at most one, so they define ordinary completely positive electron phase-noise channels. Exact retained-summary fits exist with both an extra uniform dephasing parameter c=0 and c=0.2. An independent implementation using direct Kraus/Born operators and a different SDP solver reproduced these cases; see `root_fit_independent_check.py` and its JSON output. This establishes a real ambiguity in that enlarged summary model.

It does **not** establish that c=0.2 is compatible with every measured quantity. Holding separately fitted conditional photon states fixed produces an RMS near 0.05436, so that restriction is not a complete joint fit. The separate photon states themselves were obtained here by simple equal-weight least squares, with RMS around 0.063 and 0.064; they are deterministic summaries of processed maps, not exact calibration truths or their original likelihood estimates.

The further example allowing free per-setting positive port gains and accepted path population pL=0.33 must be labeled as an existence example with those additional freedoms. It does not establish the actual detector gains or path acceptance. Incident pL=0.64 and accepted pL=0.33 could be connected by a simple ordinary path filter only if its left/right acceptance ratio were approximately

$$
\frac{\eta_L}{\eta_R}=
\frac{0.33}{0.67}\frac{0.36}{0.64}=0.277052239.
$$

The experiment's path-dependent emission, collection, and conditioning rates would be needed to assess whether that particular example is physically appropriate. Free coincidence gains also need not equal the gains applying to the separate photon polarimetry maps.

### Repository script review

The subsequent repository scripts `calibration_consistency_audit.py` and `calibration_physical_fit.py` were inspected independently. No blocking mathematical or statistical-labeling error was found. The port-segment formula, exact source projector convention, fitted-DC normalization, complex multiplier signs, and equal-port phase-integrated objective agree with the derivations above. The physical-fit script directly checks its harmonic operators against the full Born formula and saves explicit states and residuals. It cross-checks the c=0 and c=0.2 witnesses with SCS as well as Clarabel. The script explicitly says the phasor-derived drift factors are fitted from the same data rather than independently calibrated.

Neither script estimates or propagates a covariance matrix. They consistently label their outputs deterministic sensitivity results, so no covariance-based conclusion is supported or implied. The sample-mean and fitted-DC normalizations differ slightly; the consistency script records that ratio rather than treating the two normalizations as identical. The gain-independent segment result allows only scalar positive port gains, not arbitrary mode-dependent or phase-dependent efficiencies. The extra free-gain/path-population example remains a separate nuisance-model illustration, outside the scope of the constrained fits in `calibration_physical_fit.py`.

## 3. Why a flexible fit cannot identify added dephasing

### Source/channel factorization

With an unconstrained CP source map $\mathcal F$, every probability predicted by an extra channel $\mathcal D_c\circ\mathcal F$ is also predicted at c=0 by the alternative source $\mathcal F'=\mathcal D_c\circ\mathcal F$. The replacement remains CP, and remains trace-nonincreasing when $\mathcal F$ is trace-nonincreasing. Therefore the data cannot establish c>0 from that factorization alone. A restricted, independently justified source model can give upper compatibility bounds; a positive fitted c would otherwise reflect model restrictions, priors, or regularization.

A simple version is $V_{\rm obs}=\eta_{\rm readout}r_{\rm source}(1-c)$. A visibility measurement alone does not determine all three factors. Replacing a source parameter by a completely positive reconstruction does not remove this ambiguity.

### Free state per photon setting

If each setting may have its own state, measurements in that photon basis are exactly reproducible by a separable state. Given any candidate $\rho_j$, apply unread dephasing in the photon basis measured at setting j:

$$
\widetilde\rho_j=\sum_b(I\otimes\Pi_{jb})\rho_j(I\otimes\Pi_{jb}).
$$

For rank-one photon projectors this is an electron-state/photon-label classical mixture. It leaves every probability $\operatorname{Tr}[(E\otimes\Pi_{jb})\rho_j]$ unchanged for all electron observables E measured in that same acquisition. Equivalently, the six physical fitted fringes can be reproduced by setting-specific mixtures of electron qubits with those phasors and classical photon labels. This does not reproduce other independently imposed common-state calibrations automatically. It shows why unrestricted setting-dependent state freedom removes cross-setting entanglement inference. In a block-acquired experiment it can be an ordinary drift model; no retrocausal dependence on a later setting is required.

## 4. Conditioning: the valid contraction and its limitation

The accepted source map is trace-nonincreasing CP, not generally a normalized CPTP map. Its success probability depends on the input, and $\mathcal F(\rho)/\operatorname{Tr}\mathcal F(\rho)$ is generally nonlinear.

Nevertheless, a useful contraction follows if a reduced electron input is uncorrelated with a fixed source environment and the source preserves the two electron paths. Write its effective Kraus vectors as

$$
K_\ell=|L\rangle\otimes|a_\ell\rangle\langle L|
+|R\rangle\otimes|b_\ell\rangle\langle R|.
$$

For input diagonal populations a,b and off-diagonal element z, form matrices U and V with columns $a_\ell,b_\ell$. The output blocks are

$$
A=aUU^\dagger,\quad B=bVV^\dagger,\quad X=zUV^\dagger.
$$

Using support inverses,

$$
\|A^{-1/2}XB^{-1/2}\|
\le\frac{|z|}{\sqrt{ab}},
$$

because $(UU^\dagger)^{-1/2}U$ and $(VV^\dagger)^{-1/2}V$ have operator norm at most one. Normalizing the output cancels from this block norm. Path-dependent success can rebalance raw fringe visibility while respecting this normalized-coherence bound.

The uncorrelated-source premise is essential. Initial path-phase labels retained in or transferred into the photon can have reduced electron coherence r but joint block norm one, even at acceptance probability one. The explicit construction and independent uniform-dephasing commutation proof are in `source_filter_and_dephasing_memo.md`. Reduced reference visibility is not interchangeable with a uniform dephasing factor acting on the full correlated input.

An actually independent uniform electron-path $\mathcal D_c$, acting identically on all retained source modes, commutes with path-preserving CP filters. Its accepted-state block bound therefore survives such filtering. A mode-correlated event rate or a filter accessing an event/noise record is a different model and must not inherit the same bound.

## 5. The weaker per-fringe bound and background sensitivity

For a single calibrated phase measurement on a conditional electron state,

$$
V=\frac{2|x|}{a+b},\qquad |x|\le\sqrt{ab}.
$$

An independent uniform path-dephasing channel gives

$$
V_{\rm out}=(1-c)V_{\rm in}\le1-c.
$$

Thus one stable fringe acquisition gives c≤1−V without requiring all photon settings to share a state. If the conditional path populations p and 1−p are separately known, the bound sharpens to $c\le1-V/[2\sqrt{p(1-p)}]$. Photon-local postselection and constant positive port gains do not spoil this argument when they commute with the specified independent channel.

The largest supplied fitted conditional visibility, 0.687406967, gives the **illustrative central-value** result c≤0.312593033 under this model. It is not an experimental confidence bound. In particular, over-subtracting a constant background raises fitted visibility. Phase-dependent background subtraction can change both harmonic and offset.

To make a conservative version explicit, write the observed fit as $a_{\rm obs},B_{\rm obs}=u_{\rm obs}+iv_{\rm obs}$. If independent calibration guarantees

$$
|a_{\rm true}-a_{\rm obs}|\le\epsilon_0,
\qquad |B_{\rm true}-B_{\rm obs}|\le\epsilon_1,
$$

then, assuming a positive denominator,

$$
V_{\rm true}\ge
\frac{\max(0,|B_{\rm obs}|-\epsilon_1)}{a_{\rm obs}+\epsilon_0}.
$$

This can replace V in the upper bound, after statistical uncertainty is separately included. The current archive does not provide these calibrated error bounds for all settings. Unknown phase-dependent acceptance, an uncalibrated spatial envelope, or phase-bin assignment correlated with drift can invalidate even this fallback. Ordinary phase noise and an objective event giving the same unread channel remain indistinguishable.

## 6. Controls that would make the next experiment more discriminating

1. **Preserve the sampling model.** Retain raw time-tagged signal and sideband events, settings, exposures, energy/spatial selection, transformation weights, and time ordering. Fit nonnegative signal and accidental components jointly. Do not apply a Poisson likelihood to background-subtracted, interpolated, or normalized intensities.
2. **Break the setting/time confound.** Interleave and randomize photon settings with repeated reference settings in short blocks. Reconstruct the common-sum phasor in each block before pooling a joint state. Both photon ports and no-click rates are useful only with exposure and acceptance information.
3. **Calibrate the relevant modes.** A detector's overall efficiency does not bound phase-tag-dependent or spectral-mode-dependent acceptance. Source-mode correlations require matched conditioning of the reference and accepted samples.
4. **Check the scalar-noise model directly.** Repeat the same photon setting before and after an interval. Pure electron path dephasing predicts the same complex multiplicative change for both conditional port phasors and leaves port DC probabilities unchanged. Violations falsify that restricted noise model without attributing the cause.
5. **Anchor preparation and readout.** Known independent reference states or measurements are needed to separate source coherence, phase-readout sharpness, and channel dephasing. Self-consistent tomography can test compatibility and detect correlations, but does not remove every gauge or factorization ambiguity.
6. **Vary a controlled physical exposure.** Fixed preparation/readout with variable post-emission evolution time, distance, or environmental noise can test a predicted rate law. Ratios can cancel stable multiplicative calibration factors. They still do not establish an objective event if an ordinary environmental model predicts the same channel.

An additional finite-dimensional consistency test is available with many independent preparations and measurements. The unnormalized probability matrix $D_{ij}=\operatorname{Tr}(\rho_iE_j)$ has rank at most d² under one stable d-dimensional model. With sufficiently large invertible subblocks, the corresponding Schur-complement/loop residual should vanish. This is a gauge-invariant correlation diagnostic, not a way to assign noise to a unique physical component. The present two isolated path preparations do not provide a broad overcomplete preparation grid, and conditioning denominators must be handled consistently.

## 7. Primary literature and novelty boundary

- S. J. van Enk and R. Blume-Kohout, *When quantum tomography goes wrong: drift of quantum sources and other errors*, New Journal of Physics 15, 025024 (2013), [arXiv](https://arxiv.org/abs/1302.0932), [DOI](https://doi.org/10.1088/1367-2630/15/2/025024). Explicitly addresses failure of the single-underlying-state assumption and model-comparison qualifications.
- T. Proctor et al., *Detecting and tracking drift in quantum information processors*, Nature Communications 11, 5396 (2020), [arXiv](https://arxiv.org/abs/1907.13608), [DOI](https://doi.org/10.1038/s41467-020-19074-4). Demonstrates time-series methods for detecting and localizing drift; it does not license interpreting spatial phase samples as chronological observations.
- S. T. Merkel et al., *Self-Consistent Quantum Process Tomography*, Physical Review A 87, 062119 (2013), [arXiv](https://arxiv.org/abs/1211.0322), [DOI](https://doi.org/10.1103/PhysRevA.87.062119). Shows that systematic preparation and measurement errors are not cured simply by taking more samples under an incorrect model.
- C. Jackson and S. J. van Enk, *Detecting correlated errors in state-preparation-and-measurement tomography*, Physical Review A 92, 042312 (2015), [DOI](https://doi.org/10.1103/PhysRevA.92.042312). Establishes the gauge ambiguity and gauge-invariant consistency diagnostics for unknown preparation and measurement devices.
- A. F. McCormick, S. J. van Enk and M. Beck, *Experimental demonstration of loop state-preparation-and-measurement tomography*, Physical Review A 95, 042329 (2017), [DOI](https://doi.org/10.1103/PhysRevA.95.042329). Demonstrates correlated-error detection without assuming known states or measurement devices, under a dimension assumption.
- M. Cattaneo et al., *Self-consistent quantum measurement tomography based on semidefinite programming*, Physical Review Research 5, 033154 (2023), [DOI](https://doi.org/10.1103/PhysRevResearch.5.033154). Provides a relevant physical constrained-fitting approach; fitting positivity does not by itself identify an objective dephasing factor.

The contribution of this pass is a reproducible application: a gain- and phase-origin-independent central-curve inconsistency diagnostic for this source data, explicit ordinary CP countermodels, and a statement of the additional calibrations needed to interpret a path-dephasing bound. The general physics, drift concerns, CP-map facts, and tomography gauge limitations are established. No historical priority is asserted for the elementary segment construction or the derived conditional bounds.


## Final numerical integration

The five new repository scripts were executed through `bash run_all.sh --calibration-only`. Their raw output is retained in `results/stdout`; explicit matrices, primal/dual witnesses and solver statuses are in the associated JSON results. The underlying data and mathematics were checked by separately tasked AI agents; this is not external peer review. The final manuscript labels all central-value caps and residual profiles as conditional calculations, not experimental confidence limits.
