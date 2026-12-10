# Sharp calibration with a cascade of detector response stages

The [finite-response calculation](selector-driven-pointer-delay-buffer-response-lag.md) found the waiting powers for a cascade and gave a one-cavity quantum realization. The [single-stage crossover](selector-driven-pointer-delay-buffer-response-crossover.md) then fixed the leading coefficient. The cascade also has a sharp coefficient. Positivity of its response kernel lets the lower bound handle arbitrary observed waveforms, including ones whose reconstructed sign drive changes sign.

## Experiment and result

Keep the symmetric diagonal pointer, immediate and delayed flip means $\nu$ and $\alpha>0$ per bin, and the reported total $K_i=J_i+H_{i-1}$. The task is to estimate $H_i\bmod2$ at a causal preparation boundary, using only the record through that bin. The measured response has $r$ stages in series, possibly with different rates,
$$
 Q_0=S,\qquad \dot Q_j=\lambda_{j,\varepsilon}(Q_{j-1}-Q_j),\qquad
 dY_t=\sqrt U Q_r(t)\,dt+dW_t .
$$
The response stages start in $[-1,1]$, the Gaussian noise enters at the output, and time is measured in units of one bin. The rates can depend on the target parity error $\varepsilon$, while $U,\alpha,\nu,r$ are fixed. Write $\eta=\varepsilon/\alpha$, $c_{j,\varepsilon}=\eta\lambda_{j,\varepsilon}$, and $p_\varepsilon=\prod_j c_{j,\varepsilon}$. Suppose each $c_{j,\varepsilon}$ tends to a finite $c_j\ge0$.

Let $W_*$ be the optimal mean number of bins waited. Put $k_j(t)=e^{-c_jt}$ for $t\ge0$ and let $K_{\boldsymbol c}=k_1*\cdots*k_r$ be their causal convolution. Then
$$
 \lim_{\varepsilon\downarrow0}2U\eta p_\varepsilon^2\log W_*
       =\mathcal E(\boldsymbol c),
 \qquad
 \mathcal E(\boldsymbol c)=
   \inf_{\substack{u\in L^2(0,\infty),\ u\ge0\\
                   q=K_{\boldsymbol c}*u,\ J(q)\le1}}
            \int_0^\infty u(z)^2\,dz,\qquad
 J(q)=\int_0^\infty \exp\!\left[-2\int_0^z q(v)\,dv\right]dz .
 \tag{1}
$$
Equivalently the energy is $\int|L_{\boldsymbol c}q|^2$ for $L_{\boldsymbol c}=\prod_j(\partial_z+c_j)$ and zero initial traces through derivative order $r-1$. The same infimum holds when allowing a signed $L_{\boldsymbol c}q$ as long as $q\ge0$. The kernel, hence the result, is invariant under permutations of the response stages.

At fixed physical response rates, all $c_j=0$. In that case $L_{\boldsymbol 0}=\partial_z^r$, and
$$
 \lim_{\varepsilon\downarrow0}\varepsilon^{2r+1}\log W_*
     =\frac{\alpha^{2r+1}}{2U\prod_j\lambda_j^2}\,\mathcal E(\boldsymbol 0).
 \tag{2}
$$
The dimensionless coefficients for $r=1,2,3,4$ are approximately $0.63261263$, $2.90637855$, $30.98150542$, and $579.47876101$. If $m$ stages stay at fixed rates while all others have positive finite scaled rates $c_j$, (1) instead gives inverse-error power $2m+1$. The fixed-rate and mixed-rate statements concern the specified cascade with noise added at its output.

## A quantum realization with transmitted outputs

