# When does a detector keep the same event law after coarse graining?

**Result.** A microscopic minimal Bell law gives the same timed label record as its coarse minimal law exactly when two quantities vanish. There must be no counterflow canceled by summing the microscopic currents, and the earlier label record must add no information about the next label hazard once the present label and time are specified. An exact bound controls the difference between whole-record laws when either quantity is small. A two-route detector model shows how an internal reset can remove the earlier route's effect on timing while leaving the pooled click curve exactly unchanged.

## Which information has to survive?

The [continuous-record work in PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11) studied readability of a continuous record under its specified interface. The [fast-state example](fast-sector-jump-limit.md) showed that matching the effective wave dynamics can leave different individual Bell paths. Here the retained object is the sequence of physical labels and their change times, for a fixed forward preparation. If a proposed effective law keeps additional state, such as a conditional quantum state, any history test must hold that state fixed as well.

Let $X_t$ be a nonexplosive fine minimal Bell process with finite expected count on the test window and Born weights $p_x(t)$. Partition its states into detector labels and let $Y_t$ be the label of $X_t$. A proposed effective law uses the same initial label distribution and coarse Bell rates derived by summing the microscopic currents between projector blocks and then taking the positive part. Assume the effective law is conservative on the test window. Values at unoccupied states can be ignored. The construction uses the minimal jump rate from [Dürr et al.](https://arxiv.org/abs/quant-ph/0303056). Exact Markov aggregation for every initial distribution under equal block-exit rates is the classical strong lumpability condition. The result below uses the observed conditional hazard in one preparation and also accounts for loss of directed current when the Hamiltonian currents are combined. [Ball and Yeo](https://doi.org/10.2307/3214762)

## A bound for the full record, including the times

For distinct coarse labels $i,j$ let $G_{ij}$ be the net current from $i$ to $j$, and let $F_{ij}$ be the sum of all positive fine currents in that direction. Antisymmetry gives $G_{ij}=F_{ij}-F_{ji}$. Then

$$
 F_{ij}-[G_{ij}]_+
 =F_{ji}-[G_{ji}]_+
 =C_{ij}:=\min(F_{ij},F_{ji}).
$$

The public past $\mathcal{G}_{t-}$ includes all earlier visible labels and transition times. Let $a_j(t)$ be the conditional intensity for the next observed jump to $j$, obtained by conditioning the fine exit rate on that past. On runs currently in label $i$, its mean is $\bar b_{ij}=F_{ij}/p_i$ where $p_i=\sum_{x\in i}p_x$. The proposed minimal rate is $b_{ij}=[G_{ij}]_+/p_i$. Define

$$
 M_T=\int_0^T \mathbb E\left[
      \sum_{j\ne Y_{t-}}|a_j(t)-\bar b_{Y_{t-}j}(t)|
      \right]dt,\qquad
 B_T=2\int_0^T\sum_{i<j}C_{ij}(t)\,dt .
$$

The total variation distance between the two full path laws on $[0,T]$ is at most $\min(1,M_T+B_T)$. Here is a coupling proof. Start the two paths with the same label. While the entire histories agree, draw paired jumps to $j$ at the common rate $\min(a_j,b_{ij})$ and unmatched jumps at the two residual rates. Their first mismatch has intensity $\sum_{j\ne i}|a_j-b_{ij}|$ until that mismatch. The probability of any mismatch is bounded by the integral of the expected intensity along the fine-derived history. Using the triangle inequality and $p_i(\bar b_{ij}-b_{ij})=C_{ij}$ gives the bound. With unequal starts one adds the total variation distance of the initial label distributions. No division by a uniform lower bound on Born weights is needed. The same construction bounds the error in any function of the record, including a first click or a deadline decision.

The two laws are equal exactly when $M_T=B_T=0$. Sufficiency follows from the coupling. For necessity, equal laws have equal predictable intensities in the record's own filtration, so $a_j=b_{ij}$ almost everywhere along the record. Taking conditional means gives $\bar b_{ij}=b_{ij}$ on occupied labels and therefore $B_T=0$. The same equality of intensities then gives $M_T=0$. If the effective law uses the directed rates $\bar b$, only the memory term remains in the bound. This retains balanced traffic that a coarse *minimal* law would drop.

Both assumptions are substantive. In a stationary four-state Bell cycle $a_1\to b_1\to a_2\to b_2\to a_1$, give the state uniform amplitudes and the forward and reverse Hamiltonian matrix entries $+i\hbar k$ and $-i\hbar k$. A scalar shift can make the Hamiltonian nonnegative. Each microscopic exit has rate $2k$. Group the two $a$ states into label $A$ and both $b$ states into $B$. The public record is an exact two-state Markov chain and $M_T=0$. Opposite traffic cancels completely in $G$, so the coarse minimum freezes. The record error is exactly $1-e^{-2kT}$, the probability of any visible jump in the true path. The next example gives $B_T=0$ with large record error.

## Identical pooled statistics with different individual clock laws

Use two disjoint microscopic routes. Initially their distinct public labels $L,R$ are known and occur with probabilities $w,1-w$. A completed controlled rotation sends them to two orthogonal ready states $A_1,A_2$ that share public label $A$. A later rotation sends each $A_i$ to its own microscopic finished state $B_i$, both reported as $B$. Take the initial ready time as zero and prescribe ready-state survival $S_i(t)=e^{-r_i t^2}$ with $0<r_1<r_2$. A two-state Hamiltonian proportional to $\hbar i(|B_i\rangle\langle A_i|-|A_i\rangle\langle B_i|)$ generates this survival with rotation angle $\theta_i(t)=\arccos e^{-r_i t^2/2}$. The drive obeys $|\dot\theta_i|\le\sqrt{r_i}$. All cross-label currents have one direction during each stage. The minimal Bell exit rate in ready microstate $i$ is $h_i(t)=2r_i t$.

The pooled ready probability is $S=wS_1+(1-w)S_2$. The coarse minimal rate reproduces this pooled probability exactly. For either earlier route $L$ or $R$, however, that model predicts the same survival $S$ after the fixed ready time. The fine law retains $S_1$ or $S_2$. Reading or preparing the initial route label can realize this test operationally. Neither the subsequent drive nor the coarse final detector mixes the two microscopic routes.

For $w=1/2$ and $r_1=1,r_2=9$ in inverse square time units, the largest difference between the two conditional ready probabilities is 0.67541 at $t_*=\sqrt{\log(9)/8}=0.52407$ time units. Their pooled survival there is 0.42213. The total variation distance of the entire marked time record from the coarse law is 0.33770 for any horizon at least $t_*$. To see this, with $F_i$ the distribution of final times including censoring at the horizon, the true joint record keeps initial label $L$ with law $F_1$ and $R$ with law $F_2$. The coarse model pairs either label with $wF_1+(1-w)F_2$. Their distance is $2w(1-w)\mathrm{TV}(F_1,F_2)$. The two Rayleigh densities cross once at $t_*$, giving $\mathrm{TV}(F_1,F_2)=S_1(t_*)-S_2(t_*)$.

## A physical reset can erase the timing memory while preserving pooled counts

The same two waiting laws have an operational quantum counter realization. Assign a counted jump $L_i(t)=\sqrt{h_i(t)}|B_i\rangle\langle A_i|$ to each ready state. The public counter reports $B$ and the time, while it leaves the microscopic channel unread. Add an independent unobserved reset inside the ready block at rate $\gamma$. At time $t$, its target distribution is

$$
 \pi(t)=\frac{(wS_1(t),\, (1-w)S_2(t))}{S(t)} .
$$

For example, unobserved Lindblad operators $\sqrt{\gamma\pi_j(t)}\,|A_j\rangle\langle A_i|$ implement the reset on diagonal ready preparations. They act only on the ready sector and consume no public click. For the unnormalized surviving probability vector $u$, the reset adds $\gamma(\pi\sum_i u_i-u)$ to $\dot u$. In the pooled preparation $u=(w S_1,(1-w)S_2)$ this term vanishes identically. Thus the complete untagged click-time distribution is exactly the same at every reset strength. This concerns the specified counted dissipative instrument. It does not identify the reset channel with a passive operation on the coherent Hamiltonian construction above.

If $s_1^\gamma,s_2^\gamma$ are the reset-survivor probabilities conditional on the initial route, their difference is

$$
 s_1^\gamma(t)-s_2^\gamma(t)
 = S(t)\int_0^t e^{-\gamma v}
      (h_2(v)-h_1(v))\,
      \frac{S_1(v)S_2(v)}{S(v)^2}\,dv .
$$

For a derivation, subtract $s(t)\pi(t)$ from the survivor vector for either preparation. The remaining components sum to zero. They evolve by the same time-dependent linear operator as without resets, with the additional scalar term $-\gamma I$. Their difference is multiplied by $e^{-\gamma t}$. With no reset, the difference of their first components is $S_1 S_2/S$. Integrating the equation for the difference of total survivors gives the displayed formula. For the quadratic clocks and fixed $t>0$, the leading large-$\gamma$ survivor difference is $2(r_2-r_1)S(t)/\gamma^2$. This example implements loss of old timing information through a controllable physical channel, while preserving the original ensemble response.

The same reset controls the **entire** history-sensitive clock, not just survival at one deadline. Write the survivor difference as $S(t)I_\gamma(t)$. Since $S$ decreases from one and $I_\gamma$ increases from zero, the integral of $|(S I_\gamma)'|$ plus the censored mass difference $S(T)I_\gamma(T)$ is at most $2 I_\gamma(T)$. The conditional time distributions thus differ in total variation by at most $I_\gamma(T)$. Using $S^2\ge4w(1-w)S_1S_2$ gives

$$
 2w(1-w)I_\gamma(T)
 \le (r_2-r_1)\int_0^T v e^{-\gamma v}\,dv
 \le \frac{r_2-r_1}{\gamma^2}.
$$

This bounds the joint timed-record error with the initial route retained relative to the history-independent pooled clock, uniformly in the observation deadline. For $\gamma=20$ in the table's time units it is at most 0.02.

| Reset rate in inverse time units | Difference of route-conditioned survival at $t_*$ | Pooled survival at $t_*$ |
| ---: | ---: | ---: |
| 0 | 0.67541 | 0.42213 |
| 1 | 0.49612 | 0.42213 |
| 5 | 0.16883 | 0.42213 |
| 20 | 0.01671 | 0.42213 |
| 100 | 0.00068 | 0.42213 |

For a direct experimental check, alternate two preparations of the same coarse ready state, retain the preparation labels, and freeze the reference survival functions used to set the reset before gathering the test data. Compare the time distributions separately by preparation and compare the pooled distributions with and without reset. Include runs that have yet to report at the deadline. Tunable emission has been demonstrated in microwave circuits, and a two-route setup would need independently calibrated counted emission and unobserved ready-state redistribution. The table is a prediction for that combined instrument. [Controlled microwave photon release](https://doi.org/10.1103/PhysRevLett.110.107001)

The [verification script](record_scale_consistency_check.py) checks the stationary Bell cycle and bounded rotation, and verifies the reset equation and preserved pooled survival against numerical integration for 100 seeded parameter sets. For a proposed detector law in the continuum project, a sufficient extra assumption is convergence of the **history-conditioned exit rates** and **the traffic that is lost when opposing currents cancel**, in the integrated sense above. Agreement of the pooled click law tests neither quantity by itself.
