# Source filtering, retained side information, and what the dephasing bound actually survives

Date: 2026-12-11. Independent theory review for the electron–photon audit. **These are standard quantum-information constructions and derived applications, not a new physical selector or a new experimental confidence interval.**

## Result in one paragraph

The scalar elastic reference visibility0.73 does not universally cap the joint electron–photon block-coherence norm. Conventional source-mode filtering can increase a conditional electron coherence; retained source-mode labels can make the joint block norm1 even at acceptance probability1. However, an additional **uniform, independent** electron-path dephasing channel commutes with every path-preserving CP filter, including loss and photon generation on arbitrarily correlated source modes. Its bound c≤1−k survives such filtering even if the dephasing happens before the filter. If event rates correlate with source modes or acceptance, a different, weaker state-mixture bound is required. If settings drift so that no common state exists, the single-tomography-matrix result cannot be used without a drift model; individual trusted conditional fringe visibilities still give a weaker bound.

## 1. Literature context

Environment-assisted coherence recovery and steering are established topics. Relevant primary references checked:

1. L.P. Hughston, R. Jozsa, W.K. Wootters, “A complete classification of quantum ensembles having a given density matrix,” Physics Letters A183,14–18(1993), https://doi.org/10.1016/0375-9601(93)90880-9. This supplies the ensemble/purification principle used below: an environment measurement on a purification can realize decompositions of the reduced state. Publisher full text was not accessible; the explicit finite-dimensional construction below proves what is needed here.
2. E. Chitambar et al., “Assisted Distillation of Quantum Coherence,” PRL116,070402(2016), https://doi.org/10.1103/PhysRevLett.116.070402 ; https://arxiv.org/abs/1507.08171. This places environment-assisted recovery in an established resource framework.
3. B. Regula, L. Lami, A. Streltsov, “Nonasymptotic assisted distillation of quantum coherence,” PRA98,052329(2018), https://doi.org/10.1103/PhysRevA.98.052329 ; https://arxiv.org/abs/1807.04705. This explicitly addresses a finite number of copies and one-shot assistance.
4. K. Bu, N. Anand, U. Singh, “Asymmetry and coherence weight of quantum states,” PRA97,032342(2018), https://doi.org/10.1103/PhysRevA.97.032342 ; https://arxiv.org/abs/1703.01266. The block-incoherent component optimization in Section6 is the corresponding weight construction for path dephasing.

The equations below are direct positivity and CP-map derivations, with proofs and numerical checks. No claim is made that the exact formulas are historically new.

## 2. Exact side-information filtering bound for the reduced electron

Let the initial reduced electron path state be

$$
\rho_0=\begin{pmatrix}p&r\sqrt{p(1-p)}\\r^*\sqrt{p(1-p)}&1-p\end{pmatrix},
\qquad 0<p<1,\quad |r|\le1.
$$

Here r is normalized path coherence, not automatically the raw fringe visibility. A balanced, ideal phase measurement gives visibility|r|; with unequal populations it gives2√p(1−p)|r|. In the experimental source audit,0.73 is a raw elastic visibility, while the Supplementary Information estimates normalized coherence near0.75. For the illustrative ideal populationsp=.64 and1−p=.36, convertingV=.73 givesr=.73/(2√(.64×.36))=.7604166667. Thus **every r=.73 example below is a mathematical illustration, not an identification of the actual normalized input coherence**. Replacingr with a correctly calibrated value is required for any experimental application.

A successful filter acting **only on side information/environment**, without an outcome-dependent operation on the electron, yields an unnormalized electron stateσ satisfying

$$
0\le\sigma\le\rho_0,\qquad \operatorname{Tr}\sigma=a.
$$

Necessity follows because success and failure states are positive and sum toρ0. Conversely, a full purification ofρ0 can realize everyσ in that operator interval: writing the purification in the eigenbasis ofρ0, choose the effectF with transposeF^T=ρ0^(-1/2)σρ0^(-1/2), which obeys0≤F≤I. This proves exact attainability in the maximal side-information model without invoking a microscopic light-emission mechanism.

### Population-preserving conditioning

Suppose the accepted ensemble retains path populationsp and1−p. Writeσ=aρ(p,r_acc). Positivity of the rejected state gives

