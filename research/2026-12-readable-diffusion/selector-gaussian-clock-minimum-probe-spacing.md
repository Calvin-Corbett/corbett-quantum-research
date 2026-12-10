# The large-kick clock limit with a minimum probe spacing

A fixed minimum spacing between measurements raises the best large-kick coefficient of a momentum-only clock test. With room for four observations, the exact coefficient is the smaller of two expressions. One is realized by three probes with a finite late harmonic weight. The other is realized by four probes with two small late weights. No longer schedule can improve on these two choices at leading order.

This extends the [four-probe large-kick limit](selector-gaussian-clock-large-kick-four-probes.md) for the continuum question in [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). The model uses independent phase-shaped Gaussian position probes and free pointer drift. A spacing constraint is imposed between all successive probes. The Gaussian measurement model and the use of measurement–kick correlations are established. [Caves and Milburn](https://doi.org/10.1103/PhysRevA.36.5543), [Khalili](https://arxiv.org/abs/gr-qc/0607028).

## 1. Exact leading coefficient

Normalize the drift interval and target momentum displacement to one. Let $\Delta>0$ be the minimum probe spacing, as a fraction of the full interval. At times $t_i$ take strengths $b_i>0$, chirps $c_i$, and harmonic weights $k_i$ with
$$
 \sum_i b_i=B,\qquad \sum_i c_i^2/b_i\le M,\qquad
 \sum_i k_i=0,\qquad\sum_i t_i k_i=1 .
$$
The variance $V$ in the harmonic transfer $e^{-V/2}$ is
$$
 V=\sum_i\left[\frac{(k_i-c_i m_i)^2}{b_i}+\frac{b_i m_i^2}{4}\right],
 \qquad m_i=\sum_{j>i}(t_j-t_i)k_j .
$$
Write $V_\Delta(B,M)$ for the infimum. For $0<\Delta\le1/2$ define
$$
 C_3(B,\Delta)=\min_{\Delta\le y\le1-\Delta}
   \frac{(\tfrac12+\sqrt{\tfrac14+4/[B^2(1-y)^2]})^2}{y^2}.
$$
Then
$$
 \lim_{M\to\infty} M V_\Delta(B,M)=
 \begin{cases}
   \min\{C_3(B,\Delta),\ (1-2\Delta)^{-2}\}, &0<\Delta\le1/3,\\[2pt]
   C_3(B,\Delta), &1/3<\Delta\le1/2 .
 \end{cases}                                                  \tag{1}
$$
In the first case the two branches use three and four probes, respectively. At any fixed positive $B$ the four-probe branch wins for sufficiently small $\Delta$ and recovers coefficient one as $\Delta\downarrow0$. The [shrinking-spacing calculation](selector-gaussian-clock-shrinking-probe-spacing.md) resolves the first correction for four probes when both limits are taken together. For $1/2<\Delta\le1$, at most two probes fit and the variance itself tends to $1/B$. The final imprecision supplies that lower bound and two endpoint probes with an increasingly weak initial strength attain it by canceling the initial imprecision.

## 2. Lower bound for all schedules

One can stretch the probe times to use the full interval. Translating the first time leaves the harmonic moments unchanged. Dividing the translated times by their span and multiplying all $k_i,c_i$ by the span preserves $m_i$, reduces or preserves the imprecision and phase cost, and increases all spacings. Thus the first and last times can be taken as $0$ and $1$.

For a sequence with bounded $MV$, the fixed spacing bounds the number of probes. Pass to a subsequence of fixed count and convergent times, strengths, and harmonic weights. Boundedness of the weights follows from
$$
 \sum_i |k_i|\le\sqrt{(B+4M)V},
                                                               \tag{2}
$$
by Cauchy–Schwarz on the additive contributions to each $k_i$. This is the unweighted version of the [total-kick bound](selector-gaussian-clock-finite-kick-budget.md#1-two-resource-budgets-and-a-universal-lower-bound). The final weight satisfies $k_T=O(M^{-1/2})$ from its imprecision. A bounded-$MV$ sequence therefore needs at least three probes.

Let $y$ be the limiting penultimate time and $r$ its limiting weight. Let $x$ be the latest time preceding that probe, so $x\le y-\Delta\le1-2\Delta$. If $r=0$, all nonzero limiting weight is at times in $[0,x]$. The zero-sum and unit-moment constraints give $\sum |k_i|\ge 2/x$ in the limit. Then (2) gives $\liminf MV\ge1/x^2\ge(1-2\Delta)^{-2}$. This case needs at least four probes to have $x>0$.

If $r\ne0$, denote the limiting penultimate and final strengths by $b_p,b_T$. Both are positive. Indeed, the penultimate imprecision residual tends to zero and the penultimate tail is $(1-y)k_T$ in the limit of the times. With $|c_p|\le\sqrt{M b_p}$ and $|k_T|\le\sqrt{b_T V}$, their product could not have a nonzero limit if either strength vanished. Let $f_p$ be the limiting fraction $c_p^2/(M b_p)$ of the phase budget at the penultimate read. That read's kick and the final imprecision contribute at least
$$
 \frac{r^2}{f_p}\left(\frac14+
                   \frac{1}{(1-y)^2 b_p b_T}\right)
$$
to $\liminf MV$. This follows by using $c_p(1-t_p)k_T\to r$. For the earlier reads, $k_i-c_i m_i\to0$. Cauchy–Schwarz bounds their total scaled kick variance below by $(\sum_{\rm early}|k_i|)^2/[4(1-f_p)]$ using limiting weights. Since $b_p b_T\le B^2/4$, optimizing the phase split gives
$$
 \liminf MV\ \ge\
      \left[\frac12\sum_{\rm early}|k_i|+
                 A_y|r|\right]^2,\qquad
       A_y=\sqrt{\tfrac14+4/[B^2(1-y)^2]}.                     \tag{3}
$$

For the purpose of this bound, move any earlier limiting weight at $t\le x$ into two weights at $0,x$ in proportions $1-t/x,t/x$. This preserves the harmonic moments and cannot increase the sum of absolute weights. If the weight at $x$ is $s$, the weight at zero becomes $-r-s$ and $xs+yr=1$. The last optimization in (3) is the minimum of
$$
 \frac{|r+s|+|s|}{2}+A_y|r|\qquad (xs+yr=1).
$$
The three possible corners are $r=0$, $s=0$, and $r+s=0$. Their values are $1/x$, $(1/2+A_y)/y$, and $(1/2+A_y)/(y-x)$, respectively. The third is larger than the second. If $x=0$, use just the second value, since $yr=1$. When the schedule has only three probes, there is only the earlier weight at zero. These cases prove the lower bound in (1), including against schedules with additional probes or signed intermediate weights.

## 3. Attaining the two branches

For the first branch use times $(0,y,1)$ with $y$ minimizing $C_3(B,\Delta)$. The [three-probe construction](selector-gaussian-clock-large-kick-four-probes.md#3-three-probes-have-a-larger-sharp-coefficient) works at any fixed $y$: the early and middle chirps cancel their imprecision, the late two strengths tend to $B/2$, and the final harmonic weight scales as $M^{-1/2}$. Its coefficient is precisely the expression at $y$.

For the other branch take times $(0,x,y,1)$ with $x=1-2\Delta$ and $y=1-\Delta$. For $R=M^{1/5}$ take
$$
 k_2=R^{-2},\quad k_3=R^{-3},\quad
 k_1=(1-y k_2-k_3)/x,\quad k_0=-(k_1+k_2+k_3).
$$
Here $m_1=\Delta k_2+2\Delta k_3$, $m_2=\Delta k_3$, and $m_0=1$. Cancel the first three imprecision terms with $c_i=k_i/m_i$. Allocate half the phase cost to the initial probe and the rest between the two interior probes in proportion to their weights, by choosing
$$
 b_0=\frac{2 k_0^2}{M},\qquad
 b_i=\frac{2(k_1+k_2)k_i}{M m_i^2}\quad(i=1,2),\qquad
 b_T=B-b_0-b_1-b_2,\quad c_T=0 .
$$
The phase sum is exactly $M$, and $b_1,b_2=O(R^{-1})$ at fixed $\Delta$. Thus $b_T\to B$ and is positive for large $M$. The variance is
$$
 V=\frac{k_0^2+(k_1+k_2)^2}{2M}+\frac{k_3^2}{b_T}.
$$
Since $k_1\to1/x$ and $M k_3^2=R^{-1}$, the coefficient is $x^{-2}$, as claimed. Both attaining schedules use the specified minimum gap even as the kick budget grows.

## 4. Which branch wins

For $0<\Delta\le1/3$ put $a=1-2\Delta$. The exact dividing strength in (1) is
$$
 B_{\rm c}(\Delta)=\frac{2a}{(1-y_c)\sqrt{y_c(y_c-a)}},
 \qquad
 y_c=\frac{2+3a+\sqrt{(2+3a)^2-16a}}{8}.
                                                               \tag{4}
$$
To obtain it, impose $(1/2+A_y)/y\le1/a$. This requires $y>a$ and $B\ge2a/[(1-y)\sqrt{y(y-a)}]$. The maximum of $(1-y)^2 y(y-a)$ over that allowed interval is its stationary point $y_c\in(a,1-\Delta)$. At $B<B_{\rm c}$ four probes are needed to attain the best coefficient. At $B>B_{\rm c}$ the three-probe schedule attains it, and at equality both do. For example $\Delta=1/4$ gives $B_{\rm c}\simeq8.906155$. At $B=4$, the best coefficient is $4$ with four probes. At $B=12$, three probes achieve about $3.143964$.

## 5. Independent checks

I checked the dividing strengths by a separate scalar minimization over $y$ and a root solve in $B$. For $\Delta=0.05,0.125,0.20,0.25,1/3$ the thresholds were $153.042846$, $34.094897$, $14.310835$, $8.906155$, and $4.160461$. I also solved the signed-weight subproblem in (3) as a linear program at sampled positions and verified the same minimum.

For the four-probe construction with $\Delta=0.20$ and $B=4$, I checked the budgets and harmonic moments in rational arithmetic. At $R=128,512,2048,8192$ the products $MV$ were $2.78110915$, $2.77832090$, $2.77790298$ and $2.77780849$, approaching $(1-2\Delta)^{-2}=2.77777778$. These finite-budget checks test the attaining sequence. Equation (1) follows from the all-schedule bound.
