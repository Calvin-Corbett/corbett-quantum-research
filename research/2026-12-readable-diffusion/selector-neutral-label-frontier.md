# The neutral-meter label frontier over all sweep deadlines

The best label error can be computed at every prescribed deadline in the smooth neutral-meter model. The optimization has three parts: where to end the sweep, how to bias the final mark, and how to distribute the remaining time across rays. The allocation can be solved by a scalar time-price multiplier, including when the benefit of slowing is nonconvex.

[The full neutral-meter frontier](selector-neutral-full-frontier.md) gives the exact matrix optimization for the returned quantum state and its mark, with converging exposure brackets.

Use the [position-diagonal neutral-meter model](selector-neutral-sweep-optimization.md) with prescribed scaled trajectories, optional control feedback and no charged storage. The occupied packet has regular positive velocity density $f$ supported in a compact band or finite union $I\subset(0,b)$, where $b$ is the physical speed cap. Put $d\mu(v)=f(v)\,dv$ and let $\pi_0,\pi_1$ be the vacuum and occupied priors. The total normalized deadline is $\Gamma$. Write $g=4\kappa$ for balanced control of peak coefficient $\kappa$, and $g=2\kappa$ when the vacuum generator is zero. The result concerns the large-age limit.

## Reduce the path to contact time and a final ray

