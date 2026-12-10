# Does the first detector click physically collapse the measured system?

**Result.** A finite detector can make one timed report per run and preserve the entire energy distribution across a sharp collapse of the source's outcome label. The candidate collapse leaves every forward click, clock reading, and Born frequency unchanged. It does remove coherence that would otherwise return when the detector is reversed. In a small instance, half the trials have clicked by the reversal time. The ordinary coherent prediction is then a recovered Bell fidelity of 1, while the sharp first-click law predicts \(3/4\). A different proposal, projecting the detector itself onto the newly occupied record site, predicts a separate return to ready.

An [extension to channel-dependent projection probabilities](no-event-filter-and-relativity.md) shows that this restored non-collapse branch is consistent with no signaling only when the cumulative sharp-event probability is equal across labels. Unequal probabilities require a null update.

## A finite detector that generates and times an actual event

The [autonomous timestamp construction](autonomous-click-timestamp.md) used a positive, infinitely extended Laguerre chain. To make an exact finite reversal, use \(A\ge1\) trigger channels and \(B\ge0\) clock channels, with \(L=A+B\). The layer number \(n\) counts transitions and ends at \(L\). Before a click, every transition has been a clock tick. The pending configuration at layer \(n\le B\) has two children. It takes a clock step with squared transition weight \((B-n)/(L-n)\), or enters a clicked chain with weight \(A/(L-n)\). The click writes the count \(m=n\). Its label \(j\) is the value of the source projector \(P_j\) controlling that sector of the Hamiltonian. A clicked chain has exactly one child at each subsequent layer, retaining the label and the time tag.

