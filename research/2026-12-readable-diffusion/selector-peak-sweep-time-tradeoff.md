# How much extra sweep time improves peak-limited quantum readout

For a regular one-sided packet band, the peak-limited full readout error has a sharp crossover as extra sweep time shrinks. Write the controlled peak as $G/\sqrt{LR_L}$ and give the detector an extra time $\sigma L$ beyond the fastest outward traversal. Then the optimal limiting half-diamond error is of order
$$
\frac{1}{G^2\sqrt{\sigma+G^{-2}}}.
$$
The large-age limit is taken at fixed $G,\sigma$. The order is uniform for large $G$ and $0\le\sigma\le\sigma_0$, for a fixed small $\sigma_0>0$. This interpolates between $G^{-1}$ with vanishing extra time on the scale $G^{-2}L$ and $G^{-2}$ with any fixed positive time allowance.

Use the [peak-limited detector](selector-peak-limited-sweep.md) with $R_L=L^\alpha$, $1/2<\alpha<1$. The seed is wholly supported in a regular positive ray band $[x,y]\subset(0,1)$ in units of the detector speed cap $b$. Its velocity density is bounded above and below there, and the occupied bin weights on regular windows are comparable. The target is the full marked readout of vacuum and the occupied packet. The detector starts at the origin, the fastest normalized arrival at $y$ is $1/(1-y)$, and the ray is monotone. The lower bound allows feedback under the requirement that every trajectory completes the geometric traversal. It also holds for a prescribed monotone path that may stop short, as shown below. [Early stopping](selector-peak-early-stopping.md) gives the sharp tradeoff when trajectories may end at different rays. In that model the zero-extra-time rate is $G^{-4/3}$ and the crossover is at extra time of order $G^{-4/3}L$.

## The time available near the start

