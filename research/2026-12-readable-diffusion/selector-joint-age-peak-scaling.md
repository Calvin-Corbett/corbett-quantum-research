# Joint packet-age and peak scaling for moving readout

The sharp early-stopping error law holds when packet age and the peak multiple grow together. One sufficient window with radius $R_L=L^{2/3}$ and zero extra time is $G_L\asymp L^\beta$ for $0<\beta<1/8$. In this window the optimal full readout error is of order $L^{-4\beta/3}$ at large finite age. This window is sufficient for the localization proof below. [Shifted velocity bins](selector-shifted-bins-joint-scaling.md) widen this sufficient window to $\beta<1/6$ at $\alpha=2/3$ and give a direct-tagging regime at stronger peaks.

Use the [regular band and peak-limited early-stopping model](selector-peak-early-stopping.md), with $R_L=L^\alpha$ for $1/2<\alpha<1$. The fixed occupied packet has smooth momentum amplitude on a regular velocity band up to its support endpoints, with density bounded above and below there. The ray is monotone. The lower bound permits classical trajectory feedback, including history-dependent stops. The peak is $G_L/\sqrt{LR_L}$ and the deadline has extra normalized time $\sigma_L$ beyond the fastest outward sweep.

Suppose $G_L\asymp L^\beta$ for $\beta>0$. Let $\sigma_L\asymp L^{-s}$ for $s\ge0$, or $s=\infty$ for zero extra time. In the case of fixed extra time take it in the bounded range of the [time tradeoff](selector-peak-sweep-time-tradeoff.md). Put
$$
e=2\beta-\tfrac12\min\{s,4\beta/3\},\qquad
D_L=\frac{G_L^{-2}}{\sqrt{\sigma_L+G_L^{-4/3}}}\asymp L^{-e}.
$$
If
$$
2e<\min\{1-\alpha,\ 2\alpha-1\},
$$
then the optimal full marked half-diamond error is $\Theta(D_L)$ for sufficiently large $L$. All constants can depend on the fixed band, packet, exponents and peak and time prefactors. The bounds apply along the simultaneous sequence of ages and peak multiples.

## Resolving the bins and localizing the controls

