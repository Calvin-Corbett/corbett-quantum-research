# Can a detector undo a field record after it escapes?

**Result.** A later reversal can cancel a field record still being written, with a calculable limit from causal memory. It cannot change a copy that has already left the receiver's control. If a proposed physical collapse acts only on that discarded copy and never feeds back, even an arbitrary sequence of later detector interventions gives exactly the same statistics as ordinary decoherence. Capturing a coherent fraction of the output supplies a test that can distinguish the two mechanisms.

## A causal echo with a sharp bound

Use one calibrated channel of the [spacetime pointer writer](pointer-matter-excitation.md). Two stable matter alternatives write to separate rails. Let \(z(t)\) control their signed write amplitude, with \(|z|\le1\) and zero before the input is prepared. Use a causal rectangular memory of width \(L\) in retarded time, after dropping a common travel delay. The field amplitude in the output time cells, apart from the rail and an overall scale, is
\[
b(t)=\frac1L\int_{t-L}^t z(s)\,ds.
\]
A normalized calibration rate \(\gamma\) makes the full field overlap \(e^{-D}\), with \(D=\gamma\int b(t)^2dt\). All cells here are orthogonal in retarded time. The input is written at full strength for \(0<t<\tau\). The receiver can choose a signed continuation only after \(\tau\). This is a causal outgoing-field version of the question studied in spin echo and memory-dependent dephasing. [Preskill, spin echo and non-Markovian noise](https://ilorentz.org/quantumcomputers/literature/preskill_3_update.pdf)

Even with unlimited time to apply a bounded late correction, the infimum of the **completed pulse** exponent is
\[
\frac{D_{\min}(\tau)}{\gamma}=
\begin{cases}
 2\tau^3/(3L^2), & 0\le\tau\le L/2,\\
 2\tau^3/(3L^2)-(2\tau-L)^3/(6L^2), & L/2\le\tau\le L,\\
 \tau-L/2, & \tau\ge L .
\end{cases}
\]
There are two irreducible contributions. The output \(b(t)\) for \(t<\tau\) is fixed by the first write. From \(\tau\) onward the most negative allowed input, \(z=-1\), brings the positive moving average down as fast as possible. Until it reaches zero every other bounded control has pointwise at least that much positive amplitude. For \(\tau\le L/2\) the lowering slope is \(-1/L\) and the first zero is \(2\tau\). For \(L/2<\tau<L\) the slope is \(-1/L\) until \(L\) and \(-2/L\) thereafter, reaching zero at \(\tau+L/2\). For \(\tau\ge L\) it starts the descent at one with slope \(-2/L\). Integrating the squared fixed and descending segments gives the three branches of the formula.

The lower bound is sharp. At the first zero, the preceding interval of width \(L\) has zero-mean input. Repeat that interval periodically to keep the moving average zero. To finish with finite-duration control, multiply the repeated interval by an envelope decreasing linearly from one to zero over a duration \(W\). The maximum extra amplitude is \(L/(2W)\), since the average of an exactly periodic interval is zero and the envelope changes by at most \(|t-s|/W\) across the interval. The extra squared integral is at most \((W+L)L^2/(4W^2)\), which tends to zero. The continuing modulation is an explicit control requirement for approaching the infimum. Bounds on switching speed or available time can raise the achievable residual.

For comparison, simply switching the writer off at \(\tau\) gives
\[
D_{\rm off}/\gamma=
\begin{cases}
\tau^2/L-\tau^3/(3L^2), & \tau\le L,\\
\tau-L/3, & \tau\ge L.
\end{cases}
\]
Once the initial write lasts at least a full memory window, the best continuation can recover at most \(\gamma L/6\) of the exponent relative to switching off. For a write lasting only a quarter of the memory window, the residual exponent can fall from \(0.05729\,\gamma L\) to \(0.01042\,\gamma L\). The distinction is which field cells have already left the writer's causal reach. Both values describe ordinary coherent writing even when the field had no actual counts.

## What detector-only interventions can establish

Use a reference qubit entangled with the measured detector bit, and split the field at a cutoff into inaccessible past cells \(P\) and cells \(C\) that can still participate in future experiments. Let \(X\) include the detector and the reference. In the spacetime pointer model these field spaces factorize exactly. More generally the same argument applies to independent output modes that no longer couple back to the controlled apparatus.

Consider two proposals. One physically counts or projects the outgoing modes in \(P\), with the count record inaccessible. The other lets those modes propagate coherently. The unread count operation is a trace-preserving channel \({\cal E}_P\) on \(P\). For every joint preparation,
\[
\operatorname{tr}_{P}\big[(I_{XC}\otimes{\cal E}_P)\rho\big]
=\operatorname{tr}_{P}\rho .
\]
All later permitted joint controls and conditional instruments on the detector, reference and accessible modes use this same marginal state. The equality therefore holds for all their recorded outcomes, including experiments where a later setting depends on earlier local results. A count on already-disconnected modes can select a matter label in a conditional state tied to the unread count. It has no operational signature on the remaining systems if that count never supplies feedback. This holds beyond the particular echo continuation calculated above.

This imposes a condition on the auxiliary-field hypothesis. A physical claim that those counts fix an outcome must either provide access to some record-carrying modes or specify an additional physical consequence. A mere coupling of another detector to the same surviving matter state is covered by the equality. A later interaction with the escaped modes, or a feedback law driven specifically by their actual unread count, changes what is observable and must be specified independently.

## A comparison that reaches the field

Suppose some output can be captured coherently before it is discarded. Write the branch states as products \(|p_j\rangle|c_j\rangle\) in the lost and captured modes. Undo the matter-controlled displacement of the captured portion, or perform an equivalent measurement on it with record-dependent phase correction. With no earlier sharp projection, the optimal detector-reference Bell fidelity is
\[
F_{\rm coh}=\frac{1+e^{-D_{\rm lost}}}{2},
\qquad D_{\rm lost}=\tfrac12\|\alpha_0^P-\alpha_1^P\|^2.
\]
The controlled undo attains this fidelity. For optimality, the two accessible detector branches are orthogonal even when their captured field states are not. After a local isometry the reduced joint state is a mixture with weight \(e^{-D_{\rm lost}}\) on a Bell state and complementary weight on the two diagonal product branches after compensating the known phase. Local recovery cannot turn that separable component into a state with Bell fidelity above \(1/2\). This is an application of environment-assisted correction with access to only part of the environment. [Gregoratti and Werner](https://arxiv.org/abs/quant-ph/0209025) [Buscemi](https://arxiv.org/abs/quant-ph/0611111)

Under a mode-independent capture efficiency \(\eta\) with ideal captured-mode control, \(D_{\rm lost}=(1-\eta)D\). For the illustrative amplified exponent \(D=8.7944\) in the [array calculation](collective-pointer-amplification.md), a Bell fidelity of \(0.90\) requires at least \(97.46\%\) capture of the squared norm of the difference pulse. This is a target for the actual affected field modes. For comparison, shaped microwave capture has reached \(99.41\%\) absorption and \(97.4\%\) receiver fidelity in a single-photon experiment. Its absorption measurement illustrates the type of independent calibration needed for an accessible field control. [Wenner et al.](https://arxiv.org/abs/1311.1180)

To test a claimed early physical selection, collect the field while leaving its branch information coherent. Choose the final basis of collected-field readout only after the putative selection time. Use a separate control to verify the local detector records before attempting the echo. If a sharp selection has already happened on a fraction \(f\) of the accepted trials, that fraction is separable across the protected reference and the rest of the controlled systems. It yields \(F\le1-f/2\), even if data from the early record are later supplied. Successful coherence recovery with no early branch readout can constrain such a proposed selection time. Poor recovery with an uncollected field remains compatible with ordinary escape of the record. The thought experiment requires coherent access to the actual record-carrying field. Demonstrating it with an electromagnetic simulator verifies the control, while the extra field itself still needs an observed coupling to a receiver.

The [reproduction](causal_pointer_echo_check.py) checks 108 bounded-pulse cases, 72 unread-count and later-operation cases and 72 collected-mode reference controls. The proposed comparison remains unrun.