$$
|r-a r_{\rm acc}|\le1-a.
$$

The sharp maximum is therefore

$$
\boxed{|r_{\rm acc}|\le
\min\left\{1,\frac{1+|r|-a}{a}\right\}.}
$$

For r≥0 it is saturated by a **classical phase-tag ensemble**, not only a quantum purification. Define|ψ±〉=√p|L〉±√(1−p)|R〉 with probabilitiesw±=(1±r)/2 and perfectly readable tags±. Accept the+tag first. Ifa≤w+, accept only a fraction of+events and obtainr_acc=1. Ifa>w+, accept all+events and a−w+ of the−events, givingr_acc=(1+r−a)/a. The tags are then discarded.

For the purely illustrative normalized coherence r=.73:

| Acceptancea | Maximum conditional reduced-electron coherence |
|---:|---:|
|.001|1|
|.5|1|
|.865|1|
|.8836925837|.9576943747|
|.9|.9222222222|
|.95|.8210526316|
|1|.73|

Thus a conditional reduced coherence as large as the previously computed block normk=.9576943747 is possible whenevera≤.8836925837 in this special scalar model. This is **not** a measured source acceptance or a fit. A very small, uncalibrated coincidence acceptance supplies no useful restriction fromr=.73 alone.

### Changed accepted path populations

If accepted populations areq and1−q instead, define

$$
u=a\sqrt{q(1-q)},\quad
v=\sqrt{(p-aq)[1-p-a(1-q)]},\quad
t=|r|\sqrt{p(1-p)}.
$$

The requested populations are feasible only ifp−aq≥0,1−p−a(1−q)≥0, andt≤u+v. When feasible,

$$
\boxed{|r_{\rm acc}|_{\max}=\min\{1,(t+v)/u\}.}
$$

This is the largest off-diagonal magnitude compatible with positivity of bothσ andρ0−σ. It is sharp; align the accepted coherence withr and take the stated maximum. Casesq=0 or1 have no defined normalized two-path coherence and require separate treatment.

## 3. An efficiency-ratio calibration can close part of the loophole

Suppose the side-information acceptance effect obeys

$$
\eta_{\min}I\le F\le\eta_{\max}I,
\qquad R=\eta_{\max}/\eta_{\min}<\infty.
$$

Thenη_minρ0≤σ≤η_maxρ0. Under the same-population condition and given acceptancea, positivity gives

$$
|r_{\rm acc}|\le\min\left\{
1,
1-\frac{\eta_{\min}(1-|r|)}a,
\frac{\eta_{\max}(1+|r|)}a-1
\right\}.
$$

Optimizinga yields the sharp ratio-only bound

$$
\boxed{
|r_{\rm acc}|\le
\frac{R(1+|r|)-(1-|r|)}{R(1+|r|)+(1-|r|)}.
}
$$

The same classical±phase tags attain it with efficienciesη+ =η_max andη−=η_min. Forr=.73, a target.9576943747 requiresR≥7.2221155912. RatiosR=1,2,5,10 allow at most.73,.8552278820,.9394618834,.9692657940 respectively.

This condition must bound efficiencies over the **relevant source modes/phase labels**, not merely overall detector efficiency. If some modes are completely rejected,η_min=0 and the ratio constraint is vacuous. No experimentalR has been inferred here.

## 4. Retained side information defeats any inference from reduced coherence alone

Sections2–3 describe the **reduced electron after the side information has been discarded**. They must not automatically be applied to the block norm of a joint electron–photon state when source-mode information is retained or transferred into the photon.

An explicit counterexample at acceptancea=1 is

$$
\rho_{ES}=w_+|+\rangle\langle+|\otimes|0\rangle\langle0|
+w_-|-\rangle\langle-|\otimes|1\rangle\langle1|,
\quad w_\pm=(1\pm r)/2.
$$

Its reduced electron has normalized coherence r. But in electron-path-first blocks,

$$
A=B=\tfrac12\operatorname{diag}(w_+,w_-),\quad
X=\tfrac12\operatorname{diag}(w_+,-w_-),
$$

so

