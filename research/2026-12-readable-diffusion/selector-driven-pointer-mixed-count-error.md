# The strong-signal error with both missed flips and false clicks

The [false-click calculation](selector-driven-pointer-false-counts.md) gives a linear strong-signal error when every genuine flip is registered. A missed flip can happen at any time, while a falsely interpreted click confines the ambiguity to an observed timestamp. This note separates the two leading costs when both effects occur in the same continuous record.

Use the symmetric binary pointer of that calculation after parity correction. The corrected pointer $U_t=\pm1$ has independent unregistered flips at rate $h$. A Poisson clock of rate $\nu$ is fully observed, and each of its clicks flips $U$ with independent probability $p\in(0,1/2]$. If genuine registered flips and false clicks have rates $j,d$, then $\nu=j+d$ and $p=\min(j,d)/\nu$. The independent homodyne noise gives drift $bU_t$ and unit variance rate. The initial labels have equal prior probability. The observation is exact for the diagonal qubit realization and is also the classical model obtained in the strong-dephasing comparison described in the preceding note. The estimates below concern the strong-signal limit of this model.

Rescale time by $b^2$ and the diffusion coordinate by $b$, so the drift magnitude is one. Put
$$
 \epsilon=\nu/b^2,\qquad x=h/b^2,\qquad
 C(p)=p\left[1+\frac12\log\frac{1-p}{p}\right].
$$
For fixed $p$ and $\epsilon\to0,\ x\to0$, the best error over the full future record is
$$
 \boxed{\displaystyle
 e_\infty=\epsilon C(p)+\frac{x}{2}\log(1/x)
              +o\bigl(\epsilon+x\log(1/x)\bigr).}
 \tag{1}
