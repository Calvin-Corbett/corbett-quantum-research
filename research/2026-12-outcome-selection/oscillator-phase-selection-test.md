# Can a moving detector still choose the original path?

16 December 2026 · [Finite-range click law](finite-range-click-boundary-wait.md) · [Moving-pointer localization](moving-pointer-localization-tails.md) · [Protected-reference erasure](gravity-record-erasure-test.md)

An instantaneous position click can carry exactly zero information about the original path, even when the original wave packets were perfectly separated. This happens after one quarter of a harmonic trap period for two translated copies of the same packet. A finite-range click coupled to a quadrature that tracks the trap can still select the original path at its first event. The difference identifies what a proposed outcome mechanism would have to sense. The quantitative false-click cost of phase mismatch provides an independent control.

## Two candidates at the same oscillator phase

Use a one-dimensional oscillator of mass \(M\) and frequency \(\omega\), with \(U_t=e^{-iHt/\hbar}\). Prepare two orthogonal real packets \(\psi_0,\psi_1\) obtained by translating a common compact profile to different positions with equal mean momentum. The branch label refers to the initial preparation. The profiles stay orthogonal under the common oscillator evolution. A Poisson clock of rate \(\lambda\) proposes a hit at time \(t\), and the real profile \(f\) is normalized in square norm and supported on \([-w,w]\). There are two jump operators for comparison:

\[
L_b^{\rm pos}=f(Q-b),\qquad
L_b^{\rm track}(t)=U_t f(Q-b)U_t^\dagger=f(Q_t-b),\qquad
Q_t=Q\cos\omega t-\frac{P}{M\omega}\sin\omega t . \tag{1}
\]

