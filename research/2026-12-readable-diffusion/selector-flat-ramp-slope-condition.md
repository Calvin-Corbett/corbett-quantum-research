# Which part of a flat release ramp determines the clock gain?

Two release ramps can have identical Taylor expansions and the same leading exponential onset, yet give different coherence corrections in the broad-pointer limit. One infinitely smooth ramp below has two distinct subsequential coefficients, approximately $0.55597$ and $0.91439$, in units of $4\lambda/[\log(1/\lambda)]^2$. The corresponding smooth, nonoscillatory taper gives $\log 2$.

This comparison uses the [periodic two-guide detector](selector-periodic-release-slot-coherence-gain.md) for the continuum question from [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). Here $\lambda=h/(2\sigma)$, where $h$ is the slot spacing and $\sigma$ is the Gaussian pointer width. The bulk optimal fine-bin success probability has coefficient $f$ in units of $\delta/h$. Subscripts $\mathrm{cl}$ and $\mathrm{coh}$ refer to access to dephased or coherent private slots, respectively. The broad-pointer limit $\lambda\downarrow0$ is taken on this fine-bin coefficient. A [fixed-slot hold](selector-held-slot-short-switch-scaling.md) adds a common leading improvement and provides a bound independent of the switch slope.

## 1. The slope sampled by the optimal receivers

Let the transfer angle $\vartheta$ rise from $0$ to $\pi/2$ across a cell, with $\vartheta(1-x)=\pi/2-\vartheta(x)$. Assume the ramp is smooth and flat at its endpoints, strictly increasing inside the cell, and that $\vartheta'(x)/x$ is positive and strictly increasing near zero. Write $q(x)=\vartheta(x)^2$ and $k(x)=(\log\vartheta(x))'$. Assume also
$$
 \log k(x)=o\bigl(-\log\vartheta(x)\bigr)\qquad(x\downarrow0).
                                                               \tag{1}
$$
This permits slopes that vary by order one across the receiver's relevant range of offsets. For $1/2\le b\le1$, let $x_b$ solve $bq'(x_b)=2\lambda$, with $x_b$ near zero. Then the exact receiver coefficients obey
$$
 \begin{split}
  f_{\mathrm{cl}} &= 1+F_1(\lambda)+O(\lambda^{4/3}),\\
  f_{\mathrm{coh}} &= 1+F_{1/2}(\lambda)+O(\lambda^{4/3}),\\
  F_b(\lambda) &= \max_{0\le x\le1/2}\{2\lambda x-bq(x)\},\\
  f_{\mathrm{coh}}-f_{\mathrm{cl}}
    &= \lambda\int_{1/2}^1 \frac{db}{b\,k(x_b)}+O(\lambda^{4/3}).
 \end{split}                                                   \tag{2}
$$
The error constants are for a fixed ramp. In this class the gap is positive for sufficiently small $\lambda$.

