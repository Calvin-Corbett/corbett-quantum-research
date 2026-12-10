# The optimal full-rate terminal response in the balance window

A continuum clock entering its full-rate readout interval on the decaying branch can reduce its remaining kick variance by letting the harmonic response cross zero. The exact optimum alternates two saturated phases. The improvement over the exponential is about $0.03293\%$ of the terminal kick. Optimizing the earlier response as well gives a substantially lower variance bound in the mandatory-readout balance window.

This extends the [mandatory balance law](selector-gaussian-clock-mandatory-balance.md) for the continuum question in [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). The model is the free-drift momentum harmonic for independent Gaussian position probes with phase-controlled imprecision–kick correlation. [Caves and Milburn](https://doi.org/10.1103/PhysRevA.36.5543), [Khalili](https://arxiv.org/abs/gr-qc/0607028).

## Exact terminal control problem

Use fast time $x=q(t-D)$, with $q=\sqrt C$ and $D=1-B/R$. Write $m(t)=m(D)y(x)$. With zero imprecision residual the trajectory obeys $y''=uy$, $|u|\le1$. At full strength $b=R$, its kick cost is proportional to $\int y^2\,dx$. Starting from $(y,y')=(1,-1)$, require the state to tend to zero and minimize that integral over $[0,\infty)$.

Let $a>1$ be the unique solution of
$$
 H(a)-\theta(a)=2/a,\qquad H(a)=\operatorname{arctanh}(1/a),\quad
 \theta(a)=\pi-\arctan(1/a).
 \tag{1}
$$
Then the minimum is
$$
 {\cal J}_*=\theta(a)+1/a-\frac{3\pi}{4}-\frac12
     \simeq 0.4998353568904 .
 \tag{2}
$$
The controller uses $u=+1$ when $y\ne0$ and $y'/y<-a$. It uses $u=-1$ on the other side of that line and through $y=0$.

Starting from zero with velocity one, the negative phase rotates the state to slope $-a$ after time $\theta(a)$. The positive phase reaches the next zero after time $H(a)$, reducing the squared velocity by the factor $r^2=(a^2-1)/(a^2+1)$. The rotation costs $\theta(a)/2+a/[2(1+a^2)]$. The positive phase costs $a/[2(1+a^2)]-(a^2-1)H(a)/[2(1+a^2)]$. Summing the contracting cycles gives the infinite-horizon cost from a zero crossing,
$$
 J_0(a)=\frac{1+a^2}{4}\theta(a)+\frac a2-\frac{a^2-1}{4}H(a).
$$
Differentiating gives (1) as the stationary condition. Its left side minus $2/a$ decreases strictly from $+\infty$ to $-\pi$, with derivative $-2/[a^2(a^4-1)]$. At the root $J_0=\theta(a)/2+1/(2a)$.

### Verification over bounded phase controls

For $\rho=y'/y$ write $\Phi(y,y')=y^2 f(\rho)$ away from $y=0$, and $\Phi(0,y')=J_0\,(y')^2$. Define
$$
 \begin{aligned}
 f(-p)&=(p^2-1)(J_0-H(p)/2)+p/2 &&(p\ge a),\\
 f(\rho)&=(1+\rho^2)
 \left[\int_{\operatorname{arccot}\rho}^{\theta(a)}\sin^2 x\,dx
                  +\frac{1}{2a(1+a^2)}\right] &&(\rho\ge-a).
 \end{aligned}
 \tag{3}
$$
Here $\operatorname{arccot}\rho\in(0,\pi)$. The pieces follow the proposed control to the next zero or switching line and add its continuation cost. At $\rho=-a$ both give $1/(2a)$ and have derivative zero. As $\rho\to+\infty$ the second branch is $J_0(1+\rho^2)+O(\rho^{-1})$, and as $\rho\to-\infty$ the first is $J_0(\rho^2-1)+O(|\rho|^{-1})$. Differentiating these expansions from the explicit formulas shows that $\Phi$ is continuously differentiable across $y=0$, including the origin by quadratic homogeneity.

On the first branch the derivative with respect to $p$ is $p(2J_0-H(p)+1/p)$. The bracket vanishes at $a$ and grows because $1/(p^2-1)-1/p^2>0$. Thus $f'(\rho)\le0$. On the second branch $(1+\rho^2)f'=1+2\rho f$. The right side is positive for $\rho\ge0$. For $-a\le\rho\le0$, it starts at zero and its derivative is $2f+2\rho(1+2\rho f)/(1+\rho^2)$, so it remains nonnegative. The two formulas give
$$
 1+2\rho f+\min_{|u|\le1}(u-\rho^2)f'=0 .
$$
Thus $y^2+(d/dx)\Phi\ge0$ along any controlled solution, with equality along the switching policy. Integrate to the terminal limit to obtain the optimal cost $\Phi(1,-1)=f(-1)$ in (2). The policy itself tends to zero by contraction at the zero crossings. Any homogeneous trajectory with finite $\int y^2$ has the required terminal limit. On a sliding unit interval use $y(x+h)=y(x)+h y'(x)+\int_0^h(h-s)u(x+s)y(x+s)\,ds$. The norm of the affine part controls the state at $x$ and is at most a constant times the local $L^2$ norm of $y$, which tends to zero.

## Consequence for mandatory-strength schedules

Suppose $L=qD-\frac12\log M+\frac32\log q\to\lambda\in\mathbb R$. For $0<p\le1/\sqrt2$, define
$$
 A(p)=p\exp\!\left(\arcsin p+\frac{\sqrt{1-p^2}}p-1\right).
$$
The following is an upper bound over all schedules, and is exact in the restricted class described below:
$$
 \lim \frac{M V_{\rm restricted}}{q^2}
 =\min_{0<p\le1/\sqrt2}
 \left[p^2+\frac R4 e^{-2\lambda} A(p)^2{\cal J}_*\right].
 \tag{4}
$$
The restricted class requires a positive nonincreasing response and zero residual before $D$, entry with $m'(D)=-q m(D)$, and $b=R$ on $[D,D+\alpha]$ for a fixed $0<\alpha<1-D$. After $D$, signed harmonic weights and both phase signs are allowed. The [optimized entry law](selector-gaussian-clock-optimized-full-rate-entry.md) varies the entry slope for positive monotone approaches and improves the upper bound. The unrestricted leading constant still includes nonmonotone approaches and arbitrary placement of the mandatory strength.

### Upper construction

Before $D$, use fast time $x=qt$ starting with $y=\cos x$. At $x_0=\arcsin p$ the downward speed is $p$. Drift linearly at that speed until $y=p$, then switch to the exponential with derivative $-y$. These pieces match continuously in value and derivative and give $m(D)=A(p)e^{-qD}$. Use $c=-q^2,0,q^2$ on the successive pieces. Before $D$ put
$$
 S=\int_0^D |c m|\,dt=q(2p-m(D)),\qquad
 P=M-q^4/R,\qquad b=\frac{S|c|}{P m}.
$$
This uses zero strength in the drift. The integrated phase spent is $P$, the kick variance is $S^2/(4P)$, and the imprecision residual is zero. The largest strength is $O(q^3e^{qD}/M)=o(1)$ and hence obeys the cap. The total strength used before $D$ is $B_0=o(1)$.

From $D$ onwards take $b=R$ until $1-B_0/R$. Run the optimal terminal control with amplitude $m(D)$. Apply the smooth cutoff $\chi(z)=1-3z^2+2z^3$ over one fast-time unit starting at $t=(1+D)/2$. Keep the underlying phase control through the cutoff, then set phase and response to zero. This gives the terminal boundary values and both exact harmonic moments. The terminal phase cost is at most $q^4/R$. For large $q$ the full-rate interval contains both the cutoff and $[D,D+\alpha]$, and the total strength is exactly $B$.

The terminal norm decays exponentially in fast time because the half-cycle duration is fixed and each crossing multiplies the velocity by the factor $r<1$. The cutoff adds $o(q^2/M)$ variance, including residual imprecision. The residual magnitude is $O(q^2m(D))$ times an exponentially small factor in $q$, acts for $1/q$, and $m(D)^2=O(q^3/M)$. The terminal kick therefore contributes $(R/(4q))m(D)^2{\cal J}_*+o(q^2/M)$. This proves the upper bound. The minimizing $p$ is unique. With $\kappa=R e^{-2\lambda}{\cal J}_*/4$ it solves $p^3=\kappa A(p)^2(\sqrt{1-p^2}-p)$, whose right side strictly decreases while its left side increases.

### Lower bound under the restricted entry and strength assumptions

Before $D$ write $y=m$ in fast time and let $v=-y'\ge0$. Extend the response beyond $D$ along its matching positive exponential for this comparison. Let $p$ be its largest downward speed before $D$. From $y''=uy$ and $|u|\le1$, the squared radius $v^2+y^2$ cannot increase, and $v^2-y^2$ cannot decrease on the positive monotone response. The latter tends to zero on the comparison extension. Therefore
$$
 v\le\min\{p,\sqrt{1-y^2},y\}.
$$
In particular $p\le1/\sqrt2$. The constructed cosine, drift and exponential saturate the envelope. Integrating the reciprocal speed from $1$ to $m(D)\le p$ gives $m(D)\ge A(p)e^{-qD}$. Also $\int_0^D |c m|\,dt=\int_0^D |m''|\,dt\ge q(2p-m(D))$, since the velocity starts at zero, attains magnitude $qp$, and ends at $qm(D)$. The phase budget and Cauchy–Schwarz therefore give early kick at least $q^2(2p-m(D))^2/(4M)$.

For sequences with $V=O(q^2/M)$, normalize the terminal response by $m(D)$ and use fast time at $D$. In $y''=uy+a_{\rm res}$, the squared forcing norm on the full-rate plateau is at most $R V/(q^3m(D)^2)=O(q^{-4})$. Here $A(p)\ge A(1/\sqrt2)>0$ and $M e^{-2qD}=q^3e^{-2L}$. The normalized state begins at $(1,-1)$ and its position is bounded away from zero on a fixed short fast-time interval by bounded coefficients and the small forcing. Thus the terminal kick also gives $m(D)^2=O(e^{-2qD})$. It follows that $m(D)\to0$ and $p$ stays away from zero by the envelope bound.

On each compact fast-time interval the normalized states admit uniformly convergent subsequences and the bounded phases converge weakly against integrable test functions. The forcing tends to zero and the integrated state equation gives a homogeneous limit with the same entry state. The available full-rate plateau tends to infinite duration in fast time. The verification of (2), together with the finite-integral criterion for convergence of the state to zero, gives $\liminf\int y^2\,dx\ge{\cal J}_*$ on that plateau. Combining the early and terminal lower bounds along a subsequence of $p$ proves (4).

## Numerical checks

Independent 75-digit quadrature of the two half-cycle costs gave $a=1.000329448958554$, $r=0.0181492338749684$, and $\mathcal{J}_*=0.499835356890420$. Direct differentiation and evaluation of both value-function branches also checked the minimizing phase sign. With $R=4$ and $\lambda=0$, (4) gives $p\simeq0.6106036368$ and scaled variance $1.6282941852$. At that same $p$, keeping the terminal exponential gives $1.6287077262$. The earlier bounded-window construction gave about $4.03105$ at this offset with its unoptimized early strength. The unrestricted result here is an upper bound on the limiting coefficient.
