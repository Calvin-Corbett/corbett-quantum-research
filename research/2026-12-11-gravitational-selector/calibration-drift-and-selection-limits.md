# Calibration, drift and what the photon data can rule out

**11 December 2026. Status: no physical outcome-selection mechanism or collapse signal established.**

This pass finds a concrete calibration problem for using the published electron–photon data as a new collapse constraint. The six central fringe curves cannot all describe one common electron marginal under the simplest shared-state/readout model. Unknown positive constant detector gains, even combined with a separate phase offset for each setting, cannot reconcile them. Ordinary setting-dependent contrast changes can reproduce the curves with a physical quantum state.

The previous **4.23%** calculation remains a correct algebraic result for the supplied mean density matrix and a specified independent path-dephasing channel. It is **not a validated experimental confidence limit**. This pass makes the missing assumptions explicit, constructs alternative physical fits, and identifies what a properly calibrated test would require.

The strongest new results here are applications and consistency checks, not a claim to have invented the underlying quantum-information mathematics. Source filtering, coherence assistance, positive-block factorizations, resource weights and drift-aware tomography all have prior literature [3–8].

## 1. What was actually available

The source is Henke, Jeng, Sivis and Ropers, *Observation of quantum entanglement between free electrons and photons*, published in Nature Physics on 9 December 2026 [1], and the authors' public dataset [2]. The source authors have not reviewed or endorsed this analysis.

The three photon settings have 201, 101 and 251 spatial phase samples, each with two detector outputs. Their labels X, Y and Z refer to the actual waveplate configurations, not exact Cartesian Pauli axes. We use the Jones matrices and projectors specified in the source code. The phase vectors wrap through a cycle as spatial position changes; the fitted-curve variable `t` is a phase coordinate, **not acquisition time**.

The main MATLAB arrays contain background-corrected, processed intensities. A supplemental file repeats the same arrays exactly; it is not another independent dataset. Neither supplies a covariance matrix. There are also 100-angle-pair photon-polarimetry maps for each electron path, again stored as processed noninteger values.

Further inspection found genuine raw integer coincidence images for the Z setting: 135,116 and 114,003 counts in the two ports. However, the matching ten accidental-background images, full processing operator, and equivalent raw images for X and Y are not present in the inspected archive. Thus the accurate statement is **partial raw counts exist, but a complete joint counting likelihood is not recoverable from these artifacts**.

The archive retains 17 X and 80 Z entries of amplitude/phase summaries. Their stored standard deviations are population spreads across entries, not automatically standard errors. Their acquisition semantics are undocumented, there is no matching Y series, and their 300-pixel profiles are not supplied with a transformation to the shorter main arrays. They therefore cannot be attached to the main data as error bars. The [source audit](calibration-source-data.md) records these details and a limited common-phase diagnostic.

The main paper itself identifies Y as a later acquisition and suggests carbon deposition as a likely reason for its reduced contrast [1]. That is a reason to examine drift; it is not a calibrated drift trajectory.

## 2. A consistency test that does not require full tomography

### 2.1 Complete photon outputs must recover the same electron marginal

In the source convention,

$$
E_\phi=\frac12\begin{pmatrix}1&e^{i\phi}\\e^{-i\phi}&1\end{pmatrix},
\qquad P_{j1}+P_{j2}=I.
$$

For one common joint state and properly corrected efficiencies,

$$
p_{j1}(\phi)+p_{j2}(\phi)
=\operatorname{Tr}[(E_\phi\otimes I)\rho]
$$

must be independent of the photon setting $j$. Here these are projector expectation curves; a continuous phase-POVM density is $E_\phi/\pi$. This normalization distinction changes no visibility or consistency result.

Fit each supplied port curve as

$$
I_{jk}(\phi)=a_{jk}+b_{jk}\cos\phi+d_{jk}\sin\phi,
\quad a_{jk}>0,
\quad z_{jk}=\frac{b_{jk}+i d_{jk}}{a_{jk}}.
$$

Its conditional visibility is $|z_{jk}|$. We independently fitted the processed observations by linear least squares and compared the coefficients with the source's stored fitted curves. The maximum coefficient difference is $3.994\times10^{-8}$ in the source intensity units. The stored fitted curves were used only as a cross-check, never as additional observations.

