# How many time averages are needed for fast calibration?

The [uniform-grid crossover](selector-driven-pointer-delay-buffer-optimal-sampled-crossover.md) determines the best waiting rate at a prescribed uniform sample spacing. Most of those samples can be avoided by fixing a nonuniform grid in advance. The statement below counts rectangular averages, with one integral per disjoint interval. An analog instrument that directly records a nonconstant weighted integral has a different acquisition rule.

## Result

Use the same symmetric diagonal qubit with immediate and one-bin-delayed genuine flip means $\nu$ and $\alpha>0$. A preparation decision at the end of bin $i$ estimates the parity of $H_i$ using only observations through that bin. The reported count is $K_i=J_i+H_{i-1}$. In units of one bin the homodyne output is $dR_t=\sqrt U\,S_t\,dt+dW_t$ for fixed $0<U<\infty$. At each error target $\varepsilon$, use a deterministic partition into $M_\varepsilon$ intervals ending at the bin boundary. Retain their homodyne integrals. A decoder can use the entire sampled history. [Ng and Tsang, continuous Gaussian readout](https://arxiv.org/abs/1405.7262). Temporal weighting of sampled qubit records is also used in experimental multistate readout. [Khan et al., temporal postprocessing](https://arxiv.org/abs/2310.18519).

Let $\log^*x$ count natural logarithms until the argument first falls at or below one, and write $W_\varepsilon$ for the mean wait of a causal preparation rule with parity error at most $\varepsilon$. The sample budget has the following properties.

- A bounded inverse-error waiting coefficient, $\varepsilon\log W_\varepsilon=O(1)$, requires $M_\varepsilon\ge\log^*(1/\varepsilon)-O(1)$.
- For every fixed $\gamma>0$ a deterministic partition with at most $\log^*(1/\varepsilon)+C_\gamma$ samples attains $\limsup\varepsilon\log W_\varepsilon\le(1+\gamma)\alpha/(2U)$.
- Attaining the [full-waveform constant](selector-driven-pointer-delay-buffer-sharp-calibration.md), $\varepsilon\log W_\varepsilon\to\alpha/(2U)$, requires $M_\varepsilon-\log^*(1/\varepsilon)\to+\infty$. Any budget with this diverging surplus suffices, even if it diverges arbitrarily slowly.

The constant in the first statement can depend on the allowed waiting coefficient and on the fixed physical parameters. The count measures intervals per bin; the partition can depend on the target error, with its interval boundaries chosen before the readout run.

## Information near the final boundary

Work in backward scaled time $z=\alpha s/\varepsilon$, with $s$ the physical distance from the final boundary expressed as a fraction of the bin. Let $B=\log(1/\varepsilon)$ and examine the last scaled length $Z=B$ of each tested bin. For small $\varepsilon$ this interval fits in the bin. Give the observer all immediate flips and the true sign and delayed-count prefix before this terminal interval. Earlier recorded cells are also available. If the interval starts within a sampled cell, the decoder keeps that cell's original integral; the oracle reveals the physical prefix, while the noise of that integral has its full cell variance.

For a fixed observed vector of normalized cell averages $y_j$, form a nondecreasing primitive $F$ on $[0,Z]$ with $F(0)=0$ and cell slopes $(U\varepsilon/\alpha)(|y_j|+1)$. An inserted delayed flip alters the mean in any affected cell by at most twice the affected fraction of that cell. The Gaussian derivative in the mean therefore bounds the likelihood ratio for a flip at scaled distance $z$ between $e^{-2F(z)}$ and $e^{2F(z)}$. Products of those bounds apply to several flips. Summing the independent Poisson weights in the terminal interval, exactly as in the [multi-cell likelihood bound](selector-driven-pointer-delay-buffer-optimal-sampled-crossover.md#why-a-general-sampled-decoder-pays-this-cost), gives oracle posterior error at least
$$
 \varepsilon J\,\exp\left[-\varepsilon\int_0^Z e^{2F(z)}\,dz\right],
 \qquad
 J=\int_0^Z e^{-2F(z)}\,dz .
 \tag{1}
$$
Here the factor $\varepsilon J\le\varepsilon Z<1$ and the no-flip and single-flip contributions support opposite parities. The reported total depends on immediate and previous-bin delayed flips, so it supplies no count of the fresh delayed flips inside the terminal interval.

Write $D=\int_0^Z(F')^2\,dz$. On $D$ bounded, $F(z)\le\sqrt{DZ}$ and the exponential correction in (1) tends to one uniformly. If $G$ is the vector of standard Gaussian noises in the intersecting acquisition cells, their true means lie in $[-1,1]$ and
$$
 \sqrt D\le\sqrt{\frac{U\varepsilon}{\alpha}}\,
                  \big(\|G\|_2+2\sqrt{U\varepsilon Z/\alpha}\big).
 \tag{2}
$$
The intersected portion of a cell is at most its full length, which makes (2) valid for a partial starting cell. If $M_\varepsilon=o(1/\varepsilon)$, a chi-squared exponential-moment bound on $\|G\|_2^2$ makes the probability of $D\ge d$ at most $\exp[-(\alpha d/(2U)+o(1))/\varepsilon]$ for fixed $d>0$, uniformly over the history before a bin. For proving a lower bound of order $\log^*(1/\varepsilon)$ it is enough to consider such sample budgets.

For any rule of total error at most $\varepsilon$, an oracle posterior error at most $(1+\xi)\varepsilon$ occurs at the stopping bin with probability at least $\xi/(1+\xi)$. A rare per-bin energy event has probability of occurring at the stopping bin bounded by its uniform one-bin probability times the mean wait, since reaching a bin is decided before it begins. Thus if $\varepsilon\log W_\varepsilon$ is bounded, some stopped-bin profile has both $D\le D_0$ and $J\le J_0$, for constants independent of $\varepsilon$. If the waiting coefficient is at most the waveform constant, one can take $D\le1+o(1)$ and $J\le1+o(1)$ on such a profile. For the latter assertion first fix positive slacks in the energy threshold and Markov's inequality, let $\varepsilon$ decrease, and then decrease the slacks by a diagonal choice. These bounds apply after revealing the oracle information, so they apply to every decoder using the sampled record.

## Counting the intervals

On one linear piece of length $l$ with starting value $v$ and increment $d\ge0$, the contributions to energy and inverse-squared exponential mass are
$$
 D_{\rm cell}=d^2/l,\qquad
 J_{\rm cell}=e^{-2v}l\,\frac{1-e^{-2d}}{2d},
$$
where the last ratio is one at $d=0$. If total $D$ and $J$ are bounded, these imply $d\le C e^{2v}$ and $l\le C e^{4v}$ with a fixed constant. Indeed for $d\ge1$ their product bounds $d$ by a multiple of $e^{2v}$, and for $0\le d<1$ the interval-length bound follows directly from the mass. Starting at a bounded $v$, the primitive and the logarithm of the cumulative length can therefore grow by at most one exponential iteration per cell, up to an additive constant in the iteration count. For example, $A_j=1+v_j+\log(1+\sum_{k\le j}l_k)$ obeys $A_{j+1}\le C'e^{C'A_j}$. The recurrence is bounded by a fixed shift of the tower $T_{j+1}=e^{T_j}$ after rescaling $T_j$ by a fixed constant. Reaching $Z=\log(1/\varepsilon)$ requires at least $\log^*(1/\varepsilon)-O(1)$ cells. A partial cell at the end of the scaled interval changes the count by at most one.

For the sharp constant there must also be a growing number of fine cells near the terminal boundary. Indeed on the profile with $D,J\le1+o(1)$, $J\ge Ze^{-2F(Z)}$ gives $F(Z)\to\infty$. Then
$$
 \int_0^Z(F'-e^{-F})^2\,dz
     =D+J-2(1-e^{-F(Z)})\longrightarrow0 .
$$
On every fixed compact interval, integration and Grönwall's inequality give uniform convergence to $F(z)=\log(1+z)$. The number of cells meeting $[0,1]$ must grow: with a bounded number of intervals some subinterval has fixed positive width, and a linear function there cannot uniformly approximate the strictly concave log to arbitrarily small error. Apply the tower bound separately after $z=1$, where $F(1)$ is bounded. At least $\log^*(1/\varepsilon)-O(1)$ more intervals are needed to reach $Z$, with at most one cell counted in both parts. This proves that the surplus over $\log^*$ must diverge. A bounded-surplus subsequence would have $M_\varepsilon=O(\log^*(1/\varepsilon))$ and hence satisfy the dimension requirement for (2), so that case cannot evade the argument.

## A partition attaining the bounds

Fix an overhead allowance $\gamma>0$. Start near the boundary with a finite piecewise-linear interpolation of $\log(1+q z)$, where $q>1$ is close to one. On the infinite continuum log profile the energy is $q$ and $J=1/q$. Choose the prefix long enough, with a fine enough mesh, that its last value $v$ is large, its energy is below $1+\gamma/2$, and its $J$ is below one with slack. The number of prefix cells depends on $\gamma$, independently of $\varepsilon$.

After the prefix, at current value $v$ use slope $e^{-v}$ for an increment $d=e^{v/2}$, taking length $d e^v$. The new value is $v+e^{v/2}$. This cell adds energy $e^{-v/2}$ and $J$ at most $e^{-v}/2$. The sum of these tail costs can be made arbitrarily small by starting the continuation at a sufficiently large prefix value. Stop the continuation at $F_{\rm end}=T=(1/2+\zeta)\log(1/\varepsilon)$, with fixed $0<\zeta<1/2$, truncating the last cell as necessary. The recurrence reaches $T$ in at most $\log^*(1/\varepsilon)+O(1)$ continuation cells: once the value is at least four times a sufficiently large exponential-tower level, the next increment reaches four times the next level. All continuation cells use slopes at least $e^{-T}$, so the scaled support length is at most the fixed prefix length plus $T e^T$. Its physical length tends to zero after multiplication by $\varepsilon/\alpha$. One extra interval covers the rest of the bin. The finished profile has $D\le1+\gamma$ and $J<1$ with fixed slack.

Use the [trained sign reference and weighted terminal trigger](selector-driven-pointer-delay-buffer-sharp-calibration.md#a-one-edge-trigger-reaches-the-coefficient) with the physical weight $(\alpha/\varepsilon)F'(\alpha s/\varepsilon)$, constant on each retained interval. It has variance $\alpha D/\varepsilon$. With $K_i=0$, a matched trigger sees no flip in the shrinking weighted window with probability tending to one. If accepted with the wrong terminal sign, the nearest backward flip costs at least its cumulative weight $F(\alpha s/\varepsilon)$ in the oriented Gaussian-tail likelihood. Integrating its Poisson density, and including the possibility of no flip in the window, bounds the normalized wrong acceptance by
$$
 e^{-2T}+\varepsilon J .
$$
The first term is $o(\varepsilon)$, and the matched acceptance factor is bounded below by the probability of no flip in the shrinking window. The trained sign reference can have error $O(\varepsilon^2)$ using $O(\log(1/\varepsilon))$ ordinary bin averages formed by summing the samples. Thus the total error is at most $\varepsilon$ for small enough $\varepsilon$. The Gaussian gate threshold gives $\limsup\varepsilon\log W_\varepsilon\le\alpha D/(2U)$. [NIST DLMF, Gaussian tail asymptotics](https://dlmf.nist.gov/7.12.E1).

For any prescribed budget surplus tending to infinity, choose the overhead allowance $\gamma$ decreasing sufficiently slowly. Each fixed allowance costs only a fixed additional number of cells and works below a sufficiently small target error. A diagonal choice fits the given budget and attains the waveform constant.

## Checks

A worked partition takes prefix values spaced by $0.4$ up to $F=7.2$ on the curve $F(z)=\log(1+1.07z)$, then uses the continuation above with $\zeta=1/4$. Its prefix has 18 cells. At $B=\log(1/\varepsilon)=64,256,1024,10^6$, the constructed bin has 21 total samples and computed $D=1.08238219$, $J=0.95935849$ to the shown precision. At $B=10^{12}$ the construction uses 22 samples at essentially the same cost. These finite examples illustrate the length of the continuation cells; the iteration count is an asymptotic result.

An independent Poisson-path calculation evaluated conditional Gaussian tail probabilities for the same weights, with 240,000 ordered flip-time samples per nonzero count stratum in the weighted window. The parameters were $\alpha=0.55$, $\nu=0.4$, $U=3$. The error column is normalized by the target and assumes the sign reference is correct. The numerical examples check the gate and its approach to the asymptotic energy cost.

| Target $\varepsilon$ | Samples per bin | Error divided by target | $\varepsilon\log W$ | Energy coefficient $\alpha D/(2U)$ |
| ---: | ---: | ---: | ---: | ---: |
| $0.01$ | $10$ | $0.7708\pm0.0051$ | $0.13626$ | $0.09373$ |
| $0.002$ | $13$ | $0.9311\pm0.0106$ | $0.10583$ | $0.09587$ |
| $0.0004$ | $16$ | $0.9845\pm0.0206$ | $0.09881$ | $0.09651$ |
