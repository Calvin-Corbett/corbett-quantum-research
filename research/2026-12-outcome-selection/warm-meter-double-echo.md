# Can a closed detector trajectory still lose coherence from initial heat?

17 December 2026 · [Force-limited static meter](static-force-optimal-eraser.md) · [Thermal reference](thermal-reference-record.md) · [Protected-reference erasure](gravity-record-erasure-test.md)

Returning a warm detector to the same final displacement on both paths does not by itself remove ordinary thermal dephasing. I derive the term left by the detector's initial temperature and give two drive sequences with the same emitted power and the same final path readout. One cancels that term exactly through a change in the sign of a preliminary pulse. The matched test distinguishes thermal dephasing from a path projection at a later detector mark.

## Identify which initial modes carry the force history

Use the linear meter with the bounded branch force from the [static-force note](static-force-optimal-eraser.md). In the rotating frame, the held-source drive is \(s u(t)\), where \(s=\pm1\), and \(\dot\alpha=-(\kappa/2)\alpha+u(t)\) with \(\alpha(0)=0\). The initial meter is thermal with occupation \(n_0\). The incoming bath is Markovian, with independent thermal modes of occupation \(n_b\). Set \(\lambda=\kappa/2\). The detector response is phase coherent and its damping is passive. The held gravitational source is represented by a controlled force. This model makes no assumption that the gravitational field emits the ordinary meter noise. [Gardiner and Collett](https://doi.org/10.1103/PhysRevA.31.3761).

In the interaction picture of the passive meter and bath, the linear drive displaces the initial meter by \(s a_0\) and the incoming bath temporal modes by \(s b(v)\), where

\[
a_0=\int_0^T e^{-\lambda t}u(t)\,dt,qquad
b(v)=\sqrt\kappa\int_v^T e^{-\lambda(t-v)}u(t)\,dt .
\]

The formulas follow by inserting the free damped-mode solution into the force Hamiltonian. The displacement operators at two times commute up to a scalar, which gives the same phase for both signs of the force. Tracing the initial thermal modes gives a source coherence factor

\[
\mathcal V=\exp\left[-2(2n_0+1)|a_0|^2-2(2n_b+1)\int_0^T |b(v)|^2,dv\right].
\]

A passive transformation preserves the displacement norm. In the output basis \(|a_0|^2+\int|b|^2=|\alpha(T)|^2+\kappa J\) with \(J=\int_0^T|\alpha(t)|^2dt\). So a closed loop with \(\alpha(T)=0\) has

\[
-\log\mathcal V=2(2n_b+1)\kappa J+4(n_0-n_b)|a_0|^2 .
\]

The output power and the closure determine the first term if the bath occupation is known. They leave the excess initial thermal term undetermined. In particular, here \(a_0=\kappa\int_0^T e^{-\lambda t}\alpha(t)\,dt\). A real closed displacement loop of one sign has nonzero \(a_0\) whenever \(\kappa>0\). Measurement-induced dephasing by detector modes is established in other systems. The extra term above follows for this force and temperature model. [Gambetta et al.](https://doi.org/10.1103/PhysRevA.77.012112) · [Thermal Gaussian displacement overlaps](https://arxiv.org/abs/1110.3234).

## Change the ordinary dephasing with the same power and the same readout

Let a base control \(u_*(t)\) of duration \(L\) write a displacement of magnitude \(A\) and then erase it. Denote its value of \(a_0\) by \(c_*\). Run this same loop second in both settings. Run a smaller version first, with envelope \(\pm\beta u_*(t)\) where \(\beta=e^{-\lambda L}\). Both loops close separately and both obey the original force bound. The integrated occupation is \((1+\beta^2)J_*\) in either setting, and the intensity at every time is unchanged by changing the first sign. The two values of the initial-mode displacement of the entire sequence are \((\beta\pm\beta)c_*\). Thus an opposite first loop cancels the excess initial thermal term, while a same-sign first loop retains it.

Write the conclusive detector register only at \(A\) during the second loop. At that point the meter displacement and covariance are identical in the two settings on each held path. This also holds for the state of the meter and a retained idler purifying the initial meter, since the idler was untouched and the dynamics of the quadrature covariances do not depend on the drive sign. A decoder and its coherent inverse can therefore be used unchanged. The two settings can have the same exact-label efficiency even though their ordinary source echoes differ.

For a vacuum bath and an intact idler, the [thermal-reference decoder](thermal-reference-record.md) gives a vacuum mode with signal displacement magnitude

\[
A\sqrt{\frac{\eta n_0}{1+(1-\eta)n_0}},\qquad
\eta=e^{-\kappa t_*}
\]

at the mark time \(t_*\). A balanced exact discriminator gives probability \(q\) equal to one minus the overlap of its two coherent states. Its two conclusive source effects are \(qP_s\), so they have the Born weights once a mark is conclusive. An actual-event law is needed to turn such a conclusive readout into a particular irreversible source path. In the reference arm apply the inverse register operation before the return pulse. A law that already projects the path on every conclusive mark gives all-trial Bell fidelity at most \(1-q/2\), since those trials cannot restore entanglement with the isolated reference.

## Magnitudes and controls

Take the earlier optimal write and return at \(g=1\,\mathrm{s^{-1}}\), \(\kappa=0.1\,\mathrm{s^{-1}}\), and \(A=1\) as the base loop. Set \(n_0=20\) and \(n_b=0\) as a controllable warm-meter preparation. The two-loop sequence has \(J=1.21422\,\mathrm{s}\), with a mark probability \(q=99.13\%\) for the ideal retained-idler receiver. For an initially entangled source and reference, ordinary evolution gives Bell fidelities \((1+\mathcal V)/2\) of **89.22%** for the opposite first loop and **53.64%** for the same-sign first loop. The projection-at-mark ceiling is **50.43%** for either schedule. These are predictions from the model. A large ordinary loss can be close to the ceiling if control of the initial heat contribution is omitted.

Use the same timed force and calibrated thermal input in both settings. Measure the detector trajectory and the occupations of the meter and the bath separately, verify a null response to the initial quadrature in the canceling sequence, and calibrate \(q\) on held paths. Vary \(n_0\) independently and deliberately project a source path on a known fraction of the conclusive marks as a positive control. Account for detector modes or labels the echo cannot return. This force-driven benchmark is proposed. Closed-loop force control has laboratory precedent in trapped ions, while the gravity-induced displacement and an event at its mark remain unmeasured. [Leibfried et al.](https://www.nature.com/articles/nature01492).

The [checker](warm_meter_double_echo_check.py) propagates a discretized meter and bath in their physical output modes, then computes the displacements in the initial modes and the thermal echo. [Saved check output](results/warm-meter-double-echo.txt).