$$
\|A^{-1/2}XB^{-1/2}\|=\|\operatorname{diag}(1,-1)\|=1.
$$

Forr=.73, the classical weights are.865 and.135. This joint state is separable but its joint block-coherence norm is1; that norm is not an entanglement measure. Simply transferring or retainingS as a photon degree of freedom requires no selective loss to obtain this mismatch. A pure entangled purification with marker overlapr supplies an analogous entangled example.

Therefore **r=.73 plus a calibrated acceptancea is insufficient to cap jointk** if arbitrary initially correlated source labels may enter the output. A reduced-electron CP-map description requires a fixed preparation/assignment without such uncontrolled correlations. The proposed path-preserving CP contraction on an uncorrelated reduced input is valid under that additional assumption.

## 5. What remains robust: uniform independent path dephasing

Let

$$
\mathcal D_c(\rho)=\sum_iP_i\rho P_i+(1-c)\sum_{i\ne j}P_i\rho P_j
$$

act on the electron path, tensored with identity on all source modes. Take an arbitrary path-preserving trace-nonincreasing CP map with Kraus operators

$$
K_\ell=P_L\otimes A_\ell+P_R\otimes B_\ell.
$$

It may include photon generation, filtering, absorption/loss, inaccessible modes, and arbitrary initial electron–source correlations. Each input block maps only to the corresponding output block. Therefore

$$
\mathcal F\mathcal D_c=\mathcal D_c\mathcal F,
\qquad
\operatorname{Tr}\mathcal F\mathcal D_c(\rho)
=\operatorname{Tr}\mathcal F(\rho).
$$

Normalization on acceptance preserves the identity. Consequently the accepted output remainsD_c of a physical accepted pre-state, and

$$
\boxed{c\le1-\|A^{-1/2}XB^{-1/2}\|}
$$

still applies. **Moving this independent dephasing before ordinary source filtering does not hide it.** For the supplied mean matrix its algebraic cap remains.0423056253 under the common-state/channel assumptions; statistical and calibration limitations remain as already documented.

This robust statement does not identify the physical origin of dephasing. Ordinary unread phase noise with the same channel is indistinguishable. It also does not justify using.73 as its factor: a reduced reference visibility arising from phase-tag mixing is not the same physical premise as an independentD_c on the full correlated state.

The commutation argument fails if path coherence is regenerated/mixed later, event probability depends on source mode, the filter accesses the noise/event record, or settings do not share the assumed state/channel.

## 6. Mode-dependent events: weaker exact state-mixture constraints

Counterexample: let a source flagG occur with probabilitya andB with1−a. Start with the same coherent path state in both flags. Postulate no projection inG and complete projection inB; accept onlyG. Then the source-global event probability is1−a, while the accepted path coherence is1. Takinga=.001 gives99.9% source events and a perfectly coherent accepted subensemble. This violates independence, not quantum positivity.

If all event branches are genuinely path diagonal at the relevant final stage and later operations preserve that property, the strongest **state-only accepted-event-mixture bound** is

$$
w_{\rm BI}(\rho)=
\max\{\operatorname{Tr}D:0\le D\le\rho,\;D=P_LDP_L+P_RDP_R\}.
$$

Any accepted fractionc_acc of such events is≤w_BI. This is the complement of a block coherence/asymmetry weight. Unlike the independentD_c model, it allows event and nonevent portions to have different conditional populations and states. It is a semidefinite program.

A simple necessary bound isw_BI≤1−2||X||_1, because a positive remainder with cross blockX has trace at least2||X||_1. For the supplied mean matrix,2||X||_1=.5306614937, givingw_BI≤.4693385063. The exact SDP tightens this to approximately.456648373 for this point matrix. This fixed-path mixture constraint is stronger than a completely arbitrary separable-admixture analysis, but weaker than the independent dephasing test.

### Independent primal/dual numerical verification of the mixture weight

The dual problem is

$$
\min_Y\operatorname{Tr}(\rho Y),\qquad
Y\ge0,\quad Y_{LL}\ge I,\quad Y_{RR}\ge I.
$$

It follows by introducingY≥0 forρ−D≥0 and maximizing the Lagrangian over positive diagonal blocksD_LL,D_RR. The supplied meanρ is positive definite, so strictly feasible primal and dual points exist and the two optimum values agree by Slater's condition.

