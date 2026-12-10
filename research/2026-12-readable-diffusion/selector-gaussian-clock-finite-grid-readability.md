# A finite kick grid costs less to read than a filled interval

Consider equiprobable labels with kicks $j+aT$, $j=0,1$, and let $r=\pi/2$. In both examples the offsets $T$ have convex hull $[-1,1]$, second moment $1/3$ and fourth moment $1/5$. The first law is uniform. The second has the five-point law
$$
 \begin{array}{c|ccccc}
 T&-1&-1/2&0&1/2&1\\ \hline
 \Pr(T)&7/90&16/45&2/15&16/45&7/90 .
 \end{array}
$$
The [filled interval](selector-gaussian-clock-exact-readout-variance-slope.md) needs exact-readout variance $3r^2+46.5094150\ldots\,a+o(a)$. For the five-point grid I construct an exact reader with ten generator levels and variance
$$
 3r^2+38.1953422\ldots\,a+O(a^2).
 \tag{1}
$$
At the same critical variance $3r^2$, a ten-level grid reader has an asymptotic quartic error coefficient at most $1.51301759\ldots$, below the [optimal filled-interval coefficient](selector-gaussian-clock-sharp-quartic-law.md) $1.54729422\ldots$. Thus an interval's hull and low moments cannot substitute for the interval-support hypothesis in the [nonuniform law](selector-gaussian-clock-nonuniform-interval-law.md). This concerns the shift-only clock in [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11).

## A three-atom tail on the difference grid

The cross-label differences are exactly $1+ax$ with $x\in\{0,\pm1/2,\pm1,\pm3/2,\pm2\}$. Let $x_k=k/2$ for $k=1,\ldots,4$. In the scaled generator variable $y=ap$, take three positive tail weights
$$
 (y_1,y_2,y_3)=(\pi/3,5\pi/3,-\pi),\qquad
 (w_1,w_2,w_3)=(7/2+2\sqrt3,\ 7/2-2\sqrt3,\ 1/8).
$$
Direct substitution into the sine functions gives
$$
 \sum_i w_i\sin(y_i x_k)=7x_k-x_k^3,\qquad
 V=\sum_i w_i y_i^2=\frac{\pi^2}{72}(737-384\sqrt3)=9.8548671480\ldots .
 \tag{2}
$$
The polynomial equality holds at the required differences and their negatives. The filled interval requires this equality at every $x\in[-2,2]$ up to the free linear coefficient, which would force $V\ge12$ by differentiating twice and evaluating the variance transform at $x=2$. The grid uses a smaller tail variance because there are only four positive interpolation points.

## Exact readout with ten levels

Choose $p_i$ on the phase lattice $r+2\pi\mathbb Z$ nearest to $y_i/a$ and write $y_{i,a}=ap_i$. Then $|y_{i,a}-y_i|\le\pi a$. Put tail weights $\gamma a^3 u_i$ in this phase class with $\gamma=r^3$. Add weights $b,c$ at $-3r,r$, respectively. The physical generator law puts half of each weight on the phase class and half on its reflection. All its momenta therefore have $e^{ip}=\pm i$ and its mean is zero. Write
$$
 \epsilon=\gamma a^3\sum_i u_i,\qquad
 b=\frac{1-\epsilon+\gamma a^2\ell/r}{4},\qquad c=1-\epsilon-b .
$$
This leaves $u_1,u_2,u_3,\ell$ free. At the center difference $1+ax$ the characteristic function is the negative of the one-class sine transform at $ax$. In particular its value at $x=0$ is zero. With $f_a(x)=\sin^3(ra x)$, the four remaining positive-difference conditions are exactly the linear system
$$
 \sum_i u_i\big[\sin(y_{i,a}x_k)-f_a(x_k)\big]
 -\ell\,\frac{\sin(ra x_k)+\sin(3ra x_k)}{4ra}
 =-\frac{f_a(x_k)}{\gamma a^3},\qquad k=1,\ldots,4 .
 \tag{3}
$$
The limiting matrix has columns $\sin(y_i x_k)$ and $-x_k$. It is invertible. To see it, subtract $k$ times the first row from each of the last three rows, eliminating the last column in those rows. In the three retained columns the difference of the fourth and second reduced rows is $(-1,-1,2)$, while twice the third reduced row is $(-1,-1,8)$. Their difference isolates the third column. The first two entries of the second reduced row differ by $\sqrt3$, so the three reduced rows are independent. The limiting solution is $(w_1,w_2,w_3,7)$ by (2). Equation (3) is a bounded $O(a)$ perturbation of this system, so it has positive tail weights and positive core weights for all sufficiently small $a$.

The one-class sine transform now vanishes at every required $x$, by oddness for the negative ones. The translated states from opposite labels are pairwise orthogonal, so projecting onto their spans reads the grid exactly. Its variance is
$$
 9r^2 b+r^2 c+\gamma a\sum_i u_i y_{i,a}^2
 =3r^2+r^3Va+O(a^2).
