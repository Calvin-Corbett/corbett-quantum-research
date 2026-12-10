# How rare background clicks must be to preserve parity readout

When a dense bin contains many genuine flips, its integrated homodyne current carries only a small amount of information about the initial sign. The click totals can align that information across bins if they track the genuine flip parity. A false click reverses the alignment, and the reversal is hidden. The threshold is set by how many false clicks arrive over the number of bins needed to read the sign.

## Threshold and limiting error

Use the symmetric diagonal qubit with equal preparation probabilities. Each genuine flip is registered, and each bin contains independent genuine and background Poisson counts $M_i$ and $F_i$ of means $\mu=j\delta$ and $\beta=d\delta$. The detector records their total $K_i=M_i+F_i$ and a noisy homodyne average $Y_i=X_i+U^{-1/2}Z_i$, where $X_i$ is the average of the sign over the bin, $U=b^2\delta$, and the $Z_i$ are independent standard normals. This is the [jointly binned experiment](selector-driven-pointer-binned-homodyne.md).

Let $\mu\to\infty$, $\beta\to0$, and $\mu/U\to\rho\in[0,\infty)$. Define
$$
 h=\mu\beta=jd\delta^2 .
$$
The optimal error $e_\infty$ for reading the initial sign from all recorded bins satisfies
$$
 \begin{aligned}
 h\to0 &\quad\Longrightarrow\quad e_\infty\to0,\\
 h\to\theta\in(0,\infty)&\quad\Longrightarrow\quad
 e_\infty\to \frac12\left(1-\frac{e^{-q}}{q[K_0(q)+K_1(q)]}\right),
 \qquad q=2(1+\rho)\theta,\\
 h\to\infty&\quad\Longrightarrow\quad e_\infty\to\frac12 .
 \end{aligned}
 \tag{1}
$$
Here $K_0$ and $K_1$ are modified Bessel functions of the second kind. In particular, vanishing error is equivalent to $d\delta=o((j\delta)^{-1})$ under these assumptions. A finite positive $\theta$ leaves a positive error even when $b^2/j\to\infty$. The [fixed-background-fraction dense-bin result](selector-driven-pointer-dense-bin-advantage.md) concerns a different scaling of the background rate.

## Corrected sign and one-bin likelihood

Let $P_i=(-1)^{K_1+\cdots+K_i}$ and $L_i=P_i S_{i\delta}$, with $P_0=1$. The corrected sign obeys
$$
 L_i=L_{i-1}(-1)^{F_i}.
 \tag{2}
