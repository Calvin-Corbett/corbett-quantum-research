# Does a detected photon force the original spin to choose?

An emitted photon can carry an atomic spin record while the original spin can still be recovered. Akerman et al. caught scattered photons from a single strontium ion. They used the photon polarization and arrival time to correct the ion and recovered 83% and 85% process overlap with the identity for two choices of polarization analyzer. If every true single-scatter event had already destroyed entanglement with an isolated reference, the 85% value would require at least 70% of accepted weight to be other events, even giving every contaminant perfect fidelity. The authors estimated multiphoton scattering at 3–7% and detector dark counts at about 3%. Their accepted sample includes both effects. [Akerman et al., Figs. 2–3](https://doi.org/10.1103/PhysRevLett.109.103601).

## What is erased by averaging the photon time?

The weak light pulse excites the ion. A photon then leaves and is measured in a known collection direction. In the reported horizontal/vertical analyzer, one photon label corresponds to elastic Rayleigh scattering, with the identity spin operation in the ideal model. The other corresponds to Raman scattering. Its correction is a half turn around a spin axis whose direction depends on the emission time. The experiment records phase relative to a local oscillator from the photon arrival time. It applies a matching correction before measuring the spin. The uncorrected Raman map loses most equatorial phase in the average. [Akerman et al., Eq. 2 and Fig. 2](https://arxiv.org/abs/1111.1622).

I read the point centers in arXiv Fig. 3 and refit each curve with an offset and the stated time harmonic. Contrast here is twice the fitted amplitude in spin probability. Two Raman markers obscured by overlapping curves were omitted. The plotted points supply no raw shot counts for estimating confidence intervals.

| Accepted photon outcome | Fitted points | Phase harmonic | Spin-probability contrast |
|---|---:|---:|---:|
| Rayleigh | 19 | second | 0.024 |
| Raman | 17 | second | 0.785 |
| Rotated linear analyzer, blue | 19 | first | 0.761 |
| Rotated linear analyzer, red | 19 | first | 0.797 |

Randomizing the emission time obscures the Raman phase. The phase reappears in time-resolved data at twice the recorded phase frequency. A separate timing control follows from this harmonic. With uniform uncertainty over a phase bin of full width $w$ radians, the second harmonic is multiplied by $\sin(w)/w$. A real timing distribution should be calibrated separately. Arrival-time corrections must use the same clock and resolution across the proposed analyzer conditions. [Source figure and correction protocol](https://arxiv.org/abs/1111.1622).

## A bound with misidentified photons

Form the normalized Choi state of the accepted, corrected spin process. Its overlap with a maximally entangled ion-reference state is $F$. This is the process overlap with the identity if the reported tomography reconstructs the accepted instrument on a balanced two-dimensional input. A process that has already irreversibly measured the input and retained only a classical result cannot create that entanglement again using local corrections. Its overlap is at most $1/2$. The statement concerns an irreversible declaration on the whole side accessible for correction. An atomic reduced state can lose phase while a joint spin–photon state retains it.

Let $b$ be the fraction of accepted weight due to false or non-single-scatter events, and $f$ the fraction of genuine single scatters that already underwent an entanglement-breaking event. Linearity gives

$$
F\le b+(1-b)\left(1-\frac f2\right),
\qquad f\le\frac{2(1-F)}{1-b}.
$$

This permits arbitrary contaminant maps and includes unequal success probabilities through the Choi normalization. It requires that preparations and weighting define the actual accepted instrument. A control that simply renormalizes each input's separate successes would need the original herald probabilities to check that condition. A mixture of the identity and full dephasing attains the bound at the quoted contaminant fraction. A hypothesized $b\le0.10$ gives central ceilings of 37.8% and 33.3% for the two reported overlaps. The error estimates in the article motivate that sensitivity calculation but do not certify it as a confidence bound on the historical data.

## Same photon count probabilities, different recovery

For a suitable collection direction the ideal spin–photon interaction takes the two spin pointer states to two orthogonal photon polarizations, up to calibrated spin rotations. Write it as $|j\rangle\mapsto|j\rangle|j\rangle_{\rm photon}$ for $j=0,1$. Circularly analyzing the light can reveal the pointer value. A linear analyzer can read a complementary variable and leave a correctable spin phase. This ideal isometry and the difference between circular and linear readout are established by the original ion experiments. [Glickman et al., Eqs. 1–3](https://arxiv.org/abs/1206.3847).

Use a photon analyzer with two settings $s=\pm1$, chosen randomly, and two output labels $r=\pm1$. In the photon's pointer basis, set its ideal effects to

$$
E_{r|s}=\tfrac12\left[I+r\left(DZ+s\sqrt{1-D^2}X\right)\right],\quad 0\le D\le1.
$$

The port probabilities given a spin pointer state are $(1\pm rD)/2$, independent of $s$. The accessible pointer information in the port label is fixed by $D$. The conditional spin coherence is proportional to $\langle1|E_{r|s}|0\rangle=rs\sqrt{1-D^2}/2$. The flag $s$ is independent of the input and changes the sign of that amplitude. Revealing the flag enables a phase correction. Withholding it and using only the port label replaces the coherent amplitudes by their signed average.

Let $m=\mathbb E[s]$. If a fraction $f$ has already undergone exact input-basis selection before the analyzer, and selection leaves the pointer populations and acceptance unchanged, the ideal corrected overlaps are

$$
2F_{\rm flag}-1=(1-f)\sqrt{1-D^2},\qquad
2F_{\rm port}-1=|m|(1-f)\sqrt{1-D^2}.
$$

These expressions follow by adding the absolute conditional amplitudes available to the decoder. No population reshuffling or quantum reset is needed. The averaged flag effect and the individual effects have identical pointer-basis diagonals, so every yield in that basis stays fixed. With a fair flag and $D=0.60$, the same photon ports guess the pointer value with 80% accuracy in both cases. In the ideal no-early-selection case, keeping the flag gives $F_{\rm flag}=0.90$ and withholding it gives $F_{\rm port}=0.50$. Both results can be estimated from tomography conditioned on the same recorded data, with the phase correction performed in analysis if the readout bases span the spin. The fair flag itself contributes no pointer information.

## Physical intervention

Delay the photon in a calibrated optical path and choose its analyzer setting only after the excitation and emission interval. Save the port, analyzer flag and clock data for every attempt, including failures. Compare flag-resolved and port-only tomography at matched pointer-state count probabilities, then repeat at different optical delays. Account for loss, birefringence and timing broadening using injected polarization controls. The flag test checks whether an apparent loss can be restored using information held by the detector electronics. A residual in the corrected branch after independent optical and timing calibration is needed to test an additional process that chooses during emission or propagation. This delayed flag intervention was not performed in the cited experiment.

## Reproduce

Run `python ion-photon-analyzer-selection.py` with NumPy. The script reproduces the manual marker fits, verifies 320 analyzer instruments, and checks 160 saturating mixtures of the identity and full dephasing.
