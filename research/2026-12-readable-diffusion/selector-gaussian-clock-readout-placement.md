# Placing mandatory readout strength in the balance window

The optimized full-rate interval already gives the sharp continuum clock coefficient whenever the early response decreases to its entry value and all later swings stay below that amplitude. The result allows arbitrary readout placement and nonzero imprecision residual. If the response overshoots, moving readout around the overshoot can strictly reduce noise for a fixed response. The distinction follows from an exact level-set bound on the kick.

This extends the [optimized entry result](selector-gaussian-clock-optimized-full-rate-entry.md) for the continuum question in [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). The model is the free-drift momentum harmonic with independent Gaussian position probes and phase-controlled imprecision–kick correlation. [Caves and Milburn](https://doi.org/10.1103/PhysRevA.36.5543), [Khalili](https://arxiv.org/abs/gr-qc/0607028).

## A placement inequality

Use the unit interval, $0<B<R$, $D=1-B/R$, $q=\sqrt C$ and $L=qD-\frac12\log M+\frac32\log q\to\lambda$. The strength density satisfies $0\le b\le R$ and $\int b=B$. The phase density satisfies $|c|\le q^2$ and $\int c^2/b\le M$. Let $m$ have $m(0)=1$, $m'(0)=m(1)=m'(1)=0$, with harmonic density $k=m''$ and residual $e=k-cm$. The variance is $V=\int[e^2/b+bm^2/4]\,dt$.

Suppose $m$ is positive and nonincreasing up to $D$, and put $d=m(D)$. For any readout placement,
$$
 \int_0^1 b m^2\,dt
 \ \ge\
 \int_0^D b(m^2-d^2)\,dt + R\int_D^1\min\{m^2,d^2\}\,dt .
 \tag{1}
$$
Subtract $d^2$ inside the strength integral, use $B=R(1-D)$, and bound $b(m^2-d^2)$ after $D$ by $R\min\{m^2-d^2,0\}$. This is a pointwise form of the [level-set allocation principle](https://fs.namln.org/Lieb%2C%20Loss%2C%20Analysis.pdf#page=47). The first term in (1) retains the cost of the early phase transfer.

When $|m(t)|\le d$ after $D$, the last term in (1) is the exact kick integral of a hypothetical full-rate interval. The comparison applies even when the actual detector turns off within this interval. If the response overshoots, only its clipped square appears in this inequality.

## Sharp constant when the response orders the strengths

Consider the class with positive nonincreasing $m$ up to $D$, and $|m|\le m(D)$ thereafter. Both the strength placement and imprecision residual are free. In this class,
$$
 \lim\frac{MV_{\rm class}}{q^2}
 =\min_{0<p\le1/\sqrt2}
       \left[p^2+\frac R4 e^{-2\lambda}A(p)^2 J_{\rm ent}\right],
 \qquad
 A(p)=p\exp\!\left(\arcsin p+\frac{\sqrt{1-p^2}}p-1\right).
 \tag{2}
$$
Here $J_{\rm ent}=0.4995525008499367\ldots$ is the [optimized entry cost](selector-gaussian-clock-optimized-full-rate-entry.md#free-preparation-before-the-plateau). This extends the exact coefficient to a larger class with arbitrary strength placement and without a zero-residual assumption.

For the upper bound, the optimized-entry construction has a positive decreasing response before $D$. Its normalized entry slope is $-p_{\rm ent}$, with $p_{\rm ent}\simeq1.0008956$. The first positive phase carries the response down to zero and arrives there with speed $\sqrt{p_{\rm ent}^2-1}$ times the entry amplitude. This is less than the entry amplitude. In the subsequent optimal switching cycles, the phase $u=-1$ preserves the state norm and the phase $u=+1$ decreases it while the position approaches zero. Thus no later excursion exceeds the entry amplitude. The cutoff multiplies the response by a number between zero and one. This construction obeys the amplitude order and attains the right side of (2).

### Lower bound with a residual

Consider a sequence with $V=O(q^2/M)$, the order achieved above. In fast time $x=qt$, put $y(x)=m(x/q)$, $u=c/q^2$, $a_{\rm res}=e/q^2$, so $y''=uy+a_{\rm res}$. Because $\int|e|\le\sqrt{BV}$,
$$
 E_a:=\int_0^q |a_{\rm res}|\,dx=O(M^{-1/2}),\qquad
 e^{qD}E_a=O(q^{-3/2}).
 \tag{3}
$$
For $r(x)=\|(y,y')\|$, homogeneous propagation has norm at most $e^{|x-x'|}$. The initial state $(1,0)$ and backwards propagation imply $r(x)\ge e^{-x}-E_a$ up to $qD$, and in particular $r(qD)\ge(1-o(1))e^{-qD}$.

On $[D,1]$, (1) gives $R\int_D^1m^2\le4V$. Also $\int e^2\,dt\le RV$, regardless of where the actual strength is zero. Normalize the terminal state by its norm at $D$ and use fast time from $D$. The normalized forcing has squared $L^2$ norm at most $RV/(q^3 r(qD)^2)=O(q^{-4})$. On its first unit interval the normalized position has a squared integral bounded below. To see this, represent the position as the affine initial data plus the acceleration integral. The affine part has a fixed positive norm for unit initial state, and the integral is bounded in $L^2$ by a constant times the position and forcing norms. The kick comparison therefore gives $r(qD)=O(e^{-qD})$.

Before $D$, put $v=-y'\ge0$. The identities
$$
 (v^2+y^2)'=-2(1+u)yv-2v a_{\rm res},\qquad
 (v^2-y^2)'=2(1-u)yv-2v a_{\rm res}
$$
give $r\le1+E_a$ and $v^2-y^2\le O(e^{-2qD}+E_a)$. For $p_q=\max_{0\le x\le qD}v(x)$ this yields
$$
 v\le \min\{p_q,\sqrt{1-y^2+o(1)},\sqrt{y^2+o(1)}\}.
$$
A subsequential limit $p$ of $p_q$ lies in $(0,1/\sqrt2]$. It is positive because the first time $x_{1/2}$ where $y=1/2$ stays bounded: backwards propagation from the entry state gives $1/2\le e^{qD-x_{1/2}}r(qD)+e^{qD-x_{1/2}}E_a$. The average speed to that point is at most $p_q$. For any fixed $\eta\in(0,p)$ the same argument bounds the first crossing time $x_\eta$ of $y=\eta$. Integrating the inverse of the speed envelope and taking a lower limit gives
$$
 \liminf \eta e^{x_\eta}\ge A(p).
 \tag{4}
$$

On $[x_\eta,qD]$, the entry proof remains valid up to $o(1)$ errors. In detail, the polar-angle and logarithmic-radius equations acquire extra terms bounded by $|a_{\rm res}|/r$. Their time integral is $o(1)$ because $r(x)\ge e^{-x}/2$ there and (3) holds. The angular inequalities in the sector below the decaying diagonal have bounded coefficients. If the trajectory never touches that diagonal, integrate the two inequalities as in the entry proof, obtaining weighted terminal value at least $\eta^2 J_{\rm ent}(1-o(1))$ in time measured from $x_\eta$. If it reaches the diagonal, or starts above it, the weighted stable component becomes at least $\eta(1-o(1))$. Its derivative differs from the nonnegative term in the unforced proof by at most $e^{x-x_\eta}|a_{\rm res}|/2$, which integrates to $o(1)$. If the final downward slope divided by the response is at least one, the definition of $J_{\rm ent}$ gives the claim. If that ratio is less than one, the terminal value divided by the square of the stable component is at least $\Phi(1,-1)>J_{\rm ent}$ by monotonicity of the terminal value on slopes between zero and minus one. This covers any returns across the diagonal caused by the residual. Together with (4) the claim gives
$$
 \liminf\Phi\!\left(e^{qD}(m(D),m'(D)/q)\right)\ge A(p)^2 J_{\rm ent}.
$$

On the part before the response first reaches $\eta$, the early term of (1) has $m^2-d^2\ge(1-o(1))m^2$. The peak speed $p_q$ is achieved there for large $q$, because after $x_\eta$ the speed is at most $\eta+o(1)$. Therefore $\int_0^{x_\eta/q}|cm|\,dt\ge q(2p_q-\eta-o(1))$ by velocity variation and the residual bound. Cauchy–Schwarz using the phase budget gives at least $q^2(2p-\eta)^2/(4M)$ in early kick to leading order.

For the late term of (1), take limits of the responses rescaled by $e^{qD}$ on compact fast-time intervals beginning at $D$. The forcing tends to zero in $L^2$ and bounded controls converge weakly against integrable functions along subsequences. The limiting response solves the homogeneous equation, and its integral of the squared position is bounded below by the terminal value $\Phi$ of its entry state. Hence the late term contributes at least $(R/4)e^{-2\lambda}A(p)^2 J_{\rm ent}$ in the limit of $MV/q^2$. Now let $\eta$ tend to zero in the early bound and minimize over $p$. This proves (2).

## What changes with an overshoot

A separation between low-response and high-response times can make split readout strictly better for the same trajectory. For example, normalize the local state at $D$ to $(y,y')=(1,-2)$ and use the phase $u=1$ on either side of $D$ until the next zero at fast time $H(2)=\operatorname{arctanh}(1/2)$ after $D$. Before entry, $y(x)=\frac32e^{-x}-\frac12e^x$ for $x=q(t-D)<0$. At the zero crossing the velocity has magnitude $\sqrt3$. Set $u=-1$ there and rotate through $3\pi/4$, then use stable exponential decay. The resulting lobe reaches absolute height $\sqrt3$.

Move a full-rate window of fast-time length $0.01$ centered at that lobe peak to the interval $[-0.01,0]$. The integral of $y^2$ per pair of windows falls from $0.02999975000125$ to $0.01020167336676$. In a physical schedule retain a strength of order $q^{-1}$ on the vacated interval for its nonzero phase and move the same total strength to the early interval. Its phase cost is $O(q^4)$, negligible against the exponentially growing $M$, and its contribution to the leading kick is negligible. The new schedule is strictly better for that response. This example does not compare the overshooting family against the optimized coefficient (2).

## Exact strength elimination for fixed response and phase

For fixed $m,c$ with $e=m''-cm$, strength allocation at finite budgets is a convex minimization. Assume $e,c\in L^2$ and there is a strength profile with finite variance and phase cost strictly below $M$ under $0\le b\le R$, $\int b=B$. Then an optimal strength is obtained from a real mass multiplier $\ell$ and a nonnegative phase multiplier $\mu$. Where $m^2/4+\ell>0$, it has the form
$$
 b_*(t)=\min\left\{R,\sqrt{\frac{e(t)^2+\mu c(t)^2}{m(t)^2/4+\ell}}\right\}.
 \tag{5}
$$
Where the denominator is nonpositive and the numerator is positive, use $b_*=R$. If the numerator is zero, minimize the remaining linear term over $[0,R]$, choosing any tied value consistent with the budgets. These rules are accompanied by feasibility, $\int b_*=B$, and $\mu(\int c^2/b_*-M)=0$.

For completeness, existence follows from weak compactness of the capped strengths and lower semicontinuity of the integral reciprocal costs. For any nonnegative integrable $a$, write $\int a/b$ as the supremum over bounded measurable $g\ge0$ of $\int(2g\sqrt a-b g^2)$, with the zero-denominator convention from the measurement model. The value as a function of the phase bound is convex and nonincreasing, and is finite near $M$ by strict feasibility. A subgradient gives the negative of the phase multiplier and the complementary-slackness statement. At fixed multiplier the penalized value as a function of total strength is convex and finite for $0<B<R$ by using constant strengths, so a subgradient gives the mass multiplier. If $\mu=0$, a penalized competitor with infinite phase cost can be mixed with a strictly feasible strength and recovered in the zero-mixture limit. Thus it does not change the penalized infimum. With both multipliers fixed the integral separates into the scalar minimization of $(e^2+\mu c^2)/b+(m^2/4+\ell)b$, which gives (5). Any feasible profile satisfying those pointwise conditions and complementary slackness attains the convex minimum.

Formula (5) separates two effects in the placement problem. With zero weighted residual and phase cost in the numerator, the minimizer is governed by levels of $m^2$. Positive residual or binding phase cost can require strength even when the response is large.

## Checks

The window exchange above was evaluated independently by 65-digit quadrature. A separate 48-cell fixed-response example used $m=1-3t^2+2t^3$, $c=5\exp[-((t-0.65)/0.16)^2]$, total strength $1.3$, cap $3$, and a binding phase budget $11.6984644967$. Solving the two multiplier equations gave variance $6.6817463937230$. A direct constrained numerical optimization from constant strength gave $6.6817463937241$. In the balance window with $R=4$ and $\lambda=0$, the value in (2) is $1.627583711326478$, now also the exact coefficient in the larger amplitude-ordered class. The optimum over arbitrary response amplitudes and signs remains open.
