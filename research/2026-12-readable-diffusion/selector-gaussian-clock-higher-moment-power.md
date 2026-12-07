# Higher generator moments have a sharp power cost near continuum readout

Use the shift-only clock with two equiprobable uniform kick intervals, centers $0,1$ and half-width $a$. Write $r=\pi/2$. The sharp first-order variance slope for perfect readout is $S_*=12r^3$. At variance cap $3r^2$, the unrestricted quartic error coefficient is $F_*=(\pi^4/60)45\pi^2/(46\pi^2+12)$.

For fixed $q>3$, let $\mathcal B_{q,\rm ex}(\Delta)$ be the infimum of
$$
 \limsup_{a\downarrow0}a^{q-3}\int |p|^q\,d\mu_a(p)
$$
over exact readers whose variance slope has upper limit at most $S_*+\Delta$. Define $\mathcal B_{q,\rm crit}(\Delta)$ with variance cap $3r^2$ and quartic error upper limit at most $F_*+\Delta$. As $\Delta\downarrow0$,
$$
 \boxed{\displaystyle
 \mathcal B_{q,\rm ex}(\Delta)\asymp_q\Delta^{-(q-3)},\qquad
 \mathcal B_{q,\rm crit}(\Delta)\asymp_q\Delta^{-(q-3)}\qquad(q>3).}
 \tag{1}
$$
The constants in $\asymp_q$ can depend on $q$. The width limit is taken first. This extends the [sharp logarithmic law at $q=3$](selector-gaussian-clock-sharp-third-moment-log.md). The stronger resource cost comes from a forced population in a high-momentum annulus. This concerns the continuum clock of [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11).

## An annulus forced by the endpoint defect

