# The third absolute moment required by sharp continuum readout

For the shift-only clock with two uniformly filled kick intervals, a variance budget alone allows a small population at very large generator values. The two sharp continuum limits already proved require that population to have a particular limiting spectrum. As a result, **the centered third absolute generator moment diverges** along any sequence attaining either the [critical quartic error coefficient](selector-gaussian-clock-sharp-quartic-law.md) or the [sharp first-order variance for exact readout](selector-gaussian-clock-exact-readout-variance-slope.md). A uniform bound on any centered moment of order $q$ with $2<q<3$ can still allow both limits.

A strict third-moment budget increases both optimum costs. Approaching either sharp constant to within a small excess requires a third absolute moment growing at least logarithmically in the inverse excess. A smoothed spectral construction attains that order. The [sharp logarithmic cost](selector-gaussian-clock-sharp-third-moment-log.md) later matched the leading coefficient in both directions using the Fourier representation of the first absolute moment. This gives a resource distinction inside the shift-only continuum model of [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11).

## Equality fixes the complete high-momentum spectrum

Use the earlier normalization with interval centers $0,1$, half-width $a$, and $r=\pi/2$. Write $M_q(a)=\int |p|^q\,d\mu_a$ for the absolute moment of the centered generator. Symmetrization preserves $M_q(a)$ and can only improve the receiver, so it suffices to analyze symmetric laws even if the original probe is asymmetric.

