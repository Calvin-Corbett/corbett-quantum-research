# Can a mechanical vibration count turn a weak gravity force into a definite path?

16 December 2026 · [Direct gravitational delay](gravity-delay-geometry-null.md) · [Force quadrature witness](gravity-force-quadrature-witness.md) · [Protected-reference erasure](gravity-record-erasure-test.md)

A mechanical probe in one exact vibration-number state can turn a branch-dependent force into two orthogonal pointer states at a calibrated displacement. A number read can then distinguish the paths without a compact position window. There are two physical costs. For the worked tabletop gravity geometry the required vibration would exceed the range of the linear force model. Also, even arbitrarily small unobserved vacuum loss can remove deterministic exact readout. A controlled force can test the number-record mechanism and its reversal at a resolvable scale.

## Use a force to displace a fixed-number probe

Hold the source in two paths \(j=0,1\). In each path the probe oscillator of mass \(m\) and angular frequency \(\Omega\) feels a known classical force history \(F_j(t)\). Neglect source recoil, path transfer and spatial variation of the force across the probe for this linear model. Beginning from \(|n\rangle\), the probe state in the oscillator interaction picture is \(D(\alpha_j)|n\rangle\), up to a force-history phase that can be calibrated. The displacement difference has magnitude

\[
d=|\alpha_1-\alpha_0|=\frac{x_{\rm zpf}}{\hbar}\left|\int [F_1(t)-F_0(t)]e^{i\Omega t}dt\right|,
\qquad x_{\rm zpf}=\sqrt{\frac{\hbar}{2m\Omega}} . \tag{1}
\]

