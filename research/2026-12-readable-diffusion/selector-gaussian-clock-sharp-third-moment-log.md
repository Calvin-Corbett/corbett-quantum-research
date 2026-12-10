# The sharp logarithmic cost of a third-moment budget

Use the shift-only clock with two equiprobable uniform kick intervals, centers $0,1$ and half-width $a$. Let $r=\pi/2$ and write $M_3(a)=\int|p|^3\,d\mu_a(p)$ for the centered third absolute generator moment. The sharp first-order variance slope for perfect readout is $S_*=12r^3$. At critical variance $3r^2$, the sharp quartic error coefficient is $F_*=(\pi^4/60)45\pi^2/(46\pi^2+12)$.

Let $\mathcal M_{\rm ex}(\Delta)$ denote the infimum of $\limsup_{a\downarrow0}M_3(a)$ among exact-readout families with variance slope at most $S_*+\Delta$. Let $\mathcal M_{\rm crit}(\Delta)$ be the corresponding infimum at variance cap $3r^2$ with quartic error coefficient at most $F_*+\Delta$. Here slope and coefficient bounds refer to upper limits. As $\Delta\downarrow0$,
$$
 \boxed{\begin{aligned}
 \mathcal M_{\rm ex}(\Delta)&=\frac{12r^3}{\pi}\log(1/\Delta)+O(1),\\
 \mathcal M_{\rm crit}(\Delta)&=\frac{12\gamma_*}{\pi}\log(1/\Delta)+O(1),\\
 \gamma_*&=r^3\frac{\pi^2+12}{46\pi^2+12}.
 \end{aligned}}
 \tag{1}
$$
The leading coefficients are $14.80440660\ldots$ and $0.69477524\ldots$. This sharpens the [earlier order bounds](selector-gaussian-clock-third-moment-cost.md), which proved the same logarithmic growth but used different constants for the lower and upper bounds. The setting is the continuum hidden kick of [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11).

[Higher generator moments have a sharp power cost](selector-gaussian-clock-higher-moment-power.md) extends this result to all $q>3$ and locates the required high-momentum population.

## The endpoint difference controls the first absolute moment