With the supplied relative port scaling, the summed visibilities are:

| Photon setting | Summed fringe visibility |
|---|---:|
| X | 0.52651420 |
| Z | 0.50959284 |
| Y | 0.12840028 |

This is a descriptive comparison of central fitted curves, not a statistical rejection.

### 2.2 Unknown constant gains cannot remove the central mismatch

Allow completely unknown positive constant gains in the two ports. Correcting them changes the relative positive weights of the two conditional curves. The corrected marginal phasor must lie on the line segment

$$
z_j(w)=w z_{j1}+(1-w)z_{j2},\qquad 0\le w\le1.
$$

The endpoints $w=0,1$ describe the closure of the range for strictly positive finite gains. Allowing them enlarges the admissible set, making the contradiction conservative.

Its largest magnitude occurs at an endpoint. Its smallest magnitude occurs at

$$
w_* = \operatorname{clip}_{[0,1]}
\left[-\frac{\operatorname{Re}[(z_{j1}-z_{j2})^*z_{j2}]}
{|z_{j1}-z_{j2}|^2}\right].
$$

This gives the following complete radial ranges. These are **nuisance-parameter ranges, not confidence intervals**:

| Setting | Marginal visibility allowed by arbitrary positive constant port gains |
|---|---:|
| X | 0.21615525–0.68545964 |
| Z | **0.49445037–0.68740697** |
| Y | **0.11150480–0.16719816** |

The Z and Y ranges do not overlap. An independent common phase offset for either setting merely rotates its segment and cannot close this radial gap.

Consequently, the central curves require a change beyond constant detector gains and phase origins: source-state/contrast changes, phase-dependent acceptance, a changed electron readout, or an additive-background/envelope correction are possibilities. This does not violate quantum mechanics or no-signalling. The measurements occurred in different acquisitions, and the tested hypothesis includes a common state and a fixed measurement model.

Two conditional quantitative consequences are useful:

- If only scalar contrast attenuation changes between Y and Z, its factors must satisfy $\eta_Y/\eta_Z\le0.33814953$, even after arbitrary positive constant gain correction. With the supplied port scaling the ratio is 0.25196642.
- If the entire discrepancy instead comes from different electron states under the same calibrated phase POVM, their marginal trace distance is at least $(0.49445037-0.16719816)/2=0.16362611$. This is not an unconditional claim that the actual source changed by that amount.

![Central fringe consistency and model sensitivity](results/calibration_consistency_overview.png)

The first two panels visualize the source central fits and gain ranges. The third is a deterministic residual comparison, not a confidence profile.

## 3. Physical conventional fits and an explicit nonidentifiability example

We next checked whether ordinary quantum channels can account for the retained fringe summaries. This is a constrained numerical compatibility exercise, not a microscopic calculation of the actual emission or contamination process.

Use **one common positive, unit-trace 4×4 prestate**

$$
\sigma=\begin{pmatrix}A&X\\X^\dagger&B\end{pmatrix}
$$

for all three photon settings. Its diagonal blocks are common across settings; they are not separate free states for each run. Allow a setting-dependent path phase/dephasing channel

$$
X\longmapsto \eta_j X,\qquad |\eta_j|\le1.
$$

This is completely positive. Writing $\eta_j=r_j e^{i\theta_j}$, it has Kraus operators

$$
K_0=\sqrt{\frac{1+r_j}{2}}U_j,
\qquad
K_1=\sqrt{\frac{1-r_j}{2}}U_j Z,
$$

where $U_j=\operatorname{diag}(e^{i\theta_j},1)\otimes I$ and
$Z=\operatorname{diag}(1,-1)\otimes I$. It can represent ordinary random phase noise; no objective outcome law is needed.

Anchor the largest supplied marginal phasor, X, to unit retention. The phasor ratios give

$$
\eta_X=1,\quad
\eta_Y=0.24385754+0.00232292i,\quad
\eta_Z=0.96770025+0.01766863i.
$$

Their magnitudes are 1, 0.24386860 and 0.96786154. They are estimated from these same central curves, not independently measured instrument parameters.

Now add the hypothetical uniform independent path-dephasing component

$$
\mathcal D_c(\rho)=(1-c)\rho+c\Delta_e(\rho).
$$

