# Can one count choose among three gravitational paths?

17 December 2026 · [Static mirror hold](mirror-dp-hold-selector.md) · [Sharp-event rate bound](gravity-noise-and-one-outcome.md) · [Protected-reference erasure](gravity-record-erasure-test.md)

A detector with three nearby held positions can make an exact record in two steps. A first count can exclude one position while leaving the other two quantum-coherent. A second count can exclude one of those survivors and leave a single path. This explicit receiver gives the same unread Diósi–Penrose (DP) dephasing throughout. Its record differs from a law that projects onto a single path at the first count. The construction requires an accessible coherent output and a physical rule that counts it in a specified way.

## Set the rates with a closed moving apparatus

Use the [recoiling mirror source](mirror-dp-hold-selector.md) held at \(q=-d,0,+d\). Its center mass \(m\) is at \(q\) and the two counterweights \(M/2\) are at \(\pm b-(m/M)q\). Use the same Gaussian-smoothed densities and Newtonian DP rate convention. The two neighboring rates are equal by reflection, \(A=\Gamma_{-0}=\Gamma_{0+}\), and the end-to-end rate is \(B=\Gamma_{-+}\). Assume the branches are static, any known phases have been removed, and the internal actuator's mass shifts are negligible at this order. [Diósi, gravitational master equation](https://doi.org/10.1016/0375-9601%2887%2990681-5) · [Tilloy and Diósi, stochastic mass-density signal](https://arxiv.org/abs/1509.08705).

Write \(X=\operatorname{diag}(-1,0,1)\), \(P_0=|0\rangle\langle0|\), and \(\mathcal D[L](\rho)=L\rho L^\dagger-\{L^\dagger L,\rho\}/2\). The held DP generator in this subspace factors exactly as

\[
\mathcal L=2a\,\mathcal D[X]+\beta\,\mathcal D[P_0],
\qquad a=B/4,\qquad \beta=2A-B/2.
\tag{1}
\]

\(X\) is odd under reflection and \(P_0\) is even. The \(X\) term gives dephasing \(a\) between neighbors and \(4a\) between the ends. The even term supplies \(\beta/2\) between neighbors. The Hilbert-space triangle inequality for the mass-profile differences gives \(B\le4A\), so \(\beta\ge0\). For a smooth motion over small \(d\), \(a\) is generically quadratic in \(d\), and \(\beta\) is of order \(d^4\) or smaller. This follows because \(4A-B\) is proportional to the squared Coulomb norm of \(\mu(-d)-2\mu(0)+\mu(d)\). The [earlier rate bound](gravity-noise-and-one-outcome.md) gives \(\kappa_{\max}=\min(B,2\beta/3)\) for a common exponential clock that independently projects onto an exact path while leaving a completely positive Markovian remainder.

## Make one path remain after two counts

