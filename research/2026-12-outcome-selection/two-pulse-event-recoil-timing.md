# Can the recoil tell us when one path became definite?

16 December 2026 · [Two-pulse pointer memory](two-pulse-position-memory-selector.md) · [Compact position clicks](finite-range-click-boundary-wait.md) · [Protected-reference erasure](gravity-record-erasure-test.md)

Two candidate localization events can give exactly the same detector momentum noise while affecting the source in different ways. Undo the two-pulse measurement and inspect the source position together with the detector momentum. A hit between the pulses produces a definite correlation in their recoils. A hit on the completed, corrected pointer leaves the source position unchanged in the reversed frame. This distinguishes the timing of the two specified mechanisms. Ordinary force noise can reproduce either unread signature if it strikes the same pointer at the same time.

## Put an actual event at one of two stages

Use the [two-pulse selector](two-pulse-position-memory-selector.md) with source mass \(M\), frequency \(\omega\), and pointer pair \(Y,P_m\). The two position pulses at angles \(\pi/2-\delta\) and \(\pi/2+\delta\) have areas \(+\kappa,-\kappa\). The pointer phase is compensated after the second pulse. Use the original rotating frame for \(Q,P\); known ordinary free evolution and deterministic control are included in the inverse operation. The prefix up to the first pulse is \(U_e\), and the full corrected operation is \(U_l\). Their Heisenberg pointer coordinates in that frame are

\[
U_e^\dagger YU_e=Y+A_e Q+B_e P,\qquad
A_e=\kappa\sin\delta,\quad B_e=\frac{\kappa\cos\delta}{M\omega},
\qquad U_l^\dagger YU_l=Y+aQ,\quad a=2\kappa\sin\delta . \tag{1}
\]

At most one additional physical event occurs in a run in this candidate. It happens at the early cut with probability \(p_e\), the late cut with probability \(p_l\), or neither, independent of the input. At a hit the pointer is localized by the real normalized compact profile \(f(Y-b)\). A particular mark \(b\) is drawn with density \(\|f(Y-b)\Psi\|^2\), the conditional state is its normalized action on \(\Psi\), and the latch stores the mark. The hit probability, its location in the sequence and the objective update are supplied as physical premises. The paired forces supply the information on which the hit can act.

For a late-only hit, if the ready pointer has half-width \(w_p\) and the event profile has half-width \(w\), a source packet initially supported in \(I_j\) can give marks only in \(aI_j+[-(w_p+w),w_p+w]\). If the two mark intervals are disjoint, every late hit makes exactly one original path definite. Its label follows the original Born probabilities. An early-only hit measures a quadrature with \(B_e\ne0\). On a compact, nonzero source packet the quadrature density has full support in the sense that it gives positive weight on every open interval. This follows from the same Fourier argument as in the [oscillator-phase test](oscillator-phase-selection-test.md). Convolution with the ready pointer and the compact event profile keeps every finite mark interval possible on both branches. The early hit can localize the pointer and write a record. Its mark alone does not give an exact original-path label.

## The unread recoil is exact for the compact event

The unread localization channel multiplies the pointer density matrix in the \(Y\) representation by the autocorrelation of \(f\). Equivalently it is a classical mixture of momentum kicks \(e^{i\xi Y/\hbar}\), with density \(|\widetilde f(\xi)|^2\) for the unitarily normalized momentum transform. This is an identity of unread channels. No individual event has been assumed to be the random kick in the localized trajectory. Since \(f\) is real, the kick distribution is symmetric and centered. For \(f\in H^1\) its variance is

\[
D=\mathbb E[\xi^2]=\hbar^2\int |f'(y)|^2dy . \tag{2}
\]