Let $z$ be the largest ray reached by a prescribed trajectory. One can restrict to $0\le z\le\min\{\sup I,b(1-\Gamma^{-1})\}$. Rays above $z$ have the vacuum meter state. On rays up to $z$, at least one upward crossing is required, so the contact density in log age is at least $1/(b-v)$. The minimal approach and traversal time is $\log[b/(b-z)]$. For the visited set $I_z=I\cap[0,z]$, write
$$
H(z)=\log\Gamma-\log\frac{b}{b-z},\qquad
\ell(v)=\frac1{b-v}+e(v),\qquad
e(v)\ge0,\qquad \int_{I_z}e(v)\,dv\le H(z).
$$
Every prescribed path in the class obeys these constraints by the [crossing-density bound](selector-neutral-sweep-optimization.md#contact-time-is-a-local-cost-in-velocity). Conversely, a monotone path realizes a chosen density by using speed $d v/d\log T=1/\ell(v)$ in the occupied part and the fastest forward speed elsewhere. The aperture edges and any measurable allocation can be approximated by regular speed profiles. Positive surplus time can be left unused.

Let $\sin^2\psi$ be the final vacuum false-positive probability. The distance of its pure meter state to the mark-one projection subspace in a dilation is $\pi/2-\psi$. On a ray of contact density $\ell(v)$, the neutral-meter angle from the vacuum is at most $g\ell(v)$. The triangle inequality gives occupied miss probability at least
$$
h(\psi+g\ell(v)),\qquad h(t)=\cos^2\!\bigl(\min\{t,\pi/2\}\bigr)
\quad(t\ge0).
$$
All ray-wise bounds can be attained together. Use a common real two-dimensional meter, rotate each ray toward the same mark-one subspace, and stop its rotation at angle $\pi/2-\psi$ if its available angle is larger. The [calibrated moving potential](selector-neutral-sweep-optimization.md#a-monotone-schedule-and-exact-ray-calibration) implements these angles on the monotone schedule by allowing the target angle to depend on the ray. Smooth profiles and pulse margins approximate the infimum. In particular, the zero-cost initial choice of final measurement basis can be shared across velocities; there is no independent choice of vacuum bias for each ray.

The exact limiting infimum of label risk over prescribed paths and their allowed controls is therefore
$$
\inf_{\substack{0\le z\le \min(\sup I,b(1-\Gamma^{-1}))\\0\le\psi\le\pi/2}}
\left[
  \pi_0\sin^2\psi+\pi_1\mu(I\setminus I_z)\cos^2\psi+
  \inf_{\substack{e\ge0\\\int_{I_z} e\le H(z)}}
  \pi_1\int_{I_z} f(v)h\!\left(\psi+\frac{g}{b-v}+g e(v)\right)\,dv
\right].
$$
Randomly selecting a prescribed trajectory before seeing the input cannot reduce the infimum of this linear Bayes risk.

## An exact scalar solver for the allocation

Fix $z,\psi$ and write $a(v)=\min(\pi/2,\psi+g/(b-v))$, $W(v)=\pi_1 f(v)$ and $e_{\max}(v)=(\pi/2-a(v))/g$. Spending time above $e_{\max}$ has no label benefit. Introduce a nonnegative price $\lambda$ for extra log age. The allocation value is
$$
\max_{\lambda\ge0}
 \left\{
 \int_{I_z}\min_{a(v)\le t\le\pi/2}
 \left[W(v)\cos^2 t+\frac{\lambda}{g}(t-a(v))\right]\,dv
 -\lambda H(z)
 \right\},
$$
with a supremum understood if needed at zero slack. At positive price the pointwise minimum is attained at the baseline $a(v)$ or at
$$
t_+(\lambda,v)=\frac{\pi-\arcsin(\lambda/(gW(v)))}2,
$$
when $0<\lambda<g W(v)$ and $t_+\ge a(v)$. The stationary point below $\pi/4$ is a maximum. At zero price the endpoint $\pi/2$ is optimal, and at $\lambda\ge gW(v)$ the baseline is optimal.

The local cosine-squared cost changes curvature, so enforcing a stationary equation alone can miss the global allocation. To see why the scalar price still gives the exact value, take the smallest and largest time allocations minimizing the pointwise expression at its maximizing price. The right and left derivatives of the minimized integral are their respective integrals. When $0<H(z)<\int e_{\max}$ the maximizing price is positive, and these two integrals bracket $H(z)$. Select the larger minimizer on a subset of the tied rays with exactly the desired added time. Such a subset exists because the velocity measure is nonatomic. This gives an admissible allocation attaining the price bound. Zero slack uses the baseline, and slack at least $\int e_{\max}$ uses the full angle on every visited ray. For any chosen outer variables this reduces the optimization to a scalar price, comparisons of at most two candidates per ray, and splitting ties.

For illustration, the local cost with baseline angle $0.3$ radians has a tie between $0.3$ and approximately $1.025200$ radians at the appropriate time price. Spending half the available rays at the larger angle gives average squared miss amplitude about $0.59098$. Using the same mean time uniformly gives $0.62157$ in this local example.

## An optimal label sweep can end before the far edge

For a uniform occupied band $[0.2,0.75]$, with $b=1$, $g=0.65$, equal priors and $\Gamma=4$, the fastest full traversal has no spare time. Its best label risk is approximately $0.05613$. A feasible sweep ending near $0.72428$, with the time saved allocated to earlier velocities, gives risk about $0.04362$. The unvisited tail is included in that risk. Its mean error decreases because extra interaction on the visited rays outweighs the extra missed weight on the tail.

The same allocation supplies bounds on the full marked error at any deadline. Let $M_0$ be the minimum occupied miss probability when vacuum false positives are constrained to zero, obtained by setting $\psi=0$ and solving for the path and allocation. For any control, the vacuum-to-occupied coherence remaining after forgetting the mark has norm at least the square root of the corresponding cap-limited miss integral. Hence the optimal full half-diamond error is at least $\tfrac12\sqrt{M_0}$. Conversely the $\psi=0$ construction returns marked components $u\cos t$ and $u\sin t$ and has full error at most $\tfrac{1+\sqrt2}{2}\sqrt{M_0}+\tfrac12 M_0$. This follows by bounding the off-diagonal reference block by $\sqrt{M_0}$ times its input coherence and the returned occupied vector difference by $\sqrt{M_0}$. The [near-deadline analysis](selector-neutral-deadline-error.md) gives the exact leading full-error coefficient when the shortfall tends to zero.

Standalone calculations checked the scalar price and feasible allocations on grids up to 54,400 velocity cells, including the shorter-sweep comparison and the nonconvex tie example.
