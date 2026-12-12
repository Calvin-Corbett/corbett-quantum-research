# Can a continuous detector reach an exact outcome with finite emitted signal?

12 December 2026 · [Conditional dephasing bound](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/18) · [Continuous first-click energy budget](continuous-click-reference-budget.md) · [Numerical checker](absorbing-feedback-selector-check.py)

An ideal homodyne detector with outcome-dependent feedback can reach an exact branch in finite time while emitting a finite average number of signal photons. It does so by making its response to the increasingly unlikely branch unbounded. A cap on the separation between the two possible signals prevents exact selection in finite time, even though it makes little difference to early readout. This distinguishes the average emitted signal from the physical gain needed to make a continuous absorbing trajectory.

## 1. Construct an exact finite-time endpoint

Use two nondemolition branches $j=0,1$ with calibrated prior weight $p_0\in(0,1)$ for branch 1. During a short time $dt$, couple each branch to a separate coherent state of a common outgoing meter mode, with the real amplitude $\alpha_j=u_j(p)\sqrt{dt}/2$. Here $p$ is the posterior inferred from the previous quadrature outcomes. Measure the amplitude quadrature in shot-noise units, so the increment $dY$ has variance $dt$ and drift $u_j(p)dt$ under branch $j$. Gaussian likelihoods give

$$
dp=p(1-p)g(p)\,dW,\qquad g(p)=u_1(p)-u_0(p),\qquad
dW=dY-[p u_1(p)+(1-p)u_0(p)]dt .
$$

