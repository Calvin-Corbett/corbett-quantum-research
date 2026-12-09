# The optimal sampled-homodyne calibration crossover

The [sampling-resolution result](selector-driven-pointer-delay-buffer-sampling-resolution.md) gave the sharp waiting rate for a fixed grid and the cost of one weighted trigger near the crossover. At the crossover, the optimum over all causal rules is a convex variational problem on the sample grid. A scalar weighted trigger reaches that optimum, including against nonlinear filters and general stopping rules.

## Result

Use the same diagonal qubit and one-bin report delay. The true immediate and delayed flip clocks have means $\nu$ and $\alpha>0$ per bin. The observed count is $K_i=J_i+H_{i-1}$. At the end of a bin the preparation decision estimates the parity of $H_i$ using only data available then. In units of one bin, the homodyne output is $dR_t=\sqrt U\,S_t\,dt+dW_t$, with fixed $0<U<\infty$. The detector keeps the integrals on a uniform grid of width $\Delta$ aligned with the bin boundary. This is a sampling operation on the Gaussian readout of the diagonal instrument. [Ng and Tsang, Gaussian continuous qubit readout](https://arxiv.org/abs/1405.7262).

Let $W_*(\varepsilon,\Delta)$ denote the optimal mean wait in bins at parity error at most $\varepsilon$. Suppose
$$
 \kappa_\varepsilon=\alpha\Delta/\varepsilon\longrightarrow\kappa\in(0,\infty).
$$
For continuous $F$ that are linear between the grid points $j\kappa$, nondecreasing, and satisfy $F(0)=0$, define
$$
 \mathcal D_\kappa=\min_F
   \left\{\int_0^\infty (F'(z))^2\,dz:
                         \int_0^\infty e^{-2F(z)}\,dz\le1\right\}.
 \tag{1}
$$
Then
$$
 \lim_{\varepsilon\downarrow0}
       \varepsilon\log W_*(\varepsilon,\Delta)
       =\frac{\alpha}{2U}\mathcal D_\kappa .
 \tag{2}
$$
In particular, any fixed positive ratio $\kappa$ gives a strictly larger constant than the full-waveform value $\alpha/(2U)$. The limits of the optimum are
$$
 \mathcal D_\kappa=1+\kappa^2/36+o(\kappa^2)\quad(\kappa\downarrow0),
 \qquad
 \mathcal D_\kappa\sim\kappa/4\quad(\kappa\to\infty).
 \tag{3}
$$
The large-grid constant agrees with the [fixed terminal-cell law](selector-driven-pointer-delay-buffer-sampling-resolution.md#results).

## Why a general sampled decoder pays this cost

Fix an integer $M$ and use only the last $M$ sample cells for a lower bound on the information cost. For the bound, give the decoder the full immediate flip schedule in the bin, the sign at the start of these cells and the delayed-count prefix before them. It can still use all the earlier observations. Under this oracle conditioning, delayed flips in the last $M$ cells are a fresh Poisson process of rate $\alpha$ and do not enter the reported count.

Number the last cells backwards from the boundary. Write $Y_j$ for their normalized occupation averages, with independent Gaussian errors of variance $1/(U\Delta)$. For fixed values $y_j$, inserting an extra delayed flip at distance $s$ from the boundary changes the mean of each affected average by at most twice the affected fraction of the cell. The log likelihood derivative with respect to that mean has magnitude at most $U\Delta(|y_j|+1)$. Thus the insertion changes the likelihood by a factor between $e^{-2F(z)}$ and $e^{2F(z)}$, where
$$
 z=\frac{\alpha s}{\varepsilon},\qquad
 F'(z)=\frac{U\varepsilon}{\alpha}(|y_j|+1)
 \quad\text{in cell }j,\qquad F(0)=0.
$$
These bounds can be multiplied for several insertions. The zero-flip likelihood supports one parity. The one-flip likelihood supports the other and is at least $\varepsilon\int_0^{M\kappa_\varepsilon}e^{-2F}\,dz$ times as large. The total likelihood of all counts is at most $\exp(\varepsilon\int_0^{M\kappa_\varepsilon}e^{2F}\,dz)$ times the zero-flip likelihood. The Poisson series gives both comparisons. For small $\varepsilon$ the one-flip lower-bound factor is at most $\varepsilon M\kappa_\varepsilon<1$, so the oracle posterior error is at least
$$
 \varepsilon J_M(F)\exp\left[-\varepsilon
                  \int_0^{M\kappa_\varepsilon}e^{2F(z)}\,dz\right],
 \qquad J_M(F)=\int_0^{M\kappa_\varepsilon}e^{-2F(z)}\,dz .
 \tag{4}
$$

On bounded $D_M(F)=\int_0^{M\kappa_\varepsilon}(F')^2\,dz$, $F$ is bounded on this fixed scaled prefix by Cauchy–Schwarz. The exponential correction in (4) tends to one uniformly there. Thus an oracle error at most $(1+\xi)\varepsilon$ requires $D_M$ at least the finite-prefix minimum of (1) with $J_M\le1+\xi$, up to $o(1)$. This follows by taking a convergent subsequence of bounded slopes for the fixed number of cells. Unbounded energy cannot improve that minimum.

Let $G$ be the vector of standard Gaussian noises in the $M$ cells. Whatever the physical sign path, the true averages lie in $[-1,1]$, so the energy of the observed profile obeys
$$
 \sqrt{D_M(F)}
 \le \sqrt{\frac{U\varepsilon}{\alpha}}\,
                \big(\|G\|_2+2\sqrt{U\Delta M}\big).
$$
The dimension $M$ is fixed before taking the small-error limit. Thus energy at least $d>0$ has one-bin probability at most $\exp[-(\alpha d/(2U)+o(1))/\varepsilon]$ by the Gaussian norm tail, uniformly over the history before the bin. This estimate uses only finitely many cells, so unrelated Gaussian energy earlier in a long sampled record cannot lower the bound.

Any causal rule of average error at most $\varepsilon$ must select a bin of oracle error at most $(1+\xi)\varepsilon$ with probability at least $\xi/(1+\xi)$. Its chance of doing so is bounded by its mean wait times the one-bin confidence probability, by predictability of reaching a bin. It follows that the logarithmic waiting constant is at least $\alpha/(2U)$ times the finite-prefix minimum with constraint $1+\xi$. Let $\xi\downarrow0$ and then $M\to\infty$. The finite-prefix constraints are continuous under bounded slopes, and their minima increase to $\mathcal D_\kappa$: a diagonal limit of the prefix optimizers has bounded total energy and satisfies every prefix constraint, hence the infinite constraint by monotone convergence. A sampled logarithm gives a finite-energy feasible candidate, so this compactness also gives existence in (1).

## Attaining the optimum with a weighted analog sum

A near-minimizer can be chosen with $J=\int e^{-2F}<1$ and a logarithmic tail. First raise the slopes of an optimizer by a factor slightly above one to create slack. At a sufficiently late grid point $z_M$ replace the rest by the grid interpolant of
$$
 F_M+\log(1+(z-z_M)/L),\qquad
 F_M=F(z_M),\qquad L=e^{F_M}.
$$
The replacement tail has energy at most $1/L$ by averaging the derivative on each cell. Its $J$ cost is at most $e^{-2F_M}(L+\kappa)$ using left-endpoint sums. Both tend to zero with $M$, so this regularization preserves the slack and can approach $\mathcal D_\kappa$ arbitrarily closely.

In a fixed terminal window of a tested bin, apply the step weight $f_\varepsilon(s)=(\alpha/\varepsilon)F'(\alpha s/\varepsilon)$, where $s$ is the distance from the right boundary, truncating to full cells. If the actual scaled mesh is $\kappa_\varepsilon$, map its nodes to those of $F$ by the factor $\kappa/\kappa_\varepsilon$. The weight variance is then asymptotic to $\alpha D/\varepsilon$. Prepare a sign reference from the earlier bins as in the [sharp waveform calibration](selector-driven-pointer-delay-buffer-sharp-calibration.md#a-sign-reference-from-detections-before-the-trigger), with error of order $\varepsilon^2$. On disjoint even-bin trials with $K_i=0$, accept a large absolute weighted integral using the [one-edge threshold](selector-driven-pointer-delay-buffer-sharp-calibration.md#a-one-edge-trigger-reaches-the-coefficient): its maximally aligned mean plus its variance divided by $\sqrt U$. Report parity from its sign and the sign reference.

For each fixed path, normalized Gaussian tail probabilities are bounded by the exponential of minus twice the extra weighted mismatch. In the matched orientation that mismatch converges to the one for the terminal kernel $1/s$, because the chosen logarithmic tail has derivative asymptotic to $1/z$. This gives a positive limiting matched acceptance factor. For the wrong orientation the nearest flip at $s=(\varepsilon/\alpha)z$ contributes the extra primitive $F(z)$. After moving this flip to the boundary, the remaining matched acceptance has the same positive limit factor. Integration over the first reversed flip gives wrong acceptance divided by total acceptance asymptotic to $\varepsilon J$. The logarithmic tail dominates the rescaled flip integral by a constant times $(1+z)^{-2}$; the no-flip wrong-sign term is smaller order. This is the terminal likelihood calculation for the selected step weights. The Gaussian tail of the gate gives $\varepsilon\log W\to\alpha D/(2U)$. Because $J<1$ and the reference error is negligible, the rule meets the target for small enough $\varepsilon$. Approaching the variational minimum proves the upper bound in (2). [NIST DLMF, complementary error function asymptotics](https://dlmf.nist.gov/7.12.E1).

## Fine and coarse meshes

The constraint $J=1$ is active at the minimum. If there were slack, one could reduce a positive cell slope a little and shift the entire later primitive down by the same finite change, decreasing energy while keeping the constraint feasible. For an active constraint,
$$
 D-1=\int_0^\infty (F'-e^{-F})^2\,dz
$$
because $\int_0^\infty F'e^{-F}=1$. Equality requires $F=\log(1+z)$, which is unavailable on any positive mesh.

For small $\kappa$, interpolate $\log(1+qz)$ on the grid and choose $q$ to give $J=1$. For the interpolated unit-scale log on mesh $\rho$, direct cell expansions give $D=1-\rho^2/36+o(\rho^2)$ and $J=1+\rho^2/18+o(\rho^2)$. The first correction is the loss of derivative variance inside the cells, and the second follows by integrating the local interpolation error of the log against twice its squared inverse. Specifically the variance term has coefficient $\int_0^\infty(1+z)^{-4}dz/12=1/36$, and the interpolation error term has coefficient $\int_0^\infty(1+z)^{-4}dz/6=1/18$. The tails are controlled by the same integrable derivative powers. Taking $\rho=q\kappa$ gives $q=1+\kappa^2/18+o(\kappa^2)$ and the upper coefficient in (3).

For the lower coefficient, view the energy defect $D-1$ as the squared approximation error of the cellwise-constant slope to $e^{-F}$. It is at least the sum of the within-cell variances of $e^{-F}$. The upper construction forces $F'-e^{-F}\to0$ in $L^2$ along optimizing shapes. On every compact interval, Grönwall's inequality then yields uniform convergence to $\log(1+z)$ and local $L^2$ convergence of the slopes to $(1+z)^{-1}$. Within a cell of slope $s$, the integrated variance is $\kappa^3 s^2 e^{-2F_{\rm left}}(1+o(1))/12$. This expansion is uniform because each cell increment satisfies $\kappa s\le\sqrt{\kappa D}$. Summing on compacts and then increasing the interval gives the lower coefficient $1/36$.

For large $\kappa$, the first cell alone requires $\kappa(1-e^{-2d})/(2d)\le1$ for its increment $d$. Hence $d\ge(1-o(1))\kappa/2$ and $D\ge(1-o(1))\kappa/4$. Conversely take first slope $1/2+e^{-\kappa/4}$ and append the logarithmic tail described above. The remaining $J$ cost is smaller than the first-cell slack, and the tail energy tends to zero. This gives the matching large-mesh rate.

## Checks

The minimization can be bracketed numerically using a finite prefix. At its last node $F_M$, any tail satisfies $D_{\rm tail}J_{\rm tail}\ge e^{-2F_M}$ by Cauchy–Schwarz. For any positive multiplier $\lambda$, add $2\sqrt\lambda e^{-F_M}$ to the prefix Lagrangian $D_M+\lambda(J_M-1)$ to get a lower bound after minimization. In cell increments the objective is strongly convex from $D_M=\sum d_j^2/\kappa$. A trial vector with gradient residual $r$ gives a lower bound by subtracting $\kappa\|r\|^2/4$ from its objective. An upper bound follows by appending an interpolated logarithmic tail of length scale $L$. Its $J$ cost is bounded by $e^{-2F_M}L\exp[\kappa^2/(4L^2)]$ by the interpolation bound for the log. Slightly scaling the prefix up makes this candidate strictly feasible.

| Scaled mesh $\kappa$ | Numerical lower bound | Numerical upper bound |
| ---: | ---: | ---: |
| $0.1$ | $1.00027744$ | $1.00027775$ |
| $0.25$ | $1.00172456$ | $1.00172557$ |
| $1$ | $1.02579911$ | $1.02579915$ |
| $2$ | $1.09308412$ | $1.09308427$ |
| $4$ | $1.32187863$ | $1.32187865$ |
| $8$ | $2.07003999$ | $2.07004003$ |
| $16$ | $4.00189514$ | $4.00189515$ |

These are bounds evaluated numerically from the gradient residuals and feasible continuations using 96 or 192 cells. At $\kappa=4$, the simpler calibrated reciprocal weight has energy $1.33523$. An independent sorted-Poisson-path calculation used the optimized weight with a 12-cell prefix and a log tail, and evaluated the conditional Gaussian gate tails. For $\alpha=0.55$, $\nu=0.4$, $U=3$, and 64, 256 and 1024 cells per bin, the target error times log waiting time was $0.13095$, $0.12399$ and $0.12197$. The prediction for that weight was $0.12117$. The simulated conditional parity errors were $0.002076$, $0.000518$ and $0.000129$ against targets $0.002148$, $0.000537$ and $0.000134$.
