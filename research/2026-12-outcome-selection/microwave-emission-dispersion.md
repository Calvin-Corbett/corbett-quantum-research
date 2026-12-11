# Can the receiver create the appearance of uncertain emission time?

The gain calibration in the [microwave emission experiment](https://doi.org/10.1038/s41567-026-03481-3) measures amplitude near the resonator modes. A causal receiver can have exactly the calibrated gain at every frequency and still spread a short pulse across timing windows. The earlier [16 ns waveform test](microwave-emission-time.md) needs an independent limit on that spread. A different reanalysis of the archived quadratures tolerates arbitrary receiver phase dispersion and still excludes a compulsory **4 ns** output-time record, under the stated gain and state assumptions. This leaves a way to test a sharp emission-time mechanism with weaker calibration requirements. [Public quadrature archive and calibration notebook](https://doi.org/10.5281/zenodo.20746542)

## Gain by itself gives no bound on timing spillover

An example at 1 ns sampling is the stable causal all-pass response \(H(z)=(z^{-1}-a)/(1-az^{-1})\), with \(0<a<1\). It has unit magnitude at every frequency. Its response to a unit impulse is \(-a\) at sample zero and \((1-a^2)a^{n-1}\) at samples \(n\ge1\). For \(a^2=15/16\), a fraction \((1-a^2)a^{30}=0.0237383\) of its output energy lies beyond the first 16 samples. This 2.37% tail exceeds the 0.36% worst-case leakage allowance in the earlier time-domain witness. The example only demonstrates what the gain calibration permits. The actual complex response of the readout line was not measured by this reanalysis.

## A witness that does not use the receiver phase

Let \(c\) be the vector of vacuum–one-photon coherences at the chip reference plane, in equally spaced orthogonal sampled output modes. An exact timing record that confines the excitation to one bin in each subensemble implies \(\sum_j\|P_jc\|_2\le1/2\). Here \(P_j\) retains the samples of bin \(j\), and the inequality allows surviving coherence with the vacuum within a chosen bin. It follows from the positivity argument in the preceding note. For an arbitrary state in the vacuum and one-photon sectors, \(\|c\|_2\le1/2\).

Write the normalized received mean field as \(y=Fc\). Treat the receiver as linear and time-invariant through the acquisition, and allow an arbitrary phase of its frequency response \(H(\omega)\). A probe \(v\) is a fixed linear combination of samples inside the measured record. Normalize it to \(\|v\|_2=1\) and define \(S=2|\langle v,y\rangle|\). For a bin containing \(d\) samples, use inverse Fourier transformation to obtain

$$
\|P_j F^\dagger v\|_2\le \sqrt{d}\,\|F^\dagger v\|_\infty
\le \sqrt{d}\int_{-\pi}^{\pi}\! |H(\omega)|\,|V(\omega)|\,\frac{d\omega}{2\pi}.
$$

Under a compulsory time record this entire right-hand side also bounds \(S\), by summing the chip-plane bin amplitudes against the probe. It is independent of phase delays, ringing and group delay. If \(|H|\le1\) after calibration, set \(\beta=\int |V|\,d\omega/(2\pi)\). If a fraction \(q\) is time-resolved, the unrestricted fraction gives \(S\le q\sqrt d\,\beta+(1-q)\), by the usual Cauchy–Schwarz bound for \(F^\dagger v\). The sampled calculation assumes the calibrated digitizer modes represent the relevant single-photon bandwidth. It addresses localizing a freely propagating output pulse. A short microscopic trigger that launches a broad quantum packet falls outside that hypothesis.

## Apply it to the outgoing voltage

As in the earlier note, use the archived mean quadratures directly at the high-gain end of the reported calibration band. Use one port at a time. For each, multiply a Hanning taper by a tone near the observed beat, then project the result orthogonally to DC and all the 125 MHz harmonics. This rejects stationary pickup at those exact frequencies while retaining a probe entirely inside the acquired interval. The probe frequencies and spans are fixed in the verifier after inspecting the archive. The numbers below are point estimates, with no shot-level uncertainty or claim of a preregistered test. Upper bounds on the spectral integral include a numerical quadrature margin.

| Port | Probe window | Beat frequency | Observed \(S\) | \(\beta\) upper bound | Excluded widths at unit gain |
|:---|---:|---:|---:|---:|---:|
| Mode 31 left | 160–928 ns | 60.7 MHz | 0.156866 | 0.062026 | Below 6.40 ns |
| Mode 31 left | 200–968 ns | 60.7 MHz | 0.140879 | 0.062026 | Below 5.16 ns |
| Mode 32 right | 160–928 ns | 85.5 MHz | 0.118347 | 0.062026 | Below 3.64 ns |

For mode 31 and a 4 ns record, the unit-gain ceiling is 0.124052. A uniform excess amplitude gain would need to reach 1.265 times the assumed calibration to erase the excess. If the gain is bounded by 1.2 times within 5 MHz of the probe frequency and by 3 times elsewhere, the ceiling is still 0.152632. The archive does not certify either broadband envelope. The amplitude assumption replaces the sub-percent timing-leakage assumption of the earlier test. With the unit-gain envelope the point estimate caps the exact 4 ns fraction at 96.25%. An additive coherent field could account for the unit-gain excess if it contributes at least 0.01641 to the modulus of the normalized probe amplitude. A source-phase reversal would measure and cancel a phase-independent coherent contribution. Independent power and higher-moment measurements would check the vacuum and one-photon approximation.

## Put the timing test upstream of the receiver

For a new measurement, insert a calibrated microwave phase switch between the chip and the unknown response \(F\). Record a baseline mean and, for each bin \(j\), repeat with a \(\pi\) phase shift restricted to that bin, with identical source and clock controls. Half the waveform difference is \(F P_jc\). It is measured over the entire receiver trace and includes any later echoes. For each input bin its norm can only decrease under a gain-normalized contraction. Thus \(2\sum_j\|F P_jc\|_2>1\) would exclude the sharp-bin model without calibrating the response phase or assuming any bound on its spillover. Finite switch transition regions can be omitted with guard windows and measured separately. This also localizes the witness to the upstream switch plane. An additional sensor can then be operated with the same transfer pulses while its clock register is enabled or disabled, to see whether actual writing of the time accounts for the lost phase. Fast routing of single-photon microwave waveforms and flux-tunable phase shifts have been demonstrated. The combined test described here still requires an experiment. [Microwave switch](https://doi.org/10.1103/PhysRevApplied.6.024009) · [Flux-tunable phase shifter](https://pmc.ncbi.nlm.nih.gov/articles/PMC5676951/)

Run `python research/2026-12-outcome-selection/microwave_dispersion_witness_check.py repository.zip` using the verified [source archive](https://zenodo.org/records/20746542). The verifier checks the causal all-pass example, numerical rejection of the fixed pickup tones, and the phase-independent bound on simulated transfer functions.
