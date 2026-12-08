# The limiting readout error at a finite number of clicks per bin

A fixed amount of binning leaves a finite error at arbitrarily strong homodyne signal. The [joint-binning calculation](selector-driven-pointer-binned-homodyne.md) gave a lower bound by providing the decoder with the state at the end of the first bin. Here the decoder uses only the actual record. The first bin with zero genuine flips provides a state reference, and a likelihood calculation back through the preceding bins gives the exact limiting error. The difference between this error and the bound with the supplied state begins at cubic order in the mean number of clicks.

## Experiment and strong-signal limit

Consider the same symmetric diagonal qubit with equal priors. In a bin, genuine registered flips and false clicks have independent Poisson counts of means $r\lambda$ and $(1-r)\lambda$, where $0<r<1$ and $\lambda=\nu\delta$ is the product of total click rate and physical bin width. The detector retains the total $K$, together with the homodyne bin integral. Write $z$ for the true fraction of the bin spent at $+1$. After normalizing the homodyne integral to these coordinates the observed value is $z+\sigma Z$, with $Z$ standard normal and $\sigma=1/(2\sqrt U)$ for $U=b^2\delta$. Independent noise in different bins comes from the independent Wiener increments. Diagonal qubit dynamics and classical binning give this experiment directly. [Ng and Tsang, Markov qubit likelihoods for Gaussian or Poisson records](https://arxiv.org/abs/1405.7262).

Write $E(\lambda,r)$ for the optimal all-history error in the experiment with exact $z$, and $e_\infty(U,\lambda,r)$ for its counterpart with noisy homodyne integrals. At each fixed finite $\lambda>0$,
$$
 0\le e_\infty(U,\lambda,r)-E(\lambda,r)
     =O_{\lambda,r}\!\left(\sqrt{\frac{\log U}{U}}\right).
 \tag{1}
$$
The bound is uniform for $\lambda$ in a finite compact interval, and $E$ is continuous there. Thus (1) also determines the strong-signal limit for $\lambda\to\lambda_0\in(0,\infty)$.

## Exact expression using the first bin without a genuine flip

An exact value of $z=0$ or $1$ occurs precisely when there are no genuine flips, up to events of probability zero. The endpoint $z$ determines the pointer sign across that entire bin, even if there were background clicks. Let $q=e^{-r\lambda}$ be the probability of such a bin. The first such bin is almost surely finite, and data after it can be generated from its known pointer sign. The number of bins with $0<z<1$ before this bin is geometric, with probability $q(1-q)^\ell$ for $\ell$ such bins.

For $0<z<1$, define $T_n(z)$ to be the matrix density for observing $K=n$ and $z$, indexed by initial sign in the rows and terminal sign in the columns. Let $p_n=e^{-\lambda}\lambda^n/n!$, let $q_{m|n}=\binom{n}{m}r^m(1-r)^{n-m}$, and write $f_{a,b}$ for the beta density with shapes $a,b$. Then
$$
 \begin{aligned}
 D_n(z)&=\sum_{2k\le n,\ k\ge1}q_{2k|n}f_{k+1,k}(z),\\
 B_n(z)&=\sum_{2k+1\le n,\ k\ge0}q_{2k+1|n}f_{k+1,k+1}(z),\\
 T_n(z)&=p_n\begin{pmatrix}D_n(z)&B_n(z)\\ B_n(z)&D_n(1-z)\end{pmatrix}.
 \end{aligned}
 \tag{2}
$$
With $m$ genuine flips, their times are ordered uniforms and the $m+1$ spacings are uniform on a simplex. The beta densities in (2) are obtained by summing spacings of one sign. An even number of flips starting at $+1$ gives one more positive than negative spacing, and an odd number gives equal numbers. These conditional occupation laws are classical telegraph-process results. [Cinque and Orsingher, §2](https://arxiv.org/pdf/2003.04044).

For a prefix of $\ell$ bins with $0<z_i<1$, put $M=T_{n_1}(z_1)\cdots T_{n_\ell}(z_\ell)$, with the empty product equal to the identity. Its stopped-record likelihood for initial sign $s$ and observed sign $t$ of the first constant bin is $qM_{s,t}$ after summing over the false-click total in that last bin. This count carries no additional information given that the bin has no genuine flips. Bayes comparison gives
$$
 E(\lambda,r)=\frac q2\sum_{\ell\ge0}
    \sum_{n_1,\ldots,n_\ell\ge1}\int_{(0,1)^\ell}
          \sum_{t=\pm1}\min\{M_{+,t},M_{-,t}\}\,d\mathbf z .
 \tag{3}
$$
Keeping $\ell<L$ incurs an absolute error at most $(1-q)^L/2$, by the probability that all the first $L$ bins have a genuine flip. If the remaining sum also discards any total exceeding $n_{\max}$ in those bins, that incurs at most $L\Pr(\mathrm{Pois}(\lambda)>n_{\max})/2$ by the union bound. Equation (3) therefore determines the limiting error to arbitrary precision by finite integrals with explicit truncation bounds.

## How much a supplied ending sign would help

Let $A$ be the first-bin error in the ideal experiment with the ending sign supplied. Spin symmetry cancels the factor of $1/2$ from the priors, so
$$
 A=\sum_{n\ge1}p_n\int_0^1\min\{D_n(z), B_n(z)\}\,dz .
 \tag{4}
$$
Let $w=e^{-\lambda}r\lambda$ be the probability of exactly one total click and that click being genuine. The actual full-history error obeys
$$
 \frac{A}{1-w}\ \le\ E(\lambda,r)\ \le\
 \min\!\left\{\frac{A}{q},\frac12\right\}.
 \tag{5}
$$
To see the lower bound, on the observable event $K=1$, $0<z<1$, the single flip reverses the sign and $z$ is uniform for either starting sign. The first bin then supplies only the known reversal. The remaining record is a fresh readout experiment, so the conditional error is exactly $E$. This event contributes $wE$ to the actual risk and zero to $A$. On the other first-bin events the terminal sign can only help, giving $E\ge A+wE$.

For the upper bound, classify perfectly when the first bin itself has $z=0$ or $1$. Otherwise estimate its terminal sign by running the optimal rule on later bins and then apply the first-bin decision rule with the estimated sign. The terminal error probability equals $E$ for either terminal sign by reflection symmetry with randomized ties. Therefore supplying the estimated sign adds at most $(1-q)E$ to $A$, giving $E\le A+(1-q)E$.

At small $\lambda$, (4) gives $A=\lambda^2 C_2(r)/2+O_r(\lambda^3)$, where $C_2$ is the [two-click coefficient](selector-driven-pointer-binned-homodyne.md#the-first-bin-overlaps). The expansions of $w$ and $1-q$ both start with $r\lambda$. Squeezing the gap in (5) yields
$$
 E(\lambda,r)-A(\lambda,r)=\frac{rC_2(r)}{2}\lambda^3+O_r(\lambda^4).
 \tag{6}
$$
The leading additional error comes from a one-click bin with a known reversal ahead of an ambiguous record. If every click is genuine ($r=1$), the count determines parity in each bin and the first constant bin fixes the sign. In that case the exact-occupation experiment has zero error for every finite $\lambda$. When $0<r<1$, $A>0$ and $w>0$ show that the first-bin bound is strictly below the real error.

## Justifying the noiseless limit

The ideal record can simulate the noisy one, giving the lower inequality in (1). For the other direction, process each noisy occupation by snapping to $0$ below a threshold $\eta$ and to $1$ above $1-\eta$, keeping interior values. Compare the resulting one-bin law of the count, occupation and true ending sign with the ideal law conditional on each starting sign.

When there is no genuine flip, a snap error has probability at most $\Phi(-\eta/\sigma)$. For $m\ge1$ genuine flips, each occupation density extended by zero outside $[0,1]$ is unimodal and bounded by $m$. The bound follows by writing the integer-shape beta density as $m$ times a binomial mass with $m-1$ trials. Its total variation as a function is at most $2m$. Convolution by the Gaussian therefore changes the law by at most $m\sigma\,\mathbb E|Z|$ in total variation distance, using the $L^1$ bound for translating a function of bounded variation. Snapping the noiseless continuous law moves at most $2m\eta$ mass. Applying the snap map to both sides of the convolution comparison contracts total variation. Averaging over the flip count bounds the one-bin kernel discrepancy by
$$
 D\le q\Phi(-\eta/\sigma)+r\lambda\big(\sigma\mathbb E|Z|+2\eta\big).
 \tag{7}
$$

Couple the two experiments bin by bin, with their ending signs included in the coupling. While they agree, the probability of a disagreement in the next bin is bounded by $D$. The expected number of bins examined through the stopping bin of the ideal procedure is $1/q$. The probability of any disagreement before or at that stop is at most $D/q$, by summing over the bins the ideal procedure may need. Use the stopped-record rule (3) on the snapped observations with arbitrary decisions on impossible ideal records. On the coupled agreement event it makes the same decision as in the ideal experiment. Taking $\eta=\sigma\sqrt{\log U}$ proves (1). The same coupling gives continuity in $\lambda$ by coupling each Poisson clock at two rates through its common part and the independent rate difference.

## Independent checks

The first-bin integral (4) was evaluated by quadrature. For the full-record error, 800,000 trajectories per parameter pair were generated from independent real and false Poisson counts and sorted genuine flip times. A separate forward likelihood computation for each initial sign gave the posterior loss at the stopping bin. The table reports sample means with one Monte Carlo standard error. Direct simulated decision errors agreed within two standard errors of the direct decision estimates.

| $\lambda$ | $r$ | First-bin error $A$ | Lower bound in (5) | Full-record estimate |
| ---: | ---: | ---: | ---: | ---: |
| $0.5$ | $0.5$ | $0.02366$ | $0.02789$ | $0.02811\pm0.00011$ |
| $1$ | $0.5$ | $0.07255$ | $0.08890$ | $0.09256\pm0.00019$ |
| $2$ | $0.5$ | $0.17740$ | $0.20517$ | $0.21840\pm0.00023$ |
| $1$ | $0.75$ | $0.08559$ | $0.11820$ | $0.12062\pm0.00019$ |

A separate small-$\lambda$ check used (4) and both analytic bounds in (5). At $\lambda=0.0005$, these bounds place $(E-A)/\lambda^3$ between $0.06246660$ and $0.06249003$ at $r=1/2$, approaching the coefficient $0.0625$ in (6).
