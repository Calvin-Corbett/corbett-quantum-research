# A running delay buffer leaves an initial-state readout error

The [delayed-report calculation](selector-driven-pointer-binned-missed-and-delayed-clicks.md#paired-errors-and-delayed-reports) gave exact readout when the detector starts with a known empty delay buffer. If the detector is already running at preparation, its unknown pending reports change the conclusion. The long record identifies the initial pointer sign multiplied by the pending parity. A finite part of the record can help resolve that parity, with a strictly positive residual error when both immediate and delayed reports occur.

## Experiment and result

In bin $i$, let $J_i$ and $H_i$ be independent Poisson counts of immediate and one-bin-delayed genuine reports, of respective means $\nu$ and $\alpha$, with $\mu=\nu+\alpha>0$. Each genuine event flips the symmetric diagonal pointer. There are no other events. Take the pre-preparation pending count $H_0\sim\mathrm{Pois}(\alpha)$ independent of the initial sign $S_0$ and of all later clocks. The sign has equal priors. This setup describes a preparation that sets the pointer while leaving a running detector buffer unobserved. The reported count is $K_i=J_i+H_{i-1}$. Let $Y_i=X_i+U^{-1/2}Z_i$ be the noisy occupation average in bin $i$ with independent standard Gaussian noise, for $0<U\le\infty$. The case $U=\infty$ gives exact occupation. [Last and Penrose, Poisson marking, thinning and displacement, §5](https://stoch.math.kit.edu/img/Last/lastpenrose2017.pdf#page=55). [Ng and Tsang, diagonal Markov readout with Gaussian or Poisson observations](https://arxiv.org/abs/1405.7262).

Write $e_\infty$ for the minimum error from the entire accessible record and put
$$
 e_{\rm count}=\frac{1-e^{-2\min(\alpha,\nu)}}2,\qquad
 B=\mu(1+\mu/U).
$$
For $\alpha,\nu>0$, fixed finite $\mu$, and $0<U\le\infty$,
$$
 0< e^{-\nu-2\alpha}\int_0^1\min\{\nu^2 z,\alpha\nu\}\,dz
     \ \le e_\infty\ \le e_{\rm count}.
 \tag{1}
$$
If $\alpha=0$ or $\nu=0$, the entire record identifies the initial sign exactly. For dense bins, the two quantities satisfy the sharper uniform bound
$$
 0\le e_{\rm count}-e_\infty\le C B^{-1/2}
 \qquad(\mu\to\infty).
 \tag{2}
$$
The constant is uniform over the split $(\alpha,\nu)$ and positive homodyne strengths $U$, including exact occupation. Thus dense-bin error goes to zero exactly when $\min(\alpha,\nu)\to0$. For example, with $\alpha=0.4$ and $\nu\to\infty$, it tends to $0.27534$, even from the entire record with exact occupation.

## What the late record identifies

Put $P_i=(-1)^{K_1+\cdots+K_i}$ and $I=S_0(-1)^{H_0}$. Direct summation of the actual and reported counts gives
$$
 P_i S_{i\delta}=I(-1)^{H_i}.
 \tag{3}
$$
For the corrected observation $V_i=P_{i-1}Y_i$ in bin $i\ge2$, the even-bin samples are independent and identically distributed conditional on $I$. Each uses the pending count from the preceding bin and the independent relative occupation and Gaussian noise in the current bin. Their mean is
$$
 \mathbb E[V_i\mid I]=I e^{-2\alpha}\frac{1-e^{-2\mu}}{2\mu}.
$$
Consequently $I$ is a measurable function of the accessible infinite record by the strong law. This preserves the previous empty-buffer result when the initial pending parity is known. The decoder can then use $K_1$ to estimate $H_0\bmod2$. Conditional on $K_1=n$, $H_0$ is binomial with parameters $n,\alpha/\mu$, and $I$ is independent of these counts. The absolute posterior parity bias is $|1-2\alpha/\mu|^n$. Since $K_1$ is Poisson with mean $\mu$, averaging the conditional error gives $e_{\rm count}$. In particular, when every report is delayed, $K_1=H_0$ gives the pending parity exactly.

## Exact reduction to a randomly stopped finite record

Condition on $I$, which the infinite record determines. The observed counts $K_i$ are independent Poisson variables of mean $\mu$, since each one uses independent immediate and preceding delayed clocks. Given the count sequence, the pending variables $H_{i-1}$ are independent with weights
$$
 w_{K_i}(h)=\Pr\{\mathrm{Bin}(K_i,\alpha/\mu)=h\}.
$$
Let $\tau$ be the first observed bin with $K_\tau=0$. This fixes $H_{\tau-1}=0$ and the true sign at the start of bin $\tau$ to $I P_{\tau-1}$. The detector's pending memory is then empty, so the future observation law can be generated using this state and fresh independent clocks and Gaussian increments. Conditional on $I$, the counts through $\tau$ and the analog observations through $\tau-1$ therefore suffice for the decision about $S_0$.

For a finite stopped record, let $f_{m,s}(v)$ be the occupation-observation density for a bin with $m$ genuine flips and starting sign $s$. For exact occupation use a common measure that includes atoms at $\pm1$ for $m=0$. In a given prefix, the joint posterior of $H_0,\ldots,H_{\tau-1}$ is proportional to
$$
 \mathbf1_{\{h_{\tau-1}=0\}}\prod_{i=1}^{\tau-1}
 w_{K_i}(h_{i-1})\ f_{K_i-h_{i-1}+h_i,\ I(-1)^{h_{i-1}}}(V_i).
 \tag{4}
$$
The actual number of flips in a bin is the observed count minus the entering pending reports plus the exiting pending count. Conditional on the counts, the genuine flip times are ordered uniforms, giving the beta occupation densities and their Gaussian convolutions. [Cinque and Orsingher, conditional Poisson spacings, §2](https://arxiv.org/pdf/2003.04044).

Summing (4) backward from $h_{\tau-1}=0$ gives the posterior on $H_0$. For $\tau=1$, the answer is $H_0=0$. Otherwise the conditional error is the smaller of the posterior even and odd probabilities. Taking its expectation gives $e_\infty$ exactly. Truncating this expectation to $\tau\le L$ leaves an absolute error of at most $(1-e^{-\mu})^L/2$ by the geometric law of $\tau$. The reduction uses the sign $I$ determined by the infinite record; the stopped prefix alone need not determine it.

## Why even an ideal analog average leaves overlap

Give an observer $I,H_1,K_1$ and the exact occupation in the first bin. From these labels it can simulate the noisy first observation and the entire later record: the terminal physical sign is
$$
 S_\delta=I(-1)^{K_1+H_1},
$$
and $H_1$ fixes the remaining detector memory. This observer is at least as informative as the actual record.

Consider $H_1=0,K_1=2$. Both $(H_0,J_1)=(0,2)$ and $(1,1)$ produce this same record through the boundary and have positive weights for $\alpha,\nu>0$. For $I=+1$ they start with opposite signs. In normalized coordinates $z=(1+X_1)/2$, two genuine flips starting at $+1$ give density $2z$, and one genuine flip gives density one. The corresponding count weights including $H_1=0$ are $e^{-\nu-2\alpha}\nu^2/2$ and $e^{-\nu-2\alpha}\alpha\nu$. The integrated minimum gives the lower bound in (1); for $I=-1$ the reflected overlap is the same. This witness works even with no analog noise.

## Why the dense-bin error is set by the initial pending parity

Use the same augmented observer with the actual noisy first analog average. This time compare it to an observer that is given $I,H_1,K_1$ and a fresh independent Gaussian $G_\mu$ of mean zero and variance $1/\mu+1/U$. In the comparison, $H_1$ is independent of $K_1,H_0,I$, so the optimum error is exactly $e_{\rm count}$.

To bound the discrepancy, first condition on all first-bin latent counts and the initial sign. The genuine count $m=J_1+H_1$ is Poisson with mean $\mu$. On $m\in[\mu/2,3\mu/2]$, the [prior smoothed one-bin bound](selector-driven-pointer-weak-homodyne-parity.md#a-one-bin-bound-that-improves-with-gaussian-noise) puts the true analog law within squared Hellinger distance $C\min(m^{-2},Um^{-3})$ of the Gaussian with variance $1/m+1/U$ and mean $S_0\mathbf1_{\{m\ {\rm even}\}}/m$. At $U=\infty$ use the noiseless term. Its total variation distance to $G_\mu$ is bounded by a constant times the standardized mean plus the relative variance difference. On the central count range these are bounded by
$$
 C B^{-1/2}+C\frac{|m-\mu|}{\mu}\frac{U}{U+\mu}.
$$
Their expected size is $O(B^{-1/2})$, using $\mathbb E|m-\mu|\le\sqrt\mu$. The conditional approximation error from the one-bin bound is smaller than this order.

On the exponentially unlikely complementary count range, the analog comparison costs at most $C\min(1,\sqrt U)$ per realization, uniformly in the hidden counts. For weak noise strength $U\le1$, couple the bounded occupation to an independent centered Gaussian of variance $1/\mu$ and add the common-variance homodyne noise. The Gaussian shift bound and the bounded mean squared displacement give the stated $O(\sqrt U)$ total variation bound. For larger $U$ use total variation at most one. Since $\min(1,\sqrt U)\le C\mu/\sqrt B$, this exceptional range is also negligible compared with $B^{-1/2}$. The total variation comparison remains valid when dropping the latent variables. Bayes error changes by at most that distance, and the augmented experiment bounds the actual error from below. Together with $e_\infty\le e_{\rm count}$ this proves (2). [Talagrand, Gaussian transportation cost underlying the smoothed one-bin bound](https://geodesic.mathdoc.fr/item/GFA_1996__6_1_58238/).

## Independent checks

With exact occupation and $\mu=1.5$, 20,000 draws per row generated the raw pointer, the shifted counts and the full prefix to the first zero reported total. The corrected observations computed from the raw record agreed exactly with (3). Backward summation in (4) gave the stopped likelihood estimates below. A separate Gauss–Legendre integration of the first-bin oracle overlaps gave the oracle column. The mean stopping length across the three experiments was between $4.489$ and $4.506$ bins, versus $e^{1.5}=4.482$.

| Pending mean $\alpha$ | Immediate mean $\nu$ | Ideal first-bin oracle | Stopped posterior error | First-count rule |
| ---: | ---: | ---: | ---: | ---: |
| $0.4$ | $1.1$ | $0.17812$ | $0.18267\pm0.00123$ | $0.27534$ |
| $0.75$ | $0.75$ | $0.21421$ | $0.22821\pm0.00138$ | $0.38843$ |
| $1.2$ | $0.3$ | $0.16177$ | $0.17287\pm0.00122$ | $0.22559$ |

Displayed uncertainties are one Monte Carlo standard error. At $\alpha=0.4$ and $\mu=16,64$, the ideal-oracle integrals were $0.27519678$ and $0.27533552$, with the same first-count error $0.27533552$. The bracket illustrates the tightening of the dense-bin prediction without waiting for a zero count in a dense record. With an equal split at $\mu=16,64,128$, the corresponding oracle errors were $0.44929$, $0.47497$ and $0.48234$, approaching the chance limit.