The predicted cross block in setting $j$ is then $(1-c)\eta_jX$. For each fixed $c$, fitting a positive common prestate is a convex problem. We used the exact photon projectors and a descriptive phase-integrated squared-error metric, giving equal weight to the six ports.

### Results

| Model for the six harmonic central curves | Assumed $c$ | Integrated port RMS |
|---|---:|---:|
| Common state, no setting-dependent contrast | 0 | 0.03249943 |
| Common state plus the above setting channels | 0 | $3.42\times10^{-10}$ |
| Common state plus the same setting channels | 0.20 | $3.41\times10^{-10}$ |
| Common state with diagonal blocks fixed by a separate polarimetry fit; no setting channels | 0 | 0.06330173 |
| Same fixed polarimetry blocks plus setting channels | 0 | 0.05435669 |

The two near-exact fits have strictly positive prestate minimum eigenvalues 0.03367593 and 0.00546283. An independent implementation using direct Born probabilities, explicit Kraus operators and a different solver reproduced the two fits to about $2.4\times10^{-13}$ in harmonic coefficients after a disclosed numerical rounding repair. The prestates and setting-output states are saved for inspection.

The harmonic targets use twice the fitted total DC as their common normalization. Source SI6 uses twice the sample mean. Their conversion factors in X,Y,Z order are 0.994478078, 0.998305877 and 1.003138030. The independent verification explicitly converts back to the source plotting normalization.

**What this proves:** these six retained central fringe curves alone, within this physically valid enlarged model, cannot distinguish zero extra dephasing from $c=0.20$.

**What it does not prove:** that $c=0.20$ is allowed by all the apparatus data, that the chosen contrast changes occurred, or that any positive value of $c$ is required. The separate polarimetry observations still need a joint treatment with collection, state preparation, detector response and their uncertainties. Our fixed-polarimetry sensitivity scenario does not reproduce all central fringe curves exactly, so this is not a completed calibrated model of the experiment.

A more general identifiability fact explains the problem. If a preceding CP source/emission map $\mathcal F$ is unrestricted, then data generated by $\mathcal D_c\circ\mathcal F$ are also generated by $c=0$ and $\mathcal F'=\mathcal D_c\circ\mathcal F$. A successful fit alone cannot establish $c>0$. Restrictions independently calibrated on the source and readout can give exclusions, but the dynamics must add a discriminating prediction to identify a new cause.

## 4. The dephasing theorem survives more filtering than the calibration does

The previous positive-block argument [3] gives, for a genuine common output state,

$$
c\le1-k(\rho),\qquad
k(\rho)=\|A^{-1/2}XB^{-1/2}\|_{\rm op},
$$

with support restrictions/pseudoinverses for singular diagonal blocks. At the supplied mean state $k=0.9576943747$, hence $c\le0.0423056253$. This is a channel-compatibility statement, not a claim about posterior probability or the reality of collapse events.

There is a useful robust extension of its domain. Let a trace-nonincreasing CP map describing photon generation, mode selection and losses have path-preserving Kraus operators

$$
L_\ell=P_L\otimes F_\ell+P_R\otimes G_\ell.
$$

It maps each input path block into the corresponding output block. Multiplication of all cross blocks by (1-c) therefore commutes through it:

$$
\mathcal F\mathcal D_c=\mathcal D_c\mathcal F,
\quad
\operatorname{Tr}\mathcal F\mathcal D_c(\rho)
=\operatorname{Tr}\mathcal F(\rho).
$$

The success probability is unchanged, so the identity survives normalization on accepted events. It holds even when the electron was initially correlated with other source modes. Thus **moving a genuinely uniform independent dephasing process before ordinary path-preserving filtering does not hide it**.

The scope matters. The statement does not cover event probabilities correlated with source modes, a filter given access to the event/noise flag, later path mixing that regenerates coherence, or data that cannot be represented by the assumed common state. It also does not identify whether the dephasing came from objective events or an ordinary unobserved environment.

### A low reference visibility is a different premise

The raw elastic visibility 0.73 is not automatically normalized path coherence. With ideal readout and populations 0.64/0.36,

$$
V=2\sqrt{p(1-p)}\,r=0.96r,
\qquad r=0.73/0.96=0.76041667.
$$

