# Can detector thermodynamics fix the first click?

**Result.** Channel-resolved thermodynamic rate ratios can remove the freedom in a first-click law at nonzero current. The total entropy and the net currents alone cannot do so. There is a sharp lower bound on departures that must return to ready for a detector with a finite entropy budget. At equality, the first-click odds are the Born weights if the calibrated net currents have those weights. Ordinary thermodynamics does not require equality. In a simple ready-state detector, equal bath biases generally fail to give the equality law on an unbalanced quantum input.

## 1. What a heat calibration determines

Use the [ready-to-label detector](what-fixes-the-first-outcome.md), with a Markov ready state and active states \(j\). The only transitions are between ready and each active state. No transition directly changes one active label into another. Let \(R(t)>0\) be the ready probability and \(P_j(t)\) the active probabilities. For the main model, take \(P_j=w_j(1-R)\) on a fixed quantum preparation, where \(w_j\) are its Born weights and \(R\) is strictly decreasing. Write \(J=-\dot R>0\), \(J_j=w_jJ\), and restrict to the outcomes of positive weight. The forward and reverse **probability flows** are
\[
F_j^+=J_j+K_j,\qquad F_j^-=K_j,\qquad K_j\ge0 .
\]
The rates are \(u_j=F_j^+/R\) and \(v_j=F_j^-/P_j\). The unknown \(K_j\) counts matched traffic that leaves the net current unchanged.