The overlap magnitude is \(|e^{-d^2/2}L_n(d^2)|\), where \(L_n\) is the Laguerre polynomial. It follows from the normally ordered displacement by retaining equal powers of annihilation and creation operators between the number states. The force-to-displacement map and number-state sensing have optical and trapped-ion precedents. [Cahill and Glauber](https://doi.org/10.1103/PhysRev.177.1857) · [Wolf et al., motional Fock states as force probes](https://www.nature.com/articles/s41467-019-10576-4).

Subtract the calibrated displacement for path 1 and test whether the probe has returned to \(|n\rangle\). On path 1 it always returns. On path 0 the return probability is \(|e^{-d^2/2}L_n(d^2)|^2\). If \(d^2\) is a zero of \(L_n\), one number test gives an exact answer on both inputs. Away from a zero, a failure to return still gives an exact path-0 mark in the pure ready-probe model. Randomly choose which input displacement to subtract with probability one half to obtain the same conclusive success probability \([1-|e^{-d^2/2}L_n(d^2)|^2]/2\) on both paths. Treat every return as inconclusive in this latter procedure.

If a calibrated number-register outcome is an actual event, it physically selects a path at the end of the force-and-comparison stage in the exact case. The two exclusive effects on the source are proportional to its path projectors with equal weights, so the conclusive label probabilities follow the Born rule. With balanced incomplete attempts and no path transfer, the first conclusive mark can be stored and the survival after \(k\) repeated attempts is \((1-q)^k\), where \(q\) is the per-attempt conclusive probability. Coherent force and number comparisons explain the exclusive records. The actual irreversible reading of one label is a separate premise. A number projector commutes with the oscillator's free energy after the comparison, while the time-dependent force and the comparison displacement can exchange energy with their controls.

## Compare the required motion with the gravity geometry

For large \(n\), the first Laguerre zero satisfies \(n d^2\to j_{0,1}^2/4=1.4458\), with \(j_{0,1}\) the first positive zero of \(J_0\). This follows from the Mehler–Heine limit \(L_n(z/n)\to J_0(2\sqrt z)\). Large excitation therefore helps resolve smaller displacements, at the price of a probe with position standard deviation \(x_{\rm zpf}\sqrt{2n+1}\). [NIST DLMF, Laguerre and Bessel limit](https://dlmf.nist.gov/18.11.E6).

For illustration, set source and probe masses to \(10^{-14}\,\mathrm{kg}\), hold the source at \(\pm a\) with \(a=1\,\mu\mathrm m\), and put the oscillator center at \(R=50\,\mu\mathrm m\). Take \(\Omega/2\pi=1\,\mathrm{Hz}\) and a held force of duration \(0.10\,\mathrm s\). The calibrated point-mass force difference at the probe center would be

\[
\Delta F=GMm[(R-a)^{-2}-(R+a)^{-2}]=2.1375\times10^{-31}\,\mathrm N .
\]

Equation (1) gives \(d=5.78\times10^{-9}\) with the oscillator rotation included. Extrapolating the first orthogonality zero would require about **\(4.3\times10^{16}\)** quanta, for a position standard deviation of **8.5 mm**. The force is already appreciably nonlinear on distances far below that. The large-\(n\) extrapolation is a failed self-consistency check, not a predicted operating point. The analysis uses the linearized Newtonian force for this benchmark. [NIST CODATA constants](https://pml.nist.gov/cuu/pdf/wall_2022.pdf).

A separate confined-force estimate avoids extrapolating the oscillator state. If the probe is kept in a different device whose position operator is bounded by \(b\) throughout the linear interaction, the generator difference between paths has norm at most \(|\Delta F|b\). A necessary relative action for orthogonal output states is \(\int |\Delta F|b\,dt/\hbar\ge\pi/2\), by the angle bound on the relative unitary. For \(b=1\,\mu\mathrm m\) and the constant force above, it would require at least **775 s** in this bounded linear model even with ideal controls. This does not predict exact readout at that time. Trapping losses, finite coherence and nonlinear corrections would require separate calibration. [Bound on relative generator action](flag-local-record-speed-limit.md).

## An infinitesimal unobserved loss changes the exact test

If the mode suffers pure vacuum loss of transmissivity \(\eta\) after the force, the two hypotheses are displaced versions of \(\sum_{k=0}^n\binom nk\eta^k(1-\eta)^{n-k}|k\rangle\langle k|\), with displacement difference \(\sqrt\eta d\). For any \(0<\eta<1\) their respective supports are displaced spans of all \(|0\rangle,\ldots,|n\rangle\). A zero-error effect for one path must annihilate the entire rival span. Thus its correct-path probability is bounded by the probability to fall outside that span. In particular, the supports cannot be orthogonal because their displaced vacuum vectors have nonzero overlap. A simple attainable one-sided result is a count above \(n\) after subtracting the rival's calibrated attenuated displacement. This still certifies the other path under pure loss without thermal entries.

For \(n=1\), the lossless first zero is at \(d=1\), with deterministic exact readout. As \(\eta\uparrow1\) through nonzero-loss settings, the correct state approaches \(D(1)|1\rangle\) in the rival frame, while the rival support stays \(\operatorname{span}\{|0\rangle,|1\rangle\}\). The correct-state weight on \(|0\rangle\) is \(e^{-1}\) and on \(|1\rangle\) is zero. The limiting one-label success ceiling is therefore **63.21%**, even for an arbitrary measurement on the accessible probe. The discontinuity concerns strictly zero false marks. Finite-error readout can improve continuously as loss vanishes. An accessible loss record changes which controls can be used. [Mixed-state unambiguous discrimination](https://arxiv.org/abs/quant-ph/0303071) · [Related lost-mode limit](returned-idler-threshold-echo.md).

## Compare a completed number record with an unread reversal

Calibrate the two displacements on held inputs and use an injected, reversible force to put a low-number probe near its first overlap zero. Check the initial occupation, retained-mode loss, force-off baseline and stable number labels. Prepare the source entangled with an isolated reference in the comparison. Immediately before opening any number record, reverse the full force write and comparison, retaining or independently bounding the ordinary lost modes. A coherent, lossless receiver recovers the Bell pair. If its number stage already made an exact path actual, the source–reference state on those runs is separable, and deterministic local recovery cannot exceed one-half Bell fidelity on those runs. Keep every attempt. The low-number displacement experiment can test this record mechanism even where the specific direct gravitational force estimate rules out the proposed operating point. The gravity version remains unrun. [Protected-reference erasure](gravity-record-erasure-test.md).

The [checker](fock_force_path_selector_check.py) checks the number overlaps and first zeros, the finite-loss support bound for one quantum, and the tabletop force and confinement calculations.
