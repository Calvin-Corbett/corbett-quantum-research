# Shifted velocity bins widen the joint age and peak regime

The sharp peak-limited early-stopping law holds in a wider simultaneous limit than the [single-grid proof](selector-joint-age-peak-scaling.md) gives. For radius $R_L=L^\alpha$, peak multiple $G_L\asymp L^\beta$, and any bounded small extra time allowance $\sigma_L\ge0$, the optimal full marked error is of order
$$
D_L=\frac{G_L^{-2}}{\sqrt{\sigma_L+G_L^{-4/3}}}
\qquad\text{if}\qquad
2\beta<\min\{1-\alpha,\ 2\alpha-1\}.
$$
At $\alpha=2/3$ this allows every $0<\beta<1/6$, including zero extra time. The lower bound permits monotone trajectory feedback and early stops. The construction randomizes the bin origin and gives the longest sweep positive probability.

Use the [same regular positive band and physical model](selector-peak-early-stopping.md), with the whole occupied packet supported in a band $[x,y]\subset(0,1)$ in ray units. Assume a velocity density bounded above and below on this band and momentum amplitude smooth up to each regular support endpoint. The peak is $G_L/\sqrt{LR_L}$. The returned bath state, mark and arbitrary input references are all part of the error.

## What shifting improves