The supplement separately estimates coherence near 0.75. Its correction caption and the main article also report different corrected Bell-fidelity values, while the source correction script hard-codes 0.73. We retain the source-version distinctions; we do not treat these as one calibrated channel parameter. The earlier inverse- 0.73 calculation remains a test of that literal assumed channel, not proof that the actual apparatus violates positivity.

There is an even stronger conceptual limitation. Consider ordinary phase-tagged states

$$
\rho_{ES}=\frac{1+r}{2}|+\rangle\langle+|\otimes|0\rangle\langle0|
+\frac{1-r}{2}|-\rangle\langle-|\otimes|1\rangle\langle1|.
$$

The electron alone has normalized coherence $r$, while the joint path-block norm is exactly one. No selective loss is needed: acceptance is one. Retaining the tags in the photon or another observed degree of freedom is enough. This particular state is separable, also showing that $k$ is not an entanglement measure.

Consequently, reduced reference visibility cannot cap joint block coherence without a controlled preparation/assignment model. Environment-assisted coherence is established quantum information [4,5]; its application here prevents an incorrect anomaly claim.

The [filtering note](source-filtering-and-event-independence.md) gives sharp acceptance and efficiency-ratio inequalities for the *reduced* electron after side information is discarded. For unchanged accepted path populations and acceptance $a$, positivity gives

$$
|r_{\rm acc}|\le\min\left\{1,\frac{1+|r_0|-a}{a}\right\}.
$$

A tagged opposite-phase mixture saturates this. It is not a universal bound on joint electron–photon $k$ when tags enter the output.

## 5. Relaxing event independence changes the mathematical bound

Suppose an event component is path diagonal at the final stage, but event probabilities can depend on source modes, and the event and nonevent ensembles need not share one prestate. The most permissive accepted-event fraction compatible with a fixed output matrix is bounded by

$$
w_{\rm BI}(\rho)=\max_D\left\{\operatorname{Tr}D:
0\le D\le\rho,\quad D=\Delta_e$D$\right\}.
$$

This is the complement of a block coherence/asymmetry weight, an established semidefinite-program construction [6]. The dual is

$$
\min_Y\operatorname{Tr}(\rho Y),
\quad Y\ge0,\quad Y_{LL}\ge I,\quad Y_{RR}\ge I.
$$

Applying it to the same supplied mean state gives numerically feasible primal/dual witnesses with

$$
0.456648372633\lesssim w_{\rm BI}(\bar\rho)
\lesssim0.456648373989.
$$

The numerical bracket is $1.36\times10^{-9}$ wide. This is a floating-point feasibility check, not an interval-arithmetic certificate or a statistical confidence interval. A second solver agrees; its `optimal_inaccurate` status at the requested stringent tolerance is retained in the output. The simpler analytic upper bound

$$
w_{\rm BI}\le1-2\|X\|_1=0.4693385063
$$

is consistent with the optimized result.

| Question asked of the same supplied matrix | Point-state answer | Essential premise |
|---|---:|---|
| How much uniform independent projection/dephasing could act on one common prestate? | At most 4.23% | Same prestate in the event and nonevent branches |
| How much arbitrary accepted path-diagonal mixture can be included? | At most about 45.66% | Mode-dependent branching allowed; no subsequent path-coherence generation |

These numbers are not contradictory. They test different physical model classes. Neither is evidence that events actually occurred. Both inherit the common-state/calibration limitations when used experimentally.

Furthermore, accepted-event statements need not constrain the whole source strongly. If the total source acceptance is $a$, the general mixture model gives

$$
c_{\rm source}\le1-a$1-w_{\rm BI}$.
$$

A model that accepts only a coherent 0.1% subensemble can have projection in the rejected 99.9%. This mathematical counterexample violates event/acceptance independence, not quantum positivity. No such mode-dependent objective process has been inferred in the experiment.

## 6. A weaker test survives separate states across settings

For an individual acquisition with a stable state, trusted phase readout and path-preserving photon conditioning, uniform independent dephasing still implies

$$
V_{\rm out}=(1-c)V_{\rm in}\le1-c.
$$

One need not combine different photon settings into a single tomography matrix. The largest source central fitted visibility is 0.68740697, so the purely central-value implication is

