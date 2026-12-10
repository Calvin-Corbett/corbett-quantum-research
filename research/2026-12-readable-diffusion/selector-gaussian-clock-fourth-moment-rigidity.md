# The optimal fourth-moment clock has a unique limiting spectral tail

The [sharp fourth-moment budget](selector-gaussian-clock-sharp-fourth-moment.md) is attained asymptotically by a nonuniform scaled spectrum. That spectrum is forced by optimality. At every positive excess for exact continuum readout, or at every positive finite scaled fourth-moment budget for critical-variance readout, the limiting high-momentum positions, phases, and weights are unique. This includes probes whose original generator laws are asymmetric.

Use the two equally likely uniform kick intervals with centers $0,1$ and half-width $a$. Write $r=\pi/2$, $D=3\pi^2+36$, $C=4/(15r^2)$ and $A_4=\pi^4/60$. The resource here is the limiting scaled fourth absolute moment $W=\lim a\int|p|^4\,d\mu_a$ of the centered generator. The statements concern the shift-only model in [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11).

## The unique tail strength at each budget

The exact-reader problem with variance slope $12r^3+\Delta$ has $\gamma=r^3$, tail defect $d=\Delta$ and $W=36r^6/\Delta$. For critical variance $3r^2$, fixing $W>0$ gives the minimum quartic coefficient
$$
 F(W)=\min_{\gamma\ge0}\left[
 \frac{(12\gamma+36\gamma^2/W)^2}{D}
 +C(r^3-\gamma)^2\right].
 \tag{1}
$$
This is the fixed-budget form of the previous resource curve. At given $\gamma$ the least permitted positive defect is $d=36\gamma^2/W$, and that defect minimizes the first term of the error. The right side of (1) is strictly convex in $\gamma\ge0$. Its derivative is negative at zero and positive at $r^3$, so its unique minimizer $\gamma_W$ is in $(0,r^3)$ and solves
$$
 (12\gamma_W+36\gamma_W^2/W)(12+72\gamma_W/W)/D
 = C(r^3-\gamma_W).
$$
Since $\gamma_W>0$, $F(W)$ decreases strictly with $W$, from $A_4$ to the unrestricted coefficient $F_*$. Thus an error excess strictly between $0$ and $A_4-F_*$ determines a unique budget as well as a unique pair $(\gamma_W,d)$.

