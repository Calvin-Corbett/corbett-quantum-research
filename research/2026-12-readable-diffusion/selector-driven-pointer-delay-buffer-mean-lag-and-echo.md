# When mean lag predicts the calibration penalty

The [one-stage correction](selector-driven-pointer-delay-buffer-fast-stage-limit.md#the-first-penalty-from-one-additional-fast-stage) gives the extra cost from a fast exponential response. Several fast stages add their mean delays at first order. For a general positive response, the same rule requires the fraction of its mean delay contributed by lags of any fixed positive length to vanish. A passive optical echo gives a counterexample when that condition fails.

## Calibration cost for a delayed response

Use the [cascade calibration experiment](selector-driven-pointer-delay-buffer-cascade-sharp-coefficients.md#experiment-and-result). Time in the equations below is measured in units of $\eta=\varepsilon/\alpha$, where $\varepsilon$ is the target parity error and $\alpha$ is the mean delayed count per bin. Let $K$ be the finite-stage kernel, with fixed scaled rates $\boldsymbol c$, and set $H(z)=\int_0^z K(s)\,ds$. For a nonnegative control $u\in L^2(0,\infty)$, write
$$
 q_u=K*u,\qquad F_u=H*u,\qquad
 J(u)=\int_0^\infty e^{-2F_u(z)}\,dz,\qquad D(u)=\|u\|_2^2.
$$
Extend $F_u$ and $q_u$ by zero to negative time. The instantaneous benchmark uses $q_u=u$ and $F_u(z)=\int_0^z u$. Let $E_0$ be the minimum of $D$ at $J\le 1$, $u_0$ its unique minimizer, and $F_0=F_{u_0}$, $w_0=e^{-2F_0}$. The constraint is active. Its multiplier $\rho=u_0(0)^2$ satisfies
$$
 M_0=\int_0^\infty w_0 F_0=\frac{E_0}{\rho},\qquad
 D(v)\ge E_0+\rho[1-J(v)]+\|v-u_0\|_2^2.
 \tag{1}
$$
These identities follow by integrating the [stationarity equation](selector-driven-pointer-delay-buffer-fast-stage-limit.md#the-first-penalty-from-one-additional-fast-stage) against $u_0$ and using the convex tangent inequality for $J$ in the energy expansion. They also hold for the instantaneous solution $u_0(z)=1/(1+z)$, $E_0=\rho=1$.

Append a positive unit-mass causal response $g_\delta$. Write it as the law of $T_\delta\ge0$, with $\delta=\mathbb E T_\delta\downarrow0$. This representation averages the deterministic impulse response. It introduces no extra random variable into an experimental trial. The new mass constraint and its optimal cost are
$$
 J_\delta(u)=\int_0^\infty
        \exp[-2\mathbb E F_u(z-T_\delta)]\,dz,\qquad
 E_\delta=\inf_{u\ge0,\ J_\delta(u)\le1}D(u).
$$
The pointwise positivity argument for the cascade also applies to $g_\delta*K$. Replacing a signed underlying control by its absolute value increases its primitive and preserves its energy.

Define the contribution per unit of mean delay at lag $t$ by
$$
 a(t)=\frac{2}{t}\int_0^\infty
       w_0(z)[F_0(z)-F_0(z-t)]\,dz,\qquad
 a(0)=1,\quad a(\infty)=0.
$$
Then the coefficient after taking the small-error limit obeys
$$
 E_\delta=E_0+\rho\,\mathbb E[T_\delta a(T_\delta)]+o(\delta).
 \tag{2}
$$
In particular, the penalty is $\rho\delta+o(\delta)$ **if and only if**, for every $b>0$,
$$
 \frac{\mathbb E[T_\delta\,\mathbf 1_{T_\delta>b}]}{\delta}\longrightarrow0.
 \tag{3}
$$
Condition (3) is the additional concentration assumption needed to infer the universal first-order penalty from mean lag. This is an expansion of the family of calibration coefficients. A uniform second-order expansion in physical error and changing detector rates is a separate question. The underlying Gaussian records still give the positive-error calibration problem, with asymptotically small error obtained by waiting.

## Proof

Causality and monotonicity of $F_u$ give $J_\delta(u)\ge J(u)$. Jensen's inequality in the other direction bounds $J_\delta(u)$ by $J(u)+\delta$, since shifting $F_u$ by $t\ge0$ adds exactly $t$ to its exponential integral. Scaling $u_0$ up using the derivative $-2M_0$ of $J(a u_0)$ at $a=1$ therefore gives $0\le E_\delta-E_0=O(\delta)$. By (1), any feasible $o(\delta)$-minimizer $v_\delta$ converges to $u_0$ in $L^2$.

Let $\mu_\delta(dt)=t\,g_\delta(dt)/\delta$. It is a probability measure on $[0,\infty]$, including the two endpoints for weak limits. Along a subsequence take $\mu_\delta\Rightarrow\mu$. For $q$ extended by zero, put $A_t q(z)=t^{-1}\int_0^t q(z-s)\,ds$, with $A_0q=q$ and $A_\infty q=0$. The decrease in the primitive is
$$
 F_u(z)-\mathbb E F_u(z-T_\delta)
      =\delta\int A_t q_u(z)\,\mu_\delta(dt).
$$
On each compact interval $[0,R]$, $q_{v_\delta}\to q_{u_0}$ in $L^1$ and $F_{v_\delta}\to F_0$ uniformly, by local convolution and $L^2$ convergence of the controls. The same holds when $q_u=u$. The maps $A_t$ contract $L^1(0,R)$ uniformly in $t$. Translation continuity makes $t\mapsto A_tq_{u_0}$ continuous in that norm at finite $t$, including zero, and its norm vanishes as $t\to\infty$. Using $e^x-1\ge x$ in $J_\delta(v_\delta)-J(v_\delta)$, first on $[0,R]$ and then taking $R\to\infty$, gives
$$
 \liminf \frac{J_\delta(v_\delta)-J(v_\delta)}{\delta}
       \ \ge\ \int a(t)\,\mu(dt).
$$
Equation (1) and $J_\delta(v_\delta)\le1$ give the corresponding energy lower bound.

For the upper bound, use $v=[1+(\int a\,d\mu+\zeta)\delta/(2M_0)]u_0$ for fixed $\zeta>0$. The derivative of the mass with respect to scaling is $-2M_0$. The delay derivative along the subsequence is $\int a\,d\mu$. To justify the latter under the integral, the decrease in $F_0(z)$ divided by $\delta$ is bounded by $\sup_{0\le s\le z}q_{u_0}(s)$. If every base rate is positive, stationarity bounds $u_0$ and the integrable $K$ bounds $q_{u_0}$. The instantaneous solution is also bounded. If $m\ge1$ base rates vanish, $H(z)=O(1+z^m)$ and $q_{u_0}(z)\le \|u_0\|_\infty H(z)$. A fixed compact interval carrying positive control mass gives $F_0(z)\gtrsim z^m$ for large $z$. The difference quotients in the mass integral then have an integrable bound given by a polynomial times $e^{-F_0}$. Consequently $J_\delta(v)=1-\zeta\delta+o(\delta)$ and the added energy is $\rho(\int a\,d\mu+\zeta)\delta+o(\delta)$. Let $\zeta$ decrease to zero. Every subsequence has a further weakly convergent subsequence of weighted laws, giving (2).

The endpoint at zero follows from $2\int w_0q_{u_0}=1$. The bound $a(t)\le 2M_0/t$ gives the endpoint at infinity. The same estimates ensure continuity. For $0<t<\infty$ the primitive is strictly increased on a set of positive weight, and
$$
 \int_0^\infty w_0(z)
    \left(e^{2[F_0(z)-F_0(z-t)]}-1\right)dz=t.
$$
Strictness of $e^x-1>x$ for $x>0$ gives $0<a(t)<1$. Continuity gives a strictly positive gap from one on each compactified interval $[b,\infty]$, proving the necessity in (3). Concentration at zero and $a(0)=1$ give sufficiency.

## Fast poles and an optical echo

For exponential stages of scaled rates $C_1,\ldots,C_k$, $g_\delta$ is the law of the sum of independent exponentials of these rates. The impulse response has $\delta=\sum_j C_j^{-1}$ and $\mathbb E T_\delta^2=\delta^2+\sum_j C_j^{-2}\le2\delta^2$. This implies (3) and yields
$$
 \frac{\mathcal E(\boldsymbol c,\boldsymbol C)}{\prod_j C_j^2}
   =\mathcal E(\boldsymbol c)+u_0(0)^2\sum_j C_j^{-1}
        +o\!\left(\sum_j C_j^{-1}\right).
$$
The normalization follows because each fast kernel in $\mathcal E$ is $e^{-C_jt}$, whose unit-mass form is $C_j e^{-C_jt}$. The first correction holds as the sum of reciprocal rates tends to zero, without any fixed ratio between the rates. The link from products of transfer functions to cascaded linear quantum systems uses the transmission construction from the preceding note. [Gough, Gohm and Yanagisawa, linear quantum feedback networks](https://arxiv.org/abs/0807.2338).

An echo response has mass $1-p$ at lag zero and $p$ at lag $L>0$. At mean $\delta=pL$, (2) gives the penalty $\rho a(L)\delta+o(\delta)$. Large fixed $L$ can make $a(L)$ arbitrarily small. For the instantaneous variational benchmark, $F_0(z)=\log(1+z)$. Integration by parts gives
$$
 a(L)=\frac{2[L-\log(1+L)]}{L^2}.
$$
At $L=1$ the coefficient is $0.61370564$ times the concentrated-response coefficient, and at $L=10$ it is $0.15204209$ times that coefficient. For any fixed finite base the strict inequality holds, with its own profile $a$.

The response has a passive quantum realization. In a phase-matched two-path interferometer, use beam splitter power fractions $1-p$ and $p$ at the split and the matched recombination, and put physical propagation time $d=\eta L$ on one path relative to the other. One output has signal transfer $G_d(\omega)=(1-p)+pe^{-i\omega d}$. The independent vacuum port contributes a transfer of modulus $\sqrt{p(1-p)}|1-e^{-i\omega d}|$. The squared moduli sum to one at every frequency. Conditional on the jump path, the coherent displacement is averaged over the two paths while the homodyne vacuum remains white. [Gough and James, finite delays in quantum networks](https://arxiv.org/abs/0804.3442).

For this echo after a nonempty base cascade, the variational coefficient still gives the sharp waiting exponent at fixed $0<p<1/2$ and $L$. With $P_\varepsilon$ the product of the base scaled rates, this says $2U\eta P_\varepsilon^2\log W_*\to E_\delta$ as $\varepsilon\downarrow0$. In the [all-decoder lower bound](selector-driven-pointer-delay-buffer-cascade-sharp-coefficients.md#likelihood-bound-for-all-causal-decoders), replacing the transposed response by its two shifted copies is continuous on compact continuous-path sets, with zero extension at the left endpoint. The Brownian variance parameter and the bound on the Gaussian likelihood compensator are unchanged. The positive kernel gives the feasible mass $J_\delta$, so the same finite-prefix lower bound applies.

For attainment, write $S_d$ for the right shift by $d$ of deterministic weights in backward time, with zero extension. The inverse of $(1-p)I+pS_d$ is the bounded geometric series $(1-p)^{-1}\sum_{j\ge0}[-p/(1-p)]^j S_d^j$. Take a near-optimal output shape $q=(g_\delta*K)*u$ with slack in its mass constraint. For positive base rates it has square-integrable derivatives through the order of the base operator. When a base rate vanishes, truncate the nonnegative source first. After the last echo of that source, $q$ has the same polynomial tail order as for the unshifted cascade. The [cascade cutoff and logarithmic-tail construction](selector-driven-pointer-delay-buffer-cascade-sharp-coefficients.md#an-attaining-terminal-measurement) therefore gives the requisite shape with arbitrarily small loss, since the inverse echo shift is bounded in $L^2$. Its variance coefficient is $\|G^{-1}L_{\boldsymbol c}q\|_2^2$, where $G=(1-p)I+pS_L$ on scaled weights. This is the energy of the underlying control. On a physical bin, place the uncompensated weight in a fixed proper terminal window. Keep terms of the inverse series only until the shifted weights and the next shift fit inside the bin. For fixed $p,L$, the number retained grows proportionally to $\eta^{-1}$. Telescoping produces a residual mean at most a geometric factor times the $L^1$ norm of the original pointer weight, which grows at most logarithmically in $\eta^{-1}$. The residual is negligible in the Gaussian gate ratio. The same bounded shift series on a smooth reference-training weight preserves the training time bound. This gives the echo coefficient with the order of limits in (2).

## Independent numerical checks

For the instantaneous variational benchmark, quadrature of the echo mass and rescaling the trial control $u_0$ to mass one gave the following. These are feasible trial energies; the proof supplies the optimal first-order limit.

| Lag $L$ | Mean $\delta$ | Trial excess divided by $\delta$ | Predicted limit |
|---:|---:|---:|---:|
| 1 | 0.00015625 | 0.61380320 | 0.61370564 |
| 10 | 0.00015625 | 0.15204622 | 0.15204209 |
| 100 | 0.00015625 | 0.01907680 | 0.01907698 |

Independent Gauss–Laguerre integration over individual exponential lags gave trial ratios $1.00258409$ at scaled rates $(512,1024)$ and $1.00139489$ at $(512,8192,65536)$, both approaching the predicted limit $1$. A frequency-grid check of the echo signal and vacuum transfers gave a maximum departure of $6.7\times10^{-16}$ from unit total squared modulus.