$$
There are at most four central and six tail levels. Their maximum generator magnitude grows like $1/a$, while the tail population is of order $a^3$. The construction bounds the optimal grid variance from above. [Helstrom, exact discrimination of orthogonal states](https://ntrs.nasa.gov/citations/19710027625).

The grid still needs a linear increase in variance for exact readout. Restrict to the two rightmost kicks of label $0$ and two leftmost kicks of label $1$. Give the two points within each of these subsets equal weight. Their center separation is $1-3a/2$, and their half-width is $a/4$. Exact readout of the grid implies exact readout of this subexperiment. The [filtered pointwise witness](selector-gaussian-clock-kick-interval-error-rates.md#a-lower-bound-for-arbitrary-receivers) applies to the two-point offsets as well: replace the uniform average defining the filters by the symmetric two-point average, keeping the magnitude bounds and the $O(a^2)$ compact comparison with the unfiltered witness. All three cross overlaps vanish for an exact reader. In units reciprocal to the new center separation this forces variance at least $3r^2-O(a^2)$. In the original units the grid therefore needs at least $3r^2+9r^2a-O(a^2)$. The [sharp five-point variance slope](selector-gaussian-clock-sharp-five-point-variance.md) closes the first-order coefficient at $37.5943229351\ldots$.

## Error at the original critical variance

Keep the rounded tail with fixed weights $\gamma a^3 w_i$ from (2), and use the [detuned four-level core](selector-gaussian-clock-sharp-quartic-law.md#tuning-the-central-generator-values) at variance $3r^2$, replacing the tail variance parameter $12$ by $V$. The tail sine kernel on the grid is a cubic to $O(a^4)$ after rounding. On the ideal unrounded tail it is exactly a cubic on all pairs of label points, so it vanishes between the two spaces of label functions orthogonal to $1,t$. The two constant modes, the two first modes and the residual tail measurement in the earlier construction therefore give the same error estimate. The moment factors are identical because the second and fourth moments agree with the uniform law. Optimizing the central detuning for variance cost $V\gamma a$ gives
$$
 \limsup_{a\downarrow0} e_*(a,\sqrt3r)/a^4
 \le \min_{\gamma\ge0}\left\{
 \frac{V^2\gamma^2}{3\pi^2+36}+
 \frac{4(r^3-\gamma)^2}{15r^2}\right\}
 =1.5130175888\ldots .
$$
Only the upper coefficient is asserted here. The same nearest-pair restriction gives a positive lower bound on the ratio $e_*/a^4$. At the original critical variance its normalized variance deficit is of order $a$ and the filtered witness yields an error of order at least $a^4$. The original risk is at least a fixed positive multiple of the restricted risk since every retained label point has a fixed positive probability.

## Regular grids and independent checks

For any regular offset grid on $[-1,1]$ with $m+1$ points, its differences are $x_k=2k/m$, $|k|\le m$. Fold the [interval's cubic tail](selector-gaussian-clock-unrestricted-quartic-bracket.md#the-least-expensive-cubic-tail) in the $y$ variable modulo $m\pi$, retaining representatives in $[-m\pi/2,m\pi/2]$. This leaves all sine values on the grid unchanged and lowers the second moment strictly below $12$. The $m$ folded locations have distinct absolute magnitudes $(2k+1)\pi/4$, $k=0,\ldots,m-1$, and positive weights. The sine interpolation matrix at $x_k$, $k=1,\ldots,m$, is invertible because $\sin(k\theta)/\sin\theta$ is a polynomial of degree $k-1$ in $\cos\theta$, and the $m$ cosines at the folded nodes are distinct. Fix the limiting linear coefficient $12$ and round the folded nodes onto the generator phase lattice. The same perturbed linear system gives exact readout with at most $2m+4$ levels for sufficiently small $a$ at each fixed $m$. For this construction the deficit of its scaled tail variance below $12$ is of order $1/m$. The upper estimate is the unfolded variance of the atoms beyond the folding radius, a sum of order $1/m$ from the inverse-square variance weights. Atoms at least twice the folding radius lose at least three quarters of their original variance, giving the matching order for the deficit.

A regular grid can match any prescribed finite list of the uniform interval's moments while keeping all its weights positive. Start with equal node weights and fix a maximum even degree $2K$. Multiply the weights by a polynomial $1+\sum_{j=0}^K c_j t^{2j}$, choosing the coefficients to fix moments of degree $0,2,\ldots,2K$. The coefficient matrix is the grid Gram matrix of $1,t^2,\ldots,t^{2K}$, which approaches the positive definite uniform Gram matrix as $m$ increases. The moment discrepancies tend to zero, so $c_j\to0$ and the multipliers are eventually positive at every node. Odd moments already vanish by symmetry. Thus any fixed number of matched moments still permits a finite-level exact reader at a strictly smaller first-order variance cost.

At aligned widths $a=2/(3M)$ with $M=1\bmod4$, the three nodes in (2) already lie on the phase lattice in $p$. An independent high-precision solve of (3) at $M=17,33,65,129$ found positive weights and all four sine residuals below $10^{-46}$. The variance slopes approached $38.1953422\ldots$ from above. For the critical-variance construction the full ten-level Helstrom calculation gave $e/a^4$ approximately $1.5340,1.5222,1.5172,1.5150$ for $M=33,65,129,257$, respectively, approaching the analytic bound.