For an exact-reader sequence attaining the fourth-moment budget, the [endpoint inequality](selector-gaussian-clock-sharp-fourth-moment.md#the-lower-bound-and-its-equality-condition) has to be an equality. Indeed with $m=6\gamma$ and $A$ the intercept of the affine signed tail transform, it bounds the limiting tail fourth moment below by $m^2/(d-|A|)$. The variance witness gives $d-(2/\pi)A\le\Delta$, and the available fourth moment is at most $m^2/\Delta$. Since $2/\pi<1$, equality forces $A=0$ and $d=\Delta$ and exhausts the fourth-moment budget.

The same reasoning at a fixed critical budget $W>0$ gives equality throughout. Otherwise the first-mode cost would be strictly larger than the right side of (1) for that $\gamma$, or the tail strength would differ from the unique minimizer. In this case $A=0$, $d=36\gamma_W^2/W$, and the limiting scaled tail fourth moment equals $W$. These arguments can use a symmetric average of the original probe and its reflection. Averaging preserves every absolute generator moment and can use the two original receivers separately. Limits may first be taken along arbitrary subsequences of widths and then across fixed momentum cutoffs. At equality the conclusions below specify the same limit on each subsequence.

## Equality fixes the phases and node set

Let $\Omega$ be the limiting positive energy measure of $(y,\zeta)=(ap,e^{ip})$ with weight $p^2\,d\mu_a/a$ outside the fixed momentum cutoff, after sending the cutoff out. At finite $W$ it is tight in $y$. Its signed measure $\tau(dy)=\int\zeta\,d\Omega(y,\zeta)$ has affine transform $-mx$ on $[-2,2]$ for the symmetric experiment. Write
$$
 Z_+=-\zeta e^{2iy},\qquad Z_-=\zeta e^{-2iy},\qquad c=d/m.
$$
At either endpoint, equality in Cauchy–Schwarz is equality between $\sqrt{1-\operatorname{Re}Z_\pm}$ and $y\operatorname{Im}Z_\pm/\sqrt{1-\operatorname{Re}Z_\pm}$. Their inner products are $-m,+m$, respectively, and the first squared norm is $d$. This forces
$$
 Z_+(y)=\frac{1-icy}{1+icy},\qquad Z_-(y)=\frac{1+icy}{1-icy}
 \tag{2}
$$
almost everywhere in the energy measure. Indeed the equality relation is $y\cot(\arg Z_\pm/2)=\mp m/d$ away from the value $1$. At $Z_\pm=1$ the second squared norm can be saturated only if $y=0$. At $y=0$ equality in the proportionality requires both $Z_+$ and $Z_-$ to be $1$, which is impossible for any $\zeta$. There is therefore no limiting tail energy at zero.

Eliminating $\zeta$ from (2) gives the discrete nodes
$$
 y_n+\arctan(cy_n)=(2n+1)\pi/4,\qquad
 \zeta_n=i(-1)^n,\qquad n\in\mathbb Z .
 \tag{3}
$$
They are simple and paired under conjugate reflection. Although derived from the symmetric law, this support restriction also holds for the original energy measure because the symmetric average is positive and the graph in (3) is reflection invariant.

## Isolating every spectral weight

Define the entire function
$$
 G(y)=(1-c^2y^2)\cos(2y)-2cy\sin(2y)
     =\tfrac12\sum_{\sigma=\pm1}(1+\sigma icy)^2e^{2\sigma i y}.
$$
Its real zeros are exactly the nodes (3), and the derivative is nonzero there since $y+\arctan(cy)$ is strictly increasing. Suppose two signed measures of finite second absolute moment are supported on these nodes and have the same transform on $[-2,2]$. Let $\sigma_0$ be their difference. Its transform and its first derivative vanish at the endpoints as well as on the interior.

For a node $z$, the test $G(y)/(y-z)$ is continuous there with value $G'(z)$ and grows at most linearly. It pairs to zero with $\sigma_0$. To see this, let $P_\pm(y)=(1\pm icy)^2$. In each exponential term of the divided difference, the quotient of $P_\pm(y)-P_\pm(z)$ by $y-z$ is linear and multiplies $e^{\pm2iy}$. Its pairing vanishes by the endpoint transform and first derivative. The remaining quotient is
$$
 \frac{e^{it y}-e^{it z}}{y-z}
 =i\int_0^t e^{is y}e^{i(t-s)z}\,ds,\qquad t=\pm2,
$$
which pairs to zero by the transform on the interval. Because $G(y)/(y-z)$ vanishes at all the other nodes, the resulting identity fixes the individual signed weight at $z$. This is an explicit cardinal interpolation argument for these nodes. It is related to the reproducing-kernel interpolation of meromorphic inner functions. [Clark, one dimensional perturbations of restricted shifts](https://doi.org/10.1007/BF02790036).

This proves uniqueness for the symmetric experiment, whose affine transform is $-mx$. The weights are therefore exactly those of the previously constructed spectrum:
$$
 t_n=\frac{m}{\pi}\,
      \frac{\pi}{2[1+c/(1+c^2y_n^2)]}
      \frac{1}{y_n^2(1+c^2y_n^2)} .
 \tag{4}
$$

To recover the original law, use its complex high-mode constraints. They give an affine $\widehat\tau$ on $[-2,2]$ before reflection averaging. This step remains valid because the high label tests of the [continuum lower bound](selector-gaussian-clock-unrestricted-quartic-bracket.md#the-signed-tail-is-affine-on-the-interval-of-label-differences) only use the wrong-effect norms and do not use an even generator law. Subtract the reflected average. The difference of the two signed measures is imaginary and even: the phase at $y_n$ and its negative are opposite and imaginary, and the population imbalance changes sign under reflection. Its transform is thus a purely imaginary even affine function on $[-2,2]$, which is a constant. Subtract the corresponding imaginary atom at $0$ to make the transform vanish there. The resulting measure has finite second absolute moment and is supported on the nodes plus $0$.

Repeat the cardinal argument using $yG(y)$ in place of $G(y)$. The polynomial divided differences now have degree at most two, and their pairings vanish by the transform and its first two derivatives at the endpoints. These derivatives exist because the measure has finite second absolute moment. The new node $0$ is simple since $G(0)=1$. All weights vanish, including the added atom. Thus the original tail is symmetric at leading order and has exactly (4), even if its finite-width probe is asymmetric.

The limiting tail accounts for the entire optimal scaled fourth moment. Along an attaining sequence there is no missing fourth-moment mass at infinite scaled momentum: the weak limit's second moment in $y$ equals the limiting resource. Its energy populations on compact neighborhoods of the nodes consequently converge to (4). In the unscaled probe the leading population at signed node $y_n$ is $a^3 t_n/y_n^2$.

## The small-budget edge of the critical curve

Equation (1) gives a simple consequence at the four-level end of the resource curve. As $W\downarrow0$, set
$$
 b_0=\left(\frac{Cr^3D}{2592}\right)^{1/3}.
$$
The stationarity equation gives $\gamma_W=b_0W^{2/3}+o(W^{2/3})$. Substituting $\gamma=bW^{2/3}$ into (1) gives the leading departure from $A_4$ as $W^{2/3}(1296b^4/D-2Cr^3b)$, minimized at $b_0$. Therefore
$$
 F(W)=A_4-\frac32Cr^3 b_0 W^{2/3}+o(W^{2/3}).
$$
This expansion takes the width limit before the scaled budget tends to zero.

An independent high-precision calculation gave $F(W)\simeq1.59843768,1.57756075,1.56083065,1.55169804$ at $W=0.2,1,4,16$. The first eight off-diagonal cardinal values for $c=0.17$ were below $6\times10^{-56}$ in absolute value. The interpolation identity and equality argument give uniqueness for the full, infinite spectrum.
