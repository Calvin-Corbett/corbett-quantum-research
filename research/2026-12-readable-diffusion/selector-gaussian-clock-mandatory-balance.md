# The exact balance point with mandatory readout strength

At the critical peak phase cap, a fixed readout budget changes the logarithmic noise law. In the Gaussian clock with mandatory total strength $B<R$, write $D=1-B/R$ and $q=\sqrt C$ for the square root of the peak phase-density cap. On the nominal curve $qD=\frac12\log M$, the best scaled variance is
$$
 M V_{\rm opt}\sim \frac{4}{9}\frac{q^2}{(\log q)^2}.
$$
The more general boundary law locates the change of regimes at $qD=\frac12\log M-\frac32\log q$. The mandatory-strength interval can contain the final exponential decay of the harmonic response, which is how the construction attains this rate.

This extends the [critical-scale law](selector-gaussian-clock-critical-phase-control.md) for the continuum question in [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). The measurement model uses independent Gaussian position probes and phase-controlled imprecision–kick correlation. [Caves and Milburn](https://doi.org/10.1103/PhysRevA.36.5543), [Khalili](https://arxiv.org/abs/gr-qc/0607028).

## Boundary law

Use the previous notation on the unit time interval. The strength density obeys $0\le b\le R$ and $\int b=B$ with $0<B<R$ fixed. The phase density obeys $|c|\le q^2$ and $\int c^2/b\le M$. Here $k=m''$ is the harmonic weight density and $m(0)=1$, $m'(0)=m(1)=m'(1)=0$. The residual is $e=k-cm$ and the added harmonic variance is $V=\int[e^2/b+bm^2/4]\,dt$. Define the offset
$$
 L=qD-\tfrac12\log M+\tfrac32\log q.
$$
For $q\to\infty$ and $L=o(q)$,
$$
 \begin{aligned}
  MV_{\rm opt}&\sim q^2/L^2 &&\text{if }L\to+\infty,\\
  V_{\rm opt}&=\Theta\!\left(q^{-1}e^{-2qD}\right)
     &&\text{if }L\text{ is bounded above}.
 \end{aligned}
 \tag{1}
$$
The order constants in the second line can depend on $B,R$ and the bound on $L$. At bounded offsets on both sides, $MV_{\rm opt}$ is of order $q^2$. This determines the order in that window. The [full-rate terminal optimization](selector-gaussian-clock-optimal-terminal-response.md) gives the exact coefficient for decaying entry and a sharper upper bound for the unrestricted problem. The unrestricted leading constant remains open. On the nominal curve $L=\tfrac32\log q$, the first line gives the coefficient $4/9$ above.

## Bounding the times with small response

The two harmonic moments give $|m'|\le K$ with $K=\tfrac12\int|k|$. The [Gaussian vector bound](selector-gaussian-clock-capped-readout-rate.md#lower-bound-with-a-rate-cap) gives $K^2\le(M+B/4)V$. Also $\int|e|\le\sqrt{BV}$. Set
$$
 r(t)=\|(m(t),m'(t)/q)\|,\qquad
 F_e=\sqrt{BV}/q,\qquad \Lambda=\sqrt{8qV/R}.
$$
The scaled state has homogeneous generator of operator norm at most $q$. Backwards propagation gives, for $t\ge s$,
$$
 r(t)\ge e^{-q(t-s)}r(s)-F_e .
 \tag{2}
$$
Set $t_{\max}=D+q^{-1}<1$ at large $q$. The required strength on $[0,t_{\max}]$ is at least $R/q$, since at most $R(1-t_{\max})$ can fit after it. The bound $\int bm^2\le4V$ implies that the times there with $|m|\le\Lambda$ contain at least $R/(2q)$ of strength. Since $b\le R$, this set has length at least $1/(2q)$.

Suppose two of those times $t,t+h$ are within a cell of length $1/(2q)$. As in the [critical-scale proof](selector-gaussian-clock-critical-phase-control.md#an-early-small-response-time), the coefficient of $m'(t)$ in the forward value at $t+h$ is at least $h/2$, regardless of the sign of $c$. The initial-value coefficient is bounded by $\cosh(qh)$ and the forcing coefficient by $\sinh(qh)/q$. It follows that $|m'(t)|/q\le C_0\Lambda/(qh)+C_0F_e$ for a numerical constant $C_0$. If $r\ge A$ throughout that cell with $A$ larger than a fixed multiple of $\Lambda+F_e$, the diameter of its small-response times is at most $C_1\Lambda/(qA)$.

In particular, suppose $r(t)\ge A_*e^{q(t_{\max}-t)}$ on a subinterval ending at $t_{\max}$ and $A_*$ is larger than this multiple. Partition backwards from $t_{\max}$ into cells of length $1/(2q)$ and one possible partial cell. The small-response measure there is at most $C_2\Lambda/(q A_*)$, by summing the geometric series of the cell bounds. A uniform lower bound $A$ on $r$ in a general interval of length $s$ gives the bound $C_3(1+qs)\Lambda/(q A)$ by the same partition.

## Lower bounds on the variance

There is a floor $V\ge c_{B,R}q^{-1}e^{-2qD}$, uniformly in the integrated phase budget at large $q$. In fact (2) with $s=0$ gives $r(t)\ge e^{-qt}-F_e$. If $V\le a q^{-1}e^{-2qD}$ for small fixed $a>0$, then throughout $[0,t_{\max}]$ one has $r(t)\ge \frac12e^{-q t_{\max}} e^{q(t_{\max}-t)}$, with $\Lambda/e^{-q t_{\max}}=O_{B,R}(\sqrt a)$. Choosing $a$ small makes the geometric measure bound less than $1/(2q)$, a contradiction.

For the first line of (1), consider sequences with $MV=O(q^2/L^2)$, the order achieved below. For fixed $\varepsilon>0$ take $s=(1+\varepsilon)L/q$. If $|m(s)|$ stays above a positive constant $\eta$ on a subsequence, (2) gives a lower bound on $r$ in $[s,t_{\max}]$ of the required geometric form, with $A_*=\eta e^{-q(t_{\max}-s)}/2$. Indeed
$$
 \Lambda=O_{B,R}\big(e^{L-qD}/L\big),\qquad
 \frac{e^{-q(t_{\max}-s)}}{\Lambda}
     \ \gtrsim_{B,R}\ L e^{\varepsilon L}.
$$
Here we used $e^{-qD}=q^{3/2}e^{-L}/\sqrt M$. The forcing allowance $F_e$ is smaller than $\Lambda$ by order $q^{-3/2}$. Thus the small-response measure in $[s,t_{\max}]$ is $o(1/q)$. On $[0,s]$, (2) gives $r\ge e^{-qs}-F_e\ge \frac12e^{-qs}$. The measure bound there is $O((1+qs)\Lambda e^{qs}/q)=o(1/q)$ since $L=o(q)$ and $D>0$. The contradiction forces $m(s)=o(1)$. Therefore $1\le Ks+o(1)$ and
$$
 \liminf MV\,L^2/q^2\ge (1+\varepsilon)^{-2}.
$$
Letting $\varepsilon$ tend to zero proves the lower coefficient. This sampling argument allows signed harmonic weights, arbitrary measurable phases within the cap, and readout split among arbitrary measurable sets.

## Attainment when the available drift is positive

Let $L\to+\infty$ with $L=o(q)$. Take a slack $j\to+\infty$ with $j=o(L)$, for example $j=\frac12\log L$, and define
$$
 T=(L-j)/q,\quad \tau=4/(q^2 T),\quad H=T+q^{-1}-\tau/2,
 \quad U=(1+D)/2,\quad P=M-q^4/R .
$$
Use the unnormalized response $m_*=H-t^2/(2\tau)$ through the initial pulse on $[0,\tau]$, followed by linear drift of slope $-1$ to $1/q$ at time $T$. After $T$ use $q^{-1}e^{-q(t-T)}$. At time $U$ start a cutoff of length $q^{-1}$ by multiplying the exponential by $\chi(q(t-U))$, where $\chi(x)=1-3x^2+2x^3$. Set the response to zero thereafter. Then $m=m_*/H$ satisfies all four boundary conditions, so $k=m''$ satisfies the two harmonic moments.

On the initial pulse use $c=-1/(\tau m_*)$ and $b=2/(P\tau m_*^2)$. This obeys the caps since $H\sim T$, $qT\to\infty$, and $M$ grows exponentially in $q$. Use zero strength and phase during the linear drift. From $T$ to $D$ take $c=q^2$, $b=2q^2/(P m_*)$. Its largest strength, at $D$, is $2q^3 e^{q(D-T)}/P=O(q^{3/2}e^j/\sqrt M)=o(1)$. Let $B_0=o(1)$ be the total readout strength before $D$. Use $b=R$ from $D$ to $1-B_0/R$ and zero thereafter, which gives exactly $B$. This interval contains the cutoff at large $q$. Keep $c=q^2$ until the cutoff ends and use zero phase afterwards.

The first two active segments spend at most $P$ in phase cost and contribute $(2-e^{-q(D-T)})/(2PH^2)$ to the variance, all from kicks. The remaining segments spend at most $q^4/R$ in phase, so the full budget holds. The rate-$R$ kick contributes at most
$$
 \frac{R e^{-2q(D-T)}}{8q^3 H^2}
     =\frac{R e^{-2j}}{8MH^2}.
$$
The residual is confined to the cutoff. Its imprecision is $O(q e^{-2q(U-T)}/(R H^2))=o(1/(M H^2))$, since $U-D=(1-D)/2>0$. As $P/M\to1$ and $H\sim L/q$, this attains the first line of (1).

## Attainment in the bounded-offset window

For $L$ bounded above, use the response $m(t)=\cos(qt)$ up to $\pi/(4q)$, followed by $2^{-1/2}\exp[-q(t-\pi/(4q))]$ and the same cutoff at $U$. Use $c=-q^2$ on the cosine, $c=q^2$ on the exponential and cutoff, and zero afterwards. Before $D$ take $b=8 q^3/(M m)$, where $m$ is positive. Its maximum is $O(q^3 e^{qD}/M)=o(1)$. These early probes spend at most $M\sqrt2/8$ of phase budget since the scaled-time integral of $m$ is at most $\sqrt2$. They produce kick variance $O(q^2/M)$. As above, place all remaining strength at rate $R$ starting at $D$, and use the same phase control until the cutoff ends. The final phase cost is at most $q^4/R=o(M)$. The kick on this interval is $O_{B,R}(q^{-1}e^{-2qD})$ and the residual at the cutoff is exponentially smaller. Since $q^2/M=e^{2L}q^{-1}e^{-2qD}$, this proves the second upper bound in (1). When $L\to-\infty$, the same construction makes the early kick negligible against the kick from the mandatory-strength interval.

## Numerical checks

An independent 80-digit calculation checked the two harmonic moments, both resource budgets and the pointwise caps for the continuous schedules with $R=4$, $B=1$. For $L=\frac32\log q$, the ratio $MV L^2/q^2$ at $q=400,3000,20000,10^6$ was $1.14328,1.12016,1.10650,1.08824$, approaching one for the attaining construction. For $L=\frac34\log q$ the same ratios were $1.26731,1.19507,1.16358,1.13109$. In the bounded-offset construction, $q e^{2qD}V$ was approximately $4.03105$ at $L=0$ throughout that sequence. At $L=-\frac12\log q$ the ratios were $1.20969,1.20356,1.20276,1.20262$. These last values check the order of the constructed schedule, with no assertion of an optimal constant in the bounded-offset window.