The first stage is the [longitudinally driven resonant cavity](selector-driven-pointer-delay-buffer-response-lag.md#one-stage-quantum-realization). Its outgoing field has a coherent amplitude $b_1$ such that $\dot b_1=\lambda_1[(\sqrt U/2)S-b_1]$, by choosing the longitudinal drive scale. Feed this output unidirectionally into the input port of a second resonant cavity and take the output from its other port. Repeat this connection. At stage $j\ge2$ choose equal input and output coupling rates $\kappa_{j,\rm in}=\kappa_{j,\rm out}=\lambda_j$, so the cavity amplitude damping rate is $\lambda_j$. In the usual input-output convention the amplitude on the output port is proportional to the cavity amplitude, and the input field drives that amplitude with coefficient $-\sqrt{\kappa_{j,\rm in}}$. A phase reversal on the interconnect, or the corresponding calibration of signs, gives
$$
 \dot b_j=-\lambda_j b_j+\lambda_j b_{j-1}.
$$
Using the other port matters because its mean has no direct transmitted input term. For example, the coherent transfer factor, with the phase convention above, is $\lambda_j/(s+\lambda_j)$ at complex frequency $s$. The unused input ports are vacuum. Conditioned on the genuine unitary jump paths of the diagonal qubit, the cavities and their outgoing modes are coherent states displaced from vacuum by the classical solution. This follows from linear passive input-output dynamics with the conditional drive. The homodyne signal on the last output has the mean $2b_r=\sqrt U Q_r$ and independent white vacuum noise conditioned on the jump paths. The independent counted flip channels and the subsequent classical report delay can be kept exactly as in the one-stage model. [Didier, Bourassa and Blais, longitudinal cavity drive](https://arxiv.org/pdf/1504.04002). [Gardiner, unidirectional cascaded quantum systems](https://doi.org/10.1103/PhysRevLett.70.2269). [Gough and James, series products of quantum input-output systems](https://arxiv.org/abs/0707.0048). [Gough, Gohm and Yanagisawa, linear quantum network transfer functions](https://arxiv.org/abs/0807.2338).

## Likelihood bound for all causal decoders

Fix a scaled horizon $M$ at the right edge of the tested bin. Give the decoder the physical sign, response states and delayed-count prefix before the last $\eta M$ of the bin, and all immediate flips. The new delayed flips are fresh Poisson events and none enters the observed count for this bin. Write the reversed scaled observation as
$$
 x_\varepsilon(z)=p_\varepsilon\sqrt U\,[Y_1-Y_{1-\eta z}],
 \qquad 0\le z\le M .
$$
Transposing the cascade response in the Gaussian likelihood, the linear term for inserting a delayed flip at scaled distance $z$ is
$$
 -2\int_0^z S(1-\eta v)B_{\boldsymbol c_\varepsilon}x_\varepsilon(v)\,dv,
 \qquad
 B_{\boldsymbol c}x=K_{\boldsymbol c}*dx .
$$
The formula uses the impulse kernel of the cascade; each physical response contributes one factor $c_{j,\varepsilon}$ to the scaling of the reversed observation. Integration by parts writes $B_{\boldsymbol c}x$ as $K_{\boldsymbol c}(0)x+K_{\boldsymbol c}'*x$, so it is a continuous map of the observed path in sup norm. The quadratic drift correction is bounded in absolute value by $U\eta z/2$ because both response states lie in $[-1,1]$.

Put $F(z)=\int_0^z |B_{\boldsymbol c_\varepsilon}x_\varepsilon(v)|\,dv$. Inserting one event changes the likelihood by a ratio between $\exp[-2F(z)-U\eta z/2]$ and $\exp[2F(z)+U\eta z/2]$, uniformly in the other delayed and immediate events. These bounds multiply for several insertions. Zero and one new delayed event have opposite parities. Relative to the zero-event likelihood, the one-event contribution is at least $\varepsilon\int_0^M e^{-2F-O(U\eta z)}\,dz$ and the total weight is at most $\exp(\varepsilon\int_0^M e^{2F+O(U\eta z)}\,dz)$. Therefore on bounded observation paths an oracle error at most $(1+\xi)\varepsilon$ requires $\int_0^M e^{-2F}\le1+\xi+o(1)$. [Ng and Tsang, Gaussian path likelihood](https://arxiv.org/pdf/1405.7262).

The physical scaled path is Brownian motion with variance parameter $U\eta p_\varepsilon^2$ plus a path bounded in sup norm by $p_\varepsilon U\eta M$. The kernel maps converge on bounded sets, and a Brownian sup-norm tail controls the complement of those sets. Schilder's theorem bounds the confidence-event probability at speed $(2U\eta p_\varepsilon^2)^{-1}$ by the minimum energy $\int_0^M (x')^2$ under the limiting confidence constraint. To identify that minimum, let $u=x'$ and $v=K_{\boldsymbol c}*u$. Because $K_{\boldsymbol c}$ is nonnegative,
$$
 |v(z)|\le (K_{\boldsymbol c}*|u|)(z).
$$
Replacing $u$ by its absolute value keeps its energy and cannot increase the constraint mass. This is the step that works for all stages: it preserves the input energy without imposing smoothness on the absolute value of the output. Conversely every nonnegative input in (1) comes from a candidate path. Thus the finite-horizon minimum is the corresponding prefix of $\mathcal E(\boldsymbol c)$ with mass bound $1+\xi$. [Schilder, small-noise Wiener path asymptotics](https://research.ibm.com/publications/some-asymptotic-formulas-for-wiener-integrals).

The one-bin probability estimate is uniform conditional on the earlier history. A stopping rule of mean error at most $\varepsilon$ selects a bin of oracle error at most $(1+\xi)\varepsilon$ with probability at least $\xi/(1+\xi)$, while its probability of selecting that event is bounded by its expected wait times the one-bin probability. Send $\xi$ to zero and then $M$ to infinity. The prefix minima converge to (1): weakly compact bounded-energy controls have locally convergent Volterra outputs, and the mass constraint on every fixed prefix implies the full constraint by monotone convergence. This proves the all-decoder lower bound. The half-line infimum is finite by smooth positive shapes with a logarithmic primitive. It is positive because near zero any bounded-energy control gives $q(z)\le C\|u\|_2 z^{r-1/2}$ on each fixed prefix, so vanishing control energy would give a mass greater than one.

## An attaining terminal measurement

For the trigger it is enough to approximate the infimum by nonnegative shapes with strict $J<1$ and eventual slope asymptotic to $1/z$ for their cumulative weight. First create slack by scaling the input up by a factor just above one.

If every $c_j>0$, the stable convolution output and its derivatives through order $r$ are square-integrable. Cut it off smoothly on a unit interval far in the tail. The added energy and mass tend to zero. If $m\ge1$ of the $c_j$ vanish, first truncate the nonnegative input to compact support. The resulting output approaches the original output on each prefix as the cutoff grows. It has a positive polynomial tail of degree $m-1$ up to decaying exponentials. Any nonzero fixed input truncation in this case already has integrable likelihood mass, so dominated convergence controls the mass as the input cutoff is increased. A smooth cutoff of the output between $R$ and $2R$ changes $L_{\boldsymbol c}q$ there by $O(R^{-1})$. Indeed the operator has at least $m$ derivatives in every term, and the tail has derivatives of order $j$ bounded by $O(R^{m-1-j})$ there. The extra energy is $O(1/R)$ and the mass is at most $R e^{-2F(R)}$ for $F=\int q$. After either cutoff, attach a smoothly started logarithmic tail of length scale $e^{F_{\rm end}}$. Its added energy and mass vanish as the cutoff increases. This gives near-optimal trigger shapes even when the optimizing output itself grows polynomially.

In a fixed terminal window, put $f_\varepsilon(s)=\eta^{-1}q(s/\eta)\chi(s)$ in backward physical time $s$, for a smooth cutoff $\chi$ equal to one near the boundary. Use the measured current with weight
$$
 g_\varepsilon(s)=\prod_{j=1}^r(1+\lambda_{j,\varepsilon}^{-1}\partial_s) f_\varepsilon(s).
$$
All required traces of $f_\varepsilon$ vanish at the endpoints. Integration by parts against the response stages gives the mean $\sqrt U\int f_\varepsilon S$ exactly, with noise variance
$$
 V_\varepsilon\sim(\eta p_\varepsilon^2)^{-1}
                     \int_0^\infty (L_{\boldsymbol c}q)^2\,dz .
$$
The variance follows by scaling derivatives to $z=s/\eta$, with the cutoff terms vanishing. This operation compensates the deterministic response in the mean while retaining the noise cost.

Train the sign reference from earlier even bins and use the [single-edge Gaussian trigger](selector-driven-pointer-delay-buffer-sharp-calibration.md#a-one-edge-trigger-reaches-the-coefficient) with variance $V_\varepsilon$. The reference can be trained with a fixed smooth bin weight after the same compensation, at variance $O(\prod_j(1+\lambda_{j,\varepsilon}^{-2}))$. The logarithm of training time is negligible compared with $(\eta p_\varepsilon^2)^{-1}$, including rates tending to zero. On zero reported count there are no immediate flips in the candidate bin. A wrong terminal orientation with the nearest reverse flip at $s=\eta z$ pays the additional mismatch $\int_0^z q$. The Poisson nearest-flip integral against the Gaussian tail ratio therefore gives accepted error asymptotic to $\varepsilon J(q)$; the logarithmic tail ensures domination. The gate has log wait asymptotic to $V_\varepsilon/(2U)$. With slack in $J$, this attains the desired error and proves the upper bound in (1). [NIST DLMF, Gaussian tail asymptotics](https://dlmf.nist.gov/7.12.E1).

## Numerical checks of the fixed-rate constants

For the all-zero scaled vector, writing $F=\int q$ reduces the problem to the energy $\int(F^{(r+1)})^2$ with the constraint $\int e^{-2F}=1$. On a finite prefix the stationary equation is $F^{(2r+2)}=(-1)^{r+1}\rho e^{-2F}$, with zero initial traces through order $r$ and natural zero terminal traces of orders $r+1$ through $2r+1$. The continuum tangent dual uses the independently integrated kernel $G(t)=\int_t^R (z-t)^r e^{-2F(z)}dz/r!$. Feasible upper shapes continue the nonnegative polynomial output beyond the prefix and adjust its scale to satisfy the mass constraint. The log-tail modification above makes them usable as physical terminal weights.

| Stages $r$ | Small-error dimensionless coefficient $\mathcal E(\boldsymbol0)$ |
| ---: | ---: |
| $1$ | $0.63261263$ |
| $2$ | $2.90637855$ |
| $3$ | $30.98150542$ |
| $4$ | $579.47876101$ |

The finite-prefix solutions and continuous dual estimates agreed to better than $2\times10^{-8}$ at prefix lengths 12 and 20, allowing for numerical quadrature. The fitted multiplier agreed with the scaling identity $\rho=(2r+1)\mathcal E(\boldsymbol0)$ to the printed precision at length 20. Separately, multiplying the transmission and reflection noise gains of balanced cavities at rates $2,5,0.7,9$ over a frequency grid kept the final vacuum spectrum within $1.4\times10^{-15}$ of unity.
