# Peak coupling, sweep time, and selector readout error

A moving detector can use finite-duration weak pulses while the bath keeps propagating. The basic peak threshold is of order $1/\sqrt{LR_L}$ at packet age $L$ and detector radius $R_L$. Above it, the result depends on how much time the detector can spend near a velocity cell. On a fast monotone sweep, a peak multiple $G$ gives optimal label error of order $G^{-2}$ and full marked quantum error of order $G^{-1}$. A fixed positive amount of extra sweep time allows pauses on the rays and restores the $G^{-2}$ full-readout rate.

Use the [local apparatus and free bath model](selector-moving-detector-readout.md) with $R_L=L^\alpha$, $1/2<\alpha<1$, bounded scaled observation time, and peak bound $\|D(t)\|\le G/\sqrt{LR_L}$ on the controlled bath coupling in every history. Take the large-age limit at fixed $G$, then large $G$. For the sharp rates below assume the occupied packet is supported in one regular velocity band that the detector can sweep. The occupied bin weights are comparable to $1/n$ with $n\asymp L/R_L$. This includes a regular momentum interval with smooth amplitude up to its endpoints, density bounded above and below, and a finite jump to zero outside the support. The full error includes the returned packet, its mark and arbitrary references.

For the fast-sweep lower bounds require a monotone ray and a residence time of at most $C R_L$ in any fixed-width neighborhood of a velocity cell of width comparable to $R_L/L$. This holds, for example, when the ray has scaled velocity derivative bounded below by a positive constant on a neighborhood of the regular band. It permits control feedback and monotone trajectory feedback under the same residence bound. The constructive fast sweep also has bounded scaled derivative above, so neighboring pulse windows can be chosen disjoint.

## Make the interaction-picture rotation over a finite window

