# Did the threshold choose a path, or did the choice happen earlier?

16 December 2026 · [Protected-reference test](gravity-record-erasure-test.md) · [Causal threshold receiver](causal-exact-threshold-record.md) · [Post-flag speed bound](flag-local-record-speed-limit.md)

A probe can reach 99% confidence in a path and still allow perfect recovery of the initial entangled state on a calibrated 2% of trials. We derive a protected-reference test that distinguishes an objective projection at that confidence threshold from a projection that can happen earlier. Both laws give the same public threshold statistics as an ordinary monitor. We also find an exact ambiguity. A hidden projection clock proportional to probe strength has the same effect on the source and public record as ordinary loss of the complementary probe output. Independently controlling that output is essential to testing the clock.

## Monitor the two paths and stop at a fixed confidence

Hold two orthogonal paths \(j=0,1\) without transitions and prepare the source and an isolated reference in \((|00\rangle+|11\rangle)/\sqrt2\). Model the probe by short coherent pointer pulses with real branch amplitudes. After a beam splitter of efficiency \(0<\eta\le1\), measure the accessible output in the quadrature that carries path information. The public increment \(dY\) has unit noise variance per unit time and conditional means \(u_j(t)dt\) for a held path. The settings can depend on earlier public outcomes. Define the observed contrast \(g=u_1-u_0\), the measured information time \(Q=\int g^2dt\), and the log likelihood \(\ell=\log(P_1/P_0)\) for the entire observed history, beginning at zero. Gaussian likelihoods give \(d\ell=g[dY-(u_1+u_0)dt/2]\). In information time the held-path laws are

\[
\ell(Q)=B_Q+(2j-1)Q/2 .
\tag{1}
\]

