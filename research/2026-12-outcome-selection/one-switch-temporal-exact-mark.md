# Can a detector get an exact path from two photons when the phase changes once?

15 December 2026 · [Telegraph-phase obstruction](coherent-phase-switch-no-exact-click.md) · [Timed-photon comparison](switching-phase-count-error.md) · [Protected-reference echo](noise-routing-threshold-echo.md)

A hard limit of one phase switch during a pulse changes the detector problem. Two individually timestamped photons still cannot give an exact path. A joint receiver can do so with two photons by interfering amplitudes for different pairs of emission windows. The receiver never needs the switch time or its sign. The result supplies an explicit detector mark and a separate reversal test for an irreversible choice at that mark.

## The preparation change that makes the difference

The two fixed source paths \(j=\pm1\) write the sign into a coherent optical signal. An unobserved relative phase bit \(b(t)=\pm1\) gives instantaneous signal phase \(z(t)=j e^{i\delta b(t)}\), with \(0<\delta<\pi/2\). Write \(c=\cos\delta\) and \(u=\sin\delta\). Impose at most one change of \(b\) in the exposure. A hard minimum dwell time longer than the exposure would suffice, or a programmed controller could allow just one transition. Both starting signs and one-switch histories at any time have positive weight in their respective neighborhoods. The switches are between the two specified phase values in this ideal optical model. The result applies to this support condition. A finite mean residence time alone permits multiple transitions and gives the [common-support obstruction](coherent-phase-switch-no-exact-click.md).

At any two distinct arrival times, all four endpoint bit pairs are possible: unchanged with either initial sign, or changed in either direction. Use a reference envelope overlapping the signal in all three collection windows. At each recorded time the two internal photon states of either path span its two-dimensional signal-reference space. Both two-photon branch mixtures therefore have full support after recording the arrival times. A receiver restricted to those photon qubits cannot give a zero-error label. The collective receiver below instead preserves coherence between occupations of different time windows. It uses one finite reference mode and no externally supplied phase tag. The common optical phase is averaged over the whole pulse, which is equivalent to restricting the detector to number-conserving operations.

## A temporal identity that a conclusive effect can read

Take three ordered nonoverlapping time windows. In each window collect the normalized signal mode proportional to the known pulse envelope there. Let \(z_i\) be the weighted average of \(z(t)\) in window \(i\), using the normalized pulse-intensity weights. For any ordered \(t_1,t_2,t_3\) taken from the three windows, a history with at most one switch gives
\[
(z(t_1)-z(t_2))(z(t_2)-z(t_3))=0,\qquad
z(t_2)^2-2jc\,z(t_2)+1=0.
\]
Eliminate \(z(t_2)^2\) and average independently over the three times. This yields
\[
z_1z_2+z_2z_3-z_1z_3=2jc z_2-1.
\tag{1}
\]
This averaging handles an unknown switch anywhere inside a collection window. Each product involves distinct windows. In particular it does not replace a time-averaged square by the square of a time average. Also \(z_2=j(c+iu\,\overline b_2)\), so \(|z_2|\ge c>0\).

The collected signal amplitudes are \(\sqrt{\mu_i}z_i\) with positive \(\mu_i\), and the reference amplitude is \(\sqrt R\) with \(R>0\), all up to the same global phase. Let \(|i,k\rangle\) for distinct indices denote the normalized occupation with one photon in each mode, and \(|r,r\rangle\) the normalized two-reference-photon occupation. In the total-two-photon block define unnormalized effect vectors
\[
|W_\pm\rangle =
\frac{|1,2\rangle}{\sqrt{\mu_1\mu_2}}+
\frac{|2,3\rangle}{\sqrt{\mu_2\mu_3}}-
\frac{|1,3\rangle}{\sqrt{\mu_1\mu_3}}
\ \pm\frac{2c\,|r,2\rangle}{\sqrt{R\mu_2}}+
\frac{\sqrt2}{R}|r,r\rangle .
\]
In this expression the \(\pm\) sign applies only to the one-reference, one-signal contribution. Their amplitudes on the incoming two-photon component are proportional to
\[
P_\pm=z_1z_2+z_2z_3-z_1z_3\pm2c z_2+1=2c(j\pm1)z_2 .
\]
Thus the plus effect is dark for a negative path, and the minus effect is dark for a positive path. A click in one of these effects supplies an exact label. Let
\[
A=\frac1{\mu_1\mu_2}+\frac1{\mu_2\mu_3}+\frac1{\mu_1\mu_3}+\frac{2}{R^2},
\qquad B=\frac{4c^2}{R\mu_2}.
\]
The two effects \(E_\pm=|W_\pm\rangle\langle W_\pm|/[2\max(A,B)]\) sum to at most the identity. The common component and the component whose sign is reversed are orthogonal, so the largest eigenvalue of the sum before scaling is \(2\max(A,B)\). A third result completes the measurement. This is a joint number-conserving instrument on a finite photon-number block, with an isometry to orthogonal conclusive and inconclusive registers.

