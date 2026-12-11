# Has a microwave pulse already acquired an exact emission time?

A [follow-up analysis](microwave-emission-dispersion.md) allows arbitrary receiver phase. It gives a separate test at shorter windows with an explicit amplitude-gain requirement.

An excitation can leave a superconducting circuit while its outgoing field still carries phase across times when it could be detected. The measured phase limits a model in which an actual clock tag irrevocably confines every emitted one-photon alternative to a single output time bin. The primary trace gives a witness of **1.44951** for 16 ns bins, above the ceiling of **1** for that model. A calculation from the first moments alone caps the fully time-resolved fraction at **92.95%** under the stated output-mode and calibration assumptions. This question differs from how one final absorbing detector records a unique click. [Jouanny et al., *Nature Physics* (2026), Fig. 5 and Supplementary Note 11](https://doi.org/10.1038/s41567-026-03481-3) · [Archived quadratures and analysis](https://doi.org/10.5281/zenodo.20746542)

## A time label restricts the same phase that a voltage trace reads

The experiment transfers an excitation from a superconducting qubit into a mode of a coupled resonator chain. It prepares the vacuum and one-excitation alternatives with a shared phase and measures the mean outgoing quadratures. Their square measures the strength of the mean field. An independent photon-number measurement would measure a different observable. The test uses the first moment directly, without interpreting its square as a measured photon probability.

In the vacuum and one-photon approximation, write the received state in blocks \(\rho=\begin{pmatrix}p_0&c^\dagger\\c&B\end{pmatrix}\). The vector \(c\) has one component per orthonormal output mode and equals the vector of mean annihilation amplitudes. Positivity gives \(cc^\dagger\le p_0 B\). For orthogonal time bins with projectors \(P_j\), the measured quantity is

$$
x_j=2\|P_j c\|,\qquad W=\sum_j x_j.
$$

A record naming one bin is modeled by loss of all off-diagonal blocks of \(B\) between different bins. The vacuum remains allowed to retain coherence with individual bins. This is a weaker condition than projecting jointly onto vacuum and the exact time. Treat unobserved modes as additional subspaces. For a block-diagonal \(B\), the Schur complement and Cauchy–Schwarz give

$$
\sum_j \|P_jc\|\le\sqrt{p_0\sum_j\operatorname{tr}(P_j B)}\le\frac12.
$$

One way to see the first inequality is to apply the Schur complement along the unit directions of \(P_jc\). The resulting denominators are the populations along those directions, each bounded by the population in its bin. It follows that \(W\le 1\) even when the time-resolved part retains some vacuum coherence. Without such a time record, positivity instead only requires \(\|x\|_2\le1\).

If a fraction \(q\) of trials is time-resolved, the measured coherence vector must be the sum of one vector of \(\ell^1\) norm at most \(q\) and one of \(\ell^2\) norm at most \(1-q\). Equivalently, its distance to the \(\ell^1\) ball of radius \(q\) cannot exceed \(1-q\). This is sharp with the measured first moments alone. An \(\ell^1\) vector can be made by mixing vacuum–photon superpositions individually localized in each bin. An \(\ell^2\) vector can be made by a vacuum–photon superposition in a single mode spread across the bins. Their phases can be aligned with the measured mean and any unused weight assigned to vacuum. The verifier projects onto the \(\ell^1\) ball and finds the largest compatible \(q\).

There is also a continuous limit. For a square-integrable output amplitude with finite temporal spread, the largest norm in any bin tends to zero as the mesh shrinks. For a time-resolved component, \(\|x\|_2^2\le \max_j(x_j)\|x\|_1\). Thus a component that obeys the time-resolution model under arbitrarily fine refinement contributes zero first moment in this limit. The statement concerns a physical record that really confines the emitted excitation to those intervals. A localized interaction can create a broad outgoing wavepacket, so the time of that interaction does not obey this assumption automatically.

## Test the raw mean voltages without mixing time bins

I used each port's averaged digitizer I and Q samples separately, cropped with the alignment in the published notebook. I projected onto the 10–100 MHz band separately within each window by a unitary discrete Fourier transform. The nominal 125 MHz pickup and its harmonics and DC are exactly orthogonal to the accepted frequencies for window widths divisible by eight samples. No digital operation moves amplitude across a bin edge. A separate check injects the pickup tones and verifies numerical rejection. I use the high-gain end of the published calibration bands (0.5 dB and 1.75 dB above nominal for the two modes). I also omit the notebook's extra multiplication by \(1+i\) after combining I and Q, which makes the inferred mean energy a factor of two lower than applying that multiplier. [Measured field and calibration, Supplementary Notes 10 and 11](https://static-content.springer.com/esm/art%3A10.1038%2Fs41567-026-03481-3/MediaObjects/41567_2026_3481_MOESM1_ESM.pdf)

| Port and trace interval | Bins used | \(W\) | Largest sharp-time fraction from these first moments |
|:---|---:|---:|---:|
| Mode 31 left, 200–1120 ns | 57 × 16 ns | 1.44951 | 92.95% |
| Mode 31 left, 200–1120 ns | 38 × 24 ns | 1.15757 | 96.95% |
| Mode 31 left, 160–1000 ns, 8 ns guards | 35 × 16 ns | 1.05815 | 98.82% |
| Mode 31 left, 1120–1200 ns | 5 × 16 ns | 0.01918 | No constraint |
| Mode 32 right, 200–1120 ns | 57 × 16 ns | 1.01345 | 99.80% |

These are point estimates from archived averages. The primary result uses a single port and does not require simultaneity or a relative gain calibration across receivers. A coherent additive field would have to have norm at least 0.02977 in the accepted mode space to bring the first score down to 1, even if perfectly aligned to maximize its effect. The quiet late window checks the projected baseline there, without calibrating any drive leakage during emission. Finite analog response time also matters. If exact time labels can leak at most a fraction \(\epsilon\) of their one-photon probability outside the assigned bin, their ceiling for \(K\) measured bins becomes at most \(\sqrt{1-\epsilon}+\sqrt{(K-1)\epsilon}\) for \(\epsilon\le 1-1/K\). This follows by placing the in-bin coherence in the tagged mode and applying Cauchy–Schwarz to the outside bins. About **0.36%** leakage suffices to bring this worst-case ceiling to 1.44951. That is an explicit calibration target before attributing the effect to a precise time at the chip rather than to the receiver modes. Higher photon sectors and nonideal pickup rejection require their own controls.

## Turn the timestamp into a controlled physical interaction

Use the same resonator output with the source prepared in two opposite vacuum–one phases. Apply identical transfer and readout pulses. Half the difference of the output I/Q traces cancels a phase-independent coherent leak. Inject a separate measured short pulse to bound the analog response across bin edges. In the same run sequence, prepare the one-excitation input and measure normally ordered output power independently of the first moment. That calibrates loss and multiphoton contamination instead of attributing reduced phase to either one.

Then store different output time modes in separate receiver modes. Couple a counter to either total transferred excitation or to the individual modes, keeping the signal transfer fixed. The first coupling can record a real arrival while leaving phase between times. The second writes which-time information. An overlap measurement on the retained modes can test when a distinguishable clock state exists and whether erasing that state restores the phase. This connects the [actual optical click with timestamp correction](photon-click-source-selection.md) to a controlled, time-selective detector interaction. The data here constrain an early physical time record without identifying a law that makes the final detector reading unique.

Run `python research/2026-12-outcome-selection/microwave_emission_time_check.py repository.zip` with NumPy and the [public deposit](https://zenodo.org/records/20746542). The verifier checks the archive digest, the bin-local projection on synthetic tones and pulses, and the sharp-fraction calculation on analytic examples.
