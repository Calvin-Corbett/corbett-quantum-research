# Which revisits improve the selector action-accuracy bound

The inverse-square error bound survives a sweep through overlapping local blocks. A later return to a small set of velocity bins can remove that error. In an equal-weight model with total action $K\sqrt n$, the revisitable set must carry weight of order $K^{-2}$ to make the error vanish, and that order suffices if the detector can borrow its excitation before the ordinary sweep and return it afterward.

Both lower bounds allow classical feedback under only a per-history total action cap. The upper construction uses one charged slot. Work in the arrival interaction picture with the same excitation-preserving [one-pass readout model](selector-feedback-one-pass-action.md), allowing the stated changes to which modes a gate addresses.

## Revisits confined to neighboring blocks

Divide the bath into $n$ mutually orthogonal blocks with equal occupied input weights $1/n$. Let $u_k$ be the normalized input component in block $k$, so the occupied codeword is $\sum_k a_k u_k$ with $a_k=1/\sqrt n$. In stage $j$ the detector may address blocks $j,\ldots,\min(n,j+W-1)$ and the apparatus. The stages are ordered, but their controls and lengths can depend on records. The fixed width $W$ allows block $k$ to be addressed in several stages, from $\ell_k=\max(1,k-W+1)$ through stage $k$.

Let $\Delta$ be the full half-diamond error and $A=K\sqrt n$ the action bound along every history. Purify the records and let $v_k$ be the final apparatus vector attached to bath mode $u_k$. With the mark-one projector $\Pi_1$ and the vacuum apparatus vector $\phi$, put $y_k=\Pi_1v_k$ and $\xi=\sum_k a_k y_k$. The same tests as in the [fixed-bin feedback bound](selector-feedback-one-pass-action.md#the-one-pass-storage-and-fidelity-constraints) give
$$
\|\Pi_1\phi\|^2\le\Delta,\qquad
\|\xi\|^2\ge1-\Delta,\qquad
\sum_k\|y_k-a_k\xi\|^2\le\Delta.
$$

During the lifetime of block $k$ the only bath blocks that can interact are the contiguous set from $\ell_k$ through $\min(n,k+W-1)$. At the beginning of that lifetime all blocks below $\ell_k$ have been finalized. Their total population differs from their ideal population by at most $\Delta$ by the final prefix-population test, with the mark ignored. All blocks beyond $\min(n,k+W-1)$ are still untouched. Conservation gives squared norm at most $(2W-1)/n+\Delta$ for the occupied component in the interacting blocks and the charged apparatus at the beginning of the lifetime.

Let $Q_k$ keep only final records with action less than $\tau$ during this lifetime. To compare on those records, stop the lifetime at action $\tau$ and compress its generator to leave block $k$ as a spectator. In the spectator sector use the vacuum neutral apparatus generator. The generator change has norm at most twice the original norm. The block $k$ input at the beginning of its lifetime is $a_k u_k$ accompanied by the vacuum apparatus history. The compressed evolution therefore yields its mark-one baseline $a_k\Pi_1\phi$. After stage $k$ the block is finalized. The [capped action-clock comparison](selector-feedback-one-pass-action.md#compare-feedback-trees-on-an-action-clock) gives
$$
\|Q_k(y_k-a_k\Pi_1\phi)\|
 \le 2\tau\sqrt{(2W-1)/n+\Delta}.
$$

Each stage belongs to at most $W$ lifetimes. The sum of lifetime actions along a history is at most $WA$, so choose $\tau=4WA/n$. At most $n/4$ blocks on any history are removed by their high-action projections. As before, the record count on the nearly ideal amplitude $\xi$ gives
$$
\sqrt{3/4}\sqrt{1-\Delta}-2\sqrt{\Delta}
 \ \le\ 8WK\sqrt{(2W-1)/n+\Delta}.
$$
For fixed $W$, large $K$, and $n$ large first, this gives $\Delta=\Omega_W(K^{-2})$. For example when $\Delta\le1/64$ it implies $\Delta\ge 1/(256 W^2K^2)-(2W-1)/n$. The one-pass reserve profile is also allowed in this larger class, giving $O(K^{-2})$. This extends the lower bound to a fixed amount of overlap between neighboring blocks. [The physical sweep bound](selector-physical-sweep-action-accuracy.md) gives the corresponding lower bound for finite-radius spatial controls with a ray lag bounded by a constant times $R_L/L$. General trajectories without an ordered moving front remain open.

## A set available across the sweep

Now take $n$ equal-weight bins and designate a set $R$ of total input weight $r=|R|/n$. Its modes can be revisited at any time. The other bins are addressed once in a fixed order. Each ordinary stage may also address $R$ and the apparatus. Operations on $R$ alone may occur between ordinary stages.

Apply the same target-vector and record tests to the ordinary bin outputs. Just before an ordinary stage $j$, all earlier ordinary bins have been finalized and all later ordinary bins remain untouched. Regardless of how often $R$ has been visited, the total weight in $R$, the charged apparatus and the current bin is at most $r+1/n+\Delta$. This follows by subtracting the finalized ordinary prefix and the future ordinary input weights from one. In the low-action comparison for this stage, make the ordinary bin a spectator and continue to allow controls on $R$ and the apparatus. The resulting bound for its projected amplitude is $2\tau\sqrt{r+1/n+\Delta}$.

Use $\tau=4A/n$. At most $n/4$ ordinary stages can exceed this action on each record. Dropping the set $R$ and the high-action ordinary bins from the target vector leaves squared weighted norm at least $(3/4-r)\|\xi\|^2$ for $r\le1/4$. This proves
$$
\sqrt{3/4-r}\sqrt{1-\Delta}-2\sqrt\Delta
 \ \le\ 8K\sqrt{r+\Delta+1/n}.
$$
In the small-error range $\Delta\le1/64$ and $r\le1/4$, the left side is at least $1/4$. The larger-error and larger-set cases give the same order directly for $K\ge1$. In particular
$$
r+\Delta\ \ge\ \frac{1}{1024K^2}-\frac1n .
$$
Thus asymptotically zero error at fixed action multiple requires $r=\Omega(K^{-2})$ in this model. Feedback can distribute action and accesses to $R$ across histories, and the same bound holds.

## Returning the borrowed weight

For the upper bound, visit the $rn$ bins in $R$ first and coherently collect their occupied component into a single charged slot. Its amplitude is then $\sqrt r$. The [capture rotations](selector-moving-action-threshold.md#coherent-capture-at-the-threshold-scale) cost $O(\sqrt{rn})$. Across the ordinary bins, keep the stored amplitude constant. At each bin, collect its input against the slot and emit precisely its original amplitude with marker one. Each bin uses two rotations of angle at most $1/\sqrt{rn}$, and no ordinary bin needs a second gate encounter.

After the ordinary sweep, revisit the set $R$ in reverse order. The inverse capture angles release each original amplitude with marker one and empty the slot. The vacuum always has marker zero and the returned occupied packet is exactly the input packet. The total action is
$$
O(\sqrt{rn})+O(\sqrt n/\sqrt r).
$$
A weight of order $K^{-2}$ thus suffices for exact readout under a sufficiently large fixed multiple of the square-root budget, with the same scale as the necessary weight. For a regular swept band of a physical moving detector, the same construction restores the captured component with an arbitrary chosen neutral occupied meter state. The exterior keeps the vacuum meter state. The local pulses then give the corresponding static swept-band instrument on the regular windows in the large-age limit.

As a simple trajectory realization, take a positive regular velocity interval $[bx,by]$ with $0\le x<y<1$, and choose the loan from the near end. Follow a straight outbound path at speed $b$ to ray $by$, then return at speed $b$ until reaching ray $bx$. In the normalized age coordinate the outbound endpoint is reached at $T_1=1/(1-y)$, and the return ray is reached at
$$
T_2=\frac{1+y}{(1-y)(1+x)}.
$$
The identities follow from the [ray-coordinate geometry](selector-speed-limited-detector.md#reachable-velocity-intervals). These times are earliest for this outbound and return order. The return can leave all ordinary bins uncoupled as it crosses them and use the inverse pulses only in the loan interval. To implement fixed windows in the physical sweep one can keep them strictly inside the reached rays, so the mode localization and pulse-time margins from the [moving-detector construction](selector-moving-detector-readout.md#one-coherent-meter-for-a-sequence-of-local-pulses) apply.

Standalone checks on 40 adaptive sliding-block protocols verified the interacting-weight identity and lifetime action count. Exact bin calculations checked the borrow and release action at four loan weights, and 50 trajectory calculations checked the outbound and return endpoints.