$$
c\le0.31259303.
$$

This **31.26% value is not a new experimental exclusion**. Background handling and calibrated uncertainty are indispensable. A constant positive detector gain cancels from visibility, but additive or phase-dependent processing errors need not.

For example, let $a_{\rm obs}$ be the fitted DC and $B_{\rm obs}=b+id$ the complex harmonic. If external calibration bounds the DC and harmonic errors by ε₀ and ε₁, then

$$
V_{\rm true}\ge
\frac{\max$0,|B_{\rm obs}|-\epsilon_1$}{a_{\rm obs}+\epsilon_0}.
$$

That lower visibility bound can produce a conservative upper bound on $c$. The archive does not supply the necessary complete error bounds. Giving every photon setting an arbitrary state also destroys a cross-setting entanglement certificate: dephasing the photon in the currently measured basis preserves that setting's statistics while making its corresponding state separable. This does not invalidate a calibrated single-fringe coherence test; the two statements concern different information.

## 7. What a legitimate count model would need

The source uses an average of ten equal-width accidental-coincidence windows [1,2]. Under independent Poisson windows,

$$
N_{\rm on}\sim\mathrm{Pois}(S+B),\qquad
N_{{\rm off},r}\sim\mathrm{Pois}(B),
$$

the corrected pixel $D=N_{\rm on}-K^{-1}\sum_rN_{{\rm off},r}$ has

$$
\operatorname{Var}D=S+B+B/K,\qquad K=10.
$$

An unbiased empirical variance estimate is $N_{\rm on}+K^{-2}\sum_rN_{{\rm off},r}$, not $D$. With a known linear rotation/binning operator $W$,

$$
\operatorname{Cov}(WD)=W\operatorname{diag}(\operatorname{Var}D)W^T.
$$

Shared mean normalization adds covariance through its Jacobian; uncertain elastic-phase assignment requires additional shared nuisance parameters. These are standard statistical consequences, included to specify what the next likelihood must contain. The necessary background images and processing metadata are missing for the complete dataset, so no Poisson likelihood, chi-square significance or new 95% collapse limit was generated here.

A useful next acquisition or released-data analysis would need:

1. Interleaved/repeated photon settings with setting and time labels, so measurement basis is not inseparable from source drift.
2. Both detector ports, gain/port-swap calibration and complete background-window observations with exposures.
3. The electron phase map, image-processing weights and matched reference observations for each acquisition.
4. A common definition of the accepted source ensemble, including emission, loss and source-mode-dependent acceptance.
5. A trace-nonincreasing CP source/collection model fitted to absolute rates as well as conditional distributions; its normalized conditional state alone is generally a nonlinear preparation-dependent map.
6. A held-out consistency check before converting a fitted state or process into a new model exclusion.

Drift and correlated preparation/measurement errors in tomography are established concerns [7,8]. A more flexible nuisance fit is not automatically a correct physical explanation, and a confidence interval conditional on the wrong model would not solve this problem.

## 8. What this advances, and what remains speculation

| Status | Result |
|---|---|
| Established mathematics/physics | Born probabilities, CP dephasing, positive-block contraction, environment assistance, asymmetry/coherence weights and tomography drift are prior work. |
| Derived and numerically checked here | Gain-independent central-curve inconsistency; explicit conventional CP fits; the filtering/independence scope proof; application of the block-mixture SDP to the public matrix; limits of the available count/calibration artifacts. No novelty claim. |
| Still a hypothesis | An objective projection process associated with photon production or noise; its sector choice, rate, source-mode dependence and coupling to apparatus records. |
| Not established | A new experimental collapse signal, a robust 4.23% or 31.26% exclusion, a universal heating law for all selectors, or a physical explanation of why one outcome occurs. |

This refines the connection to the earlier gravity/GRW work. Heating constrains specified localization generators. Photon coherence constrains specified dephasing/event models under calibrated preparation and readout. Neither type of bound turns an unread channel into a demonstrated unique-event mechanism. The calculations remove false shortcuts and define sharper tests, but the physical selector is still missing.

## 9. Verification and reproduction

Run the new pass with:

~~~bash
python -m pip install -r requirements-calibration.txt
bash run_all.sh --calibration-only
~~~

