# Photon emission, material recoil and an actual-data selector audit

Date: 11 December 2026. Attribution: Calvin Corbett directed the research and supplied the photon/noise motivation. The equations, code and literature analysis in this pass were produced and independently checked by AI agents. This is not external peer review.

**Result. No physical outcome-selection mechanism was derived.** A conserving emission counterexample survives the checks: two emission alternatives can have identical material recoil and remain coherent. The useful experimental advance is a sharp, basis-specific compatibility test for additional path projection, applied to the actual electron–photon tomography dataset. The central-state result is 4.23%; the transformed posterior has an upper tail around 10%, but sampling and experimental-model issues prevent a reliable exclusion claim. A literal 0.73 coherence inversion of the whole supplied state is nonpositive. Ordinary conditional sampling can explain such a mismatch, so this is not evidence of new physics.

This pass replaces the earlier access limitation: published source files were downloaded and inspected. We analyzed the authors' reconstructed state and state-posterior chains, not original time-tagged detection events.

**Subsequent calibration audit, 11 December:** [Calibration, drift and selection limits](calibration-drift-and-selection-limits.md) now verifies that the central fringe curves are inconsistent with a simple shared marginal even after arbitrary positive constant port-gain correction. Ordinary CP drift countermodels fit those harmonic summaries. The 4.23% number below remains a conditional point-matrix result. The raw 0.73 visibility must also be distinguished from normalized coherence and from independent dephasing of the full correlated source. Partial raw Z coincidence images exist, but complete background and calibration information remains unavailable. This update preserves the earlier calculations and narrows their experimental interpretation.

## 1. Work developed and checked here

These are applications and project-specific counterexamples. No mathematical or physical priority is claimed. Published ingredients are identified in section 2.

### 1.1 Repairing the physical-band failure

The previous [collective recoil candidate](collective-recoil-selector.md) assumed independent opposite transverse kicks with unbounded support. At fixed photon frequency this leaves the propagating optical band. A band projection changes that instrument and removes its compact-position support. The exact spatial-hit claims cannot simply be transferred to a band-limited photon.

The next calculation therefore starts from asymptotic scattering channels, with a relativistic electron, a propagating photon and an explicit material recoil. It is a conserving kinematic benchmark. It does not calculate a silicon or fibre-tip coupling function, dielectric Green tensor, rate, angular distribution or complete QED interaction.

Express momentum times the speed of light in eV. Let m=m_e c_light^2, M=M_target c_light^2 and incident electron kinetic energy T0. With photon energy epsilon, angle theta, and internal material excitation Omega, take the two mirror alternatives

$$
\mathbf p_{\gamma,\pm}c_{\rm light}
 =(\pm\epsilon\sin\theta,0,\epsilon\cos\theta),
\qquad
\mathbf p_{e,\pm}c_{\rm light}
 =(\mp\epsilon\sin\theta,0,p_z).
$$

Both have the same material recoil

$$
\mathbf Qc_{\rm light}=(0,0,Q),\quad
p_0=\sqrt{T_0(T_0+2m)},\quad
Q=p_0-p_z-\epsilon\cos\theta.
$$

In the stated nonrelativistic target-COM approximation,

$$
r=\frac{Q^2}{2M},\qquad
T_e=T_0-\epsilon-\Omega-r,\qquad
p_z=\sqrt{T_e(T_e+2m)-\epsilon^2\sin^2\theta}.
\tag{1}
$$

For numerical stability, write delta=epsilon+Omega+r and rationalize the difference of the two large electron momenta:

$$
Q(\delta)=
\frac{\delta[2(T_0+m)-\delta]+\epsilon^2\sin^2\theta}{p_0+p_z}
-\epsilon\cos\theta .
$$

Solve for R=r/r0 with r0=epsilon^2/(2M):

$$
R=\left[\frac{Q(\epsilon+\Omega+r_0R)}{\epsilon}\right]^2.
\tag{2}
$$