As before, let \(V_n\) map each parent to the weighted vector of its children in the next layer. Distinct parents have disjoint children and each vector has unit norm. The fixed diagonal is \(L\hbar\Omega/2\) on all layers, and the outward Hamiltonian block is
\[
H_{n+1,n}=-\frac{\hbar\Omega}{2}\sqrt{(n+1)(L-n)}\,V_n.
\]
This Hamiltonian is positive. Its quadratic form multiplied by \(2/(\hbar\Omega)\) is the sum of \(\|\sqrt{L-n}\,V_nu_n-\sqrt{n+1}\,u_{n+1}\|^2\) over \(n=0,\ldots,L-1\). In the one-dimensional radial subspace at each layer, generated from the initial ready root, its evolution is a spin rotation with neighboring couplings of the established perfect-transfer chain. Define \(\theta=\Omega t/2\) and \(z(t)=\sin^2\theta\). The radial amplitude at layer \(n\) is \(e^{-iL\theta}i^n\sqrt{\binom Ln}\sin^n\theta\cos^{L-n}\theta\). [Christandl et al., spin transfer chains](https://arxiv.org/abs/quant-ph/0309131)

To describe a run, use a single actual detector configuration and the minimal Bell current jump law. During \(0<t<\pi/\Omega\), every current points to a child. The total forward rate at layer \(n\) is \((L-n)\Omega\tan\theta\). At an occupied pending site the tick rate is \((B-n)\Omega\tan\theta\), and the rate of a label-\(j\) click is \(A\Omega\tan\theta\,\|P_j\psi\|^2\). The click rate summed over labels is independent of the clock count. Equivalently, until the first trigger every clock or trigger channel has the same independent single-flip hazard \(\Omega\tan\theta\). In particular,
\[
S(t)=\Pr(T>t)=[1-z(t)]^A,\qquad
M\mid(T=t)\sim\operatorname{Binomial}(B,z(t)).
\]
Every run clicks by the half rotation. The label follows the Born frequencies. The ordinary clock-time tag law is
\[
\Pr(T\le t,M=m)
=A\binom Bm B_{z(t)}(m+1,A+B-m),
\]
where \(B_x\) denotes the unregularized incomplete beta function. At finite \(B\) the clock tag has timing uncertainty. The Fisher information about \(t\) in the count is \(B\Omega^2\) away from the endpoints. [Dürr et al., stochastic jump law](https://arxiv.org/abs/quant-ph/0303056)

## An actual-label collapse that keeps the detector clock intact

The coherent law evolves the full wavefunction through every actual jump. Consider a genuine state change with the same initial event rule. When the first ready-to-clicked transition writes \(j\), project the **source** onto \(P_j\) and normalize the entire surviving branch. Keep the detector wavefunction within that source branch, including its amplitudes on pending and timing configurations. This is a sharp objective collapse of the measured variable, triggered by the actual detector event. It is an additional postulate.

After projection, Born occupation and current along the realized clicked chain are both scaled by \(1/\|P_j\psi\|^2\). Their quotient gives the same jump rates. The exact time tag and the rest of the forward history therefore agree in law with the coherent model. The energy distribution is common to all source sectors, since each starts at its ready root and has the identical radial Hamiltonian there. In either law the detector energy \(k\hbar\Omega\) has weight \(2^{-L}\binom Lk\). The source may be taken degenerate for this test. The jump preserves every moment of the energy spectral distribution of the stated source–detector wavefunction. This uses the specific matched-sector preparation. [Carroll and Lodman, energy changes in collapse](https://arxiv.org/abs/2101.11052)

The two laws also agree for every readout that leaves the existing detector configuration fixed. On a pending configuration the source's conditional state is the original state in both laws. At an actual clicked configuration in chain \(j\), it is already the normalized \(P_j\) component in both laws. Their difference becomes accessible when the Hamiltonian coherently couples those detector configurations again.

A sharp localization of the **detector's entry site** has a different effect. At the instant the clock stops with count \(m\), suppose the joint state is projected onto the newly occupied site at layer \(m+1\), then resumes the same Hamiltonian. That site has a direct edge back to pending with matrix element \(-\hbar\Omega\sqrt{A(m+1)}/2\). After a short delay \(\delta\), the probability of being back in the pending sector is
\[
\frac{A(m+1)}{4}(\Omega\delta)^2+O((\Omega\delta)^4).
\]
The coefficient has no phenomenological noise parameter. The probability follows both from unitary evolution from that localized state and from current-based equivariance launched at that site. Localizing the entry site produces a return under the original coupling. The energy-matched label-only collapse preserves the one-way current because the coherent amplitudes within its chosen branch survive.

## An unread echo and its predicted curve

Prepare the source and a protected reference in \((|00\rangle+|11\rangle)/\sqrt2\). Choose a hold \(t<\pi/\Omega\). In calibration trials read the detector at that time and count every pending result. In echo trials leave the label and clock register unread. Apply the layer parity pulse \(D|n\rangle=(-1)^n|n\rangle\), run the original Hamiltonian for the same duration \(t\), then apply \(D\) again. Since \(DHD=L\hbar\Omega I-H\), the sequence reverses the unitary evolution up to a global phase. The parity pulse itself can be generated by a nonnegative Hamiltonian proportional to the odd-layer projector. It has no configuration current.

The trajectory issue in the collapse variant needs a separate check. After a run has clicked, its actual configuration is correlated with its wavefunction update, so one cannot simply assume a new Born distribution at the reversal time. During the echo, all Bell currents reverse relative to the forward state at the corresponding elapsed time. On a clicked chain, both the current and occupation are scaled by the same factor as before. On a pending site reached on the way back, the only allowed moves are backwards along the pending chain. Their rates are independent of \(j\), because the pending amplitudes and couplings are identical across sectors. The two laws can therefore use exactly the same configuration paths during the echo. The coherent law returns the detector to the ready root with certainty by equivariance, so the collapse variant returns there as well. A fresh analyzer begins fully ready in both cases and can measure the remaining source–reference state.

With \(\xi=1\) for a projection on every first click, the recovered reference fidelity and phase correlation are
\[
F_{\mathrm{Bell}}(t)=1-\frac{\xi}{2}[1-S(t)],
\qquad
\langle X_S X_R\rangle_{\mathrm{echo}}(t)=1-\xi[1-S(t)] .
\]
Here \(\xi=0\) gives the coherent prediction, and a constant intermediate \(\xi\) models an independent probability of physical collapse on a click. With \(A=B=1\) each source eigenbranch needs only five detector configurations. At \(\Omega t=\pi/2\) its no-click probability is \(1/2\), so full first-click collapse gives fidelity \(3/4\). At that same setting the click-only experiment has the same joint output law for the two models. Reversible premeasurement and weak-measurement reversal have experimental precedents. The proposed test keeps all trials and compares the fidelity to the independently calibrated no-click curve. Leakage of a record into an uncontrolled degree of freedom can imitate the fidelity deficit and must be calibrated. [Katz et al., reversal of a partial measurement](https://arxiv.org/abs/0806.3547) · [Quantum measurement and reversal schemes](https://pmc.ncbi.nlm.nih.gov/articles/PMC7597356/)

If collapse is allowed to depend on clock count with probabilities \(\xi_m\), define \(D_{\rm loss}(t)=1-\langle X_S X_R\rangle_{\rm echo}(t)\). The normalized slope is
\[
\frac{\dot D_{\rm loss}(t)}{f_T(t)}
=\sum_{m=0}^B \xi_m\binom Bm z(t)^m[1-z(t)]^{B-m},
\qquad f_T(t)=-\dot S(t).
\]
The proof is to integrate each \(\xi_m\) against the exact time-tag law before differentiating. The calibrated delay curve can in principle identify the \(\xi_m\) because these \(B+1\) Bernstein polynomials are linearly independent. This identification uses the assumed count-dependent model and an exact curve. If an unrestricted collapse law also depends on time, the normalized slope determines only its probability averaged over the clock count at that time.

**Checks.** Run `python finite_detector_collapse_check.py` with NumPy and SciPy. Six graph sizes and 36 forward/reverse evolutions tested the energy histogram, clock law, current directions, return to ready, and the localized-entry short-time return. The largest difference for the audited forward current and clock probabilities was \(9.8\times10^{-16}\). Checked 99 timestamp probabilities by direct integration, 18 count-dependent echo derivatives, and three independent 200,000-trial samples of the equivalent token process. The comparison is a proposed experiment. The question of whether a real first click causes the extra projection remains open.
