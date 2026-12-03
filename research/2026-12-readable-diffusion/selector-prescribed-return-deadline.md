# The return deadline with arbitrarily many prescribed turns

The deadline from the [capture-and-release construction](selector-return-distance-action.md) is also necessary for prescribed sweeps whose paths may change with packet age and have arbitrarily many turns. A strict deadline shortfall leaves a quantitative error floor at square-root action, even if the controls on the prescribed path use classical feedback.

Use the [physical detector model](selector-physical-sweep-action-accuracy.md) with radius $R_L=L^\alpha$, $1/2<\alpha<1$, speed cap $b$, and per-history action at most $K\sqrt{L/R_L}$ with fixed $K\ge1$. Suppose the whole occupied packet is in a positive regular ray band $[x,y]\subset(0,1)$ in units of $b$. Assume its velocity density on that band is bounded above and below by positive constants, with the regular momentum behavior used for the moving bins. The detector starts at the origin. For the dimensionless ray $v=x_{\rm det}/[b(L+t)]$, impose a maximum lag $d$ behind its running maximum, with $0<d\le y-x$. The path is prescribed independently of intermediate records. The target is full marked readout preserving the occupied packet and vacuum.

Set
$$
\Gamma_\star(d)
 =\frac{(1-x)(1+y)}{(1+x)(1-y)(1-y+d)} .
$$
For a fixed deadline ratio $\Gamma<\Gamma_\star(d)$, put $\epsilon=\min\{\epsilon_0,\log(\Gamma_\star(d)/\Gamma)\}$, with $\epsilon_0>0$ a fixed sufficiently small constant. Then
$$
\liminf_{L\to\infty}\Delta_L\ \ge\ c\,\epsilon^2/K^2
$$
for the full half-diamond error, uniformly over such prescribed paths. The constants can depend on the band and fixed model parameters. For any strict deadline slack above $\Gamma_\star(d)$, the capture-and-release loops give vanishing error if $K$ is sufficiently large of order $d^{-1/2}$. Choose the last loop width just below $d$ and finish on its release. Thus $\Gamma_\star(d)$ is the infimum deadline in this sufficiently large action range.

## A deadline deficit leaves a positive length of unreturned rays

In log age $u=\log(1+t/L)$ the speed cap gives $-1-v\le dv/du\le1-v$. An upward crossing of ray $q$ costs at least $dq/(1-q)$ in log age, and a downward crossing costs at least $dq/(1+q)$. These bounds apply to arbitrary Lipschitz paths. For instance, on a finite time mesh the sum of the weighted crossings is bounded by the corresponding positive and negative variations of $-\log(1-v)$ and $\log(1+v)$. Refining the mesh recovers every strict crossing, and their sum is bounded by the observation time in log age.

Let $C$ be the set of rays crossed downward. If the path reaches $z$ with $x<z\le y$, it ends at or above $z-d$. All rays below $z$ have at least one upward crossing after launch. A downward-crossed ray below $z-d$ has at least two upward crossings. Consequently
$$
\log\Gamma\ \ge\ -\log(1-z)+
 \int_{C\cap[x,z]}\left(\frac{1}{1+q}+
 \frac{\mathbf1_{q<z-d}}{1-q}\right)\,dq .
$$
With $z=y$ and all of $[x,y]$ counted in $C$, the right side is $\log\Gamma_\star(d)$. Changing $z$ by a small amount changes that full-coverage expression by at most a constant times $|y-z|$.