This follows by the Brownian time change for the continuous martingale \(\int g\,dB\). Take bounded settings in each finite calendar window and assume enough total information for the stop to occur almost surely. Distinct calendar times can have the same information time. Stop at the first \(|\ell|=L\) and write \(Q_*\) for the stopping value of \(Q\). Under an equal reference prior the sign gives the favored path, with posterior error \(\epsilon=(1+e^L)^{-1}\). A finite regular Gaussian record keeps both likelihoods positive. It supplies no exact path result. For threshold stopping of a continuous quantum signal and the equivalent clock in this repository, see [Gasbarri et al.](https://doi.org/10.22331/q-2024-03-20-1289) and the [causal threshold receiver](causal-exact-threshold-record.md).

The unused beam splitter port carries the remaining path displacement. For a given full public history its overlap between paths is \(\exp(-\lambda Q_*)\), with

\[
\lambda=\frac{1-\eta}{8\eta}.
\tag{2}
\]

Indeed, the overlap of two real coherent pointers with quadrature means separated by \(g\sqrt{dt}\) in unit variance is \(\exp(-g^2dt/8)\). The unused port has separation squared \((1-\eta)g^2dt/\eta\). Multiply the overlaps along the common history. This assumes a calibrated pure vacuum loss port, real displacements, and no other unread branch-dependent coupling. Known phases can be corrected. The ratio in (2) refers to the physical port transfer at fixed observed contrast, which must be calibrated independently of Bell recovery.

## Reverse the recorded weak update with a heralded filter

At the threshold apply a diagonal filter to the source. Attenuate the amplitude of the favored path by \(e^{-L/2}\) and leave the other amplitude unchanged. This is the likelihood-balancing inverse of the recorded weak measurement. A second outcome collects filter failures. For any stopped history \(y\), the filter gives an equal probability density \(m(y)=\min(P_0(y),P_1(y))\) on both held paths. Its successful output has equal diagonal Bell weights and the conditional contrast of the unused-port overlap. The equality \(m=\epsilon(P_0+P_1)\) holds pointwise at this ideal threshold. Thus the all-trial filter pass probability is \(2\epsilon\), and successful Bell trials have the same distribution of \(Q_*\) as the unfiltered Bell trials. The accepted-trial fidelity in each fully resolved information-time bin is

\[
F_{\rm pass}(Q_*)=\tfrac12[1+\exp(-\lambda Q_*)] .
\tag{3}
\]

For a wider bin, average the exponential over the observed pass times in that bin. Finite sampling can overshoot \(L\). In that case use the actual likelihood in the filter and the actual accepted-history weights. The reversal filter is established and a superconducting-qubit implementation has been demonstrated. Applying it at the Gaussian first crossing with a protected reference and separately calibrated unused port is the proposed test. [Korotkov and Jordan](https://arxiv.org/abs/cond-mat/0606713) · [Katz et al.](https://arxiv.org/abs/0806.3547).

## Two sharp laws with identical ordinary records

Consider two local candidate laws for the held source. A sharp event projects on the path, with the two probabilities equal to the conditional path weights when it occurs. A stable latch can then store that path. With path-preserving Gaussian measuring operators, the projection and monitoring maps are diagonal in the same basis. If the latch is kept unread and contributes no further coupling, their joint public record and final path probabilities have the same law as ordinary monitoring. A path measurement at the end gives the original Born weights, and a clock that guarantees one projection across all histories gives the same marginal weights for its first label. A threshold sign alone has the error \(\epsilon\). Assigning its favored sign to the exact event on every trial would fail the held-path controls on the histories where the sign is wrong.

1. **Threshold law.** The first confidence crossing triggers projection on a fixed fraction \(r\) of runs, independent of the prior record. If \(r=1\), exactly one path is selected at the first crossing. If \(r<1\), the candidate specifies this early event on that fraction and needs separate dynamics for subsequent selection on the rest. The surviving Bell contrast is \((1-r)\exp(-\lambda Q_*)\).
2. **Earlier clock.** During the hold, propose an independent Poisson projection clock of rate \(\kappa\,dQ\) per information increment. Before the flag it may or may not have fired. Its first event is permanent on the held paths and can feed the same latch. A sufficiently long continuing exposure gives one event almost surely for \(\kappa>0\). The surviving Bell contrast at the flag is \(\exp[-(\lambda+\kappa)Q_*]\).

Either rule leaves the filter pass probabilities intact, even after sorting by \(Q_*\). To see this for an earlier clock, move the unread commuting projection through the diagonal public measurement and filter. It removes the off-diagonal term and leaves both diagonal terms intact. No projection is required for the ordinary threshold. The candidate process in these laws is the extra path projection, with either the measured crossing or the independent clock supplying its time. Neither clock derives the projection from the force interaction.

At fixed efficiency, a threshold event contributes a constant factor to the calibrated contrast in every information-time bin. A clock operating before the threshold gives an exponential in the accumulated information. An average over all crossing times can make the two laws agree for a single threshold. Per-bin contrast separates the laws as specified. An arbitrary threshold law allowed to choose its event fraction as a function of the full past could reproduce the earlier clock's effect at this one terminal test. A tap at an earlier stop would be needed to distinguish those versions.

## Exact ambiguity with ordinary loss and a control that breaks it

For the earlier clock, replacing \(\lambda\) by \(\lambda+\kappa\) in an ordinary loss model produces the same full retained-record instrument on the source and reference. At fixed observed \(g\), the equivalent ordinary efficiency is

\[
\eta_{\rm equiv}=\frac{1}{\eta^{-1}+8\kappa} . \tag{4}
\]

This equality holds history by history, including observations made before the threshold. More confidence data or finer time bins alone cannot identify \(\kappa\). Keep the observed port unchanged and independently characterize the lost port on both separately prepared paths. If this output can be retained coherently, read its complementary quadrature and correct the recorded phase, or coherently undo its controlled displacement. In this ideal meter either operation removes the ordinary factor \(e^{-\lambda Q_*}\) while leaving a sharp projection's factor. Compare with runs with a calibrated fraction of that port deliberately discarded. Measure the filter pass rate, Bell overlap weighted by the pass rate, and their crossing-time dependence. Keep the reference out of the feedback. Ordinary hidden records outside the calibrated port must be bounded separately, for example by matched force-off runs and [independent leakage controls](gravity-erasure-leakage-controls.md).

For a gravity test the public signal would be read from a sensor coupled to the source's path-dependent force. The pure coherent pointer and port access are apparatus hypotheses for that sensor. A fundamental field that carries its own inaccessible noise or records would require an independent calibration or a different implementation. Stochastic gravitational sourcing from a monitored signal provides a framework for such a hypothesis. It supplies no empirical value for \(\kappa\) in this test. [Tilloy and Diósi](https://doi.org/10.1103/PhysRevD.93.024026).

## Worked benchmark

For \(L=\log 99\), the filter passes on **2%** of Bell trials. The Laplace transform of the held-path information time follows from the first-exit equation in the causal threshold receiver, with its clock equal to \(Q/2\):

\[
\mathbb E[e^{-sQ_*}]=\frac{\cosh(L/2)}{\cosh(L\sqrt{1/4+2s})} .
\tag{5}
\]

The two held paths have the same first-exit time distribution by reflection. Equation (5) and the pointwise filter weight give mean accepted fidelity **1.000** at perfect efficiency, **0.883** at \(\eta=0.8\), and **0.695** at \(\eta=0.5\) under ordinary loss. At physical efficiency 0.8, an earlier clock of strength \(\kappa=0.09375\) gives the same **0.695** and the same retained-record instrument as ordinary efficiency 0.5 with the observed contrast held fixed. Recovering the unused port would raise the pure-loss case to **1.000**, and the earlier-clock case to **0.740**. A threshold event fraction of **49.14%** at efficiency 0.8 also gives average fidelity **0.695**. Across information-time bins it gives a constant extra contrast factor. The earlier clock gives a falling exponential.

The [checker](threshold_reversal_event_clock_check.py) verifies the filter and sharp-event maps on finite Gaussian records, checks (5) against a numerical first-exit boundary-value solution, and reproduces the benchmark. These predictions and the gravity implementation have not been tested here.
