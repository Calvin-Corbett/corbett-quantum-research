# Optimizing entry into full-rate readout

The optimal phase switch before full-rate readout is a small precursor pulse. It puts the harmonic response on a slightly steeper slope than pure exponential decay at the instant full-rate readout begins. For a positive nonincreasing approach with zero imprecision residual, this removes the fixed entry-slope assumption from the [previous leading coefficient](selector-gaussian-clock-optimal-terminal-response.md). The normalized terminal cost falls from $0.4998353569$ to $0.4995525008$.

The result concerns the continuum Gaussian clock in [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). It uses independent Gaussian position probes and phase-controlled imprecision–kick correlation. [Caves and Milburn](https://doi.org/10.1103/PhysRevA.36.5543), [Khalili](https://arxiv.org/abs/gr-qc/0607028).

## Free preparation before the plateau

In fast time, write $z=(y,y')$ and $y''=uy$ with $|u|\le1$. Suppose $y>0$ and $y'\le0$ before the full-rate plateau. On the plateau the cost is $\int_0^\infty y^2\,dx$, with optimal value $\Phi(z)$ from the [terminal switching law](selector-gaussian-clock-optimal-terminal-response.md#verification-over-bounded-phase-controls). Define $a>1$, $H(p)$ and $J_0$ as in that proof, so
$$
 H(p)=\operatorname{arctanh}(1/p),\qquad
 2J_0=\pi-\arctan(1/a)+1/a,\qquad 2J_0-H(a)=-1/a.
$$
Then for any duration $T$ of positive nonincreasing preparation starting at $(1,-v)$ with $v\ge0$,
$$
 e^{2T}\Phi(z(T))\ge J_{\rm ent},\qquad
 J_{\rm ent}=\frac{2}{(1+p_{\rm ent})^2},\qquad
 H(p_{\rm ent})=2J_0+\frac{1}{1+p_{\rm ent}} .
 \tag{1}
$$
Here $p_{\rm ent}>a$ is the unique root. Starting from $(1,-1)$, the bound is attained as a limit of preparations with $T\to\infty$. The normalized optimal entry state is $(2/(1+p_{\rm ent}),-2p_{\rm ent}/(1+p_{\rm ent}))$.

To see the lower bound, put $r=\|(y,y')\|$, $w=-y'\ge0$ and $\vartheta=\arctan(w/y)\in[0,\pi/2)$. The phase dynamics give
$$
 \dot\vartheta=\sin^2\vartheta-u\cos^2\vartheta,\qquad
 \ell:=1+\frac{d}{dx}\log r
          =1-(1+u)\sin\vartheta\cos\vartheta .
$$
In $0\le\vartheta\le\pi/4$, the two inequalities
$$
 \ell\ge\dot\vartheta,\qquad
 \ell\ge-\tan(\pi/4-\vartheta)\dot\vartheta
 \tag{2}
$$
follow by minimizing the affine differences in $u$. The first difference is $(1+u)\cos\vartheta(\cos\vartheta-\sin\vartheta)$, and the second vanishes at $u=1$ and is nonnegative at $u=-1$. If the trajectory stays below the diagonal, integrate the first inequality when $\vartheta(T)\ge\vartheta(0)$ and the second otherwise. In the first case use the fact that $\log\sec\vartheta-\vartheta$ decreases on this sector. In the second case use $\sec\vartheta\cos(\pi/4-\vartheta)=(1+\tan\vartheta)/\sqrt2$, which increases. Both yield
$$
 r(T)e^T\ge\sec\vartheta(T).
$$
The terminal cost is then at least $\Phi(1,-\tan\vartheta(T))\ge\Phi(1,-1)$, by the sign of the value-function derivative on slopes in $[-1,0]$.

Once the trajectory reaches $\vartheta=\pi/4$, it cannot return below it: the angular speed is bounded below by $\sin^2\vartheta-\cos^2\vartheta$, which vanishes on the boundary. At the first crossing $r e^x\ge\sqrt2$ by (2). Moreover
$$
 \frac{d}{dx}\left[e^x(y-y')/2\right]=e^x(1-u)y/2\ge0 .
$$
So the weighted stable component is at least one at entry. This holds also if $v\ge1$ at the start. For entry slope $-p$, $p\ge1$, homogeneity reduces the lower bound to minimizing
$$
 G(p)=\frac{4\Phi(1,-p)}{(1+p)^2}.
$$
This decreases through $p=a$ because the terminal value decreases on that part of the negative slope axis. For $p\ge a$ use $\Phi(1,-p)=(p^2-1)(J_0-H(p)/2)+p/2$. The sign of $G'$ is the sign of $2J_0-H(p)+1/(1+p)$. The expression starts negative, increases strictly and has positive limit, so it gives the unique root in (1). At that root $\Phi(1,-p)=1/2$.

For attainment start at $(1,-1)$ and use $u=-1$ for a short duration $h$, followed by $u=+1$ for $T-h$. The ratio of the magnitude of the growing component to the decaying one at entry is $\tan h\,e^{2(T-h)}$. Choose the small solution making this ratio $(p_{\rm ent}-1)/(p_{\rm ent}+1)$. For large $T$, this gives $h\to0$, the response stays positive and decreasing, and its weighted stable component $e^h\cos h$ tends to one. The terminal cost times $e^{2T}$ therefore tends to $J_{\rm ent}$.

## Leading coefficient with variable entry slope

Keep the mandatory readout budget $0<B<R$, $D=1-B/R$, and offset $L=qD-\frac12\log M+\frac32\log q\to\lambda\in\mathbb R$. Consider schedules with positive nonincreasing $m$ and zero imprecision residual before $D$, and an interval $[D,D+\alpha]$ of full-rate readout for any fixed $0<\alpha<1-D$. The slope at $D$ is free. With
$$
 A(p)=p\exp\!\left(\arcsin p+\frac{\sqrt{1-p^2}}p-1\right),
$$
the exact coefficient in this class is
$$
 \lim \frac{M V_{\rm class}}{q^2}
 =\min_{0<p\le1/\sqrt2}
     \left[p^2+\frac{R}{4} e^{-2\lambda} A(p)^2 J_{\rm ent}\right].
 \tag{3}
$$
The same construction gives an upper bound over unrestricted schedules. The [readout placement result](selector-gaussian-clock-readout-placement.md) removes the placement and zero-residual assumptions when all terminal excursions stay within the entry amplitude. The general optimum with arbitrary response amplitudes and signs remains open.

### Construction

Use the [cosine, drift and exponential launch](selector-gaussian-clock-optimal-terminal-response.md#upper-construction) at initial maximum downward speed $p$ in fast time. It gives the unperturbed response $A(p)e^{-qt}$ after the drift. Apply the precursor from (1) starting at $D-T_q/q$ with $T_q=\log q$. During the precursor and final approach up to $D$, the response stays positive and decreasing. The precursor starts when the unperturbed response is $O(qe^{-qD})$. Hence the phase-weighted mass $S=\int_0^D|cm|\,dt$ is $q(2p+o(1))$ by total variation of the velocity. At $D$ the scaled state $e^{qD}(m,m'/q)$ tends to $A(p)$ times the optimal entry state in (1).

Put $P=M-q^4/R$ and $b=S|c|/(P m)$ before $D$, with zero strength where the phase is zero. This spends $P$ in phase and contributes $S^2/(4P)$ in kick variance. The largest strength is $O(q^3 e^{qD}/M)=o(1)$, since the decreasing response at entry is asymptotic to a positive multiple of $e^{-qD}$. If this early strength has total $B_0$, spend the rest at rate $R$ from $D$ to $1-B_0/R$. Starting at $D$, use the exact optimal terminal controller for the entry state. It reaches a zero crossing after a bounded fast-time interval and its subsequent cycles contract. Cut off its exponentially small response smoothly in one fast-time unit around $t=(1+D)/2$, leaving phase and response zero afterwards. This obeys the phase cap and the extra $q^4/R$ phase budget. The endpoint conditions give the exact harmonic moments, and the cutoff imprecision is $o(q^2/M)$. The terminal kick is $R/(4q)$ times $\Phi(m(D),m'(D)/q)+o(q^2/M)$. This proves the upper bound in (3).

### Lower bound within the class

By the construction, it suffices to consider sequences with $V=O(q^2/M)$. The unforced state before $D$ has norm at least $e^{-qD}$ at $D$, since the homogeneous generator has operator norm at most one in fast time. On the full-rate plateau normalize the state by its entry norm. The squared $L^2$ norm of the resulting forcing is bounded by $RV/(q^3 e^{-2qD})=O(q^{-4})$. The state starts with unit norm, and its position has a squared integral bounded below on the first unit of fast time. This follows by writing the state response as its affine initial data plus the double integral of the controlled acceleration and forcing. The affine part has norm bounded below and the acceleration contribution is bounded by a constant times the position and forcing norms on that interval. The full-rate kick therefore gives entry norm $O(e^{-qD})$.

Let $y(x)=m(x/q)$ before $D$, $v=-y'\ge0$, and $p_q$ its maximum. Because $v^2+y^2$ cannot increase, and $v^2-y^2$ cannot decrease in this class,
$$
 v\le\min\{p_q,\sqrt{1-y^2},\sqrt{y^2+\delta_q}\},\qquad
 \delta_q=O(e^{-2qD}),\quad \delta_q\ge0 .
$$
Any subsequential limit $p$ of $p_q$ satisfies $p\le1/\sqrt2$. Also $p>0$. Indeed $m$ crosses $1/2$ at some fast time $x_{1/2}$, and propagating its state norm to $D$ gives $r(D)\ge\frac12 e^{-qD+x_{1/2}}$. The upper bound on the entry norm forces $x_{1/2}$ to remain bounded, so $p_q\ge1/(2x_{1/2})$.

Fix $0<\eta<p$ and let $x_\eta$ be its first crossing time. Integration of the reciprocal speed envelope, followed by a lower limit in $q$, gives $\liminf\eta e^{x_\eta}\ge A(p)$. Indeed the limiting envelope is attained by the cosine, drift and exponential trajectory, and the integral starts at $1$ and ends below $p$. Apply (1) from this time to $D$, after dividing the response by $\eta$. It gives $\liminf\Phi(e^{qD}(m(D),m'(D)/q))\ge A(p)^2 J_{\rm ent}$.

The early kick is at least $q^2(2p_q-v(qD))^2/(4M)$ by Cauchy–Schwarz applied to phase cost and kick, since $\int_0^D|cm|=\int_0^D|m''|$. The final scaled velocity before the plateau is $O(e^{-qD})$. For the terminal lower bound, use the full-rate plateau in fast time with the response rescaled by $e^{qD}$. On finite intervals, the state converges along subsequences and the controls converge weakly against integrable test functions. The rescaled forcing tends to zero, so the limit obeys the homogeneous equation, with the same limiting entry state. The plateau duration in fast units tends to infinity. The terminal value-function bound then gives its kick-cost lower bound by $\Phi$ of that limiting state. A limit of infinite cost already satisfies the bound. Adding the early and late contributions gives (3).

## Numerical checks

An independent 85-digit calculation gave $p_{\rm ent}=1.000895599515016$ and $J_{\rm ent}=0.4995525008499367$. Exact propagation of the preparation pulse and final approach yielded weighted costs $0.4996130317827$, $0.4995526508685$ and $0.4995525009003$ at preparation lengths $1,4,8$, approaching (1). For $R=4$ and $\lambda=0$, scalar minimization in (3) gives $p=0.610567469327649$ and coefficient $1.627583711326478$, compared with $1.628294185178655$ with entry fixed on the decaying branch.
