# Does a detector choose at a collision or during the buildup of charge?

**Result.** A detector model can put sharp outcome selection at a multiplication transition or give it a continuous rate proportional to the live charge. The two laws below give identical current traces, click statistics and average recovered coherence even when grouped by the discrete avalanche history. They give different **coherence as a function of avalanche duration**. In a linear branching model with both gain and loss, the full coherence-weighted timing distribution is rescaled by one constant. This supplies a test of the physical trigger when impact ionization is the proposed source of selection.

## What the detector does

In a semiconductor avalanche detector, a collected carrier accelerates in the bias field and generates further electron–hole pairs by impact ionization. A carrier can also leave the active region. The growing current develops a measurable leading edge, and the readout electronics turn a threshold crossing into a timestamp. Device calculations distinguish the rise and its jitter from the later spread and saturation of the current. Current pick-up and threshold sweeps have been measured, including different timing-versus-threshold curves for 20 µm and 100 µm devices in Fig. 9(b). [Windischhofer and Riegler, avalanche statistics](https://doi.org/10.1016/j.nima.2021.165327) · [Groves et al., diode buildup](https://doi.org/10.1109/TED.2005.850943) · [Acconcia et al., ``2.2.3 and 3.3](https://doi.org/10.1364/OE.491400).

Use a reduced model with a controllable seed of size \(n_0\) and threshold \(N>n_0\). Each of \(n\) active units produces a new unit at rate \(a\) or disappears at rate \(b\). The path stops at \(0\) or \(N\). This is a one-species, pre-saturation approximation. Actual semiconductor models distinguish carrier species, transport, space charge and the electronics. Take two alternative source labels \(j=0,1\), with identical gain processes in the corresponding detector branches. A record of activity can be common to both branches. In the model a common transition is implemented by one jump proportional to \(\sum_j|j,m\rangle\langle j,n|\). Two separate jumps labelled by \(j\) would already give the environment the outcome. This is the same distinction as in the [failed-avalanche test](failed-avalanche-selection-test.md). Here both proposed selectors can operate throughout one growing pulse.

To measure coherence, start the source in a Bell pair with a protected reference. When the avalanche hits \(N\), record the threshold and time without reading the port. Then coherently reset the branch-dependent internal pointer. Absent any outcome-resolving leakage, the echo returns the original Bell pair. A sharp selection in the source basis before the echo gives the corresponding classical mixture. The conditional phase-corrected \(X\otimes X\) correlation is then \(V\), the probability of surviving without that selection. The positive threshold record carries timing and is common to both alternatives. Ordinary port-resolving readout before the echo would defeat this test.

## Two possible microscopic triggers

Write \(R=a+b\). Let \(n_i\) be the successive populations before absorption, \(\Delta t_i\) the dwell times, \(J\) the number of transitions, \(T=\sum_i\Delta t_i\) the time to the threshold on successful trials and \(A=\sum_i n_i\Delta t_i\) the time integral of the active population.

- At each microscopic multiplication or loss transition, the first law selects a label with probability \(1-\eta\) if none has been selected. An unmonitored transition then contributes a factor \(\eta\) to the recoverable coherence, giving \(V_{\rm step}=\eta^J\). In a gain-only chain every transition is multiplication.
- During each residence at population \(n\), the second law selects a label at hazard \(\kappa n\) until the first selection. It gives \(V_{\rm dwell}=\exp(-\kappa A)\).

Both proposed selecting events choose with the current Born weights in the source basis, leave the analog activity path unchanged, and retain the selected label. These assumptions define candidate laws. They are extra premises beyond the branching model for electrical amplification.

For any fixed discrete path, the waiting times are independent exponentials of rate \(Rn_i\). This remains true when conditioning on absorption at \(N\) before extinction, provided there is no finite time gate. Consequently each \(n_i\Delta t_i\) is an independent exponential of rate \(R\), and
\[
 \mathbb E[e^{-\kappa A}\mid (n_i)]=
 \left(\frac{R}{R+\kappa}\right)^J.
\]
At \(\eta=R/(R+\kappa)\) the two laws agree on all ordinary electrical records and on the average echo in every group defined using the discrete path alone. That includes experiments that bin only by threshold or accept only avalanches that never backtrack. The agreement does not use a large-threshold limit.

More generally, if the exit rate is \(q(n)\) and the continuous selection rate is \(k(n)\), the matched per-transition factor for an integrated echo is \(q(n)/(q(n)+k(n))\). The uniform time rescaling below requires a constant ratio \(k(n)/q(n)\).

### If only multiplication events can select

A carrier leaving the region need not trigger a selection in a microscopic impact-only hypothesis. Then \(V_{\rm impact}=\eta_{\rm birth}^{\,B_+}\), where \(B_+\) counts births. From \(n_0=1\), a successful path to threshold 2 necessarily contains just one birth, so the two laws match there at \(\eta_{\rm birth}=\eta=R/(R+\kappa)\). At a higher threshold every detected path with a loss has \(B_+<J\), so its average visibility is strictly higher in the impact-only model at the same calibration. For \(N=3\) and \(p=a/R,\ q=b/R\), the unnormalized expected echoes are
\[
 U_{\rm impact}=\frac{p^2\eta^2}{1-pq\eta},\qquad
 U_{\rm dwell}=\frac{p^2\eta^2}{1-pq\eta^2}.
\]
A successful path has two final upward steps and can have any number of \(2\to1\to2\) loops. Each loop adds one birth and two activity changes. Both formulas use the same hit probability for normalization. Thus scanning the threshold after a common single-transition calibration already separates impact-only selection from continuous exposure when losses occur. The following timing law addresses the closer all-transition model.

## The full timing law that separates them

For a fixed discrete path, weighting its holding-time density by \(V_{\rm dwell}\) gives
\[
 \prod_i Rn_i e^{-(R+\kappa)n_i\Delta t_i}
  =\eta^J\prod_i (R+\kappa)n_i e^{-(R+\kappa)n_i\Delta t_i}.
\]
Compared with the ordinary path, the normalized weighted dwell times are shortened by factor \(\eta\). The prefactor is exactly the step model's \(\eta^J\). The equality survives summing over any number of losses or recrossings before the threshold.

For a Borel set of times \(B\) and any accepted group \(G\) defined by the discrete history, form the experimentally estimable measure
\[
 M_\ell(B)=\mathbb E_\ell[(X\otimes X)\,\mathbf 1_{\{T\in B\}}\mid G].
\]
Here \((X\otimes X)\) denotes the \(\pm1\) readout following the echo. This measure is nonnegative in the ideal models. The full prediction is
\[
 M_{\rm dwell}(B)=M_{\rm step}(B/\eta).
\]
In particular the mean time under this coherence weighting satisfies
\[
 \frac{\mathbb E_{\rm dwell}[T(X\otimes X)\mid G]}{\mathbb E_{\rm dwell}[X\otimes X\mid G]}
 =
 \eta\frac{\mathbb E_{\rm step}[T(X\otimes X)\mid G]}{\mathbb E_{\rm step}[X\otimes X\mid G]} .
\]
The unweighted threshold-time distribution is exactly the same in the two models. Resolving individual collisions is unnecessary for this distributional test if the gain/loss model has been calibrated independently. An independent additive timestamp error convolves both measures with the same kernel and adds its mean to both normalized means. A measurement gate on measured \(T\) must be included as censoring, since it breaks the discrete-path conditioning in this derivation.

In a gain-only example with \(n_0=1,N=9,\eta=0.9\), both laws have mean \(V=0.9^8=0.43046721\). The mean threshold time in the ordinary data is \(H_8/a=2.717857/a\), where \(H_8\) is the eighth harmonic number. The coherence-weighted mean is \(2.717857/a\) in the step model and \(2.446071/a\) in the dwell model. These are model values in units of the calibrated gain rate, without fitting an actual diode.

## A controlled pause

A complementary experiment pauses the transitions for a calibrated interval \(\Delta\) at population \(n_*\), keeps the pointer occupied, and then resumes the same gain/loss process. On trials crossing \(n_*\), both candidates predict the same additive latency and the same transition counts. The step model predicts no change in \(V\) from the pause. The dwell model predicts the multiplicative factor \(\exp(-\kappa n_*\Delta)\) if the proposed physical coupling remains active at the same rate. In the gain-only example, pausing at \(n_*=4\) for \(1/a\) multiplies the dwell-model visibility by 0.641180. Direct \(A\) and \(J\) measurements can support a joint model with \(V=\eta_{\rm step}^J e^{-\kappa A}\). At fixed \(J\) the slope of \(\log V\) against \(A\) is \(-\kappa\).

A reversible gain emulator can first check the protocol using a physical occupation register, common transition pulses and a branch-independent clock, plus a deliberate known dephasing channel to validate the predicted visibility change. Interleave hold times, verify common gain, measure leakage and repeat with the gain disabled to calibrate ordinary memory decay. A paused device must preserve the coupling under test. For example, switching off the bias can change environmental fields as well as arrest growth, so that operation needs its own calibration. A commercial detector's analog trace establishes electrical multiplication and timing. This echo additionally needs access to the coherence of the two alternatives, which a conventional port-resolving SPAD assembly has no demonstrated ability to return at its threshold.

The amplifier makes a small charge signal readable. Which physical interaction, if any, causes a sharp outcome during that buildup is a separate question. Measuring coherence during the process would test the placement and kind of proposed event. A nonzero loss by itself could also arise from ordinary information leakage.

## Reproduction

Run `python research/2026-12-outcome-selection/verify_avalanche_selection_timing.py`. The checker compares the holding-time identity with independent finite-ladder first-passage recursions and direct quadrature, checks that threshold-time contrasts persist with backtracking and loss, and evaluates the controlled-pause example.
