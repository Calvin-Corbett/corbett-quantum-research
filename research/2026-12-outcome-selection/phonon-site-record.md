# How much of the detector outcome has reached the chip?

**Result.** Quasiparticles can carry a site-dependent record in the energy relaxation of a nearby circuit. Reprocessing published data gives a calibrated case where the two illumination sites are readily distinguished at the same laser power, and a control where changing the power largely removes that distinction from the same readout. A separate pulsed experiment shows ordinary poisoning building up after injection and being strongly reduced by copper on the substrate. I derive a sharp way to use the full distributions of such a lost record to bound a prior irreversible choice in a future coherent reversal experiment.

## What the spectator could read

Benevides et al. shone a localized infrared beam on an aluminum pad (A), its edge (B), or the nearby sapphire substrate (C). The illumination was continuous for the selected records. I refit ten archived decay curves for each reported entry using the magnitude of the readout quadratures and an exponential with free amplitude and asymptote. The points report relaxation of the same transmon under the different settings. The interpretation of how much light is deposited in film versus substrate depends on the optical geometry. Equal incident power can yield unequal deposited energy. [Benevides et al., Figure 2](https://doi.org/10.1103/PhysRevLett.133.060602) · [Numerical archive](https://doi.org/10.5281/zenodo.11548753)

| Beam position | Mean \(T_1\) at 1 nW | Comparison power | Mean \(T_1\) at comparison power |
| --- | ---: | ---: | ---: |
| A | 6.604 μs | 10 nW | 1.025 μs |
| B | 1.116 μs | 1 nW | 1.116 μs |
| C | 12.029 μs | 500 nW | 1.264 μs |

For an ideal cold binary probe prepared excited, set \(s_b(t)=e^{-t/T_{1,b}}\) for the probability of still being excited under preparation \(b\). At equal power, the separation between B and C is largest at a wait of \(2.925\) μs after preparing the qubit. A read of that bit gives an ideal 85.6% correct site guess for equal priors. The two distributions have amplitude overlap

\[
B(t)=\sqrt{s_L(t)s_R(t)}+\sqrt{[1-s_L(t)][1-s_R(t)]}=0.686
\]

at that wait. With the comparison powers in the table, even the best pair and wait give only 53.9% in the same binary model. These are predictions from averaged \(T_1\) data. They are not measured single-shot decoding accuracies. The readout delay begins with initialization of a qubit in an already illuminated chip. Source-onset timing, finite stationary excited population, readout assignment errors, and fluctuations within a burst require separate calibration in a pulsed two-site test.

Time-resolved leakage can carry more information than a final bit. If the surroundings register the time of a single decay in the exponential model, the distributions also include the density \(\Gamma_b e^{-\Gamma_b s}ds\) for the first decay at \(s\), where \(\Gamma_b=1/T_{1,b}\). Integrating the square root of the two densities up to deadline \(t\), and adding the no-decay overlap, gives

\[
B_{\rm time}(t)=e^{-\bar\Gamma t}+
\frac{\sqrt{\Gamma_L\Gamma_R}}{\bar\Gamma}(1-e^{-\bar\Gamma t}),\qquad
\bar\Gamma=(\Gamma_L+\Gamma_R)/2 .
\]

It gives \(0.663\) at the binary-probe wait and \(0.558\) after a long wait for the B/C equal-power benchmark. These predictions require a readable decay-time channel and the calibrated exponential law. The archived measurements sampled different fixed delays.

For a pulsed ordinary-loss control, I independently read Iaia et al.'s Figure 2a data for junction-driven injection. The largest measured excess relaxation on the non-copper trace is \(0.3188~\mu\mathrm{s}^{-1}\) at \(32~\mu\mathrm{s}\) after the pulse. The copper trace at that delay is \(0.0120~\mu\mathrm{s}^{-1}\), about 27 times smaller. The traces use different probe qubits on the respective chips, as in the published figure. The peak is a time of largest probe response. Earlier measured times already show response. This is a physical way to change the downstream record available to the probe. Copper can absorb or downconvert the vibrations, and its own state can still carry the information. [Iaia et al., Figure 2](https://doi.org/10.1038/s41467-022-33997-0) · [Figure data](https://doi.org/10.5281/zenodo.7249678)

## Turn a calibrated lost record into a bound on early choice

Prepare a balanced site superposition with a protected reference. Independently calibrate a measurement of the inaccessible record with probabilities \(P_L(r),P_R(r)\) for the two sites. In the actual reversal, the register that would give \(r\) remains out of reach. The recovered phase \(C\) is normalized to one for perfect recovery. Grouping the joint states by the record effects and applying Cauchy–Schwarz gives \(C\le\sum_r\sqrt{P_L(r)P_R(r)}\). This is a ceiling on recoverable coherence even if all other records are erased. For the same measured probabilities, ordinary inaccessible states can realize any contrast between zero and that ceiling by retaining an extra dependent record. The calibrated ceiling alone supplies no positive identification of a new selecting process.

For a sharper upper limit on early selection, suppose a site-preserving instrument makes a sharp choice on a fraction \(q\) of the attempts before the recovery, after which that part contributes zero original phase. Let \(u_L(r),u_R(r)\) be the unselected weights of the calibrated record. The protected-reference echo and absence of later gates to the reference make each record's phase contribution at most \(\sqrt{u_L(r)u_R(r)}\). The unselected fraction is \(\frac12\sum_r[u_L(r)+u_R(r)]\). This allows the chance of selection to depend on the site and correlate with the later record. The model assumes the same site-preserving instrument for the site calibrations and coherent preparation.

Let \(m_r=\min(P_L(r),P_R(r))\) and \(M_r=\max(P_L(r),P_R(r))\). The smallest unselected fraction \(U_{\min}\) compatible with the measured echo is

\[
\begin{aligned}
U_{\min}&=C &&\text{if } C\le\sum_r m_r,\\
U_{\min}&=\frac12\sum_{r:m_r>0}\big[m_r+\min(M_r,k^2m_r)\big]
&&\text{otherwise},\\
C&=\sum_{r:m_r>0}\sqrt{m_r\min(M_r,k^2m_r)},\qquad k\ge1
&&\text{in the second case}.
\end{aligned}
\]

Thus \(q\le1-U_{\min}\). In the first case equal shared weights attain the arithmetic–geometric mean bound. In the second, minimize \((x+y)/2-k\sqrt{xy}\) in each bin over the two capped record weights. For a fixed smaller-cap weight \(x\le m_r\), the optimal larger-cap weight is \(y=\min(k^2x,M_r)\). For \(k>1\) the objective decreases with \(x\) up to \(m_r\), giving the displayed weights. Choose \(k\) so that the contrast constraint is saturated. This proves optimality by summing the supporting objective over the bins. Bins with \(m_r=0\) contribute no coherent weight. The optimum is implementable as an early diagonal filter or a sharp site projection with branch-dependent probabilities, followed by conditional generation of the calibrated record. This construction produces the observed marginals while preserving the maximum phase on the unselected weight.

For the illustrative record distributions \((0.95,0.05)\) and \((0.05,0.95)\), an echo with \(C=0.40\) permits at most \(q=0.15\), whereas the uncalibrated echo bound gives \(q\le0.60\). With the B/C snapshot distributions inferred above, a hypothetical measured \(C=0.60\) would give \(q\le0.232\). No such coherent echo is present in the archive. Independently calibrating which information actually escaped makes the eventual test stronger without requiring selection and loss to be independent.

## A location-dependent control with unknown signal energy

A single steady-state probe whose rate is \(\Gamma_0+\alpha_b P\) cannot infer the location if incident power \(P\) is unconstrained. A calibrated array can compare **relative** signal strengths at different places and times. Particle-impact experiments already use arrays of resonators or qubits to constrain position and energy from phonon arrival times or spatial responses. [Celi et al.](https://arxiv.org/abs/2604.13176) · [Valenti et al., phonon seismometry](https://doi.org/10.1103/xmyw-yc9h)

In the independent Poisson model with negligible background, the sensor-and-time-bin means for two candidate sites are \(E_b a_{b,j}\), with unknown intensity \(E_b\). Define the probability profile \(p_{b,j}=a_{b,j}/\sum_j a_{b,j}\) and \(c=\sum_j\sqrt{p_{L,j}p_{R,j}}\). Given total count \(N\), the observed profile is multinomial and the overlap is \(c^N\), independent of the event intensity. A coherent echo conditioned on this count should retain its calibrated probability weight across both branches. If both expected totals equal \(\mu\), the full-record overlap is \(\exp[-\mu(1-c)]\). If the left expected total \(\mu_L\) is fixed and the right is varied to make its entire record as similar as possible, the optimal right total is \(c^2\mu_L\) and the largest possible overlap is \(\exp[-\mu_L(1-c^2)/2]\). The latter follows by minimizing \((\mu_L+\mu_R-2c\sqrt{\mu_L\mu_R})/2\).

For example, profiles \((0.75,0.25)\) and \((0.25,0.75)\) yield \(c=0.866\). With 20 expected counts on each branch, the ordinary lost record permits at most 0.069 phase. Even allowing the second intensity to be tuned for the closest possible overall record raises that limit only to 0.082. These are predictions for independent Poisson counts within a single detector attempt. Repeating different experimental attempts or calibrating only the mean of a correlated phonon burst does not supply such copies. For correlated records the measured joint distribution can be used directly in the bound.

Use the two-stage calibration in a site-superposition experiment. First verify that the ordinary substrate response can carry a site tag and calibrate the full inaccessible distribution while varying source power and changing the phonon collection. Then perform the protected-reference echo after a verified positive detector signal with the relevant phonon modes coherently collected or symmetrized. Phase recovery there would place a numerical upper bound on earlier sharp site selection. Suppression of an individual spectator channel leaves open the total record in the substrate, absorber and source. The [checker](phonon_site_record_check.py) verifies the compatible-fraction bound and reproduces both data calculations.