The monotonicity of $\vartheta'(x)/x$ implies $q'$ is strictly increasing near zero, so the stationary point there is the unique global maximizer at small $\lambda$. Positivity of $q$ away from zero excludes any distant competing maximum. The relation $bq(x_b)k(x_b)=\lambda$ and (1) give $q(x_b)=\lambda^{1+o(1)}$ and $k(x_b)=\lambda^{o(1)}$, uniformly in $b$. Flatness gives $x_b^{-1}=\lambda^{-o(1)}$, since $\vartheta(x)=o(x^m)$ for every fixed positive $m$. At the maximum the derivative of $F_b$ with respect to $b$ is $-q(x_b)$; integrating over $b$ gives the last line of (2) once the receiver bounds are established. This value derivative is the ordinary envelope formula. [Milgrom and Segal](https://web.stanford.edu/~isegal/envelope.pdf).

## 2. Matching private receiver bounds

Compress the centered Gaussian in each slot to its first two Hermite components. Its discarded norm and the norm of its discarded displacement derivative are $O(\lambda^2)$ uniformly for displacements of at most one slot. The trace of a positive time-variation envelope on the discarded space is $O(\lambda^4)$. Combining that with a bounded two-mode envelope costs $O(\lambda^2)$ in trace per cell by the [pointer truncation bound](selector-periodic-release-slot-coherence-gain.md#3-correct-for-the-time-grid-and-pointer-truncation). The lower measurements in the compressed space extend to the full pointer.

For the classical lower bound, the weighted binary measurement at offsets $\pm x_1$ has exact coefficient
$$
 (1-q(x_1)+O(q(x_1)^2))
      (1+\sqrt{1-e^{-4\lambda^2 x_1^2}}).
$$
This gives $1+F_1+O(\lambda^{4/3})$. The formula follows from the trace norm of the difference of two pure-state densities with equal weights. [Helstrom](https://ntrs.nasa.gov/citations/19710027625).

For the coherent lower bound use the two offsets $\pm x_{1/2}$. The Fourier symbol $S$ is their two-mode density average at angle $\omega$. The translates of the [square-root measurement seeds](selector-periodic-release-slot-coherence-gain.md#2-bounds-on-the-infinite-periodic-array) attain at least the square of the angular average of $\operatorname{tr}\sqrt S$. For $x=x_{1/2}$ and $\beta=\vartheta(x)$ the trace is $1+2\sin\beta\cos\beta\cos\omega+O(\lambda^2)$, and $\sqrt{\det S}=\lambda x+O(\lambda\beta+\lambda^3)$. The determinant estimate follows by taking half the absolute determinant of the two column vectors. Their central first-mode components have opposite signs, and each neighboring first-mode component is $O(\lambda\beta)$. Expanding $\sqrt{\operatorname{tr}S+2\sqrt{\det S}}$ and averaging the squared first harmonic gives the lower coefficient $1+2\lambda x-\beta^2/2+O(\lambda^{4/3})$. The discarded terms are $O(\beta^3+\lambda\beta+\lambda^2)$, each smaller than $\lambda^{4/3}$. [Nakahira, Kato and Usuda](https://journals.aps.org/pra/abstract/10.1103/PhysRevA.91.012318).

For matching upper bounds take the same two-mode inverse-form test used for the [explicit flat taper](selector-flat-ramp-broad-pointer-scaling.md#3-matching-upper-envelopes). In the classical case the diagonal entries are $1+H$ and $B$, with $B=\lambda x_1$ and $H=\lambda x_1-q(x_1)+\Delta$. In the coherent case the Fourier symbol has diagonal entries $1+H+\beta\cos\omega$ and $B$, with $B=\lambda x_{1/2}$, $\beta=\vartheta(x_{1/2})$ and $H=\lambda x_{1/2}-\beta^2/2+\Delta$. Put $\Delta=C\lambda^{4/3}$ with a sufficiently large fixed $C$.

In the inner region $\vartheta(x)\le\lambda^{1/3}$, the inverse forms expand to
$$
 \begin{array}{ll}
  1-H-q(x)+\lambda^2x^2/B+O(\lambda^{4/3}) &\text{(classical)},\\[2pt]
  1-H+\beta^2/2-\beta\vartheta(x)+\lambda^2x^2/B
         +O(\lambda^{4/3}) &\text{(coherent, angle averaged)} .
 \end{array}
$$
Here $x$ is displacement from the nearer slot center in the coherent formula, and from the calibrated slot center in the classical formula. The error is uniform. The classical quartic term is $O(\lambda^{4/3})$. In the coherent ground term the inverse-symbol remainder is $O(H^2+|H|\beta+\beta^3)$, and replacing $\sin\vartheta\cos\vartheta$ by $\vartheta$ costs $O(\beta\vartheta^3)$. The excited-mode displacement correction costs $O(\lambda^2\vartheta^2/B+\lambda^4/B)$. All these coherent errors are $o(\lambda^{4/3})$ by the estimates after (2). The functions of $x$ in the two inverse forms are maximized at $x_1$ and $x_{1/2}$, respectively. This uses the stationarity equations together with the strict increase of $\vartheta'(x)/x$ and $\vartheta(x)\vartheta'(x)/x$. Choosing $C$ to absorb the expansion errors ensures the forms are at most one.

On the outer region the classical ground term loses order at least $\lambda^{2/3}$. The coherent ground term loses at least a constant times $\beta\lambda^{1/3}$ from the angle-averaged cross term $-\beta\cos\vartheta\sin\vartheta$, since there $x\le1/2$ after reflection. Both losses dominate the remaining allowances $O(|H|+\beta^2+\lambda^2/B)=\lambda^{1+o(1)}$, using $\beta=0$ for the classical bound. The majorants are therefore feasible and have trace per cell $1+F_b+\Delta$. This completes (2).

## 3. A slope condition for a single constant

If the logarithmic slope also obeys $k'(x)/k(x)^2\to0$ as $x\downarrow0$, then
$$
 \frac{d\log k}{d\log q'}=
 \frac{k'/k^2}{2+k'/k^2}\ \longrightarrow\ 0 .
$$
The interval of $\log q'$ sampled by the two optimizers has length $\log 2$. Thus $k(x_b)/k(x_1)\to1$ uniformly on $[1/2,1]$, and (2) gives
$$
 f_{\mathrm{coh}}-f_{\mathrm{cl}}
       \sim \frac{\lambda\log 2}{k(x_1)} .                    \tag{3}
$$
For the nonoscillatory onset $\vartheta(x)\sim A e^{-\gamma/x^\nu}$ with $k(x)\sim\gamma\nu/x^{\nu+1}$ and $k'/k^2\to0$, this recovers the [explicit flat-ramp coefficient](selector-flat-ramp-broad-pointer-scaling.md#4-the-logarithmic-coefficients). The slope condition controls its variation on the optimum interval. Equation (2) retains that variation when it persists in the limit.

## 4. Smooth counterexample

Use $\alpha=1/4$ and define, for $0<x<1$,
$$
 d_\alpha(x)=\exp[-1/x-\alpha\sin(1/x)],\qquad
 \vartheta_\alpha(x)=\frac{\pi}{2}
       \frac{d_\alpha(x)}{d_\alpha(x)+d_\alpha(1-x)}.
$$
The exponential dominates every power of $1/x$ in every fixed derivative. The ramp is flat with all derivatives zero at both endpoints, and it is increasing because $d_\alpha$ is increasing. Put $y=1/x$ and $K(y)=1+\alpha\cos y$. Near the left endpoint,
$$
 \log\vartheta_\alpha(x)=-y-\alpha\sin y+\log A_\alpha+O(x),
 \qquad k(x)=y^2 K(y)+O(1),
$$
where $A_\alpha=\pi/(2d_\alpha(1))$. Thus (1) holds. Also $k^2+k'-k/x=y^4[K(y)^2+\alpha\sin y]+O(y^3)$ is positive for large $y$ since $(1-\alpha)^2-\alpha>0$. This is the sign of the derivative of $\vartheta_\alpha'(x)/x$. These properties place the ramp in (2). For both $\alpha=0$ and $\alpha=1/4$, one has $\log\vartheta_\alpha(x)\sim-1/x$ and the common leading timing improvement of either reader is $4\lambda/\log(1/\lambda)$.

Choose $\lambda$ so that $y_1=1/x_1=2\pi n+\phi$. Write $y_b-y_1\to z_b$ as $n\to\infty$. The stationary equation relative to its value at $b=1$ gives the limiting equation
$$
 \log b= 2z_b+2\alpha[\sin(\phi+z_b)-\sin\phi]
                          -\log\!\left(\frac{K(\phi+z_b)}{K(\phi)}\right).
                                                               \tag{4}
$$
The derivative of the right hand side is at least $2(1-\alpha)-\alpha/(1-\alpha)=7/6$. Its unique solution satisfies $-(6/7)\log 2\le z_b\le0$. The finite-$n$ equation follows by taking the ratio of $q(x_b)k(x_b)$ and $q(x_1)k(x_1)$ and converges uniformly on compact intervals of $y_b-y_1$. The strict derivative lower bound and the unique finite-$n$ roots imply uniform convergence for $b\in[1/2,1]$.

With $L=\log(1/\lambda)\sim2y_1$, (2) now gives
$$
 \lim_{n\to\infty}\frac{L^2}{4\lambda}(f_{\mathrm{coh}}-f_{\mathrm{cl}})
       = I_\phi:=\int_{1/2}^1\frac{db}{b\,K(\phi+z_b)} .
$$
For $\phi=0$, $K(\phi+z_b)>1$ over the entire interval, so $I_0<\log 2$. For $\phi=\pi$, $K(\phi+z_b)<1$, so $I_\pi>\log 2$. The endpoint Taylor data and leading logarithmic onset agree with the nonoscillatory taper; the slope retains an order-one oscillation between the optimized offsets. This gives a failure of a single asymptotic coherence constant within a smooth family of physical transfer ramps.

## 5. Independent checks

I evaluated the exact normalized ramp at 110 decimal digits. For each $y_1=2\pi n+\phi$ I set $\lambda=q(x_1)k(x_1)$ and solved the other receiver's stationary equation by bisection. The scalar gap agreed with the integral in (2) within $10^{-65}$ in units of $\lambda/y_1^2$. As $n$ grows, the following finite results in those units approach the same limits as $L^2/(4\lambda)$ scaling.

| $n$ | $\phi=0$ | $\phi=\pi$ |
|---:|---:|---:|
| 4 | 0.56165078 | 0.92684637 |
| 32 | 0.55674642 | 0.91623971 |
| 512 | 0.55601766 | 0.91450597 |
| Limit from (4) | 0.55596855 | 0.91438746 |

For the first two computed offsets on each phase sequence ($n=4,8$), the exact Gaussian binary formula and two-mode Fourier lower measurement together agreed with the corresponding scalar gap to within $4\times10^{-18}$ in units of $4\lambda/L^2$. Doubling the angular quadrature from 128 to 256 nodes changed that comparison by less than $10^{-45}$. I also evaluated the unpadded upper inverse forms for $n=4$ on a time grid augmented around the stationary offsets. The largest sampled excess was below $9\times10^{-17}$ in the same units. The analytic domination estimates in §2 apply between sampling points.