Use velocity width $h_L\asymp R_L/L$ and let $\eta_L$ be the fraction of each bin used to taper its smooth momentum filter. Drop the cells crossing the two fixed support endpoints, and keep one normalized packet component in each other cell. The squared weight missed by this orthogonal family is $O(\eta_L+h_L)$ by the [bin recovery estimate](selector-moving-detector-readout.md#one-coherent-meter-for-a-sequence-of-local-pulses). The normalized projected seed thus differs from the given seed by $O(\sqrt{\eta_L+h_L})$ in norm. This bounds both actual and ideal code-channel changes uniformly in the processor. The retained bin weights remain comparable to $h_L$ as the taper fraction shrinks.

At an encounter, or away from the padded cell range in a protected-mode comparison, the known free mode has an oscillatory integral on a regular momentum interval. A normalized filter amplitude has derivative $L^1$ norms at most $C_m h_L^{1/2}(\eta_L h_L)^{-m}$. At detector distance of order $R_L$ from the corresponding ray, the phase derivative has magnitude of order at least $R_L$. The derivatives of its reciprocal introduce powers bounded by $C/h_L$, which are covered by the taper derivative bound. Integration by parts and summing or integrating over the spatial tube give the leakage norm
$$
\varepsilon_m(L)\le C_m(h_LR_L)^{1/2}(\eta_L h_LR_L)^{-m}.
$$
This holds for each selected mode outside its active range and for the exterior of its local window at a pulse. It also holds through a ray hold in the bounded observation horizon. For a fast pulse the window is a sufficiently small fixed multiple of $R_L$, as in the [finite-duration construction](selector-peak-limited-sweep.md#make-the-interaction-picture-rotation-over-a-finite-window).

There are $O(h_L^{-1})$ cells. The operator norm of the projection of the inactive family into the spatial tube is at most $C h_L^{-1/2}\varepsilon_m(L)$. Compressing the local generator to leave these modes as spectators, then applying the [record comparison](selector-feedback-one-pass-action.md#compare-feedback-trees-on-an-action-clock) with the peak-implied action bound $O(G_L h_L^{-1/2})$, changes the channel by at most
$$
C_m G_L h_L^{-1}(h_LR_L)^{1/2}(\eta_L h_LR_L)^{-m}.
$$
The pulse substitution for an upper construction is also bounded by this expression. The action is bounded on each history, so the number of histories or of randomized stopping choices does not multiply this estimate.

Choose $\eta_L=L^{-\kappa}$ with $2e<\kappa<2\alpha-1$. Then $\eta_L+h_L=o(D_L^2)$ and $\eta_L h_L R_L$ grows by a positive power of $L$. A fixed sufficiently large integer $m$ makes the compression and pulse error $o(D_L)$. These are joint-age estimates. The filter margins and the peak multiple here depend on $L$.

## The finite-cell lower bound

In the compressed model the missed-tail projection argument from [early stopping](selector-peak-early-stopping.md#the-ideal-output-records-can-miss-only-a-small-mean-tail) has no large-age step. If its error is $\Delta$, the terminal shortfall averaged against the nearly ideal mark-one record vector $\xi$ is $O(\Delta+h_L)$. The $h_L$ accounts for omitted end bins and contact padding. Test an early interval of width
$$
w_L=\sigma_L+\Delta+G_L^{-2}
$$
with input weight $p\asymp w_L$. A fixed-size width or larger already gives the claimed lower order through $\Delta$ in the shrinking-slack case. At bounded positive slack the tested width can be capped at a fixed regular fraction of the band. The mean early action against the same records is $O(G_L(w_L+h_L)/\sqrt{h_L})$ at small $w_L$, by the deadlines and the lifetime contact count. A cutoff of order $G_L\sqrt{h_L}$ then discards at most a fixed small fraction of the tested target weight. The high-action contribution to the early coherence is at most a fixed small fraction of $p$ because the final early population is at most $p+O(h_L)$.

The active weight at the entry of an early cell is $O(h_L+\Delta\sqrt p)$ by the [prefix-population estimate](selector-peak-sweep-time-tradeoff.md#the-full-output-constraint-bounds-how-quickly-the-reserve-can-grow). The low-action coherence bound and the output off-diagonal test give
$$
h_L+\Delta\sqrt{\sigma_L+\Delta+G_L^{-2}}\ \ge\ cG_L^{-2}
$$
in the small-error case $\Delta\le c'\sqrt p$. In the complementary case $\Delta$ already has the required lower order. All constants in these finite-cell estimates use the uniform comparability of the cell weights.

Since $D_L\le C G_L^{-4/3}$ and $h_L=o(D_L^2)$, one has $h_L=o(G_L^{-2})$. Solving the finite-cell inequality gives $\Delta\ge c'' D_L$. For example, when $\sigma_L\gtrsim G_L^{-4/3}$, either $\Delta\gtrsim\sigma_L$ or the square root gives the order $G_L^{-2}/\sqrt{\sigma_L}$. Below that scale the inequality gives $\Delta\gtrsim G_L^{-4/3}$. The $o(D_L)$ spatial comparison transfers the result to the physical detector.

## The constructions on the same age-dependent grid

When $\sigma_L\lesssim G_L^{-4/3}$, use the [randomized early-stop construction](selector-peak-early-stopping.md#a-randomized-early-stop-construction). With reserve weight $r\asymp G_L^{-2}$ its terminal layer has width $\delta=r^{2/3}\asymp D_L$, its deepest required shortfall is $\delta^2$, and the longest-sweep probability is of order $r/\delta$. The stop grid can be rounded to cell boundaries within $O(h_L)$, since $h_L=o(\delta^2)$. Its reach probabilities retain the same comparisons on the occupied cells. The tail sums for the mean borrowed and retained weights have the same bounds by comparability to cell width. The weak initial gather uses order $r/h_L$ bins, which tends to infinity. The ray-hold ramp on a longer path also resolves its width, as its width is at least a fixed multiple of $r$. The per-bin peak angles tend to zero because $G_L\sqrt{h_L}\to0$. Pulse and endpoint scheduling margins of order $R_L$ fit within the time saved by any chosen stop since even the smallest stop gap is much larger than $h_L$.

When $\sigma_L\gtrsim G_L^{-4/3}$, use the [completed-sweep ramps](selector-peak-sweep-time-tradeoff.md#hold-only-while-charging-and-discharging-the-reserve), keeping the same weight $r$ and taking ramp width proportional to $\sigma_L$. The width and reserve scale are both resolved because $h_L=o(D_L^2)$ and $D_L\lesssim G_L^{-4/3}$. The ramp bins cost order $L\sigma_L$ in ray holds, with the coefficient chosen to fit the extra time. The plateau gates fit the fast moving pulse windows at the same peak. This gives error $O(G_L^{-2}/\sqrt{\sigma_L})$. In both constructions the explicit spatial error above is $o(D_L)$, so the finite-radius instrument attains the matching bound.

The demonstrated range is widest at $\alpha=2/3$. It permits $\beta<1/8$ at zero extra time and $\beta<1/12$ at fixed positive extra time. Intermediate time allowances use the same inequality with the corresponding value of $s$.

Standalone checks evaluated the error exponents in five simultaneous regimes and checked the rounding of the deepest stop grid against the velocity-cell spacing.