Let $b_j$ be a normalized localized bin mode in the arrival interaction picture. A pulse can run for a small fixed multiple of $R_L$ around its encounter. Alternatively, the detector can follow the ray of its central velocity $v_j$ with center $(L+t)v_j$ and hold that ray over a longer window. For fixed scaled observation time, bin width can be chosen narrow enough that the free image $U_0(t)b_j$ stays concentrated in the detector through either type of window. In the fast passage its center moves relative to the free image by only a small fraction of $R_L$. In a ray hold the center follows the free image. The [moving-bin integration-by-parts estimate](selector-moving-detector-readout.md#one-coherent-meter-for-a-sequence-of-local-pulses) applies uniformly over the window.

For a desired local rotation $e^{-iH_j}$, replace the bath mode in $H_j$ by the normalized local restriction of $U_0(t)b_j$, leaving the apparatus basis in place. Use the resulting local generator $\widetilde H_j(t)$ during the pulse with envelope $f_j(t)\ge0$ and $\int f_j=1$. In the interaction picture, $f_j(t)\widetilde H_j(t)$ gives $f_j(t)H_j$ up to norm bounded by $C f_j(t)\|H_j\|$ times the mode restriction error. This error tends to zero after summing the pulse actions, by Duhamel's bound. The implemented physical control has peak at most $\|H_j\|\max f_j$ and action at most $\|H_j\|$. A flat envelope of length $\tau_j$ gives peak $\|H_j\|/\tau_j$. The bath's free Hamiltonian remains in the laboratory evolution during the pulse.

In particular, a fast window of length comparable to $R_L$ at the scaled peak permits a rotation angle of order $G/\sqrt n$. A ray hold permits larger individual rotation angles by using proportionally longer intervals.

## Why the start of a fast sweep limits accuracy

The [action threshold](selector-moving-action-threshold.md) already implies trivial limiting marks if the peak is $o(1/\sqrt{LR_L})$, because the bounded observation time then gives action $o(\sqrt{L/R_L})$. At fixed $G$ the fast-sweep residence bound yields more.

Use the [velocity-cell compression](selector-physical-sweep-action-accuracy.md#compressing-spatial-control-to-neighboring-velocity-cells) to get an ordered band of active cells of fixed width. It has vanishing error at fixed $G$ because the action is $O(G\sqrt{L/R_L})$. Write $a_j$ for the occupied input amplitude in bin $j$. Consider the first $m$ bins and put $p=\sum_{j\le m}a_j^2$. Take $m$ of order $c n/G^2$ for a small fixed $c>0$. At the beginning of the lifetime of each of these early bins, the active component, including stored excitation and active neighboring cells, has squared norm at most $C(p+1/n)$ on the occupied input. All later cells outside the early window and its fixed padding remain untouched. This estimate uses the input mass and number conservation and applies on the record-purified state.

Let $y_{r,j}$ be the apparatus vector attached to returned bin $j$ and mark $r$, and $\phi$ the final vacuum apparatus vector. Make bin $j$ a spectator over its lifetime, with the same neutral apparatus evolution as on vacuum. Its action over that lifetime is at most $C G/\sqrt n$ by the residence bound. The [feedback action-clock comparison](selector-feedback-one-pass-action.md#compare-feedback-trees-on-an-action-clock) therefore gives
$$
\|y_{r,j}-a_j\Pi_r\phi\|
 \le C\frac{G}{\sqrt n}\sqrt{p+1/n}.
$$
Taking the direct sum over the early bins, the difference has norm at most $C G\sqrt{m/n}\sqrt{p+1/n}$. This is at most a small fixed multiple of $\sqrt p$ by choosing $c$ small. The cutoff and trimming errors may be taken to zero at fixed $G$ first. The constants are uniform for comparable regular bin weights.

Write $a$ for the vacuum mark-one probability. If it is bounded away from zero, the error is already larger than either claimed order. Otherwise the mark-zero baseline has norm $\sqrt{p(1-a)}$ across the early bins, so the occupied mark-zero probability is at least a fixed multiple of $p$. This gives an equal-prior label error lower bound of order $G^{-2}$.

For the full marked output, the mark-one weight on the early tested modes is at most $p(\sqrt a+C\sqrt c)^2$ in the large-age limit. The ideal output has coherence $\sqrt{p(1-p)}$ between its normalized early and late components. Test mark one with the norm-one observable exchanging these two components. Its actual expectation has magnitude at most twice the square root of the early mark-one weight, by positivity. Its ideal expectation is $2\sqrt{p(1-p)}$. With $a$ and $c$ small, the half-diamond error is at least a fixed multiple of $\sqrt p$, giving the $G^{-1}$ lower bound. Overlapping neighboring cells are included in this argument.

## Build a small reserve with bounded angles

The fast-sweep upper bounds use the same finite windows and one charged slot. On the initial $m=O(n/G^2)$ comparable bins, couple each bin weakly to the slot with a fixed angle $\theta\asymp G/\sqrt n$, using a sufficiently small prefactor. The occupied slot amplitude obeys
$$
s_j=s_{j-1}\cos\theta+a_j\sin\theta,\qquad s_0=0.
$$
Choose the constant in $m$ so that $s_m\ge c_0/G$, with $c_0$ large enough for the subsequent rotations within the allowed peak. This follows by summing the geometric recurrence. The prefactor of the initial angle can first be made small, raising the limiting reserve reached in order $n/G^2$ bins. All initial bins together have weight $O(G^{-2})$.

For label readout, gather each later bin completely into the slot. Its required angle is $\arctan(a_j/s_{j-1})\le a_j/s_m=O(G/\sqrt n)$, with constants chosen to fit the peak. A final charge check has no vacuum false positives, and only the residual early weight can cause missed labels. For full marked readout, use the [single-pass relay](selector-moving-action-threshold.md#full-marked-readout-in-a-single-sweep) in every later bin. Gather and emit its original amplitude with the correct neutral occupied marker, keeping the reserve fixed. The two angles per bin have the same peak allowance after dividing its window. Only the early part and retained slot component differ from the ideal dilation, with norm difference $O(\sqrt p)=O(G^{-1})$. This gives the matching full readout upper bound for a fast sweep.

## A fixed time allowance for ray holds

Now allow any fixed positive extra observation time beyond a forward traversal of the regular band. At each bin, pause the ray by moving the detector center at that bin's group velocity. The group velocities are inside the physical speed cap. Use the lossless [reserve profile](selector-one-pass-action-accuracy.md#a-reserve-that-empties-at-the-final-bin) of size $\rho$, which has action at most $C\sqrt{L/R_L}/\rho$ and full error at most $C\rho^2$. All its rotations can run during ray holds at the allowed peak. Their total laboratory time is at most $C L/(\rho G)$. Subsequent forward travel to a fixed far ray multiplies added time by at most a constant, since that ray is strictly below the speed cap. Choose $\rho$ of order $1/G$ with a coefficient large enough for the fixed time allowance, and take $G$ sufficiently large.

This gives $O(G^{-2})$ full error without losing excitation into the apparatus at the end. It matches the [physical monotone lower bound](selector-physical-sweep-action-accuracy.md), since the peak cap over a bounded observation time also gives total action $O(G\sqrt{L/R_L})$. Thus the fast-sweep $G^{-1}$ loss comes from the limited time available to build the initial reserve. The fixed extra time lets the detector supply that reserve with weak coupling while staying on the same ray.

[The extra-time crossover](selector-peak-sweep-time-tradeoff.md) gives matching bounds for intermediate allowances, including those that shrink with the peak multiple.

Standalone checks evaluated peak-capped reserve buildup and its residual early weight across four action multiples. A Fourier split-step check compared a rotation of angle $0.7$ with its ideal interaction-picture value. The finite-window gate error decreased to $0.00368$ for the moving window and $0.00325$ for the held window at age 65,536.
