# How fast readout approaches chance when many flips fall in one bin

When a detector retains only the homodyne average and total clicks in each bin, the sign of its first average gives the full leading readout advantage in a dense bin. All later bins together can improve it only at smaller order. This sharpens the [dense-bin bound](selector-driven-pointer-binned-homodyne.md#dense-bins) and complements the [exact finite-bin calculation](selector-driven-pointer-finite-bin-error.md).

## Result

Use the symmetric diagonal qubit with equal initial priors. Each actual flip is registered. Genuine flips at rate $j$ and independent false clicks at rate $d$ are indistinguishable in the observed total. Keep $r=j/(j+d)\in(0,1)$ fixed. Set $\lambda=(j+d)\delta$, the expected total in a bin of width $\delta$, and $\mu=r\lambda=j\delta$, the expected number of genuine flips. The measured first-bin average in unit-drift coordinates is
$$
 Y=X+U^{-1/2}Z,\qquad X=\frac{1}{\delta}\int_0^\delta S_t\,dt,\qquad U=b^2\delta,
$$
where $Z$ is an independent standard normal and $S_t=\pm1$ is the pointer. The accessible record begins at preparation and contains the average and click total in every bin.

Write $e_\infty$ for the optimal all-history error. For $\mu\to\infty$ and $U$ bounded below by a positive constant, including arbitrarily large $U$,
$$
 \frac12-e_\infty
   =\frac{1+O_{r}(\mu^{-1/2})}{2\sqrt{2\pi\mu}}\,
        \sqrt{\frac{U}{U+\mu}} .
 \tag{1}
$$
The implicit constant may also depend on the chosen lower bound for $U$. The two limiting scales are $1/\sqrt{8\pi j\delta}$ when $b^2/j\to\infty$ and $\sqrt U/(2\sqrt{2\pi}\mu)$ when $U/\mu\to0$. The sign of the first measured average achieves (1). The leading term depends on the physical parameters $j,\delta,b$ for every fixed $0<r<1$.

## Readout from the first average

Let $K=n$ be the total in the first bin and $M$ the genuine count there, with $M\mid K=n$ binomial with parameters $n,r$. With $2k\ge2$ genuine flips and initial sign $+1$, the density of $X$ is $(1+x)g_k(x)$, where
$$
 g_k(x)=C_k(1-x^2)^{k-1}\mathbf 1_{\{|x|<1\}},
 \qquad C_k=\frac{\Gamma(k+1/2)}{\sqrt{\pi}\,\Gamma(k)}.
$$
For initial sign $-1$ this density is $(1-x)g_k(x)$. With $2k+1$ flips the density is $g_{k+1}$ under either initial sign. These are the conditional Goldstein–Kac telegraph laws. Ordered Poisson times give uniform simplex spacings, and grouping those spacings by sign gives the beta occupation fractions. At zero flips the laws have atoms at the two initial signs. [Orsingher, telegraph-process probability law](https://doi.org/10.1016/0304-4149(90)90056-X). [Cinque and Orsingher, §2 and equation (2.3)](https://arxiv.org/pdf/2003.04044).

For every observed total $n$, the difference of the first-bin laws is odd in $x$ and nonnegative for $x>0$. A centered Gaussian convolution preserves this sign, since its density at $y-x$ is at least its density at $y+x$ for $x,y>0$. Thus the sign rule is Bayes optimal for that bin, with or without conditioning on its total. Denote the first-bin total variation distance between preparations by $\Delta_1$. Averaging the error of the sign rule over the unconditioned $M\sim\mathrm{Pois}(\mu)$ gives
$$
 \begin{aligned}
 \Delta_1
  &=e^{-\mu}\big(2\Phi(\sqrt U)-1\big)
       +\sum_{k\ge1}\Pr(M=2k)h_k(U),\\
 h_k(U)&=2C_k\int_0^1 x (1-x^2)^{k-1}
                   \big[2\Phi(\sqrt U x)-1\big]\,dx .
 \end{aligned}
 \tag{2}
$$
At $U=\infty$, $h_k=C_k/k=\binom{2k}{k}/4^k$. Summing (2) gives $\Delta_1=e^{-\mu} I_0(\mu)$ and the usual large-$\mu$ leading term $(2\pi\mu)^{-1/2}$. [NIST DLMF, modified Bessel series](https://dlmf.nist.gov/10.25.E2). [NIST DLMF, large-argument expansion](https://dlmf.nist.gov/10.40.E1).

For finite $U>0$, integrating $h_k$ by parts gives
$$
 h_k(U)=\frac{2C_k\sqrt U}{k\sqrt{2\pi}}\int_0^1 (1-x^2)^k e^{-Ux^2/2}\,dx
       =\frac{C_k}{k}\sqrt{\frac U{U+2k}}\big(1+O(k^{-1})\big).
 \tag{3}
$$
For the relative error uniformly in $U$, compare with the integral of $\exp[-(k+U/2)x^2]$ on the positive half-line. On $0\le x\le1/2$ the difference of the integrands is bounded by a constant times $kx^4\exp[-(k+U/2)x^2]$. On the remaining range the Gaussian integral is exponentially small relative to its full value. The relative error is therefore $O(k/(k+U/2)^2)$ plus an exponentially small term.

Equation (3) and Stirling's formula give the leading term for the Poisson sum. In detail, on $M\in[\mu/2,3\mu/2]$, Taylor expand $v(m)=m^{-1/2}\sqrt{U/(U+m)}$ around $\mu$. Its first and second derivatives there are bounded by constants times $v(\mu)/\mu$ and $v(\mu)/\mu^2$. The even probability is $(1+e^{-2\mu})/2$, its unnormalized centered first moment is $-\mu e^{-2\mu}$, and its centered second moment is bounded by $\mu$. The Poisson tails are exponentially small, since the conditional contributions in (2) are bounded by a constant times $\min(1,\sqrt U)$ even off the central interval. Together these estimates give
$$
 \Delta_1=\frac{1+O(\mu^{-1})}{\sqrt{2\pi\mu}}\sqrt{\frac{U}{U+\mu}} .
 \tag{4}
$$

## Bounding the value of later bins

Give the decoder the first-bin terminal sign along with the actual first-bin observations. It can simulate all later observations from that sign using independent Markov increments, so the total variation distance $\Delta_{\rm end}$ of this augmented experiment bounds the all-history distance from above.

Conditional on $K=n$, put $q_m=\Pr(M=m\mid K=n)$ and write the even and odd density mixtures
$$
 E_n(x)=\sum_{k\ge1}q_{2k}g_k(x),\qquad O_n(x)=\sum_{k\ge0}q_{2k+1}g_{k+1}(x).
$$
In the block where the terminal sign is $+1$, the difference of the two preparations' laws is the sum of an odd measure $A_n$ and an even measure $B_n$,
$$
 \begin{aligned}
 A_n&=xE_n(x)\,dx+\tfrac12 q_0(\delta_1-\delta_{-1}),\\
 B_n&=(E_n(x)-O_n(x))\,dx+\tfrac12 q_0(\delta_1+\delta_{-1}).
 \end{aligned}
$$
The other terminal block is the sign-reversed reflection of the first. After Gaussian convolution, the first-bin distance without the terminal sign is $\|A_n*G_U\|_1$ and the distance with it is $\|(A_n+B_n)*G_U\|_1$. Here $\|\cdot\|_1$ is the full variation norm and $G_U$ is the centered normal measure of variance $1/U$. The conditional gain is at most $\|B_n*G_U\|_1$.

To bound the even measure, let $F_m=g_{\max(1,\lceil m/2\rceil)}$, including $F_0=g_1$, and put $H_n=\mathbb E[(-1)^M F_M]$ for a binomial $M$ with parameters $n,r$. Then $B_n$ differs from the measure of density $H_n$ by a measure of norm at most $2(1-r)^n$. Exposing the last Bernoulli trial gives
$$
 H_n=(1-2r)H_{n-1}
    -r\,\mathbb E[(-1)^L(F_{L+1}-F_L)],\qquad L\sim\mathrm{Bin}(n-1,r).
 \tag{5}
$$
Adjacent shapes differ only in steps $g_k\mapsto g_{k+1}$. Their ratio is $(1+1/(2k))(1-x^2)$, so the moments $\mathbb E_{g_k}x^2=1/(2k+1)$ and $\mathbb E_{g_k}x^4=3/[(2k+1)(2k+3)]$ give
$$
 \|F_{m+1}-F_m\|_1\le\frac{C}{1+m},\qquad
 \int x^2 |F_{m+1}(x)-F_m(x)|\,dx\le\frac{C}{(1+m)^2}.
$$
Each difference is even and integrates to zero. After convolution, subtracting the constant and first-order translation terms of the Gaussian kernel bounds its norm by a constant times $U/(1+m)^2$. This uses $\|G_U''\|_1=U\mathbb E|Z^2-1|$ for the Gaussian density. The other bound $C/(1+m)$ also holds by contraction. Binomial concentration bounds the expectations of $(1+L)^{-a}$ by $O_r((1+n)^{-a})$ for $a=1,2$. Iterating (5), the terms with index below $n/2$ are exponentially damped since $|1-2r|<1$. The other terms have a summable geometric factor times the adjacent-shape bound at order $n$. Averaging over the Poisson total $K$ gives, for positive constants depending on $r$,
$$
 0\le\Delta_{\rm end}-\Delta_1
 \le C_r\left(\min\left\{\frac1\mu,\frac U{\mu^2}\right\}
                 + e^{-c_r\mu}\right),\qquad \mu\ge1 .
 \tag{6}
$$
Divide (6) by (4), using the first branch for $U\ge\mu$ and the second for $U\le\mu$. For $U$ bounded below, the relative difference is $O_r(\mu^{-1/2})$ uniformly. The equal-prior relation $1/2-e_\infty=\Delta_\infty/2$ and the bounds $\Delta_1\le\Delta_\infty\le\Delta_{\rm end}$ prove (1).

The distinction between genuine and background clicks matters to the hypothesis of (5). If $r=1$, every observed total gives the true flip parity. Multiplying each homodyne average by the parity from all bins before it yields independent corrected samples conditional on the initial sign. Their mean is that sign times $(1-e^{-2\mu})/(2\mu)$. For each finite $\mu$ and $U>0$, the infinite corrected average then identifies the initial state almost surely. Equation (1) concerns the case with a fixed positive fraction of background clicks.

## Independent checks

At $\mu=2048$, direct quadrature of (2), divided by the leading expression in (4), gave $1.00000024$, $1.00007632$ and $1.00006645$ at $U/\mu=0.001,1,20$, respectively. For the noiseless comparison the Poisson quadrature agreed with the scaled Bessel form to within $1.5\times10^{-14}$ at $\mu=32,128,512,2048$.

A separate integration of the two conditional mixtures at $n=1024$ and $U=\infty$ gave the following values. Both columns approach $(2\pi)^{-1/2}=0.39894228\ldots$. With Gaussian smoothing at $n=128$, $r=1/2$, and $U=16$, the unscaled distances were $0.02218909$ with the first average and $0.02219761$ with the supplied terminal sign.

| Genuine fraction $r$ | $\sqrt{nr}\,\Delta_1$ conditional on $K=n$ | $\sqrt{nr}\,\Delta_{\rm end}$ conditional on $K=n$ |
| ---: | ---: | ---: |
| $0.25$ | $0.39899113$ | $0.39918655$ |
| $0.50$ | $0.39889358$ | $0.39899105$ |
| $0.75$ | $0.39886112$ | $0.39892616$ |