Assume access to a coherent output for the odd term in (1), with the vacuum coupling \(\sqrt{2a}\,X\). Split this output equally into two counters and use real coherent displacements to make each counter dark for one candidate position. With choice \(r\) of the nulled value, the count operator is \(L_r=\sqrt a\,(X-rI)\). Such real shifts of a Hermitian operator leave its dissipator invariant. Consequently any pair of null settings gives the same averaged odd term \(2a\mathcal D[X]\). Leave the even term unread. The use of displacement and a count to exclude a candidate is [van Enk's optical primitive](https://arxiv.org/abs/quant-ph/0207138). Adaptive displacement and counting have been demonstrated for optical coherent states. [Izumi, Neergaard-Nielsen and Andersen](https://doi.org/10.1103/PRXQuantum.2.020305).

1. Start by nulling \(-1\) and \(+1\). The first count excludes the nulled path exactly because \(L_r|r\rangle=0\). For an input with all three path weights positive and ideal nulls, the other two amplitudes both survive. A dark interval filters their weights continuously and leaves them positive for finite time.
2. After that count, switch the two null settings to the two surviving values. They are neighbors. The next count excludes its nulled path and leaves the other path as a rank-one state on this subspace. The register containing the two excluded values identifies the remaining path. The count apparatus can latch and copy that label.

Under a prepared path \(j\), counts occur at rates \(a(j-r)^2\). The first total rate is \(2a\) for the middle and \(4a\) for an endpoint. After the first count the second rate is \(a\) for either surviving path. Thus for hold length \(H\), the exact declarations have conditional probabilities

\[
g_0(H)=(1-e^{-aH})^2,\qquad
g_\pm(H)=1-\frac{4e^{-aH}-e^{-4aH}}{3}.
\tag{2}
\]

These are sums of the two successive exponential waiting times. For an initial quantum state with weights \(p_j\) the exact-label probability by time \(H\) is \(p_jg_j(H)\). This follows from the diagonal record operators and applies also to a state entangled with the reference. The computation does not presample a path. As \(H\) grows all \(g_j\) approach 1, so the eventual labels have the Born proportions exactly. A finite deadline favors the endpoints among conclusive runs. The early exact-label probability is quadratic in \(H\) because two counts are needed. No feedback operation depends on knowing the initial path weights. With ideal instantaneous switching, summing the count histories reproduces (1). The calculation keeps the time and label records, which the master equation alone discards.

For the [previous mirror masses](mirror-dp-hold-selector.md), \(m=10^{-14}\,\mathrm{kg}\), \(M=10^{-12}\,\mathrm{kg}\), \(b=50\,\mu\mathrm m\), \(\sigma=1\,\mu\mathrm m\), here take \(d=0.1\,\mu\mathrm m\). Direct Coulomb and Fourier calculations give \(A=0.0446214\,\mathrm{s^{-1}}\) and \(B=0.178219\,\mathrm{s^{-1}}\). At \(aH=0.1\) (\(H=2.24\,\mathrm s\)) this receiver reports the middle in \(0.906\%\) of middle preparations and an endpoint in \(1.699\%\) of its preparations. The independent constant sharp-event law allows at most \(0.0200\%\) for each preparation at that hold under the same unread dynamics. Halving \(d\) approximately quarters \(\kappa_{\max}/a\). The curvature constrains the constant sharp clock more strongly than this receiver, which uses two marks and memory. These times describe an illustrative Gaussian density model under ideal access to its output. [Numerical output](results/three-path-gravity-record.txt).

## Test whether the first count already made one path actual

Entangle the three source paths with an isolated three-level reference in \(|\Omega_3\rangle=\sum_j|j,j\rangle/\sqrt3\). On a separate run, stop after the first mark and undo known path phases. For example, for a count that nulls \(-1\) at time \(t\), the surviving Schmidt amplitudes before normalization are \(u=e^{-at}\) and \(v=2e^{-2at}\). With the even term unread, the coherence between the survivors also has a factor \(V=e^{-\beta t/2}\). The fidelity with the initial entangled state after recombining in the known path basis is

\[
F_{\rm one\,mark}=\frac{1}{3}\left(1+\frac{2Vuv}{u^2+v^2}\right).
\tag{3}
\]

This is \(0.600\) for a very early first count and \(0.616\) at \(at=0.1\) with the illustrated parameters. A candidate law that fully projects the source at every first count gives \(F\le1/3\) at either time, even if supplied with the event's time and label. A separable state of source and isolated reference has overlap at most \(1/3\) with \(|\Omega_3\rangle\). The mark for nulling \(+1\) gives the reflected two-path state and the same witness. The ordinary receiver gives \(F=1/3\) when the second mark leaves an exact path.

For a prospective implementation, calibrate each optical null with eigenpath preparations and measure residual counts, timing, leakage and the phase of the surviving pair. Run the reference test with the counted probe disabled and with calibrated added phase noise to quantify loss from uncontrolled modes. Keep every shot in each predeclared first-mark time bin and verify no additional counts before the readout. Compare counting with an ordinary coherent erasure or a phase-quadrature read of the same output. The compatible phase quadrature in an ideal Hermitian-coupling dilation carries a correctable random phase, so it can preserve the surviving entanglement after the first mark. A field whose entire influence is reversible phase noise does not independently impose the second-mark projection.

The [checker](three_path_gravity_record_check.py) integrates the recoil rates two ways and propagates the quantum instrument over the ready, excluded and latched records. It verifies (2), the unread channel for every pair of paths, and (3). The optical experiments cited above establish operations on light. They supply no evidence of a gravitational output with those controls. Identifying the physical degree of freedom that carries the odd signal, the reference that nulls it, and the interaction that turns its counts into a lasting record remains necessary to make this a gravitational outcome law.
