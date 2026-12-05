# Optimal selector readout from a fixed number of preparation sites

At the maximum lattice group speed, a preparation on $N$ consecutive sites gives a sharp tradeoff between support width and full quantum readout error. For odd $N$ the rate has a logarithmic factor. The next site removes that factor at the same power of the deadline. The lower bound holds even when the preparation coefficients are chosen separately for each deadline.

Use the [site-lattice speed and action model](selector-sharp-band-speed-rate.md) with a fixed starting interval of $N$ sites, the cap $b=V$, and one coherently carried excitation slot for the constructive upper bound. The lower bound permits classical feedback. The occupied codeword is the known freely evolved packet. Let $E_N(T_0,\Gamma)$ be the best full marked-instrument half-diamond error over seeds in the interval and allowed detector policies, with packet age $T_0$ and $\Gamma=1+\gamma$ for an observation lasting $\gamma$ packet ages.

For fixed $N$ and large $\Gamma$, the $\liminf$ and $\limsup$ as $T_0\to\infty$ are bounded below and above, respectively, by positive constants times the following rates.
$$
\begin{array}{c|c|c}
N & \text{rate} & \text{one optimal momentum polynomial, up to normalization}\\
\hline
2m+1 & \Gamma^{-(2m+1)/4}\log\Gamma & (z^2+1)^m\\
2m+2 & \Gamma^{-(2m+1)/4} & (z-i)(z^2+1)^m .
\end{array}
$$
Here $z=e^{ik}$, with the common monomial from the position of the starting interval omitted. The constants may depend on $N$. The age limit precedes the large-deadline limit.

## What a finite preparation can suppress

Write the normalized momentum amplitude as $P(z)=\sum_{j=0}^{N-1}p_j z^j$, with $\sum|p_j|^2=1$. The velocity density is the [pushforward of this momentum density](https://arxiv.org/abs/quant-ph/0409042). For nearest-neighbor hopping the velocity band edges occur at $z=i,-i$. A root of order $m$ at either point gives a velocity-edge mass power $m+1/2$, as in the [edge-power rate](selector-velocity-edge-exponents.md). The two displayed polynomials have edge orders $(m,m)$ and $(m+1,m)$ respectively. The previous upper bounds therefore apply with these fixed seeds.

A local polynomial estimate makes the lower bound uniform over seeds. Expand $P(z)=\sum_j A_j(z_0)(z-z_0)^j$ at either $z_0=i$ or $-i$. For a fixed interval $J$ of positive length in the rescaled momentum coordinate $t$ and sufficiently small $r>0$,
$$
\int_{rJ}|P(z_0 e^{i\theta})|^2\,d\theta
 \ \ge\ c_{N,J}\,r\sum_{j=0}^{N-1}r^{2j}|A_j(z_0)|^2.
$$
After the change $\theta=rt$, the Gram matrix of the rescaled powers $[(e^{irt}-1)/r]^j$ tends to the Gram matrix of $(it)^j$ on $J$. The latter is strictly positive because polynomials of different degrees are linearly independent there. The factors $z_0^j$ have unit modulus and do not affect the estimate.

At each edge the normalized velocity deficit is $d=1-\cos\theta$. With $r=\Gamma^{-1/2}$ and $J=[0,1]$, the arc lies inside the common missed tail $d<1/\Gamma$. With $r=\sqrt h$ and $J=[1.5,1.9]$, it lies inside the band $d\in[h,2h]$ for small $h$. Thus the same estimate controls the common exterior and the dyadic bands used in the feedback lower bound.

## The even-width lower bound

If $N=2m+2$, some coefficient $A_j(\pm i)$ with $j\le m$ has magnitude bounded below uniformly over normalized $P$. The map from $P$ to those coefficients is injective. If they all vanish, the degree is at least $2m+2$ unless $P=0$. Compactness of the unit sphere gives the uniform bound.

The common exterior has weight at least of order $\Gamma^{-(m+1/2)}$ by the local estimate with $r=\Gamma^{-1/2}$. Its [untouched-mode bound](selector-uneven-adaptive-coverage.md#a-tail-protected-on-all-paths) makes the half-diamond error at least of order the square root of that weight. This proves the even-width rate against arbitrary feedback and deadline-dependent seeds.

## The odd-width logarithm survives deadline-dependent preparation

Let $N=2m+1$, $\kappa=m+1/2$, and let $\Delta$ denote the large-age lower limit of the detector error for the chosen seed at a fixed $\Gamma$. In a lower-bound proof one can assume $\Delta\le\Gamma^{-\kappa/2}\log\Gamma$, since larger errors already satisfy the claimed order. The common-tail bound then forces the exterior weight to be $O(\Gamma^{-\kappa}(\log\Gamma)^2)$. Indeed the static error is bounded below by a positive constant times the square root of the protected weight. This follows from its small-tail law and positivity at any fixed nonzero weight.

The local arc estimate now forces
$$
|A_j(\pm i)|=O\!\left(\Gamma^{-(m-j)/2}\log\Gamma\right),\qquad j<m .
$$
These coefficients tend to zero. Their common kernel among polynomials of degree at most $2m$ is the one-dimensional span of $(z^2+1)^m$. Thus every sequence of normalized seeds with the assumed error bound approaches that span, and both coefficients $A_m(i),A_m(-i)$ are bounded away from zero. For $m=0$ this follows directly from normalization.

Use the [paired-band lower bound without packet reflection symmetry](selector-velocity-edge-exponents.md#lower-bounds-for-the-full-quantum-output). Its positive and negative bands can be assigned at each scale by the vacuum hit probabilities. The local estimate gives a lower mass of order $h^\kappa$ for either sign on the band $[h,2h]$, uniformly for all relevant scales. Each pair with deficits $h_jk_j=1/(16\Gamma)$ contributes at least order $\Gamma^{-\kappa/2}$ to the erroneous zero-mark occupied weight. The coherence step applies because the smallest square-root band mass has order at least $\Gamma^{-3\kappa/8}$, larger than the assumed error bound. There are order $\log\Gamma$ disjoint pairs. This proves that retuning the coefficients cannot remove the odd-width logarithm.

The same argument constrains near-optimal seeds for even width. If their error is $O(\Gamma^{-\kappa/2})$, the common tail forces all $A_j(\pm i)$ with $j<m$ to tend to zero. Any limit of normalized seed coefficients has the form $(z^2+1)^m(a+bz)$. If both $m$th edge coefficients of that limit were nonzero, the paired-band argument would force the extra logarithm along the convergent subsequence. Thus every limit has an extra root at one edge. Up to phase and normalization, the only limiting shapes are $(z^2+1)^m(z-i)$ and $(z^2+1)^m(z+i)$.

## The joint age and preparation optimum

The lower bounds apply to the joint optimum $E_N$ even if the seed is changed at each packet age. For each fixed $\Gamma$ the unit sphere of preparation coefficients is compact. The optimized error as a function of the seed is Lipschitz in its coefficient norm, with a constant independent of age. In fact the two code isometries differ by at most the norm of the seed difference, since free evolution is unitary. The diamond distances between their embedding channels and between their ideal marked channels are each at most twice that norm. A fixed physical policy therefore has half-diamond error that changes by at most twice the seed difference. Taking the infimum over policies preserves this bound. Along a large-age subsequence of nearly optimal seeds, replace them by their limiting seed at vanishing cost and apply the fixed-seed lower bound. The uniform constants in the polynomial estimates then give the stated large-deadline rates.

Standalone checks verified the edge multiplicities and the finite coefficient map for widths one through nine. Rescaled Gram matrices were also checked on both momentum intervals at four radii for each width.
