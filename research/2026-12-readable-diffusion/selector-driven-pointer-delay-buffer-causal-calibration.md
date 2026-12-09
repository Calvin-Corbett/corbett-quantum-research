# Causal preparation with a running click-delay buffer

An [unknown initial buffer](selector-driven-pointer-running-delay-buffer.md) can keep the pointer sign unreadable even when every delayed report eventually arrives. A preparation trigger based on the detector's past resolves a different question: how reliably can it learn the pending parity at the boundary where it prepares a fresh pointer? A quiet count certifies an earlier boundary. A noisy homodyne extreme can approximately certify the current boundary, at an exponential waiting cost.

## Detector and preparation rule

Use the same one-bin delay. In bin $i$ the immediate and delayed genuine flip counts $J_i,H_i$ are independent Poisson variables of means $\nu,\alpha$, where $\alpha>0$ and $\mu=\nu+\alpha$. A delayed report appears in the next bin. The observed count and analog average are
$$
 K_i=J_i+H_{i-1},\qquad Y_i=X_i+U^{-1/2}Z_i,
$$
where $X_i$ is the true pointer occupation average, $\lvert X_i\rvert\le1$, and the $Z_i$ are fresh standard normals. The running detector has a stationary pending-count distribution at the beginning of monitoring. A preparation at the end of bin $i$ sets a fresh state independently of the earlier pointer while leaving $H_i$ pending. The decoder retains the trigger decision. This is a classical delay following the diagonal Gaussian and Poisson quantum instrument. [Ng and Tsang, Gaussian and Poisson qubit readout](https://arxiv.org/abs/1405.7262). [Last and Penrose, marking and displacement of Poisson events](https://stoch.math.kit.edu/img/Last/lastpenrose2017.pdf#page=55).

A causal calibration chooses an almost surely finite bin $\tau$ from observations through that bin and estimates $H_\tau\bmod2$ at the preparation boundary. A counts-only calibration leaves the parity error at $(1-e^{-2\alpha})/2$, since $H_i$ is independent of all counts through $i$. In particular, $K_i=0$ forces $H_{i-1}=0$ and $J_i=0$, while $H_i$ still has its Poisson prior. This is the distinction between a quiet bin at its start and a quiet buffer at its end.

## An explicit trigger and its waiting time

Test the even bins for
$$
 K_i=0,\qquad |Y_i|>1+t,\qquad t\ge0.
 \tag{1}
$$
At first success prepare the pointer and report an even pending parity. The tests use disjoint pairs of bins. The conditional distribution of the absolute analog average is unchanged when the sign at the start of the tested bin is reversed. Thus the test outcomes and pending parities across tested pairs are independent with a common law. Conditional on a zero total, the true number of flips in the tested bin is $H_i\sim\mathrm{Pois}(\alpha)$.

Write $a_m(t)$ for the probability of the analog part of (1) with $m$ genuine flips. With no flips,
$$
 a_0(t)=\overline\Phi(\sqrt U t)+\overline\Phi(\sqrt U(t+2)).
$$
For $m\ge1$, the occupation density relevant to the absolute test is the symmetric beta density $g_{\lceil m/2\rceil}(x)$ proportional to $(1-x^2)^{\lceil m/2\rceil-1}$ on $[-1,1]$. For even $m$ the antisymmetric part of the physical density integrates to zero against the absolute-test probability. These occupations follow from grouping the uniform spacings between ordered genuine flip times. [Cinque and Orsingher, conditional Poisson spacings, §2](https://arxiv.org/pdf/2003.04044).

One or two genuine flips give the uniform density in this test, so
$$
 a_1(t)=a_2(t)=\int_0^2\overline\Phi\big(\sqrt U(t+w)\big)\,dw,
 \qquad
 \frac{a_1(t)}{a_0(t)}\sim\frac1{Ut}.
$$
For the asymptotic, change variable to $z=Ut\,w$. The ratio of tails $\overline\Phi(\sqrt U(t+w))/\overline\Phi(\sqrt U t)$ tends to $e^{-z}$ and is bounded by $e^{-z}$ using the translated Gaussian integral. The other tail in $a_0$ is negligible. For each $m\ge3$, the symmetric occupation density vanishes at the endpoints, so the same change of variable gives $a_m/a_1\to0$. Also $a_m\le a_1$: multiplying the occupation density by $1-x^2$ shifts its absolute value toward the center, and the test probability increases with $|x|$. These bounds justify summing the asymptotics against the fixed Poisson weights. [NIST DLMF, complementary error function asymptotic](https://dlmf.nist.gov/7.12.E1).

Let $\varepsilon_t$ be the odd-parity probability at the triggering boundary and $W_t$ the mean number of bins waited. For fixed finite $U>0$,
$$
 \begin{aligned}
 \varepsilon_t
  &=\frac{\sum_{m\ {\rm odd}}\Pr(\mathrm{Pois}(\alpha)=m)\,a_m(t)}
          {\sum_m\Pr(\mathrm{Pois}(\alpha)=m)\,a_m(t)}
    \ \sim\ \frac{\alpha}{Ut},\\
 W_t&=\frac{2e^\mu}{\sum_m\Pr(\mathrm{Pois}(\alpha)=m)\,a_m(t)}
    \ \sim\ 2e^{\mu+\alpha}\sqrt{2\pi U}\,t\,e^{Ut^2/2}.
 \end{aligned}
 \tag{2}
$$
The probability of falsely declaring the buffer empty has contributions from both $m=1$ and $m=2$ at leading order. For its parity only the one-flip term contributes. Thus
$$
 \log W_t\sim \frac{\alpha^2}{2U\varepsilon_t^2}.
 \tag{3}
$$
In a subsequent fresh preparation the infinite readout identifies the new pointer sign times the pending parity, as in the [running-buffer calculation](selector-driven-pointer-running-delay-buffer.md#what-the-late-record-identifies). The even-parity calibration guess makes the resulting simple readout error exactly $\varepsilon_t$.

With an exact occupation average ($U=\infty$), use $K_i=0$ and $|Y_i|=1$ instead. The occupation atom at an endpoint on this event certifies $H_i=0$ almost surely. The trigger has probability $e^{-\mu-\alpha}$ per tested bin, giving zero calibration error after an expected $2e^{\mu+\alpha}$ bins.

## A bound for any causal calibration

At finite $U$ there is no exact pending-parity decision at an almost surely finite causal stopping bin. More quantitatively, for fixed $\alpha>0$, fixed $U>0$ and sufficiently small causal error $\varepsilon$,
$$
 \log(2+\mathbb E\tau)\ \ge\ \frac{c_\alpha}{U\varepsilon^2}
 \tag{4}
$$
for a positive $c_\alpha$. This matches the order of the logarithmic waiting cost in (3). The bound concerns parity reported at preparation, with only the record through that boundary. It does not bound a decision using reports that arrive after preparation.

Give the calibration observer the true sign at the start of its selected bin and the number $j$ of immediate genuine flips in that bin. Conditional on these oracle values and the past, the prior of the current delayed count is still $\mathrm{Pois}(\alpha)$. Let $p_m(y)$ be the noisy analog density for $m$ total true flips in the bin with that fixed starting sign. The posterior weights for the delayed count $h$ are proportional to $\alpha^h p_{j+h}(y)/h!$.

For $m\ge1$, the noiseless density for positive starting sign is $(1+x)g_k(x)$ if $m=2k$, and $g_{k+1}(x)$ if $m=2k+1$. Therefore the next-count to current-count density ratio before convolution is $(1+1/(2k))(1-x)$ for $m=2k$ and $1+x$ for $m=2k+1$. Reflection gives the negative-start counterparts. The two-step ratio is bounded above by $3/2$ for every $m\ge1$, and the one-step ratio by $3$. These upper bounds persist after convolution.

For a lower bound put $L_y=U(1+|y|)$. Conditional on $y$ in the Gaussian convolution, the occupation density is tilted by a function with log derivative of magnitude at most $L_y$. Its beta factors are powers of $1-x$ and $1+x$ whose nonnegative exponents differ by at most one. Let $s=1/[4(1+L_y)]$. Translating the endpoint strip $[1-s,1]$ inward by $s$ gives an adjacent strip with at least a fixed positive fraction of its probability: the vanishing-endpoint factor grows by at least $2$ per power, the other factor shrinks by at most $6/7$ per power, and the tilt changes by a factor at least $e^{-1/4}$. In particular the expected distance from the endpoint is at least a fixed multiple of $s$. The same holds at the negative endpoint. Averaging the one-step ratio under this tilted law gives $p_{m+1}/p_m\ge c/(1+L_y)$ for $m\ge1$. At $m=0$, integrate the uniform one-flip density in a strip of length $s$ adjacent to the starting-sign atom. Its Gaussian likelihood is within a fixed factor of the likelihood of the atom throughout that strip, proving $p_1/p_0\ge c/(1+L_y)$ there as well.

If $j\ge1$, the two-step upper bound controls the total even and odd posterior weights by constants depending on $\alpha$ times their leading terms $p_j$ and $\alpha p_{j+1}$. The one-step bounds then give a conditional parity error at least $c_\alpha/(1+L_y)$. For $j=0$, the odd weight is comparable to $p_1$, and the even weight to $p_0+p_2$, with constants depending on $\alpha$. Using $p_0\le C(1+L_y)p_1$ and $p_2/p_1$ between $c/(1+L_y)$ and $3$ gives the same bound. This error is strictly positive on every finite record, including one selected by a stopping rule.

For a stopping bin $\tau$, the event $\{\tau\ge i\}$ depends only on the past of bin $i$. The bound $|Y_i|\le1+|Z_i|/\sqrt U$ and independence of $Z_i$ from that past give
$$
 \Pr(|Y_\tau|>1+x)\le
       2\overline\Phi(\sqrt U x)\,\mathbb E\tau,\qquad x>0 .
$$
Integrating the minimum of this bound and one yields $\mathbb E|Y_\tau|\le1+C U^{-1/2}\sqrt{\log(2+\mathbb E\tau)}$. The convexity of the reciprocal lower bound implies
$$
 \varepsilon\ge
 \frac{c_\alpha}{1+2U+C\sqrt{U\log(2+\mathbb E\tau)}} .
$$
Solving for the mean waiting time at small $\varepsilon$ proves (4).

## Independent checks

At $\alpha=0.35$, $\nu=0.55$, and $U=1.5$, Gaussian-tail quadrature at $t=8,16,32,64$ gave $\varepsilon_t Ut/\alpha=0.95252,0.98052,0.99146,0.99604$. The corresponding values of $2U\varepsilon_t^2\log W_t/\alpha^2$ were $1.00410,0.99059,0.99133,0.99442$.

In the oracle posterior check, with $j=0$ and $y=\pm256$, the parity error times $U|y|$ was $0.17560$ in both tails. The one-bin posterior thus also shows the inverse-outlier scale used in the waiting bound.

A separate simulation used independent immediate and delayed Poisson flips and raw analog noise. For each threshold, 22,000 trials continued until the first success of the detector trigger.

| Threshold $t$ | Parity error from quadrature | Simulated parity error | Mean wait from quadrature | Simulated mean wait |
| ---: | ---: | ---: | ---: | ---: |
| $0.25$ | $0.16211$ | $0.16114\pm0.00248$ | $14.772$ | $14.623\pm0.092$ |
| $1$ | $0.12015$ | $0.11850\pm0.00218$ | $54.286$ | $54.171\pm0.359$ |

Displayed uncertainties are Monte Carlo standard errors. Waiting times are in bins.
