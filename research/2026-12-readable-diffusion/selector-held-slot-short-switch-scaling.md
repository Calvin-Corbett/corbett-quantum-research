# A held release slot and the limit of a short switch

A detector can keep the same release slot across an interval before turning on its next transfer. In the broad-pointer limit this gives both private receivers a timing improvement equal at leading order to the hold duration divided by twice the pointer width. For a smooth exponential turn-on, coherence makes a smaller correction from the switching interval. At any Gaussian pointer width, the coherence advantage is bounded above by the switch duration divided by the pointer width.

This extends the [periodic two-guide receiver](selector-periodic-release-slot-coherence-gain.md) for the continuum question in [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). Let $h$ be the release spacing, $\sigma$ the pointer width in the same units, and $\lambda=h/(2\sigma)$. The bulk fine-bin coefficient $f$ is the optimal success probability in units of $\delta/h$ as the target bin width $\delta$ goes to zero relative to $h$. The receivers $f_{\rm coh}$ and $f_{\rm cl}$ have access to the coherent and dephased private slots, respectively.

## 1. Uniform bound as the switching interval shrinks

Fix a hold half-width $a\in[0,1/2)$ in units of $h$, so the hold duration is $2ah$. Let $w=1-2a$ be the switching fraction of each period. Use any transfer angle $\vartheta$ with $\vartheta(t)=0$ for $t\le a$, $\vartheta(t)=\pi/2$ for $t\ge1-a$, and reflection symmetry $\vartheta(1-t)=\pi/2-\vartheta(t)$. In time cell $t\in[0,1]$ the centered pointer components in the two neighboring slots are
$$
 \cos\vartheta(t)\,\phi_t,\qquad
 \sin\vartheta(t)\,\phi_{t-1}.