An absolute-tolerance root finder applied directly to r would be unreliable when recoil energies are much smaller than its tolerance. The independent implementation instead solved the unreduced momentum equation with 80-digit arithmetic. A relativistic target recoil would replace Q^2/(2M) by Q^2/(sqrt(M^2+Q^2)+M); its correction is negligible for the illustrative mass, but the approximation is explicit.

The main grid covers 1,953 combinations: T0=200 keV, M_target=10^-20 kg, photon energies 1.55–3.10 eV, angles 10–70 degrees and Omega=0, 0.02, 0.08 eV. All photons satisfy their physical light-line bound. The material mass and sidebands are examples, not fitted specimen parameters.

| Numerical control | Result |
|---|---:|
| Largest double-precision energy balance residual | 5.82e-11 eV |
| Largest momentum balance residual | 1.16e-10 eV/c_light |
| Material recoil momentum range | 0.7027578163–3.5132272475 eV/c_light |
| Material recoil energy range | 4.4020e-17–1.10015e-15 eV |
| Independent 80-digit comparison, 36 cases: relative momentum error | 6.66e-16 |
| Independent 80-digit comparison: relative recoil-energy error | 1.78e-15 |

The absolute energy residual is limited by adding quantities near 200 keV in double precision; it is not evidence that the much smaller recoil energy was resolved by that subtraction. Equation (2) and the independent high-precision comparison supply that check.

The sign alternatives have equal electron energy, photon energy, material energy and total momentum. A symmetric amplitude can therefore give

$$
|\Psi\rangle=
\frac{|e_+\rangle|\gamma_+\rangle+
e^{i\phi}|e_-\rangle|\gamma_-\rangle}{\sqrt2}
\otimes|R\rangle.
\tag{3}
$$

Here the subscripts label the paired emission alternatives; within each pair the actual electron and photon transverse momenta have opposite signs as specified above. The material has no sign record because its state is identical in both terms. Finite frequency and angular bands do not alter this counterexample if both sign amplitudes and their relative phase match within every unresolved sector. Sector-dependent phases or material excitations can reduce coherence in the ordinary way.

This disproves a universal inference from "a photon was emitted and something recoiled" to "the recoil selected one alternative." It neither proves that every real sample has identical records nor predicts the emission amplitudes.

### 1.2 What the material record does, and what it cannot identify

For orthogonal outgoing electron–photon modes alpha, write a conventional pure-state scattering output

$$
|\Psi\rangle=\sum_\alpha a_\alpha|\alpha\rangle|R_\alpha\rangle.
$$

After tracing the material,

$$
\rho_{\alpha\beta}=a_\alpha a_\beta^*G_{\alpha\beta},
\qquad
G_{\alpha\beta}=\langle R_\beta|R_\alpha\rangle .
\tag{4}
$$

G is a positive Gram matrix with unit diagonal. Intensities determine diagonal probabilities, not the off-diagonal material overlaps or spectral phases. Mixed initial material states can be purified, giving the same representation on a larger environment.

If a proposed additional complete mode projection occurs with probability c, its unread effect replaces

$$
G\longmapsto G'=(1-c)G+cI.
\tag{5}
$$

This remains a valid Gram matrix. Ordinary environment states

$$
|R'_\alpha\rangle
=\sqrt{1-c}|R_\alpha\rangle|0\rangle
 +\sqrt c|\alpha\rangle|1\rangle
$$

reproduce it exactly. Thus even complete electron–photon tomography cannot identify an objective event from this reduced channel alone. It can constrain a specified extra channel once its placement and model are fixed. It cannot establish that the particular stochastic interpretation happened in nature.

Equation (4) is not combined here with a Gaussian COM kick as if both were one exact microscopic model. A target with finite momentum uncertainty also produces Doppler-dependent energy conservation and amplitudes. That requires integration over the initial target wavepacket. Using degenerate internal record labels is an abstract conserving dilation, not a prediction that a particular specimen supplies such labels.

### 1.3 Conservation does not give a universal heating floor

After the particles separate, projection onto the sign alternatives in (3) can commute with asymptotic energy and total momentum. It destroys coherence without changing those distributions. This is a counterexample to a universal claim that every possible selector must heat.

