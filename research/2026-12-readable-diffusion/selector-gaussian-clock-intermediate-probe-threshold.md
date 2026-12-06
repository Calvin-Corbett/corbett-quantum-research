# The exact threshold for an intermediate clock probe

A momentum-only clock test with phase-shaped Gaussian probes has an exact transition in its best schedule. Up to a critical phase budget, the two endpoint probes are globally optimal, including against schedules whose signed weights send the clock response outside its endpoint values. Above the critical budget an arbitrarily weak interior probe improves the endpoint schedule. For normalized total strength $4$, the critical normalized phase budget is $2.912104971$ and the first improving probe enters at about $0.776594$ of the drift time.

This tightens the [finite-kick schedule comparison](selector-gaussian-clock-finite-kick-budget.md) for the continuum question in [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). The instruments are independent Gaussian position measurements with outcome-dependent quadratic phase, with settings fixed in advance and free drift between them. The budgets constrain inverse report variance and the additional momentum kicks from the phases. Independent weak Gaussian probes and measurement-kick correlations are established. [Caves and Milburn](https://doi.org/10.1103/PhysRevA.36.5543), [Khalili](https://arxiv.org/abs/gr-qc/0607028).

## 1. The threshold

Normalize the drift span $L=T/\mu$ and the nonzero displacement $a$ of the tested Weyl harmonic to one. Relative to the physical convention in the preceding note, use $B=LB_{\rm phys}$, $M=LM_{\rm phys}$ and $V=LV_{\rm phys}/a^2$, with normalized probe time $t\in[0,1]$. Strength, phase and harmonic variables in the equations below are likewise normalized. The total added momentum variance in these units is at most $B/4+M$.

For $M>0$, let $b$ be the best initial strength using endpoints alone. It uniquely minimizes
$$
 V_{\rm end}(b)=\frac{(1-\sqrt{Mb})_+^2}{b}+\frac b4+\frac{1}{B-b},
 \qquad 0<b<B.
$$
At the minimizer $\sqrt{Mb}<1$. Define
$$
 \lambda=\frac{1}{(B-b)^2},\qquad
 \eta=\frac{1}{\sqrt{Mb}}-1,\qquad
 w(x)=\sqrt{\frac{\eta(\lambda+x^2/4)}{\eta+x^2}},
 \qquad d=\frac{w(1)}{w(0)} .
$$
The endpoint schedule is globally optimal if and only if either $d\ge1$ or
$$
             8\eta(1+d)\ \ge\ (1-d)^2 .                       \tag{1}
$$
The unchirped case $M=0$ is the earlier [real-probe endpoint theorem](selector-gaussian-clock-optimal-probe-schedule.md). For each fixed $B$ the equality in (1), with $d<1$, defines exactly one critical budget $M_{\rm c}(B)$. At equality the endpoints are still optimal. At $M>M_{\rm c}(B)$ a sufficiently weak third probe at a suitable interior time strictly reduces the variance. The [near-threshold optimum](selector-gaussian-clock-probe-window-onset.md) derives the short interior window and quantifies the resulting variance saving.

## 2. The first variation and the critical time

Write $w_0=w(0)$, $w_1=w(1)$ and define $h(x)=(w_0+w_1)x-w_0$ on $[0,1]$. Insert a third probe at $t=1-x$, of strength $\varepsilon$, harmonic weight $\varepsilon\kappa$, and phase coefficient $\varepsilon\gamma$. Keep the initial strength $b$ and reduce the final strength by $\varepsilon$. The endpoint weights become $-1-x\varepsilon\kappa$ and $1-(1-x)\varepsilon\kappa$, preserving both harmonic constraints. Replace the initial phase by $-\sqrt{b(M-\varepsilon\gamma^2)}$, preserving the full phase budget. The original endpoint stationarity equation is
$$
 1-\sqrt{Mb}=b^2(\lambda+1/4),
 \qquad w_1=\frac{1-\sqrt{Mb}}{b}.
$$
Differentiating the [chirped-probe variance](selector-gaussian-clock-finite-kick-budget.md#1-two-resource-budgets-and-a-universal-lower-bound) at $\varepsilon=0$ gives
$$
 (\kappa-\gamma x)^2+\eta\gamma^2+\lambda+x^2/4+2h(x)\kappa .
$$
After minimizing over $\kappa,\gamma$, this is
$$
 S(x)=\lambda+x^2/4-h(x)^2\frac{\eta+x^2}{\eta}.
                                                               \tag{2}
$$
In particular a negative value yields a feasible three-probe improvement for all sufficiently small positive $\varepsilon$.

The sign in (2) is the sign of $w(x)^2-h(x)^2$. Using $d^2=\eta(\lambda+1/4)/[\lambda(\eta+1)]$ gives the exact factorization
$$
 \frac{\eta+x^2}{\lambda}\bigl(w(x)^2-h(x)^2\bigr)
 = x(1-x)\bigl[(1+d)^2x^2+(d^2-1)x+2\eta(1+d)\bigr].
                                                               \tag{3}
$$
For $d\ge1$ this is nonnegative. For $d<1$ the quadratic has its minimum at $x_*=(1-d)/[2(1+d)]$, with value $2\eta(1+d)-(1-d)^2/4$. Hence $t_*=1-x_*$ is the interior time at activation, and when (1) fails the same choice of $x_*$ has negative first variation. This argument alone gives the necessity of (1).

## 3. The global bound, including overshoots

The weighted-acceleration proof supplies sufficiency. Write $m(t)=\int(s-t)_+\,dk(s)$ for the normalized signed clock response of any schedule, so $m(0)=1$, $m(1)=0$, its exterior slopes are zero, and $dm'=dk$. The finite-budget quadratic form gives
$$
 V+\lambda B+\eta M\ge 2\int w(m)\,|dm'|.
                                                               \tag{4}
$$
For completeness, in the discrete version minimize $(k_i-c_i m_i)^2/b_i+\eta c_i^2/b_i$ over $c_i$, then add $b_i(\lambda+m_i^2/4)$ and take the arithmetic-geometric mean. The same inequalities apply to the densities of the harmonic and phase measures relative to the strength measure. At the proposed endpoints the minimization and the arithmetic-geometric mean are saturated. It thus suffices to prove $\int w(m)|dm'|\ge w_0+w_1$.

If $d\ge1$, $w$ is nondecreasing in $|m|$. Extend $h$ by constants from $[0,1]$. The extension satisfies $|h|\le w$ because $w(x)\ge xw_1$ on $[0,1]$ and $w(x)\ge w_0$ for all $x$. Integration by parts then gives
$$
 \int w(m)|dm'|\ \ge\ \int h'(m)(m')^2dt\ \ge\ w_0+w_1,
$$
where the last bound applies Cauchy–Schwarz to the derivative of $m$ clamped to $[0,1]$. This recovers the sufficient regime in the earlier note.

Suppose $d<1$ and (1) holds. Then $w$ decreases with $|m|$. First eliminate any positive overshoot above $1$. If the maximum is $A>1$, start the remaining path at that maximum and restore its initial slope with an impulse from rest. The cost of that impulse is at most the original turning cost there. Rescale the remaining path by $1/A$ and stretch it back to unit duration. The rescaling cannot increase weighted acceleration since $x w(x)$ increases for $x>0$, and the time stretch reduces it. It suffices to prove the bound for paths with maximum $1$.

Let the minimum of such a path be $-\ell$. The path traveled at least $1+2\ell$ in total absolute position. For $0\le\ell\le1$, use an affine calibration $H$ from $-w(\ell)$ at $-\ell$ to $w_1$ at $1$. It satisfies $|H(m)|\le w(m)$ on the visited interval. The upper bound uses $w(m)\ge w_1$. On the negative part the lower bound uses $w(m)\ge w(\ell)$. On the positive part $H(x)\ge h(x)$ because its slope is smaller and they agree at $1$. The needed lower bound for $h$ is (3). Integration by parts with this affine $H$, followed by Cauchy–Schwarz, gives
$$
 \int w(m)|dm'|
 \ \ge\ (w_1+w(\ell))\,\frac{(1+2\ell)^2}{1+\ell}.            \tag{5}
$$
Put $s=w_0+w_1$ and $\ell_0=(w_0-w_1)/s$. The relation $d^2\ge\eta/(1+\eta)$ and (1) imply $8d^2\ge(1-d)^3$, hence $d>1/5$ and $\ell_0<2/3$. For $0\le\ell\le\ell_0$, (3) gives $w_1+w(\ell)\ge s(1-\ell)$. Then (5) is at least $s$ since $(1-\ell)(1+2\ell)^2/(1+\ell)\ge1$ for $\ell\le1/\sqrt2$. For $\ell_0\le\ell\le1$, use $w_1+w(\ell)\ge2w_1=s(1-\ell_0)$ and the increase of $(1+2\ell)^2/(1+\ell)$. This gives the same bound.

For $\ell\ge1$, both sides are bounded using the affine calibration from $-w(\ell)$ to $+w(\ell)$ on $[-\ell,1]$. Since $\ell w(\ell)\ge w_1$, its bound is at least $2w_1(1+2\ell)^2/[\ell(1+\ell)]\ge8w_1>s$. This completes the global estimate. All the trajectory comparisons apply to continuous paths with bounded-variation slope, so (1) covers the measure schedules of the finite-budget model as well as finitely many probes.

## 4. Explicit critical curve and checks

One way to evaluate the curve is to let $d\in(d_0,1)$, where $d_0$ is the positive root of $8d_0^2=(1-d_0)^3$. At activation set
$$
 \eta=\frac{(1-d)^2}{8(1+d)},\qquad
 \lambda=\frac{\eta}{4[(1+\eta)d^2-\eta]},\qquad
 B=\frac{1+\eta/[(1+\eta)d]}{\sqrt{\lambda}},\qquad
 M_{\rm c}=\frac{\sqrt{\lambda}\,d}{\eta(1+\eta)}.
$$
The curve is single-valued in $B$. For fixed $B$, increasing $M$ increases $\sqrt{Mb}$ and decreases $b$ by the stationarity equation. Hence $\eta$ decreases. Also $d=b[1/(B-b)+(B-b)/4]$ decreases as the final strength $B-b>B/2$ increases. Once $d<1$, the critical right-hand side of $\eta\ge(1-d)^2/[8(1+d)]$ strictly increases. This establishes the unique crossing. The critical budget scales as a constant times $1/B$ for $B\downarrow0$ and as $B/4$ for $B\to\infty$. For a physical drift span $L$, the critical total kick variance satisfies $L D_{\rm c}=(L B_{\rm phys})/4+M_{\rm c}(L B_{\rm phys})$.

| Normalized strength $B$ | Critical phase budget $M_{\rm c}$ | Insertion time $t_*$ |
|---:|---:|---:|
| 0.2 | 23.42761507 | 0.69134839 |
| 1 | 5.09466716 | 0.69981448 |
| 4 | 2.91210497 | 0.77659359 |
| 12 | 4.76567800 | 0.88377937 |
| 100 | 26.94616079 | 0.98110306 |

I solved the critical curve independently from the endpoint stationarity equation and from the parameter $d$. For $B=4$ the variance slopes from (2) at the quadratic's vertex were $+0.0004567704$ at $M=2.90$ and $-0.0003000883$ at $M=2.92$. Direct three-probe insertions of strength $10^{-7}$ matched those slopes within $5\times10^{-8}$. A numerical optimization of the full covariance on a time grid retained only endpoints at $M=2.90$. At $M=3$ it used an interior probe and gave variance $0.352494864$, below the endpoint value $0.352538014$. The threshold itself is the analytic result, including for schedules off the grid.
