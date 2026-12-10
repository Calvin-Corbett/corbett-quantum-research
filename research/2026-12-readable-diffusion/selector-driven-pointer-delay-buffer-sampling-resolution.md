# Time sampling needed for fast delayed-buffer calibration

The [sharp full-waveform calibration](selector-driven-pointer-delay-buffer-sharp-calibration.md) uses a weighted integral close to the preparation boundary. The weighting becomes more concentrated as the target error falls. A detector that samples on a fixed grid has a different asymptotic law, even if it saves every interval average on that grid.

## Results

As before, immediate and one-bin-delayed genuine flips are independent Poisson clocks with per-bin means $\nu$ and $\alpha>0$. The observed count in bin $i$ is $K_i=J_i+H_{i-1}$. The preparation decision estimates the parity of $H_i$ by the end of the bin, before its delayed reports arrive. Time within a bin is scaled to $[0,1]$, and the analog record satisfies $dR_t=\sqrt U\,S_t\,dt+dW_t$ with $0<U<\infty$. The detector stores the integral over each interval of a partition that includes the bin boundary. This is a sampling operation on the diagonal homodyne instrument. [Ng and Tsang, continuous Gaussian readout likelihood, §III](https://arxiv.org/pdf/1405.7262).

Let $w$ be the length of the final interval of a fixed partition and $W_{\mathcal P}(\varepsilon)$ the optimal mean number of bins waited for causal error at most $\varepsilon$. At fixed $\alpha,\nu,U$,
$$
 \lim_{\varepsilon\downarrow0}\varepsilon^2\log W_{\mathcal P}(\varepsilon)
       =\frac{\alpha^2 w}{8U}.
 \tag{1}
$$
The last interval determines this constant even when every earlier interval is available. A uniform grid of $m$ samples per bin has $w=1/m$. More generally if the final cell $w=w(\varepsilon)$ has $w/\varepsilon\to\infty$, $\liminf (\varepsilon^2/w)\log W_{\mathcal P}(\varepsilon)\ge\alpha^2/(8U)$. In that regime $\varepsilon\log W_{\mathcal P}(\varepsilon)\to\infty$, so the full-waveform scale is out of reach.

A uniform grid with width $\Delta=o(\varepsilon/\alpha)$ suffices to recover the sharp waveform constant $\varepsilon\log W\to\alpha/(2U)$ using a digital weighted sum. At fixed $\alpha>0$, these bounds identify the order of the time resolution needed for inverse-error waiting. The calculation below also gives the coefficient of this weighted-sum trigger when the grid resolves the weighting scale by only a finite number of cells.

## A posterior bound from the final cell

Write the final normalized average as
$$
 Y=\frac{1}{w\sqrt U}\int_{1-w}^1 dR .
$$
Conditional on the path it is Gaussian with mean equal to the average sign $x\in[-1,1]$ and variance $(Uw)^{-1}$. Give the decoder the entire immediate flip schedule and the true physical state and delayed-count prefix at the start of the last cell. The observed click total supplies no delayed counts from the current bin. After conditioning on this oracle information and the earlier samples, the remaining delayed flips form a fresh Poisson clock of rate $\alpha$. Even the oracle must learn the effect of those flips from $Y$.

For an observed value $y$, inserting a delayed flip at distance $s$ from the right boundary changes the average by at most $2s/w$. The log Gaussian likelihood as a function of its mean has derivative of magnitude at most $Uw(|y|+1)$ for means in $[-1,1]$. The insertion therefore changes the likelihood by a ratio between $e^{-Ls}$ and $e^{Ls}$, with $L=2U(|y|+1)$, irrespective of all other flips. A sequence of insertions obeys the product of these bounds.

Fix a terminal interval of length $a\le w$ and condition temporarily on all delayed flips before it. Against the likelihood weight for no flip in the terminal interval, the weight for exactly one flip is at least $\alpha\int_0^a e^{-Ls}ds$ times as large. The total weight from all counts in that interval is at most $\exp(\alpha\int_0^a e^{Ls}ds)$ times as large. Both bounds follow by integrating the Poisson times and comparing candidate paths with the zero-flip path. A single flip reverses parity. For $\alpha a\le1/2$ the normalized overlap is therefore at least
$$
 r(y)\ \ge\
 \frac{\alpha(1-e^{-La})}{L}
 \exp\!\left[-\frac{\alpha(e^{La}-1)}{L}\right].
 \tag{2}
$$
This bound is uniform in the preceding path, so it also bounds the error for the mixture over that path. The partition of the latent path at $a$ is only a pointwise way to bound the density and can be chosen separately for each $y$.

Choose $a=\min\{w,(2\alpha)^{-1},\log(1+L)/(2L)\}$. For fixed $w>0$ and $|y|\to\infty$, (2) is asymptotic to $\alpha/[2U(|y|+1)]$, while bounded $|y|$ leaves a uniform positive lower bound. For varying $w/\varepsilon\to\infty$, the same bound implies that an oracle posterior error at most $(1+\xi)\varepsilon$ requires
$$
 |y| \ \ge\ (1-o(1))\,\frac{\alpha}{2U(1+\xi)\varepsilon}.
 \tag{3}
$$
To see the uniform implication, if $L\varepsilon\to0$, the bound (2) is at least a fixed multiple of $\alpha\min(w,1/L)$ and therefore exceeds $\varepsilon$ by a diverging factor. If $L\varepsilon$ tends to a positive finite limit, $Lw\to\infty$ and the bound is asymptotic to $\alpha/L$. Larger $L\varepsilon$ already satisfies (3).

Markov's inequality requires a fixed positive fraction of any stopped record with mean parity error $\varepsilon$ to have oracle posterior error at most $(1+\xi)\varepsilon$. At each bin the tail in (3) is bounded by the centered Gaussian tail above the largest allowed mean magnitude, since $|Y|\le1+|Z|/\sqrt{Uw}$ with fresh standard normal $Z$. The probability that the stopping rule selects such a tail is at most its one-bin bound times the expected wait. Its logarithmic cost is $Uw(|y|-1)^2/2$ to leading order. With (3), then $\xi\downarrow0$, this proves the stated lower bound in (1), including the varying-width claim. [NIST DLMF, complementary error function asymptotics](https://dlmf.nist.gov/7.12.E1).

## A final-cell trigger attains the fixed-grid constant

Train the sign reference $I$ from the parity-corrected averages of even bins as in the [sharp waveform calculation](selector-driven-pointer-delay-buffer-sharp-calibration.md#a-sign-reference-from-detections-before-the-trigger). The ordinary bin average is available by summing the sampled integrals. Using $O(\log(1/\varepsilon))$ training bins makes the sign error negligible. Test subsequent even bins for $K_i=0$ and $|Y|>1+t$, using only their final cell's average in the second test. On $K_i=0$, the sign at the start of the bin is known from the trained reference and the observed parity. Estimate the final sign by $\operatorname{sgn}Y$ and multiply the two signs to report the pending parity.

Conditional on a zero reported count the only physical flips in the final cell are delayed flips. Looking backward from the final sign, their times are again Poisson. Normalize the tail probabilities by $p_0(t)=\overline\Phi(\sqrt{Uw}\,t)$. A path with no flips inside the cell contributes a normalized acceptance tending to one. Every fixed path with interior flips has acceptance tending to zero because its average has magnitude strictly below one, so the normalized overall acceptance tends to $e^{-\alpha w}$. For wrong-sign acceptance, if the first reversed flip is at distance $s$ from the boundary, the mismatch duration $D$ is at least $s$. The normalized tail is
$$
 \frac{\overline\Phi(\sqrt{Uw}(t+2D/w))}{p_0(t)}
   \le e^{-2UtD}.
$$
Change variables to $z=2Ut s$. With no further flips the integrand tends to $e^{-z}$, and with further flips it tends to zero for almost every remaining fixed path. The no-flip wrong-sign contribution is exponentially small in $t$ for fixed $w$. Thus the normalized wrong-sign probability is asymptotic to $e^{-\alpha w}\alpha/(2Ut)$, by dominated convergence. The accepted parity error with a correct sign reference is $\varepsilon_t\sim\alpha/(2Ut)$. The geometric mean wait has $\log W_t\sim Uw t^2/2$. This gives the upper constant in (1).

## The digital weighted trigger and the grid scale

Consider a uniform digitizer with cell width $\Delta$, and use the last full cells that fit in a fixed terminal window $\ell\in(0,1)$. For the [terminal weighting](selector-driven-pointer-delay-buffer-sharp-calibration.md#a-one-edge-trigger-reaches-the-coefficient) $1/(\eta+s)$, replace the weight by its cell average and take a weighted sum of the recorded integrals. Let $\rho=\lim\Delta/\eta\in[0,\infty)$ as $\eta\to0$. In scaled distance $z=s/\eta$, the cumulative weight for $\rho>0$ is the piecewise-linear interpolant $L_\rho(z)$ of $\log(1+z)$ at the nodes $k\rho$. Set $L_0(z)=\log(1+z)$ and define
$$
 D_\rho=\int_0^\infty (L_\rho'(z))^2\,dz,\qquad
 J_{\rho,\gamma}=\int_0^\infty e^{-2\gamma L_\rho(z)}\,dz,\qquad
 \gamma>\tfrac12 .
$$
The Gaussian variance of the weighted integral is asymptotic to $D_\rho/\eta$. In the nearest-flip integral for an incorrect terminal sign, the extra mismatch cost for a flip at $s=\eta z$ tends to $L_\rho(z)$ rather than $\log(1+z)$. The matched-path acceptance has the same positive limit factor as in the continuously weighted calculation. The dominated arguments remain valid because for bounded mesh ratios the scaled primitives are bounded below by $\log(1+z)-O(1)$, and their derivatives are bounded by a constant times $(1+z)^{-1}$. With the threshold of the terminal trigger adjusted to the actual weight variance, the limits are therefore
$$
 \varepsilon_\eta\sim\alpha\eta J_{\rho,\gamma},\qquad
 \log W_\eta\sim\frac{\gamma^2D_\rho}{2U\eta},\qquad
 \varepsilon_\eta\log W_\eta
       \longrightarrow\frac{\alpha}{2U}\,\gamma^2D_\rho J_{\rho,\gamma}.
 \tag{4}
$$

For $\rho=0$ and $\gamma=1$, $D_0=J_{0,1}=1$. Choosing $\eta$ proportional to the target error divided by $\alpha$ and $\Delta=o(\eta)$ attains the exact waveform constant. For $\rho>0$, Cauchy–Schwarz applied to $\int_0^\infty L_\rho'e^{-\gamma L_\rho}dz=1/\gamma$ gives $\gamma^2D_\rho J_{\rho,\gamma}>1$. Equality would require $L_\rho'$ proportional to $e^{-\gamma L_\rho}$, impossible on a positive-width interval where $L_\rho$ is linear with positive slope. This strict loss at positive mesh ratio applies to the cell-averaged reciprocal weight. It does not claim optimality of that weight among all digital rules at the crossover.

## Independent checks

At $\alpha=0.55$, $\nu=0.4$ and $U=3$, Gaussian-tail quadrature over the conditional beta occupation densities gave the following ratios of $\varepsilon_t^2\log W_t$ to the theoretical constant in (1).

| Final width $w$ | Threshold $t=16$ | $t=64$ | $t=256$ |
| ---: | ---: | ---: | ---: |
| $1/8$ | $1.04802$ | $1.00271$ | $0.99975$ |
| $1/2$ | $1.00803$ | $0.99882$ | $0.99942$ |

The integrals in (4) are sums of linear-cell contributions. For $\gamma=1$ and $\rho=0.5,1,2,4,8$, the numerical factors $\gamma^2D_\rho J_{\rho,\gamma}$ were $1.00662,1.02373,1.07309,1.18171,1.36333$. An independent weighted-sample check used 150,000 sorted Poisson paths per nonzero count stratum and computed the conditional Gaussian gate tails. At $\rho=4$ with 64, 256 and 1024 samples per bin, $\varepsilon_\eta\log W_\eta$ was $0.11535,0.10532,0.10462$, with Monte Carlo standard errors approximately $0.00186,0.00343,0.00711$. The limiting prediction from the cell integrals is $0.10832$.
