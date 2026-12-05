# The sharp information budget for a continuous selector record

A fixed amount of drift separation imposes an exact limit on what a continuous detector waveform can reveal about a hidden quantum label. With a common noise covariance, every bounded-budget adaptive waveform is a randomized postprocessing of one Gaussian observation. The conclusion applies to a detector with coherent memory, provided the reader receives only the reported waveform. For two equally likely labels and a squared drift-separation budget $S$, the optimal error is $\Phi(-\sqrt S/2)$, attained by a quantum nondemolition monitor.

## A Gaussian upper experiment

Consider a fixed family of waveform hypotheses. Use a common reference law $Q$ on the canonical report through the terminal time, and let $W$ be its whitened Brownian innovation. Suppose that under hypothesis $\theta\in\mathbb R^d$ the drift changes from the reference drift by $\sigma_t H_t\theta$, where $\sigma_t$ is the shared noise coefficient and $H_t$ is a predictable function of the observed past. This includes a finite set of otherwise unrelated drift hypotheses by using one column of $H$ for each drift change and a coordinate-vector $\theta$ for each hypothesis. For the common reference the likelihood is
$$
Z_\theta=\exp\left(\theta^\top M-\tfrac12\theta^\top G\theta\right),
\qquad
M=\int H_t^\top dW_t,\qquad G=\int H_t^\top H_t\,dt .
$$
These are the normalized Girsanov likelihoods. Assume a deterministic matrix budget $0\preceq G\preceq S$. This bound gives the needed exponential-martingale integrability for each fixed $\theta$. The report may end at a common record-dependent stopping time under the same bracket bound. When the covariance is itself adapted, the premise is a common reference law with that covariance and the stated likelihoods. For the standard quantum current this is the [reference-probability representation](https://arxiv.org/abs/math/0601741).

Conditional on the entire original waveform under $Q$, append a centered Gaussian vector $N$ of covariance $S-G$ using independent randomness. Define $X=M+N$. For every real test vector $u$,
$$
\mathbb E_Q e^{iu^\top X}
=e^{-u^\top S u/2}\,
 \mathbb E_Q e^{iu^\top M+u^\top G u/2}
=e^{-u^\top S u/2}.
$$
The last expectation is one by the complex stochastic exponential, whose modulus is bounded by $\exp(u^\top S u/2)$. Thus $X$ is centered Gaussian with covariance $S$. Tilt the extended law by
$$
Z_\theta^*=\exp(\theta^\top X-\tfrac12\theta^\top S\theta).
$$
Integrating out the appended Gaussian gives exactly $Z_\theta$ on the original waveform. Under the tilted law the new statistic has law $N(S\theta,S)$. The conditional law of the waveform given $X$ is the same for every hypothesis, because the tilting factor depends only on $X$. A single randomized map from the Gaussian observation thus reproduces the original report for every hypothesis. This is the [Blackwell comparison of experiments](https://doi.org/10.1214/aoms/1177729032). The construction also works for singular $S$, with the Gaussian supported on its range.

The Gaussian padding is a proof of a statistical upper bound. It does not add a detector channel, or simulate the conditional quantum output. Its guarantee is for every decision loss based on the reported path.

## Binary error and equality

For two hypotheses, let $d_t$ be the difference of their whitened drifts and use the midpoint drift as reference. The previous theorem applies with $H_t=d_t$, $\theta=\pm1/2$, and
$$
G=\int\|d_t\|^2dt\le S.
$$
The dominating pair is $N(-S/2,S)$ and $N(S/2,S)$. For equal priors the minimum error using only the waveform is therefore at least
$$
P_{\mathrm{err}}\ \ge\ \Phi(-\sqrt S/2).
$$
The whole receiver operating characteristic is bounded as well. If $\alpha$ is the false-positive probability, the miss probability satisfies $\beta\ge\Phi(\Phi^{-1}(1-\alpha)-\sqrt S)$. For a zero budget the two laws agree.

For $S>0$ the equal-prior bound is strict if $Q(G<S)>0$. Conditional on such a waveform the padded statistic has a Gaussian law with positive variance. The sign of the padded likelihood difference takes both values with positive conditional probability. Taking the absolute value after conditioning therefore gives strictly smaller total variation than in the completed experiment. If $G=S$ almost surely, the statistic $M$ is itself sufficient and the Gaussian bound is attained. Feedback may change the direction of the measured drift while preserving this equality. It cannot recover the information lost by leaving part of the hard budget unused.

## Consequence for quantum monitoring

For a bounded diffusive quantum instrument with independent normalized innovations, write $A_j=L_j+L_j^\dagger$ for the Hermitian signal operators. Under input hypothesis $i$, the $j$-th drift is $\operatorname{tr}(A_j\rho_{i,t})$, where the state includes the memory and is conditioned on the reported path under that hypothesis. Hamiltonian controls and couplings to memory may be noncommuting and may depend predictably on that path. The same drift estimate holds after whitening a common nonsingular covariance.

For any pair of such conditional states, the signal separation is bounded by the diameter
$$
D_t=\sup_{\|u\|=1}
 \Bigl[\lambda_{\max}\Bigl(\sum_j u_j A_j\Bigr)
       -\lambda_{\min}\Bigl(\sum_j u_j A_j\Bigr)\Bigr].
$$
Indeed the projection of the expectation-vector difference in any real unit direction is bounded by the spectral width in that direction. A pathwise bound $\int D_t^2dt\le S$ therefore gives the sharp binary Gaussian converse uniformly over the allowed memory and feedback.

For a saturating detector, monitor a qubit observable with $L=\ell Z$, where $Z$ is Pauli $Z$ and the two input labels are its eigenstates. The state within each sector is preserved and the waveform drifts are $\pm2\ell$. At time $T$, $S=16\ell^2T$, and the sign of the terminal waveform attains error $\Phi(-2\ell\sqrt T)$. Any extra reader copy generated from this waveform obeys the same bound. An independently accessible pointer, a reported jump, or different record covariances changes the experiment and lies outside the drift-only budget.

The distinction matters for [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). Its cross-quadratic covariation lets a joint reader distinguish covariance choices, with the same Brownian law on each local margin. A bounded drift separation in a common noise law gives finite discrimination even if every displayed path sample is passively available. Exact readability of a hidden selection requires the model to supply an accessible record whose laws separate the selected labels. Copying a waveform that is itself the stipulated selection is a different readout task.

## Mean stopping time at fixed error

The fixed-horizon result concerns a hard energy budget. If the instantaneous whitened gap is bounded by $K$ and a reader can stop at a record-dependent finite-mean time, the optimal mean times for symmetric error targets also have a simple form. For both error probabilities at most $0<e<1/2$, under either input
$$
\mathbb E_i[\tau]\ \ge\ \frac{2}{K^2}(1-2e)\log\frac{1-e}{e}.
$$
The stopped log likelihood has mean relative entropy equal to half the expected accumulated squared gap under the corresponding hypothesis. This follows by stopping its Brownian martingale part, which is square integrable when the mean time is finite. Data processing to the binary decision bounds that relative entropy below by $(1-2e)\log((1-e)/e)$. Constant opposite drifts of gap $K$ attain the two bounds by stopping the log likelihood when it hits either of $\pm\log((1-e)/e)$. The exit likelihood gives the error $e$, and its expected value under each input gives equality in the mean-time bound. This is the continuous Brownian instance of the [Wald–Wolfowitz sequential likelihood test](https://projecteuclid.org/journals/annals-of-mathematical-statistics/volume-19/issue-3/Optimum-Character-of-the-Sequential-Probability-Ratio-Test/10.1214/aoms/1177730197.full).

Standalone simulations tested two feedback-controlled binary waveforms, including one which used the entire hard budget in a record-dependent direction. With $S=4$, the finite-budget completion gave error about $0.1585$ in both cases, consistent with the analytic $0.15866$. The adaptive partial-budget waveform had error about $0.2141$. A two-dimensional test with record-dependent matrix coefficients also checked the covariance of the padded Gaussian and its tilted means.