Write $r=G_L^{-2}$ up to a fixed reserve constant, and choose the velocity cell width $h\asymp R_L/L$. In each cell take the normalized mode from multiplying the seed's momentum amplitude by a smooth cutoff $\chi_j$ in velocity. The cutoff equals one except within distance $O(\eta h)$ of the cell ends, where $\eta$ is small. For a chosen grid let $P_\theta$ project onto its modes and put $v_\theta=P_\theta u$ and $o_\theta=u-v_\theta$ in the occupied sector. Within cell $j$ the multiplier for $v_\theta$ is $c_j\chi_j$, with
$$
c_j=\frac{\int\chi_j\,d\mu}{\int\chi_j^2\,d\mu}=1+O(\eta)
$$
when all cell widths are comparable to $h$. The norm squared of $o_\theta$ is $O(\eta)$ by the [moving-bin recovery bound](selector-moving-detector-readout.md#one-coherent-meter-for-a-sequence-of-local-pulses).

Choose the grid offset $\theta$ uniformly from equally spaced offsets modulo one cell, using at least order $1/\eta$ offsets. Keep $x,y$ as the two true support endpoints. At either end merge a short partial cell into its neighbor so all cells still have comparable widths. The taper at an interior cell boundary then affects a fixed velocity for only an $O(\eta)$ fraction of the offsets. At the actual endpoints it affects a layer of width $O(\eta h)$ for every offset. Therefore
$$
\|\overline{o_\theta}\|\le C(\eta+\sqrt{\eta h}),\qquad
\overline{\|o_\theta\|^2}\le C\eta .
$$
The constants follow from the density bound and the pointwise $O(\eta)$ deviation of the mean multiplier away from the true endpoint layers.

Consider the ideal instrument that tags $v_\theta$ with mark one and retains $o_\theta$ with mark zero, using mark zero on vacuum. After discarding the grid offset, the mark-zero vacuum-to-occupied coherence differs from the full target by the vector $\overline{o_\theta}$. The occupied populations differ by at most a constant times $\overline{\|o_\theta\|^2}+\|\overline{o_\theta}\|$. For mark one, expand $\overline{|v_\theta\rangle\langle v_\theta|}-|u\rangle\langle u|$ using $v_\theta=u-o_\theta$. It is the sum of two terms linear in the mean omitted vector and one positive term of trace at most $\overline{\|o_\theta\|^2}$. These bounds also control the full error on arbitrary references. Thus shifting changes the effect of bin margins from order $\sqrt\eta$ for a fixed comparator to $O(\eta+\sqrt{\eta h})$ for the mixture.

## The lower bound keeps the full input packet

For the lower bound any fixed tapered grid suffices, and the input remains the original $u$. Compress the generator to make nonactive selected modes spectators, as in the [physical sweep lower bound](selector-physical-sweep-action-accuracy.md#compressing-spatial-control-to-neighboring-velocity-cells). The unselected bath complement may act as an extra storage system in the compressed model. Its initial excitation weight is at most $q=O(\eta)$. For a truly missed selected mode, the occupied amplitude on each record still evolves as on vacuum. In the [record-conditioned missed-tail estimate](selector-peak-early-stopping.md#the-ideal-output-records-can-miss-only-a-small-mean-tail), project only onto those selected modes and use the true $u$ in the ideal pure output. The terminal shortfall averaged against the target record vector is still $O(\Delta+h)$, because all cells retain weight comparable to $h$.

In the early-prefix argument, measure the population on retired selected modes. For a prefix of input weight $p$ the same trace-norm test gives a deficit at most $C\Delta\sqrt p$. Future inactive selected modes retain their initial population, and the initial missing complement weight is at most $q$. Thus the active input norm squared at an early lifetime is at most $C(q+h+\Delta\sqrt p)$. The final population in the early tested modes is at most $p+q+O(h)$. The marked coherence test is unchanged because its test vector is the projection of the full $u$ onto those modes. Repeating the weighted action cutoff with an early width comparable to $\sigma_L+\Delta+r$ gives
$$
q+h+\Delta\sqrt{\sigma_L+\Delta+r}\ \ge\ c r
$$
in the small-error case. The other case already gives the desired lower order. Hence $q+h=o(r)$ suffices for the sharp lower bound, with no approximation of the input by its normalized bin projection.

For both directions, before changing the grid the uniform spatial comparison error is bounded as in the [finite-age estimates](selector-joint-age-peak-scaling.md#resolving-the-bins-and-localizing-the-controls), up to a constant, by
$$
G_L h^{-1}(hR_L)^{1/2}(\eta hR_L)^{-m}.
$$
The derivative estimates are uniform in the offsets since cell widths are comparable and the tapered transitions have width $\eta h$. Choose $\eta=L^{-\kappa}$ with $2\beta<\kappa<2\alpha-1$, and then choose the fixed integration order $m$ large enough to make this error $o(r)$. The condition $2\beta<1-\alpha$ ensures $h=o(r)$. These slopes therefore suffice for the lower bound and for the upper mixture's projection error $O(\eta+\sqrt{\eta h})=o(r)$.

## Use a full sweep for the longest path

The upper bound can also dispense with resolving the old smallest nonzero terminal gap. Set $\delta=r^{2/3}$, the terminal-layer width, and put probability $p_*=r/\delta=\sqrt\delta$ on an exact full sweep that ends at $y$. For the remaining mass use the dyadic terminal law from the [early-stopping construction](selector-peak-early-stopping.md#a-randomized-early-stop-construction), with reach probability comparable to $p_*+(d/\delta)^{3/4}$ above a depth of order $h$. Align its positive shortfalls to cell boundaries in the chosen grid. Between the far edge and the shortest positive shortfall only the full sweep reaches the bins. Its time budget uses the fast initial gather, which needs no extra hold. The other paths use their saved travel time as before.

The short terminal strip has width $O(h)$ and reach probability $p_*$. Its contribution to mean borrowed weight is $O(h/p_*)=o(\delta)$ since $h=o(r)$. Its largest per-path bank demand is $O(h/p_*^2)=o(1)$. The foreground reserve on the full path is at most $Cr/p_*^2$, and the average reserve estimate is still $O(r/p_*)=O(\delta)$. All other terminal-layer estimates are unchanged because the aligned cutoffs and cell widths stay comparable to the dyadic ones. The reach-dependent positive and negative marker amplitudes cancel the mean missed-tail coherence on every retained cell, including cells in the last strip. The bin cutoffs at the actual support endpoints are handled by the shifted comparator.

More explicitly, on grid $\theta$ use the early-stop construction on the captured component $v_\theta$ and leave the complement $o_\theta$ as a spectator. Normalizing the captured component changes its bin weights by a common factor $1+O(\eta)$. The mean marker-one output differs from $v_\theta$ by $O(\delta)$ in norm. The generated mean marker-zero component on the retained modes is $O(\delta)$ and its occupied population is $O(\delta)$. In the mark-zero occupied density the cross terms with the untouched $o_\theta$ have norm at most $2\|o_\theta\|\,O(\delta)$. The charged output loss and the marker-one covariance are bounded as in the unshifted construction. Thus the conditional channel error relative to the grid comparator is $O(\delta)$ on the full code and arbitrary references. Averaging the comparators gives the claimed error $O(\delta)$ at zero extra time.

For larger $\sigma_L$, the completed-sweep reserve ramps on each grid give error $O(r/\sqrt{\sigma_L})$ relative to the same comparator. The ramp and weak-gather widths are resolved because $h=o(r)$. The spatial comparison and the shifted comparator errors are $o(r)$ in both regimes. Taking the better schedule proves the order $D_L$.

## Stronger peaks can use direct tagging

The cell-size restriction also has a concrete counterpart. At $R_L=L^{2/3}$, if $G_L$ is at least a sufficiently large constant times $L^{1/6}$, a fast local pulse window permits a fixed occupation-controlled pointer rotation in every bin. Use these rotations on the shifted grids, with no reserve or early stop. The output is the grid comparator in the localized limit. For any fixed $0<\varepsilon<1/3$ choose $\eta=L^{-1/3+\varepsilon}$. The total action is only of order $h^{-1}$ since the per-bin angle is fixed; the same comparison goes to zero faster than the comparator error with a sufficiently high integration order. The resulting full error is $O(L^{-1/3+\varepsilon})$ at the fastest traversal deadline. In particular this beats the continuation of the $G_L^{-4/3}$ law when $G_L=L^\beta$ with $1/6<\beta<1/4$. [The exact per-cell threshold](selector-per-cell-tagging-threshold.md) gives the transition for ordered bin gates and halves the sufficient peak for balanced physical tagging. The sharp constant with spatial overlap remains open.

Standalone checks evaluated 20 to 500 shifted grids for a nonuniform regular density and verified the mean omitted-vector estimate. The terminal-strip calculation checked grids with $h$ larger than $\delta^2$ and smaller than $r$, including the mean donor and reserve costs.