`scripts/block_event_weight_audit.py` solved primal and dual independently with CVXPY1.9.4 using SCS and Clarabel. It then repaired small solver residuals: project each primalD block onto the positive cone and rescale using the maximum eigenvalue ofρ^(-1/2)Dρ^(-1/2); project dualY positive and rescale so both diagonal blocks exceedI. The explicit repaired witnesses are saved as real and imaginary arrays for direct checking.

For SCS, the numerical primal/dual bracket is

$$
\boxed{
.45664837263299357
\;\le\;w_{\rm BI}(\bar\rho)\;\le\;
.45664837398903646.
}
$$

Its width is1.36×10^-9. Repaired primalD andρ−D have minimum eigenvalues1.17×10^-10 and3.35×10^-11. The dualY has minimum eigenvalue1.38×10^-16; its two diagonal blocks minusI have minimum eigenvalues1.00×10^-10 and1.08×10^-9. These are floating-point numerical feasibility checks, not interval-arithmetic certificates.

Clarabel independently agrees, with repaired bracket[.45664836143378806,.4566483766121303], width1.52×10^-8. Clarabel reports `optimal_inaccurate` at the requested10^-11 tolerances; SCS reports `optimal`. The repaired witnesses and cross-solver agreement, rather than the raw status alone, support the quoted digits.

This explicitly decomposes the mean matrix into a path-diagonal positive component of trace≈.456648373 and a positive remainder of trace≈.543351627. It shows that allowing event- and mode-dependent conditional states expands the algebraically compatible projected mixture from the uniform-channel cap4.23% to45.66%. It does not show that either mixture describes actual physical histories. No posterior or drift-aware experimental confidence bound was computed for this SDP.

Ifa is a calibrated acceptance probability for the entire source ensemble, then

$$
c_{\rm global}\le1-a(1-w_{\rm BI}).
$$

The accepted nonevent probability must be at leasta(1−w_BI), and cannot exceed the source nonevent probability. If instead the averaged acceptance ratio of nonevent to event trials is calibrated to be≤R, Bayes' rule gives

$$
c_{\rm global}\le
\frac{R w_{\rm BI}}{1-w_{\rm BI}+R w_{\rm BI}}.
$$

The same formulas may use the stronger1−k only under an additional model guaranteeing a common accepted pre-state and an independent dephasing mixture. They cannot generally use1−k for arbitrary flagged event mixtures.

With tiny unknowna or unboundedR, source-global event claims remain weak. These mixture statements bound possible histories within the stated model; they do not establish that objective events took place.

## 7. What survives setting-to-setting drift

If tomography settings sample different physical statesρ_j, assembling them into oneρ and calculatingk(ρ) is not justified without a drift model. Even posterior sampling of that one-state reconstruction does not include this misspecification automatically.

For each individual setting with a stable state during its fringe acquisition, a trusted electron phase POVM, and path-preserving photon conditioning, uniform independentD_c still implies

$$
V_j\le1-c.
$$

This follows becauseV_j=2|x_j|/Trρ_j≤(1−c)2√(a_jb_j)/(a_j+b_j)≤1−c. Thusc≤1−V_j is a weaker per-setting bound that does not require common pre-states across photon-polarization settings. If branch populations are measured, the factor2√(a_jb_j)/(a_j+b_j) can sharpen it.

The article reports a maximum fitted conditional fringe visibility68.7%; using this central value alone gives the illustrative point boundc≤31.3%. It is not a confidence interval. The actual fringe fit uncertainty, accidental-background subtraction, phase-POVM calibration and possible drift within that acquisition must be included before presenting an experimental limit. Arbitrary uncalibrated setting-dependent readout changes can invalidate even this fallback.

