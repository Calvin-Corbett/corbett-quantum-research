# A local scalar potential for point-readout release

A one-particle point reader can release the clicked particle with an ordinary spatial multiplication potential. For a short release of duration $d_\epsilon=o(\epsilon)$, moving the packet to a fixed width requires an integrated force of order at least $d_\epsilon^{-1}$. It also requires a combined peak-potential and temporal-variation budget of order at least $d_\epsilon^{-2}$. A time-dependent quadratic potential cut off inside the aperture attains both orders for every fixed power-law duration $d_\epsilon=\epsilon^{1+\gamma}$ with $\gamma>0$.

This addresses the scalar-potential restriction left open in the [one-body control result](selector-point-reader-one-body-control.md) for [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). The lens scaling is standard in inverse engineering of fast expansion. The calculation here supplies a shrinking-start ramp, a strictly local cutoff and matching resource bounds for the point-reader limit. See [Chen et al.](https://arxiv.org/abs/0910.0709) and [del Campo](https://arxiv.org/abs/1306.0410).

## 1. Necessary resources for a short scalar pulse

Use the unit three-torus, mass $m_0$, $\hbar=1$, $P=-i\nabla$ and $H_0=P^2/(2m_0)$. The state at the exact count at $u$ is the normalized narrow shape $\varphi_{\epsilon,u}(x)=\epsilon^{-3/2}\varphi((x-u)/\epsilon)$, with smooth compactly supported $\varphi$ in the unit ball. The smooth real scalar control $V_\epsilon(t,x)$ acts for $0\le t\le d_\epsilon$. Define
$$
I_\epsilon=\int_0^{d_\epsilon}\|\nabla V_\epsilon(t)\|_\infty\,dt,\qquad
B_\epsilon=2\sup_{t\le d_\epsilon}\|V_\epsilon(t)\|_\infty+
\int_0^{d_\epsilon}\|\partial_t V_\epsilon(t)\|_\infty\,dt.
$$

Let $Q_u$ be the vector of bounded multiplication functions consisting of $\sin(2\pi(x_j-u_j))$ and $1-\cos(2\pi(x_j-u_j))$ for $j=1,2,3$. Its pointwise magnitude is comparable to distance from $u$ on the torus. Because a scalar potential commutes with these multipliers, the commutator identity for the evolution gives
$$
\|Q_u\psi(d_\epsilon)\|
\le C\left[\epsilon+d_\epsilon+
\int_0^{d_\epsilon}\|P\psi(t)\|\,dt\right].
\tag{1}
$$
Here the commutator with the kinetic term has order one. The momentum equation in the same variation-of-constants form gives
$$
\|P\psi(t)\|\le C/\epsilon+\int_0^t\|\nabla V_\epsilon(s)\|_\infty\,ds .
$$
Thus for $d_\epsilon=o(\epsilon)$, keeping a nonzero spatial spread requires $\int_0^{d_\epsilon}(d_\epsilon-s)\|\nabla V_\epsilon(s)\|_\infty ds$ bounded below by a positive constant, and in particular $I_\epsilon=\Omega(d_\epsilon^{-1})$.

A second bound uses the instantaneous total energy. Its derivative is $\langle\partial_t V_\epsilon\rangle$, so the kinetic momentum obeys
$$
\|P\psi(t)\|^2\le C/\epsilon^2+2m_0 B_\epsilon .
$$
Equation (1) then requires $B_\epsilon=\Omega(d_\epsilon^{-2})$ for nonzero spatial spread. These two bounds apply also to convergence to any fixed normal output state. A positive-trace normal state has positive expectation of $|Q_u|^2$, whose zero set is a single point. If the expectation tends to zero, the vector concentrates in shrinking balls and every compact test loses its weight. The bound on $B_\epsilon$ concerns potential amplitude together with time variation.

## 2. A strictly local scaling pulse

Set $d=d_\epsilon=\epsilon^{1+\gamma}$ with fixed $\gamma>0$. Choose a small fixed target radius $b_*>0$ so that the aperture contains the ball of radius $3b_*$. Let $\alpha=\epsilon/b_*$, choose a smooth ramp $\eta$ equal to zero for argument at most zero and one for argument at least one, and set $\beta=1/4$. Prescribe the physical width by $b(0)=\epsilon$ and
$$
\dot b(t)=\frac{b_*-\epsilon}{d Z_\epsilon}\,
\eta\!\left(\frac{t/d}{\alpha}\right)
\eta\!\left(\frac{1-t/d}{\beta}\right),\qquad
Z_\epsilon=\int_0^1\eta(v/\alpha)\eta((1-v)/\beta)\,dv .
\tag{2}
$$
Take $0\le\eta\le1$, monotone. This reaches $b(d)=b_*$, with zero endpoint velocities. The initial acceleration takes place over time of order $\alpha d$, while $b=O(\epsilon)$. After that, the packet width grows at speed of order $b_*/d$ until the fixed-fraction final deceleration ramp. It follows that
$$
s(d):=\int_0^d b(t)^{-2}dt\le C d/\epsilon,
\quad
\int_0^d|\ddot b(t)|dt\le C/d,
\quad
\sup_t|b\ddot b|+\int_0^d\bigl(|b\dddot b|+|\dot b\ddot b|\bigr)dt
\le C/d^2 .
\tag{3}
$$
For the internal time bound, the first ramp costs $O(\alpha d/\epsilon^2)$. On the middle interval the width grows linearly from order $\epsilon$ at the stated speed, and on the last interval it is bounded below by a fixed radius. For the derivative bounds, the early ramp is faster but its width is proportionally smaller.

On $\mathbb R^3$, the exact scaling solution for the full quadratic potential $-m_0(\ddot b/b)|x-u|^2/2$ is
$$
\Psi_{\rm sc}(t,x)=b(t)^{-3/2}
e^{i m_0\dot b(t)|x-u|^2/(2b(t))}
\big(e^{-is(t)P_y^2/(2m_0)}\varphi\big)((x-u)/b(t)).
\tag{4}
$$
It follows by substitution, with $s'(t)=b(t)^{-2}$. This preserves the packet shape up to the internal free evolution, and the chirp vanishes at both endpoints. To keep the physical control local, choose a smooth $W(y)$ equal to $|y|^2$ on $|y|\le2$ and zero on $|y|\ge3$. Use the scalar potential on the torus given in the aperture chart by
$$
V_\epsilon(t,x)=-\frac{m_0}{2}\,b(t)\ddot b(t)\,W((x-u)/b(t)).
\tag{5}
$$
The multiplication potential is zero outside the aperture. Differentiating (5) and using (3) gives
$$
\int_0^d\|\nabla V_\epsilon(t)\|_\infty\,dt\le C/d,\qquad
2\sup_{t\le d}\|V_\epsilon(t)\|_\infty+
\int_0^d\|\partial_t V_\epsilon(t)\|_\infty\,dt\le C/d^2 .
\tag{6}
$$
These are the orders of the lower bounds in §1. The scalar control can change sign between acceleration and deceleration. Only its spatial profile and time dependence are prescribed, with no mode-mixing operation supplied separately.

To compare (5) with the exact trajectory, multiply (4) by a fixed smooth torus-chart cutoff equal to one on the aperture. For a compactly supported smooth $\varphi$, the free solution at internal time $s$ has weighted tails outside $|y|\le2$ of order $s^N$ for every integer $N$. The needed tails are $\||y|^2\phi_s\|$ and $\|\nabla\phi_s\|$ restricted to the exterior, with $\phi_s=e^{-isP_y^2/(2m_0)}\varphi$. This follows by a Taylor expansion with integral remainder. Each finite Taylor term remains supported in the original ball and the weighted remainder is bounded using the free position-momentum commutation formula on a Schwartz function.

The error from replacing the full quadratic potential by (5) is therefore bounded in integrated norm by $C_N s(d)^N\int_0^d|\ddot b|b\,dt$. The kinetic commutator from the chart cutoff contributes at most $C_N s(d)^N\int_0^d(1+|\dot b|+b^{-1})dt$. Duhamel bounds the actual torus trajectory's distance from the cutoff reference by $C_N s(d)^N(1+d^{-1}+d/\epsilon)$. Since $s(d)=O(\epsilon^\gamma)$, one can take a fixed $N$ large enough to make this vanish. At the final time the cutoff reference tends to $\chi_u(x)=b_*^{-3/2}\varphi((x-u)/b_*)$ in norm. The estimate is uniform in the reported center. This proves convergence for the finite local scalar pulse. The result saturates both resource powers within this short-time family.

## 3. The count instrument and the spectator limitation

On the one-particle sector the density count at $u$ has amplitude $g_\epsilon(u-x)\psi(x)$. Take the probe shape to be the reflected normalized profile used in (4), with squared strength $S_\epsilon\to s>0$. The $L^2(du\,dx)$ difference from $\sqrt{S_\epsilon}\,\varphi_{\epsilon,u}(x)\psi(u)$ is at most $C\epsilon\|\nabla\psi\|$, by translations in $H^1$. Combine that estimate with the scalar pulse and the scalar no-count rate $S_\epsilon$ on the one-particle sector. With an untouched reference, the limiting jump density is $\sqrt{s}\,|\chi_u\rangle\langle u|$. The reported time and location and the final matter state converge jointly in trace norm on a fixed finite-energy input. Probing is suspended during the pulse. The ideal count rate is $s$, so missed events due to the pauses cost at most $s d_\epsilon$ per event. The output packet has the same fixed form energy for every $u$. First-count convergence therefore telescopes through the Poisson record on any fixed horizon, as in the [finite-pulse comparison](selector-point-reader-finite-control-pulse.md). This supplies a scalar-potential implementation for the one-particle sector.

There is also a separated many-particle branch where the same construction works while Coulomb interactions remain active. Suppose the initial clicked vector is $a^\dagger(\varphi_{\epsilon,u})\eta$ with a fixed smooth spectator vector supported outside the aperture in every remaining coordinate and with finite $H_{n-1}$ graph norm. Use the symmetrized product of the expanding carrier and the frozen spectator as a comparison vector during the pulse. The scalar potential vanishes on those spectator supports. The missing $H_{n-1}$ action costs $d_\epsilon\|H_{n-1}\eta\|$, and the carrier-spectator Coulomb term is bounded on this comparison by the same spectator-coordinate Hardy estimate used in the [latency note](selector-point-reader-feedback-latency.md#2-coulomb-spectators-do-not-change-the-recoverable-fraction). It costs $O(d_\epsilon)$ for fixed $\eta$. Duhamel then gives the scalar release on this separated branch. General unknown spectators can occupy the expanding aperture and are acted on by (5). This construction leaves universal scalar-potential recovery with overlapping spectators open.

## 4. Checks

I checked the scaling identity (4) by evaluating the time derivative and the second spatial derivative separately for a free Gaussian in the scaled coordinates. The maximum normalized Schrödinger residual at test points decreased from $2.90\times10^{-5}$ to $7.24\times10^{-6}$ and $1.81\times10^{-6}$ on successive factors of two of mesh refinement.

For the ramp (2), with $b_*=0.12$ and $d=\epsilon^{3/2}$, I evaluated the width and its derivatives directly. At $\epsilon=0.015,0.0075,0.00375,0.001875,0.0009375$, the integrated acceleration multiplied by $d$ was $0.25846,0.26667,0.27055,0.27243,0.27336$. The peak of $|b\ddot b|$ multiplied by $d^2$ was $0.11393,0.11747,0.11914,0.11995,0.12035$. The internal time decreased from $1.32333$ to $0.34158$, consistent with the $d/\epsilon$ scaling. The spatial cutoff error for compact probes is controlled analytically by the weighted-tail argument.
