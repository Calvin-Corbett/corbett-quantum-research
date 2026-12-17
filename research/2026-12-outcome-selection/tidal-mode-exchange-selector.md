# Can a tidal force choose between two equal-energy detector modes?

16 December 2026 · [Finite phase reference](emitted-mode-finite-phase-reference.md) · [Number-state force marks](fock-force-path-selector.md) · [Gravity-record erasure](gravity-record-erasure-test.md)

A branch-dependent tidal coupling can write path information into two mechanical modes sharing a single excitation. Within this model, a detector that conserves excitation number can read an exact label without a phase reference spanning different total energies. Loss into vacuum can be handled by discarding the zero-excitation result and tuning the transfer to balance the surviving modes. The direct Newtonian coupling in the worked tabletop geometry would take about a million years to rotate the modes enough for deterministic readout before loss. The same record and reversal can be tested at an engineered exchange strength.

## Convert the sign of a static tidal coupling into a mode label

Use two mechanical coordinates \(X,Y\) of a probe of mass \(m\) in a matched-frequency trap, with nominal angular frequency \(\Omega\). The held source of mass \(M\) is at \((s a,R)\) with path label \(s=\pm1\). For the Newtonian potential \(\Phi=-GM/|\boldsymbol r-(sa,R)|\), its mixed derivative at the probe center is

\[
\partial_X\partial_Y\Phi=-s\,\frac{3GM aR}{(a^2+R^2)^{5/2}}=-sG_{XY} . \tag{1}
\]

The diagonal tidal derivatives are the same on the two paths. Absorb their common shifts into the trap and call the residual angular-frequency detuning \(\delta\). Quantize \(X,Y\) using the shared zero-point length \(\sqrt{\hbar/(2m\Omega)}\). In the weak-coupling rotating-wave approximation, the cross potential \(-smG_{XY}XY\) gives the exchange in the one-excitation sector

\[
H_s/\hbar=\frac{\delta}{2}\sigma_z-sJ\sigma_x,\qquad J=\frac{G_{XY}}{2\Omega}, \tag{2}
\]

