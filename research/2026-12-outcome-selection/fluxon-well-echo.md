# How much phase survives while a fluxon is held in separate wells?

Earnest et al. used two Raman pulses to prepare and recombine states in different wells of a fixed-barrier superconducting circuit. The first pulse ends before the idle interval starts. Re-extracting their Ramsey trace gives a phase-dependent population swing near 0.18 at an idle time of 0.5 µs. In the published circuit Hamiltonian, a sharp well declaration during the idle interval could retain at most 0.0054 of the ideal phase response even if the receiver used all the surviving quantum information. This comparison uses a model of how the published time scan reads the phase. A fixed-delay phase scan with a protected reference can test the bound directly. [Earnest et al., Eq. 1 and Fig. 4](https://doi.org/10.1103/PhysRevLett.120.150504)

## Calibrate the separation using the circuit

Use the reported one-dimensional Hamiltonian

$$
H/h=-4(E_C/h)\partial_\phi^2-(E_J/h)\cos(\phi-2\pi\Phi_{\rm ext}/\Phi_0)
       +(E_L/2h)\phi^2.
$$

At the Ramsey bias $\Phi_{\rm ext}/\Phi_0=0.078$, use $E_C/h=0.46$, $E_J/h=8.11$, $E_L/h=0.24$ in GHz. The two lowest eigenstates have mean phases 0.47315 and −5.59097 radians, with a saddle at −2.73245 radians between them. The modeled gap is 3.85952 GHz. Opposite-side tails are $1.0\times10^{-6}$ and $1.9\times10^{-5}$ at a 0.005-rad grid step. A Hellmann–Feynman derivative gives a frequency slope of about 9.14 GHz per flux quantum. The corresponding modeled difference of loop current is 2.93 nA. These are strongly localized fluxoid states in this device. The current-separation scale differs substantially from the [other fluxmon](flux-well-selection.md) in which available high-barrier tunneling data gave a weak bound. [Published Hamiltonian and bias](https://doi.org/10.1103/PhysRevLett.120.150504)

## Calculate how much a real readout can leave

Let $|0\rangle,|1\rangle$ be the two calculated energy states, $V$ their embedding from a logical qubit and $\Pi_b$ the geometric well projections at the saddle. An intervention reports $b$ and preserves the corresponding projected quantum state. Its outcome operations are $K_b=\Pi_b V$, with positive effect matrices $G_b=K_b^\dagger K_b$. Both energy states have small tails across the saddle, so the two projected vectors can retain a small amount of encoded phase even after an exact declaration of a side.

With the two equatorial preparations differing by phase $\pi$, the trace distance after such an event and any further local processing is bounded by

$$
B=\sum_b\sqrt{(G_b)_{00}(G_b)_{11}}.
$$

The surviving off-diagonal operator in the outcome block is $K_b|0\rangle\langle1|K_b^\dagger$. Its trace norm is the product of the lengths of $K_b|0\rangle$ and $K_b|1\rangle$. Sum over the blocks and bound the Hermitian phase difference by the triangle inequality. The coefficient also bounds the population swing for any binary analyzer that gets the outcome label. For a well declaration, $B$ is between 0.00531 and 0.00535 at the three grid steps checked.

There is a separate reference test. Start with a Bell pair and encode only the tested half. The best Bell overlap after a well declaration and local trace-preserving correction is

$$
F_{\rm declared}=\frac14\sum_b(\mathrm{Tr}\sqrt{G_b})^2
                  =\frac12+\frac12\sum_b\sqrt{\det G_b}.
$$

In each sector the two singular values of $K_b$ are the two unnormalized Schmidt amplitudes without the common $1/\sqrt2$ factor. The local polar decoder makes both Schmidt directions agree with the target. For any other trace-preserving decoder, the triangle inequality applied to the two vectors of diagonal Kraus entries bounds the sector's Bell overlap by the square of the sum of Schmidt amplitudes with the same normalization. Summing gives the stated optimum. For this circuit $F_{\rm declared}\simeq0.50266$. This estimate assumes the first declaration acts on the encoded subspace during an otherwise diagonal hold. A refined experiment could calibrate the complete encoded state at the hold entry and include any leakage in the comparison.

An actual physical probe may have a continuous finite-resolution record. For a Gaussian phase readout $y$ with rms resolution $\sigma$, define each record density $P_i(y)$ by convolving $|\psi_i(\phi)|^2$ with the Gaussian. The same trace-norm bound becomes

$$
B_\sigma = \int dy\,\sqrt{P_0(y)P_1(y)}.
$$

This applies to a retained classical mark produced by a Gaussian position instrument, with coherence between distinct marks discarded. Allowing multiple hidden operations for one mark only reduces the upper bound by Cauchy–Schwarz and trace-norm contraction. Numerically, $B_\sigma$ is 0.0360, 0.1731 and 0.3492 for 1.0, 1.5 and 2.0 rad. A readout that acts on every trial would need $\sigma\gtrsim1.53$ rad to leave room for the central 0.5-µs swing. Higher resolution reveals more about the well and leaves less phase. This is a continuous test of the hypothesized physical record rather than an identification of its origin.

## Re-extract the published result

Figure 4c has 102 data markers and reports a fixed-barrier idle interval. The numerical fit uses the 101 markers inside the labeled 0–1000 ns interval. Exponential, Gaussian and combined envelopes around a single sinusoid give amplitudes of 0.0852, 0.0941 and 0.0912 at 0.5 µs, respectively. The combined fit has a frequency of 6.987 MHz and population residual RMS of 0.01987. That fit implies a 0.1824 population swing for a full phase sweep at 0.5 µs. The original plot varies dwell time and gives reconstructed amplitudes, so the swing is a model-derived fixed-delay prediction. No shot-level uncertainties or fixed-delay phase-cycle records are supplied by the plot. [Earnest et al., Fig. 4c](https://doi.org/10.1103/PhysRevLett.120.150504)

If a fraction $q$ of trials has had at least one declaration during a hold and its first occurrence has an input-independent rate, a directly measured phase-cycle swing $C$ would satisfy $C\le1-q+qB$. The comparison allows unit swing in every other trial. Using the central fitted swing would bound $q\le0.822$ by 0.5 µs and $\lambda\le3.45\times10^6\,\mathrm{s}^{-1}$ if the declarations form a stationary Poisson process. This is a conditional central-value estimate. Population changes and control-dependent artifacts in a time scan can complicate phase attribution. It is useful to measure the phase dependence at a fixed elapsed time, with antipodal preparations and the same pulse waveforms and populations throughout the hold. A protected reference and Bell overlap $F$ give the related test $q\le(1-F)/(1-F_{\rm declared})$ with all trials included.

## Test whether ordinary flux fluctuations account for the decay

In the same circuit model the frequency slope and the reported $1.3\,\mu\Phi_0/\sqrt{\mathrm{Hz}}$ spectrum amplitude at 1 Hz predict an ideal Hahn echo time of 11.37 µs if one-sided Gaussian $1/f$ noise is the only dephaser. For an ideal sign flip the dephasing exponent is $(2\pi f' A)^2 T^2\ln2/2$, with one-sided $S_\Phi(f)=A^2/f$ and the amplitude expressed at the 1-Hz reference. The article reports a 1.3-µs echo. Using a two-sided convention for the same numeric amplitude changes the prediction by $\sqrt2$. Pulse errors, noise spectrum or coupling differences can shorten the measured echo. This calculation uses the bare circuit slope and an ideal pulse filter. A direct measurement of the slope and the noise across the echo band, plus a check of Raman pulse leakage, is needed to account for the difference. The mismatch supplies no separate evidence of selection. [Earnest et al., Ramsey and echo](https://doi.org/10.1103/PhysRevLett.120.150504) · [Flux-noise echo calibration](https://doi.org/10.1103/PhysRevX.11.021058)

For a direct test, choose the phase of the first Raman pulse independently and keep it out of the analyzer electronics. Hold in the two wells for a fixed delay. Compare ordinary Ramsey to refocused holds with the same total time in the wells and calibrated pulse-only losses. A Raman inversion can reverse slow ordinary phase errors while leaving the elapsed time available for a proposed irreversible declaration essentially unchanged. Even stronger, use an independent reference and vary the current difference by changing the circuit parameters or the number of coherently correlated latch cells. The present 2.93-nA calibration limits claims about mechanisms that turn on only for larger current differences. A model in which gravity responds to mass density needs a separate calculation of what the current reversal changes in the complete apparatus. [Current reversal and gravity](current-latch-gravity.md)

Run `python fluxon_well_echo_check.py Earnest2018.pdf` with NumPy, SciPy and PyMuPDF. It verifies the archived PDF hash, extracts the Ramsey markers, checks the well-partition bounds on 96 randomized encodings and recomputes the circuit and echo scales. [Author-hosted published PDF](https://schusterlab.stanford.edu/static/pdfs/Earnest2018.pdf)
