# Classical feedback preserves the one-pass action-accuracy rate

The [inverse-square action-accuracy result](selector-one-pass-action-accuracy.md) survives intermediate classical feedback when the bins are processed once in a fixed order. Each history may choose its own local controls and how much action to spend in each bin. The only action cap is the total along each history. If that cap is $K\sqrt n$ for $n$ equal-weight bins, the full marked readout error remains of order $K^{-2}$ for large $K$ after the large-bin-count limit.

The target reads the vacuum or occupied codeword, returns its ideal mark, and preserves the bath output and arbitrary references. The lower bound permits arbitrary coherent neutral and charged apparatus states. The [lossless reserve construction](selector-one-pass-action-accuracy.md#a-reserve-that-empties-at-the-final-bin) attains the order with one charged slot. The sequence of bins is fixed even though operations inside it may depend on all earlier apparatus records.

## Compare feedback trees on an action clock

Consider two protocols on the same finite record tree, with identical purified record operations and branch generators $D_h(t)$ and $\widetilde D_h(t)$. Suppress the common free evolution by using its interaction picture. Suppose on every branch
$$
\|D_h(t)-\widetilde D_h(t)\|\le\eta\|D_h(t)\|
$$
and the action of $D$ is at most $A$ along every history. Then one can compare their record-retaining isometries in operator norm with bound $\eta A$.

Reparametrize each edge of the tree by the action accumulated along its history, with rate $\|D_h(t)\|$ from the original generator for both protocols. A zero-action interval has no difference and can be collapsed in this picture. Label every record isometry by its cumulative action at occurrence. Along each history this leaves the order of the operations unchanged. Different active histories occupy orthogonal record sectors, so their generators can be placed in a direct sum at the same action coordinate. At a record operation, split that history with its original isometry while the other sectors remain unchanged. Equal clock values are ordered according to ancestry along each history. A terminal record waits with generator zero. This construction preserves every record amplitude of the original protocol. The laboratory schedules can differ between histories.

On the common action coordinate the difference of the direct-sum generators has norm at most $\eta$. Duhamel's bound can now be summed over the clock intervals between record operations. The common isometries preserve the running norm bound, so the final isometry gap is at most $\eta A$. This argument applies to a stopped protocol at a prescribed accumulated-action cap. Discarding the records gives a diamond distance at most twice the isometry bound by the [usual dilation inequality](https://arxiv.org/abs/quant-ph/0605009). In the [moving protected-mode comparison](selector-adaptive-detector-readout.md#a-pathwise-bound-from-vacuum-histories), this gives a bound linear in the product of the protected overlap and the history-wise action.

## The one-pass storage and fidelity constraints

Use the arrival interaction picture with $u=\sum_j a_j|j\rangle$, $a_j=1/\sqrt n$. Purify all apparatus records and the final mark measurement. Let $\phi$ be the final apparatus vector on vacuum, $v_j$ the final apparatus vector attached to bath bin $j$ on the occupied input, and $\Pi_1$ the mark-one projection. Write $y_j=\Pi_1v_j$, $\xi=\sum_j a_j y_j$, and let $\Delta$ be the full half-diamond error. The vacuum mark-one test, the occupied projector onto $u$ with mark one, and norm conservation give
$$
\|\Pi_1\phi\|^2\le\Delta,\qquad
\|\xi\|^2\ge1-\Delta,\qquad
\sum_j\|y_j-a_j\xi\|^2\le\Delta .
$$

Let $s_{j-1}^2$ be the total excitation weight in the apparatus immediately before processing bin $j$, summed over all records. The bins before $j$ retain their populations through the rest of the sweep. The bins not yet processed carry their original populations, because the apparatus acts on each such component as on vacuum until its own bin is addressed. Thus
$$
s_{j-1}^2=\frac{j-1}{n}-\sum_{\ell<j}\|v_\ell\|^2\le\Delta .
$$
The inequality is the final prefix-population test with the mark ignored. The fixed bin order gives the same physical prefix in every history.

## Most bins must work on low-action histories

Let the per-history budget be $A=K\sqrt n$ with $K\ge1$, and set $\tau=4K/\sqrt n$. For each bin $j$, let $Q_j$ project onto final records in which the action spent in that bin is strictly less than $\tau$. These record projections commute with the final mark projection. Stop the local feedback tree in bin $j$ as soon as its cumulative local action reaches $\tau$, and append an abort flag on those histories. The un-aborted amplitudes agree with the actual protocol on $Q_j$.

Immediately before the bin, the input part in bin $j$ has amplitude $a_j$ times the apparatus vacuum history vector. The other contribution that can reach bin $j$ is the charged apparatus component of norm $s_{j-1}$. Their combined norm is $\sqrt{a_j^2+s_{j-1}^2}$. Compare the stopped bin operation with an apparatus-only evolution using the vacuum restriction of each local generator. One can extend this restriction to an excitation-preserving apparatus generator of no greater norm, so the difference of the two generators has relative bound two. The action-clock result bounds their isometry gap by $2\tau$. On the part returned in bin $j$, all later gates act on the neutral apparatus as on vacuum. Applying the common later evolution for these components and projecting on the un-aborted record and mark one gives
$$
\|Q_j(y_j-a_j\Pi_1\phi)\|
 \le 2\tau\sqrt{a_j^2+s_{j-1}^2}.
$$

By the total per-history budget, at most $A/\tau=n/4$ bins can have high action on any one final record. Orthogonality of the record sectors therefore gives
$$
\sum_j a_j^2\|(I-Q_j)\xi\|^2\le\tfrac14\|\xi\|^2.
$$
The near-ideal output amplitude $a_j\xi$ must largely come from bins and histories that survive the action cutoff. The triangle inequality in the direct sum over bins, followed by the local bound above, gives
$$
\sqrt{3/4}\sqrt{1-\Delta}-2\sqrt{\Delta}
 \ \le\
 \left(\sum_j\|Q_j(y_j-a_j\Pi_1\phi)\|^2\right)^{1/2}
 \ \le\ 8K\sqrt{1/n+\Delta}.
$$
For $\Delta\le1/64$, the left side exceeds $1/2$. Consequently $\Delta\ge 1/(256K^2)-1/n$ in the small-error case, and the same order follows from the complementary case. This proves the lower bound in the stated limit. The same argument works when the bin weights are unequal but $\max_j a_j^2\le C/n$, with constants depending on $C$. In the record-count step, use $\tau=4CK/\sqrt n$.

[The revisit tradeoff](selector-revisit-action-tradeoff.md) extends this bound to a fixed amount of overlap between adjacent blocks and identifies the amount of revisitable weight needed for exact readout. Trajectories without an ordered moving front or a designated revisitable set remain open. Standalone checks compared clock-rescheduled and direct isometries on 64 feedback trees, with matching full and stopped isometries to below $8\times10^{-16}$. Checks on 48 adaptive six-bin protocols verified the prefix-population relation, the record-count inequality, and the capped local comparison.
