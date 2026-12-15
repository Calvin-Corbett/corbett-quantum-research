# Can a discarded temporal mode replace the two auxiliary photons?

15 December 2026 · [Four-mode counting constraint](ancilla-photons-for-temporal-mark.md) · [One-switch phase preparation](one-switch-temporal-exact-mark.md) · [Protected-reference test](noise-routing-threshold-echo.md)

A passive receiver can produce an exact two-photon path report if it retains one more temporal mode. A click in the difference of the two middle half-windows confirms that the phase changed inside the middle window. The early and late windows must then have opposite phase values. Their sum carries the source sign, which can be read against the existing optical reference. The first click certifies a phase transition. A second click certifies the path. The additional resource is coherent access to a mode the four-mode receiver discarded.

## A phase-transition count from a mode with zero average

Use three consecutive flat signal windows of equal duration and equal incident mean occupation \(\mu\), with at most one instantaneous phase switch in the entire exposure. The source path \(j=\pm1\) writes the amplitude factor \(j(c+i u b)\) with \(b=\pm1\), \(c=\cos\delta\), \(u=\sin\delta\) and \(0<\delta<\pi/2\). Both switch directions are allowed. A finite coherent reference of mean occupation \(R\) has the same unknown common phase as the signal. This is the one-switch preparation from the previous detector.

Retain the middle difference mode \(D\), the normalized difference of the first and second half-windows. It can be made with a delay and a balanced beam splitter. The middle average mode is orthogonal to \(D\). If the phase does not change inside the middle window, \(D\) is vacuum. If the phase changes at the fraction \(v\in[0,1]\) of that window, its coherent amplitude is
\[
\beta_D=2i j b_{\rm initial}\sqrt{\mu}\,u\,\min(v,1-v)
\]
up to the common optical phase. This follows by taking the difference of the two time averages in the half-windows. The photon number mean \(n_D=4\mu u^2\min(v,1-v)^2\) is independent of the source path and of the switch direction. The click can therefore confirm the transition without determining the path. In particular, the sign factor from a fixed number of \(D\) photons is a conditional phase on the source. It can be retained in the coherent record or compensated when the count is known.

## A subsequent dark-port count reads the path