Use the same symmetric generator law, scaled tail energy $\Omega$ on $(y,\zeta)=(ap,e^{ip})$, and signed transform $\widehat\tau(x)=A-6\gamma x$ on $[-2,2]$ as in the [endpoint proof](selector-gaussian-clock-sharp-third-moment-log.md#the-endpoint-difference-controls-the-first-absolute-moment). Reflection averaging preserves absolute generator moments. If the scaled $q$th moment has a finite upper limit, then the scaled energy measures are tight in $y$. Write $E$ for their limiting tail mass and $d=E-12\gamma\ge0$. We work near the sharp bounds, where $\gamma$ stays in a compact positive range.

Put $Q(t)=\int[1-\cos(ty)]\,d\Omega$. The same endpoint calculation gives, for $0\le t\le2$,
$$
 Q(t)\ge\big(\sqrt{d+6\gamma t}-\sqrt d\big)^2,\qquad
 Q(t)\le\big(\sqrt d+\sqrt{3d+6\gamma t}\big)^2 .
 \tag{2}
$$
For the upper bound, expand the endpoint sine difference as before. The term with defect $1-\sin(2y)\operatorname{Im}\zeta$ is now bounded above by $2d$, and the cross term by $2\sqrt{dQ(t)}$. Rearranging gives the upper inequality. If $d=0$, the third-moment proof already forces every moment of $\Omega$ of order at least one to diverge.

For small positive $d$, set $M=4096$ and $x=Md/(6\gamma)$, so $2x\le2$. The identity
$$
 4Q(x)-Q(2x)=2\int[1-\cos(xy)]^2\,d\Omega
$$
tests the tail at a scale where the linear part of (2) is larger than the endpoint defect. In fact (2) gives $Q(x)\ge3968d$ and $Q(2x)\le8464d$, so the squared-integrand integral is at least $3704d$.

For $|y|<1/(2x)$ use $1-\cos(xy)\le1/8$ and $Q(x)\le4356d$ to bound the squared-integrand contribution by $545d$. For $|y|>M/x$, average $Q(t)$ over $0\le t\le x/M$. The exact average is $\int[1-\operatorname{sinc}(xy/M)]\,d\Omega$. On that high region the multiplier is at least $1/8$, since $\operatorname{sinc} z\le\sin 1<7/8$ for $|z|\ge1$. On the averaging interval (2) gives $Q(t)\le9d$. Therefore this high region has mass at most $72d$ and squared-integrand contribution at most $288d$. At least $700d$ of energy measure must lie in the middle annulus:
$$
 \Omega\!\left\{\frac1{2x}\le |y|\le\frac{M}{x}\right\}\ge700d.
 \tag{3}
$$
Averaging instead up to $2x$ also gives an upper bound of order $d$ for the mass on this annulus. Thus an amount of scaled variance of order $d$ occurs at generator momenta of order $1/(ad)$ for $\gamma$ fixed. Its probe population has order $a^3d^3$. This is a smaller, faster part of the high-momentum spectrum than the order-$a^3$ population at scaled momenta of order one.

For any $s>1$, (3) gives
$$
 W_s:=\int |y|^s\,d\Omega
 \ \ge\ 700(3\gamma/M)^s d^{1-s}.
 \tag{4}
$$
Localizing the positive energy measure makes this bound valid for all $s>1$. [Pinelis, characteristic-function formulas and symmetric differences](https://arxiv.org/abs/1603.07365).

## Translating the defect into a generator moment

The physical scaled moment is $a^{q-3}\int |p|^q\,d\mu_a=\int |y|^{q-2}(p^2/a)\,d\mu_a$ under $y=ap$. It bounds the corresponding limiting tail moment $W_{q-2}$ by positivity and truncation. The [tail witness defect](selector-gaussian-clock-sharp-third-moment-log.md#passing-from-tail-defect-to-physical-excess) is $\delta=E-(2/\pi)A-12\gamma$. The affine endpoints give $|A|\le d$, so $d\le\delta/(1-2/\pi)$.

For exact readers, $\gamma=r^3$ and $\delta\le\Delta$. For critical-variance readers near the sharp coefficient, $\gamma$ tends to $\gamma_*>0$ and $\delta=O(\Delta)$ by the same quadratic witness as in the logarithmic proof. In either case (4) at $s=q-2$ gives the lower half of (1). A bounded moment above order three therefore cannot preserve the finite-variance optimum as $a$ shrinks, even at a fixed small excess.

## Smoothing supplies the matching power

Widen the [positive cubic sine tail](selector-gaussian-clock-unrestricted-quartic-bracket.md#the-least-expensive-cubic-tail) to transform half-width $T=2+2\epsilon$. Its weights $R_n$ at $y_n$ fall as $|y_n|^{-4}$. Multiply them by $\operatorname{sinc}^{N}(\epsilon y_n/N)$ for a fixed even $N>q-3$. This is the transform of a probability convolution supported on $[-\epsilon,\epsilon]$. It preserves the cubic sine coefficient on an open neighborhood of $[-2,2]$. Its second moment is between $12$ and $6T$, so the variance slope or error coefficient excess is $O(\epsilon)$ by the earlier receiver constructions.

On the scaled axis the resulting moment is
$$
 W_{q-2}=\gamma\sum_n |y_n|^q R_n
               \operatorname{sinc}^{N}(\epsilon y_n/N).
$$
Split the sum at $|y_n|=1/\epsilon$. The low part is $O_q(\epsilon^{3-q})$ from the lattice spacing and the power $|y_n|^{q-4}$. The high part has the same bound since the multiplier is $O_q((\epsilon |y_n|)^{-N})$ and $N>q-3$. This is the physical scaled moment allowed in (1). At fixed $\epsilon$, rounding the generator locations has vanishing effect on this limiting budget. For exact readout, the [positive Fourier correction](selector-gaussian-clock-exact-readout-variance-slope.md#completing-the-cubic-cancellation-to-exact-zeros) uses a residual of order $a^5$ in coordinates scaled by $a$. Integration by parts sufficiently many times makes its contribution to the scaled $q$th moment $O_\epsilon(a^2)$. Choosing $\epsilon$ proportional to $\Delta$ proves the upper halves of (1).

## Explicit bounds on the fourth-moment constant

For $q=4$ a more quantitative lower bound follows directly from the affine transform at the endpoints. Let $\zeta_+=-\zeta e^{2iy}$ and $\zeta_-=\zeta e^{-2iy}$. Their nonnegative defects have integrals $d+A$ and $d-A$, respectively. If $W_2<\infty$, then $\widehat\tau''(\pm2)=0$ by continuity and affineness. Hence $\int y^2\operatorname{Re}\zeta_\pm\,d\Omega=0$. The first derivatives give $|\int y\operatorname{Im}\zeta_\pm\,d\Omega|=6\gamma$. Using $|\operatorname{Im}\zeta_\pm|^2\le(1-\operatorname{Re}\zeta_\pm)(1+\operatorname{Re}\zeta_\pm)$ in Cauchy–Schwarz now gives
$$
 36\gamma^2
 \le(d\pm A)\int y^2(1+\operatorname{Re}\zeta_\pm)\,d\Omega
 =(d\pm A)W_2 .
$$
Taking the stronger of the two signs yields $W_2\ge36\gamma^2/(d-|A|)\ge36\gamma^2/\delta$.

A concrete upper constant uses the triangular smoothing multiplier $\operatorname{sinc}^2(\epsilon y/2)$ at $T=2+\epsilon+\epsilon^2$. Its time-domain support still leaves an open margin around $[-2,2]$. Its tail variance defect is $d=\gamma(4\epsilon+6\epsilon^2)$ because the real variance transform on the unsmoothed central interval is $6T-6|x|$ and the triangular kernel has mean absolute value $\epsilon/3$. The tail has $y_n^4R_n=12/T$. By Poisson summation on the half-shifted arithmetic progression of positive $|y_n|$, the sum of $\operatorname{sinc}^2(\epsilon y_n/2)$ over those nodes is $T/\epsilon$. This gives $W_2=12\gamma/\epsilon$ and $dW_2\to48\gamma^2$. [NIST DLMF §1.8(iv), Poisson summation](https://dlmf.nist.gov/1.8.iv).

For exact readout the witness gives $\delta\le\Delta$ and $\gamma=r^3$. For critical error it gives $\delta\le (D/(24\gamma_*)+o(1))\Delta$ with $D=3\pi^2+36$. The upper construction has $A=0$, so $d=\delta$. Its critical error excess at fixed $\gamma_*$ is $(24\gamma_*\delta+\delta^2)/D$. Consequently the fourth-moment leading constants satisfy
$$
 \begin{aligned}
 36r^6&\le\liminf_{\Delta\downarrow0}\Delta\mathcal B_{4,\rm ex}(\Delta)
 \le\limsup_{\Delta\downarrow0}\Delta\mathcal B_{4,\rm ex}(\Delta)\le48r^6,\\
 \frac{864\gamma_*^3}{D}&\le\liminf_{\Delta\downarrow0}\Delta\mathcal B_{4,\rm crit}(\Delta)
 \le\limsup_{\Delta\downarrow0}\Delta\mathcal B_{4,\rm crit}(\Delta)
 \le\frac{1152\gamma_*^3}{D}.
 \end{aligned}
$$
These brackets are approximately $[540.78142,721.04190]$ and $[0.07924839,0.10566452]$. The [nonuniform equality spectrum](selector-gaussian-clock-sharp-fourth-moment.md) attains the lower prefactors at order four and gives the exact fourth-moment budget curves.

Independent direct sums at $q=7/2,4,5,6$ gave bounded, nonzero products of the scaled moment and $d^{q-3}$ under the smooth positive tail. For example with $N=8$ smoothing factors at the critical strength, the fourth-moment product stayed at $8.38646$ as $\epsilon$ halved. The triangular-kernel sum separately agreed with $12\gamma/\epsilon$ to the expected truncation error and gave $dW_2$ approaching $48\gamma^2$.
