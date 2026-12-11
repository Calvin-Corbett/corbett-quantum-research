# Can time-correlated phase noise explain the microwave click curve?

The measured microwave counter first captures a photon in a bright state, pumps into another excited state, and decays into a long-lived flag. Its continuous readout broadens the capture transitions and helps detect the flag. The last calculation treated the phase disturbances as white noise. Here we preserve the finite correlation time in the authors' Ramsey calibration and find two different population-preserving noise models compatible with all seven central click efficiencies. They predict substantially different phase coherence inside the same capture circuit. [Always-on microwave counter, Fig. 3d and Appendices E–I](https://arxiv.org/abs/2608.12972) [White-noise comparison](molecule-capture-after-dephasing.md).

## Use the calibrated time dependence

The paper uses a readout-induced Ramsey coherence \(C_a(t)=e^{-\beta_a(t)}\), with

\[
\beta_a(t)=4\bar n\theta_0^2(\nu t-1+e^{-\nu t}),\qquad
\nu=\kappa_r/2,\qquad \theta_0=\arctan(2\chi_a/\kappa_r).
\]

Here \(\nu/2\pi=0.9\,\mathrm{MHz}\), giving a phase-noise correlation time of about 177 ns. That is longer than the roughly 22 ns natural lifetime of the bright capture state. The Gaussian frequency process \(X_a\) with covariance \(\sigma_a^2e^{-\nu|t-t'|}\) reproduces the whole calibrated decay when \(\sigma_a=2\sqrt{\bar n}\,\theta_0\nu\). This follows from the variance of the time-integrated Gaussian frequency shift. Fourier transforming \(C_a\) with the measured 0.33 MHz baseline half width gives 4.128 MHz at \(\bar n=20.5\), close to the reported 4.1 MHz. We use \(\Gamma_m=0.11\,\beta_a(5\,\mu\mathrm{s})/(5\,\mu\mathrm{s})\) to convert the seven measurement rates into \(\bar n\). [Readout calibration, Eqs. (6) and (11)](https://arxiv.org/abs/2608.12972) [Gambetta et al., Gaussian approximation to dispersive readout](https://doi.org/10.1103/PhysRevA.74.042318).

For the two capture states \(s\) and \(b=2_-\), use Gaussian frequency shifts of the same correlation time, with standard deviations \(\sigma_s=(0.837/0.868)\sigma_a\) and \(\sigma_b=2\sigma_a\). The first ratio uses measured Stark shifts. The factor of two for the doubly excited state is an illustrative assumption about its frequency shift, which requires an independent calibration. The free covariance parameter \(r\) is the correlation between the \(s\) and \(b\) shifts. Changing it leaves the single-transition decays unchanged. A single classical photon-number fluctuation with two proportional Stark shifts would have \(r=1\). Models with smaller \(r\) represent additional noise or independently controlled synthetic frequency shifts. They are matched-calibration alternatives, rather than a microscopic fit to the cavity.

## Calculate capture and reflection from the same dynamics

In the limit of weak input, let \(u=\sqrt{G\Phi}\) be the drive amplitude for photon flux \(\Phi\), \(G\) the return rate to the signal line, \(K\) the decay rate into the flag, and \(\Omega\) the pump coupling. At each noise realization define a two-component optical coherence \(c\) and the excited-state block \(R\). Writing \(e_s=(1,0)^\mathsf T\) and

\[
M(X)=-\tfrac12\operatorname{diag}(G,K)
-i\begin{pmatrix}X_s&\Omega\\\Omega&X_b\end{pmatrix},
\]

their weak-drive equations are

\[
\dot c=M(X)c-iu e_s,\qquad
\dot R=M(X)R+RM(X)^\dagger-iu(e_s c^\dagger-c e_s^\dagger).
\]

The noise enters the Hamiltonian and directly changes phases. The population can leave the capture manifold through return to the signal line or through the flag transition. I solved the stationary equations by expanding the Gaussian noise in orthonormal Hermite polynomials. For a standard stationary Gaussian coordinate the noise generator acts on degree \(j\) as \(-j\nu\), and multiplication by that coordinate couples degrees \(j\) and \(j\pm1\) with weights \(\sqrt{j+1}\) and \(\sqrt j\). This gives the coupled linear equations for the noise-weighted moments of \(c\) and \(R\). The script checks zero-noise, white-noise and static-detuning limits independently and checks convergence at each measured setting.

The three observables below use the zeroth moments. The phase convention is the same as in the drive equation.

\[
\eta_{\rm flag}=\frac{K\mathbb E[R_{bb}]}{\Phi},\qquad
R_{\rm coherent}=\left|1-i\sqrt{G/\Phi}\,\mathbb E[c_s]\right|^2,\qquad
R_{\rm incoherent}=\frac{G}{\Phi}
\left(\mathbb E[R_{ss}]-|\mathbb E[c_s]|^2\right).
\]

They sum to one in the benchmark with only return and flag channels. In particular the captured probability includes the response of noisy amplitudes in each run. Replacing it by an average amplitude squared discards the variance of those amplitudes.

## What the seven measured efficiencies identify

If the measured click slope is \(\eta_{\rm count}\), a given capture model requires an effective reporting probability of \(f=\eta_{\rm count}/\eta_{\rm flag}\). For \(r=0\) and \(r=0.5\), both sets of reporting probabilities are between zero and one and increase across all seven readout powers. Thus both models can reproduce the seven central values with monotone reporting functions. This is an identifiability check, using the reporting factors required by the data. It does not independently establish those reporting factors or validate the assumed doubly excited Stark shift. The common-noise model \(r=1\) at that shift would need the effective reporting factor to fall from 0.834 to 0.797 over the final two settings.

| Shift correlation \(r\) | Flag probability at highest drive | Required reporting probability | Coherent reflected | Incoherent reflected | 25 ns normalized capture-state coherence |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0.248 | 0.930 | 0.043 | 0.709 | 0.459 |
| 0.5 | 0.257 | 0.898 | 0.059 | 0.684 | 0.622 |
| 1 | 0.290 | 0.797 | 0.070 | 0.640 | 0.844 |

These are calculated quantities. The reported registered efficiency is 0.231 at the highest drive. The source efficiencies and frequencies come from the plotted vector data. The benchmark uses weak on-resonance excitation with mean Stark shifts removed and excludes other decays during capture. [Fig. 3d](https://arxiv.org/abs/2608.12972).

## A short internal phase test at fixed linewidth

Prepare \((|s\rangle+|b\rangle)/\sqrt 2\), switch the pump off during a Ramsey wait, and measure the internal relative phase. After calibrating natural population loss, the normalized contrast predicted by the model is

\[
C_{sb}(t)=
\exp\left[-\left(\frac{\sigma_s^2+\sigma_b^2-2r\sigma_s\sigma_b}{\sigma_a^2}\right)\beta_a(t)\right].
\]

At the highest drive, a 25 ns free wait gives normalized contrast 0.459 or 0.622 for the two count-compatible calibrations. Including known return and flag relaxation with \(e^{-(G+K)t/2}\) gives absolute contrasts of 0.234 and 0.317 before preparation and readout errors. The published pump strength would take about 58 ns to implement a resonant half rotation, so the free-wait result requires faster calibrated controls or a prediction including loss and noise during the finite pulses. Reflection and independent flag calibration are also available without a fast Ramsey pulse. To calibrate the assumed shift, measure the \(g\)-to-\(b\) coherence using a calibrated transfer via \(|a\rangle\). Prepare \(|a\rangle\) directly to measure the reporting probability at matching readout settings. The Ramsey measurement tests the cross-correlation which is missing from the single-transition calibrations.

For an outcome-selection test, apply known synthetic versions of the frequency noise and correct the measured phase with its logged integral. In the Hamiltonian model, this restores the relaxation-limited contrast during the pump-off wait. Under an added exact unread projection onto \(s\) or \(b\) in a fraction \(q\) of otherwise matched runs in the coherence test, a final phase correction leaves the corrected normalized contrast at most \(1-q\). This bound assumes no subsequent drive creates a new superposition and no selection-dependent loss or postselection. Apply the same test to the actual readout field with an independently calibrated phase record. Counts alone leave the early physical projection unestablished.

**Verification.** Run `python molecule_colored_noise_check.py ARXIV_PDF` in this directory with Python, PyMuPDF, NumPy and SciPy. It reuses the seven-point plot extraction and checks the stationary solution and limiting cases.