For real coherent amplitudes the conditional state update can take the positive square roots of the two likelihoods. It preserves the relative phase of an ideally observed qubit. The coupling distinguishes branches by their conditional meter displacements. Homodyne instruments and measurement-based feedback are standard ingredients. The gain schedule below is an idealization. [Jacobs and Steck, continuous quantum measurement](https://arxiv.org/abs/quant-ph/0611067) · [Wiseman, continuous feedback](https://doi.org/10.1103/PhysRevA.49.2133).

Center the signals at their predicted mean and set

$$
u_1(p)=(1-p)g(p),\qquad u_0(p)=-p g(p),\qquad
g(p)^2=\frac{\kappa}{p(1-p)} . \tag{1}
$$

Then $Y$ itself is the innovation Brownian motion up to the stopping time and $dp=\sqrt{\kappa p(1-p)}\,dY$. The endpoints are absorbing. Let $H(p)=-p\log p-(1-p)\log(1-p)$. Its generator in the interior is $\kappa p(1-p)H''(p)/2=-\kappa/2$. Stop first at $\epsilon$ and $1-\epsilon$, apply the stopped martingale equation, and let $\epsilon\downarrow0$. The first endpoint time $\tau$ has finite mean

$$
\mathbb E\tau=\frac{2H(p_0)}{\kappa},\qquad \Pr(p_\tau=1)=p_0 . \tag{2}
$$

The exit times for the expanding intervals increase and have bounded mean. Continuity then gives finite-time endpoint absorption almost surely. Optional stopping of the bounded martingale $p_t$ gives the label probability in (2). The pure trajectory has only one branch at the endpoint. This construction can be specified without assuming the conditional stochastic equations beyond their range of regularity: first obtain the stopped diffusion on each compact interior interval, and take the limit just described. If $J=p_\tau$, the law conditional on $J=1$ has likelihood $p_t/p_0$ up to any interior stop, and the other law has likelihood $(1-p_t)/(1-p_0)$. Changing measure on each such stop gives precisely the two signal drifts in (1). The terminal laws are supported on disjoint paths. A detector initialized with any fixed interior reference prior therefore discriminates the two nondemolition inputs exactly in this ideal limit, and its conclusive effects give the Born weights for arbitrary mixtures or superpositions. The prior used in the controller is a calibration parameter and can be fixed before seeing a trial.

The endpoint time arises from the diffusion and depends on its whole trajectory. It is not stipulated as an independent Poisson clock. For example, at $p_0=1/2$ its mean is $2\log 2/\kappa$, and the quadratic variation before time $t$ is at most $\kappa t/4$. The Brownian reflection bound gives $\Pr(\tau\le t)\le 4\Phi[-1/\sqrt{\kappa t}]$, with $\Phi$ the standard normal CDF. This rules out a positive constant initial hazard in the ideal model.

## 2. Finite outgoing signal and divergent available contrast

At any interior posterior, the conditional mean squared signal in (1) is

$$
p u_1^2+(1-p)u_0^2=\kappa .
$$

The mean detected signal occupation before absorption is therefore $\mathbb E N=H(p_0)/2$, since in the stated coherent-mode convention occupation per interval is $u_j^2dt/4$. More generally any centered version of this feedback detector costs $[H(p_0)-\mathbb E H(p_T)]/2$ in mean signal occupation up to a stopped time $T$, by Itô's formula for the binary entropy. This is the binary causal mean-square-estimation identity in these units. At the endpoint the number is finite even under either branch conditioning: $\mathbb E_1\int_0^\tau u_1^2dt=-2\log p_0$, with the analogous $-2\log(1-p_0)$ under branch 0. For example, under branch 1, the stopped drift of $\log p$ is $u_1^2/2$ and the mean final log posterior is zero. Passing through interior stops gives that limit because the probability of stopping at $\epsilon$ under branch 1 is $O(\epsilon)$ and $\epsilon\log\epsilon\to0$. Finite conditional mean makes the actual squared signal integrable almost surely. At detector efficiency $\eta$ modeled as a beam splitter before an otherwise ideal receiver, the input signal occupation for the same observed drift is larger by $1/\eta$. This occupation is for the designated emitted signal modes. It omits control circuitry, coherent bias sources, local oscillator power, and any extra cost of approaching the ideal bandwidth. Subtracting a mean in receiver software cannot lower the physical power of a symmetric probe. [Guo, Shamai and Verdú, information and causal Gaussian estimation](https://arxiv.org/abs/cs/0412108) · [Weissman, Kim and Permuter, Gaussian observation with feedback](https://arxiv.org/abs/1109.0351).

The same entropy argument gives a sharp speed comparison. If the emitted squared signal conditional on the current record is at most $\kappa$ in the ideal observed units, then $p(1-p)g^2\le\kappa$ even without centering. The entropy drift has magnitude at most $\kappa/2$. Any exact absorption rule realized by that Gaussian channel with finite mean time therefore obeys $\mathbb E\tau\ge2H(p_0)/\kappa$. Equation (1) attains that lower bound while permitting an unbounded response on a rare alternative.

In contrast, the *separation of the two possible signals* has infinite integrated square on every absorbing history, up to null sets. The log odds $\ell=\log[p/(1-p)]$ satisfy

$$
d\ell=g(p)dW+\tfrac12(2p-1)g(p)^2dt . \tag{3}
$$

If $\int_0^\tau g^2dt$ were finite at a finite absorption time, the continuous martingale would have a finite limit there and the drift would be integrable, so the log odds could not reach infinity. For (1), when $p\to1$ the actual surviving branch signal $u_1\to0$ while the required response $u_0$ diverges. This also follows from the coherent meter overlap $\exp[-g^2 dt/8]$: the relative short-step dephasing rate for a common history is $g^2/8$, which is unbounded. This supplies a physical limiting construction for a continuous absorber outside the finite conditional dephasing premise of PR #18. A finite emitted-signal estimate alone cannot validate that premise. An objective reading of this mechanism would have to identify a physical record that controls this extreme response and explain when one record is realized.

## 3. Cap the available gain and test the wait

Set $g_G^2(p)=\min[G^2,\kappa/(p(1-p))]$. Then no exact endpoint can occur in finite time by (3). For $p_0=1/2$ let $\tau_\epsilon$ denote the first threshold at $\epsilon$ or $1-\epsilon$. Solving the backward equation with zero boundary values and mirror symmetry yields

$$
\mathbb E\tau_\epsilon=2\int_\epsilon^{1/2}
\frac{x-\epsilon}{x^2(1-x)^2 g_G(x)^2}\,dx
=\frac{2}{G^2}\log(1/\epsilon)+O(1),\qquad \epsilon\to0. \tag{4}
$$

Without the cap this mean tends to $2\log2/\kappa$. A cap can therefore be hard to detect at a loose threshold, even though it changes the existence of an exact event. The mean signal occupation up to the threshold is still $[\log2-H(\epsilon)]/(2\eta)$ for the centered meter, including with the cap. A finite gain can approach the same energy cost by taking longer. A threshold label in this test is inferred with posterior error $\epsilon$ and must be treated as such.

Murch et al. report a homodyne strength $S=3.2$ in a $1.8\,\mu\mathrm s$ integration and an efficiency estimate of $0.49$. Their $S$ is the square of the mean readout separation divided by its variance. In our observed units this sets a reference squared contrast $g_0^2=S/t=1.78\times10^6\,\mathrm{s}^{-1}$. To illustrate, set $\kappa=g_0^2/4$ so (1) starts at that contrast for equal priors, and compare with the assumed cap $G=2g_0$. The uncapped mean exact wait would be $3.119\,\mu\mathrm s$. For posterior errors of $10^{-2},10^{-3},10^{-4}$ the capped prediction for the mean wait is respectively $3.007,3.737,4.395\,\mu\mathrm s$. The reported experiment calibrated a conventional continuous monitor. It did not implement (1) or measure this gain limit. [Murch et al., Fig. 1 and readout calibration](https://arxiv.org/abs/1305.7270).

An experiment can calibrate both conditional currents at the same controller setting with separately prepared branch eigenstates. Vary the contrast cap while holding the initial information rate and measuring the threshold times. Keep the protected reference and estimate the conditional coherence on *all* runs, including runs that never cross the threshold within the observation window. A finite coherent collision sequence with the feedback registers and probe outputs retained can also be reversed before opening the record. The reversal would need to include every system that received a branch-dependent probe. It distinguishes coherent record formation from the proposed irreversible branch event, while independently injected dephasing and measured readout loss calibrate conventional fringe loss. The mathematical absorber shows that an unbounded response can do something a bounded gradual measurement cannot. It does not give evidence that a spontaneous gravitational selector produces that response or turns a particular outcome into an actual event.

Run `python absorbing-feedback-selector-check.py 1305.7270.pdf` with NumPy, SciPy and PyMuPDF. The checker compares independent boundary-value and integral calculations, verifies the entropy and conditional-energy identities on finite stops, tests the logarithmic gain-cap penalty, and reads the published calibration values.