in the basis \(|10\rangle,|01\rangle\). The common free energy was removed. This is a model with held source paths and calibrated weak tidal coupling. It neglects the counter-rotating terms and assumes the ordinary static displacements from linear forces are compensated or erased independently. Those terms and support motion matter for a strict zero-error claim about real equipment. Gravitational quadratic oscillator couplings and phonon beam splitters have established theoretical and experimental precedents respectively. [Kafri, Taylor and Milburn](https://doi.org/10.1088/1367-2630/16/6/065020) · [Toyoda et al., phonon beam splitter](https://www.nature.com/articles/nature15735).

Start the probe in \(|10\rangle\). Evolution over a hold \(T\) gives \(C|10\rangle+sB|01\rangle\) with common complex coefficients, where

\[
t=|B|^2=\frac{J^2}{J^2+(\delta/2)^2}\sin^2\!\left(T\sqrt{J^2+(\delta/2)^2}\right),
\quad |C|^2=1-t . \tag{3}
\]

At resonance the two states are orthogonal when \(|J|T=\pi/4\). A mode mixer and a calibrated relative phase can project in their basis, followed by an occupation read. All of the components of that read share the same total number of excitations. The two positions of one excitation are degenerate when the receiver's free frequencies are matched. This needs a controllable relative phase between the two modes and no superposition of different total energies in a ready reference. If one such detector mark objectively occurs, its two effects are the original source path projectors at the orthogonality point. The result has the Born probabilities. The mode rotation determines which mode carries the record. Treating one occupation as an actual irreversible outcome is the added event rule.

## Tune away unequal vacuum losses

After the interaction, send the two modes through independent vacuum losses with intensity transmissions \(\eta_X,\eta_Y>0\). The zero-excitation output is inconclusive. In the surviving one-excitation sector the two unnormalized probe states are

\[
|\phi_s\rangle=\sqrt{\eta_X}C|10\rangle+s\sqrt{\eta_Y}B|01\rangle .
\]

Their common survival weight is \(p=\eta_X(1-t)+\eta_Y t\). The absolute unnormalized overlap is \(|\eta_X(1-t)-\eta_Y t|\). The best balanced probability of an exact label, counting every input trial, is therefore

\[
q(T)=p-|\eta_X(1-t)-\eta_Y t|=2\min\{\eta_X(1-t),\eta_Y t\}. \tag{4}
\]

For necessity, in the one-excitation sector the failure outputs must carry the entire cross overlap, so their equal mean probability is at least its modulus. For an explicit implementation, attenuate the larger of the two surviving arms to match the smaller, keeping the extra lost port inconclusive. The two successful one-excitation states are then orthogonal and can be read by the calibrated mixer. This attains (4). The optimization concerns the accessible modes with vacuum loss. A detector that also collects the other loss ports has a different budget. [Two-state error-free discrimination](https://arxiv.org/abs/quant-ph/0007063).

If \(t=\eta_X/(\eta_X+\eta_Y)\) is attainable, no extra attenuation is needed. All surviving excitations identify one path. The optimized all-trial exact fraction is \(2\eta_X\eta_Y/(\eta_X+\eta_Y)\). At \(\eta_X=0.80\), \(\eta_Y=0.50\), this gives **61.54%**. At any calibrated setting with balanced rate \(q\), a physical latch event selects a source label with probabilities \(q p_s\), where \(p_s\) are the initial path weights. The no-excitation and filter-failure outcomes are inconclusive. Independent repeats have survival \((1-q)^n\) for the first conclusive mark after \(n\) attempts, if the source paths stay held. The vacuum record by itself need not select a path.

From (3), the tuned point requires \(|\delta|\le 2|J|\sqrt{\eta_Y/\eta_X}\). If detuning prevents that, the best exact fraction is \(2\eta_Y J^2/[J^2+(\delta/2)^2]\), attained at the first maximum of \(t\). This tolerance concerns the fixed unmodulated exchange in (2). Time-dependent active matching or a different interaction is outside that bound. Thermal noise that puts population into both output modes removes the vacuum-only guarantee and must be bounded independently.

## Check the direct gravity scale and use a protected reversal

For the tabletop benchmark use \(M=10^{-14}\,\mathrm{kg}\), \(a=1\,\mu\mathrm m\), \(R=50\,\mu\mathrm m\), and \(\Omega/2\pi=1\,\mathrm{Hz}\). Equations (1)–(2) give \(G_{XY}=3.20\times10^{-13}\,\mathrm{s}^{-2}\) and \(|J|=2.55\times10^{-14}\,\mathrm{s}^{-1}\). The first lossless resonant orthogonality occurs after **\(3.08\times10^{13}\,\mathrm s\)**, about **0.98 million years**. For equal losses, reaching the optimum with a static detuning requires the two frequencies to match to about **\(8.1\times10^{-15}\,\mathrm{Hz}\)**. These estimates apply to the direct, static weak-field benchmark and do not establish an observable gravity-driven phonon exchange. Classical gravitational coupling has been measured between millimetre-scale masses. That experiment does not validate this quantum record. [NIST constants](https://pml.nist.gov/cuu/pdf/wall_2022.pdf) · [Westphal et al.](https://arxiv.org/abs/2009.09546).

For a resolvable precursor, inject a reversible exchange with both signs and calibrate the mode transfer, detuning, vacuum loss, and background counts. Prepare the source with an untouched Bell reference. After the exchange, compare reading the completed label with reversing the entire unread write, including collected loss outputs. If the ideal dynamics are coherent, the reversal restores unit Bell fidelity. A candidate that makes all conclusive labels actual before the reversal gives an all-trial fidelity at most \(1-q/2\), since each exclusive history separates the source-side degrees of freedom from the reference. For the 61.54% example the ceiling is **69.23%**. Uncollected ordinary noise can also lower recovery. Calibrate it independently with matched force-off and deliberate-loss settings. The proposed gravity experiment remains unrun. [Protected-reference erasure](gravity-record-erasure-test.md).

The [checker](tidal_mode_exchange_selector_check.py) verifies the Hessian, detuned transfer, loss-balancing receiver, gravity scale and all-trial fidelity bound.
