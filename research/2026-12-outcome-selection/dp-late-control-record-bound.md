# Can a path already be definite if a later echo restores it?

18 December 2026 · [Finite-band event clock](dp-finite-band-event-law.md) · [Exact records at multiple deadlines](causal-outcome-deadlines.md) · [Protected-reference erasure](gravity-record-erasure-test.md)

A late reversal can bound how often a system had already chosen a definite path, even if the proposed selection clock can adapt to the reversal. In the example below, uninterrupted-hold data allow an exact event in \(6.16\%\) of runs before a checkpoint. A later eight-segment reversal, with the same history up to the checkpoint, lowers that limit to \(0.00352\%\) for any causal mechanism reproducing the controlled finite-band channel. The argument also bounds the information in fuzzy early records.

## Put a shielded reference on an identical early history

Prepare two held paths \(S\) entangled with an isolated reference \(R\) in \((|+,+\rangle+|-,-\rangle)/\sqrt2\). Use the [flat finite-band model](dp-finite-band-event-law.md) with nominal white-noise loss rate \(\Gamma\), angular-frequency cutoff \(\Omega\), and source weight at spatial wave numbers where the temporal cutoff is \(\Omega\). The relative coupling history \(y(t)\) has value \(+1\) until \(t_0\). Use an independently chosen late setting, selected at \(t_0\), to finish the uninterrupted-hold test or apply a specified continuation. The candidate must give the same distribution of all actual records up to \(t_0\) in both arms. This is the causal assumption for a freely chosen late setting. Old records may guide future behavior and future hazards. The first interval's state and records are fixed by its past.

In the ideal Gaussian phase realization, the source coherence is \(e^{-D[y]}\) after restoring path labels and compensating deterministic phase. The exponent and all-trial protected Bell fidelity are

\[
Y(\omega)=\int y(t)e^{i\omega t}\,dt,\qquad
D[y]=\frac{\Gamma}{\pi}\int_0^\Omega |Y(\omega)|^2\,d\omega,
\qquad F[y]=\frac{1+e^{-D[y]}}2 .
\tag{1}
\]

There is no objective path selection in this realization. Each noise history supplies a phase unitary. The test uses the final reference state without observing the individual phase histories.

## Bound every causal early mark, including a clock that adapts later

Suppose an actual early event leaves the protected reference separable from the source and all degrees of freedom available for the later recovery. This is what an exact path projection onto the full accessible branch would do. Grant the later controller perfect knowledge of the selected label and any allowed local recovery. A state separable across the protected reference cannot be re-entangled by operations on the other side. Its fidelity with the target Bell state is at most \(1/2\). If the fraction of trials with such an event by \(t_0\) is \(q\), any later unconstrained all-trial fidelity obeys \(F\le1-q/2\). So a proposed causal law matching (1) for the chosen continuation must satisfy

\[
q(t_0)\le 1-e^{-D[y]} .
\tag{2}
\]

