# Do many readable copies make the choice, and can a phase scan time it?

**Result.** Trapped-ion data rule out compulsory sharp selection from producing 31 quantum records of one result in the tested 32-ion circuit. From all 1,600 parity shots, the finite-run upper bound on such selection is 34.1% at one-sided 99% confidence under an ideal equatorial analyzer. An independent superconducting result shows coherence after the preparation of two complementary 60-qubit words. Its full phase sweep isolates the relevant Fourier component. A different, narrow scan used to follow 36-qubit dynamics cannot isolate the exact component that tells us whether coherence survived a proposed selection interval. A full-circle scan can make that distinction.

## 1. Count every shot after a controlled copying process

[Moses et al.](https://arxiv.org/abs/2305.03828) initialized a seed ion and used a tree of controlled-NOT gates so that, in the ideal circuit, each of the other ions would read the same bit as that seed in the computational basis. Their [archive](https://github.com/Quantinuum/quantinuum-hardware-h2-benchmark/tree/d422a716977899d7d6603c9efadb44e89e495125/ghz) provides the submitted circuits and the measured bitstrings. On all stored unitary parity circuits, the logged OpenQASM places \(N-1\) copying gates before the equatorial analyzer. There is no intermediate measurement in that circuit. The readable records are quantum states in the device. Their ability to carry a classical bit in a later measurement does not imply that the apparatus exported that bit earlier. The adaptive circuit uses intermediate measurements and is a separate comparison.

For analysis phase \(\theta_k=k\pi/N\), take the score \(B=(-1)^k(-1)^{n_1}\), where \(n_1\) is the number of ones in the final bitstring. The average over equal numbers of shots at each phase is the signed parity contrast \(C\). For a fixed input density matrix and ideal analyzer, the phase average gives \(\langle 0^N|\rho|1^N\rangle+\langle 1^N|\rho|0^N\rangle\). This is their standard GHZ fidelity analysis. The sharper test for a selected shot uses the fact that the expectation of \(B\) is zero at each angle if any measured site is in a definite computational basis state and factorized from the others. A classical mixture of such states also has zero expectation. The other sites may have arbitrary correlations or coherence. This particular null therefore does not need an identical preparation at every angle.

| Preparation | All-zero, all-one in \(Z\) shots | Positive signed parity | \(C\) | Reported-method fidelity | 99% upper bound on selected fraction |
| --- | ---: | ---: | ---: | ---: | ---: |
| 20 ions, unitary | 457, 457 of 1000 | 903 of 1000 | 0.8060 | 0.8600 | 29.00% |
| 26 ions, unitary | 613, 541 of 1300 | 1150 of 1300 | 0.7692 | 0.8285 | 31.49% |
| 32 ions, unitary | 724, 710 of 1600 | 1388 of 1600 | 0.7350 | 0.8156 | 34.09% |
| 32 ions, adaptive | 716, 667 of 1600 | 1290 of 1600 | 0.6125 | 0.7384 | 46.34% |

The [reproduction script](many_records_phase_check.py) reads the raw bitstrings with no run rejection or readout correction. Each confidence bound is a separate calculation. To see the bound, let \(J_i\) indicate that a sharp event has left at least one measured record in a definite basis state before the parity analyzer on shot \(i\). Condition before measuring on the earlier data, the current preparation, the analysis setting and \(J_i\). A calibrated upper bound \(b\) on the mean signed parity of selected inputs gives
\[
\mathbb E[B_i\mid\mathcal F_i^-]\le 1-(1-b)J_i .
\]
A conditional Hoeffding bound for \(B_i\in[-1,1]\) permits arbitrary history dependence in the shot preparation and timing. The realized fraction \(q=M^{-1}\sum_i J_i\) satisfies, except with probability \(\alpha\),
\[
q\le \min\!\left(1,\frac{1-C+\sqrt{2\log(1/\alpha)/M}}{1-b}\right).
\]
The table uses \(b=0\), the ideal equatorial parity analyzer. If the analyzer instead has \(b=0.02\) as a pre-established bound on false signed parity, the 32-ion unitary result gives 34.78%. The archive gives no independent worst-case calibration of \(b\) for the hypothesized states. The numerical confidence accounts for shot fluctuations under the stated measurement assumptions.

A simple physical trigger proposal assigns a fixed probability \(p\) of sharp selection to each new copy, conditional on no earlier event. In the ideal tree the subsequent copying gates preserve a computational-basis state. If the collapse leaves such a state and no intervening process regenerates coherence on it before analysis, survival through \(N-1\) new records is \((1-p)^{N-1}\). For \(b=0\), apply the same tail bound to the scores with conditional mean at most that survival probability, conditioning on the past before the current copying circuit. This gives \(p\le 1-[C-\sqrt{2\log(1/\alpha)/M}]_+^{1/(N-1)}\). The 32-ion unitary result gives \(p\le 1.34\%\) per new copy. This uses a common selection probability across copying steps. The analysis does not treat a compiled physical pulse with transient rotations as a computational-basis permutation at each instant. The late-record bound requires only that the postulated definite site persist to the analyzer.

## 2. Check a superconducting echo with 60 complementary outputs

[Bao et al.](https://doi.org/10.1038/s41467-024-53140-5) produced complementary words \(a=0101\ldots\) and \(b=1010\ldots\) across 60 transmons. The words have the same number of excitations and differ locally on every site. This checks a trigger based solely on the presence of many readable sites. It supplies no comparable macroscopic mass-displacement calibration.

Their phase probe rotates each site with a sign selected for the pattern. In units of the rotation angle the generator has nondegenerate extreme eigenvectors \(a,b\) whose eigenvalues differ by \(N\). A fixed spin flip may interchange the two words. Absorb it into the preparation or final effect. Write an arbitrary phase-independent two-outcome echo readout as \(0\le E\le I\). For \(R_\phi\) the phase rotation, the coefficient of order \(N\) in
\[
K(\phi)=\operatorname{tr}(E R_\phi\rho R_\phi^\dagger)
\]
is \(\rho_{ab}E_{ba}\), up to conjugation under the opposite Fourier convention. No other pair of states contributes at that order. Positivity of \(E\) and \(I-E\) implies \(|E_{ba}|\le 1/2\). Specifically it is bounded by the smaller of \(\sqrt{E_{aa}E_{bb}}\) and \(\sqrt{(1-E_{aa})(1-E_{bb})}\), which cannot both exceed \(1/2\). If fraction \(q\) of the preparations are fully dephased between these branches just before the first phase encoding, then \(|\rho_{ab}|\le(1-q)/2\) and \(|K_N|\le(1-q)/4\). This needs no assumption that the inverse gate implements the ideal projection with unit fidelity.

The [archived Fig. 1 data](https://doi.org/10.5281/zenodo.13785116) give 122 distinct equally spaced phases over the full circle. The populated harmonics run from \(-60\) to \(60\) in this model, so the 122-phase sum resolves the maximal order. Direct summation of the archived probabilities gives \(|K_{60}|=0.07425535\), compared with the stored average \(0.07425631\). This gives the point bound \(q\le70.30\%\) if the processed probabilities represent a fixed physical readout in this circuit. The authors describe readout corrections for this dataset. The bound treats the published corrected signal as that probability estimate. It is not an all-shot confidence bound and does not independently certify the readout correction.

## 3. The published timing scan has a different phase interval

The same superconducting study used two phase encodings around a programmable waiting interval on a 36-qubit processor. After accounting for the fixed echo pulses, the relevant harmonic can be represented by using the same rotation twice around a phase-independent channel \(\mathcal M\):
\[
K'(\phi)=\operatorname{tr}\!\left[E R_\phi\,\mathcal M(R_\phi\rho R_\phi^\dagger)\,R_\phi^\dagger\right].
\]
An opposite phase convention just interchanges which transfer element is selected. The true order-\(2N\) coefficient on the full circle is
\[
c_{2N}=\rho_{ab}E_{ba}\,m,\qquad
m=\langle a|\mathcal M(|a\rangle\langle b|)|b\rangle .
\tag{1}
\]
It requires extreme coherence before and after the interval because only \(N+N=2N\) reaches the desired order. With an identity-channel reference, unchanged preparation and readout, and a nonzero reference coefficient, the amplitude ratio isolates \(|m|\).

A channel that first measures some classical information and then prepares a quantum output has \(\mathcal M(X)=\sum_j \operatorname{tr}(M_jX)\sigma_j\), with \(\sum_jM_j=I\). It satisfies
\[
|m|\le\sum_j |(M_j)_{ba}|\,|(\sigma_j)_{ab}|
 \le \frac12\sum_j\sqrt{(M_j)_{aa}(M_j)_{bb}}\le\frac12 .
\tag{2}
\]
An \(X\)-basis measurement and re-preparation within the two-word subspace saturates the bound. A complete sharp selection can fall in this class even if later control gates create new coherent states from the classical result. An unrestricted quantum channel has \(|m|\le1\), by a Kraus-operator Cauchy–Schwarz bound on the two diagonal matrix elements. Thus if the wait channel is a fixed mixture with fraction \(q\) of classical selection channels of this kind, \(|m|\le1-q/2\). This tests whether quantum phase can survive through the interval even when only the input and output of the interval can be controlled. It assumes the channel and its mixture are independent of the phase choices except through the prepared state.

**The published short-window coefficient cannot be substituted into (1).** The supplementary timing method samples \(-\pi/N\le\phi<\pi/N\), not the full circle. Both [the published supplement, Eq. S35](https://arxiv.org/pdf/2401.08284#page=27) and the phase points in the Fig. 2 archive give that interval, with an extra plotted endpoint dropped for the Fourier sum. Writing \(x=N\phi\), harmonic \(\cos(2(N-2)\phi)\) looks like \(\cos(2(1-2/N)x)\). It is almost parallel to \(\cos(2x)\) on a single scan over \(-\pi\le x<\pi\). For the 30 distinct archived phases with \(N=36\), the nearby order 68 has 95.33% of the short-scan response of order 72 at equal cosine amplitude. The order-68 response to the full-circle order-72 sum is zero. This is leakage from a nearby frequency, even in a noiseless experiment with the published phase grid. In a verified two-word subspace, the allowed harmonics are multiples of \(N\) and the short interval suffices for the target coefficient. The narrow scan alone cannot verify that restriction.

A calculation with the actual grid illustrates the consequence. Use two disjoint pairs of computational words. The target pair has charge gap 36. Construct the other by flipping one site of \(a\) and a different site of \(b\), giving charge gap 34. Prepare their respective plus states with weights \(w,1-w\). Use the fixed rank-one readout onto \(\sqrt w|+\rangle_{36}+\sqrt{1-w}|-\rangle_{34}\). With no operation between the two encodings the short-window coefficient is a difference of the two phase contributions. For the wait arm, use a classical measure-and-prepare channel that measures the \(X\) basis of each pair separately, re-prepares the measured state on the target pair and reverses its sign label on the other. Mix this channel with a computational-basis measurement and re-preparation. With \(w=0.72799524\) and the first channel weighted by \(0.86236908\), the two short-scan magnitudes are \(0.11486064\) and \(0.06473283\). Those match the archive's zero- and two-cycle Fig. 3 numbers to displayed precision, even though the entire constructed wait channel measures and re-prepares. Its true full-circle ratio is about \(0.4312\), below the classical bound. This example matches the two summary coefficients. It is not a fit to the full phase curves, the device's population calibrations, or its multicycle dynamics.

As numerical checks, the public Fig. 2 phase curves reproduce the two short-scan magnitudes within \(7\times10^{-7}\) of the Fig. 3 values. For 96 seeded physical measure-and-prepare channels, a separate full-circle sum agreed with (1) to \(3.1\times10^{-16}\) in absolute coefficient. The projective \(X\) control attains \(1/2\) in (2), while the example above reproduces the narrow-scan numbers on the archived grid.

## 4. Measure the timing of a proposed event

A follow-up would keep the same branch states and interleave zero-wait and finite-wait trials with 145 equally spaced phases over the full circle for 36 qubits. This is \(4N+1\) phases for harmonics from \(-2N\) to \(2N\). Estimate the ratio in (1) using both quadratures of the complex coefficient and confidence intervals for both arms. A calibration arm with deliberately inserted complete dephasing checks whether any ordinary control or phase-dependent readout leaks into the target channel. Independent random phases for the two encodings would also resolve the \((N,N)\) component and permit a separate measurement of the opposite transfer direction. Definite-input runs can independently check how many sites predicted the candidate record during the same hold. The wait runs must use a block whose physical settings and noise distribution are unchanged when the phase labels change.

If the full-grid ratio has a lower confidence limit \(r>1/2\), a process that converts all inputs to classical records during that interval cannot explain the measured phase transfer. If the model is a mixture as above, \(q\le2(1-r)\). The late protected-reference echo in the [detector-avalanche test](finite-region-detector-echo.md) measures a related constraint with an independently held reference and a controlled reversal. Both give ways to reject a proposed sharp trigger at a specified stage. The present evidence rules out making a compulsory choice merely because many local records are readable in these devices. An actual outcome process would have to specify an additional physical condition, and reproduce coherence on the tested side of that condition.
