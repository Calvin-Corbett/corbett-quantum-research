# Broad-pointer timing with an infinitely flat release ramp

A release ramp that is flat to every order at its endpoints has a different broad-pointer limit from the [quintic aperture](selector-broad-pointer-slot-scaling.md). For the standard flat ramp, both coherent and classical slot readout gain $4\lambda/\log(1/\lambda)$ over the slot-only coefficient at leading order, where $\lambda=h/(2\sigma)$, $h$ is the release spacing and $\sigma$ is the pointer width. The coherent coefficient exceeds the classical one by
$$
 f_{\rm coh}-f_{\rm cl}\ \sim\
           \frac{4\lambda\log 2}{[\log(1/\lambda)]^2}.
                                                               \tag{1}
$$
Thus coherence contributes at a smaller order for this flat ramp. The result gives both an upper and a lower bound on the optimized receiver.

This extends the periodic private-record calculation for the continuum question from [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). The symbol $f$ denotes the bulk coefficient of the success probability after scaling by $\delta/h$, with $\delta$ the target bin width. The broad-pointer limit here is taken on that fine-bin coefficient. The binary and weighted square-root measurements used in the proof are established. [Helstrom](https://ntrs.nasa.gov/citations/19710027625), [Nakahira, Kato and Usuda](https://doi.org/10.1103/PhysRevA.91.012318).

## 1. The flat ramp and the scalar problem

Use the same periodic two-guide transfer and calibrated pointer as in the [periodic aperture analysis](selector-periodic-release-slot-coherence-gain.md). In each cell replace the quintic ramp by
$$
 G(x)=\frac{e^{-\gamma/x^\nu}}
             {e^{-\gamma/x^\nu}+e^{-\gamma/(1-x)^\nu}},
 \qquad \vartheta(x)=\frac{\pi}{2}G(x),\quad 0<x<1 ,
$$
where $\gamma,\nu>0$ are fixed. Extend $G$ by zero at the left and one at the right. Every derivative of the ramp vanishes at the endpoints. Reflection exchanges the two guide weights. If $x\in[0,1/2]$ denotes distance from the nearer slot center in release-spacing units, the neighboring slot amplitude is $\sin\vartheta(x)$, with
$$
 \log\vartheta(x)=-\gamma/x^\nu+\log a+O(x),
 \qquad \vartheta'(x)/\vartheta(x)=\gamma\nu/x^{\nu+1}+O(1),
 \qquad a=(\pi/2)e^\gamma .
$$

Set $L=\log(1/\lambda)$ and define
$$
 F_b(\lambda)=\max_{0\le x\le1/2}\{2\lambda x-b\,\vartheta(x)^2\},
 \qquad b\in\{1,1/2\}.
$$
For small $\lambda$ the maximizer $x_b$ is close to zero and satisfies $b\,\vartheta(x_b)\vartheta'(x_b)=\lambda$. This follows from monotonicity of $\vartheta\vartheta'$ on a small fixed interval near zero and positivity of $\vartheta$ outside that interval. We prove
$$
 f_{\rm cl}=1+F_1(\lambda)+o(\lambda L^{-1-1/\nu}),\qquad
 f_{\rm coh}=1+F_{1/2}(\lambda)+o(\lambda L^{-1-1/\nu}).
                                                               \tag{2}
$$
The remainders are small enough to resolve the difference in (1).

Only the first two local Hermite modes are needed to this accuracy. The omitted Gaussian vector and its spatial derivative have norms $O(\lambda^2)$ on a cell, from the displaced-state coefficients. The positive variation envelope of the omitted density has trace $O(\lambda^4)$. Combining it with the retained envelope as in the [periodic truncation bound](selector-periodic-release-slot-coherence-gain.md#3-correct-for-the-time-grid-and-pointer-truncation) costs $O(\lambda^2)$, smaller than the error in (2). All lower measurements on the two modes extend to the full pointer space.

## 2. Lower bounds at the selected offsets

With classical slots, its single-slot density at offset $x$ is $\cos^2\vartheta(x)|\phi_x\rangle\langle\phi_x|$. A binary test on the two offsets $\pm x_1$ has success coefficient
$$
 \cos^2\vartheta(x_1)\bigl(1+\sqrt{1-e^{-4\lambda^2 x_1^2}}\bigr)
 =1+F_1(\lambda)+o(\lambda L^{-1-1/\nu}).
$$
The stationarity equation gives $x_b\asymp L^{-1/\nu}$ and $\vartheta(x_b)^2=O(\lambda L^{-1-1/\nu})$, which control the Taylor remainder.

For coherent slots put $x=x_{1/2}$ and use the two Fourier state vectors $v_\pm(\theta)$ for offsets $\pm x$ from the same slot center. They have central first-mode amplitudes $\pm\lambda x$ to leading order. The neighboring slot has ground amplitude $\sin\vartheta(x)$ and first-mode amplitude $O(\lambda\vartheta(x))$. Put $S=(v_+v_+^\dagger+v_-v_-^\dagger)/2$. The lattice translates of the two seeds $S^{-1/2}v_\pm/\sqrt2$ have total effect at most identity by the [Fourier-space frame bound](selector-periodic-release-slot-coherence-gain.md#2-bounds-on-the-infinite-periodic-array). Their success per cell is at least the square of the angle average of $\operatorname{tr}\sqrt S$.

At the accuracy required for (2), the trace of $S$ is $1+2\cos\vartheta(x)\sin\vartheta(x)\cos\theta$ and the square root of its determinant is $\lambda x$. The latter comes from the opposite central first-mode amplitudes; the nearby corrections are $O(\lambda\vartheta(x)+\lambda x\vartheta(x))$. With $\operatorname{tr}\sqrt S=\sqrt{\operatorname{tr}S+2\sqrt{\det S}}$, the linear harmonic averages to zero and its quadratic contribution is $-\vartheta(x)^2/4$. Squaring the resulting mean gives $1+2\lambda x-\vartheta(x)^2/2+o(\lambda L^{-1-1/\nu})$, the coherent lower bound in (2).

## 3. Matching upper envelopes

For the classical receiver, use the diagonal majorant with entries $1+H$ and $B$, where
$$
 B=\lambda x_1,\qquad H=\lambda x_1-\vartheta(x_1)^2+\varepsilon\lambda L^{-1-1/\nu}
$$
and $\varepsilon>0$ is fixed. Near zero, the inverse quadratic form of the local vector in this envelope is $1-H-\vartheta(x)^2+\lambda^2x^2/B$, up to an error $o(\lambda L^{-1-1/\nu})$. Here and below the expansion can be used uniformly on the region $\vartheta(x)\le\lambda^{1/3}$. For this first expansion, the quartic error from replacing $\cos^2\vartheta$ is $O(\lambda^{4/3})$, and the neglected first-mode variation is $O((\lambda/x_1)\lambda^{2/3})$.

The function $\lambda x^2/x_1-\vartheta(x)^2$ reaches its maximum at $x_1$ on that region. Its derivative changes sign there because $\vartheta(x)\vartheta'(x)/x$ is strictly increasing near zero. On the rest of the aperture the ground loss is at least a constant times $\lambda^{2/3}$, which dominates the first-mode term of size at most $C\lambda L^{1/\nu}$. Thus the majorant is feasible for small $\lambda$. Its trace is $1+F_1(\lambda)+\varepsilon\lambda L^{-1-1/\nu}$.

For the coherent receiver set $x_*=x_{1/2}$ and use the positive diagonal Fourier symbol
$$
 Y_{00}(\theta)=1+H+\beta\cos\theta,\qquad Y_{11}(\theta)=B,
 \qquad
 \beta=\vartheta(x_*),\quad B=\lambda x_*,
 \quad H=\lambda x_*-\beta^2/2+\varepsilon\lambda L^{-1-1/\nu}.
$$
The angle-averaged inverse quadratic form of each vector, in the region $\vartheta(x)\le\lambda^{1/3}$, is
$$
 1-H+\beta^2/2-\beta\vartheta(x)+\lambda^2x^2/B
       +o(\lambda L^{-1-1/\nu}).                             \tag{3}
$$
In the ground component, the first harmonic gives $-\beta\cos\vartheta(x)\sin\vartheta(x)$ before expansion, and the quadratic term of the inverse symbol gives $\beta^2/2$. The replacement error $O(\beta\vartheta(x)^3)$ and the mixed inverse-symbol remainder $O(H^2+H\beta+\beta^3)$ are both smaller than the order shown. In the first Hermite mode the angular average eliminates the interference between the two contributions. The remaining displacement correction costs at most $C\lambda^2\vartheta(x)^2/B$.

The function $\lambda x^2/x_*-\beta\vartheta(x)$ is maximized at $x_*$ since $\vartheta'(x)/x$ is strictly increasing near zero and $\beta\vartheta'(x_*)=2\lambda$. Both derivative monotonicities used here follow by differentiating the exponential onset. On the outer region $\vartheta(x)\ge\lambda^{1/3}$, the negative term in the ground contribution is at least $c\beta\lambda^{1/3}$, larger than $C\lambda L^{1/\nu}$ for small $\lambda$. The rank-one criterion therefore holds throughout the cell. The mean trace of the symbol is $1+F_{1/2}(\lambda)+\varepsilon\lambda L^{-1-1/\nu}$. Letting $\varepsilon\downarrow0$ in the two envelopes proves (2).

## 4. The logarithmic coefficients

Put $k=2\gamma$, $y_b=k/x_b^\nu$, and
$$
 c_b=\log\!\left(\frac{b a^2\gamma\nu}{k^{1+1/\nu}}\right).
$$
The stationarity equation gives $y_b=L+(1+1/\nu)\log L+c_b+o(1)$. At its maximizer, $b\vartheta(x_b)^2=2\lambda x_b/(\nu y_b)\,[1+o(1)]$. Consequently
$$
 F_b(\lambda)
 =2\lambda k^{1/\nu}L^{-1/\nu}
  \left[1-\frac{(1+1/\nu)\log L+c_b+1}{\nu L}
               +o(L^{-1})\right].
                                                               \tag{4}
$$
This is the logarithmic inversion associated with a negative-branch Lambert equation. It also follows directly by inserting the first estimate $y_b\sim L$ into its logarithmic equation. [Corless et al.](https://doi.org/10.1007/BF02124750).

Because $c_{1/2}=c_1-\log2$, (2) and (4) give
$$
 f_{\rm coh}-f_{\rm cl}\ \sim\
      \frac{2\lambda (2\gamma)^{1/\nu}\log2}{\nu L^{1+1/\nu}}.
$$
Setting $\gamma=\nu=1$ gives (1). The leading scale depends on the flatness of the aperture. For each fixed flat ramp in this family, the relative coherence gain above the slot-only improvement tends to zero. The [slope criterion and counterexample](selector-flat-ramp-slope-condition.md) show how the finer coefficient depends on variation of the log slope near the optimized offsets.

## 5. Independent checks

For $\gamma=\nu=1$ I found $x_b$ by bisection on the exact logarithmic derivative equation. At $L=32,64,128,256$, the values of $L F_1/(4\lambda)$ were $0.760568$, $0.851074$, $0.911498$ and $0.949122$. The values of $L^2(F_{1/2}-F_1)/(4\lambda)$ were $0.427625$, $0.520463$, $0.587072$ and $0.630686$, approaching $\log2=0.693147$.

At those offsets I separately evaluated the exact Gaussian binary formula and the two-mode Fourier measurement integrals. Each scaled lower certificate agreed with its scalar model to within $2\times10^{-14}$ at $L\ge32$. Changing the angular quadrature from $128$ to $256$ nodes changed the scaled coherent result by less than $10^{-20}$. I also evaluated the trial upper inverse forms on a time grid including both optimizing offsets. At $L=32$ their largest sampled excess, in units of $4\lambda/L^2$, was $2.89\times10^{-13}$. These are numerical checks of the explicit certificates. The uniform interval bound used for the theorem is the analytic one in §3.
