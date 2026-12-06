# Five clock probes and the shrinking-spacing crossover

A fifth independent Gaussian probe lets a freely drifting clock approach the large-kick noise limit faster. At fixed total readout strength, the optimal excess in the scaled harmonic variance falls as $M^{-2/9}$. The four-probe excess falls as $M^{-1/6}$. A schedule that attains the five-probe bound has three late gaps of order $M^{-2/9}$, with an explicit crossover when the hardware imposes a minimum time between probes.

This extends the [four-probe crossover](selector-gaussian-clock-shrinking-probe-spacing.md) for the continuum question in [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). The measurement model is the same free drift with independent phase-shaped Gaussian position probes. The Gaussian measurement and the use of imprecision–kick correlations are established in [Caves and Milburn](https://doi.org/10.1103/PhysRevA.36.5543) and [Khalili](https://arxiv.org/abs/gr-qc/0607028). The finite-probe crossover below concerns this model with two fixed resource constraints.

## Crossover

Normalize the drift interval and the target momentum displacement to one. For ordered probe times $t_i$, use real harmonic weights $k_i$ with $\sum_i k_i=0$ and $\sum_i t_i k_i=1$. With strength $b_i>0$, phase $c_i$, and tail $m_i=\sum_{j>i}(t_j-t_i)k_j$, the added variance and budgets are
$$
 V=\sum_i\left[\frac{(k_i-c_i m_i)^2}{b_i}+\frac{b_i m_i^2}{4}\right],
 \qquad \sum_i b_i=B>0,\qquad \sum_i \frac{c_i^2}{b_i}\le M .
$$
Let $V_{\le 5}(B,M,\Delta)$ be the infimum over schedules with at most five probes and adjacent gaps at least $\Delta$. Set
$$
 s=M^{-2/9},\qquad A_B=3\,2^{1/3}(4/B)^{4/3},\qquad
 d_*=(A_B/3)^{1/3}=2^{1/9}(4/B)^{4/9}.
$$
If $\Delta/s\to\rho$ with $0\le\rho<\infty$, then
$$
 \lim_{M\to\infty}\frac{M V_{\le 5}(B,M,\Delta)-1}{s}
 =6d+\frac{A_B}{d^2},\qquad d=\max\{\rho,d_*\}.
 \tag{1}
$$
The unconstrained coefficient is $9d_*$. An attaining schedule has its last three gaps asymptotic to $ds$. Each of its last four strengths tends to $B/4$, and the initial strength tends to zero. Thus the minimum timing resolution affects the first correction only once its scaled value exceeds $d_*$. To achieve an excess of order $M^{-2/9}$ with at most five probes, the proof also forces $\Delta=O(M^{-2/9})$. At finite $B,M$, the vector bound below gives $V\ge 1/(M+B/4)$, so the momentum harmonic retains noise at every finite phase budget. The crossover quantifies the timing and phase resources needed to approach this noiseless harmonic in the specified Gaussian measurement model. The [continuum large-kick bound](selector-gaussian-clock-continuum-large-kick.md) extends the exponent to any fixed count and resolves the order when the count can grow.

## Scales forced by low variance

Stretch the probe times to span $[0,1]$. If the original span is $\ell$, the transformation multiplies $k_i,c_i$ by $\ell$, preserves $m_i$ and the two moments, increases the gaps, and reduces the phase cost and imprecision. Define
$$
 e_i=k_i-c_i m_i,\qquad f_i=\frac{c_i^2}{M b_i},\qquad
 \epsilon=(M+B/4)V-1,\qquad E=\epsilon+M^{-1}.
$$
Write $\sigma_i$ for the sign of $k_i$, using either sign when $k_i=0$. The concatenated vectors with entries
$$
 \left(\sqrt{M/b_i}\,e_i,\ \sqrt{M b_i}\,m_i/2\right),\qquad
 \left(\sigma_i\sqrt{b_i/(4M)},\ \sigma_i c_i/\sqrt{M b_i}\right)
$$
have squared norms $MV$ and at most $1+B/(4M)$, respectively. Their inner product is $\sum_i |k_i|/2$. Cauchy–Schwarz bounds this quantity by $\sqrt{1+\epsilon}$, and the unit moment bounds it below by $1$. The squared difference of the vectors is then $O_B(E)$. In particular $e_i=O_B(\sqrt{E/M})$. The second components give $\sqrt{M b_i}\,m_i/2=\sigma_i c_i/\sqrt{M b_i}+O_B(\sqrt E)$, so $|k_i|=2 f_i+O_B(\sqrt{f_i E}+\sqrt{E/M})$. Absorbing the square-root term gives $f_i=O_B(|k_i|+E)$. The positive mass $K_+=\sum_{k_i>0}k_i$ obeys
$$
 K_+-1=\sum_{k_i>0}(1-t_i)k_i+\sum_{k_i<0}t_i|k_i|=O_B(E).
 \tag{2}
$$

The attaining family below has $E=O_B(s)$ at finite $\rho$. For the lower bound it suffices to consider sequences with this property. The four-probe bound forces such sequences to use five probes, since $M^{-1/6}/s\to\infty$. Label their times $(0,t_1,t_2,t_3,1)$. Since $m_4=0$, $k_4=O(s^{11/4})$. At the third interior time, $m_3=(1-t_3)k_4$ gives
$$
 |k_3|\le C(1-t_3)\sqrt{s(|k_3|+s)}+C s^{11/4}.
$$
This yields $k_3=O(s)$ and then $k_3=O(s(1-t_3)+s^{11/4})$.

The second interior weight tends to zero. If $k_2$ stays positive and bounded away from zero along a subsequence, (2) gives $1-t_2=O(s)$. Then $k_3=O(s^2)$, $m_2=O(s^3)$, and $c_2m_2=O(s^{3/4})$ by $|c_2|\le\sqrt{MB}$. This contradicts the bound on $e_2$. If $k_2$ stays negative and bounded away from zero, the unit moment gives $t_1 k_1\ge 1-o(1)$. The bounded weights then force $t_2\ge t_1$ bounded away from zero, which violates (2). The moment and the bound on the absolute weights now give $k_1\to1$ and $k_0\to-1$. Equation (2) gives $1-t_1=O(s)$, so $k_3=O(s^2)$ and $m_2=O(s^3)$ along the whole sequence. Using the refined bound on $f_2$ gives
$$
 |k_2|\le C s^{3/4}\sqrt{|k_2|+s}+C s^{11/4},
 \qquad k_2=O(s^{5/4}).
 \tag{3}
$$

## Coefficient and attainability

Pass to subsequential limits of the scaled gaps and weights,
$$
 \frac{(t_2-t_1,\ t_3-t_2,\ 1-t_3)}{s}\to(h,g,d),\qquad
 \left(\frac{k_2}{s^{5/4}},\frac{k_3}{s^2},\frac{k_4}{s^{11/4}}\right)
 \to(K,L,J).
$$
The gap limits are at least $\rho$. The respective limits of $m_1/s^{9/4},m_2/s^3,m_3/s^{15/4}$ are $hK,gL,dJ$. Since $c_1m_1\to1$ and $|c_1|\le\sqrt{MB}$, $hK\ne0$. Near equality in the vector bound gives $f_0,f_1\to1/2$. Writing $b_i$ for the subsequent limiting strengths, this fixes $b_1=2/(h^2K^2)$. Equations (2)–(3) and the bound on $k_3$ give $f_2,f_3=O(s)$. The relations $k_2=c_2m_2+e_2$ and $k_3=c_3m_3+e_3$, divided by $s^{5/4}$ and $s^2$ respectively, force $gL\ne0$ and then $dJ\ne0$. Indeed both $s^{7/4}c_2$ and $s^{7/4}c_3$ are bounded, and each tends to zero if its strength tends to zero. This proves $b_2,b_3>0$ and gives
$$
 \frac{f_2}{s}\to \frac{K^2}{b_2g^2L^2},\qquad
 \frac{f_3}{s}\to \frac{L^2}{b_3d^2J^2}.
$$
The bound on the first component of the last probe gives $k_4^2/b_4=O(s/M)$, since the comparison vector there has squared first component at most $B/(4M)$. This forces $b_4>0$.

The auxiliary weights are $o(s)$. Both early weights have magnitude $1+(h+g+d)s+o(s)$ by the moment constraints. Their combined kick contribution in $MV$ is at least
$$
 \frac{(|c_0m_0|+|c_1m_1|)^2}{4(1-f_2-f_3)}
$$
by Cauchy–Schwarz and the phase budget. The early $e_i$ are $o(s)$, and the last imprecision contributes $s J^2/b_4+o(s)$ in $MV$. It follows that the first correction has coefficient at least
$$
 \begin{aligned}
 2(h+g+d)+\frac{K^2}{b_2g^2L^2}+\frac{L^2}{b_3d^2J^2}+\frac{J^2}{b_4}
 &\ge 2(h+g+d)+3\left(\frac{2}{h^2g^2d^2 b_1b_2b_3b_4}\right)^{1/3}.
 \end{aligned}
$$
The product of the four strengths is maximized at $B/4$ each. At fixed sum of the gaps their product is maximized by equal gaps, which also respect the spacing floor. Minimizing the resulting $6d+A_B/d^2$ over $d\ge\rho$ gives the coefficient in (1).

For attainment, use $h=g=d=\max\{\Delta/s,d_*\}$ at each budget and times $(0,1-(h+g+d)s,1-(g+d)s,1-ds,1)$. Choose $b_1=b_2=b_3=B/4$, and denote the target final strength by $\bar b=B/4$. Put
$$
 K=\frac{\sqrt{2/b_1}}{h},\quad
 P=\left(\frac{K^2}{b_2b_3\bar b\,g^2d^2}\right)^{1/3},\quad
 L=\frac{K}{g\sqrt{b_2P}},\quad J=\sqrt{\bar b P}.
$$
Use $k_2=K s^{5/4}$, $k_3=L s^2$, $k_4=J s^{11/4}$, and solve the moments for $k_0,k_1$. Set $c_i=k_i/m_i$ for $i=0,1,2,3$ and $c_4=0$. Then $f_1=1/2+O(s^{3/4})$, with $f_2/s$ and $f_3/s$ agreeing with $P$ up to $o(1)$. Choose $f_0=1-f_1-f_2-f_3$ by setting $b_0=c_0^2/(M f_0)$ and take $b_4=B-\sum_{i=0}^3 b_i$. Here $m_0=1$, $b_0=O(1/M)$ and $b_4\to\bar b$, so all strengths are positive at sufficiently large $M$. Both budgets hold with equality. The imbalance between $f_0$ and $f_1$ is $O(s^{3/4})$. Its variance penalty relative to an equal phase split at the same sum is quadratic, hence $o(s)$ in $MV$. The auxiliary kicks in $MV$ are $O(s^{3/2})$ and $O(s^3)$. The three terms in the arithmetic–geometric mean bound therefore each attain $P$ at first order, completing the upper bound.

## Independent checks

At $B=4$, the preferred scaled gap is $1.08005974$. Numerical minimization over three independent gaps reproduced the predicted equal-gap minimum for $\rho=0,0.6,1.6$. A separate 65-digit evaluation checked both moments, both budgets, and the feasible schedule variance. At $s=1/65536$, $(MV-1)/s$ was $9.67593226$ for $\rho=0$ and $0.6$, and $11.05655192$ for $\rho=1.6$. The limiting coefficients in (1) are $9.72053765$ and $11.07646998$, respectively. The matching analytic bounds determine the limit.
