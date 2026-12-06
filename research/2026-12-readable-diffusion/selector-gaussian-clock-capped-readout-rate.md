# A hard readout-rate cap for the continuum clock

A detector with a fixed maximum strength per unit time cannot attain the unrestricted clock's large-kick noise rate. When total strength is an upper budget, the sharp excess in the scaled variance is $(MR)^{-1/4}\log M$, where $R$ is the rate cap. When the detector must spend a fixed strength $B<R$ during the unit interval, the leading coefficient of $1/M$ becomes $(1-B/R)^{-2}$. At $B=R$ the variance itself falls only as $M^{-1/3}$.

This extends the [unrestricted continuum bound](selector-gaussian-clock-continuum-large-kick.md) for the continuum question in [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). The model uses independent Gaussian position measurements with phase-controlled imprecision–kick correlation. Time-varying sensitivity in continuous monitoring has also been studied for estimating classical forces. The bounds here concern the free-drift momentum harmonic and its separate phase and strength constraints. [Caves and Milburn](https://doi.org/10.1103/PhysRevA.36.5543), [Khalili](https://arxiv.org/abs/gr-qc/0607028), [Verstraete, Doherty and Mabuchi](https://doi.org/10.1103/PhysRevA.64.032111).

## Model and bounds

Normalize the available interval and target momentum displacement to one. Write $b(t)$, $c(t)$, and $k(t)$ for the readout-strength, phase, and harmonic-weight densities. Use $0\le b\le R$ and set $c=k=0$ where $b=0$. Impose $\int k=0$, $\int t k(t)\,dt=1$, and $\int c^2/b\le M$. Then
$$
 m(t)=\int_t^1(x-t)k(x)\,dx,\qquad
 V=\int_0^1\left[\frac{(k-cm)^2}{b}+\frac{bm^2}{4}\right]dt ,
$$
with a zero integrand where $b=0$. Finite-variance schedules considered here have integrable weight density. For positive $B,R$ fixed, let $V_{\le B}$ and $V_{=B}$ be the infima under $\int b\le B$ and $\int b=B$, respectively. As $M\to\infty$,
$$
 \begin{aligned}
 M V_{\le B}-1 &= \Theta_{B,R}\!\left((MR)^{-1/4}\log M\right),\\
 \lim M V_{=B}&=(1-B/R)^{-2} &&(0<B<R),\\
 V_{=R} &=\Theta_R(M^{-1/3}).
 \end{aligned}
 \tag{1}
$$
The mandatory budget is feasible only for $B\le R$. The variance here is for a single momentum harmonic of the readout in this Gaussian model. The [peak phase-cap result](selector-gaussian-clock-peak-phase-cap.md) adds a bound on the instantaneous phase density for the upper strength budget.

## Lower bound with a rate cap

Use $e=k-cm$, $f=c^2/(Mb)$, $K=\tfrac12\int|k|$, and $E=(M+B/4)V-1+M^{-1}$. The [unrestricted proof](selector-gaussian-clock-continuum-large-kick.md#bounds-uniform-in-the-probe-count) applies to the two vectors in $L^2(dt)$ and gives
$$
 K^2\le (M+B/4)V,\qquad
 \int|e|\le C_B\sqrt{E/M},\qquad
 \int_S f\le C_B\left(\int_S |k|+E\right).
 \tag{2}
$$
The positive mass is $K\ge1$, and its mean distance from time $1$, weighted by the positive density, is at most $K-1$. Thus if $E\le s$ with $s$ small, at least half the positive mass lies in $[1-4s,1]$. By continuity of the absolute mass integral, choose a terminal interval $S$ in that window with $\int_S|k|=s$. Its phase magnitude obeys
$$
 A=\int_S |c|\le\sqrt{M\int_S b\int_S f}\le C_B\sqrt{MR}\,s.
$$
On any terminal interval of length $\ell$ the same ordered-chain expansion as in the finite-probe proof gives
$$
 \int_S |k|\le \left(\int_S|e|\right)
       \sum_{p\ge0}\frac{(A\ell)^p}{(p!)^2}
       \le C_B\sqrt{E/M}\exp(2\sqrt{A\ell}).
 \tag{3}
$$
For a fixed final time in each chain, the ordered integral of the preceding $p$ phase magnitudes is at most $A^p/p!$, and the product of the $p$ gaps is at most $\ell^p/p!$. Iteration leaves a remainder bounded by $\int_S|k|$ times a term tending to zero with the iteration order. This proves (3) directly for densities.

For $s=a(MR)^{-1/4}\log M$ with small fixed $a>0$, the exponent in (3) is at most $C_B (MR)^{1/4}s\le(\log M)/8$. This would give $\int_S|k|\le C_B\sqrt{s/M}\,M^{1/8}=o(s)$, contradicting the choice of $S$. Thus $E$ is at least of order $(MR)^{-1/4}\log M$. The difference between $E$ and $MV-1$ is $O_B(1/M)$ when $MV$ is bounded. This proves the first lower bound in (1). The changed power comes from $\int_S b\le R\ell$ on the short interval through which any nearly noiseless weight profile must grow.

## Continuous schedule at the capped rate

Use a design parameter $P$ with $P/M\to1$, and set
$$
 q=(PR)^{1/4},\quad \tau=2/(PR),\quad a=(24/(PR))^{1/3},
 \quad d=2/q-a,\quad L=(\log P)/q,\quad T=1-d-L-q^{-1}.
$$
Let $H=T-\tau/2+a/2$. Define an unnormalized response $m_*$ by the following pieces, in time order.

| Interval | Response |
| --- | --- |
| $[0,\tau]$ | $H-t^2/(2\tau)$ |
| $[\tau,T]$ | $T+a/2-t$ |
| $[T,T+d]$ | $12/[PR(a+t-T)^2]$ |
| $[T+d,T+d+L]$ | $(3/q^2)e^{-qx}$, with $x=t-T-d$ |
| $[T+d+L,1]$ | $(3/q^2)e^{-qx}\chi(q(x-L))$, with $\chi(z)=1-3z^2+2z^3$ |

The pieces have matching values and first derivatives. The initial value is $H$, the final value is zero, and both endpoint derivatives vanish. Set $m=m_*/H$ and $k=m''$. Integration by parts gives both harmonic moments and recovers $m$ from the tail integral. Take $b=R$ on the initial segment and from $T$ onwards, and zero in the linear drift interval. Choose $c=m_*''/m_*$ on the initial and inverse-square segments, $c=q^2$ on the exponential and cutoff segments, and zero in the drift.

The initial component of the phase cost divided by $P$ is $1/2+O_R(L)$ since $H=1-O_R(L)$ and $\tau=2/(PR)$. On the inverse-square segment, $m_*''=PRm_*^2/2$, so the phase cost divided by $P$ is half the increase in slope, $(1-3/q)/2$. The final two segments spend $L+1/q$ of the phase fraction. Thus the whole phase cost is at most $P(1+C_R L)$ for a fixed constant $C_R$. Taking $P=M(1-C_R'(MR)^{-1/4}\log M)$ with a sufficiently large constant $C_R'$ enforces the phase budget. The strength used is $R(\tau+d+L+q^{-1})=O_R(L)$ and falls below any fixed positive upper budget.

In $PV$, the initial kick is $1/2+O_R(\tau)$, the inverse-square kick is $(1-3/q)/(2H^2)=1/2+O_R(L)$, and the remaining kick is $O_R(q^{-1})$. The residual $k-cm$ vanishes except on the cutoff, where it is $O_R(P^{-1})$ on a time interval of length $q^{-1}$. Hence $PV=1+O_R(L)$ and the chosen $P$ gives the first upper bound in (1).

## Mandatory total strength

From the tail formula and $\int k=0$, $|m'|\le K$ and $m(0)=1$. Therefore $m(t)^2\ge(1-Kt)_+^2$. The latter function decreases with time, so its integral against $b$ is minimized by putting the required mass $B$ at density $R$ on $[T_*,1]$, with $T_*=1-B/R$. This follows by comparing the difference of the two strengths on either side of $T_*$ against the value of the decreasing function at $T_*$. The variance satisfies the two finite-budget inequalities
$$
 V\ge \frac{K^2}{M+B/4},\qquad
 V\ge \frac{R}{12K}(1-KT_*)_+^3 .
 \tag{4}
$$
If $T_*>0$, a sequence with bounded $MV$ has bounded $K$ by the first bound, and the second forces $K\ge T_*^{-1}-O_{B,R}(M^{-1/3})$. This proves $\liminf MV\ge T_*^{-2}$.

For attainment, run the capped construction on $[0,T_*]$. To rescale, use its normalized time $x=t/T_*$ with design cap $\widetilde R=R T_*^2$ and phase budget $\widetilde M=M T_*$. Divide the normalized densities $\widetilde b,\widetilde c,\widetilde k$ by $T_*^2$ when converting to physical time. The two moments remain exact, $b\le R$, and the phase budget scales by $1/T_*$. The harmonic variance also scales by $1/T_*$. The active strength tends to zero. Assign the remaining strength at rate $R$ in the final interval of length $B/R$, after the harmonic weights have stopped. There $m=k=c=0$, so this strength contributes zero to the harmonic variance. This yields $MV=T_*^{-2}+O_{B,R}(M^{-1/4}\log M)$ for the constructed family and proves the second result of (1).

If $B=R$, (4) gives
$$
 V\ge (R/12)^{2/3}(M+R/4)^{-1/3}.
$$
For the upper bound, set $b=R$ throughout, $h=(4/(RM))^{1/3}$, and $g(x)=(1+2x)/(1+x)^2$. Before time $1/2$ set $m(t)=g(t/h)$, and after that multiply by $\chi(2t-1)$. The resulting response has the four required boundary values and derivatives. Use $k=m''$ and $c(t)=h^{-2}g''(t/h)/g(t/h)$ throughout. Since $|g''/g|\le 2/(1+x)^2$, the phase cost is at most $4/(3R h^3)\le M$. The kick variance is $O_R(h)$ by square integrability of $g$. The residual is confined to the final half interval, where it is $O(h)$ because both $g(t/h)$ and its time derivative are $O(h)$. Its variance is $O_R(h^2)$. This proves the final upper bound.

## Numerical checks

An independent 75-digit quadrature checked both harmonic moments and evaluated the phase and variance integrals on each piece. With $R=4$ and design $P=10^{12},10^{24},10^{42}$, $(M_{\rm used}V-1)/L$ was $3.2753586,3.0915581,3.0529691$, with $M_{\rm used}$ the actual integrated phase cost. Rescaling and filling the unused mandatory strength at $B=2$ gave $M_{\rm used}V$ of $4.3672555,4.0006834,4.0000000$, approaching $(1-B/R)^{-2}=4$. The full-rate $B=R=4$ schedule used less than one tenth of its phase budget and gave $M^{1/3}V$ of $2.3519311$ and $2.3333352$ at $M=10^{12}$ and $10^{24}$.
