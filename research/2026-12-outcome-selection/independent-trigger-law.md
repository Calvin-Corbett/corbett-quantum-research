# An event law from competing local triggers

**Candidate physical rule.** Once a detector has physically separated its possible outcome channels, each channel can make a microscopic trigger. The triggers compete, and the first trigger latches one actual outcome. There is one common clock response, calibrated with the detector fed entirely into one channel. If the triggers are independent while the detector is ready and splitting a channel into equivalent subchannels preserves the detector's waiting law, the trigger rate of each channel is forced to be its squared-amplitude weight times the calibrated clock rate. This gives a single winner with Born probabilities. The calculation identifies the assumptions that make this a candidate for a law, and an echo experiment that could test a version with physical wavefunction collapse.

## 1. What the proposed mechanism has to supply

The [previous first-winner calculation](what-fixes-the-first-outcome.md) showed that the quantum state and currents leave a freedom in actual detector histories. Taking all outgoing jumps as permanent closes that freedom in a current model, but gives no independent reason why a macroscopic detector should realize those dynamics. Here the physical proposal to test is a race among local microscopic triggers that compete for the same latch. The clock response can be measured on a detector with one ready channel. The origin of the latch and interpretation of the actual trigger are independent physical assumptions.

Competing random events, branch refinement arguments for Born probabilities, and the quantum instrument for jumps all have precedents. The derivation here applies refinement to the *full waiting distribution*, gives a finite-error bound, and uses a control that has the usual final odds and total binary waiting law while failing a split test. [Yellott, probabilistic competition and choice](https://escholarship.org/uc/item/7z91732x). [Zurek, quantum branch refinement and Born probabilities](https://arxiv.org/abs/quant-ph/0405161). [Dalibard, Castin and Mølmer, quantum jumps in monitored systems](https://doi.org/10.1103/PhysRevLett.68.580).

## 2. Why the relative trigger rates must be Born weights

Let $P_j$ be the detector's orthogonal channel projectors and let $w_j=\|P_j\psi\|^2$ for the normalized incoming state. These weights are defined by the geometry of the split quantum state. They are inputs to the model, with no assumed individual trigger rates. During the waiting interval assume the weights are fixed. Given a channel of weight $w\in[0,1]$, let $S_w(t)$ be the probability that its candidate trigger has not fired by elapsed time $t$. Assume positive survival at finite times, continuity in time, absolute continuity when rates are used, a silent empty channel ($S_0=1$), and independent candidate triggers in the same physically balanced apparatus. All channels of the same weight have the same clock law. The first trigger ends the wait and latches the corresponding outcome.

Compare the detector when one channel has weight $x+y$ with the same detector when that channel consists of two independent subchannels of weights $x,y$, grouped under the same reported label. All other channels are held fixed. Assume equivalence of these two arrangements for the waiting distribution, for any $x,y\ge0$ with $x+y\le1$. By independence the no-click probability is a product. The common spectator factors are positive and cancel, leaving
$$
 S_{x+y}(t)=S_x(t)S_y(t).
$$
Set $L_t(w)=-\log S_w(t)\ge0$. Then $L_t$ is additive on nonnegative arguments with sum at most one. Positivity makes it monotone. Equal subdivisions give $L_t(k/n)=(k/n)L_t(1)$ on the rationals, and monotonicity extends that equality to the whole interval. Hence
$$
 S_w(t)=S_1(t)^w .
 \tag{1}
$$
Write $H(t)=-\log S_1(t)$, $h=H'$ and $S=e^{-H}$. It follows that the candidate trigger hazard in channel $j$ while the detector is ready is
$$
 \boxed{\lambda_j(t)=w_j h(t).} \tag{2}
$$
The experimental normalization $\sum_j w_j=1$ makes the total hazard $h(t)$. In particular
$$
 \Pr(j,T\in dt)=w_j h(t)S(t)\,dt,\qquad
 \Pr(j,T\le t)=w_j[1-S(t)] .
 \tag{3}
$$
If the calibrated pure-channel detector eventually triggers almost surely, so does the candidate on any incoming state and $\Pr(j)=w_j$. Conditional on a click, even at a fixed deadline, the winning label has the same weights. A stochastic realization uses independent mean-one exponential thresholds $U_j$, and the first channel for which $w_jH(t)$ reaches $U_j$ wins. The thresholds represent proposed physical randomness. The calculation fixes how the thresholds compete from the measurable pure-channel clock and the assumed equivalence of refinements. It supplies no microscopic origin for the thresholds or the latch. As one possible calibrated clock, the [positive-energy one-click detector](one-click-detector-and-record.md) has $H(t)=\alpha\log(1+t^2/\tau^2)$ and therefore a detector that begins with zero hazard. A constant rate from initial preparation is unnecessary.

### How local preparation equivalence supports the split condition

A version of the split condition follows from preparation equivalence for a fixed detector with three available channels that can be empty. Suppose each pure channel has the same calibrated waiting distribution, and the waiting rule for a pure superposition depends only on its channel weights, as in this candidate. Compare the mixture of the corresponding pure channel states with a phase-randomized ensemble of superpositions with the same weights. Both give the same density operator. More explicitly, purify the mixture as $\sum_j\sqrt{w_j}|j\rangle_{\rm det}|j\rangle_{\rm ref}$. Measuring the reference in its channel basis prepares the first ensemble, and measuring it in the discrete Fourier basis prepares the phase ensemble. Discard the remote outcome. If the detector's statistics are locally accessible and independent of the remote choice, both ensembles must give the same waiting distribution. The first ensemble has the calibrated survival $S_1(t)$. The second therefore satisfies $\prod_j S_{w_j}(t)=S_1(t)$. Applying this to $(x,y,1-x-y)$ and $(x+y,0,1-x-y)$ yields the refinement equation above. This reasoning assumes the law applies to the conditional pure preparations represented by both ensembles. It does not infer the existence of the triggers from the state description. [Hughston, Jozsa and Wootters, equivalent quantum ensembles](https://inspirehep.net/literature/2725255). [Simon, Bužek and Gisin, no signaling and dynamical linearity](https://arxiv.org/abs/quant-ph/0102125).

### A bound for approximately equivalent splits

For a fixed time suppose the hazard $f(w)=\lambda_w(t)$ is bounded in $w$, $f(0)=0$, and every single split has defect at most $\delta(t)$ in the additive hazard equation. Comparing $f(x/2)$ with $f(x)/2$, and splitting $(x+y)/2$, gives
$$
 \left|f\!\left(\frac{x+y}{2}\right)-\frac{f(x)+f(y)}2\right|
 \le 2\delta(t).
$$
Subtract the line $wf(1)$ to form $g(w)$. It vanishes at both endpoints. Express a point in $[0,1/2]$ as the midpoint of zero and twice the point, or a point in $[1/2,1]$ as the midpoint of one and twice the point minus one. This yields $\|g\|_\infty\le \tfrac12\|g\|_\infty+2\delta(t)$, or $\|g\|_\infty\le4\delta(t)$. For $m$ competing channels, couple each clock and its ideal version through shared Poisson candidates at the minimum of their rates and independent candidates at the residual rates. Until deadline $D$, the probability of any unmatched candidate is at most $4m\int_0^D\delta(t)\,dt$, capped at one. That bounds the total variation error of the first time-and-label record including the no-click result. This estimate is for a defect measured in rates. A small waiting-distribution error alone need not bound pointwise timing rates.

## 3. A binary rule that looks right until the time or split is tested

Use time units where $h=1$. Give a channel of weight $w$ the nonnegative hazard
$$
 \widetilde\lambda_w(t)
  = w+w(1-w)(2w-1)(1-2e^{-t}).
 \tag{4}
$$
For the binary weights $(w,1-w)$, the perturbations cancel in the total rate. The time to the first event is exactly unit exponential. The final outcome probabilities also agree with the squared-amplitude weights since $\int_0^\infty e^{-t}(1-2e^{-t})\,dt=0$. The joint statistics are different. At $w=3/4$ and $t=\log 2$, the first channel has clicked by $t$ with probability $0.3515625$, where (3) gives $0.375$. Making two equivalent subchannels of weight $3/8$ for the first channel while keeping the other weight $1/4$ reduces the no-click probability at the same deadline from $0.5$ to $0.4686617682$ in (4). Equation (1) predicts exactly $0.5$ for both arrangements.

The timed-label difference in this control also fails local preparation equivalence. The pure superpositions with weights $(3/4,1/4)$ and opposite phases give the same altered timed-label law under (4). The ensemble of separate pure-channel preparations with those same weights gives the unaltered law. These ensembles share a density operator. Thus this alternative can match final Born odds and the binary waiting distribution yet cannot serve as the timed record of a fixed local quantum detector for arbitrary inputs.

## 4. A local event instrument and a possible physical distinction

To specify a quantum state update for this candidate, use a sharp local latch: an event in channel $j$ projects onto $P_j$. During a wait in the fixed basis, in an interaction picture with no competing Hamiltonian, the conditional state stays unchanged. The unnormalized instrument for no event by time $t$ is $S(t)\rho$ and the density for an event with label $j$ at $t$ is
$$
 \mathcal I_j(dt)[\rho]=h(t)S(t)P_j\rho P_j\,dt .
 \tag{5}
$$
These maps are completely positive. They sum with the no-event map to a trace-preserving instrument up to any deadline. Physically the stochastic event is taken as actual and the latch is a classical record. If two detectors act on factorized local subsystems, their jump maps commute. For fixed settings and independent local clock laws, the joint label-and-time density is
$$
 h_A(t)S_A(t)\,h_B(u)S_B(u)
 \operatorname{tr}[\rho(P_j\otimes Q_k)]\,dt\,du .
$$
It is independent of the order used to apply the two local maps. Summing over the distant outcomes leaves the local Born marginal. This check uses commuting local detector maps. A relativistic field construction for these actual triggers remains a separate problem.

The additive waiting test concerns only the clock and coarse reported label. It does not imply that physically collapsing different fine subchannels has the same state update as collapsing the coarse label. A coarse jump $P=P_1+P_2$ preserves coherence inside $P$, while fine clicks that are physically actual and then grouped give $\sum_\ell P_\ell\rho P_\ell$. This is one reason the physical trigger should be identified by its interaction and record, rather than by a mathematical decomposition of the apparatus state.

Suppose the events in (5) change the physical state even in a coherent apparatus with no external reading. Prepare the candidate records reversibly, leave the apparatus at risk of a latch for time $t$, reverse the coherent preparation, and test recovery of the initial state. In an ideal experiment (5) predicts
$$
 \Pr(\text{recovery})=S(t)+[1-S(t)]\sum_j w_j^2 .
 \tag{6}
$$
The no-event component returns exactly. The contribution of a projected component to recovery is its squared overlap with the original state. For equal binary weights and calibrated survival $1/2$, the prediction is $3/4$. Exact unitary reversal predicts one if all relevant physical registers are coherently controlled. The [powered copying audit](../2026-09-catalog/artifacts/powered-copy-audit/powered_copy_audit.md) considered the fully collapsed endpoint. Here the prediction across delays uses the same pure-channel waiting curve that fixes the event law. The proposed comparison requires that the experiment calibrating $S$ leave the underlying trigger process intact and that ordinary losses in the reversal be measured separately. If a physical implementation of the trigger always exports uncontrolled information, this protocol cannot identify a collapse from the lost echo alone. [Bassi et al., physical collapse and interference tests](https://doi.org/10.1103/RevModPhys.85.471).

## 5. Checks and what remains

The [free-electron emission test](electron-photon-emission-selection.md) applies this instrument to a proposed sharp selection of the electron's path at photon release. The accepted electron–photon tomography limits a common-clock path projection to \(4.23\%\) at the reconstructed mean state. The 95th percentile of the upper bound from the archived tomography posterior is \(9.96\%\). The constraint uses the accepted pair ensemble and path-preserving evolution before the calibrated electron analyzer.

The [three-path checkpoint test](three-path-selection-clock.md) extends this comparison to time-local coherence data and unequal path hazards. It bounds the independent sharp trigger by the smallest eigenvalue of a measured compression. In the one-field noise example that rate vanishes even though each pair of paths loses coherence.

The [nanowire timing check](nanowire-trigger-race.md) tests a physical race in the public amplifier output. A shared superconducting nanowire violates the first-of-unchanged-reports rule under two-photon illumination. Its electrical threshold can respond collectively, so a timestamp for that pulse cannot calibrate an independent single-photon trigger without further modeling.

Independent numerical integration of (4) gave a final first-channel probability $0.7500000000$, a timed first-channel probability $0.3515625000$, and split versus unsplit survival $0.4686617682$ versus $0.5000000000$. Direct matrix calculations for 100 random bipartite states and local detector bases (seed 20261209) reproduced the order-independent outcome densities and distant-setting-independent marginals to $7\times10^{-16}$ or better. A separate controlled-copy, jump-average and inverse-copy calculation gave recovery $0.50$, $0.75$, $0.915$ and $1$ at survival $0$, $0.50$, $0.83$ and $1$.

The candidate's physical content is a real microscopic latch with independent, amplitude-weighted channels and an ordinary local probability law. The derivation pins down its timing and winner statistics if equal-trigger calibrations and the split or preparation-equivalence condition hold. The remaining task is to find an interaction in matter or fields that produces actual latches with those properties, including in an apparatus whose record could otherwise be coherently reversed.
