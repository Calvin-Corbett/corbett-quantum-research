# The sharp waiting constant for delayed-report calibration

The [two-edge calibration](selector-driven-pointer-delay-buffer-edge-homodyne.md) improved the waiting-time exponent from inverse squared parity error to inverse parity error. The sharp constant is smaller than that trigger's constant. The earlier record supplies a sign reference, so the detector can use only the final edge of a tested bin. A finite-time Wonham-filter bound shows that this improvement already reaches the optimal constant.

## Result

Keep the same diagonal qubit, fixed immediate and delayed flip means $\nu$ and $\alpha>0$ per bin, and delayed output $K_i=J_i+H_{i-1}$. Time inside each bin is measured in units of the bin width $\delta$. The complete analog observation is $dR_t=\sqrt U S_t\,dt+dW_t$ in these units, with $0<U=b^2\delta<\infty$. Calibration is passive until its stopping bin and estimates the pending parity $(-1)^{H_\tau}$ using only observations through that bin.

Let $W_*(\varepsilon)$ be the infimum of the mean number of bins waited among causal rules with error at most $\varepsilon$. Then
$$
 \lim_{\varepsilon\downarrow0}\varepsilon\log W_*(\varepsilon)
       =\frac{\alpha}{2U}.
 \tag{1}
$$
In physical units this coefficient is $h/(2b^2)$ for the delayed flip rate $h=\alpha/\delta$. The detector can reach it by estimating a sign reference from ordinary homodyne bin averages and then testing one weighted integral in each candidate bin. The previous two-edge trigger had coefficient $2\alpha/U$.

## A sign reference from detections before the trigger