$$
The decoder can form the corrected average $P_{i-1}Y_i$. Given the counts and $L_{i-1}=\ell$, its noiseless part has the same law as an occupation average starting with sign $\ell$ and making $M_i=m$ genuine flips. Conditional on $m>0$, their times are sorted independent uniforms. Grouping the simplex spacings by sign gives the densities in the [dense-bin calculation](selector-driven-pointer-dense-bin-advantage.md#readout-from-the-first-average): for even $m=2k$ the density is $(1+\ell x)g_k(x)$, and for odd $m=2k+1$ it is $g_{k+1}(x)$, where $g_k(x)$ is proportional to $(1-x^2)^{k-1}$ on $[-1,1]$. [Cinque and Orsingher, telegraph spacing law, §2](https://arxiv.org/pdf/2003.04044).

For $m\ge1$, the law of $\sqrt m$ times the corrected occupation average has squared Hellinger distance $O(m^{-2})$ from a unit normal with mean $\ell\mathbf 1_{\{m\ {\rm even}\}}/\sqrt m$. To verify the order, use the beta density and its Stirling normalization in the coordinate $z=\sqrt m\,x$. For $|z|\le m^{1/8}$, expanding $\log(1-z^2/m)$ and, in an even bin, $\log(1+\ell z/\sqrt m)$ bounds the log density ratio to the shifted normal by $C(1+|z|^4)/m$. Squaring the difference of square root densities and integrating on this central region costs $O(m^{-2})$. The beta and Gaussian tails outside this region are $O(e^{-c m^{1/4}})$; the beta bound follows from $(1-z^2/m)^{k-1}\le e^{-c z^2}$. The exceptional $m=0$ has probability $e^{-\mu}$.

Convolution with the independent homodyne noise and rescaling therefore approximate the corrected measured average at $m\ge1$ by
$$
 \mathcal N\left(\ell\mathbf 1_{\{m\ {\rm even}\}}/m,\ 1/m+1/U\right).
 \tag{3}
$$
Because the joint likelihood conditioned on the counts and initial sign is a product of these emissions, squared Hellinger errors add as an upper bound. Averaging over the counts costs $O(N/\mu^2)$ in squared Hellinger distance over $N$ bins by Poisson concentration. This comparison includes the terminal corrected sign.

## Removing the small dependence between the background and the totals

We can replace $m$ in the Gaussian law (3) by $n=K_i$ at a cost $O(\beta/\sqrt\mu)+O(e^{-c\mu})$ per bin in total variation distance. The Gaussians agree when $F_i=0$. On $m\ge\mu/2$ and $F_i>0$, the mean difference in units of the first standard deviation is $O(\mu^{-1/2})$ and the relative variance difference is at most $F_i/m$. The usual Gaussian distance bound averaged over $F_i$ gives the stated estimate. On the complementary Poisson tail one can bound distance by one. Use a zero-mean, unit-variance Gaussian at a replacement count of zero.

The pair $(K_i,F_i)$ can now be replaced by $(N_i,F_i)$ with independent $N_i\sim\mathrm{Pois}(\mu)$ and the original $F_i\sim\mathrm{Pois}(\beta)$. Conditional on $F_i=f$, the total was a Poisson variable translated by $f$. The total variation distance to an untranslated Poisson law is at most $f$ times the largest Poisson mass, by unimodality and a triangle bound over unit shifts. Thus this comparison also costs $O(\beta/\sqrt\mu)$ per bin. In both replacements the conditional chain (2) is retained.

Normalize each Gaussian by its observed standard deviation. Its mean given $N_i=n$ is now $\ell\mathbf 1_{\{n\ {\rm even}\}}[n(1+n/U)]^{-1/2}$. On $n\in[\mu/2,3\mu/2]$ the derivative in $n$ of this amplitude before the parity factor is $O(\mu^{-3/2})$. Therefore using the amplitude at $\mu$ costs another $O(N/\mu^2)$ in squared Hellinger distance, including the exponentially small Poisson tails. The result, within $o(1)$ total variation for $N=O(\mu)$ and $N\beta=O(1)$, has independent known design variables $N_i$, corrected signs satisfying (2), and independent unit-variance Gaussian observations conditional on the counts and corrected signs, with means
$$
 \frac{a_\mu}{\sqrt\mu}\chi_i L_{i-1},\qquad
 a_\mu=(1+\mu/U)^{-1/2},\qquad \chi_i=\mathbf 1_{\{N_i\ {\rm even}\}} .
 \tag{4}
$$
The comparison is valid both with and without the terminal sign at bin $N$. The known totals beyond their design values and the odd-bin Gaussian observations in (4) can be generated from the design with independent randomness.

## Continuum limit and the all-history decision

Use time step $1/\mu$. At bounded $h$ the hidden flips (2) are endpoint samples of a Poisson telegraph process of rate $h$. The independent even-bin design has probability $(1+e^{-2\mu})/2$. Give each even-bin observation an interval of length $2/\mu$ on a new time coordinate and multiply that observation by $\sqrt{2/\mu}$. The resulting increment has the Brownian variance for that interval and constant drift $(a_\mu/\sqrt2)L_{i-1}$. Independent Brownian bridges fill its path and the original observation is recoverable by taking the increment.

On any fixed time interval $[0,T]$, the design clock $2\sum_{i\le \lfloor\mu t\rfloor}\chi_i/\mu$ converges uniformly in probability to $t$, by the maximal variance bound for sums of independent centered Bernoullis. Couple the telegraph flips of rate $h\to\theta$ and of rate $\theta$ with a common Poisson process and independent rate differences. Their paths differ before $T$ with probability at most $T|h-\theta|$. Apart from this event, sampling the sign at the bin starts on the design clock only displaces its jumps by the maximal clock error plus $O(1/\mu)$. The jump count on $[0,T]$ is tight, and the terminal sign at bin $\lfloor\mu T\rfloor$ agrees with $L_T$ with probability tending to one. Pad both records out to $2T$ with zero-drift independent Brownian increments when their horizons differ. Their bounded drifts then differ on a set of vanishing expected length, apart from the vanishing amplitude discrepancy. The Gaussian drift Hellinger bound gives convergence in total variation in this common representation, even with the terminal sign. The limiting data, with the independent design still available to the reader, are equivalent to the telegraph observation
$$
 dR_t=\kappa L_t\,dt+dW_t,\qquad \kappa=\frac1{\sqrt{2(1+\rho)}},
 \qquad L_t\text{ flips at rate }\theta .
 \tag{5}
$$
The factor of two in the effective information time comes from the fraction of even bins. The starting sign is absent in the leading odd-bin likelihood.

For each cutoff, the record-only error bounds the all-history error from above. The error with the terminal sign supplied bounds it from below by Markov simulation of the future. For $\theta>0$, time reversal of the stationary symmetric telegraph observation identifies the corresponding limiting errors as filtering errors with and without the initial sign of the reversed path. Wonham-filter contraction bounds their difference by $e^{-2\theta T}$. The finite-horizon comparisons thus give the same all-history limit as (5). Rescaling to unit flip rate gives the signal strength $\kappa/\sqrt\theta$. The [existing stationary telegraph calculation](selector-driven-pointer-efficiency-threshold.md#the-limiting-error) gives the middle line of (1) with $q=\theta/\kappa^2$. [Cohen and Fausti, filter contraction](https://arxiv.org/html/2305.02256). [Guo, Shamai and Verdú, binary telegraph filter](https://arxiv.org/abs/cs/0412108). [NIST DLMF, Bessel integral representation](https://dlmf.nist.gov/10.32.E9).

If $h\to0$, (5) has a constant hidden sign. Its finite-horizon sign test has error $\Phi(-\kappa\sqrt T)$, which can be made arbitrarily small by increasing the fixed cutoff. If $h\to\infty$, instead use $N=\lfloor T/\beta\rfloor$, so $N/\mu\to0$ and $N\beta\to T$. The approximations through (4) are still valid. Conditional on the hidden path, the total squared drift in (4) over these bins is at most $N/\mu$, so the observations are asymptotically replaceable by independent zero-mean normals. With the terminal sign supplied, the remaining discrimination distance is $e^{-2N\beta}\to e^{-2T}$, from Poisson parity. Hence the all-history error is bounded below by $(1-e^{-2T})/2$ in the limit. Sending $T$ to infinity proves the last line of (1).

## Independent checks

At $\rho=0$, direct integration of the stationary posterior density agreed with the scaled Bessel expression in (1) to ten displayed decimal places for $\theta=0.025,0.1,0.25,1,4$. In a separate check, 16,000 trajectories per row were drawn from the original independent Poisson counts and beta occupation laws with exact occupation readout. The forward likelihood marginalized the unobserved false counts using their binomial law conditioned on the totals. Terms beyond five false counts in a bin were omitted; their aggregate probability over each displayed horizon is below $10^{-7}$ per trajectory. The original physical record is stationary and reversible, so its average filtering error at the cutoff also measures initial-sign discrimination from that record.

| $\theta$ | Horizon $T$ | Physical simulation at $\mu=32$ | Physical simulation at $\mu=128$ | Limiting all-history error |
| ---: | ---: | ---: | ---: | ---: |
| $0.25$ | $10$ | $0.26272\pm0.00099$ | $0.26419\pm0.00099$ | $0.26499$ |
| $1$ | $4$ | $0.36612\pm0.00071$ | $0.36598\pm0.00070$ | $0.36667$ |

Errors shown with simulations are one Monte Carlo standard error. A separate Gaussian telegraph simulation at step $1/512$ gave $0.26410\pm0.00075$ and $0.36614\pm0.00053$ at the same two cutoffs.
