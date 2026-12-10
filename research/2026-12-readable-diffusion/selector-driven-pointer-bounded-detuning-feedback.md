# Bounded detuning feedback and the continuum readout limit

Consider the driven pointer of [the detector-efficiency calculation](selector-driven-pointer-efficiency-threshold.md). It is a qubit with dephasing operator $L=\sqrt{\kappa}\,Z$, an equally likely initial $Z$ label, and homodyne efficiency $\eta$. Keep the transverse drive fixed and allow longitudinal feedback,
$$
 H_t=\tfrac12(\Omega X+u_t Z),\qquad |u_t|\le 2\kappa A .
$$
The controller may use the full observed history to choose the detuning $u_t$, with no bound on switching speed. Admissible controls enter the Hamiltonian through $u_t\,dt$ and are predictable in the observed record. The receiver has the same record and may use any report rule. This specifies a model with a fixed transverse drive, a fixed homodyne channel, and bounded longitudinal control.

Take $|\Omega|/\kappa\to0$ with $b=4\kappa\sqrt{\eta}/|\Omega|\to b_0<\infty$ and fixed $A<\infty$. The optimal initial-label error over all such controls and observation durations tends to
$$
 \boxed{\displaystyle e_*\bigl(b_0\sqrt{1+A^2}\bigr),}
 \tag{1}
