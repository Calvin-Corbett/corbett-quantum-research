# The sharp calibration cost of a single detector response stage

A finite detector response makes a flip close to the preparation boundary harder to resolve. The [response-lag calculation](selector-driven-pointer-delay-buffer-response-lag.md) proved the cubic waiting exponent for one response stage. The coefficient, and the crossover as the response gets faster, follow from a half-line variational problem. The optimal coefficient bounds every causal rule with access to the measured waveform and is attained by one weighted terminal measurement.

## Result

Use the diagonal pointer with independent immediate and one-bin-delayed genuine flips, of mean $\nu$ and $\alpha>0$ per bin. The observed count is $K_i=J_i+H_{i-1}$. In units of one bin the homodyne signal is
$$
 \dot Q=\lambda(S-Q),\qquad dY_t=\sqrt U Q_t\,dt+dW_t,
$$
where $S=\pm1$, $0<U<\infty$ is fixed, and $|Q|\le1$. White measurement noise enters after the response of the mean signal. The causal decision is the pending parity of $H_i$ at the stopping bin, before its reports arrive. This is the [longitudinal cavity model](selector-driven-pointer-delay-buffer-response-lag.md#one-stage-quantum-realization) for one stage. [Didier, Bourassa and Blais, supplementary input-output equations](https://arxiv.org/pdf/1504.04002). [Ng and Tsang, continuous Gaussian qubit likelihoods](https://arxiv.org/pdf/1405.7262).

Set $\eta=\varepsilon/\alpha$, $c_\varepsilon=\lambda\eta$, and let $W_*(\varepsilon,\lambda)$ be the infimum of the mean wait for parity error at most $\varepsilon$. For any sequence of positive response rates for which $c_\varepsilon\to c\in[0,\infty)$,
$$
 \boxed{\displaystyle
 \lim_{\varepsilon\downarrow0}
       2U\eta\,c_\varepsilon^2\log W_*(\varepsilon,\lambda)
 =\mathcal E(c)}
 \tag{1}
$$
where
$$
 \begin{aligned}
 \mathcal E(c)&=\inf_q\left\{\int_0^\infty (q'(z)+c q(z))^2\,dz:
                            J(q)\le1\right\},\\
 J(q)&=\int_0^\infty \exp\left[-2\int_0^z q(v)\,dv\right]dz,\qquad
 q(0)=0,\quad q\ge0 .
 \end{aligned}
 \tag{2}
$$
The shapes are locally absolutely continuous with finite displayed energy. For $c>0$ the energy is $\int(q'^2+c^2q^2)$, since the cross term integrates to zero. At $c=0$ the energy is just $\int q'^2$, and the optimizer need not be square-integrable itself.

At fixed $\lambda$, the sharp cubic coefficient is
$$
 \lim_{\varepsilon\downarrow0}\varepsilon^3\log W_*(\varepsilon,\lambda)
 =\frac{\alpha^3}{2U\lambda^2}\mathcal E(0),\qquad
 \mathcal E(0)\simeq0.63261263 .
$$
At a positive finite $c$, the coefficient of inverse-error waiting is $\alpha\mathcal E(c)/(2Uc^2)$. In the family of crossover constants, $\mathcal E(c)=c^2+c+o(c)$ as $c\to\infty$, recovering the instantaneous coefficient in that limit. The cubic constant is the small-$c$ limit of $\mathcal E(c)$.

## A full-waveform lower bound

Fix a finite scaled horizon $M$ and give an oracle the physical sign, response state, and delayed-count prefix at the start of the last $\eta M$ of a bin, and all immediate flips in the bin. The final-window delayed flips are fresh Poisson events; the reported total contains none of them. The oracle can use the measured waveform in the window together with the earlier record.

For backward scaled time $z$, write
$$
 x_\varepsilon(z)=c_\varepsilon\sqrt U\,[Y_1-Y_{1-\eta z}],\qquad
 (B_c x)(z)=x(z)-c\int_0^z e^{-c(z-v)}x(v)\,dv .
 \tag{3}
$$
The second formula is the continuous path version of $\int_0^z e^{-c(z-v)}dx(v)$, with $x(0)=0$. A single inserted delayed flip at backward time $z$ changes the forcing sign from that point to the boundary. In the Gaussian likelihood difference, transpose the response convolution against the observed waveform. Its linear term equals
$$
 -2\int_0^z S(1-\eta v)\,(B_{c_\varepsilon}x_\varepsilon)(v)\,dv
$$
when the inserted path is compared to the original path of sign $S$. The quadratic drift correction has magnitude at most $U\eta z/2$, since the response states are bounded by one. The transposed formula follows from the exponential kernel for the response and integration by parts in the observation, so it defines the candidate likelihood ratios on the same continuous record. It also gives a uniform bound for paths with arbitrary immediate flips.

Put $q=|B_{c_\varepsilon}x_\varepsilon|$ on $[0,M]$ and $F(z)=\int_0^z q$. Inserting a delayed event at $z$ has likelihood ratio between $\exp[-2F(z)-U\eta z/2]$ and $\exp[2F(z)+U\eta z/2]$. These bounds multiply for several insertions. The zero-flip path supports one parity, and exactly one new flip supports the other with weight at least $\varepsilon\int_0^M\exp(-2F-U\eta z/2)dz$ times the zero-flip likelihood. The total weight relative to that likelihood is bounded by the exponential of $\varepsilon\int_0^M\exp(2F+U\eta z/2)dz$. Thus, on bounded observation paths, an oracle posterior error at most $(1+\xi)\varepsilon$ requires
$$
 \int_0^M e^{-2F(z)}\,dz \le 1+\xi+o(1).
$$
The Poisson insertion comparison uses no model of a decoder or stopping rule.

Under the physical law, $x_\varepsilon$ is Brownian motion of variance parameter $U\eta c_\varepsilon^2$ plus a path bounded in sup norm by $c_\varepsilon U\eta M$. The latter tends to zero uniformly in the physical and earlier detector histories. The maps $B_{c_\varepsilon}$ converge to $B_c$ uniformly on bounded sets of continuous paths on $[0,M]$. Schilder's theorem bounds the probability of the confidence event by the minimum of $\int_0^M (x')^2$ on the resulting constraint, at logarithmic speed $(2U\eta c_\varepsilon^2)^{-1}$. One can first restrict to a fixed sup-norm ball, with its complement controlled by Brownian reflection, then enlarge the ball. The uniform drift bound and continuity of (3) permit the same estimate conditional on the history before the bin. [Schilder, small-noise Wiener path asymptotics](https://research.ibm.com/publications/some-asymptotic-formulas-for-wiener-integrals).

For a finite-energy $x$, the transformed derivative variable $v=B_c x$ satisfies $v'+cv=x'$ and $v(0)=0$. Replacing $v$ by $|v|$ preserves $\int(v'+cv)^2$ and gives the shape $q$. Conversely any such nonnegative $q$ comes from the path with derivative $q'+cq$. This yields exactly the finite-prefix version of (2) with $J_M\le1+\xi$.

A stopping rule of mean error at most $\varepsilon$ selects a bin with oracle posterior error at most $(1+\xi)\varepsilon$ with probability at least $\xi/(1+\xi)$. The probability of selecting a bin with this confidence is at most its uniform one-bin probability times the mean wait, since reaching a bin is decided before it starts. Let $\xi\downarrow0$ and then $M\to\infty$. The prefix minima increase to the infinite minimum: on each compact interval bounded energy gives compactness using $q(0)=0$ and $\int(q'+cq)^2=\int(q'^2+c^2q^2)+c q(M)^2$. A diagonal limit satisfies every prefix constraint and has total energy no larger than the limit of the prefix costs. This proves the lower bound in (1).

## A weighted terminal measurement attains the bound

The infimum in (2) can be approached by nonnegative shapes with $q(0)=0$, a strict constraint $J(q)<1$, and a tail asymptotic to $1/z$. To see this, scale a feasible shape slightly upward first to create slack and truncate it at a distant point of accumulated weight $v$. For $c>0$, the square-integrable $H^1$ shape tends to zero, so it can be brought to zero over a unit ramp with negligible cost. Attach a logarithmic tail, ramping its initial slope in a fixed interval, with length scale $e^v$. Its energy and mass both vanish as $v$ grows. For $c=0$, bring the truncated value down to $p=e^{-v/2}$ over a sufficiently long linear ramp. Its derivative energy can be made arbitrarily small, while its mass is bounded by $e^{-2v}/(2p)$ if its slope stays at least $p$. If the truncated value is already below $p$, increase it to $p$ over a unit interval. Append the logarithmic tail $p/(1+pz)$ from there, whose derivative energy and mass vanish. This also shows that restricting to square-integrable trial shapes does not change $\mathcal E(0)$.

Within a fixed terminal window choose the weight $f_\varepsilon(s)=\eta^{-1}q(s/\eta)\chi(s)$ in backward physical time $s$, with a smooth cutoff $\chi$ equal to one near zero. Weight the measured current by $g=f_\varepsilon+\lambda^{-1}f_\varepsilon'$. Since $f_\varepsilon$ vanishes at both endpoints, the response equation and integration by parts give the same mean as weighting the true instantaneous sign by $f_\varepsilon$. The variance satisfies
$$
 V_\varepsilon=\int g^2\,ds
       \sim \frac{\int(q'+cq)^2\,dz}{\eta c_\varepsilon^2}.
$$
The derivative of the fixed cutoff is negligible at this scale. No assertion of instantaneous signal recovery from a noiselessly measured response is needed; this construction takes the noise cost of the inverse weight into account.

Use the [one-edge trigger](selector-driven-pointer-delay-buffer-sharp-calibration.md#a-one-edge-trigger-reaches-the-coefficient) on even bins with zero reported count, with threshold equal to the maximally aligned mean plus $V_\varepsilon/\sqrt U$. The starting sign is learned from earlier bins. A fixed weight vanishing at the bin edges and its lag-compensated version produce independent even-bin parity-corrected observations with positive mean along the sign reference. Their Gaussian variance is $O(1+\lambda^{-2})$, so $O((1+\lambda^{-2})\log(1/\varepsilon))$ training bins suffice for error $O(\varepsilon^2)$. The logarithm of that training time is negligible on the scale in (1), even for response rates tending to zero.

For a wrong terminal sign the first reverse flip at $s=\eta z$ adds mismatch $\int_0^z q(v)\,dv$. The normalized Gaussian tail is asymptotically penalized by its exponential with factor $-2$. Conditional on that reverse flip, moving it to the boundary gives a matched path with a fresh later Poisson clock. Its matched acceptance factor is the same as the one in the denominator. The logarithmic tail bounds the rescaled wrong-sign integral by a multiple of $(1+z)^{-2}$, and the no-flip wrong orientation is smaller than order $\varepsilon$. Thus the accepted parity error is asymptotic to $\varepsilon J(q)$ and the log wait to $V_\varepsilon/(2U)$. The slack in $J$ absorbs reference training errors. Letting the energy approach (2) proves the upper bound in (1). [NIST DLMF, Gaussian tail asymptotics](https://dlmf.nist.gov/7.12.E1).

## The two ends of the crossover

For $c\downarrow0$, $\mathcal E(c)\downarrow\mathcal E(0)$. The lower inequality follows by dropping $c^2\int q^2$. For the upper one, use square-integrable near-minimizers of the derivative-only problem and then take $c$ small. Its constant is strictly positive: $q(0)=0$ and $\int q'^2=D$ imply $q(z)\le\sqrt{Dz}$, so $J(q)\ge\int\exp[-(4/3)\sqrt D\,z^{3/2}]\,dz$. The constraint bounds $D$ away from zero.

For $c\to\infty$, an optimizer can take $J=1$: otherwise the spatially rescaled shape $q_a(z)=a q(az)$ for $a=J(q)<1$ reduces the energy and normalizes the mass. Set $F=\int_0^z q$ and $v=q-e^{-F}$. The active constraint gives
$$
 \mathcal E(c)-c^2=\inf\left\{\int(q')^2+c^2\int v^2:\ J=1\right\},
 \qquad v(0)=-1,\quad v(\infty)=0 .
$$
On contenders with energy $O(c^2)$, $\|q e^{-F}\|_2=O(1)$, and $v'=q'+q e^{-F}$. Consequently $\int q'^2\ge(1-\zeta)\int v'^2-O(1/\zeta)$ for $0<\zeta<1$. Using $2\int|v'v|\ge1$ and then $\zeta=c^{-1/2}$ gives a lower excess of $c-o(c)$. For the upper bound start from $q(z)=(1-e^{-cz})/(1+z)$ and apply the spatial rescaling with $a=J=1+O(1/c)$. For this shape $v$ differs from $-e^{-caz}$ by $O(c^{-1})$ in $L^2$, while $q'$ differs from $a^2 c e^{-caz}$ by $O(1)$ in $L^2$. The two excess-energy terms are each $c/2+o(c)$. This proves $\mathcal E(c)=c^2+c+o(c)$.

## Numerical check

The convex problem was evaluated using a finite prefix of length $R$. For tail mass $J_{\rm tail}$, Cauchy–Schwarz gives $D_{\rm tail}J_{\rm tail}\ge c^2 e^{-2F(R)}$ for the symmetric energy $D=\int(q'^2+c^2q^2)$. A positive multiplier $\rho$ therefore gives a prefix lower bound by minimizing $D_{\rm prefix}+\rho(J_{\rm prefix}-1)+2c\sqrt{\rho}\,e^{-F(R)}$. Tangent bounds for both exponential terms reduce its dual evaluation to a linear second-order problem. Feasible upper shapes append a logarithmic tail for $c>0$, or a slow ramp and logarithmic tail for $c=0$, and normalize $J$ to one. The reported numerical ranges allow for the changes under prefix and grid refinement.

| $c$ | Lower estimate | Feasible upper estimate |
| ---: | ---: | ---: |
| $0$ | $0.63261262$ | $0.63261265$ |
| $0.25$ | $0.87478786$ | $0.87478891$ |
| $0.5$ | $1.26170751$ | $1.26170875$ |
| $1$ | $2.46031360$ | $2.46031496$ |
| $2$ | $6.41800660$ | $6.41800793$ |
| $4$ | $20.38674388$ | $20.38674519$ |
| $8$ | $72.36510324$ | $72.36510454$ |

For example, with $c=1$, the log-wait coefficient is about $2.46031$ times the instantaneous detector coefficient. At fixed one-stage response rate, the resulting sharp cubic coefficient is smaller than the coefficient of the particular trial weight in the earlier response-lag calculation. The estimates above check the variational constants; the all-decoder lower bound uses the small-noise path estimate.