For the four collected modes this is optimal at equal priors, with equal success probabilities. In the two-photon sector an effect ket is represented by a polynomial of degree at most two in the three \(z_i\). Restricted to the possible phase histories of the wrong branch, it must vanish on the six edges obtained by allowing a switch at any point in one of the three windows. The coefficient of each \(z_i^2\) is zero, since an edge in that direction varies over a segment of nonzero length. The polynomial is then multilinear of degree at most two. Its vertex values on the two-point cube have one linear constraint, from the absence of the cubic term. Setting six allowed vertex values to zero leaves a one-dimensional null space, since the remaining two vertices have opposite parity. Equation (1) spans that space. The two conclusive effects can therefore only use the two kets above. Symmetrizing the effects under sign exchange and saturating \(E_++E_-\le I\) gives the optimum. This uses full support on the allowed edges. In the one-photon sector even the complete field has common support: differences of one-switch amplitudes span the active signal modes through interval indicator functions, and one original amplitude supplies the reference. Vacuum and the entire one-photon sector provide no exact label. [Mixed-state zero-error support criterion](https://arxiv.org/abs/quant-ph/0303071).

## Timing, yield and its dependence on the support assumption

The total mean collected photon number is \(\lambda=R+\sum_i\mu_i|z_i|^2\). With the phase history held fixed, the probability of the correct label in the specified two-photon receiver is
\[
q=\frac{8 e^{-\lambda}c^2 |z_2|^2}{\max(A,B)}.
\tag{2}
\]
It is the same on either definite path for every history. The other conclusive label has probability zero. If all four occupations are equal and the total incident mean is \(\lambda_0\), then \(q\ge e^{-\lambda_0}\lambda_0^2c^4/10\) on every valid history. At \(\lambda_0=1,\ \delta=\pi/4\), with one switch uniformly distributed through three equal flat windows, the mean exact yield is \(0.0177467\). With a held phase it is \(0.0183940\).

The receiver releases its mark after the three windows are collected and the joint test has run. The record contains the measured sign and the release time, which can be copied to a stable latch. A new pulse can be attempted after an inconclusive result using an independently prepared phase controller. With common per-pulse success \(Q\), the survival through \(m\) pulses is \((1-Q)^m\). On an arbitrary source superposition the eventual conclusive probabilities are its Born weights if the apparatus preserves the paths and pulses continue until a report. This timing follows from a specified local quantum instrument. A real irreversible projection at the mark is an extra dynamical assumption.

The wrong amplitude has a quantitative failure mode. For the opposite source path the integrand contributing to \(P_\pm\) before averaging is \((z(t_1)-z(t_2))(z(t_2)-z(t_3))\). It equals \(4u^2\) on an alternating endpoint triple and zero otherwise. If more than one switch can occur, the collected wrong amplitude is \(4u^2\) times the fraction of ordered triples showing that return. Its square, times \(e^{-\lambda}/[2\max(A,B)]\), gives the corresponding wrong probability. This provides a calibration for rare extra switches. Finite transition rise time and within-window loss have to be independently bounded in a hardware test. The calculation does not grant a zero-error detector when the noise support includes arbitrarily many switches.

## A protected experiment with the same source and phase preparation

Prepare an untouched reference entangled with the source. On calibration trials verify the hard one-switch bound, the coherent mode capture, the positive rates of the conclusive ports, and the wrong-branch probabilities. Compare a preserved-window receiver with a time-tagged receiver restricted to at most two photons. Choose the receiver setting after the signal has been written. For the reversal experiment keep the modulator, mode-routing and detector flags coherent, including any intermediate tags that would otherwise expose occupation times. Calibrate leakage into uncollected temporal modes and into the controller independently. A practical source can use programmable time bins and a controlled one-transition phase modulator. Coherent time-bin processing has been demonstrated. The specific joint conclusive effect and its full inverse remain an apparatus proposal. [Bouchard et al., time-bin photonic circuits](https://doi.org/10.1103/PhysRevLett.133.090601).

In the [direct inverse and ready-return test](noise-routing-threshold-echo.md), ordinary coherent dynamics predicts unit returned coherence when all writes can be undone. The model with a true sharp projection on the conclusive flags and the unresolved-subspace no-event update predicts \((1-Q)^2\) for the coherent-window receiver. In the two-photon time-tagged control there is no eligible exact mark. With the uniform-switch example the candidate predicts \(0.9648215\) in the coherent-window setting and unity in the control, assuming matched ordinary leakage. An objective event that acted before the receiver choice requires a different trigger. The experiment tests the specific mark-dependent hypothesis. No such irreversible outcome has been established by the calculation.

The [checker](one_switch_temporal_exact_mark_check.py) constructs the coherent effects, verifies their null spaces on one-switch histories and tests the numerical rates and extra-switch control.
