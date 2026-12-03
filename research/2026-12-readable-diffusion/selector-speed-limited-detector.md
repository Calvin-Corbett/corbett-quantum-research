# The best speed-limited path for a moving selector detector

The [moving-detector theorem](selector-moving-detector-readout.md) says that a prescribed path reads the weight of the velocity interval it sweeps. Here the detector starts at the original site and has a speed limit and deadline. The optimal interval can be computed by a one-dimensional search. An optimal path can use at most one reversal at full speed, with the smaller excursion first. The result covers the full marked state as well as the classical report.

## Reachable velocity intervals

Use the previous moving-region regime with packet age $L$, duration $\gamma L$, and sublinear detector radius $R_L=L^\alpha$ with $1/2<\alpha<1$. The detector center is $L c(t/L)$, with $c(0)=0$ and $|c'(s)|\le b$ almost everywhere for a fixed speed bound $b>0$. The velocity coordinate is $c(s)/(1+s)$. The path is prescribed before readout. A coherent meter and the same action allowance as in the moving-detector theorem are available. The group-velocity law is the same one used in [free continuous-time walk limits](https://arxiv.org/abs/quant-ph/0409042).

Write $[-bx,by]$ for the proposed velocity interval, with $x,y\ge0$, and put $\Gamma=1+\gamma$. The minimum deadline in the coordinate $\Gamma$ is
$$
\Gamma_{\min}(x,y)=
 \frac{1+\min(x,y)}{(1-x)(1-y)},\qquad x,y<1 .
$$
An endpoint equal to one cannot be reached in finite time. To see the formula, first take the order negative then positive. The earliest time $s_1$ to reach $-bx$ in velocity coordinates satisfies $1+s_1\ge1/(1-x)$. If the detector later reaches $by$ at $s_2$, the speed limit across those two physical positions gives
$$
(1-y)(1+s_2)\ge(1+x)(1+s_1).
$$
Both bounds are equalities for a path at speed $b$ first to the negative endpoint, then at speed $b$ in the other direction. Reversing the order puts $1+y$ in the numerator. Taking the better order gives the formula. Along these straight legs the velocity coordinate is monotone, so no unintended larger excursion is required. Extra waiting cannot improve the deadline.

For optimization let $x$ denote the smaller magnitude and $y$ the larger. The optimal frontier for a fixed deadline is
$$
y(x)=1-\frac{1+x}{\Gamma(1-x)},\qquad
0\le x\le x_{\rm B},\qquad
x_{\rm B}=\frac{2\Gamma+1-\sqrt{8\Gamma+1}}{2\Gamma}.
$$
The right endpoint is the balanced excursion and $x=0$ gives a single direction. For any velocity law one evaluates both sign assignments of the endpoint lengths on this one-dimensional frontier and takes the maximum captured weight. For a symmetric law, let $G(z)=\mu([0,z])$ for $z\ge0$. The maximum captured weight is then
$$
p_*(b,\gamma)=\max_{0\le x\le x_{\rm B}}\big[G(bx)+G(by(x))\big].
$$
The limiting optimal equal-prior label error is $(1-p_*)/2$.

This optimization also bounds sequences of prescribed paths that depend on $L$. They have a uniformly convergent subsequence by the common speed bound and initial position. The missed-velocity argument for the moving detector applies to windows with positive separation from the limiting path's velocity interval, uniformly along that subsequence. Thus microscopic changes of a prescribed path cannot exceed the captured weight given by the frontier. The construction for a fixed maximizing path attains the bound.

## Why the same path optimizes the full marked state