If an independent local detailed-balance calibration gives the microscopic ratio \(\kappa_j=u_j/v_j\), then
\[
v_j=\frac{J_j}{\kappa_j R-P_j},\qquad u_j=\kappa_j v_j .
\tag{1}
\]
At nonzero current a wrong sign of the denominator excludes that calibration or the proposed Markov model. At equilibrium, \(J_j=0\) and \(\kappa_j R=P_j\), the measured ratio and populations leave the traffic undetermined. A bath entropy increment is \(\log\kappa_j\) per forward switch in a single thermodynamically resolved channel. Parallel microscopic pathways with different heat must be resolved or included in the model. [Seifert, stochastic thermodynamics](https://arxiv.org/abs/1707.03759)

The affinity of the *flows* is \(a_j=\log(F_j^+/F_j^-)=\log\kappa_j+\log(R/P_j)\). The total dimensionless entropy production rate is \(\sigma=\sum_jJ_j a_j\). Under local detailed balance this combines the bath contribution and the time derivative of the Shannon entropy of the resolved detector states. Mean heat alone omits the latter contribution. Ordinary thermodynamics relates net transport, activity, and entropy production. The quantity of interest here is the first departure from ready and whether it has already made a protected quantum state irreversible. [Shiraishi, Funo and Saito](https://arxiv.org/abs/1802.06554) [Dechant](https://arxiv.org/abs/2110.01141)

If the bath biases \(\kappa_j\) are all the same, the conditional first mark at time \(t\) is proportional to \(w_j/[1-P_j/(\kappa R)]\) where all currents are positive. It generally favors the higher-weight channel more strongly than the Born rule. For example when \(w_A=0.7\), \(R=0.6\), and \(\kappa=1\), the first-label share at that time is \(7/9\) on \(A\), while its share of the net current remains \(0.7\). This is a constraint on this one-ready-state model with separately calibrated biases. A detector with further microscopic states in its ready sector may have a different rate law.

## 2. The required extra assumption and how to measure deviations

Write \(K=\sum K_j\), \(b=K/J\) and \(a=\sigma/J\). The ratio for each outgoing channel is \(K_j/J_j=1/(e^{a_j}-1)\). Convexity and the weights \(w_j\) therefore give
\[
b\ge \frac1{e^a-1} .
\tag{2}
\]
Equality occurs precisely when the active channels have the same flow affinity. The first-label probabilities at that time are then \(F_j^+/\sum_iF_i^+=w_j\). This yields a concrete extra assumption: the detector uses the fewest reverse transitions compatible with its net currents and entropy production. It is a possible condition for a designed detector. The second law itself does not enforce it.

There is a quantitative version. Let \(p_j=F_j^+/(J+K)\) be the distribution of first directions at a given exit time, and let \(m_j=F_j^-/K\) be the reverse direction distribution. Rearranging the edge entropy gives the exact identity
\[
e\equiv a-\log(1+1/b)
 =(1+b)D(p\|m)+bD(m\|p),\qquad w=(1+b)p-bm .
\]
Using natural logarithms, Pinsker's inequality gives
\[
\operatorname{TV}(p,w)\le b\sqrt{\frac{e}{2(1+2b)}} .
\tag{3}
\]
Thus the observed extra entropy above that required for the measured traffic bounds the possible first-label bias. Mixing the instantaneous bound with the first-exit density gives the same type of bound for first labels through a hold interval. These statements assume finite positive traffic on channels with nonzero current; irreversible cases are limits.

At equality the bath biases must obey \(\kappa_j=(P_j/R)e^a\). Since \(P_j=w_j(1-R)\), a fixed ratio of ordinary thermal biases cannot enforce equality for arbitrary input Born weights in the stated model. A candidate mechanism would need a missing branch-dependent factor, or a refinement of the ready state for which (1) has different populations. Thermodynamics supplies ways to measure that factor. It does not supply an autonomous law making the underlying jump actual.

Even knowing \(R(t)\), the first-exit survival, and \(\sigma(t)\) leaves a first-label ambiguity. For \(R=e^{-t}\), equal \(w_j\), and constant reverse rates \(v_A=1\), \(v_B=1/3\), set \(K_j=v_jP_j\). At the deadline \(R=1/2\) the first label is \(A\) on \(54.9600\%\) of the trials that have triggered. Swapping the reverse rates preserves all ready and active occupations, the total entropy history, and the first-exit survival, while the \(A\) share becomes \(45.0400\%\). These are finite rate experiments on this interval. The nonselective detector statistics and heat alone did not fix the first result.

## 3. A finite entropy budget forces failed attempts

Initialize all trials in ready. Let \(S(T)\) be the probability there has been no departure by \(T\), and \(r_f=R(T)\). The first-exit hazard is \((J+K)/R\). Consequently
\[
\log\frac{r_f}{S(T)}=\int_0^T \frac{K}{R}\,dt=W,\qquad
r_f-S(T)=\Pr(\text{currently ready and previously left ready}) .
\tag{4}
\]
A pointwise entropy bound \(a\le a_{\max}<\infty\) implies \(S(T)\le r_f^{\,1+1/(e^{a_{\max}}-1)}\) where it holds throughout. For example \(a_{\max}=\log3\) and \(r_f=1/2\) imply that at least \(14.64\%\) of all trials have left ready and returned by the deadline. A finite-rate start from a completely empty active sector typically has divergent flow affinity right at onset, so a total entropy budget is more practical.

Let \(E\) be an upper bound on \(\int_0^T\sigma\,dt\). Use \(r=R(t)\) as the variable. Jensen's inequality in (2), or the entropy identity above, shows that the smallest possible entropy for a given total reverse ratio \(b(r)\) uses common flow affinity. The best possible first-exit survival is thus found by minimizing
\[
W=\int_{r_f}^1\frac{b(r)}{r}\,dr,\qquad
\int_{r_f}^1\log(1+1/b(r))\,dr\le E.
\]
For an unconstrained model the unique optimal ratio is
\[
b_*(r)=\frac{\sqrt{1+4\Lambda r}-1}{2}.
\tag{5}
\]
Indeed the pointwise convex optimization for the budget multiplier \(\Lambda>0\) sets \(b_*(b_*+1)=\Lambda r\), with the entropy integral equal to \(E\). The minimum hazard cost is \([u-\log(1+u)]_{u(r_f)}^{u(1)}\) with \(u(r)=\sqrt{1+4\Lambda r}\).

For a specified physical return-rate cap \(v_j\le L\), put \(b_{\max}=L(1-r)/J\). The optimum becomes \(\min(b_{\max},b_*)\), with the multiplier recalibrated. It is realizable in the Markov model by \(K_j=w_jJb\), respects the finite return rates, and has a minimum feasible entropy \(E_{\min}=\int_{r_f}^1\log(1+1/b_{\max})\,dr\). The uncapped optimum from a fully ready initial state can require divergent return rates at the start, so a claim about a finite-speed device should use the capped result. The cap also makes the physical rate-ratio calibration distinct from the population-dependent flow affinity.

For \(R=e^{-t}\), \(r_f=1/2\), and \(L=3\) in units of the occupancy decay rate, the minimum feasible budget is \(0.49041463\) in units of \(k_B\). If \(E=0.65\), the optimal upper bound on \(S(T)/r_f\) is \(0.71513935\). Allowing the remaining entropy to be hidden in the apparatus cannot increase that bound if the stated \(E\) still bounds the entropy production of the resolved channels.

## 4. Test the trigger without using its report

First calibrate the ready and active occupations, the heat associated with resolved transitions, and a cap on their reverse rates. Then hold an initially entangled source and reference against the same detector, and examine the runs whose pointer is ready at the deadline. If the proposed first departure physically destroys source-reference entanglement, every ready run that returned after a departure has lost that resource. The recoverable reference coherence, or twice the corrected Bell fidelity minus one, is at most \(S(T)/r_f\). Thus the example above predicts at most \(0.71514\) in the ready cohort even if every run without a departure is preserved perfectly. A calibrated recovery above that limit would exclude the first-attempt rule in this apparatus. Lower recovery can also arise through uncollected records, so the [protected-reference control](failed-avalanche-selection-test.md) is needed to assess that direction.

Individual thermal tunneling trajectories and entropy production have been measured in single-electron devices. That supplies a precedent for the needed calibration of a resolving detector. It does not establish a selection law or a measured example of this star with a protected reference. [Koski et al.](https://www.nature.com/articles/nphys2711) [Schwarzhans et al., autonomous detector model](https://doi.org/10.1103/wm5p-tjtg)

The [reproduction](entropy_first_trigger_check.py) checks 344 entropy, rate-cap, first-time and bath-bias cases. The key physical choice remains whether the first microscopic departure is a permanent quantum event. The entropy constraint gives that proposal a numerical prediction even on the runs whose detector finishes blank.
