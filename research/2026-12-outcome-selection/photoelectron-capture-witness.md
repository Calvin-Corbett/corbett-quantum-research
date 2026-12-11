# Does a recorded electron capture already choose the photon polarization?

A gate-defined quantum dot has registered the capture of a photoelectron from a photon-pair source. A separate device has mapped incident polarization to the captured electron's spin along one measurement axis. Those observations establish a physical charge flag and a spin-dependent transfer. They leave open whether the two spin amplitudes survive a capture. A joint spin–photon phase measurement conditioned on the charge flag would test that step. Its timing requirements can be calculated from the published detector calibrations.

## What was actually detected

Kuroyama et al. sent one photon of a polarization-entangled pair toward a GaAs dot and monitored whether an electron was captured. They counted photons in the other arm in the 10 µs capture window. There were 27 electron captures, with reported fractions of 44%, 41% and 15% containing zero, one and two photon detections. Those rounded percentages and sample size correspond to 12, 11 and 4 captures. The random-window fractions were 60.5%, 27% and 8.9%. The paper estimated a 31% probability of a captured electron having a detected true partner, using a least-squares fit. [Capture experiment, Figure 4 and Eqs. 2–3](https://doi.org/10.1038/s41598-017-16899-w)

Their model says a detected partner adds one to the independent random photon count. Writing \(b_n\) for the random-window probabilities and \(p\) for the true-partner probability gives \(p_n=(1-p)b_n+p b_{n-1}\), with \(b_{-1}=0\). The multinomial maximum likelihood estimate from the rounded published inputs is 24.5%. For the zero-count statistic alone, a binomial test using the reported random-window rate as fixed gives a one-sided tail probability of 0.067 under \(p=0\). This is a check on the limited sample and fit sensitivity. The experiment measured coincidences, with no joint spin–photon phase readout. Both fitted probabilities below are design inputs, not precise calibrations.

Fujita et al. captured one photoelectron into a double dot whose other dot already held a nominally up-spin reference electron. Pauli spin blockade makes interdot tunneling slow when the two spins are parallel. Their zero-illumination spin-readout calibration at the field used for the optical experiment gave mean dwell times of 324 ms and 5.68 ms. The experiment observed blocked-probability amplitudes of \(0.25(2)\) and \(0.27(5)\) upon changing incident polarization, with reversal under a field reversal. The thermal reference preparation has probability \(p_\uparrow\simeq0.788\) from the quoted Zeeman energy and temperature. [Spin detection and angular-momentum transfer, Figure 3](https://doi.org/10.1038/s41467-019-10939-x)

For equal spin priors and two exponential dwell laws, the threshold maximizing balanced assignment accuracy is \(T_*=\log(\tau_s/\tau_f)/(1/\tau_f-1/\tau_s)=23.38\) ms. The two chances of reporting blocked are \(e^{-T_*/\tau_s}=0.9304\) and \(e^{-T_*/\tau_f}=0.0163\). With independently misinitialized reference spin, the predicted response coefficient for any true spin polarization along the analyzer is

$$
\alpha=(e^{-T_*/\tau_s}-e^{-T_*/\tau_f})(2p_\uparrow-1)=0.5268.
$$

This gives population-oscillation amplitude \(\alpha/2=0.2634\) for ideal angular-momentum transfer with these readout errors. It agrees with the quoted amplitudes, with a predicted mean blocked probability of 0.473 compared with reported fitted offsets of 0.45(1) and 0.44(2). It is a response-scale calculation, with the same idealized exponential and thermal assumptions as the individual calibrations. Matching one-axis spin populations cannot determine the surviving transverse spin coherence.

## Vary the spin analysis after registering the charge

In a matched-success model, take two incident polarization alternatives to produce opposite electron spins \(|0\rangle_S,|1\rangle_S\), each with the same captured charge. The escaped hole and other uncontrolled degrees of freedom are in states \(|e_0\rangle,|e_1\rangle\). From an incident Bell pair, the charge-flagged joint state before ignoring those degrees of freedom can then be

$$
\frac{|0\rangle_S|0\rangle_B|e_0\rangle+
       |1\rangle_S|1\rangle_B|e_1\rangle}{\sqrt2}.
$$

The reference photon is \(B\). Both the charge flag and the calibrated \(Z\)-axis spin readout have identical probabilities for \(c=\langle e_1|e_0\rangle=1\) and \(c=0\), even if the input polarization is rotated. A sharp projection at capture has the same \(Z\) statistics as orthogonal escaped-hole records. A phase-sensitive output measurement is required. Selecting one resolved light-hole state is a proposed way to make the two excitation paths share the hole's spin channel. Experiments that resolve light-hole optical lines and detect the output spin populations give calibrations for choosing such a channel, with no measurement of the outgoing hole-state overlap. [Spin-coherent detector proposal](https://arxiv.org/abs/quant-ph/0004078) · [Resolved light-hole experiment](https://doi.org/10.1103/PhysRevB.99.085203)

Record total charge first, with spin-to-charge tunneling disabled, and retain the partner photon. Select the electron and photon analysis bases independently of the capture record and verify that the coincidence filter is basis independent. Calibrate the phase convention before using the witness

$$
\mathcal B=\langle X_S X_B\rangle-\langle Y_S Y_B\rangle+\langle Z_S Z_B\rangle .
$$

The bound for separable states is one, by Cauchy–Schwarz on the product-state Bloch vectors and convexity. The matched model gives \(1+2|c|\) after a fixed phase alignment. Observing \(\mathcal B>1\) on charge-flagged pairs would rule out a sharp polarization projection on every accepted capture. With a trusted lower bound on the true-pair score \(\mathcal B_{\rm pair}\), the fraction \(q\) of sharply projected true pairs obeys \(q\le(3-\mathcal B_{\rm pair})/2\) because an unprojected pair contributes at most three. This argument applies when the subsequent readout and control act locally and the distant photon has no additional entangling interaction with the dot.

## Set a timing requirement for the experiment

Keep trials with exactly one partner-arm detection in an accepted window of width \(W\). Independent Poisson background at rate \(R\) then gives the true-pair fraction

$$
\eta(W)=\frac{p(W)}{p(W)+(1-p(W))RW}.
$$

The factor \(\exp(-RW)\) cancels between the two ways of getting exactly one detection. At the historical count rate \(R=0.055\,\mathrm{\mu s}^{-1}\), a 10 µs window gives only 45% true pairs using \(p=0.31\), or 37% using the multinomial estimate. For a future window centered on the true capture time with Gaussian timing jitter \(\sigma\), write \(p(W)=\theta\,\mathrm{erf}(W/(2\sqrt2\sigma))\), where \(\theta\) is the partner probability before a timing cut. As \(W\to0\), the purity approaches \(1/[1+R\sigma\sqrt{2\pi}/\theta]\). Making the window arbitrarily small cannot remove accidentals at fixed jitter.

For a concrete design estimate, assume unpolarized independent accidental partners, approximately ideal photon analysis, and the same calibrated response \(\alpha\) in all three electron bases after rotations. Then \(\mathcal B_{\rm raw}=\alpha\eta(W)(1+2|c|)\). For \(|c|=0.8\), a raw witness above one is possible only if

$$
\sigma < \frac{\alpha(1+2|c|)-1}{R}
\max_{u>0}\frac{\theta\,\mathrm{erf}(u/(2\sqrt2))}{u[1-\theta\,\mathrm{erf}(u/(2\sqrt2))]},
\qquad u=W/\sigma.
$$

The maximum has a unique stationary point. For \(f(u)=\theta\,\mathrm{erf}(u/(2\sqrt2))\), the derivative has the sign of \(uf'-f(1-f)\), whose derivative is \(f'(2f-u^2/4)\). The strictly concave \(f\) makes \(f/u^2\) strictly decrease, so the sign changes once from positive to negative. The resulting jitter ceilings are 0.915 µs using \(\theta=0.31\) or 0.697 µs using \(\theta=0.245\). At illustrative jitter of 0.5 µs and \(\theta=0.31\), a 1.184 µs window maximizes the witness margin times the square root of the accepted fraction, a counting-sensitivity proxy. The predicted raw score is 1.132 and the acceptance is 26.8% of charge flags. The calculation combines calibrations from separate experiments. The Gaussian jitter, arrival-independent accidental counts, balanced-state capture, transfer contrast and transverse spin-analysis response require validation on the integrated apparatus. These are planning values, not observed entanglement.

The missing observable is the phase of the charge-flagged spin–photon pair. A positive witness would establish coherence after the actual single-electron record. A low witness would require the escaped-hole, spin dephasing, acceptance and analyzer calibrations to determine where the phase went. The current charge and population records cannot distinguish a coherent capture from a sharp choice.

Run `python research/2026-12-outcome-selection/photoelectron_capture_check.py` with NumPy and SciPy. The verifier computes the likelihood and readout model from the published inputs and checks the witness and gate optimization.