The operators act diagonally in their respective measured observables, and \(\int L_b^\dagger L_b\,db=I\) for both. If a hit is actual, it selects one mark with density \(\|L_b\psi\|^2\), updates the state by the normalized \(L_b\) action, and writes \(b\) into a stable record. The clock and the objective update are supplied as assumptions. Harmonic evolution specifies the quadrature in the second candidate. Harmonic rotation and rotated quadratures are standard. [Mancini, Man’ko and Tombesi](https://arxiv.org/abs/quant-ph/9609026) · [Ghirardi, Rimini and Weber](https://doi.org/10.1103/PhysRevD.34.470).

## Which observable preserves the original choice?

For the tracking rule, \(L_b^{\rm track}(t)U_t\psi_j=U_t f(Q-b)\psi_j\). Thus the distributions on held inputs exactly equal those of the compact stationary detector, for every oscillator phase. If the packet supports in the original coordinate are separated by more than \(2w\), their mark supports are disjoint. Every first hit then selects exactly one original branch. The first-hit time is exponential of rate \(\lambda\) and independent of the input weights. For an initial superposition with weights \(p_j\), the probability of exact label \(j\) by \(T\) is \(p_j(1-e^{-\lambda T})\), and the record can store the label by checking which mark interval contains \(b\).

For the position rule, a first contact at \(t=\pi/(2\omega)\) sees the Fourier transforms of the initial packets, up to a common scale and phase. Translation multiplies a Fourier transform by a phase. The two position densities and hence the two hit-mark densities are identical at this quarter period. Under equal priors, the best guess from that single mark is therefore **50%**. In a calibration with definite path inputs, the tracking law has disjoint mark supports and hence **100%** identification. Every trial here has one scheduled pulse at the comparison phase. This comparison concerns that pulse, rather than the full stream of marks at other phases.

At any generic oscillator phase with \(\sin\omega t\ne0\), a compact prepared packet has an analytic propagated amplitude up to a phase, by the Mehler kernel. A finite-range position mark with nonzero support has positive likelihood from either prepared path. An exact original label from that mark is therefore unavailable, even when a good approximate label can be inferred. The existing moving-pointer proof extends this result to any finite sequence of such position marks at generic phase gaps. The half-period recurrence is exceptional and occurs with probability zero for an unsynchronized Poisson clock. [Moving-pointer proof](moving-pointer-localization-tails.md) · [Hegerfeldt, instantaneous spreading](https://arxiv.org/abs/quant-ph/9809030).

The needed interaction in (1) is different at a generic phase. In particular, on a common differentiable domain,

\[
[f(Q_t-b),Q]=\frac{i\hbar\sin\omega t}{M\omega}\,f'(Q_t-b).
\tag{2}
\]

An instantaneous jump supplied solely by a position-diagonal mass-density coupling commutes with \(Q\). It cannot supply (2) when the right side is nonzero. The tracking operation can be engineered by rotating back, coupling the compact position probe, and restoring the rotation. A fundamental gravity hypothesis would need a synchronized quadrature coupling, or dynamics that produce the same action through motion and memory. The phase comes from the oscillator and control. Equation (1) does not derive that phase reference or the objective jump from gravity.

## Calibrate false marks from a known phase offset

If the device tracks phase \(\omega t-\delta\) instead of \(\omega t\), conjugating to the intended original frame leaves the source propagated by oscillator angle \(\delta\) before applying the fixed response. A nonzero offset away from recurrences restores the position tails. For a deliberate fixed spatial test of the wrong branch, in oscillator length units of \(\sqrt{\hbar/(M\omega)}\) let the wrong packet be \(\psi(y)=\sqrt2\cos[\pi(y+0.8)]\) on \([-1.3,-0.3]\), zero elsewhere. Use the compact test weight \(W(x)=\cos^2[\pi(x-0.8)/0.4]\) on \([0.6,1.0]\), zero elsewhere. This tests a single binary window of the detector. It is a probability on the wrong definite preparation, without dividing by the total frequency of clicks.

For small angle \(\delta\), the Mehler kernel factors into the free kernel at dimensionless propagation parameter \(\sin\delta\) and phase multipliers on the input and output. The input phase multiplier does not change the magnitudes of the first nonzero endpoint derivatives. The short-time leakage calculation for separated windows therefore gives

\[
\int W(x)|U_{\delta/\omega}\psi(x)|^2dx
\sim \pi|\delta|^3\int W(x)\left[\frac{1}{(x+1.3)^4}+\frac{1}{(x+0.3)^4}\right]\,dx . \tag{3}
\]

The factor \(\pi\) uses \(|\psi'(y_{\rm edge})|^2=2\pi^2\). The contribution that interferes between the two endpoints averages out at leading order over this fixed window. The coefficient is **0.48108**. At a phase error of \(0.01\) radians the direct Mehler integral gives a false-click probability of **\(4.815\times10^{-7}\)**. This is a theoretical example with a compact packet, a finite spatial gap and a calibrated timing error. It makes no estimate of the tails of a real trap or detector. [Granot and Marchewka, edge propagation](https://arxiv.org/abs/quant-ph/0508089) · [Leakage derivation](moving-pointer-localization-tails.md).

## Test the physical event separately from the quadrature

Use definite inputs to compare the two receivers at the quarter period, then prepare the source paths entangled with an isolated reference. A coherent pointer can make the same marks as the tracking receiver if read. In a matched run, keep its output unread and undo the entire coupling. The ideal coherent apparatus recovers the original Bell pair. If the tracking hit was already actual and exclusive, the source and its accessible apparatus are separable from the reference after the hit. Their Bell fidelity cannot exceed one half under deterministic local recovery, even with the mark known. For a guaranteed comparison pulse these predictions are **100%** and **at most 50%**. For an independent first-hit clock over a hold \(T\), the all-trial upper bound for the objective candidate is \([1+e^{-\lambda T}]/2\), counting the no-hit histories.

Interleave no-coupling runs, independently calibrated phase offsets, and deliberate loss or recovery of the pointer output. Calibrate absolute false-mark probabilities on both definite preparations at each phase. For the gravity version, also bound ordinary motion and force-probe leakage using matched force-off controls. The same mark statistics can come from a regular rotated-quadrature measurement. The protected reversal tests whether an irreversible selection happened before that readout. This gravity experiment remains a proposal. [Protected-reference control](gravity-record-erasure-test.md).

The [checker](oscillator_phase_selection_test_check.py) verifies the quarter-period equality and the separated tracking windows, checks the leakage coefficient and the direct Mehler prediction, and verifies the ideal reference-fidelity bound.
