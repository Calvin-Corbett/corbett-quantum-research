# Early stopping under a peak coupling limit

A detector can use the time saved by ending a sweep early to prepare a better quantum readout. At the fastest full-sweep deadline and peak $G/\sqrt{LR_L}$, the optimal full error has order $G^{-4/3}$. A randomized stopping schedule attains it, and the lower bound allows classical trajectory feedback. With extra normalized time $\sigma$ the optimal order is $G^{-2}/\sqrt{\sigma+G^{-4/3}}$ for bounded small $\sigma$.

Use the [peak-limited physical sweep model](selector-peak-sweep-time-tradeoff.md) on a positive regular ray band $[x,y]\subset(0,1)$, in units of the detector speed cap. The occupied packet is wholly in the band, with comparable regular bin weights and velocity density bounded above and below. The target is the full marked readout of the vacuum and occupied codewords. Use a monotone ray, with observation ending by $T_{\rm f}+\sigma$ in normalized age $T$, where $T_{\rm f}=1/(1-y)$ and $0\le\sigma\le\sigma_0$ is extra time in packet ages for a fixed sufficiently small $\sigma_0$. Different histories may stop at different rays and times. Freely propagate early outputs to the common horizon for comparison. Take the large-age limit at fixed $G,\sigma$ before comparing rates for large $G$.

[Joint age and peak scaling](selector-joint-age-peak-scaling.md) gives an explicit simultaneous regime in which the same error law holds.

## The ideal output records can miss only a small mean tail

