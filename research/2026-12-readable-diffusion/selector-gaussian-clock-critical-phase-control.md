# The critical phase-control limit of the continuum clock

When the peak phase cap is $C\sim\gamma^2(\log M)^2$, the response needs a time interval of length $1/(2\gamma)$ to become small enough for a variance of order $1/M$. If the detector must also use total readout strength $B$ at rate at most $R$, it needs an additional interval of length $B/R$. The exact leading noise coefficient is the inverse square of the drift time left after both requirements.

This extends the [peak phase cap](selector-gaussian-clock-peak-phase-cap.md) and the [hard readout-rate cap](selector-gaussian-clock-capped-readout-rate.md) for the continuum question in [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). The model is the normalized free-drift momentum harmonic for independent Gaussian position probes with phase-controlled imprecision–kick correlation. [Caves and Milburn](https://doi.org/10.1103/PhysRevA.36.5543), [Khalili](https://arxiv.org/abs/gr-qc/0607028).

## Critical-scale laws

Use the previous notation. The densities obey $0\le b\le R$, $|c|\le C$, $\int c^2/b\le M$, and either $\int b\le B$ or $\int b=B$, with $B,R>0$ fixed. Set
$$
 q=\sqrt C,\qquad \frac{q}{\log M}\longrightarrow\gamma\in(0,\infty),\qquad
 D=\begin{cases}1 & \int b\le B,\\ 1-B/R & \int b=B,\quad 0<B<R.\end{cases}
$$
The response $m$ has $m(0)=1$, $m'(0)=m(1)=m'(1)=0$, and $k=m''$. With $e=k-cm$, the variance is $V=\int_0^1[e^2/b+bm^2/4]\,dt$. Write $V_{\rm opt}$ for the infimum subject to the indicated budgets. Then
$$
 \lim_{M\to\infty} M V_{\rm opt}
 =\begin{cases}
      (D-1/(2\gamma))^{-2},&2\gamma D>1,\\
      +\infty,&2\gamma D\le1 .
   \end{cases}
 \tag{1}
$$
In either case,
$$
 \lim_{M\to\infty}\frac{\log V_{\rm opt}}{\log M}
   =-\min\{1,2\gamma D\}.
 \tag{2}
$$
For example, at $\gamma=1$ the leading coefficient is $4$ with an upper readout budget and $16$ with a mandatory budget $B=R/4$. These are variance bounds for the specified harmonic.

## An early small-response time

For any feasible schedule $\int|e|\le\sqrt{BV}$. The two moments also give $|m'|\le K$, where $K=\frac12\int|k|$, and the [Gaussian vector bound](selector-gaussian-clock-capped-readout-rate.md#lower-bound-with-a-rate-cap) gives $K^2\le(M+B/4)V$. The scaled state $z=(m,m'/q)$ propagates with homogeneous generator of operator norm at most $q$ and forcing $(0,e/q)$. Backwards from time $t$ to $s\le t$ this gives
$$
 \|z(s)\|\le e^{q(t-s)}\left(\|z(t)\|+q^{-1}\sqrt{BV}\right).
 \tag{3}
$$
With an upper strength budget, use $z(1)=0$.

With mandatory strength, fix $\varepsilon\in(0,1-D)$. The strength received by $D+\varepsilon$ is at least $R\varepsilon$. By $\int bm^2\le4V$, the set in this interval with $|m|\le A_\varepsilon\sqrt V$ has at least $R\varepsilon/2$ of strength for a sufficiently large fixed $A_\varepsilon$. Its length is at least $\varepsilon/2$. Partition $[0,D+\varepsilon]$ into equal cells of length at most $1/(2q)$. Some cell has good-set length at least $c_\varepsilon/q$. Choose two good times $t,t+h$ in it with $c_\varepsilon'/q\le h\le1/(2q)$.

In the time-$h$ forward response, the coefficient multiplying $m'(t)$ differs from $h$ by at most $\sinh(qh)/q-h$. This follows by iterating the Volterra equation starting with the response $h$ to a unit initial derivative. The coefficient is therefore at least $h/2$. The coefficient on $m(t)$ is bounded by $\cosh(qh)$, and the forcing contribution is bounded by $\sinh(qh)\int|e|/q$. Since both chosen values of $m$ are $O_\varepsilon(\sqrt V)$, this gives $|m'(t)|=O_\varepsilon(q\sqrt V)$. Consequently a time $t\le D+\varepsilon$ has $\|z(t)\|=O_\varepsilon(\sqrt V)$. This sample does not rely on the strength being confined to a single terminal interval.

Applying (3) at zero proves $V\ge c_\varepsilon e^{-2q(D+\varepsilon)}$ in the mandatory case and the same exponential order with $\varepsilon=0$ for the upper budget. Together with $V\ge1/(M+B/4)$ and then $\varepsilon\downarrow0$, this gives the lower exponent in (2).

For (1), consider any sequence with $MV$ bounded. For any fixed $s>\max\{0,D-1/(2\gamma)\}$ choose $\varepsilon$ small enough that $\gamma(D+\varepsilon-s)<1/2$. If the small-response time $t$ is at least $s$, (3) gives $m(s)=o(1)$, and $1\le Ks+o(1)$. If the sample is earlier than $s$, $1\le Kt+|m(t)|\le Ks+o(1)$ gives the same conclusion. The vector bound then gives $\liminf MV\ge s^{-2}$. Sending $s$ to $D-1/(2\gamma)$ from above proves the finite lower coefficient. Sending $s$ to zero when $2\gamma D\le1$ rules out any bounded sequence of $MV$.

## A schedule attaining the finite coefficient

