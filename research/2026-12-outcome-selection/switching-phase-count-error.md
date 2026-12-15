# Can a slowly switching phase still give a definitive detector click?

15 December 2026 · [Held-phase two-photon receiver](phase-memory-first-exact-click.md) · [Protected return test](noise-routing-threshold-echo.md)

Any positive switching rate removes strictly error-free reports from a finite sequence of time-tagged photons in this model. The two-count receiver can still report quickly. Some of those reports name the wrong path. A lag filter reduces the error at a calculable cost in waiting time, and even a joint two-photon receiver has a positive error floor at every positive lag. This separates an observed detector click from a proposed physical selection at that click.

## A finite phase memory with the same individual-photon calibration

The [previous receiver](phase-memory-first-exact-click.md) observes the sign \(j=\pm1\) encoded in the relative phase between a signal and a finite reference. Take equal flux in the two modes and condition on individual time-tagged photons, with the internal two-mode state left available for readout. The flux of total photons is \(\Lambda\), independent of the source path. Conditional on the phase bit \(b=\pm1\), each photon is in
\[
|v_{j,b}\rangle=(|r\rangle+j e^{ib\delta}|s\rangle)/\sqrt2,
\qquad 0<\delta<\pi/2.
\]
Replace the held unknown phase by a stationary symmetric random telegraph process with switching rate \(\kappa\) in each direction. Over a gap \(t\), the probability that the endpoint bit changed is \(w(t)=(1-e^{-2\kappa t})/2\), from the two-state rate equation. The single-photon ensemble and total count clock stay the same as for a held phase. The detector lacks access to the bit trajectory. [Machlup, telegraph-noise spectrum](https://doi.org/10.1063/1.1721637).

For any \(\kappa>0\) and any finite sequence of photons with strictly positive successive gaps, every bit string has positive probability. On either definite path the two states \(|v_{j,\pm}\rangle\) span one photon's two-dimensional space. Their products over all bit strings span the full space of that time-tagged record. Both branch density matrices are therefore positive definite there. No positive report effect can vanish on only one branch, even with coherent processing of all the available internal photon states and independent ancillas. Exact reports by any finite deadline have zero probability in this model. Photon times from a finite-rate Poisson arrival process have no coincidence atom. Accepting only sufficiently short gaps makes the error small while keeping it positive. The restriction to time-tagged photons is important. The argument does not cover coherent operations on unobserved temporal modes or an independently accessible copy of the phase process. [Mixed-state zero-error criterion](https://arxiv.org/abs/quant-ph/0303071).

## An error floor for every two-photon receiver at a given lag

Write \(c=\cos\delta,\ u=\sin\delta\), and \(\chi=e^{-2\kappa t}\). In the signal-reference qubit, use phase axes \(X,Y\) such that the Bloch vector of \(|v_{j,b}\rangle\) is \((jc,jbu,0)\). The two-photon branch states are
\[
\rho_j=\tfrac14[I+jc(X_1+X_2)+c^2X_1X_2+\chi u^2Y_1Y_2].
\]
For equal prior paths the best confidence of any report is determined by the extreme eigenvalues of
\((\rho_++\rho_-)^{-1/2}(\rho_+-\rho_-)(\rho_++\rho_-)^{-1/2}\).
This follows by maximizing the conditional label odds over positive effects. It allows a separate inconclusive result. In the basis of \(X_1,X_2\), the odd-parity block of the difference vanishes. In the even block the difference is \(cZ\), and the sum is \(\tfrac12[(1+c^2)I\pm\chi u^2X]\), where the sign depends on the basis convention. Sandwiching \(Z\) by the inverse square root divides it by the square root of the determinant of this sum. Thus even the most confident nonzero report has error at least
\[
\boxed{\quad
e_{\min}(t)=\frac12\left[1-
\frac{2c}{\sqrt{4c^2+(1-e^{-4\kappa t})u^4}}\right].
\quad}\tag{1}
\]
A sufficiently small effect along a generalized eigenvector attains this confidence. Pair it with the reflected effect to give both labels and an inconclusive outcome. Equation (1) is positive for \(t>0\), and its small-lag expansion is \(\kappa t\,u^4/(4c^2)+O(t^2)\). [Croke et al., maximum-confidence quantum measurements](https://arxiv.org/abs/quant-ph/0604026).

## First-report timing in the actual two-count circuit

Use the earlier balanced sequential receiver. The first photon eliminates one of the four phase possibilities. The second tests the other possibility of the same candidate path. Set \(C=c^2,\ D=u^4\). For an unchanged phase, a label is produced with probability \(C\), always correct on either definite path. For a phase bit that changed, the correct-label probability is \((1+C^2)/2\) and the wrong-label probability is \(D/2\). These follow by multiplying the single-photon exclusion probabilities \(|z-z_k|^2/4\) in the two possible orders. In particular the path sign is unchanged when the hidden phase flips, so eliminating two phases at different times no longer proves that path absent. At a gap \(t\) one obtains
\[
q_{\rm label}(t)=C+D w(t),\qquad q_{\rm wrong}(t)=D w(t)/2 .
\tag{2}
\]
The reported labels become more frequent as the phase switching becomes faster, although the additional labels include errors. The two-count circuit's short-lag error among labels is \(\kappa t D/(2C)+O(t^2)\), twice the leading optimal-confidence floor in (1).

Let a cycle use two successive photons, keep a label only if its lag is at most \(\Delta\), and start a new cycle after any failure. Even after a lag is rejected, finish consuming that pair. Each cycle starts with an exponential wait of rate \(\Lambda\), then an independent exponential gap \(G\) of the same rate. The phase continues through the restart. Since the probability of each type of result for a definite path depends only on the pair's internal lag and switch parity, the result-and-cycle-duration law is independent of the starting bit. This yields a renewal calculation for the first report. Set
\[
P_\Delta=1-e^{-\Lambda\Delta},\qquad
W_\Delta=\tfrac12\left[P_\Delta-
\frac{\Lambda}{\Lambda+2\kappa}(1-e^{-(\Lambda+2\kappa)\Delta})\right].
\]
Then the fraction accepted per cycle is \(A_\Delta=CP_\Delta+DW_\Delta\), its wrong fraction is \(DW_\Delta/2\), and with continued flux
\[
\mathbb E T_{\rm report}=\frac{2}{\Lambda A_\Delta},\qquad
\epsilon_\Delta=\frac{DW_\Delta}{2A_\Delta}.
\tag{3}
\]
For a deadline, the Laplace transform of the first-report time is \(A(z)/[1-(\Lambda/(\Lambda+z))^2+A(z)]\), with \(A(z)=\frac{\Lambda}{\Lambda+z}\int_0^\Delta \Lambda e^{-(\Lambda+z)t}[C+D w(t)]\,dt\) and \(z\ge0\). This conditions on completion of each two-photon cycle. A calibrated finite switching overhead would change the cycle law.

Among receivers that thin this circuit's labels using only the gap, the lag cutoff maximizes the report rate at a target mean error among accepted labels. Indeed the error \(D w(t)/[2(C+D w(t))]\) increases with \(t\). With the measure \(\Lambda e^{-\Lambda t} q_{\rm label}(t)dt\), moving acceptance from a larger gap to a smaller one at equal accepted mass reduces error. Thus the fastest permissible rule fills the lowest-error lags first. For small \(\Delta\), \(\epsilon_\Delta\sim\kappa D\Delta/(4C)\), and the optimum mean time in this thinning class grows as \(\kappa D/(2\Lambda^2C^2\epsilon_\Delta)\). This is a resource law for the specified detector and thinning rule.

For \(\delta=\pi/4\) and \(\kappa=\Lambda\), using every pair yields a report in mean time \(3.4286/\Lambda\) with \(7.14\%\) conditional error. The held phase has mean \(4/\Lambda\) and zero error in the same circuit. To get mean error down to \(1\%\) under switching, reject gaps exceeding \(0.08772/\Lambda\). The mean wait increases to \(46.68/\Lambda\).

On an input whose positive-path Born weight is \(p\), the eventual positive report frequency is \(p(1-\epsilon_\Delta)+(1-p)\epsilon_\Delta\). Thus identifying the recorded sign with an exact, repeatable path outcome fails both the definite-path calibration and the general Born frequencies for positive \(\kappa\). A model can separately postulate a source projection at report time, with path probabilities drawn from the conditional Born weights. In that case the observed sign remains a fallible report. This extra selection rule is not produced by the phase comparison.

## A reversal test of selection at a fallible report

The finite-time survival for the no-cutoff circuit can also be computed without a transform. Its transient states are waiting for the first photon, or waiting for the second photon with the phase respectively unchanged or changed since the first. The row generator is
\[
M=
\begin{pmatrix}
-\Lambda & \Lambda &0\\
\Lambda(1-C)&-\Lambda-\kappa&\kappa\\
\Lambda(1-C-D)&\kappa&-\Lambda-\kappa
\end{pmatrix}.
\]
Hence \(S(T)=(e^{MT}\mathbf1)_1\). For the example above at \(\Lambda T=2\), the held phase has report probability \(0.33486\). The switching phase has report probability \(0.37522\). A candidate instrument projects the source on reported events, preserves the noisy forward report probabilities, and assigns the surviving state to the still-unreported record subspace. It predicts normalized returned coherence \(S(T)^2\) in the [direct inverse and ready-return test](noise-routing-threshold-echo.md). These predictions are \(0.44242\) and \(0.39035\). Ordinary coherent processing gives unity in both settings if all its records can be reversed. The joint echo can take place in a common causal future. An instantaneous remote source update has an additional [no-signalling constraint](causal-exact-threshold-record.md).

The projection is an extra postulate, including when the public sign is wrong. The protocol keeps the phase modulator and the whole count circuit coherent, and uses the same source preparation and flux in both settings. Independently calibrate \(\kappa\) from phase correlations, verify wrong reports on definite-source trials, and bound ordinary leakage from the optical ports and phase controller. Uncollected ordinary path records can give a reduced echo without a new event law. The calculations concern this photon model, with measured phase tracking in optical receivers as a component precedent. The switching and protected-reference comparison with gravity remains prospective. [DiMario and Becerra, experimental phase tracking](https://arxiv.org/abs/2007.02796).

The [checker](switching_phase_count_error_check.py) compares the confidence floor with generalized eigenvalues of the four-state mixture, verifies the sequential effect probabilities, and cross-checks the clock and echo values.
