# The variance cost of exact readout across a kick interval

A clock that records a hidden real displacement through a unitary shift needs a positive gap between the two conditional kick supports for exact binary readout. The variance cost depends on the whole set of cross-label differences. Let $\Delta$ be the smallest positive difference between the two supports and let $K$ be the generator standard deviation. One fixed difference costs $K\Delta=\pi/2$. If the differences fill $[\Delta,\Delta+w]$ for any $w>0$, exact readout requires $K\Delta>\sqrt{3}\pi/2$. The latter constant is approached as $w/\Delta\downarrow0$. When the differences fill $[\Delta,\infty)$, the sharp threshold is $K\Delta=\pi$.

[The first-order variance cost of exact continuum readout](selector-gaussian-clock-exact-readout-variance-slope.md) gives the sharp correction to this shrinking-interval threshold.

This extends the [support-gap criterion](selector-gaussian-clock-sign-probe-dual-bound.md#exact-readability-requires-separated-supports) for the shift-only clock in [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). The isolated-difference quantum speed bound and the half-line Fourier bound are established results. The finite-interval result below gives the intermediate threshold as the interval shrinks.

## The interval problem

The earlier criterion reduces exact readout to orthogonality of the translated states for every pair of kicks with different labels. Their overlap is the characteristic function of the generator law at the difference of the kicks. Centering the generator changes only a phase. Set $X=\Delta(P-\langle P\rangle)$ for generator $P$ and write $\chi(t)=\mathbb E[e^{itX}]$. If the cross-label differences fill $[\Delta,\Delta+w]$, exact readout is equivalent to $\chi=0$ on $[1,1+\eta]$ for $\eta=w/\Delta$. For example, two supports $[-w/2,0]$ and $[\Delta,\Delta+w/2]$ have exactly this difference interval. Denote the minimum of $\mathbb E[X^2]$ over the centered laws with this zero interval by $V(\eta)$.

A minimum exists in the class of all generator laws. The Dirichlet pulse from the support-gap criterion gives a feasible law of variance $\pi^2$ after scaling. A minimizing sequence therefore has bounded second moments, so it is tight and its first moments are uniformly integrable. A weak limit is centered, satisfies each constraint by continuity of $e^{itX}$ against weak convergence, and has second moment at most the lower limit of the second moments in the sequence. Each law can be realized by a multiplication generator and a normalized input in its cyclic space. For canonical momentum one can convolve the law with a narrow centered Gaussian. This preserves the zeros, adds arbitrarily small variance, and gives a density realized by taking its square root as the momentum amplitude. The variance infimum for canonical momentum is consequently the same.

## A lower bound from the near end of the interval

Finite second moment implies that $\chi$ is twice continuously differentiable. Any nonzero interval of zeros starting at $1$ therefore forces $\chi(1)=\chi'(1)=\chi''(1)=0$. Put $u=2X/\pi$. The real parts of these constraints give
$$
 \mathbb E\cos(\pi u/2)
 =\mathbb E[u\sin(\pi u/2)]
 =\mathbb E[u^2\cos(\pi u/2)]=0 .
$$
Consider the even function
$$
 F(u)=u^2-3+\frac{10-2u^2}{\pi}\cos(\pi u/2)+2u\sin(\pi u/2).
 \tag{1}
$$
The coefficients make $F$ tangent to zero at $u=1$ and $u=3$. The function is positive away from $\{\pm1,\pm3\}$. For $u\ge6$ a lower bound is the positive increasing quadratic $(1-2/\pi)u^2-2u+10/\pi-3$. On $[0,6]$, the [interval verifier](verify-kick-gap-variance.py) checks strict convexity within $1/10$ of the two roots and direct positivity on the complement. The root values and the zero derivatives are exact. The check covers the complement in 334 cells with interval-enclosed trigonometric functions.

Taking expectations in (1) gives $\mathbb E[X^2]\ge3\pi^2/4$. Equality requires support in $\{\pm\pi/2,\pm3\pi/2\}$. Such a law has an analytic characteristic function and cannot have an interval of zeros since $\chi(0)=1$. Attainment of the variance minimum thus gives $V(\eta)>3\pi^2/4$ for every $\eta>0$.

## A probe approaching the bound for a shrinking interval

Use period $4$ and frequencies $\omega_n=\pi n/2$. Begin with $\psi(t)=\cos^3(\pi t/2)$, the characteristic function of a sum of three independent signs taking values $\pm\pi/2$. Its variance is $3\pi^2/4$, and it has cubic zeros at $t=\pm1$. We can widen both zeros into intervals while changing the variance by only $O(\eta)$.

Choose a smooth, even cutoff $\theta$ supported in $(-2,2)$ and equal to $1$ on $[-1,1]$. For $0<\eta<1/8$, remove the part
$$
 H_\eta(t)=\psi(t)\big[\theta((t-1)/\eta)+\theta((t+1)/\eta)\big]
$$
on $[-2,2]$ and extend it periodically. Then $\psi-H_\eta$ is zero on $[1-\eta,1+\eta]$. Write $a_n$ for the Fourier coefficients of $H_\eta$. The cubic zero bounds its $L^1$ norm by $O(\eta^4)$ and the $L^1$ norm of its fourth derivative by $O(1)$. Integration by parts four times, together with the first bound, gives
$$
 |a_n|\le C\eta^4(1+|n|\eta)^{-4},\qquad
 \sum_n |a_n|=O(\eta^3),\qquad
 \sum_n(1+n^2)|a_n|=O(\eta).
 \tag{2}
$$

To keep the remaining function a characteristic function, restore nonnegativity of its Fourier coefficients without filling the zeros. Pick a fixed real even smooth bump of positive integral supported in $(-1/8,1/8)$ on the period-$4$ circle. Its normalized autocorrelation $R$ has $R(0)=1$, vanishes near the two removed intervals, and has nonnegative Fourier coefficients $r_n$ with $r_0>0$. Add
$$
 R(t)\sum_n\frac{|a_n|}{r_0}e^{i\omega_n t}
$$
to $\psi-H_\eta$. The added function vanishes on the entire needed interval, and its $n$th coefficient is at least $|a_n|$ by the term with autocorrelation coefficient $r_0$. The combined function has symmetric nonnegative coefficients. Dividing by its value at zero, $1+O(\eta^3)$, makes them a probability law on the frequencies $\omega_n$. The weighted coefficient change is $O(\eta)$ by (2), since $R$ has finite $\sum_n(1+n^2)r_n$ and convolution preserves this weighted summability. The resulting clock has exact readout and $V(\eta)\le3\pi^2/4+O(\eta)$. This proves the thin-interval limit.

## The isolated pair, the half-line, and finite detectors

With only the constraint $\chi(1)=0$, the generator-variance speed bound gives $V(0)=\pi^2/4$, attained by equal mass at $\pm\pi/2$. Equivalently, $x^2\ge\pi^2/4-\pi\cos x$ for real $x$. The difference is even and has its minimum at $\pi/2$, since $2x-\pi\sin x$ is nonpositive on $[0,\pi/2]$ and positive above $\pi/2$. Thus the exact variance threshold is discontinuous when a single difference becomes a nonzero interval. [Anandan and Aharonov, geometry of quantum evolution](https://doi.org/10.1103/PhysRevLett.65.1697).

For the half-line, $\chi(t)=0$ at all $|t|\ge1$. Such a characteristic function is integrable, so Fourier inversion gives a density. The one-dimensional compact-support minimum-variance theorem gives $\mathbb E[X^2]\ge\pi^2$. Its extremizer is the autocorrelation of the first Dirichlet mode on a position interval of length $1$, the probe used in the gap criterion. Also $V(\eta)\uparrow\pi^2$ as $\eta\to\infty$. Indeed the minima are monotone and bounded above by $\pi^2$. A weak limit of minimizing laws along any sequence $\eta\to\infty$ satisfies the half-line constraints and has variance at most the limit of the minima. [Bohman, approximate Fourier analysis](https://doi.org/10.1007/BF02592003), [Ehm, Gneiting and Richards, Theorem 5.1](https://doi.org/10.1090/S0002-9947-04-03502-0).

A finite-level generator has an analytic characteristic function, precluding exact readout for every difference interval of positive length. The thin-interval probe above uses a countably infinite spectrum and its weights decay faster than any inverse power because both cutoffs are smooth. Finite truncations retain this rate in their error bound. If the discarded spectral mass is $\delta$, write $Q$ for the retained spectral projection. The normalized truncated orbit is $Q\phi_z/\sqrt{1-\delta}$ for every kick. An effect $M_{\rm wrong}$ of the exact receiver satisfies $M_{\rm wrong}^{1/2}\phi_z=0$ on the corresponding kick support. Its compression to the retained space therefore gives wrong-decision probability at most
$$
 \frac{\|M_{\rm wrong}^{1/2}(I-Q)\phi_z\|^2}{1-\delta}
 \le \frac{\delta}{1-\delta}
$$
uniformly over that support. A symmetric cutoff leaves the mean unchanged and cannot raise the variance. This produces arbitrarily accurate finite detectors with the same variance budget as the exact countable-spectrum construction.

The jump at $\eta=0$ concerns exactness. For the two interval supports in the first section, the equal two-level probe at $K\Delta=\pi/2$ can measure in the orthogonal basis of the shifts $0$ and $\Delta$. A kick at distance $d\le w/2$ from its reference shift has wrong-decision probability $\sin^2(\pi d/(2\Delta))\le(\pi\eta/4)^2$. Thus at the isolated-pair variance, a two-level detector can already make the error tend to zero as the supports shrink.

[Error rates on either side of the continuum readout threshold](selector-gaussian-clock-kick-interval-error-rates.md) proves matching quadratic and quartic error rates for uniform kick intervals below and at the continuum threshold, respectively.

To reproduce the pointwise check, run the verifier in this directory with Python and mpmath installed.

~~~sh
python verify-kick-gap-variance.py
~~~
