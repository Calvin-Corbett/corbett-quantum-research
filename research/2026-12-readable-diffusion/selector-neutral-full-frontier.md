# The full neutral-meter readout frontier

For a fixed velocity exposure, the optimal full marked quantum error has an exact semidefinite formulation. It keeps the coherence between vacuum and the occupied packet, the coherence between different velocities, and arbitrary input references. Stepwise upper and lower exposure bounds give converging finite programs with an explicit error bracket. Optimizing the exposure over admissible sweeps gives a variational formula at any prescribed deadline.

Use the [position-diagonal neutral-meter model](selector-traveling-potential-threshold.md). The occupied packet has velocity law $\mu$ on a regular band. After the known free motion has been removed, represent it by the constant unit vector $u(v)=1$ in $L^2(\mu)$. The target instrument marks vacuum and occupation, returning the corresponding codeword. Let $A(v)\in[0,\pi]$ be the available relative meter angle, clipped at $\pi$. For example, on a prescribed trajectory of [contact density $\ell$](selector-neutral-sweep-optimization.md#contact-time-is-a-local-cost-in-velocity), $A(v)=\min(\pi,g\ell(v))$ with $g=4\kappa$ under balanced control and $g=2\kappa$ for a stationary vacuum generator. Missed rays have angle zero.

## The feasible meter fields

The vacuum meter has a unit vector $\phi_0$. Each occupied ray has a unit meter vector $\phi(v)$, with the measurement flags included in orthogonal mark sectors. The controlled angular cost implies the real-overlap condition
$$
\operatorname{Re}\langle\phi_0,\phi(v)\rangle\ge\cos A(v).
$$
This uses the angle on the real unit sphere, which keeps phase relative to vacuum. On a common clock the length from the generator difference is at most its integrated norm, and common record isometries preserve real inner products. Thus the condition also holds with control feedback on the fixed trajectory. A phase change that would be invisible to the label alone can affect vacuum-to-occupation coherence.

Conversely a pair of unit vectors with real angle $\theta\le A(v)$ can be connected by a controlled generator of integrated norm $\theta$. For $0<\theta<\pi$, write the desired vector as $\cos\theta\,\phi_0+\sin\theta\,q$ with $\operatorname{Re}\langle\phi_0,q\rangle=0$. On the complex span choose the Hermitian generator with $H\phi_0=iq$ and $Hq=-i\phi_0$, and extend by zero. It has norm one on the span. These assignments agree when $q$ is a purely imaginary multiple of $\phi_0$. Zero angle and the antipodal case follow by a stationary state and an angle-$\pi$ rotation. This proves feasibility in the limiting independent-ray model, including arbitrary phases.

For physical implementation it is enough to use stepwise fields and smooth their transition regions at arbitrarily small input weight. With a zero vacuum generator, the [calibrated monotone sweep](selector-neutral-sweep-optimization.md#a-monotone-schedule-and-exact-ray-calibration) can transport each ray through its prescribed matrix rotation. With balanced control, work in the vacuum meter frame. At each time choose the vacuum generator in that frame to be minus half the relative generator at the center ray. The desired relative generator at other rays in the tube differs from the centered generator by $O(1/L)$ for fixed smooth profiles, because the ray width of the tube is $O(R_L/L)$. Multiplying it by the local cutoff keeps both physical generator norms within half the maximum relative strength up to the resulting $O(1/L)$ correction. The vacuum evolution conjugates these prescribed generators back to the laboratory frame. With a strict angle margin the peak cap holds. Approximation with arbitrarily small angle and scheduling margins gives the stated infimum. Necessity for any fixed prescribed geometry follows from the [ray transport comparison](selector-traveling-potential-threshold.md#a-direct-ray-transport-estimate). On compact transverse intervals its control is uniform; the remaining regular intervals can be exhausted in input weight.

## A finite program for stepwise exposures

Let cells $I_i$ have weights $p_i=\mu(I_i)>0$, and use the normalized cell vectors $b_i=\mathbf1_{I_i}/\sqrt{p_i}$. Give cell $i$ angle cap $A_i$. For each mark $s=0,1$, let $C_s$ be the unnormalized Choi block on the supported basis consisting of vacuum with its reference level and the $b_i$ with the occupied reference level. It is the Gram matrix of the corresponding meter vectors, with the occupied vectors weighted by $\sqrt{p_i}$ and with the convention that its entries are bath density matrix entries. The feasible blocks satisfy
$$
\begin{aligned}
&C_s\succeq0,\qquad (C_0+C_1)_{00}=1,\\
&(C_0+C_1)_{ii}=p_i,\qquad
 \operatorname{Re}(C_0+C_1)_{0i}\ge \sqrt{p_i}\cos A_i.
\end{aligned}
$$
Conversely factoring the positive blocks and placing their vectors in separate mark sectors gives a vacuum vector and one unit vector per cell satisfying the angle cap. One may take real symmetric blocks by averaging with their complex conjugates, since the target and constraints are real and the norm is convex.

Write $e_0=(1,0,\ldots,0)$ and $\bar u=(0,\sqrt{p_1},\ldots,\sqrt{p_n})$. Let $F_0=e_0e_0^*$ and $F_1=\bar u\bar u^*$ be the ideal blocks. The full half-diamond optimum is the minimum of $t/2$ subject to the block constraints above and
$$
Y_s\succeq \pm(C_s-F_s),\qquad
\sum_s(Y_s)_{00}\le t,\qquad
\sum_s\sum_{i\ge1}(Y_s)_{ii}\le t.
$$
This is the Hermiticity-preserving [diamond norm dual](https://arxiv.org/abs/1207.5726). Each Choi block can be restricted to its displayed support. Tracing out the bath leaves a diagonal matrix on the vacuum and occupied reference levels because the corresponding bath sectors are orthogonal. The two diagonal bounds are exactly its operator-norm constraint.

## The finite program brackets the continuum

For a finite partition choose $A_i^-$ and $A_i^+$ to be the essential infimum and supremum on cell $i$. The program with $A_i^-$ is an upper bound: a constant meter field on each cell fits the smaller cap.

For the lower bound, start with a general admissible meter field and compress the occupied output onto cell constants by a bath-only channel. Keep the block on vacuum and all cell constants. For each cell, trace out its orthogonal complement inside that cell and send that population to $b_i$. This channel fixes the ideal output and is trace preserving, so it can only reduce the error. The compressed Choi block has vacuum and occupied coherence terms from the cell-mean meter fields, and gains on its occupied diagonal the within-cell variance in the corresponding mark. Realize that variance with extra orthogonal meter directions for each cell and mark. The resulting constant marker vectors have unit total norm in each cell and keep the same overlap with the vacuum vector as the original cell mean. They satisfy the larger angle bound $A_i^+$, so that program is a lower bound.

Starting from any feasible field for the larger cell caps, shorten each real-sphere marker rotation to the smaller cap. The meter vector moves in norm by at most $A_i^+-A_i^-$. The vacuum is unchanged. The half-diamond distance between the two marked channels is bounded by the difference of their dilations, at most
$$
\left(\sum_i p_i(A_i^+-A_i^-)^2\right)^{1/2}.
$$
This is an explicit bound on the program gap. Velocity partitions suffice for continuous profiles. In the ray model, partitions refined by exposure levels also give convergence for bounded measurable profiles. The output of the physical ray comparison can be handled with the same cell map in position-ray coordinates and weights from the free packet. Those weights converge to $\mu(I_i)$ for interval cells. On compact transverse regions the contact caps converge uniformly; any small discarded input weight is handled by the norm continuity of the code embedding.

## Deadline allocation and random paths

For a deadline $\Gamma$, choose the final ray $z$ and allocate extra contact density $e(v)\ge0$ on its visited occupied band, with integral at most $\log\Gamma-\log[b/(b-z)]$. Use the cap $\min(\pi,g[1/(b-v)+e(v)])$ on visited rays and zero elsewhere. Minimizing the program over these allocations and $z$ gives the full quantum frontier for one prescribed trajectory. The [contact-density argument](selector-neutral-label-frontier.md#reduce-the-path-to-contact-time-and-a-final-ray) converts return passes into the same density budget, and a monotone sweep can implement the resulting field. The outer time allocation is a separate optimization from the convex matrix problem at a fixed exposure.

The [certified sweep allocation](selector-certified-sweep-allocation.md) gives a finite joint optimization over stopping points, exposure schedules and path mixtures, with an explicit error bound relative to the continuum.

A finite menu of predetermined randomized trajectories also has a single inner program. Give path $k$ its own two Choi blocks and a weight $w_k\ge0$ with $\sum_k w_k=1$. Scale the diagonal and overlap constraints of that path by $w_k$ and use its own exposure caps. In the error inequalities use the sum of the path blocks for each mark. This optimizes both the marker fields and the mixture weights. Unlike the linear label risk, full marked error may benefit from the mixture.

Independent numerical checks evaluated the dual error and the direct reference-weight trace norms. On two cells of equal weight, with available angles $(\pi,0)$ and $(0,\pi)$ for the two path choices, the single-path optimum is about $0.597392$ and the best mixture is about $0.525426$. It uses equal path weights. The values agree with the [symmetric adaptive example](selector-adaptive-instrument-optimum.md#saturation-with-two-mirror-sweeps), which provides a separate lower bound there. For the smooth exposure $0.17+1.2v$ on a uniform normalized velocity coordinate $v\in[0,1]$, the bracket tightened from roughly $[0.38728,0.50466]$ on four cells to $[0.43451,0.46375]$ on sixteen cells.
