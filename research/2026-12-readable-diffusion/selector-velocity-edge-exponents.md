# Velocity-edge powers determine the logarithmic selector cost

At the lattice band speed, the logarithm in the optimal full quantum readout error comes from equal power laws at the two velocity edges. The wave packet can have different weights on the two signs. If the edge powers differ, a mixture of prescribed sweeps removes the logarithm. The matching lower bounds allow classical feedback.

Use the [moving detector](selector-moving-detector-readout.md) with speed cap $b=V$, one coherently carried excitation slot, and the [same action and feedback allowance](selector-sharp-band-speed-rate.md) as the site-origin result. Let $d=1-|v|/V$ be the deficit from the edge on each sign. Suppose the free velocity density satisfies
$$
c_H d^{\alpha-1}\le f_H(d)\le C_H d^{\alpha-1},\qquad
c_L d^{\beta-1}\le f_L(d)\le C_L d^{\beta-1}
$$
for small positive $d$, with $0<\alpha\le\beta$ and fixed positive constants. Here $H$ denotes the sign with the smaller power and $L$ the other sign. Assume the packet obeys the regular-window estimates of the moving detector. For example finite lattice seeds with finite-order zeros at either velocity extremum have these properties.

With $\Gamma=1+\gamma$, where $\gamma$ is the observation time in packet ages, the optimal full marked half-diamond error has order
$$
\begin{cases}
\Gamma^{-\alpha/2}\log\Gamma,&\alpha=\beta,\\
\Gamma^{-\alpha/2},&\alpha<\beta.
\end{cases}
$$
The upper and lower bounds apply respectively to the $\limsup$ and $\liminf$ as packet age tends to infinity at each $\Gamma$. Their constants can depend on the packet and the two powers. The large-deadline limit follows the age limit.

[Finite preparation width](selector-finite-preparation-width.md) gives the best rates over seeds on a fixed number of sites, including coefficients retuned for each deadline.

## Lower bounds for the full quantum output