$$
Use $x\log(1/x)=0$ at $x=0$. In particular, if $h/\nu$ is asymptotic to $c/\log(b^2/\nu)$, for finite $c>0$, then $e_\infty/(\nu/b^2)\to C(p)+c/2$. The proof uses the known Gaussian likelihood test and Brownian exponential-functional law to construct matching decision bounds for the mixed detector. [Ng and Tsang, Gaussian likelihoods for continuous qubit readout](https://arxiv.org/abs/1405.7262). [Bugu, exponential-functional likelihood in one-way qubit decay](https://arxiv.org/html/2612.03896v1).

## Achievable error

Use rescaled time $s$, and write $Y_s$ for the rescaled homodyne record. For a frozen initial label the log likelihood ratio is $2Y_s$. Let $\sigma_A$ be the first exit of this ratio from $(-A,A)$ in the frozen experiment. Brownian first exit gives
$$
 \Pr({\rm wrong\ exit})=\frac{1}{1+e^A},\qquad
 \mathbb E\sigma_A=\frac A2\tanh(A/2).
 \tag{2}
$$
The first equality follows from the exponential martingale for the drifted log likelihood. The second follows by optional stopping for its compensated linear part. These are the two-boundary likelihood test specialized to a constant Brownian drift. [Wald, sequential likelihood testing](https://doi.org/10.1214/aoms/1177731118).

Let $L=\log(1/\epsilon)$, and first suppose $x L/\epsilon$ is bounded. For $x>0$ choose $A=\log(1/x)$. Run the threshold test until it exits or a registered click occurs. On exit decide by the boundary sign. If the click arrives first, estimate the post-click label from the sign of the next homodyne dwell, capped at rescaled duration $\sqrt L$ or the next click, whichever occurs first. In the experiment without unregistered flips, its symmetric crossover error is at most
$$
 v_2\le\Phi(-L^{1/4})+\epsilon/2=o(1).
$$
Here $\Phi$ is the standard normal CDF and $\int_0^\infty \Phi(-\sqrt{s})\,ds=1/2$. That post-click decision gives a binary report on the initial label with crossover $u=p+(1-2p)v_2$. Combine it with the first-dwell endpoint by its exact likelihood. Restricting this decision to the event that the count precedes threshold exit can only reduce its unconditional error contribution. The resulting upper bound for the count branch is $F_{\epsilon,1}(u)$ from the [exponential-dwell calculation](selector-driven-pointer-false-counts.md#keeping-the-timestamps-removes-a-logarithmic-loss), which is $\epsilon C(p)+o(\epsilon)$.

Couple the actual and no-unregistered-flip experiments using the same observed clock, click marks and homodyne noise. Before the first unregistered flip the records agree. The reference decision duration has mean at most $(1+\epsilon\sqrt L)\mathbb E\sigma_A$, since the probability of a registered count by $\sigma_A$ is at most $\epsilon\mathbb E\sigma_A$. Thus the probability of disagreement before the reference decision is at most $x(1+\epsilon\sqrt L)\mathbb E\sigma_A$. Equations (2) and $x=O(\epsilon/L)$ give the upper bound in (1), including the frozen wrong-exit contribution $O(x)=o(\epsilon)$. At $x=0$ one can use the two-dwell decision directly.

## Matching lower bound when the two terms can compete

Use a receiver with extra information: at the first observed click $\tau$ or at deterministic time $T=4L$, whichever comes first, it is given the true current corrected label. The time, record prefix and label can generate any future observations using fresh increments. Hence this receiver bounds $e_\infty$ below. The error contributions from $\tau\le T$ and $\tau>T$ add because the receiver knows which event occurred.

For $\tau\le T$, conditional on $\tau=s$, the comparison to the no-unregistered-flip first-dwell experiment with the true post-click label changes risk by at most $xs$. Integrating gives a total change at most $\epsilon x T^2/2=o(\epsilon)$. The part of $F_{\epsilon,1}(p)$ from $\tau>T$ is at most $\epsilon\int_T^\infty \Phi(-\sqrt{s})\,ds=o(\epsilon)$, since the receiver could ignore its binary report. The $\tau\le T$ branch therefore contributes at least $\epsilon C(p)+o(\epsilon)$.

For $\tau>T$, keep only two classes of hidden histories per terminal label. Under one initial hypothesis the pointer stays in that label until $T$. Under the other it switches to that label exactly once before $T$. Both classes have the common factor $e^{-xT}$ from Poisson survival. Relative to the homodyne law of the held label, the one-unregistered-flip subdensity divided by the no-flip subdensity has the law of
$$
 L_T=x\int_0^T e^{2W_s-2s}\,ds
$$
under standard Wiener $W$. Each possible flip time changes the drift on the interval before it. By sign symmetry the two terminal-label overlaps give the same error contribution, and the factors of two cancel against the equal-prior factor. Including the probability of no recorded click, the $\tau>T$ contribution is bounded below by $e^{-(x+\epsilon)T}\mathbb E\min(1,L_T)$.

Dufresne's identity gives $L_\infty$ in law as $(x/2)/E$, where $E$ has unit exponential law. The omitted tail satisfies
$$
 0\le \mathbb E\min(1,L_\infty)-\mathbb E\min(1,L_T)
 \le \mathbb E\sqrt{L_\infty-L_T}
 = \sqrt{\pi x/2}\,e^{-T/2}.
$$
For the equality use the Brownian Markov property at $T$ and the half moment of the reciprocal exponential variable. With $T=4L$ this error is $o(\epsilon)$. For $v=x/2$, the infinite overlap is
$$
 \mathbb E\min(1,v/E)=1-e^{-v}+v\int_v^\infty \frac{e^{-s}}s\,ds
                   =\frac{x}{2}\log(1/x)+O(x).
$$
Since $x=O(\epsilon/L)$, the survival factor tends to one and the overlap itself is $O(\epsilon)$. The two branches yield the lower bound in (1). [Dufresne, Brownian perpetuity distribution](https://doi.org/10.1080/03461238.1990.10413872). [Matsumoto and Yor, exponential-functional identity, Eq. (1.5)](https://arxiv.org/abs/math/0511519).

## When missed flips dominate

If $xL/\epsilon\to\infty$ while $x\to0$, then $x\log(1/x)\gg\epsilon$. Indeed for $x\le\epsilon$ its logarithm is at least $L$, and for $x>\epsilon$ the ratio to $\epsilon$ is at least $\log(1/x)$. Giving the receiver the actual click types permits exact correction of registered flips. The corrected problem is the symmetric homodyne telegraph of unregistered rate $x$. Its known strong-signal error is asymptotic to $\tfrac x2\log(1/x)$, giving the lower bound. For the upper bound choose $A=\log(1/x)$ and use the same first-dwell threshold test, but decide by the sign so far if the first click interrupts it. The frozen count-branch error is at most $\epsilon\int_0^\infty\Phi(-\sqrt{s})\,ds=\epsilon/2$. The probability of an unregistered flip before the reference stop is at most $x\mathbb E\sigma_A$. Along with (2) this matches the leading term. These two regimes cover arbitrary sequences with $x,\epsilon\to0$ by taking subsequences on which $xL/\epsilon$ stays bounded or diverges. [Symmetric telegraph error](selector-driven-pointer-efficiency-threshold.md#the-limiting-error). [Its strong-signal expansion](selector-driven-pointer-thermal-transition-limit.md#large-signal-in-the-limiting-experiment).

A recorded candidate time contributes the error of a binary report that can be checked against the neighboring homodyne dwells. A missed flip contributes the overlap of a whole continuum of plausible times. Equation (1) quantifies both in a single record. The result assumes symmetric rates and instantaneous count timing, and uses the strong-dephasing comparison at fixed cutoff when interpreting a driven qubit. It gives the large-signal asymptotic of the limiting classical model without a uniform error claim for taking the strong-dephasing and large-signal limits simultaneously. [Continuum selector question, PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11).

## Independent checks

Solving the Brownian exit boundary-value equations independently reproduced (2) at $A=2,6,12$. Direct exponential quadrature reproduced the one-flip overlap for $x=10^{-2},10^{-5},10^{-8}$.

For a separate check with both mechanisms present, reverse the stationary symmetric pointer and its Poisson clock. The initial-label inference error then equals the stationary filtering risk of the current label. Between registered clicks the normalized filter log odds $\ell$ has drift $2\tanh(\ell/2)-2x\sinh\ell$ and diffusion coefficient $2$ in the innovation Brownian motion. At each registered click it updates by $\ell\mapsto 2\operatorname{artanh}[(1-2p)\tanh(\ell/2)]$. A finite-volume calculation of this stationary jump-diffusion gave the following scaled errors for $p=1/4$ and $x=\epsilon/\log(1/\epsilon)$. The last column is the finite-parameter bracket from the decision bounds, using $T=4L$. The two finest symmetric grids used log-odds spacings about $0.0125$ and $0.00625$ and changed the scaled error by less than $3\times10^{-6}$ at the shown points.

| $\epsilon$ | Numerical $e_\infty/\epsilon$ | Leading formula (1) divided by $\epsilon$ | Finite-parameter bracket |
| --- | ---: | ---: | ---: |
| $10^{-4}$ | 1.067876 | 1.007861 | [1.058235, 1.133807] |
| $10^{-6}$ | 1.022738 | 0.982357 | [1.022595, 1.066306] |
| $10^{-8}$ | 0.996699 | 0.966408 | [0.996696, 1.028983] |

The bracket is analytic. The stationary solver supplies a numerical cross-check rather than a certified bound.