Let $P_i=(-1)^{\sum_{j\le i}K_j}$ and $I=S_0(-1)^{H_0}$. The [running-buffer identity](selector-driven-pointer-running-delay-buffer.md#what-the-late-record-identifies) is $P_iS_{i\delta}=I(-1)^{H_i}$. Correct the measured occupation average in each bin by multiplying it by $P_{i-1}$. As in that calculation the resulting even-bin samples are independent conditional on $I$ and have mean $I c$, with
$$
 c=e^{-2\alpha}\frac{1-e^{-2(\nu+\alpha)}}{2(\nu+\alpha)}>0.
$$
Their bounded occupation part has range contained in $[-1,1]$, and their independent Gaussian part has variance $1/U$. The sample mean over $M$ even bins estimates $I$ by its sign with error at most $\exp[-M c^2/(2(1+1/U))]$ by the exponential moment bound for a bounded variable plus a Gaussian. Use $M=O(\log(1/\varepsilon))$ training samples to make this error at most $\varepsilon^2$.

After training, test even bins, with an intervening odd bin between the training record and the first tested bin. In any candidate bin with $K_i=0$, the pending count $H_{i-1}$ at its start is zero, and $J_i=0$. Hence the true starting sign is $I P_{i-1}$ and the only genuine flips in this bin are the rate-$\alpha$ delayed clock. An accurate estimate of $I$ supplies the starting sign for the decision. The trigger below uses only the absolute value of its analog integral and its zero-count condition, so the gate probabilities are independent of the start sign and of the sign reference training result.

## A one-edge trigger reaches the coefficient

Fix a final window of length $\ell\in(0,1)$ and weight the waveform by $f_\eta(s)=1/(\eta+s)$, where $s$ is distance from the final boundary. Let $Z$ be the resulting integral against $dR$, and define $A_\eta=\int_0^\ell f_\eta(s)\,ds$ and $V_\eta=\int_0^\ell f_\eta(s)^2\,ds$. Accept the first tested bin with $K_i=0$ and
$$
 |Z|>\sqrt U A_\eta+\gamma V_\eta/\sqrt U,\qquad \gamma>1/2.
 \tag{2}
$$
Use $\operatorname{sgn}Z$ for the ending pointer sign and the trained starting sign for the parity. Conditional on $K_i=0$ the final window's homogeneous Poisson flips are independent of the earlier clocks. The even-bin tests use disjoint clock increments and sign-symmetric absolute tests.

Normalize the analog acceptance probabilities by $p_\eta=\overline\Phi(\gamma\sqrt{V_\eta/U})$. Given an orientation and a path with weighted mismatch $D=\int_0^\ell f_\eta(s)\mathbf1_{\{S(s)\ne\text{orientation}\}}ds$, the ratio of its orientation-tail probability to $p_\eta$ is
$$
 r_\eta(D)=
 \frac{\overline\Phi(\gamma\sqrt{V_\eta/U}+2\sqrt{U/V_\eta}\,D)}
      {\overline\Phi(\gamma\sqrt{V_\eta/U})}
 \le e^{-2\gamma D}.
$$
It tends to $e^{-2\gamma D_*}$ when $D\to D_*<\infty$. The matched orientation has a finite limiting mismatch almost surely, while the opposite orientation has a diverging mismatch. Thus the normalized total acceptance converges to a positive mean $a_*=\mathbb E[e^{-2\gamma D_*}]$ for the matched sign. [NIST DLMF, Gaussian tail asymptotics](https://dlmf.nist.gov/7.12.E1).

Read the Poisson clock backwards from the final boundary. If its nearest flip is $s<\ell$ from that boundary, moving that first reversed flip to the boundary turns the wrong orientation into a matched one on the modified path. The original wrong orientation incurs an additional mismatch $\log(1+s/\eta)$. The remaining path has fresh Poisson flip times. Setting $s=\eta z$ in the first-flip integral, the modified path converges to the matched fresh path and the integrand is bounded by $\alpha(1+z)^{-2\gamma}$. The event with no flip in the final window contributes $O(\eta^{2\gamma})$. Hence the normalized wrong-orientation probability divided by $\eta$ tends to $\alpha a_* /(2\gamma-1)$. This is the [edge-trigger likelihood calculation](selector-driven-pointer-delay-buffer-edge-homodyne.md#a-trigger-using-the-two-edges) applied to a single boundary.

Consequently with the starting sign given correctly, the trigger error and mean wait satisfy
$$
 \varepsilon_\eta\sim\frac{\alpha\eta}{2\gamma-1},
 \qquad
 W_\eta\sim\frac{2e^{\nu+\alpha}}{p_\eta a_*},
 \qquad
 \varepsilon_\eta\log W_\eta\longrightarrow
        \frac{\gamma^2\alpha}{2U(2\gamma-1)} .
 \tag{3}
$$
Here $V_\eta\sim1/\eta$, which gives the last expression from the Gaussian tail. Minimizing over $\gamma>1/2$ gives $\gamma=1$. For a target $\varepsilon$, choose $\eta=(1-\zeta)\varepsilon/\alpha$ with $0<\zeta<1$ fixed. The training error is at most $\varepsilon^2$, the trigger error is asymptotic to $(1-\zeta)\varepsilon$, and the training time is negligible in $\varepsilon\log W$. Sending $\zeta$ to zero gives the upper bound in (1).

## Finite-time confidence tail and the lower bound

Give the observer the true sign at the start of the tested bin and the times of all immediate flips in it. After removing the known immediate flips by a sign rotation, and orienting the known initial sign positively, the hidden sign in that bin starts positive and reverses through a fresh Poisson clock of rate $\alpha$. Its observation is the standard symmetric telegraph process in Gaussian noise of strength $U$. The reported count and the earlier history add no information about this fresh delayed clock under the oracle conditioning.

For this filter let $p_t$ be the probability of the positive sign and $X_t=p_t/(1-p_t)$ its odds. The binary Wonham equation and Itô's formula give
$$
 dX_t=\left[\alpha(1-X_t^2)+\frac{4U X_t^2}{1+X_t}\right]dt
                +2\sqrt U X_t\,dB_t,
 \tag{4}
$$
where $B_t$ is the innovations Brownian motion. By reflection the reciprocal odds have the same drift and opposite noise sign. At every positive time the odds are finite and positive, even for the pure starting sign, since both endpoint hypotheses have positive prior weight and their bounded-drift observation laws are equivalent on the finite window. [Wonham, optimal nonlinear filtering](https://doi.org/10.1137/0302028). [Guo, Shamai and Verdú, binary telegraph Wonham equation, Eq. (115)](https://arxiv.org/pdf/cs/0412108).

Take any $0<\lambda<\alpha/(2U)$. On the second half of a bin use elapsed time $s\in[0,1/2]$, $a(s)=4\lambda s^2$, and $F(s,x)=e^{a(s)x}$. For the generator $\mathcal L$ in (4),
$$
 \frac{(\partial_s+\mathcal L)F}{F}
 \le -(\alpha-2U\lambda)a(s)x^2
       +(a'(s)+4Ua(s))x+\alpha a(s).
$$
Completing the square gives a uniform finite upper bound because $(a'+4Ua)^2/a$ is bounded for $s>0$. Also $F(0,x)=1$ for every finite $x$. The corresponding exponentially discounted nonnegative process is a local supermartingale and hence gives an exponential-moment bound at the end of the bin, uniformly in the halfway odds. The same bound holds for reciprocal odds. Therefore for the oracle terminal parity error $E_i=\min(p_1,1-p_1)$,
$$
 \Pr(E_i\le r\mid\text{history before bin }i)
   \le C_\lambda\exp[-\lambda(1-r)/r] .
 \tag{5}
$$
This is a finite-window estimate. It does not assume the filter has reached stationarity, which would require control of its rare tail after a pure start.

For a causal stopping bin $\tau$ with average error at most $\varepsilon$, the oracle has $\mathbb E E_\tau\le\varepsilon$. With $r=(1+\xi)\varepsilon$, Markov's inequality gives $\Pr(E_\tau\le r)\ge\xi/(1+\xi)$. On the other hand, (5) and predictability of $\{\tau\ge i\}$ bound that probability by $C_\lambda e^{-\lambda(1-r)/r}\mathbb E\tau$. Thus $\liminf_{\varepsilon\downarrow0}\varepsilon\log W_*(\varepsilon)\ge\lambda/(1+\xi)$. Send $\lambda$ up to $\alpha/(2U)$ and $\xi$ down to zero to complete the proof of (1).

The same coefficient is the exact logarithmic tail constant of $E_i$ for one oracle bin. In (3), conditional on acceptance the oracle's mean posterior error is at most the trigger error. Markov's inequality therefore puts a fixed fraction of those accepted paths below $(1+\xi)\varepsilon_\eta$ in posterior error. The acceptance probability has logarithm asymptotic to $-1/(2U\eta)$ at $\gamma=1$. Together with (5) and $\varepsilon_\eta\sim\alpha\eta$, this gives $\lim_{r\downarrow0}-r\log\Pr(E_i\le r)=\alpha/(2U)$.

## Independent checks

At $\alpha=0.55$, $\nu=0.4$, $U=3$, $\ell=1/3$ and $\gamma=1$, sorted Poisson flip-time simulations used 200,000 paths per nonzero count stratum and evaluated the conditional Gaussian gate tails directly. The one-flip contribution was also integrated over its flip time. The predicted limits of $\varepsilon_\eta/\eta$ and $\varepsilon_\eta\log W_\eta$ are $0.55$ and $0.09167$.

| $\eta$ | Trigger error | $\varepsilon_\eta/\eta$ | $\varepsilon_\eta\log W_\eta$ |
| ---: | ---: | ---: | ---: |
| $1/16$ | $0.02200\pm0.00010$ | $0.35192$ | $0.12781$ |
| $1/64$ | $0.007425\pm0.000058$ | $0.47520$ | $0.10702$ |
| $1/256$ | $0.002089\pm0.000030$ | $0.53489$ | $0.09837$ |
| $1/1024$ | $0.000545\pm0.000016$ | $0.55772$ | $0.09573$ |

The error uncertainties are Monte Carlo standard errors. A separate exponentially fitted finite-volume calculation in log odds started at log odds $8$ and evolved the filter law over one bin with zero flux imposed at log odds $\pm9$. On the finer grid of spacing $0.004$ and time step $1/3200$, it gave $-r\log\Pr(E_i\le r)=0.092923,0.092448,0.092132,0.091733$ at $r=0.01,0.005,0.0025,0.00125$. The coarser grid gave $0.093105,0.092268,0.091956,0.091930$. These finite-grid values check the rare-tail constant against the finite-time dynamics; the proof uses the uniform moment bound rather than the gridded tail.