The union of all trajectories misses deficits $d<1/\Gamma$ on both signs. This gives protected weight of order $\Gamma^{-\alpha}$. The [common protected mode argument](selector-uneven-adaptive-coverage.md#a-tail-protected-on-all-paths) and the static small-tail law give a lower bound of order $\Gamma^{-\alpha/2}$.

For equal powers, the [paired-band proof](selector-sharp-band-speed-rate.md#lower-bound-from-pairs-of-opposite-velocity-bands) applies without reflection symmetry of the packet. Use scales $h_j=2^j\Gamma^{-3/4}\le\Gamma^{-1/2}/32$ and $k_j=1/(16\Gamma h_j)$. Take a band of deficits $[h_j,2h_j]$ on one sign and $[k_j,2k_j]$ on the other. To decide the sign of the small band, use vacuum probabilities conditional on the zero-mark subchannel, as follows.

On every history, the two thresholds of deficit $3h_j$ with opposite signs are incompatible. Indeed their deficit product is below $1/\Gamma$, which violates the minimum deadline. Of those two threshold events, at least one has joint vacuum probability $t_j\le A/2$ with mark zero, where $A$ is the total vacuum probability of mark zero. Put the $h_j$ band on that sign. A hit at its threshold excludes a hit at the opposite-side $3k_j$ threshold, so the opposite band's no-hit probability with mark zero is at least $t_j$. These choices can be made separately for every $j$. The bands on each sign remain disjoint because the entire small-deficit family lies below the entire large-deficit family, and each family is itself dyadic.

The protected-mode comparison works for each possible band at fixed $\Gamma$. In the small-error case, the total mark-zero coherence on every small band is negligible compared with its no-hit contribution. The square root of its mass is at least of order $\Gamma^{-3\alpha/8}$, which exceeds the claimed error order. The same complete-positivity bound as in the paired-band proof then forces occupied weights at least $\mu_h/(16t_j)$ and $t_j\mu_k$ in the two modes from that pair. The masses satisfy $\mu_h\asymp h_j^\alpha$ and $\mu_k\asymp k_j^\alpha$, so each pair contributes order at least $\Gamma^{-\alpha/2}$ to the zero-mark occupied population. Summing the disjoint bands over order $\log\Gamma$ scales proves the lower bound. The complementary large-error case already exceeds this order.

## A sweep mixture adapted to both powers

Let $\delta>0$ be a sufficiently small fixed deficit. Use paths whose deficits on $H,L$ are $x,y=2/(\Gamma x)$, with $x$ ranging over $[2/(\Gamma\delta),\delta]$. Always visit $H$ first, then $L$. The corresponding observation deadline in $\Gamma$ units is $(2-x)/(xy)\le\Gamma$ by the [ordered reachability formula](selector-speed-limited-detector.md#reachable-velocity-intervals). Each path terminates at its second endpoint and may wait until the observation time ends. This fixed order allows a common charging interval on the first side, before any heavy-tail correction.

Choose $x$ by clipping and rounding down a random variable with cumulative probability
$$
F(x)=\frac{\Gamma^{\beta/2}x^{(\alpha+\beta)/2}}
 {1+\Gamma^{\beta/2}x^{(\alpha+\beta)/2}}
$$
to a grid in the stated interval with endpoint ratios at most two. Dyadic spacing gives $O(\log\Gamma)$ paths. For a heavy-side deficit $d=x$ in an interior grid cell, the hit probability is comparable to $F(x)$ and the miss probability to $1-F(x)$. In fact the rounded cumulative probability in a cell is exactly $F$ at its upper endpoint, and the odds change by at most $2^{(\alpha+\beta)/2}$. For the light side, write its deficit as $d=2/(\Gamma x)$. Its hit probability is comparable to $1-F(x)$ and the miss probability to $F(x)$. Grid boundaries have zero velocity mass.

On each accessible part of either tail put $\eta=m/t$, with $t$ its hit probability and $m=1-t$. When a sweep misses a component it retains its original amplitude with mark zero. A sweep that visits it emits amplitudes $-\eta$ and $1+\eta$ relative to the input, with marks zero and one, respectively. The average amplitudes there are exactly zero and one. For each visited bin the excess squared weight over the incoming bin is $2(\eta+\eta^2)$ times its incoming weight.

Choose a fixed compact charging band on side $H$ at deficits strictly larger than $\delta$, with input component $c$ and weight $C=\|c\|^2>0$. The path meets the charging band on its initial leg before any bin requiring extra weight. If a path's total demand is $B_i$, emit the component $\sqrt{1-B_i/C}\,c$ with mark one and carry the remaining weight in the excitation slot. Every visited bin outside that charging band and the two variable tails is marked occupied with its original amplitude. On the return leg do not pulse bins already addressed. The local three-state rotations of the [band-speed construction](selector-sharp-band-speed-rate.md#a-matching-mixture-of-sweep-lengths) implement the tail amplitudes in time order. They use the incoming bin and the current slot state, then leave the emitted modes alone. They empty the slot by the final visited bin. All pulse values are fixed by the known packet and chosen path.

In the shared variable $x$, the two densities are bounded above by constants times $x^{\alpha-1}$ and $\Gamma^{-\beta}x^{-\beta-1}$. The ratios $\eta$ on the heavy and light edges are bounded above by constants times $\Gamma^{-\beta/2}x^{-(\alpha+\beta)/2}$ and its reciprocal. Integrating the square of the first ratio against the heavy density is bounded by a constant times $\delta^\beta$. Integrating the square of the reciprocal against the light density is bounded by a constant times $\delta^\alpha$. The linear terms satisfy the same summed bound by $\eta\le 1+\eta^2$. Thus $B_i=O(\delta^\alpha+\delta^\beta)$ for every path. Choose $\delta$ small enough that $B_i<C/2$, keeping the charging band fixed.

Averaging the slot demand gives $\overline B=2\int_{t>0}m/t\,d\mu$, with zero contribution on the fully shared region. Consequently
$$
\overline B\lesssim\Gamma^{-\beta/2}
\int_{2/(\Gamma\delta)}^\delta x^{(\alpha-\beta)/2}\,\frac{dx}{x}.
$$
This is $O(\Gamma^{-\alpha/2}\log\Gamma)$ for equal powers and $O(\Gamma^{-\alpha/2})$ for unequal powers. The common exterior $o$ has squared norm $q_0=O(\Gamma^{-\alpha})$. The averaged mark-zero output has occupied population $q_0+\overline B/2$ and vacuum coherence vector $o$. The mean mark-one amplitude differs from $u$ by $o$ and a reduction of the charging band of norm at most $\overline B/\sqrt C$. The mark-one covariance is positive and has trace bounded by the loss in squared norm of this mean amplitude. These give full half-diamond error $O(\sqrt{q_0}+\overline B)$, including reference inputs, by the [same population and coherence estimate](selector-sharp-band-speed-rate.md#storage-and-error-estimates).

At fixed $\Gamma$ the discretized mixture and its bin coefficients have only finitely many interval boundaries. The [local-mode construction](selector-moving-detector-readout.md#one-coherent-meter-for-a-sequence-of-local-pulses) can exhaust their interiors, and it uses $O(T_0/R_{T_0})$ action at age $T_0$ with detector radius $R_{T_0}$. The construction needs one charged slot even though it visits the two signs at very different times.

## Comparison with labels and finite lattice seeds

For a prescribed path the missed weight is of order at least $x^\alpha+y^\beta$ once both endpoint deficits are small. The geometry requires $xy\ge1/\Gamma$. Weighted arithmetic-geometric mean gives the optimum missed-mass order $\Gamma^{-\alpha\beta/(\alpha+\beta)}$, achieved by $x\asymp\Gamma^{-\beta/(\alpha+\beta)}$ and $y\asymp\Gamma^{-\alpha/(\alpha+\beta)}$. This is also the exponent for [label error with feedback](selector-adaptive-detector-readout.md#a-pathwise-bound-from-vacuum-histories). For full readout on one prescribed path the exponent is $\alpha\beta/[2(\alpha+\beta)]$ by the static square-root error law.

The [free velocity law](https://arxiv.org/abs/quant-ph/0409042) is the pushforward of the initial momentum density. For nearest-neighbor dispersion $E(k)=2g\cos k$ with $g>0$, the velocity extrema occur at $k=\pm\pi/2$. A zero of order $m$ of the momentum amplitude at an extremum multiplies the site's inverse square-root edge density by a factor of order $d^m$. The resulting mass power is $m+1/2$.

- For momentum amplitude $(1+i e^{ik})/\sqrt{2}$, a relative phase between neighboring sites suppresses one velocity edge. The powers are $1/2,3/2$, and the optimal full error has order $\Gamma^{-1/4}$.
- For momentum amplitude $\sqrt{2}\cos k$, the powers are $3/2,3/2$, and the optimal full error has order $\Gamma^{-3/4}\log\Gamma$.

Standalone checks used 30 finite sweep grids across equal and unequal powers. The branch-normalization error was below $8\times10^{-16}$, the two averaged amplitude residuals were below $3\times10^{-16}$, and the mean slot demand matched the velocity-space calculation.
