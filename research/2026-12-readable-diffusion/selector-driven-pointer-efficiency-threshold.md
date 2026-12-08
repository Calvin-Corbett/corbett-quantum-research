# The detector-efficiency threshold for reading a driven pointer

An output can satisfy continuous nondemolition and still carry too little information to recover the initial pointer. Consider a qubit with $H=\Omega X/2$, dephasing operator $L=\sqrt{\kappa}\,Z$, and homodyne detection of efficiency $\eta\in[0,1]$. The two equally likely initial states are the $Z$ eigenstates. The drive and monitoring are fixed, and the receiver has the observed output with no feedback or access to the lost field.

In the strong-dephasing limit $|\Omega|/\kappa\to0$, the minimum probability of a wrong initial label, optimized over the entire available homodyne history and all report rules, tends to zero precisely when
$$
 \frac{\eta\kappa^2}{\Omega^2}\longrightarrow\infty .
 \tag{1}
$$
When this ratio tends to a finite value, the record has a noisy telegraph limit on the Zeno timescale. Its positive limiting Bayes error can be computed explicitly. The proof below controls the joint law of the full record and terminal pointer, then bounds the information about the initial pointer that can escape into the future record.

The Hamiltonian-induced transition rate $\Omega^2/(4\kappa)$ is established Zeno physics. The strong-observation trajectory limit of Bauer, Bernard and Tilloy treats efficiency that remains nonvanishing. Here efficiency can tend to zero on the same scale as the squared ratio of drive to dephasing. The quantity compared is the output instrument in this joint limit. [Bauer, Bernard and Tilloy, Proposition and Remark 1](https://arxiv.org/abs/1410.7231). [Slichter et al., driven qubit in circuit QED](https://arxiv.org/abs/1512.04006).

## The output instrument on the Zeno timescale

Let $r=\Omega^2/(4\kappa)$, $s=rt$, $B_s=\sqrt r\,Y_{s/r}$ and
$$
 b=2\sqrt{\eta\kappa/r}=\frac{4\kappa\sqrt\eta}{|\Omega|},\qquad
 \lambda=\frac{2\kappa}{r}=\frac{8\kappa^2}{\Omega^2}.
$$
Assume $\Omega>0$ by choice of transverse phase. Under a reference Wiener measure for $B$, write the unnormalized quantum density as
$$
 \rho=\tfrac12(N I+M Z-C\,\sigma_y).
$$
Its trace $N$ is the observed path likelihood and $(N\pm M)/2$ are the joint likelihoods with the two terminal $Z$ outcomes. The inefficient homodyne equation retains the full Lindblad dephasing and scales the noise gain by $\sqrt\eta$. In the chosen variables it is
$$
 \begin{aligned}
 dN&=bM\,dB,\\
 dM&=-\sqrt{2\lambda}\,C\,ds+bN\,dB,\\
 dC&=(\sqrt{2\lambda}\,M-\lambda C)\,ds,
 \end{aligned}
 \qquad (N_0,M_0,C_0)=(1,\pm1,0).
 \tag{2}
$$
The absence of direct noise in $C$ follows from $\{Z,\sigma_y\}=0$. [Bouten and van Handel, imperfect observations, §7.2 and Eq. (18)](https://arxiv.org/abs/math-ph/0508006).

For comparison let $S_s=\pm1$ flip at rate one and let the observation satisfy $dB_s=bS_s\,ds+dW_s$ with an independent Brownian motion $W$. The unnormalized trace and signed weight for this classical model under the reference law satisfy
$$
 d\bar N=b\bar M\,dB,\qquad d\bar M=-2\bar M\,ds+b\bar N\,dB
 \tag{3}
$$
with the same initial point. In terminal-state coordinates these are the two-state Zakai equations. [Zakai, Eqs. (8)–(9) and §V](https://arxiv.org/abs/0904.2888).

Set $R=\sqrt{2\lambda}\,C$. Eliminating its exponentially damped equation gives the exact integral identity
$$
 M_s=M_0-2\int_0^s M_v\,dv+b\int_0^s N_v\,dB_v+\frac{R_s}{\lambda},
 \qquad R_s=2\lambda\int_0^s e^{-\lambda(s-v)}M_v\,dv .
 \tag{4}
$$
For $0\le s\le s_0$ and bounded $b$, positivity gives $|M|\le N$. Itō isometry and Grönwall give $\mathbb E N_s^2\le e^{b^2s}$. Doob's inequality then bounds $\mathbb E\sup_{v\le s_0}|R_v|^2$ by $16e^{b^2s_0}$. Subtract the integrated equations (3) from (2), using (4) for $M$. With $\Delta N=N-\bar N$, $\Delta M=M-\bar M$ and $F(s)=\mathbb E\sup_{v\le s}(|\Delta N_v|^2+|\Delta M_v|^2)$, the same maximal inequality and Cauchy–Schwarz give
$$
 F(s)\le A\int_0^s F(v)\,dv+\frac{A}{\lambda^2}
$$
for a constant $A$ depending only on $s_0$ and a bound on $b$. Thus $\sqrt{F(s)}=O(\lambda^{-1})$ on that interval.

For each initial label, the full-record laws with the terminal $Z$ outcome have total variation
$$
 \frac12\mathbb E\max\{|\Delta N_s|,|\Delta M_s|\}=O(\lambda^{-1}).
 \tag{5}
$$
This uses the reference measure on the entire interval, so it bounds any measurable report from the continuous record. If the terminal qubit is retained, view the classical terminal label as a diagonal qubit. The corresponding trace distance is at most (5) plus $\mathbb E|C_s|/2\le(1-e^{-\lambda s})/\sqrt{2\lambda}$, by (4) and $\mathbb E N_s=1$. If $b\to b_0<\infty$, the comparison law can also be taken at $b_0$. Conditional on a telegraph path, the Gaussian drift changes by an $L^2$ norm of $|b-b_0|\sqrt{s}$, so its total variation tends to zero on each fixed interval.

The two convergence orders are attained at $s=1$. The mean of $M$ from the plus state solves $m''+\lambda m'+2\lambda m=0$, with $(m,m')=(1,0)$ initially. Its slow root is $-2-4/\lambda+O(\lambda^{-2})$ and its slow-mode weight is $1+2/\lambda+O(\lambda^{-2})$. The terminal $Z$ probability difference from the telegraph model therefore has magnitude $e^{-2}/\lambda+O(\lambda^{-2})$. Equation (4) gives $\mathbb E C_1\sim \sqrt{2/\lambda}\,e^{-2}$, which yields a lower bound of order $\lambda^{-1/2}$ when the qubit is retained.

## Bounding the benefit of an arbitrarily long record

Let $e_{\lambda,b}$ be the infimum of the quantum-model report error over all observation durations, using the record alone. For any fixed cutoff $s>0$, give a receiver the full past homodyne record and the qubit at $s$. The fixed Markov instrument generates any future segment from that state with fresh field increments. By data processing, this receiver can attain at least the discrimination performance of any longer record. It can also truncate the past record to reproduce a shorter experiment. Therefore the optimum record-plus-qubit error at $s$ is a lower bound on $e_{\lambda,b}$, while the record-only error at $s$ is an upper bound. By (5) and the coherence estimate, these two bounds converge at fixed $s$ to the classical errors $e_{\rm end}^b(s)$ and $e_{\rm obs}^b(s)$ in the telegraph model with and without the terminal label, respectively.

The stationary symmetric telegraph and its independent observation noise are reversible under reversing the time direction of the observation increments. Estimating $S_0$ from the record through $s$ is thus equivalent to estimating $S_s$ from the time-reversed record. The extra terminal label in the first problem supplies the initial state of the reversed filter. A reversed filter with that pure initial state and one with the stationary prior share the same data. The two-state specialization of the Wonham filter contraction bounds their posterior total variation by $e^{-2s}$. In detail, the Hilbert distance of binary posteriors is the absolute difference $D$ of their log odds. Posterior total variation is at most $\tanh(D/4)$, and the contraction gives $\tanh(D_s/4)\le e^{-2s}$, also for a pure starting prior. The optimal conditional error $\min(p,1-p)$ is 1-Lipschitz in the posterior probability $p$. Hence
$$
 0\le e_{\rm obs}^b(s)-e_{\rm end}^b(s)\le e^{-2s}.
 \tag{6}
$$
[Guo, Shamai and Verdú, telegraph time reversal, Eqs. (115)–(117)](https://arxiv.org/abs/cs/0412108). [Cohen and Fausti, pathwise contraction, Theorem 2.2](https://arxiv.org/html/2305.02256).

The classical record-only errors decrease with observation time. By (6), both classical bounds have the same limit $e_*(b)$. Taking the quantum limit at each fixed cutoff and then sending the cutoff to infinity gives
$$
 \lim_{\lambda\to\infty,\ b\to b_0} e_{\lambda,b}=e_*(b_0),\qquad 0\le b_0<\infty .
 \tag{7}
$$

## The limiting error

For the telegraph signal with an equiprobable stationary prior, the normalized conditional mean $m$ satisfies the Wonham equation $dm=-2m\,ds+b(1-m^2)\,dI$ in terms of the innovation Brownian motion $I$. The limiting estimator is the conditional mean at a fixed time given its entire past. It is obtained by extending the stationary chain and observations to a two-sided process and taking the martingale limit of the backwards-growing observation window. Its law is stationary and symmetric in $m$. For $b>0$, its density on $(-1,1)$ is proportional to
$$
 \frac{\exp[-\,2/(b^2(1-m^2))]}{(1-m^2)^2}.
 \tag{8}
$$
In the stationary forward equation the probability current is constant. Symmetry forces this current to be zero, and integration gives (8). The endpoints have no stationary mass because both posterior weights are positive after any positive observation time. This is the same telegraph filtering law used to compute mean-square error in the cited work. [Guo, Shamai and Verdú, Eq. (115) and Appendix V](https://arxiv.org/abs/cs/0412108).

The binary decision error is $(1-\mathbb E|m|)/2$. Set $q=b^{-2}$ and let $K_\nu$ be the modified Bessel function of the second kind. In the unnormalized integral of $|m|$ against (8), the substitution $u=(1-m^2)^{-1}$ gives $e^{-2q}/(2q)$. In the normalization, $m=\tanh(v/2)$ gives $e^{-q}(K_0(q)+K_1(q))/2$. Thus
$$
 \boxed{\displaystyle e_*(b)=\frac12\left(1-\frac{e^{-q}}{q[K_0(q)+K_1(q)]}\right),
 \qquad q=b^{-2}.}
 \tag{9}
$$
At $b=0$, the record is independent of the pointer and $e_*(0)=1/2$. The density has weight strictly inside $(-1,1)$ for every finite $b>0$, so the limiting error stays positive for every finite $b$. [NIST DLMF, Eq. 10.32.9](https://dlmf.nist.gov/10.32.E9).

## When the signal is strong enough

Freeze the drive while retaining the same detector and physical time $T$. The frozen record has sign-test error $\Phi(-2\sqrt{\eta\kappa T})=\Phi(-b\sqrt{s})$, with the last expression using the driven rescaling and $\Phi$ the standard normal distribution function. At nonzero drive, the inefficient record is obtained from the unit-efficiency record by attenuating its current and adding independent vacuum noise. This is the same postprocessing for the actual and frozen laws, so the [full-record bound for a driven pointer](selector-driven-pointer-readout-window.md) applies by total-variation contraction. Its small parameter obeys $\Omega^2J(T)\le 2s$. Thus $s\to0$ and $b^2s\to\infty$ yield both vanishing read error and a stable terminal pointer. In physical time these conditions are $(\eta\kappa)^{-1}\ll T\ll\kappa/\Omega^2$. If $b\to\infty$, choosing $s=1/b$ meets both conditions. If $b$ does not tend to infinity, a subsequence with finite limiting $b$ has the positive all-history limit (9). This proves (1). A finite slow time bounded away from zero also retains a nonzero terminal flip probability in the strong-dephasing limit.

Detector efficiency therefore enters the continuum selector question through the accessible information per pointer lifetime. The environment can strongly stabilize the device and the emitted record can be passively copied, while the accessible record alone still has a positive error for the initial label. This conclusion concerns a fixed driven homodyne model with no feedback or recovery of the lost output. [Continuum selector question, PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11).

## Independent checks

Direct quadrature of (8) and scaled Bessel evaluation of (9) agreed within $2\times10^{-11}$ for $b=0.25,0.5,1,2,4,8$. The errors at $b=1,2,4$ were $0.320184,0.205476,0.099960$. At $s=b=1$, coupling the two unnormalized models with the same reference Brownian increments in a split-step simulation gave $\lambda$ times the joint terminal-pointer total variation of about $0.39,0.40,0.40$ at $\lambda=32,128,512$ on the finer grid. The numerical discretization affects those coefficients. Independent matrix exponentiation of the mean population equation gave $\lambda(\mathbb E M_1-e^{-2})=-0.2891,-0.2750,-0.2717$, consistent with the limiting value $-2e^{-2}$.

A separate simulation generated noisy telegraph observations under the physical law. At slow time $6$, the mean conditional errors from the forward filter were $0.319998\pm0.000315$ and $0.205428\pm0.000382$ for $b=1,2$, respectively, with the displayed uncertainties giving one sampling standard error. Reversibility makes these forward errors checks on initial-label recovery.