As in the earlier third-moment proof, take a symmetric centered law without increasing either its variance or its moment budget. For any family with finite limiting third-moment budget, its scaled tail energy measures have tight limits. Let $\Omega$ be such a limit on $(y,\zeta)=(ap,e^{ip})$ after sending the fixed momentum cutoff out, with total mass $E$. Write $\tau(dy)=\int\zeta\,d\Omega(y,\zeta)$. The [high-label constraints](selector-gaussian-clock-unrestricted-quartic-bracket.md#the-signed-tail-is-affine-on-the-interval-of-label-differences) give the real affine transform $\widehat\tau(x)=A-6\gamma x$ on $[-2,2]$. The part of the third-moment budget carried by this limit is $W=\int|y|\,d\Omega$. It is bounded by the corresponding limiting physical $M_3(a)$.

Assume $\gamma>0$, as holds near either sharp bound, and set $d=E-12\gamma$. By the two endpoint values $E\ge |A|+12\gamma$, so $d\ge0$. Set
$$
 Q(x)=\int[1-\cos(xy)]\,d\Omega,\qquad
 B(y,\zeta)=\sin(2y)\operatorname{Im}\zeta,\qquad
 C(y,\zeta)=\cos(2y)\operatorname{Im}\zeta.
$$
The difference $\widehat\tau(2-x)-\widehat\tau(-2+x)$ gives $\int\sin((2-x)y)\operatorname{Im}\zeta\,d\Omega=6\gamma(2-x)$ for $0\le x\le2$. At $x=0$ this says $\int B\,d\Omega=12\gamma$, so $\int(1-B)\,d\Omega=d$. Expanding the sine at any $x$ yields
$$
 6\gamma x=Q(x)-\int(1-B)[1-\cos(xy)]\,d\Omega
                 +\int C\sin(xy)\,d\Omega .
$$
The subtracted term is nonnegative. Also $C^2\le2(1-B)$ because $B^2+C^2\le1$, and $\sin^2(xy)\le2[1-\cos(xy)]$. Cauchy–Schwarz therefore gives
$$
 6\gamma x\le Q(x)+2\sqrt{d\,Q(x)},\qquad
 Q(x)\ge \big(\sqrt{d+6\gamma x}-\sqrt d\big)^2 .
 \tag{2}
$$
The square-root correction is small compared with the linear term when $x$ is large compared with $d/\gamma$. This is the scale that sets the logarithm.

The first absolute moment has the Fourier representation
$$
 W=\frac2\pi\int_0^\infty Q(x)\,\frac{dx}{x^2}.
$$
It follows from the nonnegative integrand and the scalar integral $\int_0^\infty(1-\cos xy)\,dx/x^2=\pi|y|/2$. [Hsu, absolute moments and characteristic functions](https://doi.org/10.12386/A1951sxxb0013), [Brown, formulae for absolute moments](https://doi.org/10.1017/S1446788700010648).

Integrate (2) up to $2$. With $z=\sqrt{1+12\gamma/d}+1$, substitution of $v=6\gamma x/d$ reduces the integrand to $(\sqrt{1+v}+1)^{-2}$. The resulting bound is
$$
 W\ \ge\ \frac{12\gamma}{\pi}
           \left[2\log(z/2)+\frac2z-1\right]
 =\frac{12\gamma}{\pi}\log(1/d)-O(1).
 \tag{3}
$$
The additive bound is uniform as $d\downarrow0$ for $\gamma$ in a compact positive range. If $d=0$, (2) reads $Q(x)\ge6\gamma x$ and immediately gives $W=\infty$.

## Passing from tail defect to physical excess

The tail defect in the filtered variance witness is $\delta=E-(2/\pi)A-12\gamma$. Since $|A|\le d$, we have $d\le\delta/(1-2/\pi)$.

For an exact reader, the vanishing quadratic-mode error forces $\gamma=r^3$. The exact reader also has $D_1=D_2=0$ in the [filtered witness bound](selector-gaussian-clock-unrestricted-quartic-bracket.md#a-receiver-independent-budget-for-three-overlaps). Keeping its full tail cost gives $E-(2/\pi)A\le12r^3+\Delta$ at slope budget $S_*+\Delta$, so $\delta\le\Delta$. Equations (2)–(3) therefore give the lower half of the first line in (1).

For a critical-variance reader the existing [three overlap bound](selector-gaussian-clock-unrestricted-quartic-bracket.md#a-receiver-independent-budget-for-three-overlaps) gives for any minimizing subsequence
$$
 F_*+\Delta\ \ge\
 \frac{(12\gamma+\delta)^2}{D}
 + C(r^3-\gamma)^2,\qquad D=3\pi^2+36,\quad C=\frac4{15r^2}.
$$
The terms without $\delta$ form a strictly convex quadratic with unique minimizer $\gamma_*$. Consequently $|\gamma-\gamma_*|=O(\sqrt\Delta)$ and $\delta=O(\Delta)$, since $\gamma_*>0$. Using (3) at $d\le O(\Delta)$ gives the lower half of the second line in (1). Replacing $\gamma$ by $\gamma_*$ in the coefficient of $\log(1/\Delta)$ costs only $O(\sqrt\Delta\log(1/\Delta))$.

## Smoothed tails attain the same coefficient

Use the smoothed-tail construction from the [third-moment bound](selector-gaussian-clock-third-moment-cost.md#finite-third-moment-clocks-close-to-the-bounds), with $T=2+2\epsilon$ and multiplier $\operatorname{sinc}^2(\epsilon y/2)$. It keeps the cubic sine coefficient on a neighborhood of $[-2,2]$ and the scaled second moment is $12+10\epsilon$. The scaled third moment at strength $\gamma$ is
$$
 W_\epsilon=\frac{24\gamma}{\pi}\sum_{n\ge0}
 \frac{\operatorname{sinc}^2\!\left[\epsilon(2n+1)\pi/(4T)\right]}{2n+1}.
 \tag{4}
$$
Here the frequency rescaling to width $T$ cancels the weight rescaling in the product of scaled variance weight and $|y|$. For $n\lesssim\epsilon^{-1}$ the error from replacing the multiplier by one has bounded sum, by $1-\operatorname{sinc}^2 z=O(z^2)$. The remaining sum is bounded using $\operatorname{sinc}^2z\le z^{-2}$. The odd harmonic sum in the first range gives
$$
 W_\epsilon=\frac{12\gamma}{\pi}\log(1/\epsilon)+O(1).
$$
The finite core adds a bounded third absolute moment. At fixed $\epsilon$ the rounding and positive corrections in the exact and critical constructions preserve these limiting moment bounds. Their excess variance slope or quartic coefficient is $O(\epsilon)$ by the previously checked receiver calculations. Choose $\epsilon$ proportional to $\Delta$, with $\gamma=r^3$ for exact readout and $\gamma=\gamma_*$ for critical error, to prove the upper halves of (1).

For example, in the critical tail the computed values of $W_\epsilon-(12\gamma_*/\pi)\log(1/\epsilon)$ were $1.71295$, $1.69698$, $1.69293$ and $1.69192$ at $\epsilon=1/32,1/128,1/512,1/2048$. The independently summed variance defects agreed with $10\gamma_*\epsilon$. The upper and lower bounds give the same coefficient of the logarithm even though their bounded terms differ.

## Other full-support kick profiles

The endpoint argument is local to the interval of cross-label differences. If that interval is $[b-L,b+L]$, replace $\zeta$ by $\zeta e^{iby}$ and the endpoint frequency $2$ by $L$. The affine slope remains $-6\gamma$, so (2) holds on $[0,L]$ with $d=E-6L\gamma$, and the coefficient in (3) remains $12\gamma/\pi$. A smoothed tail widened from $L$ to $L+2\epsilon$, with the phase correction from the [skewed-interval receiver](selector-gaussian-clock-skewed-interval-law.md#a-phase-shifted-tail-and-detuned-core-attain-the-bound), gives the same upper coefficient. At a fixed variance crossover point where the optimum has $\gamma>0$ and positive first-mode penalty, the two arguments give logarithmic coefficient $12\gamma/\pi$ for the optimal $\gamma$ of that profile. This statement uses the same finite-third-moment budget as (1) and the active-penalty assumption keeps the tail defect bounded linearly by the excess error.