Choose $z=y-c_0\epsilon$ with a sufficiently small fixed $c_0>0$. If the path reaches $z$, the missing length in $[x,z]\setminus C$ is at least a constant times $\epsilon$, since the weights in the integral are bounded above on this band. If the path never reaches $z$, a fixed subinterval above it carries input weight of order $\epsilon$ and has a positive ray separation from the detector. The [untouched-mode comparison](selector-moving-detector-readout.md#velocities-missed-throughout-the-trajectory) makes the output weight of this component in mark one at most its input weight times the vacuum false-positive probability, up to vanishing error. The ideal mark-one weight on the component is its full input weight. These two probability tests already give $\Delta_L=\Omega(\epsilon)$ in that case.

## Deep returns and a uniform spectral test set

Fix a depth cutoff $\ell>0$. A drawdown excursion is a connected time interval on which the ray lies below its running maximum. The maximum is constant there. An excursion of depth greater than $\ell$ uses at least $\ell$ downward variation. Since the downward variation is at most $2\log\Gamma$, there are at most $2\log\Gamma/\ell$ such excursions, uniformly in the number of shallow turns. The union $B_\ell$ of their closed velocity intervals lies in $C$ up to their endpoints.

Use the [physical compression to velocity cells](selector-physical-sweep-action-accuracy.md#compressing-spatial-control-to-neighboring-velocity-cells) at width $h\asymp R_L/(bL)$. Discard cells in a fixed multiple of $h$ around $B_\ell$ and test the remaining cells in $[x,z]$. Padding the deep-return intervals this way costs $O(h/\ell)$ length. Thus, at fixed $\ell$ and large age, the tested cells have total input weight $p_T\ge c_1\epsilon$. Regular bin comparability makes the number of tested cells $O(p_T/h)$ after retaining the packet to sufficiently small fixed tolerance.

For a tested cell centered at $q$, start its lifetime when the running maximum reaches $q-C_0h$. End it when the maximum reaches $q+\ell+C_0h$, or at the deadline. The constant $C_0$ can be chosen larger than the contact padding of the compressed detector. All contact with the cell is inside this lifetime. Any later contact would require a deep return whose interval approached the cell, contradicting its selection. During the lifetime the interacting range lies inside $[q-\ell-O(h),q+\ell+O(h)]$: when the ray is below that range it is in a deep return whose maximum has already reached the entry threshold. Such a return would approach the tested cell. For the same reason the cells below the lower end of this range are permanently retired at entry, while cells above its upper end are still untouched. This is the prefix-population argument with a local buffer $\ell$ even if the path makes large returns elsewhere.

Apply the [contact-action comparison](selector-return-distance-action.md#count-contact-action-during-a-longer-lifetime) on each tested cell, with cutoff $\theta=C_2 K\sqrt h/p_T$. The sum of contact actions is at most a fixed multiple of the budget along each history, since the current spatial tube couples only a fixed number of cells. As each tested cell has weight $O(h)$, taking $C_2$ large enough keeps a fixed fraction of $p_T$ in the target amplitude on the low-action records. This contributes a norm of order $\sqrt{p_T}$ in the direct sum over tested outputs. The vacuum and fidelity tests reduce this by at most $O(\sqrt\Delta)$, with $\Delta$ the compressed-model half-diamond error.

The local capped isometry bound is $O(\theta\sqrt{\ell+h+\Delta})$ per tested cell, using the prefix weight, the untouched future and charge conservation. There are $O(p_T/h)$ cells, so their direct-sum norm is at most
$$
C K\sqrt{(\ell+h+\Delta)/p_T}.
$$
If $\Delta$ is smaller than a sufficiently small constant times $p_T$, comparison with the target norm gives $\ell+h+\Delta\ge c_3p_T^2/K^2$. Larger error also suffices. Choose $\ell$ a sufficiently small fixed multiple of $\epsilon^2/K^2$, and then take the age large. Trimming and the compressed-dynamics error can be taken small at fixed $\epsilon$ and $K$, with bounds uniform over the prescribed paths. This proves the stated floor. In particular, proliferating shallow turns cannot close a fixed deadline deficit.

## Randomized predetermined paths

The same deadline remains necessary for a random choice of prescribed paths before the run, with a weaker quantitative bound. For each fixed schedule the preceding lower bound is uniform. Write $e_i$ for the sum of its vacuum false-positive probability and the failure probability of the joint occupied test for mark one and the unchanged pure packet. An isometric dilation of that schedule is within $O(\sqrt{e_i})$ of an ideal dilation on the two codewords: project each output onto its correct mark and desired bath state, normalize the corresponding environment vector, and retain a copy of the mark in the environment. The [dilation norm inequality](https://arxiv.org/abs/quant-ph/0605009) then gives half-diamond error $O(\sqrt{e_i})$ for that schedule. The uniform floor forces $e_i=\Omega(\epsilon^4/K^4)$. Each of the two failure probabilities is a test of the mixed channel, so its error also has a positive floor of this order. A trajectory selected from intermediate measurement records is outside this deadline extension.

[Adaptive delivery times](selector-feedback-delivery-times.md) gives a feedback protocol with earlier mean occupied delivery at the same worst-case deadline, and gives an absolute lower bound on early completion for either label.

Standalone checks on 160 prescribed paths verified the travel-cost inequality and the number bound for deep excursions. More than 11,000 tested cell lifetimes obeyed the contact and buffer bounds in the sampled paths.
