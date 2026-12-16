# Can a detector recover the original path using only position interactions?

16 December 2026 · [Oscillator-phase test](oscillator-phase-selection-test.md) · [Finite-range clicks](finite-range-click-boundary-wait.md) · [Protected-reference erasure](gravity-record-erasure-test.md)

Two opposite position interactions on the same retained pointer can measure the original path of a rotating oscillator. The pointer must also have a specific quadratic phase removed before its spatial record can be exact. A bound below shows that this correction is unavoidable for any pulse shape in the specified short time window. Ordinary coherent dynamics can supply the path information. A separate objective change at the latch remains necessary for the proposed selection law.

## One pointer remembers a pair of forces

Take the oscillator and two initially disjoint packets of the [phase test](oscillator-phase-selection-test.md), with mass \(M\) and frequency \(\omega\). An auxiliary pointer has coordinate \(Y\) and momentum \(P_m\). Assume \(P_m\) is conserved during the coupling and the measured output is \(Y\). Use a local source-position coupling in the oscillator interaction picture,

\[
H_I(t)=g(t)X(t)P_m,\qquad X(t)=Q\cos\omega t+\frac{P}{M\omega}\sin\omega t .
\tag{1}
\]

This models a detector that adds displacements from successive source-position interactions in the same memory. Changes of sign can be implemented in an engineered differential receiver. A calibrated force can also be transduced to this form by arranging the pointer quadrature addressed by the force. Equation (1) is an ideal bilinear interaction and makes no claim that an unmodified gravitational detector realizes it. Optomechanical work proposes two interactions with one retained optical field and has demonstrated optically pulsed position measurements. [Khosla et al., two interactions with the same field](https://arxiv.org/abs/1704.07032) · [Vanner et al., pulsed measurements](https://www.nature.com/articles/ncomms3295).

Write \(a=\int g(t)\cos\omega t\,dt\) and \(b=\int g(t)\sin\omega t\,dt\). All commutators of the generator at two times are proportional to \(P_m^2\), which commutes with the generator at every time. Time ordering terminates at the second Magnus term. [Blanes et al.](https://arxiv.org/abs/0810.5488).

\[
U_I=\exp\left[-\frac{i}{\hbar}\left(aQ+\frac{bP}{M\omega}\right)P_m\right]
     \exp\left[-\frac{i}{\hbar} S P_m^2\right],
\quad S=-\frac{1}{2M\omega}\int_{t>s}g(t)g(s)\sin[\omega(t-s)]\,ds\,dt . \tag{2}
\]

For two short pulses at \(\omega t=\pi/2\mp\delta\), with areas \(+\kappa\) and \(-\kappa\), equation (2) gives \(a=2\kappa\sin\delta\), \(b=0\), and \(S=\kappa^2\sin(2\delta)/(2M\omega)\). After compensating the pointer-only phase, the remaining unitary translates its coordinate by \(aQ\). In the laboratory at the end of the sequence, this measures the source quadrature that tracks the initial position. There is no need to stop or reverse the source between the two pulses. The same result for \(b=0\) holds for finite pulses with opposite reflected envelopes about the quarter period. Each interaction senses position at its own time. Keeping the same pointer makes the combined measurement sensitive to the original position.

## An exact bound on the pointer correction

Consider any real waveform supported between the angles \(\pi/2-\delta\) and \(\pi/2+\delta\), where \(0<\delta<\pi/2\). Use the centered angle \(u=\omega t-\pi/2\), and denote the signed interaction area by \(d\nu(u)=g(t)dt\). Define

\[
r(u)=\int_{-\delta}^{u}\cos v\,d\nu(v).
\]

The condition \(b=0\) says that the net signed integral is zero, so the cumulative integral returns to zero at the end. Integrating \(-\sin u\,d\nu(u)\) by parts gives \(a=\int_{-\delta}^{\delta}r(u)\sec^2u\,du\). To evaluate the double integral of (2), factor \(\sin(u-v)=\cos u\cos v(\tan u-\tan v)\) and insert \(\tan u-\tan v=\int_v^u\sec^2 z\,dz\). The accumulated weights on either side of \(z\) are \(r(z)\) and \(-r(z)\). Thus

\[
S=\frac{1}{2M\omega}\int_{-\delta}^{\delta}r(u)^2\sec^2u\,du
\ \ge\ \frac{a^2}{4M\omega\tan\delta}. \tag{3}
\]

The inequality is Cauchy–Schwarz with the same weight in the formula for \(a\). It is saturated by the two endpoint pulses, which keep \(r\) constant in the interior. Regular pulses approach this value in the short-pulse limit. For the same displacement scale, the correction grows as the window narrows. Free evolution of a positive-mass pointer adds another phase with the same sign. A known compensating operation on the pointer, or a precompensated initial state, can remove the net phase.

A single-signed sensitivity throughout this window has a second obstruction. Since \(\sin\omega t\ge\cos\delta\) and \(|\cos\omega t|\le\sin\delta\), it satisfies \(|b|\ge |a|\cot\delta\). The past position cannot be isolated by an instantaneous measurement or by short integration with a fixed coupling sign in this geometry. In a two-pulse implementation, changing the second area to \(-\kappa(1+\epsilon)\) leaves a rotated-quadrature error with \(\tan\phi=b/a=-(\epsilon/(2+\epsilon))\cot\delta\). At \(\delta=0.10\) radians and unit net displacement, the minimum \(S\) is **\(2.49166/(M\omega)\)** in the convention of (2). A **1%** opposite-pulse strength error rotates the measured quadrature by about **0.0495 radians**. Calibrate the integrated signs, time alignment, and pointer phase independently.

## What makes the eventual record definite?

In the corrected sequence, prepare the pointer in a normalized compact profile \(f(Y)\) of half-width \(w\). On a source eigenvalue \(x\) of original position, its state after both pulses is \(f(Y-ax)\). For an initial branch packet supported on \(I_j\), the final pointer support is the set \(aI_j+[-w,w]\). If these sets are disjoint, reading the pointer identifies one branch exactly. Its two probabilities are the initial Born weights. An actual event law can be specified by declaring that at the completed sequence the pointer undergoes the exclusive update with mark density \(\|f(y-aQ)\psi\|^2\) and that the mark is copied into a stable latch. A scheduled pulse pair then supplies the event time. Neither the first position interaction nor the second interaction alone implements this mark map. The operation in (2) derives the pointer correlations. The assertion of one actual selection still enters at the latch.

If the pointer starts compact and the nonzero \(S\) is left uncompensated, its profile at the readout is the free propagated compact state \(e^{-iSP_m^2/\hbar}f\). For \(S\ne0\) the profile has full spatial support, by the free kernel and analyticity. Thus the position readout alone has overlapping likelihoods even for the separated source inputs. The correction in (3) has a direct role in whether this proposed event is exclusive. The same coupling could yield a different result if the receiver could measure the corrected pointer quadrature instead of bare \(Y\). [Moving-pointer proof](moving-pointer-localization-tails.md) · [Hegerfeldt](https://arxiv.org/abs/quant-ph/9809030).

## Separate the force readout from real selection

Use held input calibrations to compare compensated, uncompensated, and same-sign pulse sequences. Measure both the pointer overlap and the false probability of each mark. For a possible gravitational receiver, first verify the sign reversal and constancy of \(P_m\) in the calibrated force transduction. Keep force-off and loss-injection controls and measure the ordinary leakage from storing the first output. These are conditions on a proposed experiment, and the gravity implementation remains unrun.

To test whether the completed pulse pair made one outcome actual, run the same coupling with the source entangled with an isolated reference. A run that reads the completed pointer calibrates the branch report. In the comparison arm, keep the pointer unread and invert all controlled interactions before a readout. The ideal coherent model recovers the Bell pair exactly. If an objective exclusive event already occurred at the completed latch, the joint accessible system is separable from the reference and deterministic local recovery has Bell fidelity at most one half. Keep all runs and independently control pointer loss. The timing of a putative event cannot be inferred from the normal branch report alone. [Protected-reference erasure](gravity-record-erasure-test.md).

The [checker](two_pulse_position_memory_selector_check.py) verifies the time-ordered transform, checks (3) for pulse trains and finite envelopes, and computes the phase-offset benchmark.
