# A compatible continuum instrument with persistent quantum memory

## 1. Common record law under refinement

The [bath-memory study in PR #15](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/15) raises the step-to-zero question for readable records. Here the detector output is an actual continuous measurement current and the system can retain a separate quantum memory. There is a single CP path instrument underneath the reporting grids. This is an application of the reference-probability construction of [Bouten, van Handel and James](https://arxiv.org/abs/math/0601741) and [Barchielli and Gregoratti on non-Markovian evolution and feedback](https://arxiv.org/abs/1111.6840), not a derivation from the selector axioms.

On a finite-dimensional joint space $S\otimes M$ take a bounded Hamiltonian $H_t$ and bounded self-adjoint monitoring operator $L_t$. They need not commute with each other, and the Hamiltonian may couple the system $S$ to the memory $M$. For bounded predictable coefficients on a reference Wiener path $Y$, the linear Itô evolution is

$$
dK_t=\left(-iH_t-\tfrac12L_t^2\right)K_t\,dt+L_tK_t\,dY_t,\qquad K_0=I .
$$

For events $B$ in the output history through $t$ the unnormalized path instrument is $J_t(B)(\rho)=\mathbb E_0[1_B K_t\rho K_t^\dagger]$. Complete positivity follows from the integrand. The Itô drift of $K_t^\dagger K_t$ vanishes and bounded coefficients give finite fourth moments on bounded horizons, so this is a true matrix martingale. The full-space map is trace preserving, and the density $\operatorname{tr}(K_t\rho K_t^\dagger)$ gives the physical path law. Its martingale property ensures that later choices do not alter the probabilities already recorded. In particular a later deterministic control with its outcomes ignored cannot change the prefix distribution. At finitely many declared times one can compose these instruments with ordinary CP outcome maps, including controls conditioned measurably on earlier accessible records. For each fixed protocol, omission of a scheduled control slot means insertion of the identity. Returning only some recorded coordinates just marginalizes the common instrument. A probability law on $Y$ and a quantum state on $S\otimes M$ are both retained when checking these claims.

## 2. A CP-preserving time-grid convergence check

For an explicit convergence control, first take deterministic bounded, piecewise Lipschitz $H_t,L_t$ and grids containing their break points. At a step $h$ starting at $t_k$, use the frozen operators and the same reference Wiener increment $\Delta Y_k$ as in the continuous comparison. Set

$$
G_k=e^{-iH_{t_k}h}\exp(L_{t_k}\Delta Y_k-L_{t_k}^2h).
$$

Each timestep is a CP instrument. The Gaussian expectation of $G_k^\dagger G_k$ is exactly $I$, even when $H_{t_k}$ and $L_{t_k}$ do not commute. For fixed $L$ this is the exact Gaussian increment instrument. To see convergence with both operators present, compare it to the Euler update $I+(-iH_{t_k}-L_{t_k}^2/2)h+L_{t_k}\Delta Y_k$. Taylor expansion under the Gaussian law gives the centered leading difference $L_{t_k}^2((\Delta Y_k)^2-h)/2$. The full difference has conditional mean $O(h^2)$ and conditional mean-square norm $O(h^2)$, uniformly for bounded coefficients. The mean bound follows directly from the Gaussian moment generating function. The norm bound follows from the Gaussian moments with the bounded matrix exponentials.

For clarity, use the Hilbert–Schmidt norm for matrices in the error recursion. The conditional second moment of each multiplicative step is bounded by $1+Ch$ as an operator on the squared matrix norm. This bound is exact for $G_k$ in expectation and follows by expansion for Euler. The accumulated Euler-versus-split squared error satisfies a recursion of the form $e_{k+1}\le(1+Ch)e_k+Ch^2$. In the cross term, the conditional expectation of the step difference times the step matrix is $O(h^{3/2})$ or smaller: pair the $O(\sqrt h)$ random part of the step with the $O(h)$ root-mean-square difference, and use the $O(h^2)$ mean for its deterministic part. Young's inequality then absorbs the cross term at cost $Ch e_k+Ch^2$. With $e_0=0$ this gives $e_k=O(h)$ on a fixed bounded interval. Combine it with mean-square Euler convergence for bounded piecewise Lipschitz time coefficients. One gets convergence of the split Kraus product $K^h_T$ to $K_T$ in mean square at the horizon. This is a stochastic splitting check, not a general proof for arbitrary feedback discretizations.

The bound upgrades to an instrument test. Extend the discrete reference law by filling in Wiener bridges between its samples. Under this extension $K^h_T$ only depends on the observed increments, and marginalizing every bridge recovers the original grid instrument. For any common measurable path event $B$ and input with a retained reference, the difference of the two unnormalized outputs in trace norm is at most

$$
\|\rho\|_1\,\mathbb E_0[(\|K^h_T\|+\|K_T\|)\|K^h_T-K_T\|].
$$

The right side is independent of $B$ and tends to zero by Cauchy–Schwarz and the uniform second-moment bound. Thus the interpolation converges uniformly on common record tests without discarding the conditioned quantum output. The bridges are a comparison on a common sample space, not observable extra data on the physical discrete grid.

## 3. Quantum memory and a passive reader coexist

Store an arbitrary qubit input of $S$ in a memory qubit $M$ with a SWAP, reprepare $S$ by the same fixed causal break for all inputs, then SWAP the memory back. Both SWAP gates can be realized by smooth bounded Hamiltonian pulses on finite intervals with monitoring disabled during the gates. Afterwards monitor $Z_S$ over an interval of length $\tau$ with $L=aZ_S/2$ for $a>0$. The two choices of earlier $Z$ eigenstates produce final currents with means $+a\tau$ and $-a\tau$ and variance $\tau$, despite the same intermediate causal break. The SWAP also preserves arbitrary superpositions and entanglement with a reference, so the memory slot is quantum, even though the witness only needs two input states. The observed current is a separate classical output and is never coherently recombined with the memory.

Reading that current through any past time means copying a function of the already emitted path. On each path the copy leaves the conditioned system and memory state intact. Ignoring the copy therefore preserves all later joint path and quantum tester statistics for the same policy. This supplies R1 at the granularity of the actual output path and R2 for its passive reader, while the reduced process on $S$ has memory. The construction does not read out hidden bath variables or establish that a selector with an endogenous collapse must furnish such a current.

## 4. Extending the grid limit to bounded predictable feedback

Section 2 treats deterministic piecewise regular coefficients. A stronger approximation works for fixed bounded predictable policies $H_t(Y),L_t(Y)$ on the canonical Wiener record space, with $H_t,L_t$ self-adjoint. Such policies can use the full past and need not vary continuously as functions of time or record. They must be fixed functions of the observed history, including the experimenter's specified control rule. The reference path is a device for constructing the physical law, not additional information given to the controller. Compare [Bouten and van Handel's controlled quantum flows](https://arxiv.org/abs/math-ph/0511021), where coefficients are adapted to the observation algebra.

For a dyadic grid on $[0,T]$, let $\mathcal G_k^h=\sigma(Y_{t_0},\ldots,Y_{t_k})$. For $F=H$ or $L$, choose the coefficient on $(t_k,t_{k+1}]$ to be

$$
F_k^h=\mathbb E_0\left[\frac1h\int_{t_k}^{t_{k+1}}F_s\,ds\ \middle|\ \mathcal G_k^h\right].
$$

The controller can evaluate this predetermined matrix-valued function from the sampled prefix. The conditional expectation integrates over unobserved reference data and does not consult later outcomes in the experiment. These bounded self-adjoint coefficients are the orthogonal projections in $L^2(dt\,d\mathbb P_0)$ onto the sampled predictable step functions. The dyadic subspaces increase and their union is dense in the canonical predictable space. For example, approximate a generator $1_{(s,t]}X$ with bounded $X$ measurable at time $s$ by step functions supported on grid intervals wholly within $(s,t]$. Replace $X$ by its conditional expectation given increasingly fine samples up to $s$. Brownian continuity makes the limiting sample sigma algebra the full past at $s$, up to completion. Finite sums of the predictable generators are dense. Consequently both projected coefficients converge in $L^2(dt\,d\mathbb P_0)$, and uniform bounds give convergence in $L^4$ as well.

Let $\widetilde K^h$ be the exact Itô solution using these projected step coefficients, with the same reference noise as $K$. Their drift matrices converge in $L^4$ too since $L\mapsto L^2$ is Lipschitz on the bounded set. Subtract the integral equations, use the Itô isometry and the time-integral Cauchy–Schwarz inequality, and separate the inhomogeneous terms into coefficient errors multiplied by $K$. Their integrated mean squares tend to zero by the $L^4$ coefficient convergence and bounded fourth moments of $K$. Grönwall's inequality then gives mean-square convergence uniformly in deterministic time. For the numerical split product, condition each step on $\mathcal G_k^h$. Given the sampled prefix, coefficients for the step are fixed and the future Wiener increment is independent. The normalized Gaussian step and all conditional local error estimates of section 2 still apply. For the Euler comparison to $\widetilde K^h$, a within-step increment $\widetilde K_t^h-\widetilde K_{t_k}^h$ has mean-square norm $O(h)$ uniformly, by the same drift and Itô estimates. The linear stability estimate then gives an $O(h)$ mean-square Euler error at the horizon. The conditional split-versus-Euler estimate finishes the comparison to $K$.

The path-instrument inequality in section 2 therefore gives convergence on all common record events, uniformly over input states including a reference, for the interpolated instruments. Each physical grid step remains exactly CP and trace preserving when averaged over its increment. The result gives a sequence of sampled-prefix policies for a specified continuous feedback rule. It supplies neither a universal rate for approximating an arbitrary measurable rule nor convergence of naive evaluation at the left grid endpoint.

**Control on the approximation rule.** On $[0,1]$, set $L=0$ and let $H_t=1_{\mathbb Q}(t)Z$ on a qubit. The exact drift vanishes because the rational set has zero time measure. Every left endpoint on a dyadic grid is rational, so literal point sampling instead gives the unitary $e^{-iZ}$ at the horizon. The conditional cell averages above are identically zero and recover the correct instrument. This example explains why the proof needs approximation in time-and-path measure even when no record-dependent feedback is present.

## 5. Sampling rate for regular feedback and a uniform lower control

A rate for the grid instrument follows when the fixed policy has a quantitative modulus of dependence on the past. For $F=H,L$ assume bounded coefficients and
$\|F_t(y)-F_s(z)\| \le C(|t-s|^\alpha+\|y^t-z^s\|_\infty)$
for continuous input paths, with $0<\alpha\le1$ and $y^t(u)=y(u\wedge t)$ the stopped path. The matrices themselves are still allowed to be noncommuting. At a grid time $t_k$, take the observed piecewise-linear interpolation through that time, held constant afterwards, and evaluate $F_{t_k}$ on it. This produces a permissible step coefficient. On a uniform grid of spacing $h=T/n$, the difference from the desired coefficient within the cell is bounded by $Ch^\alpha$ plus a constant times the maximum, across all cells, of the interpolation error and the within-cell excursions. The reflection bound for each scaled Brownian bridge or Brownian increment and a union bound over $n$ cells give their fourth-moment norm of order $\sqrt{h\log(2n)}$. See [Müller-Gronbach, The optimal uniform approximation of systems of stochastic differential equations](https://doi.org/10.1214/aoap/1026915620) for sharper pathwise approximation results. Here only the elementary upper bound is needed.

The same order applies to the conditional cell averages in section 4: the interpolation policy is already measurable in the projected step sigma algebra, and conditional expectation is contractive in $L^4(dt\,d\mathbb P_0)$. The policy-minus-projection error is at most twice the interpolation-policy error in that norm. The stability estimate of section 4 turns this coefficient error into a root-mean-square Kraus error of the same order, using bounded fourth moments of $K$. The CP split steps add an $O(\sqrt h)$ root-mean-square error. Consequently the trace-norm difference of the two unnormalized instruments, uniformly on common record events and arbitrary normalized input with reference, is

$$
O\!\left(h^\alpha+\sqrt{h\log(2n)}\right).
$$

This is a sufficient rate for this regular class. It is not an optimality assertion. It applies to the common path extension described in section 2. On a physical finite grid, only events defined on data actually returned by the grid are directly accessible.

**Why bounded feedback alone gives no uniform rate.** For $T=1$ and any dyadic grid with $n\ge2$ and $h=1/n$, take $L=0$ and use the Wiener record without signal. Let $b$ be the sign of the bridge midpoint deviation $Y_{h/2}-Y_h/2$. By the end of the first cell it is available to the continuous controller. It is a fair bit independent of every sample on the chosen grid, including all samples after the first cell. Apply $H_t=b(\pi/2)Z$ from time $1/2$ to time $1$, starting the qubit in $|+\rangle$. The integrated rotation is $b(\pi/4)Z$, so the final states for the two signs are orthogonal $Y$ eigenstates. A tester comparing the final qubit with the sign from the full record succeeds with probability one. Any grid-only controller with independent internal randomness produces a final state independent of $b$ on the common reference extension, so its success on that same comparison is one half. There is an order-one difference on a joint record-and-system test even though the Hamiltonian norm is uniformly bounded over the examples. A finer grid eventually sees the midpoint for any **fixed** policy in this family. The obstruction is uniform over all bounded predictable policies, since the test policy changes with the grid spacing.

## 6. Stopping with noncommuting feedback

The [first-passage example](first-passage-record.md) used a constant monitoring operator before the trigger. The same event and finite-resolution instrument limit also work for the bounded predictable $H_t,L_t$ of section 4, without commutation between the operators or a memoryless reduced system. The coefficients may depend on the observed prefix until stopping. The finite experiment considered here stops the monitor at the first passage of a fixed positive level, applies a fixed unitary depending continuously on the hit time, and has a fixed deadline. It keeps a separate no-hit outcome.

**Continuous interpolation of the CP split.** The split update of section 2 has an exact Itô interpolation. Given the sampled prefix, its cell matrices $H_k^h,L_k^h$ are fixed. For $u\in[0,h]$, define $U_u=\exp(-iH_k^hu)$ and interpolate the step by

$$
G_k(u)=U_u\exp\big(L_k^h(Y_{t_k+u}-Y_{t_k})-(L_k^h)^2u\big).
$$

The product rule gives a linear Itô equation with Hamiltonian $H_k^h$ and monitoring matrix $\widehat L_{t_k+u}=U_u L_k^h U_u^\dagger$. Its drift is exactly $-iH_k^h-\widehat L_{t_k+u}^2/2$. The endpoint equals the CP split update, and $\|\widehat L_{t_k+u}-L_k^h\|\le2\|H_k^h\|\|L_k^h\|h$. Thus the interpolated process solves an Itô equation with predictable bounded coefficients, and the rotated coefficients converge in the same $L^4(dt\,d\mathbb P_0)$ norm as the sampled coefficients in section 4. For this one-current self-adjoint split, the extra coefficient error from splitting is $O(h)$. This interpolation lives on the common reference space. A physical grid controller need not see intra-cell Wiener values.

Using the integral difference equation, Doob's $L^2$ estimate for the stochastic integral and Grönwall's inequality gives $\mathbb E_0\sup_{t\le T}\|K^h_t-K_t\|^2\to0$. Indeed the inhomogeneous terms are controlled by the integrated squared coefficient differences times $\|K_t\|^2$. These tend to zero by Cauchy–Schwarz and the bounded fourth moments of the exact process. Standard moment estimates for bounded matrix coefficients also give a uniform fourth moment of the time supremum for the exact and interpolated processes. This provides a direct stability proof in place of invoking endpoint Euler convergence. It uses the usual composition of exactly solvable stochastic flows, as in [Misawa, A Lie Algebraic Approach to Numerical Integration of Stochastic Differential Equations](https://doi.org/10.1137/S106482750037024X).

**Stop the instrument as well as observing the time.** Under the reference law the online and sampled times $\tau\wedge T,\tau_h\wedge T$ converge almost surely, with eventual agreement of the hit flag as in section 2 of the first-passage note. Those statements are about the common reference path, so they do not require that the physical observation has constant drift. Prefixes before the trigger follow the chosen feedback rule. The physical conditional operations are obtained by weighting the stopped Kraus maps, rather than comparing conditional drifts under two different physical measures.

The split interpolation and path continuity give

$$
K^h_{\tau_h\wedge T}\ \longrightarrow\ K_{\tau\wedge T}
\quad\text{in reference mean square}.
$$

For the part attributable to the differing evaluation times, continuity gives almost-sure convergence and the time-supremum moment bound gives uniform integrability. Boundedness and continuity of the applied hit unitary, together with eventual agreement of the hit flag, preserve the mean-square limit after the terminal correction. Optional stopping of $K_t^\dagger K_t$ and of its grid counterpart normalizes the respective CP instruments. The trace-norm inequality in section 2 proves convergence with a reference retained, uniformly over common path events, and convergence for fixed timestamp bins with boundaries of zero reference first-passage probability. Exact reported timestamp laws remain subject to the support distinction in the first-passage note.

This extends the online-reader construction to feedback and noncommuting system–memory interactions before a record-defined stopping event. It does not give the sharp square-root rate from the constant-coefficient example for an arbitrary predictable policy, and it still presupposes an accessible emitted record.