It does not contradict the [GRW position-localization heat bound](../2026-12-outcome-selection/spontaneous-localization-heat-bound.md) or the density-based gravitational extension in [the earlier audit](earlier-rounds.md). Those bounds concern specified position-localizing generators. A momentum-mode projection is a different observable, generally spatially nonlocal, and still lacks a derived rate, basis and physical event law.

Conservation after emission must also be separated from conservation during emission. For an autonomous illustrative coupling

$$
H_I=\hbar g(|S\rangle\langle0|+|0\rangle\langle S|),
\qquad |S\rangle=(|+\rangle+|-\rangle)/\sqrt2,
$$

and event jumps sqrt(lambda) P_plus and sqrt(lambda) P_minus,

$$
\mathcal D^\dagger(H_I)=-\frac{\lambda}{2}H_I.
\tag{6}
$$

The channel conserves the degenerate free Hamiltonian but generally fails to conserve the interacting Hamiltonian. In its interaction ground state, initial energy injection is lambda*hbar*g/2. Including a separate no-emission projector at the same rate changes the factor in (6) from one-half to one.

The density-matrix calculation also shows inhibition of the emission itself. At t=pi/(2g), emitted probability changes from 1 at lambda=0 to 0.39569, 0.05929 and 0.006246 at lambda/g=10,100,1000. A stronger imposed measurement cannot be treated as selecting an otherwise unchanged emission. This is a Zeno control of the candidate, not an experimental prediction.

### 1.4 No-emission trials impose a complete-positivity condition

For a ready state |0> and two emitted alternatives, a legitimate event-only instrument is

$$
K_0=P_0+\sqrt{1-c}(P_++P_-),\qquad
K_\pm=\sqrt c P_\pm .
\tag{7}
$$

If emission has probability q, an exclusive event has probability cq. The coherence between the two emitted branches is multiplied by 1-c; coherence between ready and emitted sectors is multiplied by sqrt(1-c).

It is invalid to keep every ready/emitted coherence unchanged while reducing only the emitted-branch coherence. The corresponding real symmetric Schur matrix

$$
C=\begin{pmatrix}1&a&a\\a&1&b\\a&b&1\end{pmatrix}
$$

is positive precisely when -1<=b<=1 and 2a^2<=1+b. Setting a=1 forces b=1.

For an ideal inverse of the entire scattering unitary, including the material, the return probability under (7) is

$$
P_{\rm ret}=(1-q+q\sqrt{1-c})^2+
cq^2[p^2+(1-p)^2],
\tag{8}
$$

where p and 1-p are the conditional emitted-branch weights. This was checked against explicit Kraus evolution and matrix exponentials. It is a diagnostic benchmark, not a claim that a laboratory can reverse every material degree of freedom. An uncontrolled ordinary environment can cause the same reduction.

### 1.5 A sharp compatibility test that can use the actual tomography

The Henke experiment encodes the electron's left/right path and photon polarization, rather than the momentum-sign doublet of (3). The next test applies to its actual path basis. It is not a fit of the mirror model to that apparatus.

Suppose an unknown two-qubit state sigma experiences independent, complete electron-path projection with probability c, after entanglement generation:

$$
\rho=(1-c)\sigma+c\Delta_e(\sigma),\qquad
\Delta_e(\sigma)=P_L\sigma P_L+P_R\sigma P_R.
\tag{9}
$$

This specifies the observable, timing, probability and independence of the proposed extra event. It does not assume that its unread dephasing is objective collapse.

Write the reconstructed state in the electron-path-first basis:

$$
\rho=\begin{pmatrix}A&X\\X^\dagger&B\end{pmatrix}.
$$

For c<1 the only possible input is

$$
\sigma_c=\begin{pmatrix}
A&X/(1-c)\\X^\dagger/(1-c)&B
\end{pmatrix}.
$$

The established block-positivity/contraction theorem gives the exact condition

$$
\boxed{
c\le c_{\max}(\rho)
=1-\|A^{-1/2}XB^{-1/2}\|_{\rm op}.
}
\tag{10}
$$

