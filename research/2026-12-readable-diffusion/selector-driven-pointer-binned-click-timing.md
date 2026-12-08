# How finely a bath counter must resolve click times

The [resolved-click analysis](selector-driven-pointer-false-counts.md) gives a linear inverse-signal error when every physical flip is registered and genuine clicks can be confused with background clicks. Suppose the counter instead gives the exact number of clicks in each time bin. It preserves every count but loses the location of each candidate flip inside its bin. The loss changes the order of the readout error when a bin becomes longer than the homodyne information time.

Use the same symmetric diagonal qubit and independent Poisson clocks, with genuine registered flips at rate $j$, background clicks at rate $d$, and no unregistered flips. Set $\nu=j+d$ and hold the genuine fraction $r=j/\nu$ fixed in $(0,1)$. The opposite $Z$ preparations are equally likely. The detector provides the full time-resolved unit-noise homodyne signal with drift $bS_t$, where $S_t=\pm1$ is the actual pointer. It reports all counts in fixed bins of physical width $\delta$ starting at preparation time. It supplies neither direction nor within-bin timing. Rescale time by $b^2$ and the observed diffusion by $b$, so the drift magnitude is one and a bin has width $U=b^2\delta$. The total dimensionless click rate is $\epsilon=\nu/b^2$. This is exact for the diagonal quantum model, because its evolutions and coarse-grained jump maps preserve diagonal states. [Ng and Tsang, continuous Gaussian qubit likelihoods](https://arxiv.org/abs/1405.7262). [Myerson et al., sub-bin photon counts in qubit readout](https://arxiv.org/abs/0802.1684).

Let $e_\infty(\epsilon,U,r)$ be the optimum equal-prior error from the whole accessible record. In the strong-signal limit $\epsilon\to0$ the results are
$$
 \begin{aligned}
 e_\infty/\epsilon &\longrightarrow C(U_0,r)
       && \text{if } U\to U_0<\infty,\\[2mm]
 e_\infty &\sim \frac{r\epsilon}{2}
                \log\min\{U,1/\epsilon\}
       && \text{if } U\to\infty .
 \end{aligned}
 \tag{1}
$$
The function $C$ is given below. It reduces at $U_0=0$ to the exact-timestamp coefficient and is strictly larger at every positive $U_0$. Hence $\delta=O(b^{-2})$ is the timing scale for keeping the readout error of order $\nu/b^2$, and $\delta=o(b^{-2})$ retains the exact-timestamp leading coefficient. This concerns time resolution in the count channel, with the homodyne path itself retained.

## The coefficient at finite bin width

In rescaled time let $k=0,1,\ldots$ be the index of the first occupied bin and let $K$ be its count. To get a lower bound on error, give the observer the true terminal pointer at the end of that bin, along with the prefix and counts through that time. It can generate all later data from this information. If $K=1$, the one candidate time is uniform on $[kU,(k+1)U]$ and is genuine with probability $r$. Conditional on a specified terminal label, one initial hypothesis holds that label for the whole prefix, while the other reverses into it at the uniform time. The two weighted likelihoods under the held drift are $1-r$ and $(r/U)\int_{kU}^{(k+1)U}M_s\,ds$, respectively, where $M_s=\exp(2W_s-2s)$ under a standard reference Wiener law. This follows from the drift difference of magnitude two on the interval before the candidate time. The other terminal label gives the same overlap, and the factor of two cancels the equal-prior factor. Thus define
$$
 R_k(U,r)=\mathbb E\min\left(1-r,\frac rU\int_{kU}^{(k+1)U}M_s\,ds\right).
 \tag{2}
$$
The probability of this bin index and exactly one click in it is $\epsilon U e^{-\epsilon(k+1)U}$. These probabilities are independent of the preparation. Keeping their contributions gives an error lower bound. For $k>0$ one can ignore the terminal label and classify by the sign of the homodyne endpoint at $kU$. Hence $R_k(U,r)\le\Phi(-\sqrt{kU})$, also valid at $k=0$ with bound $1/2$. [Ng and Tsang, Gaussian drift likelihood, §III](https://arxiv.org/abs/1405.7262).

The lower bound is asymptotically attained for bounded $U$. Fix a rescaled time $D$. For first occupied bins starting no later than $D$ and with $K=1$, estimate their terminal label from homodyne integration over the following whole bins of total duration $\epsilon^{-1/2}+O(U)$. If any of these bins is occupied, use an arbitrary terminal estimate. The conditional terminal error is at most the probability of any later count in that interval plus the frozen Gaussian sign error, which is $o(1)$ uniformly for bounded $U$. The observation intervals are fresh after the end of the first occupied bin. Use this estimate in the rule for (2). The probability of encountering a first occupied bin in this early group is $O(\epsilon(D+U))$. Thus disagreement with the true terminal label costs $o(\epsilon)$ at fixed $D$. Multiple clicks in an early first occupied bin have probability $O(\epsilon^2 U(D+U))$. For a first occupied bin starting after $D$, use only the empty prefix and its homodyne endpoint. Its contribution divided by $\epsilon$ is bounded by $U\sum_{kU>D}\Phi(-\sqrt{kU})$. This tail vanishes as $D\to\infty$ uniformly over bounded $U$.

Consequently the coefficient in (1) for $U_0>0$ is
$$
 C(U_0,r)=U_0\sum_{k\ge0}R_k(U_0,r).
 \tag{3}
$$
This limit also applies to widths $U\to0$ if (3) is interpreted as an integral. Indeed the bin average of $M$ converges pathwise to its point value. The Gaussian empty-prefix bound gives an integrable majorant for the piecewise constant terms in (3), for bounded $U$. It also gives continuity at positive $U_0$ by pointwise convergence away from bin boundaries. At zero width,
$$
 C(0,r)=\int_0^\infty \mathbb E\min(1-r,rM_s)\,ds
       =p\left(1+\frac12\log\frac{1-p}{p}\right),
 \qquad p=\min(r,1-r).
 \tag{4}
$$
The integral is the small-rate coefficient of the exponential-dwell experiment with a true post-click label. The click gives a known binary report of the preparation with crossover $p$ after relabeling its useful sign. [Exact exponential-dwell calculation](selector-driven-pointer-false-counts.md#keeping-the-timestamps-removes-a-logarithmic-loss).

Concavity of $z\mapsto\min(1-r,z)$ shows $C(U,r)\ge C(0,r)$. It is strict for every $U>0$. In the first bin, Brownian paths cross both sides of the likelihood threshold $(1-r)/r$ with positive probability, and the paths on either side then occupy intervals of positive length. On these paths the minimum after averaging the likelihood is strictly greater than the average of the pointwise minimum.

## Why wide bins restore a logarithm

First, the oracle overlap in a single occupied bin has a useful asymptotic. For $T\to\infty$ put $v=r/[2(1-r)T]$. Dufresne's identity gives $\int_0^\infty M_s\,ds$ in law as $1/(2E)$, with $E$ unit exponential. The one-bin overlap obeys
$$
 \begin{aligned}
 R_0(T,r)&=(1-r)\big[1-e^{-v}+v E_1(v)\big]
                        +O_r(T^{-1/2}e^{-T/2}),\\
 E_1(v)&=\int_v^\infty \frac{e^{-s}}s\,ds .
 \end{aligned}
 \tag{5}
$$
The truncation bound follows by taking the square-root moment of the omitted Brownian exponential tail, using its factorization at $T$. Thus
$$
 T R_0(T,r)
 =\frac r2\left[\log T+1-\gamma_{\rm E}+
                      \log\frac{2(1-r)}r\right]+O_r(T^{-1}).
 \tag{6}
$$
The sum in (3) with $k\ge1$ is $O(U e^{-U/2})$ by the empty-prefix estimate. Equation (6) therefore also gives the large-$U$ expansion of $C(U,r)$. [Dufresne, Brownian perpetuity](https://doi.org/10.1080/03461238.1990.10413872). [Matsumoto and Yor, Eq. (1.5)](https://arxiv.org/abs/math/0511519).

For the joint limit with $U\to\infty$, write $M_0=\min(U,1/\epsilon)$ and let $T=M_0/\log M_0$ once $M_0>e$. Give the receiver the homodyne prefix, the number of clicks in $[0,T]$ and the state at $T$. This data set simulates the full binned experiment: generate fresh later counts and homodyne increments from that state and add the prefix count to the first-bin total. The event of exactly one prefix click has probability $\epsilon T e^{-\epsilon T}$, with overlap $R_0(T,r)$. Since $\epsilon T\to0$ and $\log T\sim\log M_0$, (6) gives the lower bound in (1).

For the upper bound, when the first bin is occupied apply the frozen-drift likelihood rule to its saved homodyne path with boundaries $\pm A$, where $A=\log U$. It uses the first hit of $2Y_s$ in either direction, or an arbitrary fallback if it never reaches a boundary. Under a held label its first-exit error is $1/(1+e^A)$ and its mean first-exit time is $(A/2)\tanh(A/2)$. Failure to exit by $U$ is bounded by the Gaussian probability that the correctly oriented log likelihood at $U$ is below $A$. Conditional on $K=n$ in the initial bin, a union bound over its $n$ uniform candidate times bounds the chance of a genuine flip before the frozen cutoff by $rnA/(2U)$. Coupling until that first true flip bounds the error of the actual decoder. Averaging and using $\mathbb E K=\epsilon U$ gives $\tfrac12 r\epsilon\log U$ from the flip term. The other first-bin terms are $O(\epsilon)$ since its occupancy probability is at most $\epsilon U$. If the first bin is empty, decide from the empty prefix preceding the first occupied bin. This branch has error $O(\epsilon U e^{-U/2})$. The resulting upper estimate is sharp when $U\le1/\epsilon$. For $U>1/\epsilon$, ignore the bins and use the homodyne-only telegraph decoder. Its physical flip rate is $r\nu$, so its strong-signal error is asymptotic to $\tfrac12 r\epsilon\log(1/\epsilon)$. Together these estimates prove the joint logarithmic law. [Sequential Brownian exit calculation](selector-driven-pointer-mixed-count-error.md#achievable-error). [Strong-signal telegraph error](selector-driven-pointer-thermal-transition-limit.md#large-signal-in-the-limiting-experiment).

The wide-bin coefficient involves the rate of real flips $r\nu$. The fractions $r$ and $1-r$ share the exact-timestamp coefficient and give distinct wide-bin coefficients. The result holds for fixed $0<r<1$. For $r=1$ and no missed flips, all count totals give exact boundary parity and the observer can integrate the homodyne signal after parity correction over the infinitely many empty bins. This degenerate case has zero all-history error for every finite bin width. The bounds address a specific physical limitation for the continuum selector: knowing how many transitions were reported cannot replace knowing where a candidate lies on the signal acquisition timescale. [Continuum selector question, PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11).

## Independent checks

Gaussian one-time quadrature reproduced (4) to below $10^{-10}$ for $r=0.25,0.5,0.75$. To check (3), I propagated the single-bin Brownian exponential functional and integrated the preceding lognormal likelihood analytically for each $k$. A simulation with 110,000 paths gave the following coefficients. The values at $U=32$ use the analytic brackets from (5) and the empty-prefix sum, which agree with the simulation within one sampling standard error.

| $U$ | $C(U,0.25)$ | $C(U,0.75)$ |
| --- | ---: | ---: |
| $0$ | 0.38733 | 0.38733 |
| $0.5$ | 0.40763 | 0.41423 |
| $2$ | 0.44666 | 0.51440 |
| $8$ | 0.54482 | 0.82725 |
| $32$ | 0.71036 | 1.31487 |

A paired refinement of the Brownian step changed the estimated coefficients by less than $2\times10^{-5}$ at $U=0.5,2,4$. For $U=64,256,1024$, the intervals formed from the same analytic bounds had width below $10^{-10}$. At $U=1024$ they give $C(U,0.25)=1.143262$ and $C(U,0.75)=2.606071$ to the displayed precision.
