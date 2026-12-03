# Early stopping under a peak coupling limit

A detector can use the time saved by ending a sweep early to prepare a better quantum readout. With the deadline of the fastest full sweep and peak $G/\sqrt{LR_L}$, a randomized stopping construction improves the full error from order $G^{-1}$ to at most order $G^{-4/3}(\log G)^{2/3}$. A lower bound of order $G^{-4/3}$ holds for monotone stopping policies with classical trajectory feedback. The logarithmic gap remains open.

Use the [peak-limited physical sweep model](selector-peak-sweep-time-tradeoff.md) on a positive regular ray band $[x,y]\subset(0,1)$, in units of the detector speed cap. The occupied packet is wholly in the band, with comparable regular bin weights and velocity density bounded above and below. The target is the full marked readout of the vacuum and occupied codewords. Use a monotone ray, with observation ending by $T_{\rm f}+\sigma$ in normalized age $T$, where $T_{\rm f}=1/(1-y)$ and $0\le\sigma\le\sigma_0$ is extra time in packet ages for a fixed sufficiently small $\sigma_0$. Different histories may stop at different rays and times. Freely propagate early outputs to the common horizon for comparison. Take the large-age limit at fixed $G,\sigma$ before comparing rates for large $G$.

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

Let $r=C_1G^{-2}$ be a reserve weight with the constant large enough for fast relay rotations at this peak. Choose a terminal layer of width $\delta$ near $y$ and put $d_0=\delta^2$. Sample a terminal shortfall $d_i\in[d_0,\delta]$ before readout. Use a finite dyadic grid with reach probability $t(d)=\Pr(d_i\le d)\asymp\sqrt{d/\delta}$ for $d_0\le d\le\delta$. This follows by clipping and rounding down the distribution with that cumulative probability. The path stops at $y-d_i$. Its forward travel saves order $d_i L$ of time relative to $T_{\rm f}$.

Use this saved time for the initial ramp of the [ramped reserve](selector-peak-sweep-time-tradeoff.md#hold-only-while-charging-and-discharging-the-reserve) if $d_i\ge C r$. Build weight $r$ and keep it in the slot. This distorts the early occupied output vector by at most $C r/\sqrt{d_i}$. If $d_i<C r$, use the [weak initial gather](selector-peak-limited-sweep.md#build-a-small-reserve-with-bounded-angles) in fast windows instead. It gives a reserve comparable to $r$ and early output distortion at most $C\sqrt r$. The ramp width is a sufficiently small constant times $d_i$, so its ray holds fit the saved time. The mean early vector error over both regimes is at most
$$
C\frac r{\sqrt\delta}\bigl[1+\log(\delta/r)\bigr].
$$

For a terminal-layer bin at deficit $d=y-v$ with $d_0\le d\le\delta$, emit relative amplitudes $-(1-t)/t$ for mark zero and $1/t$ for mark one when the chosen path visits it. A missed bin carries its original amplitude with mark zero, like vacuum. Thus the mean mark-zero amplitude cancels and the mean mark-one amplitude equals the input amplitude on this layer. For path $i$ let $B_i$ be the extra excitation weight needed for the amplified tail outputs. Then
$$
B_i\lesssim \delta\log(\delta/d_i),\qquad
\overline B=2\int_{d_0}^{\delta}(1/t-1)\,d\mu\lesssim\delta .
$$
The second identity is the mean of the excess squared amplitudes of both marks over the original weight on visited bins. In addition give path $i$ a reserve floor $g_i=C_2r/t(d_i)^2$ through its terminal layer, interpreting the value at a grid boundary as the first reachable-cell probability. Its mean is at most $C r/\sqrt\delta$. Both $B_i$ and $g_i$ tend uniformly to zero for the choice of $\delta$ below.

Bank $B_i+g_i$ into the slot by slightly reducing the marker-one output amplitude on a fixed regular bulk interval before the terminal layer. The resulting mean vector change is $O(\overline B+\overline g)$. The slot is already nonempty, so these bank rotations fit the fast pulse windows. On the tail the incoming and desired outgoing amplitudes are at most a fixed multiple of $1/(\sqrt n\,t(d_i))$, and the reserved amplitude is at least $\sqrt{g_i}$. Gathering and emitting therefore uses angles at most a fixed multiple of $G/\sqrt n$ after choosing the reserve constants, as in the [finite-duration pulse construction](selector-peak-limited-sweep.md#make-the-interaction-picture-rotation-over-a-finite-window). Keep the floor in the apparatus at the end and include its charged state in mark one. Its mean loss probability is $O(r+\overline g)$. Fixed grid and pulse errors vanish in the large-age limit; regular bin weights allow the cutoff margins to shrink afterward.

The mark-zero occupied weight is $O(\delta+r)$. The part of the mean mark-zero amplitude from depths below $d_0$ has norm $O(\sqrt{d_0})=O(\delta)$, and the mean on the rest of the terminal layer cancels. The mean mark-one vector differs from the desired packet by the early, donor and common-tail errors. Its output covariance and the slot loss together have trace bounded by one minus the squared norm of the mean mark-one vector. The [marked-output estimate with references](selector-sharp-band-speed-rate.md#storage-and-error-estimates) then gives full half-diamond error
$$
O\left(\delta+\frac r{\sqrt\delta}\,[1+\log(\delta/r)]\right).
$$
Take $\delta=(r\log(1/r))^{2/3}$ for large $G$. The allowed deadline is $T_{\rm f}$ and the error is $O(G^{-4/3}(\log G)^{2/3})$. This construction uses a predetermined random stop, while the lower bound covers intermediate trajectory feedback.

Standalone checks verified the dyadic tail-amplitude cancellation, mean borrowed weight and reserve costs across peak multiples from 256 to 65,536. Separate record-conditioned tests checked the missed-tail projection inequality.