This executes five scripts and saves their stdout. The whole project suite remains available through `bash run_all.sh`; unchanged archival calculations were not repeated for this pass.

| Check | Evidence |
|---|---|
| Source transcription | Exact waveplate projectors; completeness/idempotence error below $2.3\times10^{-16}$; duplicate arrays identified. |
| Harmonic consistency | Independent processed-data fit agrees with supplied fit coefficients within $3.994\times10^{-8}$. |
| Physical fit | Positive common prestates, correct source phase signs, explicit Kraus/Born verification and independent SCS refit for $c=0,0.2$. |
| Source filtering | 2,000 sharp same-population cases; 3,000 arbitrary side-information filters; 2,340 general feasible saturation cases; 1,000 correlated-state CP commutation checks. Fixed seed retained. |
| General event mixture | Explicit primal component and dual witness, two SDP solvers, eigenvalue/trace checks and analytic trace-norm upper bound. |
| Review scope | Independent AI derivation/source/code passes. No external peer review. [Review record](reviews/calibration-review.md). |

Results are in [calibration consistency](results/calibration_consistency_results.json), [physical fits](results/calibration_physical_fit_results.json), [independent verification](results/independent/calibration_fit_results.json), [filter checks](results/source_filtering_results.json), and [event-mixture optimization](results/block_event_weight_results.json). Exact source provenance and optional extraction scripts are in [data](data/README.md).

## References

1. J.-W. Henke, H. Jeng, M. Sivis and C. Ropers, *Observation of quantum entanglement between free electrons and photons*, Nature Physics (9 December 2026), [DOI 10.1038/s41567-026-03508-9](https://doi.org/10.1038/s41567-026-03508-9). [Public supplement](https://static-content.springer.com/esm/art%3A10.1038%2Fs41567-026-03508-9/MediaObjects/41567_2026_3508_MOESM1_ESM.pdf).
2. The same authors, *Dataset for “Observation of quantum entanglement between free electrons and photons”*, version 1.0, [Zenodo DOI 10.5281/zenodo.22145272](https://doi.org/10.5281/zenodo.22145272), CC BY 4.0. Array conversion and analyses are ours; measurements are theirs.
3. M. S. Moslehian, M. Kian and Q. Xu, *Positivity of 2×2 block matrices of operators*, Banach J. Math. Anal. 13, 726–743 (2019), [DOI 10.1215/17358787-2019-0019](https://doi.org/10.1215/17358787-2019-0019), [arXiv:1904.08680](https://arxiv.org/abs/1904.08680).
4. L. P. Hughston, R. Jozsa and W. K. Wootters, *A complete classification of quantum ensembles having a given density matrix*, Phys. Lett. A 183, 14–18 (1993), [DOI 10.1016/0375-9601(93)90880-9](https://doi.org/10.1016/0375-9601(93)90880-9). Bibliographic attribution; the needed finite-dimensional filter construction is explicitly proved in our accompanying note.
5. E. Chitambar et al., *Assisted Distillation of Quantum Coherence*, Phys. Rev. Lett. 116, 070402 (2016), [DOI 10.1103/PhysRevLett.116.070402](https://doi.org/10.1103/PhysRevLett.116.070402), [arXiv:1507.08171](https://arxiv.org/abs/1507.08171).
6. K. Bu, N. Anand and U. Singh, *Asymmetry and coherence weight of quantum states*, Phys. Rev. A 97, 032342 (2018), [DOI 10.1103/PhysRevA.97.032342](https://doi.org/10.1103/PhysRevA.97.032342), [arXiv:1703.01266](https://arxiv.org/abs/1703.01266).
7. S. J. van Enk and R. Blume-Kohout, *When quantum tomography goes wrong: drift of quantum sources and other errors*, New J. Phys. 15, 025024 (2013), [DOI 10.1088/1367-2630/15/2/025024](https://doi.org/10.1088/1367-2630/15/2/025024), [arXiv:1302.0932](https://arxiv.org/abs/1302.0932).
8. T. Proctor et al., *Detecting and tracking drift in quantum information processors*, Nat. Commun. 11, 5396 (2020), [DOI 10.1038/s41467-020-19074-4](https://doi.org/10.1038/s41467-020-19074-4), [arXiv:1907.13608](https://arxiv.org/abs/1907.13608).
