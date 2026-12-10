# Background-click tolerance at weak homodyne strength

The [rare-background calculation](selector-driven-pointer-rare-background-parity.md) assumed that homodyne strength per genuine flip stays bounded away from zero. When the homodyne signal is weaker, the decoder needs a longer record to recover the initial sign. Background clicks have more time to corrupt the parity used to align the observations. A one-bin bound after Gaussian smoothing gives the longer information time and the resulting threshold.

## Result

Keep the same symmetric diagonal pointer and equal preparation probabilities. The detector sees a total count and a noisy homodyne average in each bin of width $\delta$. Genuine flips and false clicks are independent Poisson processes with rates $j$ and $d$. Write $\mu=j\delta$ for the mean genuine count, $\beta=d\delta$ for the mean background count, and $U=b^2\delta$ for the homodyne strength per bin. The normalized average is $Y_i=X_i+U^{-1/2}Z_i$ with $X_i$ the occupation average of the sign and $Z_i$ an independent standard normal.

For $\mu\to\infty$ and arbitrary $U>0$, define
$$
 B=\mu(1+\mu/U),\qquad \Theta=\beta B=jd\delta^2(1+j/b^2).
 \tag{1}
$$
Here $B$ is the bin count scale on which the accumulated parity-corrected analog information is of order one. The optimum all-history error goes to zero exactly when $\Theta\to0$. If $\Theta\to\theta\in(0,\infty)$, then
$$
 e_\infty\longrightarrow
 \frac12\left(1-\frac{e^{-2\theta}}
 {2\theta[K_0(2\theta)+K_1(2\theta)]}\right),
 \tag{2}
$$
with $K_\nu$ the modified Bessel function of the second kind. If $\Theta\to\infty$, the error tends to $1/2$. This includes arbitrary sequences of background rates $d\ge0$ in the independent Poisson model.

For example, with $U=1$ and $\beta=0.25/\mu^2$, the product $\mu\beta$ vanishes and $\Theta\to0.25$. Even the entire record then has a limiting error of $0.26499$. When $j/b^2$ diverges, the background tolerance tightens from order $1/\mu$ to order $U/\mu^2$.

## A one-bin bound that improves with Gaussian noise

