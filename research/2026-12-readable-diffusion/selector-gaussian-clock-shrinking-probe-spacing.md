# How fast four clock probes must move closer

For a four-probe momentum test, the last two spacings that minimize the excess noise scale as $M^{-1/6}$, where $M$ is the phase-kick budget. A spacing floor at this scale changes the exact first correction only when it exceeds the preferred spacing. A floor that shrinks more slowly gives a leading correction of four times the spacing. This resolves the joint limit of a large phase budget and a shrinking spacing for schedules with up to four probes.

This extends the [fixed-spacing limit](selector-gaussian-clock-minimum-probe-spacing.md) and [four-probe construction](selector-gaussian-clock-large-kick-four-probes.md) for the continuum question in [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). Use the same independent, phase-shaped Gaussian position instruments with free drift. The normalization sets the drift span and the target momentum displacement to one. The Gaussian position instrument and imprecision–kick correlations are established. [Caves and Milburn](https://doi.org/10.1103/PhysRevA.36.5543), [Khalili](https://arxiv.org/abs/gr-qc/0607028).

## 1. The crossover

Fix total readout strength $B>0$. Write $V_4(B,M,\Delta)$ for the lowest noise variance in the harmonic transfer among at most four probes with phase budget $M$ and minimum spacing $\Delta$. Put
$$
 s=M^{-1/6},\qquad d_* = 2^{1/6}\sqrt{3/B},
       \qquad A_B=2\sqrt{2}(3/B)^{3/2}.
$$
For any $\Delta/s\to\rho$ with $0\le\rho<\infty$,
$$
 \lim_{M\to\infty}\frac{M V_4(B,M,\Delta)-1}{s}
   =4d+\frac{A_B}{d^2},\qquad d=\max\{d_*,\rho\}.
                                                               \tag{1}
$$
The unrestricted first correction is $6d_*s$. An attaining schedule has its last two spacings both asymptotic to $ds$. Its last three probe strengths tend to $B/3$, while the initial strength tends to zero. If $\Delta\to0$ and $\Delta/s\to\infty$, the corresponding law is
$$
 M V_4(B,M,\Delta) = 1+4\Delta+o(\Delta).
                                                               \tag{2}
$$
Thus a spacing floor smaller than the preferred $d_*s$ preserves the unrestricted correction. These are bounds for at most four probes. The [five-probe crossover](selector-gaussian-clock-five-probe-crossover.md) shows how a fifth probe improves the order of the correction.

## 2. The scales forced by a nearly optimal record

Use the strengths $b_i$, phases $c_i$, harmonic weights $k_i$ and tails $m_i=\sum_{j>i}(t_j-t_i)k_j$ of the [finite-kick model](selector-gaussian-clock-finite-kick-budget.md#1-two-resource-budgets-and-a-universal-lower-bound). Stretch the schedule to use the full interval. This preserves the moments, increases spacings, and reduces or preserves the cost as in the fixed-spacing proof. The strength and phase constraints are $\sum_i b_i=B$ and $\sum_i c_i^2/b_i\le M$. Write
$$
 e_i=k_i-c_i m_i,\qquad
 A_i=\sqrt{M/b_i}\,e_i,\quad
 W_i=\sqrt{M b_i}\,m_i/2,\quad
 Z_i=c_i/\sqrt{M b_i}.
$$
Thus $MV=\sum_i(A_i^2+W_i^2)$ and $k_i=\sqrt{b_i/M}A_i+2Z_i W_i$. Let $\epsilon=(M+B/4)V-1\ge0$ and $E=\epsilon+1/M$. Cauchy–Schwarz gives $\sum|k_i|\le2\sqrt{1+\epsilon}$. The unit moment also implies $\sum|k_i|\ge2$. More precisely the normalized positive mass $K_+=\frac12\sum|k_i|$ satisfies
$$
 K_+-1=\sum_{k_i>0}(1-t_i)k_i+\sum_{k_i<0}t_i|k_i|
           =O(\epsilon).
                                                               \tag{3}
$$
This measures how far the positive and negative weights lie from their respective endpoints.

Let $s_i$ be the sign of $k_i$, with either sign used when it vanishes. The inner product of the concatenated vector $(A_i,W_i)$ with $(s_i\sqrt{b_i/(4M)},s_i Z_i)$ is $\sum|k_i|/2\ge1$. Their squared norms are bounded by $1+\epsilon$ and $1+B/(4M)$. Their squared difference is therefore $O_B(E)$. This gives
$$
 e_i=O_B(\sqrt{E/M}),\qquad
 f_i:=Z_i^2=O_B(|k_i|+E).
                                                               \tag{4}
$$
For the latter estimate, substitute $W_i=s_i Z_i+O_B(\sqrt E)$ in $k_i$ and absorb the term of order $\sqrt{E f_i}$.

The final tail vanishes, so $k_T=O_B(\sqrt{E/M})$. If $k_p$ is the penultimate weight and $d_p$ the gap from that probe to the last, its tail is $d_p k_T$. Bounds (4) and $|c_p|=\sqrt{M b_p f_p}$ imply
$$
 |k_p|\le O_B\!\left(d_p\sqrt{E(|k_p|+E)}
                         +\sqrt{E/M}\right).
$$
First use $d_p\le1$ to get $k_p=O_B(E)$. Thus a sequence with $\epsilon\to0$ needs four probes. With endpoints at $0,1$, the first interior weight $k_1$ must be positive and tend to one, by the unit moment and the small last two weights. Equation (3) now forces $1-t_1=O_B(E)$, and consequently
$$
 k_2=O_B(E^2+\sqrt{E/M}),\qquad k_3=O_B(\sqrt{E/M}),
 \qquad m_1=O_B(E^3+E^{3/2}/\sqrt M).
                                                               \tag{5}
$$
On the other hand $k_1-c_1m_1=o(1)$ and $|c_1|\le\sqrt{MB}$, so $|m_1|\gtrsim_B M^{-1/2}$. This forces $E\gtrsim_B M^{-1/6}$. The two spacings to the right of $t_1$ also imply $1-t_1\ge2\Delta$. These estimates give the two scales of the correction. The coefficient requires retaining the penultimate phase cost and the final imprecision simultaneously.

## 3. The sharp coefficient at the crossover

The attaining construction below shows $\epsilon=O_B(s)$ when $\Delta/s$ has a finite limit. For a sequence with that error, use (5) and pass to limiting scaled spacings and weights
$$
 (t_2-t_1)/s\to g,\qquad (1-t_2)/s\to d,\qquad
       k_2/s^2\to K,\qquad k_3/s^{7/2}\to J .
$$
Here $d,g\ge\rho$. The limits $g,K$ are nonzero because $m_1/s^3\to gK$ and $|c_1 m_1|\to1$ with $|c_1|\le\sqrt{MB}$. The near-equality relation used for (4) gives $f_0,f_1\to1/2$. Consequently, writing the limiting strengths as $b_1,b_2,b_T$,
$$
 b_1=\frac{2}{g^2K^2},\qquad
 \frac{f_2}{s}\longrightarrow \frac{K^2}{b_2 d^2 J^2}.
                                                               \tag{6}
$$
For the latter limit use $m_2=d s k_3$ with the actual scaled gap and $e_2=O_B(s^{7/2})=o(s^2)$. The boundedness of $f_2/s$ and $b_2$ forces $d,J,b_2$ to have nonzero limiting magnitudes. The bound on final imprecision then gives $b_T>0$ in the limit as well.

The first two weights have absolute value $1+(d+g)s+o(s)$. The contribution of their kicks is at least
$$
 \frac{(|c_0m_0|+|c_1m_1|)^2}{4(1-f_2)}
\quad\text{in }MV
$$
by Cauchy–Schwarz. Their residuals are negligible at order $s$. The last imprecision contributes $s J^2/b_T$, so the limiting slope of $MV-1$ is bounded below by
$$
 2(d+g)+\frac{K^2}{b_2 d^2 J^2}+\frac{J^2}{b_T}
     \ \ge\ 2(d+g)+\frac{2\sqrt2}{dg\sqrt{b_1b_2b_T}} .
$$
The inequality minimizes over $J^2$ and uses (6). The product is maximized by the equal strength split subject to total strength $B$. At fixed $d+g$, their product is largest for equal gaps. Minimizing $4d+A_B/d^2$ on $d\ge\rho$ gives (1).

For attainment use $d=g=\max(d_*,\Delta/s)$ at each budget, and strengths $b_1=b_2=B/3$. Set $k_2=K s^2$, $k_3=J s^{7/2}$ with $K=\sqrt{2/b_1}/g$, $J=\sqrt{K/d}$, and fix the first two weights by the moment constraints. Put $c_i=k_i/m_i$ for the first three probes and $c_T=0$. Then $f_1=1/2+O(s)$ and $f_2=O(s)$. Use the remaining phase fraction $f_0=1-f_1-f_2$ at the initial probe by choosing $b_0=c_0^2/(M f_0)$, and put the remaining strength into $b_T$. This satisfies both budgets, with $b_T\to B/3$. The first two phase fractions differ from their ideal equal split only at order $s$, which affects their summed variance at order $s^2$. The auxiliary kick $M b_2m_2^2/4$ is $O(s^3)$. These estimates make the lower coefficient attainable.

## 4. Larger shrinking spacings

For $\Delta/s\to\infty$ and $\Delta\to0$, choose the last two gaps equal to $\Delta$, keep $b_1=b_2=B/3$, and take
$$
 k_2=\frac{\sqrt{2/b_1}}{\Delta\sqrt M},\qquad
 k_3=\sqrt{\frac{k_2}{M\Delta}}.
$$
Use the same moment constraints, cancellation and phase allocation as above. Now $k_2,k_3=o(\Delta)$, the first two absolute weights are $1+2\Delta+o(\Delta)$, and the auxiliary phase cost and final imprecision in $MV$ are both $O(M^{-1/2}/\Delta^2)=o(\Delta)$. The resulting $MV$ is $1+4\Delta+o(\Delta)$. Conversely a sequence competing with this variance has $\epsilon=O(\Delta)$, hence $k_1\to1$ by (4). The geometric loss in (3) is at least $(1-t_1)k_1\ge2\Delta(1+o(1))$. The bound on total absolute weight then implies (2).

## 5. Independent checks

At $B=4$ the preferred scaled gap is $0.9720806486$. Direct minimization over two independent scaled gaps reproduced the constrained minima in (1). I separately evaluated the feasible chirped schedules at 60 decimal digits, checking both harmonic moments and both budgets. At $s=1/4096$ the values of $(MV-1)/s$ were $5.84174940$, $6.55238904$ and $8.48771472$ at spacing ratios $\rho=0.5,1.4,2$. Their limiting coefficients in (1) are $5.83248389$, $6.53730475$ and $8.45927933$.

In the larger-gap regime $\Delta=\sqrt{s}$, the computed ratios $(MV-1)/\Delta$ at $s=1/256,1/4096,1/65536$ were $7.04169623$, $4.48985293$ and $4.11238334$. This checks the approach to four with both budgets enforced. The rates and lower bounds follow from the analytic estimates above.
