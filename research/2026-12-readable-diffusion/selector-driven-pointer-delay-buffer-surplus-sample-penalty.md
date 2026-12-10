# The waiting penalty per surplus homodyne sample

The [nonuniform sample-budget result](selector-driven-pointer-delay-buffer-nonuniform-sample-budget.md) identifies an iterated-logarithm number of intervals needed to maintain a finite inverse-error waiting rate. Attaining the full-waveform constant needs a growing surplus of shorter intervals near the terminal boundary. The remaining relative penalty falls as the inverse square of the surplus. A grid uniform in a transformed distance from the boundary attains the sharp coefficient.

## Result

Use the same diagonal qubit and one-bin reporting delay. The immediate and delayed genuine flip counts per bin have independent Poisson means $\nu$ and $\alpha>0$. The observed count in bin $i$ is $K_i=J_i+H_{i-1}$. The task is to decide the parity of $H_i$ at the preparation boundary using only observations available through that bin. In bin time units, the homodyne record is $dR_t=\sqrt U\,S_t\,dt+dW_t$, where $U=b^2\delta$ is fixed and positive. The detector saves rectangular averages on a deterministic nonuniform partition of each bin. The intervals may be chosen for each error target before the experiment. [Ng and Tsang, continuous Gaussian readout](https://arxiv.org/abs/1405.7262).

Let $W_N(\varepsilon)$ be the infimum mean wait over such partitions and causal decoders with error at most $\varepsilon$ and at most $\log^*(1/\varepsilon)+N$ rectangular averages per bin. Define
$$
 A_N^-=\liminf_{\varepsilon\downarrow0}\frac{2U}{\alpha}\varepsilon\log W_N(\varepsilon),
 \qquad
 A_N^+=\limsup_{\varepsilon\downarrow0}\frac{2U}{\alpha}\varepsilon\log W_N(\varepsilon).
$$
Both limits in surplus budget satisfy
$$
 \lim_{N\to\infty}N^2(A_N^--1)
 =\lim_{N\to\infty}N^2(A_N^+-1)
 =\frac94 .
 \tag{1}
$$
Thus at large surplus $N$ the waiting coefficient is the full-waveform value $\alpha/(2U)$ times $1+9/(4N^2)+o(N^{-2})$, with the small-error limit taken at fixed $N$ first. Equation (1) gives the matching first correction even if the optimum at an individual fixed budget has no small-error limit.

The near-boundary intervals can be placed uniformly in $(1+qz)^{-1/3}$ with $q\to1$, where $z$ is backward scaled time $\alpha s/\varepsilon$ measured from the final boundary. In physical time the intervals lengthen away from the boundary. Variable-knot approximation is classical; the constant here concerns the optimal stopping and detection cost after the much coarser interval budget needed farther from the boundary is accounted for. [Tourigny and Baines, discontinuous piecewise polynomial approximation on variable meshes](https://doi.org/10.1090/S0025-5718-97-00823-5).

## Information bound for the short cells

Use the terminal scaled window $[0,Z]$, $Z=\log(1/\varepsilon)$, and the nondecreasing piecewise-linear profile $F$ from the [sample-budget likelihood bound](selector-driven-pointer-delay-buffer-nonuniform-sample-budget.md#information-near-the-final-boundary). Its cell slope is $(U\varepsilon/\alpha)(|y_j|+1)$ in terms of the observed normalized average $y_j$. For its energy and likelihood mass write
$$
 D=\int_0^Z (F')^2\,dz,\qquad J=\int_0^Z e^{-2F}\,dz.
$$
The oracle posterior error is at least $\varepsilon J(1-o(1))$ uniformly when $D$ is bounded. At fixed $N$ the Gaussian energy tail and the stopping inequality imply that, on a small-error sequence nearly attaining $A_N^-$, there is an observed profile with $D\le A_N^-+o(1)$ and $J\le1+o(1)$. The slacks can be made arbitrarily small by taking sufficiently small $\varepsilon$ on that sequence. In particular, in studying $N\to\infty$ we may choose $\varepsilon$ separately for each $N$ so that the slacks are $o(N^{-2})$ and $Z$ is large enough for $e^{-F(Z)}\le\sqrt{J/Z}=o(N^{-2})$. The Gaussian dimension bound applies since the budget is $\log^*(1/\varepsilon)+N$ at each fixed $N$.

On any fixed $[0,R]$, the number of cells intersecting the interval is at most $N+C_R$ for such profiles with bounded energy and mass. To see this, $F(R)\le\sqrt{DR}$ is bounded. The [interval-growth bound](selector-driven-pointer-delay-buffer-nonuniform-sample-budget.md#counting-the-intervals) applied from $R$ to $Z$ requires at least $\log^*(1/\varepsilon)-O_R(1)$ cells there. The interval split at $R$ can count one cell twice. Subtracting the required far portion leaves at most $N+C_R$ cells in the compact portion.

The upper construction below gives $A_N^+\le1+O(N^{-2})$. For the profiles approaching $A_N^-$ the identity
$$
 \int_0^Z(F'-e^{-F})^2\,dz
       =D+J-2+2e^{-F(Z)}
$$
therefore forces convergence to $F_*(z)=\log(1+z)$ uniformly on every compact interval, and of the slopes to $(1+z)^{-1}$ in local $L^2$. This follows by integrating $F'-e^{-F}$ and using Grönwall's inequality. The longest cell portion in $[0,R]$ tends to zero because a line on an interval of fixed positive length cannot converge uniformly to the strictly concave $F_*$.

On a cell portion of width $l_j$, slope $s_j$, and left value $v_j$, the squared error of the constant slope in approximating $e^{-F}$ is at least the integrated variance of $e^{-F}$ on that cell. This variance is
$$
 \frac{l_j^3 s_j^2 e^{-2v_j}}{12}(1+o(1)).
$$
The approximation is uniform on the compact interval because the increments tend to zero. With at most $N+C_R$ cells, Hölder's inequality gives
$$
 \sum_j l_j^3s_j^2e^{-2v_j}
 \ \ge\
 \frac{\big(\sum_j l_j s_j^{2/3}e^{-2v_j/3}\big)^3}
      {(N+C_R)^2}.
$$
The numerator tends to $\big(\int_0^R (1+z)^{-4/3}\,dz\big)^3$ by the compact convergence and the local $L^2$ slope convergence. Since the energy defect is at most $A_N^--1+o(N^{-2})$, this gives the lower bound in (1) on increasing $R$ to infinity: the integral tends to three, and $3^3/12=9/4$.

## A matching placement

Use $n$ prefix cells with $n=N-O(1)$ and let $q>1$. Set
$$
 u_j=1-\frac jn(1-n^{-5/6}),\qquad
 z_j=\frac{u_j^{-3}-1}{q},\qquad j=0,\ldots,n .
$$
Interpolate $\log(1+qz)$ at these points. This is a mesh of equal increments in $(1+qz)^{-1/3}$. It reaches $F_n=(5/2)\log n$. Its cell widths relative to $1+qz$ tend uniformly to zero, since the increment in $u$ is $O(n^{-1})$ while the smallest $u$ is $n^{-5/6}$. Consequently the cell variance and interpolation-error expansions hold uniformly even though the prefix grows in scaled time.

For the exact log on this prefix, the energy is $q(1-n^{-5/2})$ and its likelihood mass is $q^{-1}(1-n^{-5/2})$. In a short cell with width $l$ the piecewise-linear interpolation loses energy $l^3(F_*'')^2/12$ to leading order, where here $F_*(z)=\log(1+qz)$. It increases the mass by $l^3|F_*''|e^{-2F_*}/6$. The first identity is the variance of the derivative around its cell mean; the second integrates the quadratic interpolation error of a concave function in the exponent. On this mesh, an increment of size $\Delta u$ has width asymptotic to $3u^{-4}\Delta u/q$, while $|F_*''|=q^2u^6$. Thus the two terms are asymptotic to $27q(\Delta u)^3/12$ and $27(\Delta u)^3/(6q)$ per cell. Summing gives
$$
 D_{\rm prefix}=q-\frac{9q}{4n^2}+o(n^{-2}),\qquad
 J_{\rm prefix}=\frac1q+\frac{9}{2q n^2}+o(n^{-2}).
 \tag{2}
$$

Keep the continuation inexpensive by first taking one cell of slope $e^{-F_n}$ and increment $\log n$. Its energy is $(\log n)n^{-5/2}$ and its mass is at most $n^{-5/2}/2$. The primitive now has value $(7/2)\log n$. At each subsequent value $v$ use slope $e^{-v}$ and increment $e^{v/4}$. The first of these cells costs $e^{-3v/4}=n^{-21/8}$ in energy and at most $e^{-v}/2$ in mass; the remaining costs form rapidly decreasing sums. The continuation therefore has $o(n^{-2})$ cost in both quantities. As in the previous sample-budget construction, the recurrence reaches a terminal value $(1/2+\zeta)\log(1/\varepsilon)$ in at most $\log^*(1/\varepsilon)+C$ cells for fixed $0<\zeta<1/2$, with $C$ uniform in large $n$. Truncate the final cell as needed and add one interval for the rest of the bin. This permits $n=N-O(1)$ within the required sample budget.

Take $q=1+(9/2+\eta)/n^2$ at any fixed $\eta>0$. Equation (2) and the tail bounds give $J<1$ with slack of order $n^{-2}$ and $D\le1+(9/4+\eta)/n^2+o(n^{-2})$. At fixed $n$, the weighted trigger in the [nonuniform-grid construction](selector-driven-pointer-delay-buffer-nonuniform-sample-budget.md#a-partition-attaining-the-bounds) consequently meets the target error for sufficiently small $\varepsilon$. Its normalized logarithmic waiting coefficient is at most $D$. This follows from the Gaussian tail with weight variance $\alpha D/\varepsilon$ and the wrong-sign acceptance bound $e^{-2F_{\rm end}}+\varepsilon J$. The sign reference can be estimated to error $O(\varepsilon^2)$ from ordinary bin averages assembled by summing the rectangular samples. Sending $\eta$ to zero proves the upper bound in (1). [NIST DLMF, Gaussian tail asymptotic](https://dlmf.nist.gov/7.12.E1).

## Independent checks

The prefix integrals were also computed directly by summing the exact linear-cell formulas. The columns for prefix energy loss and likelihood-mass gain subtract the exact log profile on the same truncated interval, with $q=1$, then multiply by $n^2$. Their predicted limits are $2.25$ and $4.50$. The last column includes the continuation, takes $q$ large enough to make $J\le1-n^{-3}$, and multiplies the excess energy by $n^2$.

| Prefix cells $n$ | Scaled prefix energy loss | Scaled prefix mass gain | Scaled feasible excess energy |
| ---: | ---: | ---: | ---: |
| $64$ | $2.04266$ | $4.11253$ | $2.49107$ |
| $256$ | $2.18356$ | $4.37312$ | $2.47752$ |
| $1024$ | $2.22900$ | $4.45924$ | $2.41409$ |
| $8192$ | $2.24629$ | $4.49269$ | $2.33309$ |
| $32768$ | $2.24883$ | $4.49769$ | $2.29955$ |

A separate compact-interval calculation summed the exact cell variances of $(1+z)^{-1}$ on the equal-$u$ knots. For 512 cells and $R=10,100,1000$, the scaled variances were $0.37507030$, $1.08952817$ and $1.64042199$. The compact lower-bound constants $\big(\int_0^R(1+z)^{-4/3}dz\big)^3/12$ are $0.37507049$, $1.08953055$ and $1.64043214$, respectively.