The companion forward-model audit found that a conventionalc=0 CP model can reproduce all six retained harmonic central curves using **one common4×4 prestateσ, with commonA,B diagonal blocks unconstrained by the separate CL calibration, plus setting-specific scalar complex path-dephasing factorsη_j**. An equally exact retained-summary fit exists atc=.2, with a different common prestate. No independent diagonal photon state was introduced for each setting. With the separately measured cathodoluminescence diagonal states held fixed, thec=0 fit's reported harmonic RMS residual is approximately.0544. These are fits to the retained harmonic summaries under specified nuisance freedom. They do not establish that a20% physical event probability is allowed by the complete apparatus data, and do not replace a likelihood including the separate calibrations, count statistics, acceptance and drift. They demonstrate why a sharp bound from one stitched mean matrix is conditional on its reconstruction model.

### Independent check of the two retained-summary fits

`scripts/independent_calibration_fit.py` independently rebuilt the photon projectors from the inspected sourceSI_Figure6.m matricesU_Q†U_H†|port〉 and used the literal electron source projector

$$
E_\phi=\frac12\begin{pmatrix}1&e^{+i\phi}\\e^{-i\phi}&1\end{pmatrix}.
$$

For each setting, v_j=(1−c)η_j acts on the common prestate's cross block asX→v_jX. A physical Kraus representation isK0=√[(1+|v|)/2]U, K1=√[(1−|v|)/2]UZ, withU=diag(e^{i arg v},1)⊗I_photon andZ=σ_z⊗I_photon. Thus complete positivity follows whenever|v|≤1. The derived source harmonics for photon projectorP are

$$
b_0=\tfrac12\operatorname{Tr}[P(A+B)],\quad
b_{\cos}=\operatorname{Re}[v\operatorname{Tr}(PX)],\quad
b_{\sin}=\operatorname{Im}[v\operatorname{Tr}(PX)].
$$

These agree with the operators incalibration_physical_fit.py, including the sign of the sine term. The η moduli in the(X,Y,Z) setting order are1,.243868602,.967861539. Photon projectors matched the audited JSON exactly; Kraus completeness differed from identity by at most2.23×10^-16.

The stored rootc=0 andc=.2 prestates are positive, with minimum eigenvalues.03367593 and.00546283 respectively. All three setting output states are positive in each case. Direct Born evaluation reproduced the retained harmonic curves within9.1×10^-10 in the SI6 probability-normalization convention.

An independent SCS refit of only those same two model cases used the explicit Kraus channels and direct source phase projectors instead of root's Pauli coefficient operators. It again found matching prestates. After projecting numerical negative eigenvalues to zero, trace normalization, and an identity mixture of weight10^-12, the maximum harmonic-coefficient errors were2.38×10^-13 and2.32×10^-13. The repaired minimum prestate eigenvalues were2.50×10^-13 and.0002440292; all setting outputs remained positive. The tiny repair is disclosed in the saved output.

Normalization detail: root's retained harmonic targets divide by twice the fitted totalDC coefficient. The sourceSI6 plotting code instead uses twice the finite-sample mean, which differs slightly because the phase samples do not uniformly span a perfect period. Multiplying the model probabilities by factors.994478078,.998305877,1.003138030 for(X,Y,Z) converts them to the source normalization. The quoted source-curve verification includes those factors. This is a normalization translation, not a new data fit or additional model family.

Useful next data targets are a common time/setting-tagged event likelihood, interleaved reference fringes, source-mode-resolved acceptance, and a full forward model in which input correlations, optical collection and electron readout are estimated together.

## 8. Numerical verification

`scripts/source_filtering_audit.py` uses NumPy and no supplied experimental notebook. Seed20261212. It verified:

- 2,000 sharp population-preserving filter constructions; maximum error3.33×10^-16.
- 3,000 arbitrary quantum side-information effects against the general population-changing bound; no violation.
- 2,340 randomly chosen feasible saturation cases of that general bound; worst complement eigenvalue−6.94×10^-17, consistent with rounding.
- The acceptance1 phase-tag counterexample: reduced coherence.73, joint block norm1.0000000000000002.
- 1,000 arbitrary block-diagonal CP filters on correlated six-dimensional states: independent-dephasing commutation error≤2.09×10^-17 and no change in success probability.
- A mode-dependent event example with global event fraction.999, acceptance.001 and accepted coherence1.

Detailed outputs: `results/source_filtering_results.json` and `results/block_event_weight_results.json`. These checks support the derivations and counterexamples; they are not tests against unmodeled experimental systematics.
