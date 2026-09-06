# Real-apparatus assessment: levitated-particle collapse discrimination

5 September 2026. Directed by Calvin. Status: literature-grounded apparatus assessment and arithmetic checks. No new physical experiment, raw-data fit, collapse detection, or established novel result.

## Decision

The cryogenic free-space nanoparticle platform of Tebbenjohanns and colleagues is a concrete candidate for developing the calibration test. It has a monitored optical disturbance and a separate readout for checking motion. Its published measurement-efficiency figure is **not** the independent optical detection efficiency required by our previous calculation. The reported measurements therefore do not, by themselves, settle the collapse-versus-missed-noise ambiguity.

The next empirical deliverable would be a jointly calibrated power scan with optical-efficiency and ordinary-background bounds. The plan below specifies what must be measured, the correction for changing trap frequency, and the conditions under which a positive attribution would still fail. Hardware readiness and achievable precision are not demonstrated here.

## Published evidence used

The [2021 experimental paper and supplement](https://arxiv.org/pdf/2103.03853) report a cryogenic, 1550-nm optical trap, homodyne feedback and a separate heterodyne readout. Fitted rates divided by 2pi are Gamma_meas = 1.33 +/- 0.04 kHz and Gamma_tot = 5.5 +/- 0.3 kHz. The ratio is reported as measurement efficiency 0.24 +/- 0.02. The authors explicitly distinguish this from optical detection efficiency. Their procedures include independent sideband thermometry, feedback-transfer characterization, shot-noise checks, and selection of 300-ms acquisition windows relative to cryocooler cycles. The holder temperature rises under illumination, and a remote pressure reading only bounds local pressure. These facts matter for power scans and background estimates; they do not invalidate the paper's cooling result.

[Jain and colleagues, 2016](https://doi.org/10.1103/PhysRevLett.116.243601) already measured photon-recoil heating under varying excitation power. [Li and colleagues, 2016](https://arxiv.org/html/1508.00466v4) already proposed control-parameter scans to distinguish specified collapse and environmental-noise models. The broad method is established.

The [2025 preprint Visualizing Detection Efficiency in Optomechanical Scattering](https://arxiv.org/html/2512.17894v1) explains why information collection, optical losses, detector conversion and spatial weighting all affect efficiency. It demonstrates spatial-detection optimization on a membrane and treats small-particle scattering theoretically. It does not demonstrate a precision calibration for the 2021 nanoparticle setup. Its relevance is that counting a fraction of collected photons alone is insufficient to calibrate displacement-information efficiency.

## 1. Prevent a circular calibration

Use the source's rate conventions consistently:

\[
\Gamma_{\rm meas}=\eta_d\Gamma_{\rm qba},\quad
\Gamma_{\rm tot}=\Gamma_{\rm qba}+\Gamma_{\rm exc},\quad
\eta_{\rm meas}=\Gamma_{\rm meas}/\Gamma_{\rm tot}.
\]

The excess term contains all non-backaction disturbances; splitting it into collapse plus ordinary noise is our hypothesis to test. In the prior note's dimensionless-X convention, the diffusion coefficients are twice the phonon-heating rates used here. Rescaling every rate together leaves efficiency ratios and the discrimination algebra unchanged. None of the kHz values below is a CSL fundamental parameter lambda.

If eta_meas is mistakenly substituted for eta_d when calculating excess noise,

\[
\Gamma_{\rm tot}-\Gamma_{\rm meas}/\eta_{\rm meas}=0
\]

by definition, whatever the apparatus actually does. This is a potential error in repurposing the published numbers, **not an error the authors made**.

Using the central rates, all of the following decompositions fit those two numbers:

| Assumed optical eta_d | Backaction rate / 2pi (kHz) | Excess rate / 2pi (kHz) |
| --- | ---: | ---: |
| 0.241818 | 5.5000 | 0 |
| 0.30 | 4.4333 | 1.0667 |
| 0.40 | 3.3250 | 2.1750 |
| 1.00 | 1.3300 | 4.1700 |

These are mathematical alternatives, not four measurements or claims that every efficiency is attainable with that optical geometry. Additional independently calibrated optical information can exclude alternatives. Even a known excess can be entirely ordinary.

## 2. Convert the ideal intervention into an actual control

The previous audit added a known disturbance while holding the Hamiltonian fixed. Changing the main trapping power does not satisfy that condition: it changes the mechanical frequency. A weak auxiliary probe with independently controlled confinement would more closely implement the ideal model, but it would require an apparatus modification whose mode matching and background heating have not been verified.

For the existing trapping beam, under fixed beam shape and Rayleigh scattering, write p=P/P0 and w=Omega(P)/Omega0. Ideal optical trapping gives w=sqrt(p), while the recoil phonon-heating rate scales as p/w. A constant physical momentum-diffusion contribution scales as 1/w when expressed in phonons per second. Therefore use **measured** frequency to form

\[
\widetilde T=w\Gamma_{\rm tot},\qquad
\widetilde M=w\Gamma_{\rm meas}.
\]

These are proportional to physical momentum diffusion and the corresponding measurement strength in a common reference convention. For constant efficiency and background,

\[
\widetilde T=A p+C+U_0,\qquad
\widetilde M=\eta_d A p.
\]

The slope ratio is eta_d and the intercept is C+U0. Inferring efficiency this way assumes that the changing physical disturbance really has the stated scaling and that the other contributions stay fixed. It cannot replace independent checks of those assumptions.

Illustration: 21% more laser power gives a 10% higher trap frequency and only a 10% larger recoil rate in phonon units. A constant force-noise contribution falls by about 9.1% in those same units. Interpreting these changes without the frequency conversion would mix trap mechanics with source strength. These ratios are ideal-model arithmetic, not measured behavior or recommended safe operating powers.

## 3. Concrete measurement plan

This is a proposed new acquisition, not a run that has been performed.

| Measurement | Purpose and required check |
| --- | --- |
| At least three stable optical-power settings, interleaved with returns to a reference setting | Estimate slopes, check curvature and time drift; determine safe settings experimentally before acquisition |
| Simultaneous mechanical-frequency and response measurements | Apply the frequency conversion and account for changing feedback transfer, linewidth and displacement calibration |
| Both feedback and separate motion readouts | Check inferred motion against a readout outside the feedback loop; retain cross-correlations and the shared-noise model |
| Optical transmission, shot noise, detector gain, local-oscillator phase and signal-mode overlap at each setting | Build and validate a bound on eta_d; optical power throughput alone is insufficient |
| Local thermal/gas constraints plus laser intensity, pointing and electrical-force noise budgets | Independently bound residual ordinary diffusion in the same physical units |
| Consistent cryocooler-phase windows and retained rejected intervals | Prevent selection changes from being mistaken for a power-dependent physical effect |

Three settings are only a minimum consistency check; no sample-size or sensitivity claim is made. Return-to-reference runs can reveal slow drift but cannot exclude arbitrary setting-dependent efficiency changes. An extra unobserved channel that remains constant in physical diffusion is still exactly interchangeable with C. A pressure scan may constrain a gas-dependent part, but its zero-pressure intercept can contain other ordinary noise.

## 4. A requirement using the published numerical scale

For illustration only, take twice the reported rate errors as a rectangular sensitivity range: Gamma_tot/2pi in [4.9,6.1] kHz and Gamma_meas/2pi in [1.25,1.41] kHz. This is **not** a simultaneous confidence region: parameter covariance, statistical coverage and calibration systematics have not been supplied or propagated here.

Applying the prior worst-case bound, a positive residual beyond an independently bounded ordinary contribution U requires

\[
\eta_{d,L}>\frac{1.41}{4.9-U}.
\]

| Assumed independent bound U / 2pi, kHz | Required lower bound on eta_d |
| --- | ---: |
| 0 | Above 28.8% |
| 0.2 | Above 30.0% |
| 0.5 | Above 32.0% |
| 1.0 | Above 36.2% |

The U values are hypothetical budgets, not experimentally established bounds. The published 24% measurement-efficiency ratio cannot be compared directly with these optical-efficiency requirements. No positive collapse constraint follows from this table. It states what additional calibration evidence would be needed at this numerical scale.

## 5. Checked outcome and remaining boundary

The code verifies the circular identity, the equivalent decompositions, the efficiency requirements and the frequency-normalized scan. It also verifies that replacing the illustrative collapse intercept with an equal constant ordinary background reproduces the entire scan. All checks pass. No stochastic trajectory simulation or raw-spectrum refit was needed to establish these points.

This platform is relevant, but its published rates alone do not meet our requirements for positive attribution. The next research decision should turn on whether a real acquisition can justify independent efficiency, stability and background bounds. Until then, an optimization that assumes those bounds would only be a hypothetical sensitivity study.

The source paper's [public data record](https://doi.org/10.3929/ethz-b-000480147) is linked for provenance. It was not downloaded or reanalyzed in this step; no claim is made that it contains the proposed power-scan and calibration records. No laboratory or authors were contacted. The measurement problem remains unresolved by this work.
