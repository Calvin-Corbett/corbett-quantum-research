# Does a burst that affects many qubits decide a collective outcome?

A radiation impact on a 60-qubit superconducting array produces a shared physical disturbance. Quasiparticles near many junctions shift their frequencies for roughly a millisecond. In the plotted example, 0.5–1.0 ms after impact, the Ramsey sequence reports 25.69 errors per cycle across the array and the spin echo reports 1.265. An exact collective record that distinguishes every single-qubit flip would force 30 expected echo errors on affected cycles under the model below. The displayed echo therefore puts a nominal 4.2% ceiling on the fraction of those late holds that could have such a record. Even filling every missing vector sample with 60 errors gives a 25.7% ceiling when the reconstructed mean is used as the expected count. This concerns one published burst and the sampled echo intervals. [Kurilovich et al., Fig. 2b and Secs. III–IV](https://doi.org/10.1103/1bl4-b2f7)

The experiment leaves a quantitatively different possibility open. A collective signal can lose 90% of the coherence between all-up and all-down while adding just 0.019 local errors per hold across 60 cells. That requires both a collective preparation and a collective readout to test.

## What the local echo can count

Consider $N$ cells with binary configurations $z\in\{0,1\}^N$, each prepared in an equatorial state before the hold. A proposed objective event writes a sharp label $F(z)$ and averages over its unobserved outcomes. Its map sets the element $\rho_{zz'}$ to zero exactly where $F(z)\ne F(z')$. Ordinary longitudinal frequency shifts and simultaneous ideal $X$ pulses may occur before and afterward. The pulses only permute configurations during the hold. No operation during the hold restores a coherence from a copy outside the measured cells. The map applies independently of the prepared phase, with an input-independent probability of the first event.

For cell $i$ let $e_i$ flip that coordinate and define the fraction of edges cut by the proposed label,

$$
I_i(F)=2^{-N}\sum_z \mathbf1[F(z)\ne F(z\oplus e_i)],
\qquad \mathcal I(F)=\sum_i I_i(F).
$$

The expectation of the tracked equatorial Pauli operator on cell $i$ sums exactly the off-diagonal entries over edges in direction $i$. All edge entries have magnitude at most $2^{-N}$, and the entries cut by $F$ are gone. Hence its corrected expectation is at most $1-I_i(F)$ even after refocusing dynamical phases. Equality is possible with perfect ordinary phase compensation. An event forces an expected $I_i(F)/2$ or more errors on cell $i$, and a selected fraction $q$ of holds gives

$$
\mathbb E[\Sigma_E]\ \ge\ \tfrac12 q\mathcal I(F).
$$

This comparison assumes calibrated equatorial preparation and measurement. A separate coherent operation that knows and resets a qubit can defeat the inference. The randomized numeric check includes different longitudinal phases and labels and tests arbitrary partitions of 2–6 cells.

The label may be the complete configuration or the exact total excitation number. Both cut every single-cell edge and have $\mathcal I=N$. A sign-only declaration of whether excitation number is at least $N/2$ for even $N$ instead has

$$
\mathcal I=N\binom{N-1}{N/2-1}2^{-(N-1)}.
$$

It cuts only the edges crossing the central threshold. For $N=60$ this is 6.155, giving a 41.1% nominal ceiling from the same echo mean. An extreme declaration that only distinguishes the all-zero string from everything else has $\mathcal I=N/2^{N-1}$. It acts as a perfect two-way selector on the all-zero/all-one superposition and has essentially zero local effect on uniform product preparations. For a uniformly chosen complementary pair the chance of different labels is at most $\mathcal I$, by flipping its coordinates one at a time and applying the union bound. A fixed collective pair can evade that averaging guarantee. These examples quantify why many local probes can miss a sharp decision on a special macroscopic pair.

## Re-extract the displayed burst

The published vector trace samples 60 cells every 5 µs and concatenates Ramsey, echo and relaxation sequences, with resetting between them. The echo has a 750-ns free-evolution interval. The checker reads 687 Ramsey vertices, 677 echo vertices and 674 relaxation vertices, on an 802-position time grid. The vector representation omits some vertices on nearly straight segments, so the displayed means use interpolation. An alternate bound assigns all omitted cycles the maximum possible 60 errors without inferring their original counts. No background subtraction is needed for the inequality. [Kurilovich et al., Fig. 2 and Appendix A](https://doi.org/10.1103/1bl4-b2f7)

| Time relative to impact | Displayed Ramsey errors | Displayed echo errors | Displayed relaxation errors |
|:---|---:|---:|---:|
| −300 to −50 µs | 2.72 | 1.36 | 2.20 |
| 0 to 50 µs | 21.45 | 4.70 | 11.90 |
| 75 to 275 µs | 24.31 | 1.33 | 3.09 |
| 250 to 500 µs | 28.21 | 1.31 | 2.49 |
| 500 to 1000 µs | 25.69 | 1.265 | 1.89 |

In the last window, 89 of 100 echo positions have explicit vector vertices. Their counts sum to 110. Filling the other 11 cycles with 60 errors each gives a mean of 7.7. Both numerical ceilings are model-based inferences using the displayed averages as estimates of conditional expected counts. They lack burst-to-burst confidence intervals, and the three sequences occur on consecutive freshly prepared states. The echo can probe only intervals in which an equatorial state was held. It cannot determine whether the impact itself selected an earlier state before the echo preparation. The authors identify 101 impacts in the monitoring experiment. The public figure shows one representative impact and the raw array data are available from the authors upon request. [Published figure and data availability](https://doi.org/10.1103/1bl4-b2f7)

## Make the next echo sensitive to a collective record

For a continuous Gaussian record of the additive quantity $M=\sum_i Z_i$ with resolution $\sigma$, take outcome probabilities for a definite $M$ to be Gaussian with variance $\sigma^2$ and mean $M$. The normalized coherence between $M$ and $M'$ is multiplied by the Gaussian overlap $e^{-(M-M')^2/(8\sigma^2)}$. A single-cell edge has difference 2 and loses the factor $e^{-\alpha}$ with $\alpha=1/(2\sigma^2)$. The all-up/all-down superposition loses $e^{-N^2\alpha}$. For $N=60$ and $\alpha=\ln(10)/N^2$, a record acting on every hold reduces this all-aligned coherence to 10% while contributing $30(1-e^{-\alpha})=0.01918$ errors to the product-state echo. A balanced superposition of complementary strings, with half up in each component, has $\Delta M=0$. Its coherence survives that readout even though every cell reverses between the two alternatives.

Those two preparations test the same local physical elements. A common classical frequency fluctuation can also dephase the aligned preparation much faster than the balanced preparation. Refocusing controls whether the actual phase shifts can explain the difference. For a longitudinal detuning $f_i(t)$ and signs $s_i=\pm1$ for how each cell contributes to the branch difference, the ordinary phase is $2\pi\sum_i s_i\int_0^T y(t) f_i(t)\,dt$. Two global $X$ pulses at $T/4$ and $3T/4$ give $y=+,-,+$. Its zeroth and first moments vanish. If $|f_i''(t)|\le M_i$, integrating twice gives

$$
|\phi|\le \frac{\pi T^3}{16}\sum_i M_i.
$$

The twice-integrated switching function is nonnegative with integral $T^3/32$. A sharp declaration of $M$ is unchanged in strength by a global sign flip, because its mark simply changes sign. It removes the corresponding off-diagonal term with no phase available to refocus.

For a deliberately coherent stress case, take a 3-MHz initial shift on each cell, a 6-GHz qubit frequency and the published recombination law $f(t)=f(0)/(1+t/t_{\rm rec})$ with $t_{\rm rec}=(88\,\mathrm{ns})(0.77)f_q/|f(0)|$. At age 75 µs and hold $T=750$ ns, the aligned phase is about 545 rad without refocusing, 0.485 rad with one ideal flip and 0.000431 rad with two. This is a calculated stress case with all 60 shifts aligned. Pulse errors, fast jitter, energy loss and the first impact transient are outside that model. The published dephasing recovery and separate relaxation measurements can be used to calibrate those effects on the intended apparatus. [Burst spectrum and quasiparticle recovery](https://doi.org/10.1103/1bl4-b2f7)

A direct comparison would use independently tagged radiation events, aligned and balanced superpositions, and two-pulse refocusing, with the prepare-and-reverse baseline measured for each pattern. The key observable is the phase recovered after the hold. Reading local energies alone can miss the entire collective process. If a hypothesized objective event erases an aligned logical bit, an independently protected reference gives an additional test of whether the original coherence was lost. Preparation and phase-sensitive verification of 60-qubit collective states have already been demonstrated on a different superconducting processor. [Collective-state control](https://doi.org/10.1038/s41467-024-53140-5)

Run `python collective_burst_selection_check.py willow-phase-bursts.pdf` with PyMuPDF, NumPy and SciPy. The checker reads the publisher's vector trace, tests the missing-cycle bound, checks 80 random record partitions and verifies the recovery integrals. [APS published PDF](https://physics.aps.org/featured-article-pdf/10.1103/1bl4-b2f7)
