# How an intermediate clock probe turns on

Just above the phase-budget threshold, the optimal continuous schedule develops a short measurement window between its two endpoint probes. Its duration and total strength grow linearly with the excess phase budget. The variance saved relative to the reoptimized endpoints grows quadratically. A single intermediate pulse captures the same leading saving. The [large-kick limit](selector-gaussian-clock-large-kick-four-probes.md) gives the distinct leading-order four-probe optimum in the large-budget regime.

This extends the [exact activation threshold](selector-gaussian-clock-intermediate-probe-threshold.md) for the continuum question in [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). We use the same independent phase-shaped Gaussian position probes, free drift, and normalization of the drift interval and target momentum harmonic to one. The result concerns the neighborhood above activation at fixed strength budget $B>0$. The measurement model and the use of a differentiable value to recover its optimal resource costs follow established methods. [Caves and Milburn](https://doi.org/10.1103/PhysRevA.36.5543), [Milgrom and Segal](https://doi.org/10.1111/1468-0262.00296).

## 1. The optimal window in the weighted problem

Write $\theta=(\lambda,\eta)$ for positive prices of strength and phase budgets. Use
$$
 w(x)=\sqrt{\frac{\eta(\lambda+x^2/4)}{\eta+x^2}},\qquad
 S=w(0)+w(1),\qquad H(x)=-w(x),\qquad h_0(x)=Sx-w(0).
$$
For a response $m(t)$ with $m(0)=1$, $m(1)=0$, and exterior slopes zero, the minimum augmented variance at fixed $m$ is $2\int w(m)|dm'|$. To see attainability, let $dk=dm'$ and use at each increment
$$
 db=R(m)|dk|,\qquad
 dc=\frac{m}{\eta+m^2}\,dk,\qquad
 R(x)=\frac{\sqrt{\eta/(\eta+x^2)}}{\sqrt{\lambda+x^2/4}}.
                                                               \tag{1}
$$
These saturate the two inequalities in the [weighted bound](selector-gaussian-clock-intermediate-probe-threshold.md#3-the-global-bound-including-overshoots).

At the critical prices $\theta_c$ for the chosen $B$, the straight calibration $h_0$ touches $H$ at an interior point $x_c$ and $H''(x_c)<0$. This strict curvature follows from the double root of the critical gap polynomial at $x_c$. For nearby prices let $x_0(\theta)$ be the nearby root of $H'(x)=S$. Set $e(\theta)=H(x_0)-h_0(x_0)$. When $e>0$ is small, construct $h$ using the tangent from $(0,-w(0))$ to $H$ at $x_-$, then $H$ to $x_+$, then its tangent to $(1,w(1))$. The two tangencies are defined by
$$
 x_-H'(x_-)=H(x_-)+w(0),\qquad
 (1-x_+)H'(x_+)+H(x_+)=w(1).
$$
They are locally unique by the strict curvature. In this regime $x_-<x_0<x_+$, and $h$ is increasing and concave. It satisfies $-w\le h\le w$ on $[0,1]$. The tangent lines lie above $H$ near contact by concavity. Away from contact the critical line has a strict lower-obstacle gap except at $0$, where its positive slope exceeds $H'(0)=0$. The upper bound follows from $h\le w(1)\le w(x)$ since $w$ decreases on this interval near the critical prices.

Put
$$
 A=\int_0^1\sqrt{h'(x)}\,dx,\qquad
 v(x)=A/\sqrt{h'(x)}.
$$
For any path in $[0,1]$, integration by parts and Cauchy–Schwarz give
$$
 \int w(m)|dm'|\ \ge\ \int h'(m)(m')^2\,dt\ \ge\ A^2.
$$
The decreasing solution $m'=-v(m)$ has duration one and saturates this bound. Its speed is constant on the two tangent segments. On the contact interval speed falls as time increases, so $dk\ge0$ there and $h=-w$ makes the calibration exact. The initial and final jumps of the slope saturate it at $m=1$ and $m=0$. Equation (1) therefore gives two endpoint impulses and an interior strength density over the times spent between $x_+$ and $x_-$.

The same optimum holds against excursions outside $[0,1]$ for prices close enough to $\theta_c$. A positive overshoot can be removed by starting at the maximum, rescaling positions and stretching the remaining time, as in the threshold proof. For a negative excursion to $-\ell$ with $\ell>0$ small, use a line of slope $S_c=S(\theta_c)$ from $-w(\ell)$ at $-\ell$. On $[0,1]$ use $h(x)+\Delta_\ell(1-x)$ with $\Delta_\ell=w(0)-w(\ell)+S_c\ell$. This is a feasible calibration. Its increasing positive part stays below $w(1)$ and above $H$. Its negative part remains above $-w(\ell)$. Weighted Cauchy–Schwarz now gives the square of
$$
 \int_0^1\sqrt{h'(x)-\Delta_\ell}\,dx+2\ell\sqrt{S_c}.
$$
The first term loses at most $\Delta_\ell/(2\sqrt{\min h'-\Delta_\ell})$. Uniformly near criticality, $\min h'\to S_c$ and $\Delta_\ell=S_c\ell+O(\ell^2)$, so the extra travel more than compensates for this loss for sufficiently small $\ell$. For $\ell$ bounded away from zero up to one, the affine calibration in the threshold proof has a strict lower-obstacle margin and yields a bound strictly above $S_c$ at the critical prices. This persists uniformly on that compact range. For $\ell\ge1$ its bound $8w(1)>S_c$ persists as well. Thus the constructed branch attains the global augmented minimum $G(\theta)=2A^2$.

## 2. Recovering the fixed budgets and the variance saving

Both tangencies are smooth functions of the prices and give an analytic expression for $A$ using the integral over $[x_-,x_+]$. The expression extends through the threshold by allowing the contact integral to have oriented limits. To leading order in small positive $e$, the two tangent slopes are
$$
 S+e/x_0+O(e^2),\qquad S-e/(1-x_0)+O(e^2),
$$
and the contact length is $e/[|H''(x_0)|x_0(1-x_0)]+O(e^2)$. The slope perturbation of $h$ has zero mean because its endpoints are fixed. Its squared integral is $e^2/[x_0(1-x_0)]+O(e^3)$. Expanding the square root gives the active augmented value
$$
 G=G_0-\tfrac12 K(\theta)e^2+O(e^3),
 \qquad G_0=2S,\qquad K(\theta)=\frac1{Sx_0(1-x_0)}.           \tag{2}
$$
Here $G_0$ is the augmented value restricted to endpoint probes.

Write $\delta=M-M_{\rm c}(B)$, $g=\nabla e(\theta_c)$, $K=K(\theta_c)$, $A_0=-D^2G_0(\theta_c)$, and $u_M=(0,1)^T$. The matrix $A_0$ is positive definite: $\sqrt{\lambda}$ is strictly concave in its variable, and $\sqrt{\lambda+1/4}\sqrt{\eta/(\eta+1)}$ has negative diagonal second derivatives and positive Hessian determinant. The active branch has limiting negative Hessian $A_*=A_0+Kgg^T$.

The gradients of $G$ and $G_0$ are the optimal strength and phase budgets, by differentiability of the attained augmented minima. At $\theta_c$ both gradients equal $(B,M_{\rm c})$. The inverse function theorem on the analytic active branch gives prices realizing $(B,M_{\rm c}+\delta)$. Define
$$
 c=-g^T A_0^{-1}u_M>0,\qquad N=1+K g^T A_0^{-1}g .
$$
The sign of $c$ follows from the strict crossing of the endpoint criterion with increasing $M$ at fixed $B$. In particular the gap polynomial at its critical vertex has strictly negative budget derivative, and the sign-reversed gap here has positive derivative. The active prices have $e=(c/N)\delta+O(\delta^2)$ by the rank-one inverse formula. Thus for positive small $\delta$ they lie on the physical contact branch. The Gaussian schedule in (1) uses exactly the two budgets, so it minimizes the fixed-budget variance as well.

Subtract the price terms from the two augmented values. Their fixed-budget Hessians at onset are $A_0^{-1}$ and $A_*^{-1}$. The values and their first derivatives agree at the critical budget. Consequently
$$
 V_{\rm end}-V_{\rm opt}
   =\frac{K c^2}{2N}\delta^2+O(\delta^3).
                                                               \tag{3}
$$
In (1) the total interior strength is the speed drop weighted by $R(x)$. The speed drop is $K e/2+O(e^2)$ and the time to traverse the contact interval is its length to leading order, since the speed tends to one. Hence
$$
 B_{\rm interior} = \frac{R(x_c)K c}{2N}\delta+O(\delta^2),
 \qquad
 \Delta t_{\rm interior}
       =\frac{c\,\delta}{N|H''(x_c)|x_c(1-x_c)}+O(\delta^2).
                                                               \tag{4}
$$

The exact active schedule in this neighborhood has positive interior density on an open interval. Equality in the speed bound fixes its response there, so finite impulse schedules can approach the optimum by subdividing the window. A single impulse still captures the coefficient in (3). Merge the interior strength, harmonic and phase masses into one probe at the harmonic-weighted mean of its times. This preserves both harmonic moments and the strength budget, and does not increase the phase budget by Cauchy–Schwarz. The original band has length and masses $O(\delta)$. Its ratios $dk/db$ and $dc/db$ vary by $O(\delta)$, and its response has bounded second derivative there. The harmonic-weighted and strength-weighted mean times differ by $O(\delta^2)$. Thus the merged response at the probe differs from the strength-weighted mean response by $O(\delta^2)$, using the Lipschitz tail kernel for the change of response under merging. Taylor expansion of the quadratic cost on the interval then gives an $O(\delta^3)$ change. The endpoint costs remain the same since their strengths, phases, harmonic weights, and response values are unchanged.

## 3. Independent numerical checks

For normalized $B=4$ the critical budget is $M_{\rm c}=2.9121049707$. Equations (3)–(4) give limiting coefficients $0.0058042260$ for the variance saving divided by $\delta^2$, $0.3062837241$ for interior strength divided by $\delta$, and $0.0684948473$ for interior duration divided by $\delta$. I integrated the contact schedule's strength and phase budgets directly and solved for its prices, independently of the leading expansions.

| Excess budget $\delta$ | Saving divided by $\delta^2$ | Interior strength divided by $\delta$ | Duration divided by $\delta$ |
|---:|---:|---:|---:|
| 0.0200 | 0.005758823 | 0.304588304 | 0.067967197 |
| 0.0040 | 0.005795101 | 0.305942438 | 0.068388287 |
| 0.0008 | 0.005802399 | 0.306215378 | 0.068473493 |
| 0.00016 | 0.005803845 | 0.306270051 | 0.068490575 |

The budget residuals were below $3\times10^{-15}$. For the first three rows, merging the interval added variance $9.62\times10^{-10}$, $7.81\times10^{-12}$ and $6.27\times10^{-14}$, respectively. The results are consistent with the cubic error of merging and the quadratic gain from activating an interior probe.
