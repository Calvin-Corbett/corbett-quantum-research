# False clicks and the information needed to read a binary pointer

An unmarked click can come from a genuine pointer flip or from the detector itself. Even a counter that registers every real flip can lose the parity of those flips when the two kinds of clicks are indistinguishable. In the symmetric binary model below, the condition for vanishing error is set by the homodyne signal rate divided by the sum of the missed-flip rate and the smaller of the genuine-click and false-click rates. Keeping the timestamps improves the error further. With false clicks and perfect detection of real flips, the best error at strong signal is linear in the inverse signal strength, with an explicit coefficient.

## The symmetric model

Take equiprobable $Z$ eigenstates of a qubit, a Hamiltonian diagonal in $Z$, and separate upward and downward bath jump operators. The outgoing transitions from either pointer label have the same rates. Genuine registered flips have rate $j$, missed flips have rate $h$, and an independent detector background generates false clicks at rate $d$. Use the unit-noise homodyne record $dY_t=b S_t\,dt+dW_t$ for pointer $S_t=\pm1$, with $b\ge0$. The observed counter reports times without direction or provenance. It has intensity $\nu=j+d$ independent of $S_t$. Brownian noise, the registered-flip clock, the missed-flip clock, and the false-click clock are independent. These are instantaneous Markov detectors.

The unnormalized quantum click update is
$$
 \rho\longmapsto
 j(\sigma_-\rho\sigma_++\sigma_+\rho\sigma_-)+d\,\rho .