The equivalence of position localization and unread momentum-transfer channels is established. Here it gives an exact calibration for a reversal that retains the **joint** source and detector recoil. [Vacchini](https://arxiv.org/abs/quant-ph/0701218) · [Smirne, Vacchini and Bassi](https://arxiv.org/abs/1408.6115).

Run the same two-pulse sequence and immediately invert it, leaving the prospective event outputs unread. If the kick happens after a prefix \(U_c\), all deterministic evolution after that cut cancels in the comparison. The residual unitary for that term of the mixture is \(e^{i\xi U_c^\dagger YU_c/\hbar}\). With the covariance convention of centered outcomes and the sign convention of (1), the added shifts to the echo coordinates \((Q,P,P_m)\) are

\[
(-B_e\xi,A_e\xi,\xi)\quad\text{for an early hit},
\qquad (0,a\xi,\xi)\quad\text{for a late hit} . \tag{3}
\]

These follow directly from the canonical commutators. They hold for any initial joint state with finite second moments. Compare to the calibrated no-hit return, using every trial. The resulting differences in three moments are

\[
\begin{split}
\Delta\operatorname{Var}(P_m)&=(p_e+p_l)D,\\
\Delta\operatorname{Cov}(Q,P_m)&=-p_e B_e D,\\
\Delta\operatorname{Var}(Q)&=p_e B_e^2D .
\end{split} \tag{4}
\]

The product observable in the second line is jointly measurable because the echo \(Q\) and \(P_m\) address different systems. The third line supplies an independent check of the sign and scale. For known \(B_e,D\) with \(B_e\ne0\), the first two lines determine \(p_e,p_l\) in this two-cut model. If the two cuts have different calibrated variances, the same equations determine the separately weighted event probabilities. No binning by an observed click is required.

An exact late mark requires a finite event width. For a compact \(H^1\) profile supported in \([-w,w]\), the lowest Dirichlet eigenvalue gives \(D\ge (\pi\hbar/2w)^2\), with equality for the compact cosine. Hence a stricter compact-width premise strengthens the minimum recoil tied to a given hit fraction. A readout that is exact by construction and a recoil that can be arbitrarily small do not follow from one such profile. [Compact localization and heating](spontaneous-localization-heat-bound.md).

## Match the detector noise and compare the outcomes

In units with \(M\omega=1\), choose \(\delta=0.10\) radians and \(a=1\), so \(B_e=\tfrac12\cot\delta=4.98332\). Let \(p_e=0.20,p_l=0.30\). Expressing the moment differences in units of \(D\), the predicted pointer variance change is **0.50000**, the source–pointer covariance change is **\(-0.99666\)**, and the source position variance change is **4.96670**. A late-only model with \(p_l=0.50\) has the same pointer momentum distribution as the two-cut model after the echo for the same initial pointer and \(f\). Its two source-position differences are zero. The equality of the entire pointer momentum distribution follows because both hits shift \(P_m\) by the same independent draw.

In a separate preparation, entangle the original path with an isolated reference. The ideal coherent version of the sequence recovers the source and reference after complete reversal. Each exact late objective event leaves the source and accessible detector separable from the reference, so it limits their recovered Bell fidelity to one half on that history. Counting all runs, the upper bound for this candidate is \(1-p_l/2\), even if all other histories are recovered perfectly. The calibrated covariance and fidelity test together distinguish the proposed late exclusive record from a hit that happened too early to identify the original path.

Take matched force-off runs and separately inject calibrated pointer momentum disturbances at each cut. Such ordinary disturbances reproduce the echo moments if they have the same timing and distribution. The model therefore requires independent limits on ordinary impulses or access to their output to attribute a signal to gravity. Free source disturbances that are independent of the pointer cannot produce the calibrated source–pointer covariance, but a force disturbance in the retained detector memory can. The proposed gravity experiment has not been run. The result constrains the timing and recoil of an explicit selection rule and does not supply a gravitational source for its hit law. [Protected-reference control](gravity-record-erasure-test.md) · [Pulsed optomechanical position readout](https://www.nature.com/articles/ncomms3295).

The [checker](two_pulse_event_recoil_timing_check.py) verifies the two echo transformations, checks the cosine-profile recoil identity against Fourier integration, and reproduces the matched-noise moment comparison.