The [static full-instrument error](selector-ballistic-instrument.md#the-exact-static-optimization), $\mathcal F(q)$, is nondecreasing in the missed weight $q$. To see this take $q_1\le q_2$ and start with the more accessible split $q_1$. A local excitation-preserving unitary can split the accessible mode between a selected mode and a spare local mode, leaving accessible weight $1-q_2$ in the selected one. The spare local contribution and the original exterior contribution form a single normalized exterior mode of squared weight $q_2$. Leave the spare mode alone during a static instrument for that weaker split, then undo the initial local unitary and, if used, discard the spare register. The ideal marked state maps back to the original code, and the error cannot increase under this final local channel. Hence $\mathcal F(q_1)\le\mathcal F(q_2)$.

The same maximizing path therefore attains full marked-instrument error $\mathcal F(1-p_*)$ in the large-age limit. The geometry sets the accessible weight, and the coherent meter in the moving construction supplies the optimal static operation on that weight.

## A lattice threshold for turning back

For an initial site excitation the largest group speed is $V=2|g|$ and the free velocity law is [arcsine](https://arxiv.org/abs/quant-ph/0408140). Thus $G(z)=\arcsin(\min\{1,z/V\})/\pi$. Let $\beta=b/V$. If $\beta\le1$, no finite-deadline trajectory clips the velocity support. The one-direction optimum changes to an interior one-turn optimum exactly when
$$
\gamma>\gamma_*=\frac{3}{1+\sqrt{4-3\beta^2}} .
$$

For the proof, write $C(x)=2/[\Gamma(1-x)^2]=-y'(x)$. The derivative of captured weight is positive exactly when
$$
H(x)=\frac{1}{C(x)}
     \sqrt{\frac{1-\beta^2 y(x)^2}{1-\beta^2x^2}}>1 .
$$
The logarithmic derivative of $H$ is
$$
-\frac{2}{1-x}+\frac{\beta^2yC}{1-\beta^2y^2}
                  +\frac{\beta^2x}{1-\beta^2x^2}.
$$
For $\beta^2\le1$ this is bounded above by its value at one. Using $1-y=(1+x)/[\Gamma(1-x)]$, that value has numerator $-2-x+2y/(1+y)$ over $(1-x)(1+x)$, and is strictly negative. Thus $H$ is strictly decreasing, and $H(x_{\rm B})=(1+x_{\rm B})/2<1$. At the one-direction endpoint, $H(0)=\tfrac12\sqrt{(1+\gamma)^2-\beta^2\gamma^2}$. Solving $H(0)=1$ gives the threshold.

At the maximum lattice group speed, $\gamma_*=3/2$. A detector that has one packet age to move should go in one direction, reproducing the captured weight $1/6$ from the [example path](selector-moving-detector-readout.md#example-and-checks). With two packet ages, the optimal first excursion has normalized length about $0.087834$, the second about $0.602473$, and the captured mass is about $0.233812$.

If $b>V$, full velocity coverage is possible at a finite deadline. Setting $x=y=V/b$ in the reachability condition gives the minimum
$$
\gamma_{\rm full}=\frac{1+V/b}{(1-V/b)^2}-1 .
$$
For example a detector twice as fast as the largest lattice group velocity needs five packet ages to cover the whole band. For intermediate deadlines the one-dimensional optimization remains explicit. In the unclipped region let $s=1-x$, $B=2/\Gamma$, and $D=1+1/\Gamma$, so $y=D-B/s$. Interior candidates solve
$$
(1-\beta^2D^2)s^4+2\beta^2DB\,s^3-2\beta^2B^2s+B^2(\beta^2-1)=0.
$$
This is the squared positive derivative-ratio equation. Select roots in the allowed interval with $b y<V$. Compare them with the endpoints and, when present, the point where $b y=V$. The clipped segment has monotone captured weight up to that point, so this finite candidate set suffices.

## A Gaussian threshold and a long-deadline law

For a centered free Gaussian with velocity standard deviation $\sigma_v$, $G(z)=\frac12\operatorname{erf}(z/(\sqrt2\sigma_v))$. For the free Gaussian preparation see [Robinett, Doncheski and Bassett](https://arxiv.org/abs/quant-ph/0502097). The derivative of captured weight compares the density ratio at $bx$ and $by$ to $C(x)$. The ratio
$$
\exp\!\left[\frac{b^2}{2\sigma_v^2}(y(x)^2-x^2)\right]
$$
decreases along the frontier, while $C(x)$ increases. A one-turn optimum therefore exists exactly when
$$
\exp\!\left[\frac{b^2}{2\sigma_v^2}
           \left(\frac{\gamma}{1+\gamma}\right)^2\right]>\frac{2}{1+\gamma}.
$$
When this holds, the optimal $x$ is the unique interior solution of equality between the ratio and $C(x)$; otherwise the straight path is optimal.

For a lattice detector traveling exactly at the band speed $V$, the late-arrival limit still has positive error at every finite $\gamma$. Its subsequent large-$\gamma$ behavior can be computed explicitly. At the optimum put $s=1-x$ and $z=1-y$. Both vanish as $\gamma\to\infty$, since the balanced path already captures weight approaching one. The frontier gives $sz=(2-s)/\Gamma\sim2/\Gamma$. The missed arcsine weight is asymptotic to $\sqrt2(\sqrt s+\sqrt z)/\pi$. The lower bound from the arithmetic-geometric mean is achieved to leading order by the balanced path. Thus
$$
q_*\sim \frac{2^{7/4}}{\pi}\,(1+\gamma)^{-1/4}.
$$
The optimal label error is $q_*/2$. The [full-instrument small-tail law](selector-ballistic-instrument.md#the-ballistic-limit-and-the-fourth-power-radius-law) gives a full marked error asymptotic to $(1+\sqrt2)2^{7/8}(1+\gamma)^{-1/8}/(2\sqrt\pi)$. These large-deadline statements take the packet age large first at each fixed deadline ratio. A sub-band speed limit instead leaves a nonzero missed weight even as the deadline ratio increases. Above the band speed, the finite full-coverage deadline applies.

Standalone computations checked the reachable-interval inequality on 1,500 admissible paths and checked the Gaussian and lattice optimizers against a dense frontier scan at 440 parameter pairs. They also checked the long-deadline coefficient. The result concerns planned paths and a coherent meter with the stated action allowance. The [adaptive readout comparison](selector-adaptive-detector-readout.md) proves that feedback preserves the optimal label bound. It also gives a strict full-instrument improvement by randomizing over two prescribed paths and discarding the path record.
