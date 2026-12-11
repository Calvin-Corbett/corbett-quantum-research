# How long after absorbing a photon can the crystal keep different frequencies open?

Zarkeshian et al. put one excitation into a solid-state atomic frequency comb and observed it return as a short photon echo. The tooth index labels groups of atoms with different resonance frequencies. I used the raw echo histograms to bound the fraction of the collected optical signal that could have come from trials where the stored excitation had already been confined to one tooth or to a narrow band of teeth. The test uses time windows and Fourier components of the echo. Both bounds allow detector timing jitter without having to undo it. [Published experiment, Fig. 3 and Methods](https://doi.org/10.1038/s41467-017-00897-7) · [Raw echo records, fig3raw](https://doi.org/10.17605/OSF.IO/JZMCA)

## A time window tests confinement to a band

The stored photon occupies a one-excitation sector in the comb model. The $N$ resonance groups have detunings separated by $1/T$, so the phases recombine after a storage time $T$. In the collection mode let $G$ be the positive semidefinite single-excitation intensity matrix, including fixed diagonal collection amplitudes. Normalize the signal over one period. Its probability density is

$$
f(t)=\frac{\sum_{i,j=0}^{N-1} G_{ji}e^{2\pi i(j-i)t/T}}{T\operatorname{Tr}G}.
$$

A prior sharp choice of a tooth gives only one populated index. The intensity is then flat in phase. More generally, suppose part of the signal is from trials on which the excitation is confined to some interval of at most $d$ consecutive teeth. The interval can vary on different trials. Let $q_d$ be that part's share of the signal integrated over a full period. Free precession and diagonal collection preserve support in the interval. A later operation that coherently transfers excitations across teeth would require separate characterization.

Let $W$ be a time-window width. The operator for the fraction of intensity in a centered window has matrix

$$
[K_m(W)]_{ij}=\frac{W}{T}\operatorname{sinc}\!\left((j-i)\frac{W}{T}\right),
\qquad
\operatorname{sinc}(x)=\frac{\sin(\pi x)}{\pi x}.
$$

Translation of the window conjugates the matrix by a diagonal unitary. Translation of a contiguous interval in the tooth indices also preserves its spectrum. Let $\Lambda_m$ be its largest eigenvalue. The maximum fraction for an excitation supported on $m$ consecutive teeth is exactly $\Lambda_m$, by the Rayleigh quotient. This is the discrete Fourier time-concentration operator. With a branch-independent, normalized timing jitter on the periodic record, the measured fraction in a fixed gate is an average over displaced gates. Each term obeys the same upper bound. Uniform background contributes $W/T$, which is no greater than $\Lambda_d$. Whenever $\Lambda_N>\Lambda_d$, a lower bound $F_{\rm low}$ for the measured gate fraction gives

$$
q_d\le \min\left(1,\frac{\Lambda_N-F_{\rm low}}{\Lambda_N-\Lambda_d}\right).
$$

This result uses no Gaussian peak fit or deconvolution. A systematic upper-to-lower ratio $\kappa$ on a multiplicative detection envelope can be included by replacing $F_{\rm low}$ with $F_{\rm low}/[\kappa-(\kappa-1)F_{\rm low}]$. This follows by maximizing the envelope within the observed gate and minimizing it outside. The argument also applies if the gate is replaced by its jitter-averaged response, which lies in $[0,1]$.

## The harmonic test resolves wider bands

At lag $\ell$ the Fourier coefficient of $f$ is the normalized sum of matrix elements a distance $\ell$ off the diagonal, up to conjugation. It vanishes for a state confined to a contiguous window of at most $\ell$ teeth. The maximum magnitude for unrestricted $N$ is

$$
r_{N,\ell}=\cos\!\left(\frac{\pi}{\,\lceil N/\ell\rceil+1\,}\right).
$$

To see this, write the coefficient as the expectation of the shift by $\ell$. Its components are disjoint nilpotent chains with longest length $\lceil N/\ell\rceil$. For each phase of the expectation, the Hermitian part becomes a chain with off-diagonal elements of magnitude $1/2$. A diagonal phase change makes them positive, and the first standing-wave eigenvalue gives the maximum. The chain-length form is also the finite nilpotent numerical-radius bound. [Haagerup and de la Harpe, the numerical radius of a nilpotent operator](https://doi.org/10.1090/S0002-9939-1992-1072339-6)

If the measured harmonic admits a lower bound $L_\ell$ on its magnitude, then $q_\ell\le 1-L_\ell/r_{N,\ell}$. Jitter multiplies a harmonic by a characteristic function of modulus at most one, and a uniform background can only dilute it. This test refers to the span in resonance frequency. A state occupying sparse distant teeth can produce a high harmonic even if the number of occupied teeth is small.

## Bounds from the archived counts

I analyzed the 5, 18, 31, 56, 68, 81 and 94 ns traces from the paper's Figure 3. I used the nominal storage delays and 6 GHz comb bandwidth, so $N=6\,T_{\rm ns}$. In each trace the prompt pulse sets the origin, and the nominal delay fixes the echo center independently of the echo shape. I used the paper's 80 ps time bins. Bins that overlapped the period contributed to the denominator. The gate numerator included only bins fully inside the gate. For a harmonic I used the minimum cosine in each bin and allowed for the possibility that a partly overlapping period bin was outside the period. The 1 ns trace was omitted because of the smaller separation between the transmitted and echo pulses.

The table reports upper bounds on the share of recovered signal consistent with early confinement. I chose the better bound from the four window widths and the corresponding lag test. A joint 95% bound for sampling error uses Bonferroni over the tested windows and harmonics, counting unused tests conservatively, with binomial lower limits for window fractions and bounded-variable limits for harmonics. This confidence level covers sampling under independent count timing. Calibration systematics and the collection model require separate checks.

| Storage delay | Counts used | One tooth | Up to 8 adjacent teeth | Up to 32 adjacent teeth |
| ---: | ---: | ---: | ---: | ---: |
| 5 ns | 3,102 | 0.115 | 1.000 | Outside tested lags |
| 18 ns | 3,167 | 0.140 | 0.358 | 1.000 |
| 31 ns | 2,740 | 0.197 | 0.328 | 1.000 |
| 56 ns | 2,215 | 0.349 | 0.415 | 0.783 |
| 68 ns | 2,574 | 0.356 | 0.405 | 0.658 |
| 81 ns | 1,806 | 0.522 | 0.574 | 0.748 |
| 94 ns | 1,970 | 0.580 | 0.652 | 0.757 |

For 94 ns, 923 of 1,970 counts are certified inside the centered 2 ns window. The one-tooth model gives only $2/94$ of the signal in that gate. Even allowing a hypothetical 10% ratio between maximum and minimum time-dependent detection gain, the one-tooth upper bound from this gate is 0.604. For confinement to 32 consecutive teeth, the lag test supplies the quoted bound. The span of 32 adjacent tooth centers at this setting is about 330 MHz.

These results assume that the normalized echo model describes the single-excitation signal, with effectively nonmixing collection across teeth, and that the residual time background is uniform over the period. The authors measured a roughly flat background and small multiphoton input contamination. A structured contaminant can imitate part of the witnessed signal and needs a separate bound. The results are weighted by the analyzed collection channel's yield. If confined events are collected with relative yield at least $r>0$ compared with unconfined events, a signal-fraction upper bound $Q$ implies an absorbed-event upper bound $Q/[Q+r(1-Q)]$. This follows by applying the relative-yield bound to the detected odds. No such positive yield floor was established here. The different delays also use different comb preparations, so the rows do not measure a decay curve for a single preparation.

## Tie the echo to an intervention after absorption

Freeze the choice of late readout until after the photon has entered the memory. Apply a calibrated phase pattern to the stored frequency groups that leaves the excitation populations unchanged. A linear phase ramp across the teeth translates the ideal comb echo in time. A branch confined to one tooth has no relative phase to shift. A randomized block phase supplies a complementary control that intentionally removes cross-block coherence. Its disappearance from the high harmonics calibrates the consequence of an actual frequency record in the same device. Electric-field pulses acting after absorption have been used to control echo phase and retrieval. The required group-selective phase pattern must be calibrated in the proposed apparatus. [Stark-controlled AFC memory](https://doi.org/10.1103/PhysRevResearch.3.023099)

For spatial selection the separate-crystal precedent is Usmani et al., who transferred a delocalized single photon into two crystals and detected entanglement in their retrieved light after 33 ns. A coherent storage control in both paths can be followed by an independently timed transfer to a thermal absorber of the kind considered in the [graphene trigger calculation](graphene-heat-race.md). An outcome law must predict where the late phase response disappears beyond calibrated collection, loss and ordinary dephasing. The crystal data show that depositing a photon's energy in an absorber can preserve coherence between frequency groups. The process that makes a destructive detector produce a single final record remains open. [Usmani et al., Figs. 1–2](https://arxiv.org/abs/1109.0440)

To reproduce, use Python with NumPy and SciPy and run [crystal_echo_confinement_check.py](crystal_echo_confinement_check.py) with the directory containing the [fig3raw files](https://osf.io/jzmca/). The checker validates the seven archive hashes and compares the two operators with direct numerical calculations.

