# Peak phase control in the continuum clock

A cap on the instantaneous phase control adds an independent condition to the large-kick clock limit. With readout-rate cap $R$, peak phase-density cap $C$, and integrated phase budget $M$, the optimal scaled variance $MV$ can tend to one exactly when $C/(\log M)^2$ tends to infinity. In that regime the sharp excess-noise order is the larger of the readout-rate and peak-phase corrections. A fixed $C$ leaves a positive noise floor even when the integrated budget is arbitrarily large.

This extends the [hard readout-rate cap](selector-gaussian-clock-capped-readout-rate.md) for the continuum question in [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). The model uses independent Gaussian position measurements and phase-controlled imprecision–kick correlation. [Caves and Milburn](https://doi.org/10.1103/PhysRevA.36.5543), [Khalili](https://arxiv.org/abs/gr-qc/0607028).

## Model and threshold

On the normalized unit time interval, let $b,c,k$ denote the readout-strength, phase and harmonic-weight densities. Impose $0\le b\le R$, $\int b\le B$, $|c|\le C$, and $\int c^2/b\le M$, with $c=k=0$ where $b=0$. The two harmonic moments are $\int k=0$ and $\int t k(t)\,dt=1$. The response $m(t)=\int_t^1(x-t)k(x)\,dx$ satisfies
$$
 m(0)=1,\quad m'(0)=0,\qquad m(1)=m'(1)=0,\qquad m''=k.
$$
The added variance is $V=\int[(k-cm)^2/b+bm^2/4]\,dt$. Let $V(B,R,M,C)$ be its infimum. Here $B,R>0$ are fixed and unused total strength is allowed. The pointwise cap is on $c$ itself, with the convention above for a density in physical time.

As $M\to\infty$, one has $MV(B,R,M,C(M))\to1$ if and only if $C(M)/(\log M)^2\to\infty$. In this regime,
$$
 MV(B,R,M,C)-1
  =\Theta_{B,R}\!\left(
      \log M\,\max\{(MR)^{-1/4},\,C^{-1/2}\}\right).
 \tag{1}
$$
This result concerns the momentum harmonic of the record in the stated Gaussian model. The [critical phase-control law](selector-gaussian-clock-critical-phase-control.md) gives the leading coefficient and the variance exponent when $C$ is proportional to $(\log M)^2$.

### Lower bound

Use the notation of the [readout cap proof](selector-gaussian-clock-capped-readout-rate.md#lower-bound-with-a-rate-cap). In particular $E=(M+B/4)V-1+M^{-1}$, $e=k-cm$, and $\int|e|\le C_B\sqrt{E/M}$. Here $C_B$ denotes a constant independent of the peak cap $C$. When $E\le s$ and $s$ is small, the terminal interval of length $4s$ contains at least half the positive harmonic mass. Choose a terminal subinterval $S$ of length $\ell\le4s$ on which $\int_S|k|=s$. By the ordered tail expansion,
$$
 s\le C_B\sqrt{s/M}\exp(2\sqrt{A\ell}),\qquad A=\int_S|c|.
 \tag{2}
$$
The rate cap gives $2\sqrt{A\ell}\le C_B(MR)^{1/4}s$. The peak cap also gives $A\le C\ell$ and hence $2\sqrt{A\ell}\le8\sqrt C\,s$.

When $C^{-1/2}\ge (MR)^{-1/4}$ and $C/(\log M)^2\to\infty$, choose $s=a\log M/\sqrt C$ with small fixed $a>0$. Then $s\to0$, $s\ge a(MR)^{-1/4}\log M$, and the right side of (2) is $o(s)$ by choosing $8a\le1/8$. This rules out $E\le s$. For $C^{-1/2}<(MR)^{-1/4}$ the readout-rate bound already gives the larger order. If instead $C/(\log M)^2$ is bounded along a subsequence, take a fixed sufficiently small $s>0$ so $8\sqrt C\,s\le(\log M)/8$ along it. Equation (2) again rules out $E\le s$. This proves necessity in the threshold statement. The difference between $E$ and $MV-1$ is $O_B(1/M)$ whenever $MV$ is bounded.

### Attaining schedule

Let $\delta=\log M\max\{(MR)^{-1/4},C^{-1/2}\}=o(1)$. Use a design parameter $P=M(1-d_0\delta)$ with a fixed sufficiently large $d_0$. Define
$$
 q=\min\{(PR)^{1/4},\sqrt{C/2}\},\qquad
 \tau=\max\{2/(PR),2/C\},\qquad L=(\log P)/q.
$$
Between the early pulse and the terminal exponential, the unnormalized response $m_*$ has a decreasing positive segment solving
$$
 m_*''=F(m_*),\qquad F(u)=\min\{PRu^2/2,\,Cu\}.
$$
Use the positive slope magnitude $p(u)=\sqrt{2\int_0^u F(v)\,dv}$, and follow $m_*'=-p(m_*)$ from $u_a$ with $p(u_a)=1$ to $u_q=3q^2/(PR)$ with $p(u_q)=q u_q$. Indeed $u_q\le 3C/(2PR)<u_c=2C/(PR)$. At $u_q$, $p(u_q)\le3/q=o(1)$. Below $u_c$, $p(u)=\sqrt{PR/3}\,u^{3/2}$. Above $u_c$, $p(u)=\sqrt C\sqrt{u^2-u_c^2/3}$. These expressions give
$$
 u_a=O\big(\max\{(PR)^{-1/3},C^{-1/2}\}\big),\qquad
 D:=\int_{u_q}^{u_a}\frac{du}{p(u)}
       =O\big(q^{-1}+(\log P)/\sqrt C\big).
$$
The low part of the integral is at most $2/q$. On the high part $p(u)\ge\sqrt{2C/3}\,u$, and the ratio of its upper and lower endpoints is $O_R(P)$ since $C$ eventually exceeds one and $u_a=o(1)$.

Start this segment at $T=1-D-L-1/q$. For $0\le t\le\tau$ take $m_*(t)=H-t^2/(2\tau)$ with $H=T-\tau/2+u_a$. From $\tau$ to $T$ use linear drift of slope $-1$ arriving at $u_a$. After the positive segment, put $m_*=u_q e^{-qx}$ with elapsed time $x$ from its end. On the last length $1/q$ multiply this exponential by $\chi(q(x-L))$, where $\chi(z)=1-3z^2+2z^3$. The values and first derivatives match. Since $H=1+O_{B,R}(\delta)$, $m=m_*/H$ and $k=m''$ give the four boundary conditions and hence both exact moments.

On the initial pulse take $c=-1/(\tau m_*)$ and $b=2/(P\tau)$. For large $M$, $m_*>1/2$ there, so $|c|\le C$ and $b\le R$. Use zero strength and phase in the drift. On the positive segment set $c=F(m_*)/m_*$ and $b=2c/(P m_*)$, so both caps hold. On the exponential and cutoff take $b=R$, $c=q^2$. The initial phase cost divided by $P$ is $1/2+O_{B,R}(\delta)$. The positive segment spends $(1-q u_q)/2$ of the phase fraction by integrating $m_*''/2$. The exponential and cutoff spend at most $L+1/q$, since $q^4/(PR)\le1$. Thus a sufficiently large $d_0$ enforces the phase budget. Strength used is at most $2/P+R(D+L+1/q)=o(1)$.

In $PV$, the initial and positive segments contribute $1/2+O(\tau)$ and $(1-q u_q)/(2H^2)$, respectively. The scaled kick contribution of the final exponential and cutoff is $O(q^3/(PR))=O(1/q)$. The residual $k-cm$ vanishes except on the cutoff, where it is $O(P^{-1})$ because $q^2u_q=3q^4/(PR)\le3$ and $e^{-qL}=1/P$. Thus $PV=1+O_{B,R}(\delta)$ and $M/P=1+O_{B,R}(\delta)$. This proves the upper bound and sufficiency in (1).

## Sharp noise floor at fixed peak control

First take $M\to\infty$ with $C$ fixed, denoting the resulting infimum by $V^{\rm peak}(B,R,C)$. It is positive for every finite $C>0$. Its large-$C$ law has an explicit coefficient:
$$
 V^{\rm peak}(B,R,C)\sim
 \frac{4e^{\pi/2}}{R}\,C^{3/2}e^{-2\sqrt C}.
 \tag{3}
$$
This is a successive limit. Equation (1) treats the separate joint limit with a finite integrated budget at each $M$.

Put $q=\sqrt C$ and use the scaled time $x=qt$, $y(x)=m(x/q)$, $u(x)=c(x/q)/q^2$, and $a(x)=e(x/q)/q^2$. Then $y''=uy+a$, $|u|\le1$, with state $z=(y,y')$ going from $(1,0)$ to $(0,0)$ on $[0,q]$. Primes in this part refer to $x$. The imprecision is at least $(q^3/R)\int a^2\,dx$. A unit impulse in the derivative at time $s$, propagated backwards to $x\le s$, has position magnitude at most $\sinh(s-x)$ and derivative magnitude at most $\cosh(s-x)$. These componentwise bounds follow by iterating the integral equation with $|u|\le1$. In particular, expressing $y(0)=1$ through the terminal forcing gives
$$
 V\ \ge\ \frac{q^3/R}{\int_0^q \sinh^2 v\,dv}\ >0 .
$$

To sharpen the constant, consider a homogeneous trajectory from $(1,0)$ and write it in polar coordinates $(r,\theta)$. Its equations are
$$
 (\log r)'=(1+u)\sin\theta\cos\theta,\qquad
 \theta'=u\cos^2\theta-\sin^2\theta .
$$
For $|\theta|\le\pi/4$, one has $(\log r+x-|\theta|)'\ge0$. For $\theta<0$, the left side equals $(1+u)(\cos^2\theta-|\sin\theta\cos\theta|)$. For $\theta>0$ it is affine in $u$ and nonnegative at both endpoints $u=\pm1$. At all angles $(\log r+x)'\ge0$. For each $\eta\in(0,\pi/4)$ and sufficiently large fixed $x_0$ these inequalities give $r(x_0)e^{x_0}\ge e^{\pi/4-\eta}$ for every homogeneous trajectory. If it exits $|\theta|<\pi/4-\eta$ by $x_0$, the first inequality gives the bound at the exit and the second preserves it. If it stays in the wedge, the logarithm grows at rate at least $1-\cos(2\eta)>0$.

By the upper construction below, it suffices to consider sequences with $\int a^2=O(e^{-2q})$. For a fixed $x_0$, their initial trajectories converge to the corresponding homogeneous trajectories up to a uniform $o(1)$ error. This follows by the variation-of-constants estimate with bounded coefficients and $\|a\|_2=o(1)$. The backwards impulse bound and Cauchy–Schwarz give
$$
 |z(x_0)|\le\sqrt{\frac{\sinh(2(q-x_0))}{2}}\,
                    \|a\|_{L^2([x_0,q])}.
$$
Consequently $\liminf e^{2q}\int a^2\,dx\ge4e^{\pi/2-2\eta}$. Letting $\eta$ tend to zero proves the lower coefficient in (3).

For the upper bound, first set $u=-1$, $a=0$ for time $\pi/4$, reaching $(1,-1)/\sqrt2$. Set $u=1$ for the remaining scaled time $J=q-\pi/4$. It has stable and unstable orthonormal directions $(1,-1)/\sqrt2$ and $(1,1)/\sqrt2$. With $s=x-\pi/4$, confine $a$ to the final length $K=\log q$. In these coordinates the backwards forcing map from $a$ to the initial state uses the kernels $e^s/\sqrt2$ and $-e^{-s}/\sqrt2$, so the required projections are $1$ and $0$. The least squared norm is the reciprocal of the Schur complement of their $L^2([J-K,J])$ Gram matrix,
$$
 \int a^2\,dx=
 \left(\frac{e^{2J}(1-e^{-2K})}{4}
           -\frac{K^2}{e^{-2J}(e^{2K}-1)}\right)^{-1}
 \sim 4e^{-2J}.
$$
The minimizer is a linear combination of the two kernels, which enforces both terminal conditions. Take $b=R$ there and $b=e^{-3q}$ before the final window. These densities obey the fixed upper strength budget at large $q$ and have finite integrated phase for each $q$. The early kick is $O(e^{-3q})$, since the homogeneous trajectory stays bounded until the final window. In the final window the backwards estimate gives $|z|=O(e^{K-J})$, so the kick is $O(R K e^{2K-2J}/q)=o(q^3e^{-2J}/R)$. This proves (3).

## Numerical checks

An independent 85-digit calculation integrated the joint schedules in physical time and checked both harmonic moments. At $R=4$, design $P=10^{52}$ and caps $C=P^{0.35},P^{0.75}$, the excess divided by the right-hand scale in (1), using the actual integrated budget, was $3.8048626$ and $3.0428001$. The attained strength was below $1$ in both cases. For the peak-only schedule, stable evaluation of the Gram formula and independent quadrature of the forcing and terminal kick gave $R q^{-3}e^{2q}V$ of approximately $21.9954,19.9358,19.4090$ for $q=16,40,100$, approaching $4e^{\pi/2}\approx19.2419$. The omitted early kick in those numerical ratios is bounded by the exponentially smaller contribution estimated above.