Keep the normalized sum \(H\) of the early and late flat modes. Given a click in \(D\), the single-switch condition forces the early and late phases to be opposite, so
\[
\beta_H=j\sqrt{2\mu}\,c .
\]
The imaginary terms of the two windows cancel. Compare this mode to the reference. Write \(S=2\mu c^2\) and \(M=\min(S,R)\). Use passive splitting to bring both inputs to the same amplitude magnitude \(\sqrt M\) and interfere them on a balanced beam splitter. The two labelled outputs have amplitudes \(\sqrt{M/2}(j+1)\) and \(\sqrt{M/2}(j-1)\), up to a known convention and the common phase. One is vacuum and the other has mean occupation \(2M\). Accept a path label from that analyzer only when the difference counter \(D\) also clicks. A delay can hold the early-plus-late data until both steps are available. This uses relative phase and ordinary optical interference. [Banaszek, finite optical receiver for coherent signals](https://arxiv.org/abs/quant-ph/9901067).

For an allowed history, either the \(D\) input stays vacuum or the opposite path's labelled port stays vacuum. Thus the whole acceptance rule has zero wrong-label probability. Uniform or unequal pure collection losses on these readout ports preserve the vacuum condition. The count model assumes ideal identification of a photon arrival and no electronic dark counts. It uses a positive count in each required channel and does not infer an incident total photon number from missing counts. Losses before temporal mode formation or drift in the mode phases must be calibrated separately. An additional phase switch could also break the implication from \(D\) to the early and late phases.

This receiver uses no prepared auxiliary photons beyond the original finite coherent reference. Its two-count effect is a product of two linear optical tests, one of which acts on a mode absent from the earlier four-mode problem. Vacuum and the one-photon sector still give no exact path report under the unknown common phase. In that sector, differences of the allowed one-switch histories span the signal modes and a single amplitude also supplies the reference direction, as in the [temporal support argument](one-switch-temporal-exact-mark.md). The new detector attains the minimum nonzero signal-plus-reference photon number on some pulses by accessing the extra mode.

## Born probabilities and the time of the event

For a fixed allowed switch inside the middle window the two relevant optical modes are coherent product states. With detection efficiencies \(\eta_D\) and equal sign-port efficiency \(\eta_H\), the conclusive probability is
\[
q(v)=\bigl(1-e^{-\eta_D n_D(v)}\bigr)
      \bigl(1-e^{-2\eta_H M}\bigr).
\]
It vanishes outside the middle window. At any fixed history it is identical for the two input paths. Therefore for any initial path superposition the accepted sign probabilities equal its Born weights times the common acceptance. If the apparatus repeats independent preparations of the phase switch and makes a single durable copy on the first accepted pair of counts, the survival after \(m\) pulses is \((1-Q)^m\), where \(Q=\mathbb E[q]\). The mean number of pulses before the exact mark is \(1/Q\), and a report eventually occurs almost surely when \(Q>0\). Within an exposure the branch mark is released once the transition count and the sign count are both available. The first count alone marks a property of the phase disturbance. Adding a physical collapse at either count requires a dynamical rule beyond this optical processing.

For exactly one switch uniformly distributed throughout the three equal windows,
\[
Q_D=\frac13\left(1-\int_0^1 e^{-\eta_D\mu u^2 y^2}\,dy\right),\qquad
Q=Q_D(1-e^{-2\eta_HM}) .
\tag{1}
\]
Here \(Q_D\) is the probability of a transition count, and \(y=2\min(v,1-v)\) is uniform on \([0,1]\) conditional on a switch in the middle window. For \(\mu=R=1/4\) and \(\delta=\pi/4\), the ideal detector gives \(Q_D=0.0133832\) and \(Q=0.00526587\). With both efficiencies \(0.8\), it still gives exact reports at \(Q=0.00355578\) in the pure readout-loss model. At ideal efficiency, the subset with exactly two photons in the entire incident signal and reference contributes \(e^{-(3\mu+R)}(2M)\mu u^2/9\) to \(Q\) for this uniform-switch preparation. No higher input sectors are needed for that contribution.

## Compare irreversible choices at the two counts

Keep the temporal routing, phase generator and two detector records coherent in the reversal arm of the [protected-reference test](noise-routing-threshold-echo.md). Run with either the transition record alone or the transition and sign records held until the common inverse. If all writes can be reversed, ordinary unitary evolution gives unit direct return-weighted coherence. For a coherent switch register that is also reversed and projected onto its initial state, the two compared models use a branch projection on the trigger and an unresolved-subspace projection when there is no trigger. On each path the no-trigger return amplitude equals its no-trigger weight. Selected branches contribute zero cross-path coherence, so the respective predictions are \((1-Q_D)^2\) and \((1-Q)^2\). Both candidate models can preserve the observed forward count statistics. In the ideal example their returned coherences are \(0.973413\) and \(0.989496\), respectively. If the switch times are classical settings fixed per trial, use the corresponding survival factor squared at each setting and then average over the settings. The transition-count model needs an additional branch-selection process at a record that does not itself identify the path.

Use definite-path trials to calibrate dark-port leakage, branch balance and number loss. Independently vary the presence of a switch in the middle window, verify that \(D\) carries no sign information, and bound ordinary copies of both records. The difference-mode and early-plus-late operations require stable delay and phase control. Programmable time-bin processing has experimental precedents. The one-switch optical receiver and protected reversal described here are proposed tests, and coherent access to an analogous gravity record has not been established. [Bouchard et al., time-bin processing](https://doi.org/10.1103/PhysRevLett.133.090601) · [DiMario and Becerra, optical phase tracking](https://arxiv.org/abs/2007.02796).

The [checker](difference_mode_temporal_mark_check.py) propagates the optical modes, checks support and port losses on both paths, and verifies the count and reversal predictions.