Let $K_i$ be the total count, $F_i$ the true background count and $P_i=(-1)^{K_1+\cdots+K_i}$. The corrected state $L_i=P_i S_{i\delta}$ reverses exactly when $F_i$ is odd, and the corrected measured average is $P_{i-1}Y_i$. Conditional on the genuine flip count $m$ and corrected starting sign $\ell$, the noiseless corrected average has the telegraph occupation laws from the [dense-bin calculation](selector-driven-pointer-dense-bin-advantage.md#readout-from-the-first-average). For $m=2k\ge2$ its density is $(1+\ell x)g_k(x)$; for $m=2k+1$ it is $g_{k+1}(x)$. Here $g_k$ is the normalized density proportional to $(1-x^2)^{k-1}$ on $[-1,1]$. [Cinque and Orsingher, conditional flip spacings, §2](https://arxiv.org/pdf/2003.04044).

For $m\ge1$, consider the Gaussian approximation to the measured average
$$
 Q_{m,\ell}=\mathcal N\left(\frac{\ell\mathbf 1_{\{m\ {\rm even}\}}}{m},\
                                             \frac1m+\frac1U\right).
$$
In the scaled coordinate $z=\sqrt m x$, the *noiseless* density differs from its shifted unit normal reference in chi-squared divergence by $O(m^{-2})$. On $|z|\le m^{1/8}$, the log-ratio expansion from the [previous Gaussian comparison](selector-driven-pointer-rare-background-parity.md#corrected-sign-and-one-bin-likelihood) gives $|\log(p/q)|\le C(1+|z|^4)/m$. Then $(p/q-1)^2$ integrates against the normal $q$ to $O(m^{-2})$ on that region. Off that region both $q$ and $p^2/q$ have exponentially small integrals. For the latter, use the density factor $(1-z^2/m)^{k-1}\le\exp[-(k-1)z^2/m]$ in the support, with $k=m/2+O(1)$, and the bound $|1+\ell z/\sqrt m|\le2$. The normalizing constants in the scaled coordinate are bounded uniformly by Stirling's formula.

Relative entropy is bounded by chi-squared divergence. Talagrand's Gaussian transport inequality bounds the squared $2$-Wasserstein distance to a shifted unit Gaussian by twice that relative entropy. Scaling back to the occupation coordinate gives an $O(m^{-3})$ squared transport cost. For any coupling of two inputs of Gaussian noise of variance $1/U$, the output relative entropy is bounded by $(U/2)$ times the coupling's mean squared displacement. This follows by adjoining the coupling to both outputs, applying the equal-variance Gaussian entropy formula conditional on it, and then discarding it. Applying that bound and also using entropy contraction under convolution yields
$$
 H^2\big(\mathcal L(P_{i-1}Y_i\mid m,\ell),Q_{m,\ell}\big)
   \ \le\ C\min(m^{-2},Um^{-3}).
 \tag{3}
$$
The constant is independent of $m,\ell,U$. At $m=0$ use $Q_{0,\ell}=\mathcal N(0,1+1/U)$, and couple the noiseless atom at $\ell$ to a standard Gaussian before adding noise. The squared displacement is two, giving $H^2\le C\min(1,U)$ using the coupling bound and the general bound on Hellinger distance. [Talagrand, Gaussian transportation cost](https://geodesic.mathdoc.fr/item/GFA_1996__6_1_58238/).

## Comparison over the longer record

Over $N$ bins, include both Poisson counts in the comparison before returning to the accessible record. Given those counts and the initial sign, all emission kernels are independent, with the corrected sign path fixed. Squared Hellinger distances add as an upper bound for the conditional product comparison. Poisson concentration gives $\mathbb E(1+M_i)^{-p}=O(\mu^{-p})$ for each fixed $p>0$. Equations (1) and (3) thus bound the total squared Hellinger error of replacing the analog kernels by the Gaussians by
$$
 C N\min(\mu^{-2},U\mu^{-3})\ \le\ \frac{C N}{B\mu}.
 \tag{4}
$$
In particular, bins with a small genuine count remain controlled even when $U$ is extremely small and the number of observed bins grows faster than any power of $\mu$.

Next replace the true flip count $m$ in the Gaussian kernel by the measured total $n=m+F_i$. This incurs error only if $F_i>0$. With $m_+=\max(m,1)$, the total variation cost conditional on the counts is at most a constant times $m_+^{-1/2}+F_i/m_+$ on that event. The first term bounds the standardized difference of the means, including a parity change; the second bounds the relative change of the variances. At $m=0$ the bound is valid just by total variation being at most one. Independence and Poisson concentration give a cost $O(\beta/\sqrt\mu)$ per bin, uniformly in $U$. The next replacement makes the observed count independent of the background count, with law $\mathrm{Pois}(\mu)$. Its cost is also $O(\beta/\sqrt\mu)$ per bin by the shifted-Poisson comparison in the [previous calculation](selector-driven-pointer-rare-background-parity.md#removing-the-small-dependence-between-the-background-and-the-totals). The corrected hidden state remains driven by the same background parity.

Normalize each resulting Gaussian by its known standard deviation. Its nonzero mean amplitude at even $n\ge1$ is $a(n)=[n(1+n/U)]^{-1/2}$, with zero mean at zero count under the chosen regularization. Replace the amplitude by $a(\mu)=B^{-1/2}$ times the even-count indicator. On $[\mu/2,3\mu/2]$, $|a'(n)|\le C B^{-1/2}/\mu$, so averaging the squared mean discrepancy costs $O((B\mu)^{-1})$. Outside the central interval the squared amplitude discrepancy is $O(\min(1,U))$. Since $\min(1,U)\le C\mu^2/B$, its Poisson-weighted contribution is exponentially small relative to $1/(B\mu)$ uniformly in $U$.

In total, the standardized experiment is within
$$
 C\sqrt{\frac{N}{B\mu}}+\frac{CN\beta}{\sqrt\mu}
 \tag{5}
$$
in total variation of the experiment with independent observed Poisson design counts $n_i$ of mean $\mu$ and unit-variance Gaussian observations of mean $B^{-1/2}\mathbf 1_{\{n_i\ \mathrm{even}\}}L_{i-1}$. This holds either with or without the corrected terminal sign. Count normalization and the parity correction are known invertible changes of the original record.

## Passing to the limiting decision

At time step $1/B$ and $\Theta\to\theta<\infty$, the corrected hidden state is a sample of a Poisson telegraph of rate $\Theta$. The even-count design tends to half of all bins on every fixed cutoff. The independent design clock and Brownian interpolation of the [previous calculation](selector-driven-pointer-rare-background-parity.md#continuum-limit-and-the-all-history-decision), now with step $1/B$, turn the comparison law into
$$
 dR_t=2^{-1/2}L_t\,dt+dW_t,\qquad L_t\text{ flips at rate }\theta .
$$
The comparison (5) tends to zero over $N=\lfloor BT\rfloor$ for fixed $T$. The terminal-sign and record-only cutoff errors sandwich the all-history error. For $\theta>0$ their gap in the limiting experiment vanishes as $T\to\infty$ by time reversal and filter contraction, giving (2) from the stationary telegraph error. At $\theta=0$, the limiting sign is constant and its cutoff error tends to zero. [Cohen and Fausti, Wonham-filter contraction](https://arxiv.org/html/2305.02256). [Guo, Shamai and Verdú, stationary telegraph filter](https://arxiv.org/abs/cs/0412108). [NIST DLMF, modified Bessel integral](https://dlmf.nist.gov/10.32.E9).

If $\Theta\to\infty$ with $\beta\to0$, choose $N=\lfloor T/\beta\rfloor$ at fixed $T$. Then $N/B\to0$ and $N\beta\to T$. The Gaussian observations can be replaced by independent zero-mean noise since their total squared drift is at most $N/B$. Even with the corrected terminal sign supplied, the remaining distance between preparations tends to $e^{-2T}$, by the Poisson parity law. Sending $T\to\infty$ gives chance error. For any background sequence with $\Theta\to\infty$, reduce its mean per bin to $\beta'=\min(\beta,B^{-1/2})$. This comparison has $\beta'\to0$ and $\beta' B\to\infty$. Adding independent Poisson counts of mean $\beta-\beta'$ simulates the original record from the comparison record and cannot improve readout. The same chance limit follows. The three regimes and a subsequence argument give the vanishing-error criterion in (1).

## Independent checks

Gauss–Legendre quadrature of the convolved occupation densities verified the additional suppression with weak signal in (3). For an even genuine count, the computed squared Hellinger distances, using the full squared difference of the square roots, were

| $U$ | $m=16$ | $m=64$ | $m=256$ |
| ---: | ---: | ---: | ---: |
| $0.125$ | $5.17\times10^{-7}$ | $2.25\times10^{-9}$ | $9.01\times10^{-12}$ |
| $1$ | $8.90\times10^{-6}$ | $4.18\times10^{-8}$ | $1.72\times10^{-10}$ |
| $8$ | $2.21\times10^{-4}$ | $1.56\times10^{-6}$ | $7.38\times10^{-9}$ |

A separate check sampled 9,000 physical trajectories per row, generating the two Poisson counts, the exact beta occupations and independent Gaussian noise. The likelihood used the convolved occupation densities by quadrature, with the zero-flip atom convolved explicitly and background counts marginalized given the total. Omitting five or more background counts in one bin removed less than $2\times10^{-12}$ aggregate probability per trajectory. A matched-draw check at the first parameters and cutoff $T=4$ changed the mean error by $3.1\times10^{-6}$ when the likelihood interpolation grid was refined from spacing $0.0125$ to $0.00625$. Reversibility of the physical experiment identifies the mean forward-filtering error with the initial-sign error over the corresponding cutoff.

| $\mu$ | $U$ | $\Theta$ | $N/B$ | Physical finite-cutoff error | Limiting all-history error |
| ---: | ---: | ---: | ---: | ---: | ---: |
| $12$ | $2$ | $0.25$ | $8$ | $0.25716\pm0.00134$ | $0.26499$ |
| $24$ | $2$ | $0.25$ | $8$ | $0.26288\pm0.00133$ | $0.26499$ |
| $20$ | $1$ | $1$ | $4$ | $0.36227\pm0.00095$ | $0.36667$ |

The displayed uncertainties are Monte Carlo standard errors. The simulations are at finite genuine counts and finite cutoffs; the comparison with the last column includes finite-parameter effects.