Let $T_*=D-1/(2\gamma)>0$. Set
$$
 \ell=\frac{\frac12\log M+\log q}{q},\qquad
 \tau=\frac{4}{T_*q^2},\qquad
 T=D-\ell-q^{-1},\qquad
 H=T-\tau/2+q^{-1},\qquad P=M-q^3/R.
$$
Define the unnormalized response $m_*$ by $H-t^2/(2\tau)$ on $[0,\tau]$, followed by linear drift of slope $-1$ to value $1/q$ at $T$. Use $q^{-1}e^{-q(t-T)}$ on $[T,T+\ell]$. On $[T+\ell,D]$ multiply this exponential by $\chi(q(t-T-\ell))$ with $\chi(x)=1-3x^2+2x^3$. Set $m_*=0$ after $D$. With $m=m_*/H$ and $k=m''$, both moments hold exactly since the pieces match in value and first derivative.

Use $c=-1/(\tau m_*)$ and $b=2/(P\tau m_*^2)$ on the initial pulse. This obeys the two pointwise caps at large $M$ since $H\to T_*$ and $q=O(\log M)$. Use zero strength and phase during drift. On the exponential use $c=q^2$, $b=2q^2/(P m_*)$. The largest such strength is $2q^3e^{q\ell}/P=O(q^4/\sqrt M)$ and is below $R$. On the cutoff interval use $b=R$, $c=q^2$. The active strength tends to zero. If the budget is mandatory, assign the remaining strength at rate $R$ after time $D$. This fits in the interval of length $B/R$, where $m=k=c=0$ and no noise is added to the harmonic.

The initial and exponential segments spend $P/2$ and $P(1-e^{-q\ell})/2$ in phase cost. The cutoff spends $q^3/R$, so the total is at most $M$. The first two active segments contribute $(2-e^{-q\ell})/(2H^2)$ in $PV$, all from kicks. The residual is confined to the cutoff and is $O(q e^{-q\ell})$ there. Its contribution in $MV$ is $O(Mq e^{-2q\ell}/R)=o(1)$. The cutoff kick also tends to zero in $MV$, since it is $O(MR q^{-3}e^{-2q\ell})$. Thus $MV\to T_*^{-2}$.

## Below the finite-coefficient regime

The [peak-only construction](selector-gaussian-clock-peak-phase-cap.md#sharp-noise-floor-at-fixed-peak-control) can be run on any fixed active interval of length $d\le D$. In scaled time it starts with a rotation of length $\pi/4$ at $c=-q^2$, proceeds with $c=q^2$ along the decaying solution, and uses its minimum-energy terminal forcing in a final window of scaled length $\log(qd)$. The resulting imprecision is asymptotic to $(4e^{\pi/2}/R)q^3e^{-2qd}$. Use $b=e^{-2qd}$ before the terminal window and $b=R$ in that window. The earlier kick is $O(e^{-2qd}/q)$, since the squared response has integral $O(1/q)$. The final kick is negligible by the backwards state bound in the peak-only proof. The phase cost is $O(q^4e^{2qd})$, which is $o(M)$ for $2\gamma d<1$. The active strength tends to zero. In the mandatory case, remaining strength fits after $d$ because $d\le D$.

For $2\gamma D<1$, use $d=D$ to attain the exponent in (2). At $2\gamma D=1$, take any fixed $d<D$ and then send $d$ up to $D$, which still gives exponent $-1$. Equation (1) shows why the exponent alone does not determine the leading noise at that boundary. The [mandatory readout balance law](selector-gaussian-clock-mandatory-balance.md) gives the nominal-threshold asymptotic and the adjacent offset regimes when the full strength must be spent.

### Exact noise at the nominal threshold with an upper strength budget

For the upper budget ($D=1$), a change of strength in the same peak-only schedule gives the full asymptotic on the nominal curve $q=\frac12\log M$. More generally, if $q\to\infty$ and $e^{2q}=o(Mq)$, then
$$
 V_{\rm opt}\sim \frac{4e^{\pi/2}}{R}q^3 e^{-2q}.
 \tag{4}
$$
The lower bound is the peak-only floor. To attain it under the integrated phase budget, before the final window use $b=8q^3/(M m)$ and retain the same homogeneous phase control. The homogeneous response is positive there. Its integral in scaled time is less than $\sqrt2$, so this part of the phase cost is at most $M\sqrt2/8$. The peak strength on this part is $O(q^2e^q/M)=o(1)$ using $e^{2q}=o(Mq)$. The final window still uses $b=R$, with phase cost $O(q^3\log q)=o(M)$. Total strength is $o(1)$. The extra early kick is $O(q^2/M)=o(q^3e^{-2q})$. This achieves (4), including $MV_{\rm opt}\sim (4e^{\pi/2}/R)(\frac12\log M)^3$ on the nominal threshold curve.

## Numerical checks

An independent 85-digit calculation checked the harmonic moments, both resource budgets, and the pointwise caps on the continuous schedules. With $R=4$, $\log M=2000$ and $\gamma=1$, the scaled variances were $4.08070$ for the upper budget and $16.57593$ for mandatory $B=R/4$, approaching $4$ and $16$. With $\gamma=1.5$, mandatory $B=0.4R$, the result was $14.41266$ against the limit $14.06250$. The imprecision was evaluated directly from the cutoff residual to avoid subtracting the cancelling phase and harmonic terms at exponentially large $M$. For the upper budget on $q=\frac12\log M$, the independent terminal-forcing calculation gave $MRV/q^3=19.961355,19.325168,19.256921$ for $\log M=100,500,2000$, approaching $4e^{\pi/2}=19.241910$.