$$
where $e_*$ is the all-history error of the symmetric rate-one noisy telegraph model computed in the [efficiency note, Eq. (9)](selector-driven-pointer-efficiency-threshold.md#the-limiting-error). A constant detuning at either amplitude limit attains (1). Bounded feedback lowers the limiting error through the same factor in the pointer lifetime as static detuning. The error stays positive at every finite $b_0$, even with arbitrarily long observation. At $b_0=1$, $A=2$ lowers the limit from $0.320184$ to $0.186487$.

## Eliminating the fast coherence

Use time $s=rt$ with $r=\Omega^2/(4\kappa)$, $\lambda=2\kappa/r$, and $B_s=\sqrt r\,Y_{s/r}$. Choose the transverse phase so $\Omega>0$. Under the reference Wiener law, write $N=\operatorname{tr}\rho$, $M=\operatorname{tr}(Z\rho)$ and $R=\sqrt{2\lambda}\operatorname{tr}[(-\sigma_y-iX)\rho]$ for the unnormalized state. Set $a_s=u_{s/r}/(2\kappa)$. The reference filter is
$$
 \begin{aligned}
 dN&=bM\,dB,\\
 dM&=-\operatorname{Re}R\,ds+bN\,dB,\\
 dR&=\lambda[2M-(1+i a_s)R]\,ds ,
 \end{aligned}
 \qquad (N_0,M_0,R_0)=(1,\pm1,0).
 \tag{2}
$$
The controlled Hamiltonian enters the usual homodyne filter with the same coefficient on each record history. The off-diagonal components have no direct homodyne noise because both transverse Pauli matrices anticommute with $Z$. [Bouten and van Handel, controlled linear filtering, Corollary 3.7 and the closed-loop example following it](https://arxiv.org/abs/math-ph/0511021). [Bouten and van Handel, imperfect homodyne observation, §7.2](https://arxiv.org/abs/math-ph/0508006).

Let $h_0=0$ and $h'=\lambda[1-(1+i a_s)h]$. The propagator is $\exp[-\lambda(s-v)-i\lambda\int_v^s a_w\,dw]$. Its modulus gives $|h|\le1$. Write $x=\operatorname{Re}h$. At any fixed slow-time horizon $s_0$ and bounded $b$, integrating (2) and comparing to this equation gives
$$
 \sup_{s\le s_0}\|R_s-2h_s M_s\|_2=O(\lambda^{-1/2}).
 \tag{3}
$$
Indeed $|M|\le N$ by positivity, $\mathbb E N_s^2\le e^{b^2s}$, and the propagator bounds $|R_s|\le 2\sup_{v\le s}N_v$. Doob's inequality bounds this supremum in $L^2$. Equation (2) then bounds $\|M_s-M_v\|_2$ by a constant times $(s-v)+\sqrt{s-v}$. Integrate that bound against $2\lambda e^{-\lambda(s-v)}$ to obtain (3). The constants are uniform over predictable controls, including those whose switching rate depends on $\lambda$.

## A lower bound on the integrated rate

The fast response $x$ can be negative on individual time intervals, so it cannot directly serve as a flip rate. Its integral has a uniform lower bound. Write $h=x+iy$ and $c=(1+A^2)^{-1}$. For an interval $[l,s]$ of length $d$,
$$
 \begin{aligned}
 d-\frac{x_s-x_l}{\lambda}
    &=\int_l^s(x-a y)\,dv
      \le \sqrt{(1+A^2)d \int_l^s |h|^2\,dv},\\
 \int_l^s x\,dv
    &=\int_l^s |h|^2\,dv+\frac{|h_s|^2-|h_l|^2}{2\lambda}.
 \end{aligned}
$$
The first line is Cauchy–Schwarz, and the second follows by differentiating $|h|^2$. Using $|h|\le1$ gives
$$
 \int_l^s x\,dv\ \ge\ c d-\frac{4c+1/2}{\lambda}.
 \tag{4}
$$
This holds for each record trajectory. Constant $a=\pm A$ has limiting response $h=(1\pm i A)^{-1}$, with real part $c$, so the coefficient in (4) is sharp.

To compare entire record laws, define $J_s=\int_0^s(x_v-c)\,dv$ and $K_s=\max_{0\le v\le s}J_v$. The gap $K_s-J_s$ is nonnegative and bounded by $(4c+1/2)/\lambda$ by (4). The running maximum is nondecreasing and Lipschitz with slope at most $1-c$, since $x\le1$. Thus $\nu_s=c+K'_s$ can be chosen predictable, with values in $[c,1]$. Take the derivative by left differences wherever it exists and use any value in that interval on the remaining null set in time. The time integral of $x-\nu$ is $J-K$.

Under the same Wiener reference law, compare to a two-state signal with flip intensity $\nu$ and Gaussian observation drift $b$ times its label. The trace and signed weight satisfy the controlled Zakai equations
$$
 d\bar N=b\bar M\,dB,\qquad
 d\bar M=-2\nu\bar M\,ds+b\bar N\,dB
 \tag{5}
$$
with the same initial label. Its $(\bar N\pm\bar M)/2$ are joint likelihoods for the observation and the terminal label. [Confortola and Fuhrman, controlled hidden chains and their unnormalized filter, §§3.1–3.3](https://arxiv.org/html/2602.16392).

For the comparison let $E_s=\int_0^s(x_v-\nu_v)\,dv$. Integration by parts gives $\int_0^s(x_v-\nu_v)M_v\,dv=E_sM_s-\int_0^s E_v\,dM_v$. The $L^2$ norm of the supremum of this expression up to $s_0$ is $O(\lambda^{-1})$ by (2), the uniform bound on $E$, and Doob's inequality. By (3), the time integral of $\operatorname{Re}R-2xM$ has $L^2$ supremum norm $O(\lambda^{-1/2})$. After these two corrections, subtract (5) from (2). The bounded drift and diffusion coefficients give
$$
 \mathbb E\sup_{v\le s}
 \bigl(|N_v-\bar N_v|^2+|M_v-\bar M_v|^2\bigr)
 \le C\lambda^{-1}+C\int_0^s\mathbb E\sup_{w\le v}
 \bigl(|N_w-\bar N_w|^2+|M_w-\bar M_w|^2\bigr)\,dv .
$$
Grönwall bounds the left side by $O(\lambda^{-1})$ on $[0,s_0]$. This gives total variation $O(\lambda^{-1/2})$ for the whole record with the terminal $Z$ outcome, uniformly in the original control. If the terminal qubit is retained, the reference mean modulus of its off-diagonal element is $\mathbb E|R_s|/(2\sqrt{2\lambda})\le 1/\sqrt{2\lambda}$ from (2) and $\mathbb E N_s=1$. Embedding the classical terminal label as a diagonal qubit therefore gives the same convergence order in trace distance. For constant $a=\pm A$, the time integral of $x-c$ is uniformly $O(\lambda^{-1})$ from the explicit $h$, so the same proof compares directly to constant intensity $c$.

## The information bound for an adaptive flip rate

A receiver given the record and terminal label of a constant-rate $c$ signal can simulate the joint output of any two-state signal with intensity $\nu(B_{\le s})\in[c,1]$. Let $(B^0,S^0)$ be the constant-rate experiment. Generate a sign $G$ starting at $+1$ and define $B'=\int G_{v-}\,dB^0_v$. Flip $G$ at intensity $\nu(B'_{\le s})-c$, by thinning an independent marked Poisson process of rate $1-c$. The construction is causal: between candidate times, $G$ is constant and $B'$ is obtained from the corresponding increments of $B^0$. The terminal label is $S'_s=G_s S^0_s$. Both the new record and terminal label are generated by a single randomized postprocessing that is independent of the initial label.

In the underlying process $S'=GS^0$ flips at the sum of the two intensities, $\nu(B'_{\le s})$. The clocks have no simultaneous jumps. The observation has drift $bS'$ and Brownian noise $\int G_{v-}\,dW_v^0$ in the joint filtration. A continuous Girsanov change to the Wiener reference law preserves the jump compensator. Multiplying the state indicators by the observation likelihood and conditioning on $B'$ gives (5): the compensated jump martingale is orthogonal to the observation Brownian motion, so its term projects to zero. This identifies the joint law of the simulated record and terminal label. Any independent random seed of a controller can be included as a known input in the same construction.

## The lower bound over all observation times

Fix a slow-time cutoff $s>0$. Giving the receiver the past record plus the qubit at that cutoff bounds the performance of every longer experiment, since fresh fields and the controller's history determine future observations through a channel from these data. It also bounds every shorter experiment by truncation. Uniform convergence to (5) and the classical postprocessing argument show that the error of every longitudinal controller is at least the constant-rate $c$ error with the terminal label at $s$, up to a term tending to zero at fixed $s$. The constant extreme detuning gives the upper bound from the constant-rate record alone at the same cutoff.

Rescale a constant-rate signal by time $cs$ and observation amplitude $\sqrt c$, obtaining a rate-one signal with noise-normalized drift $b/\sqrt c$. As $s\to\infty$, the lower and upper classical bounds agree: the value of knowing the terminal label is at most $e^{-2cs}$ by time reversal and Wonham contraction, as in the [efficiency note, Eq. (6)](selector-driven-pointer-efficiency-threshold.md#bounding-the-benefit-of-an-arbitrarily-long-record). On a fixed cutoff the classical laws are continuous in $b$, since the conditional Gaussian drift for a given hidden path changes continuously in $L^2$. This proves (1) by taking $\lambda\to\infty$ first and then sending $s\to\infty$. The uniformity at each fixed cutoff is what allows the original observation duration and controller to depend arbitrarily on $\lambda$.

For fixed $A$, the original vanishing-error criterion $\eta\kappa^2/\Omega^2\to\infty$ is unchanged. Divergence is sufficient by the zero-control integration window, and a subsequence with bounded $b$ obeys the positive limit in (1). In this model the continuum selector therefore requires accessible signal that grows relative to the residual pointer flip rate, even when bounded detuning can respond to the emitted record. [Continuum selector question, PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11).

## Independent checks

An exact piecewise-constant solution for $h$ checked (4) on sampled intervals under fixed, periodically reversed, and randomized detuning. Turning $a$ from zero to $12$ after five fast time units gave a transient minimum of $x$ near $-0.752$, illustrating why (4) controls a time integral. A separate trajectory calculation used reference Brownian increments and record-dependent detuning with $A=2$, $b=1$ and slow time $1$. A split-step quantum propagation and discretized running-maximum rate gave terminal-pointer joint total variations of $0.0066$, $0.0030$ and $0.00087$ at $\lambda=32,128,512$ on the finer grid. The coarser grid gave similar estimates. These are finite-grid checks of the comparison, while the uniform estimate follows from (2)–(5).
