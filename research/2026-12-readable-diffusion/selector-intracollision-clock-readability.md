# Reading a Bell jump inside a weak collision disturbs the continuum record

Even a binary timestamp, asking whether the pointer jumped before the middle of a weak collision, can fail the selector's nondisturbance test. An exact reader of that bit erases a relative phase that the remainder of the pulse can turn into a difference in the frozen count. On a fixed horizon the discrepancy stays finite as the collision duration goes to zero. The obstruction also applies to approximate readers whose total calibrated error tends to zero, allowing adaptive quantum memory and outcome-dependent repair.

This follows the [clock-calibrated Bell limit](selector-collision-clock-limit.md) for [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). The earlier limit establishes joint convergence of timed Bell paths and conditioned states. Here the test asks whether an actual reader can obtain the timing information from the original apparatus. The interference mechanism is standard which-way complementarity. The calculation is for rare events and their accumulated error in the continuous-time limit. See [Englert](https://doi.org/10.1103/PhysRevLett.77.2154) and the repository's [readability test at a cut](selector-readability-at-a-cut.md).

## 1. Two weak pulses and a sharp timing bit

Use a scalar system and a fresh pointer qubit in state $|0\rangle$ in each cell of length $h$. A trivial scalar system is sufficient to test the joint record. Fix $\lambda>0$ and put $\alpha=\sqrt{\lambda h}/2$, $x=\sin^2\alpha$. In the first half of a cell apply $e^{-i\sigma\alpha Y}$, where $\sigma=\pm1$ is a control sign. Use a nonnegative time envelope for the rotation angle on each half. The midpoint pointer vector is
$$
|\psi_\sigma\rangle=\sqrt{1-x}\,|0\rangle+\sigma\sqrt{x}\,|1\rangle .
$$
The same second-half rotation $e^{-i\alpha Y}$ is used for both signs. Then measure and freeze the final pointer in the $0,1$ basis. The unmodified plus cell has output count probability $p_h=\sin^2(2\alpha)=\lambda h+O(h^2)$, and the minus cell has zero count probability. The minus cell is a cancellation test of the coherence built in the first half.

In the minimal Bell process the first-half Born probability in sector 1 grows monotonically from zero to $x$ for either sign. The current has only the $0\to1$ direction on this half. The bit "jumped before the midpoint" is therefore exactly the midpoint occupancy bit. Reading the exact time in the original path must at least give this bit. Its definition in terms of a cut is unaffected by calibrating the clock through an increasing deterministic change of the time coordinate.

The reader has access to the pointer and its own memory at the cut. The tester holds the control sign in an isolated classical register until the final pointer outcome has been recorded. The reader's quantum instrument and any repair can depend on past public data. For an exact occupancy reader we require calibration on both sharp pointer inputs at the same cut, with the same reader memory. This is the operational meaning of a reader of this specified sharp pointer variable. Matching the marginal probability $x$ on the nominal preparation alone would not verify calibration.

## 2. Exact readout erases a distinction of order one on a fixed horizon

For any incoming memory state, attach that state and consider the reader as a completely positive instrument from the input qubit to all of its output registers. An exactly calibrated binary outcome has effects $P_0=|0\rangle\langle0|$ and $P_1=|1\rangle\langle1|$. Every Kraus operator of outcome $j$ annihilates the other sector. Hence the entire reader output, including quantum memory and the classical label, is the same on $|\psi_+\rangle$ and $|\psi_-\rangle$. This remains true after any repair using those outputs. The fixed second-half rotation and ordinary endpoint measurement cannot restore the lost distinction.

Take $N=T/h$ independent fresh pointers. Compare the all-plus and all-minus control schedules. Induction gives the same final count-string law under insertion of exact readers in both schedules, even if they retain joint memory across cells. In the unmodified schedules the count-string laws are respectively $\operatorname{Bernoulli}(p_h)^{\otimes N}$ and the all-zero string. The total-variation distance from the original law in at least one schedule is therefore at least
$$
\frac12\left[1-(1-p_h)^N\right]\ \longrightarrow\ \frac12(1-e^{-\lambda T}).
\tag{1}
$$
This bound uses the endpoint counts only. It applies to any full-record norm that dominates the count marginal. It is sharp for the pair of endpoint laws when arbitrary repair is allowed. After the exact read, a repair can use one fair coin shared across all cells and prepare the pre-rotated state needed to produce either the all-zero law or the independent plus law. The common law is then the midpoint of the two original laws. The midpoint construction tests sharpness only for the two declared count histories.

## 3. Approximate readers, arbitrary repair, and private random controls

At a cut condition on a fixed earlier history. Absorb the incoming reader memory into the completely positive map from the fresh input qubit. Write $E_0,E_1$ for its two label effects and let
$$
a=\langle0|E_1|0\rangle,\qquad b=\langle1|E_0|1\rangle,\qquad r=(1-x)a+xb .
$$
Here $r$ is the single-cell label error in a calibration mixture of the two pointer sectors with their Born weights at the cut. Let $D_j$ be the effective qubit effect for a read label $j$ followed by an endpoint count, after whatever repair that outcome triggers. It satisfies $0\le D_j\le E_j$. This holds even when the reader keeps quantum output because the endpoint test pulls back to a subeffect of that instrument branch.

Write $q_\pm=\sum_j\|\sqrt{D_j}\psi_\pm\|^2$ for the two endpoint count probabilities with the extra read inserted. Compare the direct sum of the two vectors for the plus input with the direct sum for the minus input, changing the sign of the second component. Then the first difference is $2\sqrt{x}\sqrt{D_0}|1\rangle$, and the second is $2\sqrt{1-x}\sqrt{D_1}|0\rangle$. The reverse triangle inequality gives
$$
|\sqrt{q_+}-\sqrt{q_-}|
\le 2\sqrt{x\langle1|D_0|1\rangle+(1-x)\langle0|D_1|0\rangle}
\le 2\sqrt r .
\tag{2}
$$
No diagonal or sector-preserving assumption on the reader or repair is used. The estimate keeps the rare-event scale even when both calibration errors vanish.

To allow adaptive readers, let the tester use independent fair signs $\sigma_k$ and keep the current sign private until the endpoint count. Past signs can be revealed. At each step the incoming memory, conditional on any past transcript, is then the same for the two choices of current sign. Let $A$ be the event that the first endpoint count on the horizon has plus sign and $B$ the analogous minus event. If $I_k$ indicates no earlier endpoint count, then in the read experiment
$$
\Pr(A)=\tfrac12\sum_k\mathbb E[I_k q_{+,k}],\qquad
\Pr(B)=\tfrac12\sum_k\mathbb E[I_k q_{-,k}] .
$$
Let $R_h=\sum_k\mathbb E[I_k r_k]$. Using (2) in the $L^2$ norm for the sum of the reaching histories yields
$$
\sqrt{\Pr(A)}\le \sqrt{\Pr(B)}+\sqrt{2R_h}.
\tag{3}
$$
In the original experiment, $\Pr(B)=0$ and $\Pr(A)=G_h=1-(1-p_h/2)^N$. With $\delta_h$ the joint total-variation disturbance of the signs and endpoint counts, the two events therefore imply
$$
G_h-\delta_h\le\big(\sqrt{\delta_h}+\sqrt{2R_h}\big)^2 .
\tag{4}
$$
In particular, if $R_h\to0$, then $\liminf_{h\to0}\delta_h\ge \frac12(1-e^{-\lambda T/2})$. Calibration with total error tending to zero is an explicit sufficient accuracy condition for this test. In the independent-cell calibration it coincides with the vanishing probability of any wrong label, since each cell has error $r$. Equation (4) is stated in terms of the aggregate calibration cost for adaptive readers. It does not assume independent errors in that case.

## 4. How local calibration can conceal the gap

For independent cells, consider the symmetric noisy occupancy effects
$$
E_0=(1-\varepsilon)P_0+\varepsilon P_1,\qquad
E_1=\varepsilon P_0+(1-\varepsilon)P_1,\qquad 0<\varepsilon\le1/2 .
$$
Impose an exactly dark minus endpoint, $q_-=0$, and allow arbitrary repair. Each $D_j$ must annihilate $\psi_-$. Thus $D_j=d_j|\psi_-^\perp\rangle\langle\psi_-^\perp|$, where $d_j\le\langle\psi_-^\perp|E_j^{-1}|\psi_-^\perp\rangle^{-1}$. This follows by conjugating the rank-one effect by $E_j^{-1/2}$. Summing the two maximal coefficients gives the sharp plus count probability
$$
q_+^{\max}=p_h\,
\frac{\varepsilon(1-\varepsilon)}
     {\varepsilon(1-\varepsilon)+(1-2\varepsilon)^2x(1-x)} .
\tag{5}
$$
To attain it, use Kraus operator $\sqrt{E_j}$, then rotate its normalized minus output to the state that will give zero after the fixed second-half pulse. Its orthogonal vector then gives a count. The same repair is used on the plus input and the two read labels remain calibrated.

When $\varepsilon_h=\sqrt h$, the single-cut calibration error goes to zero and this repaired plus count rate tends to $\lambda$. But the probability of at least one wrong label over $T/h$ independent calibration cells tends to one. When $\varepsilon_h=o(h)$ the calibration probability of any error tends to zero, and (5) gives a repaired plus count rate tending to zero. At $\varepsilon_h/h\to c>0$, the best echo-preserving count rate tends to $\lambda c/(c+\lambda/4)$. These cases show why a per-cell accuracy claim must specify its scale before it can support continuum R1.

There is a separate passive control. After the unmodified plus cell has ended, the frozen bit is a nondemolition record of the endpoint count. The conditional probability of an early jump given a count is $x/p_h\to1/4$, and the frozen basis state has no dependence on the early/late bit within that count sector. Any device given only the frozen endpoint records and independent auxiliary registers has the same input for the two timing alternatives. Even joint processing of all frozen bits cannot guess every midpoint bit with probability greater than $(1-x)^N\to e^{-\lambda T/4}$. The bound follows from independence of the timing alternatives conditional on the endpoint string. For small $h$ the optimal guess for each count is "late", and zero endpoints have no early jump in the unmodified monotone plus schedule.

The continuum clock limit and the existence of this passive endpoint reader therefore supply different facts about the original selector. An original timestamp needs its own adapted physical record that survives all admitted future tests. This collision exposes the missing premise even when a single coarse threshold of the original timestamp is requested.

## 5. Checks

I constructed the effects and the two outcome-dependent rotations for (5), using $\lambda=1.6$, $T=1$ and 16 to 1,024 cells. The minus count probability was below $5\times10^{-35}$ and the computed plus probability agreed with (5) within $3\times10^{-17}$. At 1,024 cells the restored count rates for $\varepsilon=h^2,h,\sqrt h$ were $0.003897,1.143388,1.581244$. Their independent whole-record calibration success probabilities were $0.999024,0.367700,7.6\times10^{-15}$. The limiting rate of the original plus experiment is $1.6$.

I also evaluated (2) on 24,000 two-outcome qubit instruments and admissible endpoint subeffects, using rotated effects that need not be diagonal. The largest observed ratio of the left side to $2\sqrt r$ was $0.9461$. The exact reader minimax gap in (1) tends to $0.399052$ at $\lambda T=1.6$. These checks use the cancellation and the bright continuation as separate inputs to the same reader.