Use the [unrestricted quartic tail bound](selector-gaussian-clock-unrestricted-quartic-bracket.md#a-receiver-independent-budget-for-three-overlaps). For each fixed sufficiently large core cutoff, push the tail energy $p^2d\mu_a/a$ onto $(y,\zeta)=(ap,e^{ip})$. The positive measures are uniformly bounded. Along a common subsequence take their weak limits on the compactified line times the phase circle, then take the increasing-cutoff limit, giving a positive measure $\Omega$ of mass $E$. Write $\tau(dy)=\int\zeta\,d\Omega(y,\zeta)$ on the finite line. The transform is real and affine on $[-2,2]$, with $\widehat\tau(x)=A-6\gamma x$. Any changes between fixed cutoffs collapse to $y=0$ and affect only $A$. The tail cost inequality is
$$
 E-\frac2\pi A\ge |A|+12|\gamma|-\frac2\pi A\ge12|\gamma|.
 \tag{1}
$$
The first inequality uses $E\ge\|\tau\|_{\rm TV}$ and the affine values at the endpoints.

At either sharp limit the inequalities in (1) are equalities. For critical error, the minimizing $\gamma=\gamma_*>0$ is unique, and any larger tail cost strictly raises the first-mode part of the optimal coefficient. Its value is
$$
 \gamma_*=\frac{r^3(\pi^2+12)}{46\pi^2+12}=0.1818917334\ldots .
$$
For exact readout the error is zero, so the quadratic-mode cost forces $\gamma=r^3$, and the sharp variance slope leaves only $12r^3$ for the tail cost. Thus in both cases $A=0$, $E=12\gamma$ and
$$
 \widehat\tau(2)=-E,\qquad \widehat\tau(-2)=E .
$$
There is no energy mass at infinite scaled momentum, since equality gives $\|\tau\|_{\rm TV}=E$. Equality in both complex endpoint integrals forces $\zeta e^{2iy}=-1$ and $\zeta e^{-2iy}=1$ on the tail energy measure. Hence $e^{4iy}=-1$ and $\zeta=e^{2iy}$. On the positive half-line the sites are $y_n=(2n+1)\pi/4$, $n\ge0$, with phase $i(-1)^n$. Negative sites are their conjugate reflections.

Let $t_n$ be the total scaled energy on the pair $\pm y_n$. The affine transform now reads
$$
 \sum_{n\ge0}(-1)^n t_n\sin(y_n x)=6\gamma x,\qquad |x|\le2.
$$
These sines are orthogonal with squared norm $2$ on $[-2,2]$. Integrating gives $t_n=6\gamma/y_n^2$ for each $n$. This is the same spectrum as the positive cubic tail, now necessary for saturation. [NIST DLMF §1.8, Fourier series](https://dlmf.nist.gov/1.8).

The tail contribution to $M_3(a)$ is the first absolute moment of its scaled energy measure. For each finite collection of sites it is bounded below in the limit by the corresponding contribution from $\Omega$. Since
$$
 \sum_{n\ge0} y_n t_n
 =6\gamma\sum_{n\ge0}y_n^{-1}=\infty ,
$$
the third absolute moment tends to infinity along every sharp sequence. This conclusion only uses the symmetric radial moment, so it also holds for the original asymmetric law.

## A logarithmic lower bound for a finite third-moment budget

Consider limits with $\gamma$ bounded away from zero and small nonnegative tail defect
$$
 \delta=E-(2/\pi)A-12\gamma .
$$
A bounded $M_3(a)$ makes the tail energy measures tight in $y$, with $W=\int |y|\,d\Omega\le\liminf M_3(a)$ along the subsequence. Put $d=E-12\gamma$. The endpoint estimate gives $|A|\le d$ and $d\le\delta/(1-2/\pi)$. Moreover,
$$
 \int [1-\sin(2y)\operatorname{Im}\zeta]\,d\Omega=d
$$
by subtracting the two affine endpoint values.

Round each $y$ to the nearest signed site $y'$ from the set above and set $\zeta'=i\sin(2y')$. Resolve ties symmetrically. If $S=1-\sin(2y)\operatorname{Im}\zeta$, then $|y-y'|^2\le(\pi^2/8)S$ and $|\zeta-\zeta'|^2\le4S$. The first follows from $1-\cos(2(y-y'))$, and the second from the sign and magnitude of $\sin(2y)$ between adjacent sites. Cauchy–Schwarz therefore bounds the change of the transform on $[-2,2]$ by $(2+\pi/\sqrt2)\sqrt{Ed}$. Let $\widetilde t_n$ be the rounded pair energies. The sine coefficient formula gives
$$
 |\widetilde t_n-6\gamma/y_n^2|
 \le 2(2+\pi/\sqrt2)\sqrt{Ed}
$$
uniformly in $n$. Also the rounded absolute first moment is at most $W+\pi E/4$. Summing the coefficient bound for $n<N$, using $\sum_{n<N}y_n=\pi N^2/4$ and taking $N=\lfloor d^{-1/4}\rfloor$, gives
$$
 W\ \ge\ \frac{3\gamma}{\pi}\log(1/d)-O(1)
 \ \ge\ \frac{3\gamma}{\pi}\log(1/\delta)-O(1)
 \tag{2}
$$
as the defect tends to zero, with $\gamma$ in a fixed positive bounded range.

For exact readers let $\Delta$ be the excess variance slope over $12r^3$. The zero error forces $\gamma=r^3$, and the tail inequality gives $\delta\le\Delta$. For critical-variance readers with quartic coefficient at most $F_*+\Delta$, where $F_*$ is the sharp coefficient, the lower bound includes
$$
 \frac{(12\gamma+\delta)^2}{3\pi^2+36}
 +\frac{4(r^3-\gamma)^2}{15r^2}.
$$
For small $\Delta$, strict quadratic minimization forces $\gamma$ near $\gamma_*>0$. The additional term linear in $\delta$ then gives $\delta=O(\Delta)$. Thus (2) provides a logarithmic lower bound for both physical excesses. In particular a fixed finite cap on $M_3(a)$ gives a strictly larger asymptotic optimum.

## Finite-third-moment clocks close to the bounds

There is a construction with the same logarithmic order. Fix a small $\epsilon>0$ and use the [positive cubic tail rescaled](selector-gaussian-clock-exact-readout-variance-slope.md#completing-the-cubic-cancellation-to-exact-zeros) to half-width $T=2+2\epsilon$. Its scaled sine transform is $3T^2x-x^3$ on $[-T,T]$. Multiply each weight at $y$ by $\operatorname{sinc}^2(\epsilon y/2)$. This multiplier is the transform of the convolution of two uniforms on $[-\epsilon/2,\epsilon/2]$, an even probability kernel supported on $[-\epsilon,\epsilon]$ with variance $\epsilon^2/6$. The smoothed sine transform equals
$$
 (3T^2-\epsilon^2/2)x-x^3\quad\text{on }[-T+\epsilon,T-\epsilon].
$$
Its cubic coefficient is the one required for the receiver, including on an open neighborhood of the target difference interval. The scaled tail second moment is exactly $6T-2\epsilon=12+10\epsilon$. Indeed the unsmoothed real variance transform on the central interval is $6T-6|x|$, and the convolution kernel has absolute first moment $\epsilon/3$.

The absolute third moment of the scaled tail is $O(1+\log(1/\epsilon))$. Its original weights decay as $|y|^{-4}$ on the lattice. The smoothed third-moment sum is bounded by a harmonic sum up to order $\epsilon^{-1}$ and by a constant times $\epsilon^{-2}\sum_{|y|>\epsilon^{-1}}|y|^{-3}$ beyond it. Scaling to the physical probe multiplies the weights by $\gamma a^3$ and momenta by $1/a$, so this bound is independent of $a$. Rounding into the phase lattice preserves it.

For critical variance use this tail in the [detuned-core receiver](selector-gaussian-clock-sharp-quartic-law.md#a-receiver-that-attains-all-three-costs), replacing $12$ by $12+10\epsilon$. Its excess quartic coefficient is $O(\epsilon)$. For exact readout use the [aligned-width construction and positive correction](selector-gaussian-clock-exact-readout-variance-slope.md#completing-the-cubic-cancellation-to-exact-zeros), retuning the linear sine term to $3T^2-\epsilon^2/2$. The correction uses the open interval between the required half-width $2$ and $T-\epsilon$. At fixed $\epsilon$ its third absolute moment cost is $O(a^2)$: the removed residual is $O(a^5)$ in scaled coordinates on an interval of width $O(a)$, and integrating by parts six times bounds its Fourier coefficients by $O_\epsilon(a^6(1+|n|a)^{-6})$. The positive correction preserves this weighted summability. The excess exact variance slope is $O(\epsilon)$. Thus in both cases a third-moment budget of order $\log(1/\epsilon)$ suffices for excess of order $\epsilon$.

## Moments above and below three

For $2<q<3$ the unsmoothed scaled tail has finite $q$th absolute moment, uniformly when its support half-width $T$ stays near $2$. The physical tail contributes $O(a^{3-q})$. The critical construction therefore attains its sharp limit with $M_q(a)$ approaching the moment of the four core levels. For exact readers take $T$ down to $2$ slowly along the aligned constructions. At each fixed $T$ the positive correction has vanishing $q$th moment cost by its weighted Fourier bound. A diagonal choice, using the next broader aligned width, gives the sharp exact slope and the same limiting core moment.

For $q>3$ a uniform cap gives
$$
 \frac1a\int_{|ap|\ge \eta}p^2\,d\mu_a
 \le \frac{M_q(a)a^{q-3}}{\eta^{q-2}}\ \longrightarrow0
 \qquad(\eta>0).
$$
Thus the signed tail has zero affine slope, and the critical quartic coefficient is at least $\pi^4/60$. This is attained by the fixed four-level core if its moment fits the cap. For exact readout under the same uniform moment cap there is a positive variance gap above $3r^2$, independently of $a$ near zero. Otherwise a sequence of exact readers with variance tending to $3r^2$ would concentrate on the four core levels. Every exact reader has $\chi'''(1)=0$, since the characteristic function vanishes in a neighborhood of $1$. The uniform $q$th moment makes the cubic sine moments uniformly integrable, whereas their limit at the four core levels is $-6r^3$. This is a contradiction.

A direct sum of the critical tail's first $16,128,1024,8192$ pairs gave partial third moments $3.29064,4.73527,6.18001,7.62476$ in the scaled energy measure, following the predicted harmonic growth. Independently, multiplying the widened sine weights by the triangular-kernel transform gave scaled second moments $13.25,12.3125,12.078125$ at $\epsilon=1/8,1/32,1/128$ and verified the retained cubic sine transform at four points to numerical precision.
