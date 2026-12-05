# The sharp long-deadline selector rate at the lattice band speed

At the maximum lattice group speed $V$, the optimal full quantum readout error is of order $\Gamma^{-1/4}\log\Gamma$, with $\Gamma=1+\gamma$ and $\gamma$ the observation duration in packet ages. Randomly choosing from $O(\log\Gamma)$ prescribed sweeps attains this rate with one charged storage slot. The lower bound permits arbitrary classical feedback in the [speed and action model](selector-adaptive-detector-readout.md#a-pathwise-bound-from-vacuum-histories).

More precisely, write $E_L(V,\Gamma)$ for the best full marked-instrument half-diamond error at age $L$. With universal positive constants $c_*,C_*$ and for all sufficiently large $\Gamma$,
$$
c_*\,\Gamma^{-1/4}\log\Gamma
 \ \le\ \liminf_{L\to\infty}E_L(V,\Gamma)
 \ \le\ \limsup_{L\to\infty}E_L(V,\Gamma)
 \ \le\ C_*\,\Gamma^{-1/4}\log\Gamma .
$$
The upper bound uses the same pulse and action allowance as the [two-sweep construction](selector-uneven-adaptive-coverage.md#two-sweeps-that-redistribute-an-excitation). The age limit precedes the large-deadline limit. The rate concerns the returned bath state together with its mark and arbitrary references.

[The nearby-speed bounds](selector-near-band-speed.md) give the crossover below and above the lattice band speed, including the approach to full coverage.

[Velocity-edge power laws](selector-velocity-edge-exponents.md) extend the result to other lattice packets and show when the logarithmic factor disappears.

## Lower bound from pairs of opposite velocity bands

Write $d=1-|v|/V$ for distance from the edge of the normalized velocity band. By the [arcsine velocity law](https://arxiv.org/abs/quant-ph/0408140), the mass on one sign with $d\in[h,2h]$ is comparable to $\sqrt h$ for small $h$. Define
$$
h_j=2^j\Gamma^{-3/4}\le \tfrac14\Gamma^{-1/2},\qquad
k_j=\frac{1}{16\Gamma h_j},\qquad j=0,1,\ldots .
$$
Use the positive-velocity band with $d\in[h_j,2h_j]$ and the negative-velocity band with $d\in[k_j,2k_j]$, with respective weights $\mu_j^+,\mu_j^-$. Across all $j$ these bands are disjoint up to endpoints. Say a path hits the positive or negative threshold for this pair if its center in ray coordinates reaches that sign with deficit at most $3h_j$ or $3k_j$, respectively. On any history missing a threshold the corresponding packet band stays a positive ray distance from the detector center.

The [deadline formula](selector-speed-limited-detector.md#reachable-velocity-intervals) makes the two hits incompatible, since the product of the endpoint deficits would be at most $9 h_jk_j=9/(16\Gamma)<1/\Gamma$. Both signs of the positive-side threshold magnitude are also incompatible, because $9h_j^2<1/\Gamma$. For a site seed one can average an arbitrary policy with its reflected version without increasing its error. Work with such a symmetric policy. Let $A$ be the vacuum probability of mark zero and $t_j$ the vacuum probability of both mark zero and the positive threshold hit. Symmetry gives $t_j\le A/2$. The vacuum probability of mark zero and missing the negative threshold is at least $t_j$.

For each band choose the normalized outgoing mode obtained by projecting the occupied packet onto the band in the large-age limit. On histories missing its threshold this mode is protected. To use the [action-weighted comparison](selector-adaptive-detector-readout.md#a-pathwise-bound-from-vacuum-histories), stop a history at its first threshold hit and compress the generator to leave the mode alone. On the zero-mark no-hit event the compressed subchannel has the same vacuum probability $a$ and acts on the protected component as on vacuum. Thus its occupied output has probability $a\mu$ in that mode, and the vacuum-to-occupied output coherence projected onto the mode is $a\sqrt\mu$. The original no-hit subchannel has these same quantities up to errors vanishing with age, uniformly in the allowed policies at fixed $\Gamma$. The smooth outgoing approximations for the finite set of disjoint bands are asymptotically orthonormal. One can therefore sum the projected occupied probabilities over bands and bound the sum by the total zero-mark probability, up to another vanishing error.

The following inequalities are in the large-age limit, for example along a subsequence of near-optimal protocols with convergent scalar probabilities. Let $\Delta$ be the limiting half-diamond error. The ideal mark-zero bath coherence from the input operator $|u\rangle\langle\mathrm{vac}|$ is zero, so each projection of the actual coherence onto an outgoing mode has limiting magnitude at most $2\Delta$. The vacuum false-positive probability is at most $\Delta$, hence $A\ge 1-\Delta$. The total zero-mark probability on the occupied input is also at most $\Delta$.

If $\Delta$ exceeds one sixteenth of the smallest $\sqrt{\mu_j^+}$, the desired lower bound already follows for large $\Gamma$. That threshold is of order $\Gamma^{-3/16}$, larger than $\Gamma^{-1/4}\log\Gamma$. The case $\Delta\ge 1/4$ gives the bound as well. Otherwise the no-hit contribution in the positive mode has coherence at least $(A-t_j)\sqrt{\mu_j^+}\ge (3/8)\sqrt{\mu_j^+}$. The total coherence there has magnitude at most $2\Delta\le (1/8)\sqrt{\mu_j^+}$. So the hit subchannel must contribute at least $(1/4)\sqrt{\mu_j^+}$ in magnitude. Complete positivity bounds the square of that coherence by $t_j$ times its returned occupied weight in the positive mode. The occupied weight there is at least $\mu_j^+/(16t_j)$, with $t_j>0$ forced by the coherence constraint.

On the negative mode, the no-hit result instead gives occupied weight at least $t_j\mu_j^-$. Adding the two positive probabilities gives
$$
\frac{\mu_j^+}{16t_j}+t_j\mu_j^-\ \ge\ \tfrac12\sqrt{\mu_j^+\mu_j^-}\ \asymp\ \Gamma^{-1/4}.
$$
The terms belong to orthogonal outgoing modes and all have mark zero. There are order $\log\Gamma$ such pairs. Their sum is at most $\Delta$, proving the lower bound. This argument keeps the geometric relation between missed bands and also uses the quantum coherence that must be canceled there.

## A matching mixture of sweep lengths

Let $\varepsilon=\Gamma^{-1/4}$, choose a sufficiently small constant $\delta>0$, and use endpoint deficits
$$
s_j=2^j s_0,\qquad s_0=\sqrt{2/\Gamma},\qquad
z_j=\frac{2-s_j}{\Gamma s_j},\qquad 0\le j\le K,
$$
where $K$ is the largest index with $s_K\le\delta$. On each sweep go first to the smaller excursion $V(1-s_j)$ on one sign, then to the larger excursion $V(1-z_j)$ on the other. The deadline formula is exact for these endpoints. Only the second leg uses pulses. Choose $j$ with probability proportional to $2^{-j/2}$ and choose its mirror fairly. The shared core is the region $d\ge s_K$ on both signs. Let $c$ be the projection of $u$ onto it and $C=\|c\|^2$.

Outside the core, define $b(v),t(v),m(v)$ as the probabilities of being visited before the core, visited after the core, or missed, with $b+t+m=1$. Where $t>0$ set $\eta(v)=m(v)/t(v)$. The only set with $t=0$ outside the core is the common exterior $d<z_K$, with weight $q_0$ and occupied component $o$. On vacuum the output is vacuum with mark zero. For the occupied input use the following amplitudes relative to the incoming spectral component,
$$
\begin{array}{c|cc}
&\text{mark zero}&\text{mark one}\\
\hline
\text{missed}&1&0\\
\text{before the core}&0&1\\
\text{after the core}&-\eta&1+\eta .
\end{array}
$$
For path $i$ let
$$
B_i=\int_{\text{visited after the core on }i} 2(\eta+\eta^2)\,d\mu .
$$
In the core emit mark-one amplitude $\lambda_i c$ with $\lambda_i=\sqrt{1-B_i/C}$ and save weight $B_i$ in the charged apparatus slot. The after-core outputs increase bin weight by $2(\eta+\eta^2)$ times its input weight, which uses exactly the stored excitation.

These transfers can be implemented in the order the second leg meets the bins. Before the core a controlled meter rotation marks occupation. The core rotations bank weight into the slot as in the [two-sweep construction](selector-uneven-adaptive-coverage.md#two-sweeps-that-redistribute-an-excitation). After the core, in a bin of input amplitude $u_j$, rotate the vector with amplitudes $u_j$ in the bin with meter zero and the current slot amplitude into the vector with amplitudes $-\eta u_j$ and $(1+\eta)u_j$ in the two meter states for that bin, and the remaining slot amplitude. This unitary exists because the two vector norms agree. Extend it on the local one-excitation sector, with identity on other bath modes and neutral local vacuum. The last such rotation empties the slot. The coefficients $\eta$ are constant between finitely many endpoints at each fixed $\Gamma$. One can work with interior bins and then exhaust these intervals. The localized gauge pulses use the existing $O(L/R_L)$ action bound at fixed $\Gamma$, with $R_L$ the detector radius.

## Storage and error estimates

For small $d$ the arcsine density is comparable to $d^{-1/2}$. On $s_0\le d<s_K$, the after-core hit probability is $t=1/2$ and the missed probability satisfies $m\lesssim\sqrt{s_0/d}$. On $z_K\le d\le s_0$, the after-core hit probability satisfies $t\gtrsim\sqrt{d/s_0}$. These estimates follow by summing the geometric weights, using $z_j\asymp 2^{-j}s_0$. All comparison constants are independent of $\Gamma$ and of small $\delta$.

For each path, integrate the demand density on its after-core side. In $[s_0,s_K]$ the factor $2(\eta+\eta^2)$ is bounded. In $[z_j,s_0]$ it is at most a constant times $s_0/d$. Thus
$$
B_i\lesssim \sqrt{s_K}+\frac{s_0}{\sqrt{z_j}}\lesssim\sqrt\delta .
$$
Since $C=1-O(\sqrt\delta)$, a fixed sufficiently small $\delta$ guarantees $B_i<C/2$ for every path. Averaging the demand over paths improves the estimate,
$$
\overline B=\int_{t>0}2(m+m^2/t)\,d\mu
 \ \lesssim\ \sqrt{s_0}\log\Gamma .
$$
On $[s_0,s_K]$ use $m+m^2/t\lesssim\sqrt{s_0/d}$, and on $[z_K,s_0]$ use $m+m^2/t\lesssim 1/t\lesssim\sqrt{s_0/d}$. This leaves a logarithmic integral in $d$ on each region. Also $q_0=O(\sqrt{z_K})=O(\Gamma^{-1/2})$ for fixed $\delta$.

For each mark let $g_{0,i},g_{1,i}$ denote the occupied bath vectors for path $i$. The choices cancel the average mark-zero amplitude wherever $t>0$ and restore the average mark-one amplitude outside the core and exterior. Thus $\bar g_0=o$ and $\bar g_1=u-o-(1-\bar\lambda)c$. The average mark-zero occupied population is $q_0+\overline B/2$ and $1-\bar\lambda\le\overline B/C$. This bounds the half-diamond error by $O(\sqrt{q_0}+\overline B)$. In detail, mark zero has the correct vacuum output, at most the stated occupied population, and coherence of norm $\sqrt{q_0}$. The mark-one occupied output is $|\bar g_1\rangle\langle\bar g_1|$ plus a positive covariance with trace at most $1-\|\bar g_1\|^2$. Its difference from $|u\rangle\langle u|$ therefore has trace norm at most
$$
(1+\|\bar g_1\|)\|\bar g_1-u\|+1-\|\bar g_1\|^2 .
$$
On arbitrary reference inputs these population and coherence terms are multiplied by input weights or geometric means of input weights, all bounded by one. The resulting error bound is $O(\Gamma^{-1/4}\log\Gamma)$.

Standalone checks with 2 to 136 sweeps verified branch normalization, both averaged amplitudes, and the mean slot demand. The largest absolute residual was below $5\times10^{-16}$. Separate checks verified the paired-band separation and the scale of the weight product in the lower bound.