For singular A or B, inverses must be restricted to their supports and the cross-block support conditions enforced. The supplied matrices have positive definite diagonal blocks. The bound is sharp: at equality the inverse candidate is positive with a zero eigenvalue. Any smaller c is feasible. If X=0, complete projection c=1 is feasible.

This is an application of [Moslehian, Kian and Xu's block-positivity theorem](https://arxiv.org/abs/1904.08680), not a newly discovered theorem. The scalar normalized-coherence version also appears in the coherence literature. Equation (10) is invariant under the paper's photon-only basis rotation. Rotating the electron basis to change the bound would change the physical hypothesis.

For fixed but unequal scalar event probabilities on the two paths, let u and v be their no-event probabilities. Their coherence factor is sqrt(uv), so uv>=s^2, with s=1-cmax. If the left-path population is p, the maximum total exclusive-event fraction is

$$
C_{\max}=
\begin{cases}
1-2s\sqrt{p(1-p)},&
s\le\sqrt{p_{\min}/p_{\max}},\\
p_{\max}(1-s^2),&\text{otherwise}.
\end{cases}
\tag{11}
$$

This follows by minimizing p*u+(1-p)*v with uv>=s^2 and 0<=u,v<=1. It covers unequal fixed scalar hit rates, not arbitrary photon-dependent, history-dependent or hidden-ensemble selection.

### 1.6 Actual source-data result

The [Henke et al. dataset](https://doi.org/10.5281/zenodo.22145272) supplies the mean matrix and six one-million-step state-posterior chains. The original MATLAB key is 'rho'. The numerical mean matrix is preserved as [henke_mean_state.json](data/henke_mean_state.json), with attribution and the source SHA256.

We independently checked the electron-first ordering against the supplied projection code. A photon-only rotation maps the primary chain's mean to the displayed mean matrix, with maximum Pauli-component residual 4.69e-8. No electron basis change was used.

| Computed from the supplied mean state | Value |
|---|---:|
| Bell-state fidelity | 0.5432034934 |
| Minimum partial-transpose eigenvalue | -0.0579900570 |
| Concurrence | 0.1417068309 |
| Minimum state eigenvalue | 0.0040965619 |
| Normalized cross-block norm s | 0.9576943747 |
| Uniform cmax at the mean state | **0.0423056253** |
| Unequal scalar path-rate Cmax | **0.0467821787** |

The first three checks agree with the experimental paper's reported reconstruction at the appropriate precision. The last three are this pass's calculations for the stated candidate channel. In particular, **4.23% is not a measured event frequency, and it is not a confidence limit.** Zero extra selection remains compatible.

The source chain file contains six correlated Markov chains. We discarded the first 100,000 steps of each, then evaluated (10) on all 5,400,000 retained matrices using Cholesky whitening. An independent implementation used symmetric eigensystem whitening on a thinned sample; all three mean-state implementations agree.

| Chain, zero based | Mean of cmax(state) | 95th percentile | 97.5th percentile |
|---|---:|---:|---:|
| 0, used for the main source plots | 0.032025 | 0.099618 | 0.114221 |
| 1 | 0.025018 | 0.086088 | 0.103477 |
| 2 | 0.031826 | 0.098896 | 0.113149 |
| 3 | 0.030424 | 0.103258 | 0.120306 |
| 4 | 0.037999 | 0.106138 | 0.121044 |
| 5 | 0.040852 | 0.109153 | 0.124998 |

These are quantiles of a compatibility-bound functional under the authors' state model. They are neither a posterior for the physical event probability c nor a new frequentist exclusion.

The classical split R-hat for this new functional is 1.04754. In ten successive primary-chain blocks its 95th percentile ranges from 0.02336 to 0.12784. Convergence of the original entanglement observable does not ensure convergence of a different, boundary-sensitive functional. The six chains are not 5.4 million independent experiments. Given the visible variation and the source paper's stated late-setting fringe drift, a precise "c<9.96% at 95%" claim is not justified. Modern rank and tail diagnostics and a joint measurement-systematics model would be needed before treating an upper tail as a reliable inference.

The bound is sensitive to state changes: adding 1% of I/4 to the mean state changes cmax to 0.06550; adding 5% changes it to 0.14553. These changes have trace distances about 0.00411 and 0.02055. They are sensitivity controls, not estimates of actual experimental errors.

![Data compatibility, sensitivity and calibration checks](results/dephasing_data_audit.png)

### 1.7 The 0.73 calibration check, and an ordinary counterexample

The paper reports elastic interference contrast 0.73 and uses a coherence correction for a counterfactual Bell expectation. Its supplemental script divides the cross-path contribution by 0.73. If interpreted as a homogeneous dephasing inverse for the entire supplied mean state, the resulting eigenvalues are

$$
(-0.03846886,\ 0.08259973,\ 0.20931946,\ 0.74654968).
\tag{12}
$$

The matrix is not positive. This is not explained by discarding imaginary matrix elements, changing the photon basis, or numerical inversion conditioning. Those controls were checked. It shows that this literal whole-state interpretation of the scalar correction is inconsistent with the supplied central state.

It does not refute the original entanglement observation. A corrected scalar expectation is not automatically a valid reconstructed full state. Nor does the check show anomalous decoherence: the source contrast and accepted-pair state can describe different conditioned ensembles, and the paper already notes temporal changes in one fringe setting.

An explicit conventional example makes the point. Let an unobserved source-mode label distinguish path phases zero and pi, with weights 0.865 and 0.135. The unconditioned balanced-electron contrast is 0.73. If accepted photons from the minus-mode class have efficiency t relative to the plus class, the conditioned contrast is

$$
r_{\rm accepted}=\frac{0.865-0.135t}{0.865+0.135t}.
$$

Choosing t=0.1384635828 gives r_accepted=0.9576943747. Both efficiencies can be reduced by any common scale. This is normal conditional quantum preparation, not an independent homogeneous dephasing channel on an uncorrelated reduced electron. It is a counterexample to interpreting the mismatch as new physics; it is not a fit to the apparatus.

The appropriate next calibration would match the reference beam's energy, spatial mode and acquisition time to the accepted emission sample. A global elastic fringe contrast alone does not supply that calibration.

### 1.8 Selection bias and the second experimental dataset

Equations (9)–(11) concern the state represented by the accepted tomography. They extend unchanged through an acceptance map only when the map commutes with the proposed dephasing and its success probability is unchanged. Photon-local filtering or path-block-diagonal electron filtering can satisfy this, but the complete acquisition chain must be established.

For a more general separable-event mixture, an accepted fraction bound B cannot be transferred globally without acceptance information. If A_acc is the acceptance probability for a declared emitted-pair ensemble and acceptance preserves separability, the worst-case global bound is

$$
c_{\rm global}\le1-A_{\rm acc}(1-B).
$$

No denominator for all incident electrons is substituted for the emitted-pair denominator.

The [Preimesberger et al. source workbooks](https://doi.org/10.1038/s41567-026-03506-x) were also downloaded and inspected. They contain aggregated images and spectra, not complete time-tagged events. The published position and momentum coincidence images have 3,232 and 5,145 negative pixels after subtraction; their sums are 104,625 and 104,439. Treating these processed arrays as raw independent Poisson counts would be incorrect. We did not make such a fit or infer an unconditional event rate from them.

Their reported variance-product upper estimate 0.321+/-0.027 remains a valid published constraint under that analysis. It does not directly bound the old candidate's unmeasured relative-momentum disturbance. No new exclusion of that candidate's rate was obtained.

### 1.9 Reproducibility and review scope

Main calculations:

- [emission_shell_audit.py](scripts/emission_shell_audit.py): exact model bookkeeping, finite-band mirror control, material Gram dilation, complete positivity, Kraus echo and interaction/Zeno control.
- [emission_dephasing_data_audit.py](scripts/emission_dephasing_data_audit.py): positive-block compatibility, asymmetric rate formula, actual mean matrix, full source posterior, calibration failure and conditioning counterexample.
- [results](results/): raw stdout, JSON results, plot and the source-posterior diagnostic trace subsample.
- [Data provenance and reproduction](data/README.md): source versions, hashes, license and optional full-chain run.
- [Independent review record](reviews/emission-review.md): independent implementations, source basis check and limitations.

The main shell checks used 300 randomized cases over three seeds, alongside the 1,953-point grid. The main block test used 600 random states over three seeds. Independent checks covered 5,000 CP cases, 2,000 echoes, 1,000 sharp block boundaries, 1,000 asymmetric optimizations and 10,000 product-Kraus parity controls. These checks test code and mathematical claims; they do not establish a physical collapse law.

The 13 archived scripts and the two main new scripts were executed successfully with their raw output retained. Some archive scripts primarily print diagnostic values rather than supplying comprehensive assertions. This rerun is a reproducibility check, not independent validation of every earlier analytic or literature claim.

## 2. Stuff people already did

The literature search preceded new calculations. The purpose of the numerical work was to repair and falsify this project's previous idealized candidate and analyze a new candidate parameter against data, not claim a rediscovery of standard emission.

| Established ingredient | Primary source | Boundary for this project |
|---|---|---|
| Correlated single-photon electron recoil and physical optical support | Preimesberger et al., PRL 134, 096901 (2025), [DOI](https://doi.org/10.1103/PhysRevLett.134.096901) | Already measured; not a new selector law |
| Coherent CL pair state, spectral filtering and unresolved material-record limitation | Yuge et al., [arXiv:2605.23335v2](https://arxiv.org/html/2605.23335v2) (2026 preprint) | Intensity alone leaves a phase unknown; the material is not a full quantized recoil model |
| Electron–photon quantum-eraser proposal | Henke, Jeng and Ropers, PRA 111, 012610 (2025), [DOI](https://doi.org/10.1103/PhysRevA.111.012610) | A generic eraser proposal is prior work |
| Measured path/polarization tomography | Henke et al., Nature Physics, 9 Dec 2026, [DOI](https://doi.org/10.1038/s41567-026-03508-9) and [dataset](https://doi.org/10.5281/zenodo.22145272) | Actual reconstructed-state evidence; extra-dephasing analysis is conditional |
| Measured transverse electron–photon entanglement | Preimesberger et al., Nature Physics, 9 Dec 2026, [DOI](https://doi.org/10.1038/s41567-026-03506-x) | Coincidence-selected and model-calibrated; images are processed |
| Positive-block contraction criterion | Moslehian, Kian and Xu, Theorem 5.11, Banach J. Math. Anal. 13, 726 (2019), [DOI](https://doi.org/10.1215/17358787-2019-0019), [preprint](https://arxiv.org/abs/1904.08680) | Source of the sharp criterion used in (10) |
| Normalized scalar coherence and distillation | Lami et al., PRL 122, 150402 (2019), [DOI](https://doi.org/10.1103/PhysRevLett.122.150402), [preprint](https://arxiv.org/abs/1809.06880) | Related established coherence quantity; no novelty claim |
| Limits of traditional MCMC diagnostics | Vehtari et al., Bayesian Analysis (2021), [DOI](https://doi.org/10.1214/20-BA1221), [preprint](https://arxiv.org/abs/1903.08008) | A simple R-hat and a large sample count do not certify a tail estimate |

## 3. Just ideas and remaining physical questions

Calvin's photon/noise motivation remains an open direction. The surviving question is narrower: can a local, physically specified electron–radiation–material dynamics produce an objective branch event, with a consistent no-emission sector and full energy accounting, and yield a measurable consequence distinct from an ordinary environment record?

This pass supplies no affirmative event law. It establishes a conserving null model, demonstrates why recoil need not record the alternative, specifies which simple projection model actual data could constrain, and identifies a calibration consistency test. A real advancement of the selection mechanism would require the event sectors and dynamics themselves, not a new name for the same reduced dephasing channel.

The next defensible experimental analysis is a joint, time- and mode-dependent fit of emitted and reference data with positive state/channel constraints, using calibrated acceptance and the original acquisition counts. The supplied posterior chains are useful evidence but do not contain all those experimental controls. No contact with the authors was made in this pass.
