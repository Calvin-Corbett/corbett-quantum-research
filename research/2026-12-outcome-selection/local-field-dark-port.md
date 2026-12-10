# Can a local field count be exactly conclusive?

**Result.** Ordinary coherent radiation cannot produce a finite-time, perfectly conclusive readout if the apparatus only acts on the field in a bounded spacetime region. In the free radiative theory, every nonzero outcome effect of that receiver has positive probability for both branch waveforms. This applies even with a phase reference and an adaptive sequence of counts. A pair of opposite wedges gives an energy-dependent bound on the error of approximate records, including free helicity-two radiation. This identifies a locality assumption in the [ideal field-count receiver](field-counting-phase-reference.md).

## Why the exact dark port fails for a local field measurement

Let \({\cal A}(O)\) be the algebra of the field in the bounded region \(O\) occupied by the readout. The free vacuum vector \(\Omega\) is separating for \({\cal A}(O)\). One way to see this from Reeh–Schlieder is to take an open spacelike-separated region \(O'\). The vectors \(B\Omega\), for \(B\in{\cal A}(O')\), are dense. If a local operator annihilates \(\Omega\), it annihilates all \(B\Omega\) by locality and is therefore zero. The need for dark counts in a strictly localized vacuum detector is a known application. Here both hypotheses can contain a field and all steps of the count protocol are included in the local effect. [Peres and Terno, section III](https://arxiv.org/abs/quant-ph/0212023)

Represent branch \(j\) of a weak radiative field by \(W(g_j)\Omega\), where \(W(g_j)\) is the Weyl displacement of its classical wave and \(g_j\) is in the free one-particle space. For each Weyl generator of \({\cal A}(O)\), conjugation by \(W(g_j)\) multiplies it by a scalar phase. It therefore maps the entire local algebra to itself even if the displacement is generated outside the receiver region. For any outcome effect \(0\le M\le I\) in \({\cal A}(O)\),
\[
\Pr(M\mid j)=\|M^{1/2}W(g_j)\Omega\|^2=0
\quad\Longrightarrow\quad
W(g_j)^\dagger M^{1/2}W(g_j)=0
\quad\Longrightarrow\quad M=0 .
\]
Free massless finite-helicity fields, including the two helicities of the linearized gravitational radiation, have vacuum local nets and Weyl algebras of this form. The statement refers to coherent radiative shifts in this representation. An infrared change of representation or access to global charges requires a separate analysis. [Longo, Morinelli, Preta and Rehren, section 4](https://arxiv.org/abs/1806.04967)

A branch-independent device, ancillary state, or local phase reference can be incorporated by taking the partial expectation of the joint outcome effect in the ancillary state. The resulting effect on the field still belongs to \({\cal A}(O)\). The argument thus covers a full finite-time record with switching or control conditioned on earlier counts. It also covers heralds with success and failure branches if both the herald and the final record are read in the bounded region. A reference prepared with additional access to the source or field outside that region changes the premise. The correlations in the original local field state cannot be replaced by an independently prepared uncorrelated receiver vacuum. The ideal complete-mode count, built from the projector onto the vacuum of a specified positive-frequency mode, uses a field observable outside the bounded algebra. Approximation to that measurement can make a dark port very quiet. A zero-error record announced at a random finite time would have to occur with zero wrong-branch probability by each integer deadline. The result makes the right-branch probability zero at each deadline as well. The union over those deadlines rules out a strictly local exact record completed at any finite time.

## An energy bound using opposite wedges

To quantify approximate records, let the relative coherent displacement \(g=g_1-g_0\) be generated inside a bounded region that also contains the receiver. Grant the receiver access to either of two wedges containing that region. In a frame with spatial axis \(x\), use null coordinates \(u=x-ct\) and \(v=x+ct\). Take a right wedge \(u>u_R,\ v>v_R\) and a left wedge \(u<u_L,\ v<v_L\), with \(\Delta u=u_L-u_R\) and \(\Delta v=v_L-v_R\). Let \(E_\Delta=\langle g,Hg\rangle\) and \(P_\Delta=\langle g,P_xg\rangle\) be the mean energy and axial momentum of the relative coherent wave. \(H,P_x\) are the one-particle generators with units of energy and momentum. These are properties of the waveform difference.

The vacuum modular generator of a wedge is \(2\pi\) times its dimensionless boost generator with the orientation of that wedge. Since the relative displacement is a unitary in each wedge, its relative entropy with respect to the vacuum on that wedge is the coherent-state expectation of that generator. A common Weyl displacement can be removed by conjugating both states. The opposite orientation cancels the boost about the origin when the two wedge values are added. Translating the boost vertices from the origin adds the energy and momentum terms. In particular, if \(K_x\) denotes the right boost about the origin, the generators for the vertices \((x_R,t_R)\) and \((x_L,t_L)\) are \(K_x-x_R H/(\hbar c)+ct_R P_x/\hbar\) and \(-K_x+x_L H/(\hbar c)-ct_L P_x/\hbar\). The coherent expectation of the second-quantized generator is its one-particle quadratic form on \(g\). This argument uses the free field representation of boosts. [Longo, coherent-state relative entropy](https://arxiv.org/abs/1901.02366) [Bisognano–Wichmann property for free finite helicity](https://arxiv.org/abs/1806.04967)

Let \({\cal D}\) be the relative entropy between the two laws of any receiver record. Data processing bounds it by each wedge entropy and hence by their average. For smooth finite-energy displacements in the boost domains this gives
\[
\boxed{{\cal D}\le D_{\rm geom}
=\frac{\pi}{2\hbar c}
\left[\Delta u(E_\Delta+cP_\Delta)+\Delta v(E_\Delta-cP_\Delta)\right].}
\]
The exchange of the two branches changes \(g\) to \(-g\), giving the same upper bound in either direction. Both null widths are positive. The energy-momentum factors are nonnegative, and the products of widths and conjugate momenta are invariant under a boost along \(x\). For a diamond with enclosing wedges at \(x=\pm L,\ t=0\), the upper bound is \(2\pi L E_\Delta/(\hbar c)\). A directed wave benefits from a short accessible interval in its retarded coordinate even when the laboratory baseline is long. The bound uses boost generators and applies to the free helicity-two radiative net without assigning a gauge-dependent local energy density to gravitons.

## Which detector probabilities to compare

For one nominated count let \(p_1\) and \(p_0\) be its bright and wrong-branch probabilities by the same deadline. Binary relative entropy and the binary entropy \(h_2\) in nats give
\[
D_{\rm geom}\ \ge\
p_1\log\frac{p_1}{p_0}+(1-p_1)\log\frac{1-p_1}{1-p_0},
\qquad
p_0\ \ge\ \exp\!\left[-\frac{D_{\rm geom}+h_2(p_1)}{p_1}\right]
\quad(p_1>0).
\]
The second inequality is a convenient explicit version. The first can be used directly for tighter bounds at measured \(p_1\). Use all trials in the window, including the inconclusive ones. For a symmetric two-label readout, write \(Y\) for the common probability of producing any label and \(\varepsilon\) for its conditional error, both calibrated with each label sent. The full three-outcome divergence is exactly
\[
Y(1-2\varepsilon)\log\frac{1-\varepsilon}{\varepsilon}\le D_{\rm geom}.
\]
For example \(Y=0.5\) at \(\varepsilon=0.01\) requires \(2.2516\) nats. Grant the [illustrative quadrupole pulse](finite-time-soft-radiation-record.md) with relative radiative energy \(2.12\times10^{-49}\,\mathrm J\) and a common wedge width \(L/c=1\,\mu\mathrm s\) that contains the displacement operation and receiver. The geometric upper bound is \(1.26\times10^{-20}\) nats. The yield at \(1\%\) error is then at most \(2.81\times10^{-21}\) in this illustrative coherent-radiation model.

Applied to the proposed two-stage trigger, send the two opposite field waveforms within one fixed parity sector. Record both label counts and no completed sign by the deadline. The full joint record is a field measurement even if a parity herald changes which reference is switched in after the first count. Use fixed readout windows, repeat with short and long windows, and calibrate the *difference* waveform energy. A correct label at finite probability together with an independently certified zero on the wrong branch would require a violation of the coherent-field or local-receiver premises. A physical selection that happens before readout remains a different hypothesis and still needs its own source of exact branch selection.

## A controllable transmission-line version

For a chiral \(U(1)\) current, restrict both preparation of the relative coherent displacement and readout to a retarded time interval \(0<u<T\). In the vacuum the exact relative entropy of the two restricted field states is
\[
D_{\rm vac}=\frac{2\pi}{\hbar}\int_0^T
\frac{u(T-u)}{T}\,{\cal P}_\Delta(u)\,du
\le \frac{\pi T E_\Delta}{2\hbar}.
\]
Here \({\cal P}_\Delta\) is the energy flux of the difference pulse and \(E_\Delta\) its integral. At bath temperature \(\Theta\), let \(\tau_\Theta=\hbar/(k_{\rm B}\Theta)\). The published thermal interval formula replaces the time weight, including the factor \(2\pi\), by
\[
2\tau_\Theta
\frac{\sinh(\pi u/\tau_\Theta)\sinh(\pi(T-u)/\tau_\Theta)}
{\sinh(\pi T/\tau_\Theta)} .
\]
The maximum occurs at \(T/2\). Consequently \(D_{\rm th}\le (\tau_\Theta E_\Delta/\hbar)\tanh[\pi T/(2\tau_\Theta)]\). These are entropy budgets for the entire accessible field interval before any readout losses. The vacuum formula penalizes energy near its edges and the thermal bound saturates at \(E_\Delta/(k_{\rm B}\Theta)\) for long windows. [Garbarz and Palau, chiral current interval formulas](https://doi.org/10.1103/PhysRevD.107.125016)

In this model the vacuum requirement for \(50\%\) yield at \(1\%\) error implies \(T E_\Delta\ge1.4334\,\hbar\). At bounded difference power \({\cal P}_\Delta\le P_{\max}\), the budget is at most \(\pi P_{\max}T^2/(3\hbar)\) by integrating the vacuum weight. This quadratic early-time bound holds for every fixed conditional-error target below \(1/2\). It distinguishes the strict finite-window treatment from an ideal count law for a mode with a separately supplied pure vacuum. A transmission-line control can test the tradeoff by shifting a smooth difference pulse within the window or varying the thermal occupation while holding the emitted waveform fixed. The bound sets the admissible error and yield and does not specify the best practical receiver.

The [reproduction](local_field_record_check.py) checks 96 record distributions, 144 wedge and boost controls against direct pulse-energy integrals, and 120 chiral interval and thermal limits. The no-exact-readout statement follows from the vacuum field algebra. The numerical checks verify the geometry and readout bounds. No detector measurements were made for this calculation.