This bound does not identify a path in any one experiment. It rules out a specified fraction of already irreversible path choices, independently of the proposed hazard once the late setting arrives. It also applies if the event frequencies differ across the paths, with \(q\) the fraction under the balanced Bell preparation. A hidden variable that leaves the reference entangled with an accessible system is outside the event assumption. [Earlier experimental revival witness and its scope](quantum-memory-break.md) · [Xu et al., classical-environment entanglement revival](https://www.nature.com/articles/ncomms3851).

The same experiment can bound fuzzy early records. Let \(P_\pm(dy)\) be the distributions of their complete classical output on the two separately prepared paths, including silence. Assume the output is already classical and available to retain at \(t_0\), so granting it to the recovery is allowed without changing the claimed record mechanism. For each output value, the reference's diagonal probabilities are proportional to \(P_+(dy)\) and \(P_-(dy)\) under the ordinary linear instrument. Call the normalized probabilities \(r_+\) and \(r_-\). Fidelity cannot decrease when the source is traced out. Hence the largest possible joint Bell fidelity of that branch of the ensemble is bounded above by the fidelity of its reference state with \(I/2\), which is at most \((1+2\sqrt{r_+r_-})/2\). This last bound follows by maximizing the determinant for the given diagonal. Averaging the outputs gives

\[
2F-1\le B(P_+,P_-)
=\int \sqrt{dP_+\,dP_-}.
\tag{3}
\]

Any future action only on the source side leaves these conditional reference marginals fixed. The bound grants known classical record values and does not postselect on them. By Cauchy–Schwarz, the total variation distance \(\operatorname{TV}(P_+,P_-)\le\sqrt{1-B^2}\le\sqrt{1-(2F-1)^2}\) for \(F\ge1/2\). Thus a nearly perfect later echo excludes even a strongly informative permanent fuzzy record on the common early history. It does not exclude a coherent output that can later be erased.

## Produce the reversal with path swaps of fixed strength

Divide the interaction into slots of length \(t_0\). Start with one \(+\) slot. For each level of the sequence, follow the entire previous sequence by its sign-reversed copy. Level three is \(+,-,-,+,-,+,+,-\). Each continuation starts with the same fixed history and uses only a sign change of the path contrast. This is a concatenated pure-dephasing filter. Pulse concatenation is established for dynamical decoupling. Here the fixed first slot and the delayed setting turn the filter into a limit on actual records made earlier. [Khodjasteh and Lidar](https://doi.org/10.1103/PhysRevLett.95.180501).

Set \(x=\Omega t_0\). If \(Y_0\) is the single-slot transform, the level-\(n\) transform is \(Y_n=Y_0\prod_{j=0}^{n-1}(1-e^{i2^j\omega t_0})\). Using \(|Y_0|\le t_0\) and \(|1-e^{iu}|\le |u|\) in (1) gives a finite-control bound

\[
D_n\le\frac{\Gamma t_0}{\pi}\,
\frac{2^{n(n-1)}x^{2n+1}}{2n+1}.
\tag{4}
\]

This bound is useful when the full duration is not too large compared with the inverse width. It does not imply that increasing the level always improves finite-band recovery.

At \(x=0.2\) and \(\Gamma t_0=1\), the uninterrupted first-slot exponent is \(0.0635913\). The age-dependent sharp clock saturating the uninterrupted channel would already project with probability \(1-e^{-0.0635913}=0.0616116\), with labels in the Born proportions. Level three instead gives \(D_3=3.518225\times10^{-5}\) and \(F_3=0.9999824\). Even allowing arbitrary later changes to the selection dynamics, (2) bounds the early event fraction at \(3.51816\times10^{-5}\), about \(0.00352\%\). Equation (3) bounds the best balanced guess from any stable early classical path record at about \(50.42\%\) in this example. A later echo at that fidelity cannot be made compatible with the uninterrupted-fit clock's \(6.16\%\) early fraction by changing only what happens after \(t_0\). [Exact filter and integration checks](results/dp-late-control-record-bound.txt).

## State what stronger controls would establish

If the candidate also claims to match all real, arbitrarily strong smooth continuations in some nonempty time interval after \(t_0\), the corresponding ideal model gives a stronger result. Fourier transforms of those continuations are dense in the real Hilbert space of Hermitian-symmetric \(L^2\) functions on the compact noise band. To see this, an orthogonal band function would have an inverse Fourier transform vanishing throughout the continuation interval. It is entire because its frequency support is compact. Analytic uniqueness and Fourier uniqueness imply the band function is zero. Therefore a sequence of late controls can approximate the negative of the fixed prefix's transform over the band, making \(D[y]\) arbitrarily small. Equations (2) and (3) force \(q(t_0)=0\) and \(P_+=P_-\) under those assumptions. This ideal result uses arbitrarily strong controls and a perfectly compact spectrum.

A simple example of the required growing strength uses successive cells of amplitude \((-1)^j\binom nj\), beginning with the fixed \(+1\) cell. Its transform is \(Y_0(1-e^{i\omega t_0})^n\), so \(D\le(\Gamma t_0/\pi)x^{2n+1}/(2n+1)\). At fixed \(x<1\) this tends to zero, at the price of growing peak amplitude. The checker evaluates both this sequence and the bounded-swap version.

For an experiment use the bounded swaps, measure propagation and cancellation errors, and calibrate independently injected differential noise inside and outside the intended band. If the realized control differs from the ideal by an integrated absolute error \(\epsilon=\int |\delta y(t)|dt\), its in-band exponent has square root at most \(\sqrt{D_n}+\epsilon\sqrt{\Gamma\Omega/\pi}\) by the triangle inequality. Additional spectral weight must be measured separately. Measure the final reference on every trial of the late control, with no conditioning on a hidden outcome or a successful echo. A measured fidelity lower bound of \(0.99\) alone would constrain the early exact-event fraction to \(0.02\), below the illustrated clock's \(0.0616\). Claiming the tighter model limit would require much better calibration and precision. There is no gravitational data for this protocol. The calculation establishes a constraint any matching actual-event law must meet. It does not prescribe the physical interaction that eventually writes a lasting record.