$$
On diagonal preparations this and the no-click dynamics give the stated binary model exactly. The background term is the identity operation with a registered classical outcome. Such dark-count terms and loss are standard in photodetection filtering. The theorem here concerns the optimum initial-label error under joint homodyne and count access. [Rouchon, imperfect counting update, §3](https://arxiv.org/abs/2208.07416). [Warszawski and Wiseman, dark counts and detector dynamics](https://arxiv.org/abs/quant-ph/0206125).

For $\nu>0$, let $p=\min(j,d)/\nu$, and put $p=0$ if $\nu=0$. If $j\ge d$, track the parity $P_t=(-1)^{N_t}$ of the recorded clicks. If $j<d$, take $P_t=1$. In the first case a genuine click leaves $U_t=P_t S_t$ unchanged and a false one flips it. In the second case a genuine click flips $U$ and a false one leaves it unchanged. In both cases, conditional on the observed count clock, each click changes $U$ with independent probability $p\le1/2$. Missed flips change $U$ at rate $h$, independently of the counter. The transformed diffusion $\widetilde Y_t=\int_0^t P_{v-}\,dY_v$ has drift $bU_t$ and unit Brownian noise independent of the clocks. The transform is invertible given the count record. This extends the [parity correction for genuine unmarked clicks](selector-driven-pointer-unmarked-counts.md) by retaining the uncertainty at each registered time.

## A threshold that holds with all timestamps

Define $q=p\nu=\min(j,d)$, $k=h+q$, and let $e_\infty$ be the best initial-label error with the full future record. Let $e_*(u)$ denote the [symmetric unit-rate noisy-telegraph error](selector-driven-pointer-efficiency-threshold.md#the-limiting-error), with $e_*(0)=1/2$. For $k>0$,
$$
 \boxed{\displaystyle
 \frac{\Phi(-1)e^{-2}}{2}\,\frac{k}{b^2+k}
 \ \le\ e_\infty\ \le\ e_*\!\left(\frac{b}{\sqrt{k}}\right).}
 \tag{1}
$$
The upper bound keeps the parity-corrected homodyne record and discards the clock after correction. The flips at the recorded times are an independent Bernoulli thinning of a Poisson process when the clock is no longer conditioned on. Hence $U$ marginally flips at rate $k$, giving the telegraph error.

For the lower bound, give a receiver the record and $U_T$ at a deterministic cutoff. This can simulate future records and hence bounds the all-history optimum from below. Conditional on the observed clock having $n$ clicks through $T$, the probabilities of zero and exactly one flip of $U$ are
$$
 A=e^{-hT}(1-p)^n,\qquad
 B=A\left(hT+\frac{np}{1-p}\right).
$$
For example, compare initial plus with exactly one flip through $T$ to initial minus with zero flips. The terminal $U_T$ is minus in both cases. Conditional on any one-flip time $v$, the two Gaussian record laws only differ by a drift of magnitude $2b$ up to $v$, and their overlap is $2\Phi(-b\sqrt v)$. By concavity of the minimum, the overlap for the mixture over the flip time is at least $2\Phi(-b\sqrt T)\min(A,B)$. Apply the same argument to the other terminal sign. Keeping only one of those two contributions and including equal priors already yields
$$
 e_\infty\ge \Phi(-b\sqrt T)\,\mathbb E[\min(A,B)].
$$
Since $A,B$ are probabilities, their minimum is at least $AB$. Averaging over the Poisson clock gives
$$
 \mathbb E[AB]=
 e^{-2hT-(2-p)qT}\big[hT+q(1-p)T\big]
 \ \ge\ \tfrac12 kT\,e^{-2kT}.
$$
Taking $T=(b^2+k)^{-1}$ gives (1).

Consequently, along any sequence with $k>0$, the error tends to zero exactly when $b^2/k$ diverges. With $k=0$, the corrected label is constant and any $b>0$ permits exact readout from the infinite record. At $b=0$ the clock is independent of the initial label and the error is $1/2$. In particular, an increasingly large background is harmless to this criterion if it is possible to ignore the clock and measure fast compared with the true flip rate. A large background still changes which parity correction is appropriate.

## Keeping the timestamps removes a logarithmic loss

Set $h=0$, $\nu>0$, and $0<p\le1/2$. Between successive recorded clicks, $U$ is constant. At the first count time $\tau$, give a receiver the true post-count label $U_\tau$ as extra information. The future data are generated from that label, so this bounds the best full-record error from below. The resulting experiment consists of homodyne observation before $\tau\sim{\rm Exp}(\nu)$ and a separate binary report of the initial sign with crossover probability $p$.

Let $F_{\nu,b}(u)$ be the error in this experiment when the binary report has crossover probability $u\in(0,1/2]$. With $D=\sqrt{b^2+2\nu}$, its exact value for $b>0$ is
$$
 F_{\nu,b}(u)
 =u\left[1-\frac bD
    \left(\frac{u}{1-u}\right)^{(D-b)/(2b)}\right].
 \tag{2}
$$
To obtain it, condition on a positive binary report. With $a=\log((1-u)/u)$, the likelihood-ratio test for the endpoint $\widetilde Y_\tau$ has threshold $-a/(2b)$. The dwell duration is known but drops out of the likelihood ratio because the Gaussian drifts have the same squared magnitude. Under initial plus the moment generating function is $\nu/(\nu-bz-z^2/2)$, so $\widetilde Y_\tau$ has density $(\nu/D)e^{(D+b)y}$ for $y<0$ and $(\nu/D)e^{-(D-b)y}$ for $y>0$. Under initial minus it is reflected. Integrating the two tails at the threshold gives (2). The exponential-time Brownian distribution is the standard asymmetric Laplace case. [Reed and Jorgensen, exponential stopping of Brownian motion](https://doi.org/10.1081/STA-120037438).

For an achievable upper bound, use homodyne observation only in the second dwell to decide $U_\tau$ by the sign of its increment. Its crossover error is $F_{\nu,b}(1/2)$, by memorylessness of the count process and because there is no flip in the open dwell. This error is symmetric and conditionally independent of the pre-count data given $U_\tau$. Combining its binary report with the first dwell gives a crossover probability $p+(1-2p)F_{\nu,b}(1/2)$ for the initial label. Therefore
$$
 F_{\nu,b}(p)\ \le\ e_\infty\ \le\
 F_{\nu,b}\big(p+(1-2p)F_{\nu,b}(1/2)\big).
 \tag{3}
$$
At $p=1/2$ the first click completely randomizes the corrected label and the two bounds agree for every signal strength.

Write $\varepsilon=\nu/b^2$. For fixed $p>0$ and $\varepsilon\to0$, expanding (2) in both bounds gives
$$
 \boxed{\displaystyle
 e_\infty
 =p\,\frac{\nu}{b^2}
   \left[1+\frac12\log\frac{1-p}{p}\right]
   +O_p\!\left((\nu/b^2)^2\right).}
 \tag{4}
$$
The expansion is uniform for $u$ in a closed subinterval of $(0,1/2]$, and the two-dwell report changes $u$ by only $O(\varepsilon)$. This proves the leading coefficient using an explicit decoder. The marginal telegraph error obtained by discarding the timestamps is asymptotic to $(q/2b^2)\log(b^2/q)$ at fixed $p$. The logarithm is the large-signal behavior of the symmetric telegraph comparison. Known candidate times constrain where a parity error can occur, leaving the linear law in (4). [Large-signal telegraph expansion](selector-driven-pointer-thermal-transition-limit.md#large-signal-in-the-limiting-experiment).

## A finite-interval check on the full optimum

In the same $h=0$ model, the complete record reduces to a sequence of independent dwell observations conditional on the sequence of dwell labels. The labels form a symmetric two-state chain with transition probability $p$ per count. The pre-count diffusion bridges carry no additional label information given the endpoints. Reversibility converts initial-label inference from $n$ dwells to filtering the last dwell label from the same number of dwells.

For posterior log odds $\ell$, the prediction at a recorded count is
$$
 g_p(\ell)=2\,\operatorname{artanh}[(1-2p)\tanh(\ell/2)],
$$
and each dwell adds $2b$ times its homodyne increment. For $0<p<1/2$, the prediction values lie in $[-a,a]$ with $a=\log((1-p)/p)$, and $g_p$ has Lipschitz constant $1-2p$. The finite-dwell filter starts with log odds zero. A filter with an additional arbitrary past can differ before the first dwell by at most $a$. It follows that the difference between the $n$-dwell error and the all-history error is at most $\tfrac14 a(1-2p)^{n-1}$, using the Lipschitz constant $1/4$ of the posterior decision loss as a function of $\ell$. At $p=1/2$ the prediction is zero after every click. This provides a controlled way to check the infinite-record calculation without time-discretizing the observations.

## Scope in a driven continuum model

In the strong-dephasing model with equal limiting bath rates in the two directions, independent dark timestamps may be superposed on the genuine record and the channel marks erased. This is a common stochastic postprocessing of the full marked record, so the [fixed-cutoff record and terminal-state comparison](selector-driven-pointer-unmarked-counts.md#extension-to-the-driven-strong-dephasing-limit) passes to the dark-count model. The limiting hidden rate $h$ can include the effective symmetric drive transitions as well as unregistered bath flips.

For fixed limiting parameters with $h+q>0$, the limiting classical record with and without the terminal label has the same long-time error. If $h>0$, log-odds differences contract between counts at the scalar Wonham rate $2h$ and the update at a count is nonexpansive. If $h=0$ and $q>0$, the first reported count puts both filters' log odds in $[-a,a]$, and each later count contracts their difference by $1-2p$. The chance of no count tends to zero. Terminal-label total variation then vanishes, which bounds the terminal label's extra decision value. The cutoff record and qubit at each fixed time generate all later measured outputs, so the resulting upper and lower bounds also give the strong-dephasing limit of the quantum all-history error. The joint high-signal estimate (4) is for the exact diagonal or limiting classical model and fixed $p$. [Cohen and Fausti, continuous-time filter contraction](https://arxiv.org/html/2305.02256).

This example adds a detector constraint to the selector question. An accurately stored timestamp can still leave it ambiguous whether the pointer flipped. At finite signal relative to the rate of these ambiguities, a positive error survives. Recording candidate times can nevertheless retain more initial-state information than a model that treats the same flips as fully unobserved. [Continuum selector question, PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11).

## Independent checks

Direct Gaussian-tail quadrature conditional on the exponential dwell agreed with (2) within $10^{-11}$ for three crossover probabilities and five signal strengths. Summing the zero-flip times one-flip overlap over Poisson counts independently reproduced the expectation used in (1). At $p=1/4$ and $\nu/b^2=0.1$, the two-dwell bounds were $0.033439$ and $0.035080$. A simulation of the exact dwell likelihood recursion over 600,000 independent histories gave $0.034529\pm0.000119$ with one sampling standard error. At $p=1/2$ and $\nu/b^2=0.03$, the exact error was $0.014357$ and the same simulation gave $0.014264\pm0.000084$. The recursion used 45 dwells, with the truncation error bounded above as in the preceding section.
