# When missed flips and false clicks add to the readout error

A densely binned detector uses the parity of its click totals to align successive homodyne averages. An independent missed flip and an independent false click each corrupt that alignment in the same way. Their rates add in the strong- and weak-homodyne thresholds. A delayed click can give the same marginal rate of missed and extra reports, yet its parity effect cancels when the delayed report arrives. This gives an exact-readout counterexample to a criterion based on those two marginal rates alone.

## Independent missed flips and false clicks

Use the symmetric diagonal pointer with equal initial priors. Its actual flips have rate $g$ and each is registered with a state-independent probability, so the registered and missed genuine flips are independent Poisson processes. The missed rate is $h\in[0,g]$. An independent background process adds false clicks at rate $d\ge0$. The decoder receives the total reported clicks and the noisy homodyne average in each bin of duration $\delta$. Define
$$
 \mu=g\delta,\qquad \alpha=h\delta,\qquad \beta=d\delta,\qquad
 U=b^2\delta,\qquad B=\mu(1+\mu/U),\qquad \Theta=B(\alpha+\beta).
$$
The rates $g,h,d$ refer to actual, missed and false events, respectively. All genuine flips affect the pointer, including the missed ones. Conditional marking and thinning give the stated Poisson clocks. The Gaussian and counting observations are postprocessings of the diagonal quantum instrument. [Last and Penrose, marking and thinning, §5.3](https://stoch.math.kit.edu/img/Last/lastpenrose2017.pdf#page=55). [Ng and Tsang, Markov qubit readout with Gaussian or Poisson noise](https://arxiv.org/abs/1405.7262).

For $\mu\to\infty$ and any sequence of positive $U$, asymptotically error-free all-history readout is possible exactly when
$$
 \Theta=g(h+d)\delta^2(1+g/b^2)\longrightarrow0 .
 \tag{1}
$$
If $\Theta\to\theta\in(0,\infty)$ the limiting error is
$$
 \frac12\left(1-\frac{e^{-2\theta}}{2\theta[K_0(2\theta)+K_1(2\theta)]}\right).
 \tag{2}
$$
If $\Theta\to\infty$, the error tends to $1/2$. The critical curve is the same as in the [calculation with only false clicks](selector-driven-pointer-weak-homodyne-parity.md), with the sum of the two defect rates in place of the false-click rate. Neither the claim nor the limiting curve requires a fixed ratio of missed to false events.

Let $J_i,H_i,F_i$ be the registered, missed and false counts in bin $i$, with respective means $\mu-\alpha,\alpha,\beta$. The actual flip count is $M_i=J_i+H_i$ and the reported total is $K_i=J_i+F_i$. Set $P_i=(-1)^{\sum_{v\le i}K_v}$ and $L_i=P_i S_{i\delta}$, where $S$ is the true pointer sign. Then
$$
 L_i=L_{i-1}(-1)^{H_i+F_i}.
 \tag{3}
$$
The corrected homodyne average can be computed by multiplying the current bin's average by $P_{i-1}$. Conditional on the clocks and $L_{i-1}=\ell$, its law depends only on $m=M_i$ and $\ell$. In particular the [noise-dependent single-bin bound](selector-driven-pointer-weak-homodyne-parity.md#a-one-bin-bound-that-improves-with-gaussian-noise) applies with the same conditional Gaussian kernel, whose mean is $\ell\mathbf 1_{\{m\ {\rm even}\}}/m$ and whose variance is $1/m+1/U$ for $m\ge1$. The count-zero Gaussian is a centered reference of variance $1+1/U$. The beta occupation input to this bound follows from the spacings of the ordered true flip times. [Cinque and Orsingher, telegraph spacing law, §2](https://arxiv.org/pdf/2003.04044).

### Comparing the accessible records

For a prefix of $N$ bins, expose the hidden counts only for comparing probability laws. Conditional on the counts, the corrected states follow (3) and the analog emissions are independent. The first Gaussian replacement costs squared Hellinger distance at most $CN/(B\mu)$ by the single-bin bound and $M_i\sim\mathrm{Pois}(\mu)$. This comparison includes the terminal corrected state and can be projected to the actual accessible variables.

Next replace $m=J_i+H_i$ in the Gaussian kernel by $n=J_i+F_i$. On a bin with no defects the kernels agree. For a count of the form $J_i+v$, comparison with the kernel at $J_i$ costs at most
$$
 C\left(\max(J_i,1)^{-1/2}+v/\max(J_i,1)\right)\mathbf 1_{\{v>0\}}
$$
in total variation, uniformly in $U$. The two terms bound the mean discrepancy in standard-deviation units and the relative variance discrepancy. At zero count the bound holds by total variation being at most one. Using both $v=H_i$ and $v=F_i$ and averaging gives a cost $O((\alpha+\beta)/\sqrt\mu)$ per bin as long as $\alpha\le\mu/2$.

Conditional on $H_i,F_i$, the original total $K_i$ has the law of $\mathrm{Pois}(\mu-\alpha)$ shifted by $F_i$. Replace it by an independent $\mathrm{Pois}(\mu)$ total. An integer shift by $v$ changes the Poisson law by at most $v$ times its largest mass, and changing its mean from $\mu-\alpha$ to $\mu$ is a mixture of such shifts by an independent Poisson variable of mean $\alpha$. Averaging the bound gives the same cost $O((\alpha+\beta)/\sqrt\mu)$ per bin. The superposition of the two error clocks still drives the state in (3). Standardizing the Gaussian at the resulting observed total and replacing its slowly varying amplitude by $B^{-1/2}$ in even bins costs a further $O(N/(B\mu))$ in squared Hellinger distance, by the amplitude estimate of the [weak-homodyne comparison](selector-driven-pointer-weak-homodyne-parity.md#comparison-over-the-longer-record).

Thus, when $\alpha\le\mu/2$, the prefix is within
$$
 C\sqrt{\frac{N}{B\mu}}+\frac{CN(\alpha+\beta)}{\sqrt\mu}
 \tag{4}
$$
in total variation of independent known Poisson design counts and Gaussian observations with unit variance and mean $L_{i-1}/\sqrt B$ in even bins, and zero in odd bins. The corrected sign flips by the parity of a Poisson variable of mean $\alpha+\beta$ per bin independently of the design. Comparison (4) holds with and without the terminal sign. The half-density design clock on time step $1/B$ therefore gives the same telegraph observation as in the [weak-homodyne limit](selector-driven-pointer-weak-homodyne-parity.md#passing-to-the-limiting-decision), with drift magnitude $1/\sqrt2$ and flip rate $\theta$. The record-only and terminal-sign cutoff decisions give the full-history limits for $\Theta\to\theta<\infty$ by the established stationary filtering calculation. [Guo, Shamai and Verdú, stationary binary telegraph filtering](https://arxiv.org/abs/cs/0412108). [Cohen and Fausti, contraction of Wonham filters](https://arxiv.org/html/2305.02256).

For $\Theta\to\infty$ with $\alpha+\beta\to0$, use the shorter cutoff $N=\lfloor T/(\alpha+\beta)\rfloor$. In (4) the discrepancy vanishes, and the Gaussian observations have total squared drift at most $N/B\to0$. The supplied terminal label then gives discrimination distance $e^{-2N(\alpha+\beta)}\to e^{-2T}$. The limiting error is at least $(1-e^{-2T})/2$ for each $T$ and hence tends to chance as the cutoff is increased.

For larger defect rates, scale $(\alpha,\beta)$ down by the same factor to $(\alpha',\beta')$, with $\alpha'+\beta'=\min(\alpha+\beta,B^{-1/2})$. This gives the chance limit just proved. To simulate the original detector from the less noisy one, keep each total click with probability $p=(\mu-\alpha)/(\mu-\alpha')$ and then add an independent Poisson count with mean $\beta-p\beta'\ge0$ in each bin. A binomial draw given the total performs the thinning without the hidden cause labels. It produces the target counts jointly with the same physical flip path and homodyne averages. Thus the original detector has error at least that of the comparison, giving the chance limit for all divergent $\Theta$.

## Paired errors and delayed reports

If a common Poisson component of mean $c$ causes both a missed genuine report and one replacement report within the same bin, its contribution cancels from (3) exactly. Write $H_i=H_i^{\rm u}+C_i$ and $F_i=F_i^{\rm u}+C_i$. For the binned detector, the common process can be included in the registered flip process, and the remaining independent rates are $\alpha-c$ and $\beta-c$. Consequently the quantity in (1) is $B(\alpha+\beta-2c)$ for this paired model. This statement concerns bin assignments; the replacement report may have a different time inside its bin.

A delay can also cancel the accumulation across bins. Keep a Poisson stream $J_i$ of immediate reports and a genuine flip stream $H_i$ whose reports arrive exactly one bin later. Initialize the delay buffer empty, so $H_0=0$ and $K_i=J_i+H_{i-1}$. Every bin after the first has dropped-report and extra-report marginals with the same mean $\alpha$, but the true and measured accumulated count parities differ only by the pending count:
$$
 L_i=S_0(-1)^{H_i}.
 \tag{5}
$$
For the analog measurement in bin $i\ge2$, let $A_i$ be the occupation average of a copy of the true dynamics in that bin starting with $+1$. The parity-corrected analog observation is $S_0(-1)^{H_{i-1}}A_i$ plus independent centered Gaussian noise of variance $1/U$. The pending count comes from the preceding bin and is independent of $A_i$. Given $S_0$, the observations in the even bins are independent and identically distributed, since each uses its own disjoint pair of original bins. Their mean and second moment are
$$
 \mathbb E[P_{i-1}Y_i\mid S_0]=S_0 c,\qquad
 c=e^{-2\alpha}\frac{1-e^{-2\mu}}{2\mu},\qquad
 v_2=\frac1\mu-\frac{1-e^{-2\mu}}{2\mu^2}+\frac1U .
$$
The mean uses the Poisson parity expectation; the second moment integrates the true-sign correlation $e^{-2g|s-t|}$ over the bin. The sign of the even-bin average recovers $S_0$ almost surely from the infinite record for each finite $\mu>0$ and each $U>0$, by the strong law and $c>0$. With $N$ recorded bins its error is at most $(v_2-c^2)/[\lfloor N/2\rfloor c^2]$ for $N\ge2$ by Chebyshev's inequality. The divergence criterion (1) can therefore fail for delayed reports with the same marginal rate of each kind of reporting error. The calculation uses the known empty initial delay buffer.

## Independent checks

For $\Theta=0.25$ and exact analog occupation readout, 11,000 physical trajectories per entry used independent Poisson marked flips and false reports, with occupations generated from the conditional beta laws. The likelihood integrated the missed-count Poisson law and the false-count binomial law given the observed total. The omitted probability for more than four defects in a bin was bounded by $2\times10^{-10}$ per trajectory. Stationarity and reversal of the independent-clock physical record identify its cutoff forward-filtering risk with the initial-sign risk. At cutoff $N/B=8$ the results were

| $\mu$ | Only false clicks | Equal defect rates | Only missed flips |
| ---: | ---: | ---: | ---: |
| $24$ | $0.26248\pm0.00121$ | $0.26138\pm0.00120$ | $0.26473\pm0.00120$ |
| $96$ | $0.26513\pm0.00120$ | $0.26334\pm0.00120$ | $0.26466\pm0.00120$ |

These are Monte Carlo standard errors. The common limiting all-history prediction is $0.26499$.

For the delayed detector, synchronous simulation of the true state and the separately reported counts verified (5) at all 2,304,000 bin boundaries per parameter set at $\mu=8$, $U=6$. The measured even-bin means after multiplying by the true initial sign were $0.03077\pm0.00049$ at $\alpha=0.35$ and $0.00544\pm0.00050$ at $\alpha=1.2$, compared with $0.03104$ and $0.00567$ from the formula. The check used the uncorrected analog samples and delayed reports to construct the corrected averages.
