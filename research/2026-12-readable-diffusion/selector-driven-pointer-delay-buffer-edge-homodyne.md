# Edge-resolved homodyne calibration of a running delay buffer

A single homodyne average over a bin makes passive preparation expensive. The [whole-bin calibration bound](selector-driven-pointer-delay-buffer-causal-calibration.md) gives an expected waiting time exponential in the inverse square of the allowed parity error. Keeping two weighted homodyne integrals, one near each edge, changes the exponent to the inverse first power. Giving the decoder the entire homodyne waveform cannot improve that power.

## Result and experiment

Use the same symmetric diagonal qubit. The genuine immediate and delayed flip counts have means $\nu$ and $\alpha>0$ per bin, and $\mu=\nu+\alpha$. The detector observes the total $K_i=J_i+H_{i-1}$, where each event in $H_i$ is reported one bin late. The pending parity at the end of bin $i$ is the parity of $H_i$. At a causal preparation time the true pointer is set afresh without changing the pending reports.

Measure time in units of one bin, and write the time-resolved homodyne signal as
$$
 dR_t=\sqrt U\,S_t\,dt+dW_t,\qquad U=b^2\delta,
$$
with $0<U<\infty$, $S_t=\pm1$, and independent Wiener noise. Filtering or compressing this output leaves the physical detector coupling unchanged. The problem is to report pending parity at a stopping bin using observations only through that bin. It is separate from estimating the parity with later reported clicks. [Ng and Tsang, Gaussian drift likelihoods for Markov qubit measurements, §III](https://arxiv.org/pdf/1405.7262).

At fixed $\alpha,\nu,U$, let $W_{\rm opt}(\varepsilon)$ be the infimum of the expected number of bins waited by a causal calibration with parity error at most $\varepsilon$, allowing the full homodyne record in each bin. As $\varepsilon\to0$,
$$
 \log W_{\rm opt}(\varepsilon)
       =\Theta\!\left(\frac{\alpha}{U\varepsilon}\right).
 \tag{1}
$$
The upper bound needs only two scalar integrals in a tested bin. For the trigger below, the best constant within its one-parameter threshold family is $\varepsilon\log W\to 2\alpha/U$. The lower bound controls the order for all causal rules.

## A trigger using the two edges

Fix $0<\ell<1/2$ and use a small parameter $\eta>0$ in the weight $f_\eta(s)=1/(\eta+s)$, where $s\in[0,\ell]$ measures distance from the left or right boundary. From the left and right windows retain their respective integrals $Z_L,Z_R$ of this weight against $dR$. Let
$$
 A_\eta=\int_0^\ell f_\eta(s)\,ds=\log(1+\ell/\eta),\qquad
 V_\eta=\int_0^\ell f_\eta(s)^2\,ds=\eta^{-1}-(\eta+\ell)^{-1}.
$$
Both integrals have noise variance $V_\eta$, with independent noise conditional on the path. In each even bin, test for $K_i=0$ and
$$
 |Z_L|,\ |Z_R|>\sqrt U\,A_\eta+\frac{\gamma V_\eta}{\sqrt U},
 \qquad \gamma>\tfrac12 .
 \tag{2}
$$
At the first acceptance prepare the fresh pointer and estimate parity by the product of the two observed signs. Conditional on $K_i=0$ there were no immediate flips in the bin, and the current delayed clock is still Poisson of mean $\alpha$. Its parity is precisely the product of the signs at the two bin boundaries. Even-bin tests use disjoint pairs of bins. Reversing the sign at the start of a tested bin reverses both analog observations in distribution, so the acceptance law and parity-error law are independent of that starting sign. The tests thus give independent trials for acceptance and correctness.

For one edge, let $D=\int_0^\ell f_\eta(s)\mathbf1_{\{S(s)\ne\sigma\}}\,ds$ be the weighted time with sign opposite a proposed report $\sigma$. Normalize the probability of passing the test with that orientation by $p_\eta=\overline\Phi(\gamma\sqrt{V_\eta/U})$, the aligned no-flip tail. The ratio is
$$
 r_\eta(D)=
 \frac{\overline\Phi\big(\gamma\sqrt{V_\eta/U}
                  +2\sqrt{U/V_\eta}\,D\big)}
      {\overline\Phi\big(\gamma\sqrt{V_\eta/U}\big)}
 \le e^{-2\gamma D}.
 \tag{3}
$$
The bound follows by translating the Gaussian tail integral. If $D$ tends to a finite limit, the ratio tends to $\exp(-2\gamma D)$ by the Gaussian tail asymptotic. [NIST DLMF, complementary error function asymptotics](https://dlmf.nist.gov/7.12.E1).

Sum the product of the two ratios in (3) over the four candidate sign pairs and average over the delayed Poisson path. Call the result $a_\eta$, the acceptance probability conditional on $K_i=0$ divided by $p_\eta^2$. For a fixed path the sign pair that matches the true boundary signs has finite limiting weighted mismatch on both edges. It has no mismatch between a boundary and the first flip away from that boundary. A pair with the wrong sign at either edge has a diverging mismatch there. Dominated convergence gives $a_\eta\to a_*>0$, where $a_*$ is the expected exponential of $-2\gamma$ times the matched pair's total limiting mismatch. The paths with no flips in either edge already give a positive contribution to $a_*$.

Write $b_\eta$ for the normalized probability of acceptance with the wrong parity. This means exactly one of the two reported signs disagrees with its boundary sign. For the term with the wrong sign at the left, if its first flip is at distance $s<\ell$ from that boundary, move that first flip to the boundary for comparison. The modified path starts in the opposite sign and agrees with the original path after $s$. The wrong-left mismatch of the original path equals the matched-left mismatch of the modified path plus $\log(1+s/\eta)$. The other edge is unchanged. Conditional on the first flip at $s$, the remaining path has fresh Poisson flips. In the integral over $s$, set $s=\eta z$. For fixed $z$, the modified path tends to a fresh Poisson path, by coupling its later flips to a common Poisson clock and dropping only the vanishing initial interval. The matched quantities then converge to the same contribution defining $a_*$. Equation (3) bounds the scaled integrand by $\alpha(1+z)^{-2\gamma}$, which is integrable. The event with no flips in the left window contributes at most $(1+\ell/\eta)^{-2\gamma}=o(\eta)$. Thus the wrong-left term divided by $\eta$ tends to $\alpha a_* /(2\gamma-1)$. Reversing the times of the Poisson flips gives the same limit for the wrong-right term; the matched weights and misclassification are invariant under a simultaneous reversal of both signs.

The trigger error is $\varepsilon_\eta=b_\eta/a_\eta$. Since $\Pr(K_i=0)=e^{-\mu}$, its expected wait is $W_\eta=2e^\mu/(p_\eta^2 a_\eta)$. It follows that
$$
 \varepsilon_\eta\sim\frac{2\alpha\eta}{2\gamma-1},\qquad
 \log W_\eta\sim\frac{\gamma^2}{U\eta},\qquad
 \varepsilon_\eta\log W_\eta\longrightarrow
       \frac{2\gamma^2\alpha}{U(2\gamma-1)}.
 \tag{4}
$$
The last expression is minimized at $\gamma=1$, giving the stated coefficient for the trigger. The weights are square-integrable for each positive $\eta$; they do not require increasing the homodyne coupling. The calibration uses increasingly fine temporal weighting as the target error decreases.

## A lower bound even with the full waveform

Fix a short final window of length $w$ in each bin. Give the decoder the immediate flips and their times in that window, the true sign at its start, and the accumulated delayed count before the window. These oracle data can only improve the parity decision. The current reported total contains no delayed flip from the window. After removing the known immediate-flip parity and initial sign from the homodyne drift by a sign rotation, the window's observation $\widetilde R$ starts with drift $+\sqrt U$ and reverses through fresh delayed flips of rate $\alpha$. All earlier observations and the reported count leave these new flips independent before accounting for the window's homodyne path.

Compare with observation under the unchanged positive drift. A path with $m$ delayed flips has likelihood ratio
$$
 \exp\!\left(-2\sqrt U
        \sum_{\text{negative intervals }[a,b]}
                   (\widetilde R_b-\widetilde R_a)\right),
$$
since the squared drifts are equal. This is the Gaussian path likelihood for a fixed candidate hidden path. Give the window its own time origin and put $D_w=\sqrt U\sup_{t\le w}|\widetilde R_t-\widetilde R_0|$. On $D_w\le d$ for a fixed positive $d$, the candidate ratio is between $e^{-4dm}$ and $e^{4dm}$. The even posterior weight includes the no-flip path and the odd weight includes the one-flip paths. Summing the upper bound over the Poisson count bounds the total likelihood by $\exp[\alpha w(e^{4d}-1)]$. If $\alpha w\le1$, the posterior probability of the less likely parity is therefore at least $c_d\alpha w$ on the good event, with a positive constant depending only on $d$.

Under the physical law, $D_w\le Uw+\sqrt U\sup_{t\le w}|\widetilde W_t|$, where $\widetilde W$ is a standard Brownian motion after the sign rotation. With $Uw\le d/2$, reflection of Brownian motion and a Gaussian tail bound give
$$
 \Pr(D_w>d\mid\text{history before the bin})\le
                       4\exp[-d^2/(8Uw)].
$$
For a causal stopping bin $\tau$ the probability of selecting a bad window is at most this bound times $\mathbb E\tau$, since $\{\tau\ge i\}$ is decided before bin $i$. Choose $w=2\varepsilon/(c_d\alpha)$. For sufficiently small $\varepsilon$ the restrictions on $w$ hold. A decision error at most $\varepsilon$ requires the selected window to be bad with probability at least $1/2$, even with the oracle. This implies
$$
 \mathbb E\tau\ge \tfrac18
                \exp\!\left(\frac{d^2 c_d\alpha}{16U\varepsilon}\right).
$$
Together with (4) it proves (1). Without vanishing noise, the likelihoods of both parities on a nonzero final interval are positive almost surely. There is consequently no exact parity certification at an almost surely finite stopping bin in this model, even with the full homodyne waveform.

## Independent checks

For $\alpha=0.55$, $\nu=0.4$, $U=3$, $\ell=1/3$ and $\gamma=1$, the trigger was evaluated by stratifying the Poisson count and sampling 180,000 independent sets of exact sorted flip times for each nonzero stratum. Conditional Gaussian tails were integrated analytically, keeping the common rare-tail factor scaled out. Counts above 11 have total probability below $10^{-12}$. The one-flip term was also integrated directly over the flip time; at $\eta=1/512$ its normalized wrong-acceptance integral was $0.00378547$, compared with $0.00375710$ by simulation.

| $\eta$ | Parity error | $\varepsilon_\eta/\eta$ | $\varepsilon_\eta\log W_\eta$ |
| ---: | ---: | ---: | ---: |
| $1/16$ | $0.04337\pm0.00015$ | $0.69393$ | $0.43281$ |
| $1/64$ | $0.01479\pm0.00009$ | $0.94648$ | $0.40203$ |
| $1/256$ | $0.004126\pm0.000049$ | $1.05617$ | $0.38170$ |
| $1/512$ | $0.002097\pm0.000035$ | $1.07356$ | $0.37435$ |

The error uncertainties are one Monte Carlo standard error. Equation (4) predicts limits $1.10$ and $0.36667$ in the last two columns.