$$
Here $\phi_x$ is the calibrated Gaussian displaced by $x$ in units of $h$, with overlap $\langle\phi_x,\phi_y\rangle=\exp[-\lambda^2(x-y)^2/2]$. Let $P_x=|\phi_x\rangle\langle\phi_x|$ and let $Q_\lambda(R)$ be the infimum trace of a positive operator dominating $P_x$ for all $|x|\le R$. This is the pointer-only [fine-bin discrimination coefficient](selector-joint-slot-fine-clock-coefficient.md#1-the-exact-coefficient-and-a-discretization-bound) on that interval.

A dephased slot has an unattenuated pointer on $[-a,a]$, so its single-slot envelope has trace at least $Q_\lambda(a)$. Each nonzero component in the coherent vector has a displacement of magnitude at most $1-a$ relative to its own slot center. Let $Y$ dominate the pointer states on that larger interval. A direct sum of copies of $Y$ dominates the coherent time states. Indeed, for a test vector $\xi=\bigoplus_j\xi_j$, the squared pairing with any time state $\sum_j c_j |j\rangle\phi_{x_j}$ is at most $\sum_j|\langle\xi_j,\phi_{x_j}\rangle|^2$, since $\sum_j|c_j|^2=1$. Each term is bounded by the corresponding $Y$ quadratic form. This gives
$$
 Q_\lambda(a)\le f_{\rm cl}\le f_{\rm coh}\le Q_\lambda(1-a).
                                                               \tag{1}
$$

The derivative $P'_x$ has eigenvalues $\pm\lambda$ on the span of $\phi_x$ and $\partial_x\phi_x$, as $\|\partial_x\phi_x\|=\lambda$ and $\langle\phi_x,\partial_x\phi_x\rangle=0$. Starting with any envelope for $[-R_1,R_1]$, add $\int_{R_1}^{R_2}(P'_x)_+\,dx$ on the right and $\int_{-R_2}^{-R_1}(-P'_x)_+\,dx$ on the left, where the subscript means the positive spectral part. The enlarged envelope is feasible and costs $2\lambda(R_2-R_1)$ in trace. Therefore
$$
 0\le f_{\rm coh}-f_{\rm cl}\le 2\lambda w,
 \qquad
 |f_i-Q_\lambda(1/2)|\le\lambda w\quad
          (i={\rm cl},{\rm coh}).                              \tag{2}
$$
The common sharp-switch limit at fixed $\lambda$ is precisely the coefficient of a Gaussian pointer with a known slot of duration $h$. Bounds (1)–(2) use the hold geometry and the Gaussian's translation speed. In particular, their constants are independent of the slope of the transfer angle.

For comparison, binary discrimination at the endpoints of a pointer interval and the positive variation bound from its left endpoint give
$$
 1+\sqrt{1-e^{-4\lambda^2R^2}}\le Q_\lambda(R)\le1+2\lambda R.
                                                               \tag{3}
$$
Thus the hold alone gives $Q_\lambda(a)=1+2a\lambda+O(\lambda^3)$ at bounded $a$. The binary formula is the equal-weight pure-state discrimination result. [Helstrom](https://ntrs.nasa.gov/citations/19710027625).

## 2. The coherence correction for a smooth switch

For the standard smooth taper set $\vartheta(t)=\Theta((t-a)/w)$, with
$$
 \Theta(u)=\frac{\pi}{2}
    \frac{e^{-1/u}}{e^{-1/u}+e^{-1/(1-u)}}\quad(0<u<1),
$$
extended by $0$ and $\pi/2$ at the two ends. Set $\eta=\lambda w$ and $L_\eta=\log(1/\eta)$. For fixed $a>0$ and broad pointers, the actual receiver coefficients satisfy
$$
 \begin{split}
 f_{\rm cl}, f_{\rm coh}
    &= 1+2a\lambda+\frac{4\eta}{L_\eta}
       \left[1+O\!\left(\frac{\log L_\eta}{L_\eta}\right)\right],\\
 f_{\rm coh}-f_{\rm cl}
    &\sim \frac{4\eta\log 2}{L_\eta^2}.
 \end{split}                                                   \tag{4}
$$
These estimates also hold uniformly for $a\ge a_0>0$ and $w\ge\lambda^\kappa$ for any fixed $0<\kappa<1/3$. A fixed positive width is covered directly, or by taking any positive $\kappa<1/3$ and sufficiently small $\lambda$.

To establish (4), write
$$
 \Phi_b(\eta)=\max_{0\le u\le1/2}\{2\eta u-b\Theta(u)^2\},
 \qquad x_b=a+w u_b,
$$
where $u_b$ is the maximizer, $b=1$ for the classical receiver and $b=1/2$ for the coherent receiver. The scalar maximization over physical offsets now has value $2a\lambda+\Phi_b(\eta)$. The stationarity equation is $b\Theta(u_b)\Theta'(u_b)=\eta$. The [flat-taper inversion](selector-flat-ramp-broad-pointer-scaling.md#4-the-logarithmic-coefficients) gives $u_b\sim 2/L_\eta$, $\Theta(u_b)^2\asymp\eta/L_\eta^2$, $\Phi_b=4\eta/L_\eta[1+O(\log L_\eta/L_\eta)]$ and $\Phi_{1/2}-\Phi_1\sim4\eta\log 2/L_\eta^2$. These scalar estimates depend on $\eta$ alone.

The substantive comparison is that the same scalars give both actual receiver coefficients up to an additive $O(\lambda^{4/3})$, uniformly on the stated range. The lower measurements at offsets $\pm x_b$ are the classical Gaussian binary test and the coherent two-column Fourier square-root test. In the latter test the central first-mode amplitudes have opposite signs, giving the determinant term $\lambda x_b+O(\lambda\Theta(u_b)+\lambda^3)$ in the trace square-root formula. Expanding the ground harmonic yields the cost $\Theta(u_b)^2/2$. The binary cost is $\Theta(u_b)^2$. Since $\Theta(u_b)^2=O(\lambda)$ and $x_b\le1/2$, the errors of both measurements are $O(\lambda^{3/2})$ or smaller. The square-root measurement construction and its lower certificate are as in the [unheld aperture comparison](selector-flat-ramp-slope-condition.md#2-matching-private-receiver-bounds). [Nakahira, Kato and Usuda](https://journals.aps.org/pra/abstract/10.1103/PhysRevA.91.012318).

For the upper comparison, retain two local Hermite modes and use the diagonal envelope from that comparison with $B=\lambda x_b$. The classical ground entry is $1+\lambda x_1-\vartheta(x_1)^2+\Delta$. The coherent ground entry at Fourier angle $\omega$ is $1+\lambda x_{1/2}-\beta^2/2+\Delta+\beta\cos\omega$ with $\beta=\vartheta(x_{1/2})$. The padding is $\Delta=C\lambda^{4/3}$. Since $a\ge a_0$, $B$ is bounded above and below by constants times $\lambda$. On $\vartheta(x)\le\lambda^{1/3}$ the inverse-form expansions have errors $O(\lambda^{4/3})$ uniformly. The classical correction as a function of $x$ is $\lambda^2 x^2/B-\vartheta(x)^2$. The coherent correction is $\lambda^2 x^2/B-\beta\vartheta(x)$, plus terms independent of $x$. Both functions increase across the hold and are maximized at $x_b$ on the inner region. This follows after $x=a$ from strict increase of $\vartheta'(x)/x$ and $\vartheta(x)\vartheta'(x)/x$. The increase is uniform on the inner region once $\lambda$ is small, since $\Theta''(u)/\Theta'(u)\to+\infty$ near zero and $x\ge a_0$.

On the outer region the classical ground deficit is at least a constant times $\lambda^{2/3}$. The coherent angle-averaged deficit is at least a constant times $\beta\lambda^{1/3}$. For $w\ge\lambda^\kappa$, $\beta\lambda^{1/3}$ is bounded below by a constant times $\lambda^{5/6+\kappa/2}/L_\eta$. This dominates the $O(\lambda)$ allowances because $\kappa<1/3$. These estimates give global feasibility. The [discarded Gaussian tails](selector-periodic-release-slot-coherence-gain.md#3-correct-for-the-time-grid-and-pointer-truncation) add $O(\lambda^2)$ in trace. The tail estimate is uniform as the ramp narrows, since it uses the integrated norm of the tail derivative and $\int_0^1|\vartheta'(t)|\,dt=\pi/2$. Consequently
$$
 f_i=1+2a\lambda+\Phi_b(\lambda w)+O(\lambda^{4/3})
 \quad\text{for the respective }i,b .
$$
In the stated range, $\lambda^{4/3}=o(\eta/L_\eta^2)$ uniformly, which proves (4). Bound (2) applies also when the switch fraction falls below the range used to resolve the smaller asymptotic correction.

## 3. Independent checks

I evaluated both scalar stationary points and the exact Gaussian binary and Fourier lower certificates at 210 decimal digits. The table shows the gaps in units of $4\eta/L_\eta^2$. The fixed switch uses $w=1/2$ and the narrowing switch uses $w=\lambda^{1/4}$.

| $\log(1/\lambda)$ | Fixed switch | Narrowing switch |
|---:|---:|---:|
| 32 | 0.43086892 | 0.46029844 |
| 64 | 0.52169788 | 0.54472453 |
| 128 | 0.58749300 | 0.60334344 |
| 256 | 0.63081929 | 0.64084046 |
| Limit | 0.69314718 | 0.69314718 |

In these units the exact lower-certificate comparison agreed with the scalar gap within $1.8\times10^{-14}$. Doubling the angular quadrature from 128 to 256 nodes shifted the coherent value by less than $10^{-35}$. The largest sampled excess of the unpadded trial inverse forms was below $2.5\times10^{-14}$ in the same units. The analytic estimate gives domination between the sampled points.

I separately tested the nonasymptotic envelope extension at $\lambda=0.7$. Projecting the positive Gaussian derivative onto 13 local Hermite modes and integrating at 80 quadrature nodes gave extension traces $0.7$, $0.35$, $0.07$ and $0.007$ for $w=0.5$, $0.25$, $0.05$ and $0.005$, as predicted by $2\lambda w$. With a quintic transfer on the switching interval, block-envelope domination of sampled coherent two-slot states held within $2\times10^{-16}$ in minimum eigenvalue. These finite-dimensional checks use standalone calculations.
