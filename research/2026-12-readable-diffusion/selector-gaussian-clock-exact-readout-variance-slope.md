# The first-order variance cost of exact continuum readout

For two kick intervals with centers $0,1$ and half-width $a$, let $V_{\rm ex}(a)$ be the minimum generator variance for exact binary readout through the unitary shift alone. Assume each label law has its whole interval as support. With $r=\pi/2$,
$$
 V_{\rm ex}(a)=3r^2+12r^3 a+o(a)
             =\frac{3\pi^2}{4}+\frac{3\pi^3}{2}a+o(a).
 \tag{1}
$$
By the [support criterion](selector-gaussian-clock-sign-probe-dual-bound.md#exact-readability-requires-separated-supports), exact readout depends on the support interval and requires the generator characteristic function to vanish on $[1-2a,1+2a]$. The coefficient of $a$ in (1) is the extra variance needed to turn the limiting triple zero into an interval of zeros. In the earlier gap normalization with difference interval $[1,1+\eta]$, the center separation is $1+\eta/2$ and $a=\eta/[4(1+\eta/2)]$. Thus the [minimum $V(\eta)$ over gap-normalized laws](selector-gaussian-clock-kick-gap-variance.md#the-interval-problem) obeys $V(\eta)=3r^2+3r^2(r-1)\eta+o(\eta)$.

[The third-moment bound](selector-gaussian-clock-third-moment-cost.md) proves that the sharp variance slope requires a divergent third absolute generator moment and quantifies the approach under a finite third-moment budget.

[A finite kick grid](selector-gaussian-clock-finite-grid-readability.md) with the same hull and moments admits exact readout at a smaller first-order variance cost.

## Necessary linear variance increase

The [unrestricted error law](selector-gaussian-clock-sharp-quartic-law.md) gives a positive quartic lower coefficient at any variance budget $3r^2+\lambda a$ with $\lambda<12r^3$. Indeed the second term in that law can vanish only at $\gamma=r^3$, where the first is positive if $\lambda<12r^3$. If exact readout existed along a sequence with budget below such a $\lambda$, the same probes would read the uniform conditional laws on those supports exactly by the support criterion. This contradicts the positive coefficient for the uniform experiment. It follows that $\liminf[V_{\rm ex}(a)-3r^2]/a\ge12r^3$.

## Completing the cubic cancellation to exact zeros

Fix any $T>2$. Rescale the [positive cubic tail](selector-gaussian-clock-unrestricted-quartic-bracket.md#the-least-expensive-cubic-tail) by sending $y$ to $2y/T$ and multiplying weights by $(T/2)^3$. The resulting positive atomic measure $R_T$ has mass $2T^3$, variance integral $6T$, and sine transform $3T^2z-z^3$ for $|z|\le T$. Its locations are $(-1)^n(2n+1)\pi/(2T)$ for $n\ge0$. For widths $a=1/(Tm)$ with $m=1\bmod4$, all the corresponding generators $p=y/a$ lie in $r+2\pi\mathbb Z$. Work on this aligned sequence first.

Put mass $\gamma a^3\,dR_T$ on the positive phase class in the scaled variable, with $\gamma=r^3$ and $\epsilon=2T^3\gamma a^3$ its total mass. Add weights $b,c$ at $-3r,r$ in that class, respectively, where
$$
 b=\frac{1-\epsilon+3T^2\gamma a^2/r}{4},
 \qquad c=1-\epsilon-b .
$$
Reflect the entire law with half the weight on each phase class. It is centered, and its variance is
$$
 9r^2 b+r^2 c+6T\gamma a=3r^2+6T r^3 a+O(a^2).
$$
Its even real characteristic function $\chi_a(t)$ is $4$-periodic and changes sign under a translation by $2$, since all populated generator values are odd multiples of $r$. At $t=1+az$ it is the negative of the sine transform of the single phase class at $az$. The core first sine coefficient cancels the linear tail term exactly by the choice of $b,c$. The core cubic coefficient is $r^3a^3+O(a^5)$ since $b=1/4+O(a^2)$. The tail cubic cancels its leading part. Consequently $\chi_a(1+az)=O(a^5)$ in $|z|<T$, with the same bound in the first four derivatives in $z$. This derivative estimate follows by expanding the two central sine functions and using the exact tail polynomial on the interval.

Let $\theta_a(t)$ be a smooth even $2$-periodic cutoff equal to $1$ on $|t-1|\le2a$, with support in $|t-1|<Ta$ modulo $2$. The cutoff times $\chi_a$ is $4$-periodic and supported near $\pm1$ in one period. Denote its Fourier coefficients at frequencies $nr$ by $\eta_n$. The residual estimate and four integrations by parts give
$$
 |\eta_n|\le C_T a^6(1+|n|a)^{-4},\qquad
 \sum_n|\eta_n|=O(a^5),\qquad
 \sum_n(1+n^2)|\eta_n|=O(a^3).
$$
Subtract this cutoff residual. To restore positivity of the Fourier coefficients, use the normalized periodic autocorrelation $Q$ of a real even smooth bump with positive integral supported in $(-1/8,1/8)$ on the period-$2$ circle. It has $Q(0)=1$, Fourier coefficients $q_n\ge0$ in the period-$4$ basis with $q_0>0$, and is zero on the target interval for small $a$. Add the function
$$
 Q(t)\sum_n (|\eta_n|/q_0)e^{inrt}
$$
to $\chi_a-\theta_a\chi_a$. The added coefficients are nonnegative and dominate the removed coefficients entry by entry. The resulting function vanishes on $[1-2a,1+2a]$. Its coefficients are real, symmetric, and nonnegative and its value at zero is $1+O(a^5)$. Normalization gives a centered generator law whose variance changes by only $O(a^3)$ under the correction, since the weighted absolute coefficient changes have that order. By the support criterion this probe reads the two intervals exactly. [NIST DLMF §1.8, Fourier series](https://dlmf.nist.gov/1.8).

For a general small width choose the next larger aligned width, which has ratio to the desired width tending to $1$. Its exact receiver works on the narrower supports. Hence $\limsup[V_{\rm ex}(a)-3r^2]/a\le6T r^3$. Taking $T\downarrow2$ gives (1). The same infimum holds for canonical momentum because convolving any feasible law with a centered Gaussian preserves its zero interval and adds arbitrarily small variance.

A standalone high-precision check at fixed $T=17/8$ verified the approach of the uncorrected variance slope to $6T r^3$ and the order-$a^5$ residual on the interval. The Fourier correction above gives the exact zeros.