Use the [velocity-cell compression](selector-physical-sweep-action-accuracy.md#compressing-spatial-control-to-neighboring-velocity-cells) at width $h\asymp R_L/L$. Neighboring overlaps occupy a fixed padded number of cells, and the comparison error vanishes at each fixed $G,\sigma$. Keep all classical records in a purified apparatus, including stop decisions and mark. The following estimates first concern the compressed model.

Write $u=\sum_j a_j b_j$ for the occupied codeword, with orthogonal selected bin modes $b_j$ and nonnegative amplitudes $a_j$. Let $Y$ be the purified mark-one occupied output and $\phi_1$ the mark-one apparatus vector on vacuum. Define $\xi=(\langle u|\otimes I)Y$. For half-diamond error $\Delta$,
$$
\|\phi_1\|^2\le\Delta,\qquad
\|\xi\|^2\ge1-\Delta,\qquad
\|Y-u\otimes\xi\|^2\le\Delta.
$$
On a history $h_0$, a bin farther than the contact padding beyond the terminal ray was never active. Its output component on mark one is exactly $a_j(\phi_1)_{h_0}$, since the inactive excitation sees the vacuum apparatus dynamics. Project jointly onto these missed bin and record pairs. The projected actual vector has norm at most $\sqrt\Delta$, and so does the projected residual $Y-u\otimes\xi$. Therefore
$$
\sum_{h_0} \|\xi_{h_0}\|^2
  \sum_{j\ {\rm missed\ on}\ h_0} a_j^2 \ \le\ 4\Delta .
$$
This controls the mean missed weight under the record weights of the nearly ideal returned output. With the lower density bound, the record-weighted mean terminal shortfall $d_{h_0}=(y-v_{h_0}^{\rm end})_+$ is $O(\Delta+h)$, including the cell padding.

## The lower bound with adaptive stopping

Set $w=\sigma+\Delta+G^{-2}$. The case where $w$ exceeds a fixed small band fraction already has the required lower order for small $\sigma$. Otherwise test the initial prefix of width $w$, with weight $p\asymp w$. On history $h_0$, the nondecreasing quantity $T(1-v)$ is at most $(T_{\rm f}+\sigma)(1-v_{h_0}^{\rm end})$ before it stops. The time in the early tested region including padding is at most $C L(w+\sigma+d_{h_0}+h)$. Multiply by the peak and sum with weights $\|\xi_{h_0}\|^2$. The record-weighted sum of early lifetime actions is at most $C G(w+\sigma+\Delta+h)/\sqrt h$, since each contact time belongs to only a fixed number of cell lifetimes.

Choose an action cutoff $\theta=C_0G\sqrt h$ for each tested cell and keep the low-action records in $Q_j$. The preceding weighted action estimate gives
$$
\sum_{j\ {\rm early}} a_j^2\|(1-Q_j)\xi\|^2\le p/64
$$
for a sufficiently large fixed $C_0$. The final early output population is at most $p+O(h)$ by number conservation and monotonicity. Thus the high-action records contribute at most $p/8+o(1)$ to the early coherence tested against $\xi$.

The [small-prefix population estimate](selector-peak-sweep-time-tradeoff.md#the-full-output-constraint-bounds-how-quickly-the-reserve-can-grow) still gives active weight $O(h+\Delta\sqrt p)$ at entry to an early cell lifetime. Earlier cells are finalized at that point and later cells beyond the padding are untouched. For a record that stops before entry the tested cell is a spectator throughout. The [capped action-clock comparison](selector-feedback-one-pass-action.md#compare-feedback-trees-on-an-action-clock) bounds the low-action contribution to the early coherence by $C p(\sqrt\Delta+G\sqrt{h+\Delta\sqrt p})$. The trace-norm off-diagonal test requires that the full early coherence be at least $p(1-\Delta)-\Delta\sqrt p$. If $\Delta$ is below a sufficiently small multiple of $\sqrt p$, the low-action records must supply order $p$ of coherent amplitude. Otherwise $\Delta$ already satisfies the bound below. Taking the large-age limit and shrinking the packet trimming gives
$$
\Delta\sqrt{\sigma+\Delta+G^{-2}}\ \ge\ cG^{-2}.
$$
In particular $\Delta\gtrsim G^{-2}/\sqrt{\sigma+G^{-4/3}}$. For $\sigma\gtrsim G^{-4/3}$ this matches the full-traversal upper bound in the [extra-time tradeoff](selector-peak-sweep-time-tradeoff.md). At zero extra time it gives $\Delta=\Omega(G^{-4/3})$ even with early stops.

## A randomized early-stop construction

Let $r=C_1G^{-2}$ be a reserve weight large enough for relay rotations in fast windows. Set the terminal layer width $\delta=r^{2/3}$, the smallest terminal shortfall $d_0=\delta^2$, and the probability $p_0=r/\delta=\sqrt\delta$. Choose the longest sweep with probability at least $p_0$. Distribute the remaining probability using the cumulative law $(d/\delta)^{3/4}$, clipped and rounded down to dyadic stops $d_i\in[d_0,\delta]$. Thus the reach probability in the terminal layer is
$$
t(d)=\Pr(d_i\le d)\asymp p_0+(d/\delta)^{3/4}.
$$
All stop choices are sampled before readout. The path ending at $y-d_i$ saves order $d_iL$ on the fastest full traversal.

Use this saved time for the initial ramp of the [ramped reserve](selector-peak-sweep-time-tradeoff.md#hold-only-while-charging-and-discharging-the-reserve) if $d_i\ge Cr$. Build weight $r$ and keep it in the slot. This changes the early occupied output vector by at most $C r/\sqrt{d_i}$. If $d_i<Cr$, use the [weak initial gather](selector-peak-limited-sweep.md#build-a-small-reserve-with-bounded-angles) in fast windows, with comparable stored weight and early output error at most $C\sqrt r$. The ramp width is a sufficiently small constant times $d_i$, so the ray holds fit the saved time. The longest-sweep probability contributes $O(p_0\sqrt r)$ to the mean early error. The power-law part has probability $O((r/\delta)^{3/4})$ below $Cr$ and gives an integral of $r d^{-1/2} \,d[(d/\delta)^{3/4}]$ above $Cr$. Thus the mean early vector error is at most
$$
C\left(p_0\sqrt r+\frac{r}{\sqrt\delta}\right)=O(\delta).
$$

For a terminal-layer bin at deficit $d=y-v$ with $d_0\le d\le\delta$, emit relative amplitudes $-(1-t)/t$ for mark zero and $1/t$ for mark one on paths that reach it. A missed bin carries its original amplitude with mark zero, like vacuum. This cancels the mean mark-zero amplitude and reproduces the input mean mark-one amplitude. For path $i$ let $B_i$ be the extra excitation weight for the amplified tail outputs. Their squared amplitudes exceed the input squared amplitude by $2(1-t)/t^2$. Therefore
$$
B_i\lesssim \int_{d_0}^\delta \frac{dd}{[p_0+(d/\delta)^{3/4}]^2}
 \lesssim \delta p_0^{-2/3},
 \qquad
 \overline B=2\int_{d_0}^\delta(1/t-1)\,d\mu\lesssim \delta .
$$
For the per-path bound, split the integral at $\delta p_0^{4/3}$. Both terms are finite and the pathwise cost tends to zero.

Let $t_i=\Pr(d_\ell\le d_i)$ be the cumulative weight through stop $i$ in increasing order of shortfall. Give path $i$ a reserve floor $g_i=C_2 r/t_i^2$ through its terminal layer. Its maximum is at most $C r/p_0^2$, which tends to zero. For its mean, put $t_{-1}=0$ with the deepest stop indexed by zero. The contribution at zero is $C_2r/t_0$. Each later term uses the exact probability $t_i-t_{i-1}$ and satisfies
$$
\frac{t_i-t_{i-1}}{t_i^2}\le\frac1{t_{i-1}}-\frac1{t_i}.
$$
Hence $\overline g\le C r/p_0=O(\delta)$. The added probability at the deepest stop raises the reach probability of the farthest bins. It bounds the average reserve cost while contributing only $O(p_0\sqrt r)$ to the early error.

Bank $B_i+g_i$ into the slot by slightly reducing the marker-one amplitude on a fixed regular bulk interval before the terminal layer. The change in the mean vector is $O(\overline B+\overline g)$. The slot already has weight comparable to $r$ during this bulk interval, so these rotations fit the fast pulse windows. On the tail the incoming and desired outgoing amplitudes are at most a constant times $1/(\sqrt n\,t_i)$, and the slot amplitude is at least $\sqrt{g_i}$. Gathering and emitting therefore uses angles of order at most $G/\sqrt n$, with constants chosen to fit the peak using the [finite-duration pulses](selector-peak-limited-sweep.md#make-the-interaction-picture-rotation-over-a-finite-window). Keep the floor in the apparatus at the end and include its charged state in mark one. The average loss probability is $O(r+\overline g)=O(\delta)$. Fixed grid and pulse errors vanish at large age, and regular bin weights allow the cutoff margins to shrink afterward.

The mark-zero occupied weight is $O(\delta+r)$. The mean mark-zero vector has norm $O(\delta)$ from the early part and the common exterior below $d_0$, since the rest of its terminal-layer contribution cancels. The mean mark-one vector differs from the input by order at most $\delta$, counting the early, donor and common-tail errors. The mark-one covariance and the charge retained in the apparatus together have trace at most one minus the squared norm of this mean vector. The [marked-output estimate with references](selector-sharp-band-speed-rate.md#storage-and-error-estimates) gives $O(\delta)=O(G^{-4/3})$ full half-diamond error at deadline $T_{\rm f}$.

Combining this schedule with the [completed-sweep upper bound at positive extra time](selector-peak-sweep-time-tradeoff.md) gives upper order $G^{-2}/\sqrt{\sigma+G^{-4/3}}$. This matches the adaptive lower bound above.

Standalone checks verified the dyadic tail-amplitude cancellation, pathwise donor bound and mean reserve cost for peak multiples from 256 to 1,048,576. The coefficient of the mean reserve weight after dividing by $\delta$ stayed below two in those checks.