Write $T=1+t/L$ and $v=x_{\rm det}/[b(L+t)]$. The fastest forward travel has $T(1-v)=1$, and $T(1-v)$ is nondecreasing along every speed-limited path. If a path reaches $y$ by the deadline, then before reaching it
$$
1\le T(1-v)\le 1+(1-y)\sigma .
$$
The time spent in the first velocity interval of width $w$ beginning at $x$, including a cell-size padding, is therefore at most $C L(w+\sigma+h)$ with $h\asymp R_L/L$ the velocity cell width. In this calculation the padding accounts for the finite radius as in the [physical sweep reduction](selector-physical-sweep-action-accuracy.md#compressing-spatial-control-to-neighboring-velocity-cells). After that reduction the generator addresses a fixed number of adjacent cells at each stage, with vanishing channel comparison error at fixed $G,\sigma$. The number of cells is of order $1/h$.

Choose $w=\sigma+G^{-2}$ and take $\sigma_0$ small enough that this is an interior early interval for large $G$. Let $E$ denote its tested cells, including all occupied retained cells from the start to the end of the interval. Their input weight $p=\sum_{j\in E}a_j^2$ is comparable to $w$, with $a_j$ the normalized occupied amplitudes. At the end of the last lifetime in $E$, later cells beyond a fixed padding are untouched, and all tested outputs are finalized. Thus the final returned weight on $E$ is at most $p+O(h)$ on occupation, regardless of the mark. This uses the monotone order and number conservation.

## The full-output constraint bounds how quickly the reserve can grow

Let $\rho$ be the returned bath state on the occupied input with the mark ignored, and let $\Delta$ be the full half-diamond error in the compressed model. The ideal bath state is pure, $|u\rangle\langle u|$. Its actual block of weight $\langle u|\rho|u\rangle$ is at least $1-\Delta$. The off-diagonal vector between $u$ and its orthogonal complement has norm at most $\Delta$, using a norm-one Hermitian observable exchanging $u$ and the direction of that vector. The orthogonal block is positive. Consequently, for a finalized prefix projection $P$ with input weight $p_P=\langle u|P|u\rangle$,
$$
p_P-\operatorname{tr}(P\rho)\le \Delta p_P+2\Delta\sqrt{p_P}.
$$
The monotone sweep retires a common prefix before the lifetime of any one early cell. Its population at retirement equals its final population. Far future cells are still untouched at that point. The active occupied weight including the charged apparatus is therefore at most $C(h+\Delta\sqrt p)$ at entry to each early tested lifetime. The $h$ term accounts for the input mass of its neighboring cells. In particular, a small error limits storage more strongly near the beginning than a bound using only $\Delta$ on the whole packet.

Let $y_j$ be the final apparatus vector attached to returned bin $j$ with mark one. With $\xi=\sum_j a_j y_j$, one has $\|\xi\|^2\ge1-\Delta$. Write $\rho_1$ for the unnormalized mark-one bath output and $P_E$ for the early tested projection. The off-diagonal vector of $\rho_1$ between $u$ and its orthogonal complement also has norm at most $\Delta$, by a test on mark one alone. This gives
$$
\operatorname{Re}\langle u|\rho_1 P_E|u\rangle
 \ge p(1-\Delta)-\Delta\sqrt p .
$$
Equivalently the coherent sum of early marked amplitudes against $\xi$ is of order $p$ whenever $\Delta$ is a sufficiently small multiple of $\sqrt p$.

## The peak bound limits the coherent early output

For each tested bin, project onto final records with contact action below a cutoff $\theta$, using the [feedback action-clock comparison](selector-feedback-one-pass-action.md#compare-feedback-trees-on-an-action-clock) during its lifetime. Call the projection $Q_j$. The sum of early lifetime actions along any history is at most a fixed multiple of the peak times the early residence time. Choose $\theta=C_0G\sqrt h$ with a sufficiently large fixed $C_0$. Since $w\ge\sigma$, the record count and $a_j^2=O(h)$ show that the deleted weighted fraction satisfies
$$
\sum_{j\in E}a_j^2\|(I-Q_j)\xi\|^2\le p\|\xi\|^2/64.
$$
The early output weight is at most $p+O(h)$. By Cauchy-Schwarz the high-action contribution to the coherent sum is at most $p/8+o(1)$.

In the capped local comparison, make the tested bin a spectator, leaving the vacuum apparatus evolution on that bin. The starting local norm above gives
$$
\|Q_j(y_j-a_j\Pi_1\phi)\|
 \le C\theta\sqrt{h+\Delta\sqrt p},
$$
where $\phi$ is the final vacuum apparatus vector and $\Pi_1$ the mark-one projection. The vacuum mark-one probability is at most $\Delta$. Summing the low-action contributions against $a_jQ_j\xi$ bounds them by
$$
C p\left(\sqrt\Delta+G\sqrt{h+\Delta\sqrt p}\right).
$$
There are order $p/h$ early bins. The term from the vacuum alone has coefficient at most one in front of $p\sqrt\Delta$. A sufficiently small error compared with $\sqrt p$ forces this low-action bound to supply a fixed multiple of $p$. At fixed $G,\sigma$ and large age, this implies $\Delta\gtrsim 1/(G^2\sqrt p)$. If the error is already a fixed multiple of $\sqrt p$, it satisfies the same lower bound because $p\gtrsim G^{-2}$. Trimming and the spatial compression errors can be sent to zero after the age limit, uniformly over the permitted histories.

A prescribed monotone path that stops at $z<y$ misses a common tail. The [protected-mode bound](selector-uneven-adaptive-coverage.md#a-tail-protected-on-all-paths) and the static square-root error law give $y-z=O(\Delta^2)$ in the small-error case, since the band density has a lower bound. Along that path the earlier time estimate then uses $\sigma+O(\Delta^2)$ in place of $\sigma$. In the case $\Delta\lesssim\sqrt w$ this is still $O(w)$. Thus stopping short on a prescribed path gives the same lower order.

## Hold only while charging and discharging the reserve

If $\sigma$ is at most a sufficiently large fixed multiple of $G^{-2}$, the [fast peak-limited construction](selector-peak-limited-sweep.md#build-a-small-reserve-with-bounded-angles) gives error $O(G^{-1})$, which is the required order there. Otherwise choose plateau charge weight $r=C_1G^{-2}$ and a ramp width $w_{\rm r}=c_1\sigma$ in cumulative input probability, with constants chosen so $r/w_{\rm r}\le1/2$. Make the squared reserve rise linearly from zero to $r$ on the initial ramp, stay at $r$ through the middle, and fall linearly to zero on the final ramp.

In each bin subtract the reserve increment from its original outgoing squared amplitude. This implements the [lossless reserve rotation](selector-one-pass-action-accuracy.md#a-reserve-that-empties-at-the-final-bin). The outgoing amplitudes change only in the two ramps, by an $\ell^2$ norm at most $C r/\sqrt{w_{\rm r}}$. The slot empties at the final bin. In the middle the reserve is $\sqrt r$, so the per-bin action is $O(1/\sqrt{nr})$. A large enough constant $C_1$ makes these rotations fit the peak bound in the ordinary moving pulse windows. In the ramps the sum of angles is $O(w_{\rm r}\sqrt{n/r})$ by summing the inverse square root of the linear reserve. Use ray holds for those angles. Their total laboratory duration at the peak is $O(L w_{\rm r})$. Added time is amplified by only a fixed factor on subsequent forward travel across a regular band. A sufficiently small $c_1$ makes the schedule fit the time allowance.

This gives $O(G^{-2}/\sqrt\sigma)$ full error with a finite peak and no leftover excitation. Together with the fast-sweep construction it matches the lower bound across the stated range of $\sigma$.

Standalone checks evaluated the ramped reserves and holds on 524,288 bins at several peak multiples and ramp widths. The plateau rotations met the imposed per-bin peak and the scaled distortion remained bounded. A separate check verified the prefix-population inequality on 500 density matrices.
