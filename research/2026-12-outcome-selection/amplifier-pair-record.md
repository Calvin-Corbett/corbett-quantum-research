# Can amplified photon pairs make a detector outcome definite?

**Result.** A quantum-limited amplifier can create a large pulse while the added pair counts reveal only partial information about the input path. The first idler count gives the correct path with probability \(2/3\). Even an arbitrarily long idler record is limited to \(3/4\) average guessing accuracy in the matched model. Joint signal and idler counts can instead reveal the path exactly by a conserved photon-number difference. Published reversal of a physical pair amplifier excludes compulsory pair-number projection at the end of the first pulse in its tested regime.

## 1. The pairs an amplifier adds

Split one input excitation between arms \(A,B\). In each arm use a quantum-limited phase-preserving amplifier on a signal mode \(s\) and an initially empty auxiliary mode \(i\), the idler. In the stiff-pump model the two-mode squeeze unitary creates or removes one photon in each mode together. It preserves \(n_s-n_i\). Let \(G=\cosh^2 r\) be the intensity gain, \(\lambda=1-1/G\), and \(k\) the number of added pairs. With input signal number \(n=0\) or \(1\), the unitary produces a superposition of \(\lvert n+k,k\rangle\) with squared amplitudes
\[
P_0(k)=(1-\lambda)\lambda^k,\qquad
P_1(k)=(k+1)(1-\lambda)^2\lambda^k.
\tag{1}
\]
The ordinary noise and the stimulated contribution both produce a pair. Every idler count in one arm can occur on either input for \(G>1\). Tracing out the signal leaves diagonal idler states with the same support, so an idler-only measurement has no error-free label of the input arm. [Caves et al., quantum-limited amplifier dilation](https://arxiv.org/abs/1208.5174)

For two arms the idler likelihood ratio at counts \(k_A,k_B\) is \((k_A+1)/(k_B+1)\). This follows by dividing \(P_1(k_A)P_0(k_B)\) by \(P_0(k_A)P_1(k_B)\). For a continuous vacuum-idler realization with jump operators \(\sqrt{\gamma}\,a_A^\dagger,\sqrt{\gamma}\,a_B^\dagger\), the same ratio holds for the **entire timed count record**. The total instantaneous rate is \(\gamma(3+k_A+k_B)\) on either input path. The waiting factors cancel and the factors for the observed arm counts give the factorial ratio above. Define a count time by the chosen measurement of the idler output. No assertion about actual unobserved counts is required to derive the observed law.

At equal priors the inferred chance of input \(A\) is \((k_A+1)/(k_A+k_B+2)\). After the first \(A\) count it is \(2/3\). Conditioned on a total of \(n\) counts the probability of \(k_A=k\) on input \(A\) is \(2(k+1)/[(n+1)(n+2)]\); on input \(B\) reverse \(k\). The equal-prior mixture is exactly uniform on \(k=0,\ldots,n\). The posterior therefore approaches a uniform distribution on \([0,1]\) at large counts. The posterior is a bounded martingale, so it also converges pathwise. Its limiting value is strictly between the endpoints almost surely. The best average guess approaches \(3/4\). More counts do not supply a label that was absent from this output channel.

## 2. Where an exact record is available

For equal priors the best average accuracy is \((1+D)/2\), where \(D\) is the total variation distance between the two branch distributions. With matched collection efficiency \(\eta\) in each arm, the following values are exact for pure photon loss applied after the amplifier:
\[
D_{\rm signal}=\frac{\eta G}{1+2\eta(G-1)},\qquad
D_{\rm idler}=\frac{\eta(G-1)}{1+2\eta(G-1)} .
\tag{2}
\]
They are optimal even among arbitrary measurements of the respective two output modes, since the reduced states for the definite inputs commute. To obtain (2), thin the generating functions of (1) by replacing \(z\) with \(1-\eta+\eta z\); multiply the seeded signal generating function by the original input-photon factor \(z\) before the replacement. In each case the thinned unseeded law is geometric with mean \(\eta(G-1)\), and the ratio of the seeded to the unseeded law is affine in count. For independent geometric \(k,m\) with ratio \(\lambda_\eta\) one has \(\mathbb E|k-m|=2\lambda_\eta/(1-\lambda_\eta^2)\). Substitution gives the two distances. In particular gain improves the signal-only guess when \(\eta<1/2\) and degrades it when \(\eta>1/2\). For fixed nonzero \(\eta\) both accuracies approach \(3/4\) at high gain.

With perfect number resolution of both modes in each arm, \(n_s-n_i=1\) in the input arm and zero in the other. This gives an exact joint record on every trial. For \(G>1\), the possibilities under independent pure losses for **joint number counting** are:

| Access | When the count record proves a path | Probability of an exact declaration |
|---|---|---:|
| Perfect signal and idler | By the number difference in either arm | \(1\) |
| Perfect signal, idler efficiency \(\eta_i<1\) | A measured difference of zero proves that arm was empty | \(1/[G-(G-1)\eta_i]\) |
| Perfect idler, signal efficiency \(\eta_s<1\) | A measured difference of one proves that arm was occupied | \(\eta_s/[G-(G-1)\eta_s]^2\) |
| Both imperfect | Either input is compatible with every number record of positive probability | \(0\) |

For the second row, no idler is lost in the initially empty arm with probability \(\sum_kP_0(k)\eta_i^k\). Its difference is otherwise strictly positive, which can also occur in the input arm. For the third row, no signal is lost in the initially occupied arm with probability \(\sum_kP_1(k)\eta_s^{k+1}\). If both channels lose photons, a sufficiently large number of created pairs permits any recorded pair of finite counts for either input. The last row is a result for classical number records. Positivity of their count probabilities is not evidence about the support of a joint state read in a coherent basis.

## 3. Test whether the pairs were already counted by nature

With all four output modes retained coherently, inverse squeezing restores a logical Bell state with an untouched reference. Suppose instead that the two idler counts are physically committed to a classical archive, even when the experimenter chooses coherent inversion. A reversible transformation conditioned on the archive can at most restore reference coherence equal to the overlap of the two idler record distributions:
\[
B=\left[(1-\lambda)^{3/2}\sum_{k\ge0}\lambda^k\sqrt{k+1}\right]^2.
\]
For a fixed count record the conditional branch vectors are orthogonal and can be mapped to the input logical basis with matching receiver states. Summing their cross amplitudes attains the bound. \(B\) tends to \(\pi/4\) at large gain, by rescaling the sum to \(\int_0^\infty e^{-x}\sqrt{x}\,dx=\Gamma(3/2)\). This comparison tests a physical archive of the two arm counts. A common record of only the total added pairs has the same distribution on both paths and does not require losing logical coherence under a compatible recovery.

A second control does not require a seeded input. Start both modes of one amplifier in vacuum. Follow the first parametric pulse by its inverse. If the state entering the inverse has already been resolved into a definite pair number \(k\), the inverse itself leaves mean occupation per mode
\[
N_{\rm rev}(k)=(2G-1)k+G-1.
\tag{3}
\]
The number state has zero anomalous pair amplitude, so the pump cannot cancel the stimulated and spontaneous contributions as it does for a coherent superposition. For an observed mean \(M\) at the reversal setting, the fraction of trials having such a pair-number record by the end of the first pulse is at most \(M/(G-1)\) if the record can label zero pairs, and \(M/(3G-2)\) if the trigger requires at least one pair. This uses nonnegative occupation on all other trials and does not assume the trigger fraction is independent of pair number. A single projected state generated earlier in a same-axis pulse also obeys (3) with the gain accumulated at the projection time, provided the subsequent evolution is the matched coherent continuation and reversal. If events arbitrarily near zero gain are allowed, the experiment has little sensitivity to them.

## 4. An existing physical amplification and reversal

Linnemann et al. used resonant spin-changing collisions to create two side-mode atoms at a time, the matter-wave version of the photon-pair amplifier. Their first-stage calibration in Fig. 2 gives \(2.8\pm0.2\) atoms in the two modes combined, or about \(1.4\) pairs. Reversing the nonlinear interaction produces a dark fringe in the side-mode mean in Fig. 3. Their residual variance fit corresponds to \(0.65\pm0.05\) atoms per mode and the paper reports that this is consistent with the observed minimum. Using the central fitted residual as a proxy for the mean and the undepleted-pump calibration \(G-1\simeq1.4\), (3) gives a point bound of about \(46\%\) for arbitrary final pair-number records and \(13\%\) for records triggered by nonzero pair number. The calibrated geometric pair distribution would have a nonzero count on \(58\%\) of trials if read at that stage. The point comparison therefore excludes compulsory number selection on that entire cohort in this model. It is not a confidence reconstruction from raw shot counts. The optical experiment of Hudelist et al. independently demonstrates destructive interference of parametric gain with a coherent seed. [Linnemann et al., Figs. 2–3 and supplement](https://arxiv.org/pdf/1602.07505) [Hudelist et al.](https://www.nature.com/articles/ncomms4049)

The exact resonant finite-pump model in the reproduction allows the pump population to fall by two for every pair. Across the tested pump counts of 200–500 and first-pulse means of 1.3–1.5 pairs, the lowest output from any definitely occupied pair state was between 4.67 and 5.39 pairs after the matched inverse. This is a robustness calculation for the resonant conversion term, without the apparatus's residual detunings, losses, or detection noise. The detector-specific hypothesis that the seeded input is selected only when a later receiver commits to a path still needs the dual-arm reference test. The unseeded reversal shows directly why spontaneous pair creation alone cannot be assumed to have made a permanent number record in every run.

The [microwave noise-fringe analysis](microwave-pair-commitment.md) reads the pair amplitude from a two-mixer microwave experiment and evaluates both exact counts and binary thresholds.

The [reproduction](amplifier_pair_record_check.py) verifies 194 marginal-count, loss, continuum-history, squeeze and finite-pump cases.
