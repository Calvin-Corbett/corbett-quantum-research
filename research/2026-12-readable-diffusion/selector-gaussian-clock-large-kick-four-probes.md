# Four clock probes attain the large-kick limit

At any fixed positive total readout strength, four independent phase-shaped Gaussian probes attain the universal large-kick coefficient for a momentum-only clock test. Three probes have a strictly larger coefficient, given by a scalar formula. The extra probe makes it possible to pass the harmonic weight through successively smaller late measurements, keeping the last read's imprecision below the leading variance.

This complements the [near-threshold window](selector-gaussian-clock-probe-window-onset.md) for the continuum question in [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). The regime here is a large phase budget at fixed readout strength. We use the same free drift and independent Gaussian instruments. Weak position probes and the use of correlations between imprecision and momentum kicks are established. [Caves and Milburn](https://doi.org/10.1103/PhysRevA.36.5543), [Khalili](https://arxiv.org/abs/gr-qc/0607028).

## 1. Sharp asymptotic limits at fixed readout strength

Normalize the drift span and the target momentum displacement to one, as in the [threshold note](selector-gaussian-clock-intermediate-probe-threshold.md#1-the-threshold). At probe times $t_i\in[0,1]$ let $b_i>0$ be strengths and $c_i$ be phase coefficients. Fix $\sum_i b_i=B>0$ and $\sum_i c_i^2/b_i\le M$. For harmonic weights $k_i$ with $\sum_i k_i=0$ and $\sum_i t_i k_i=1$, write
$$
 m_i=\sum_{j>i}(t_j-t_i)k_j,\qquad
 V=\sum_i\left[\frac{(k_i-c_i m_i)^2}{b_i}+\frac{b_i m_i^2}{4}\right].
$$
The measured harmonic has transfer $e^{-V/2}$ multiplying the initial momentum characteristic function. Let $V_{\le n}(B,M)$ be the infimum over at most $n$ probes, and $V_*(B,M)$ allow arbitrary schedules of the independent instruments. Then
$$
 \begin{split}
 \lim_{M\to\infty}M V_*(B,M)
  &=\lim_{M\to\infty}M V_{\le4}(B,M)=1,\\
 \lim_{M\to\infty}M V_{\le3}(B,M)
  &= C_3(B):=
       \min_{0<x<1}
       \frac{(\tfrac12+\sqrt{\tfrac14+4/[B^2(1-x)^2]})^2}{x^2}
       >1 .
 \end{split}                                                   \tag{1}
$$
In particular, at finite $B$ four is the smallest probe count that attains the leading universal bound. A [fixed minimum spacing](selector-gaussian-clock-minimum-probe-spacing.md) changes the coefficient and gives a separate threshold for whether three or four probes win. This concerns the large-$M$ coefficient. The finite-budget optimum at general parameters is a separate optimization.

## 2. Four probes suffice

The [universal kick bound](selector-gaussian-clock-finite-kick-budget.md#1-two-resource-budgets-and-a-universal-lower-bound) gives $V\ge1/(M+B/4)$ for any schedule. For an upper bound put $R=M^{1/11}$ and choose
$$
 (t_0,t_1,t_2,t_3)=(0,1-2/R,1-1/R,1),\qquad
 k_2=R^{-4},\quad k_3=R^{-6},
 \quad k_1=\frac{1-t_2 k_2-k_3}{t_1},\quad
 k_0=-k_1-k_2-k_3 .
$$
For large $R$, $k_1>0$, and the two harmonic constraints hold exactly. Here $m_0=1$, $m_1=R^{-1}(k_2+2k_3)$, $m_2=R^{-1}k_3$, and $m_3=0$. Cancel the first three imprecision terms by setting $c_i=k_i/m_i$ for $i=0,1,2$, and use $c_3=0$. Give half the phase budget to the initial read and distribute the remainder between the two intermediate reads in proportion to their harmonic weights. This means
$$
 b_0=\frac{2 k_0^2}{M},\qquad
 b_i=\frac{2(k_1+k_2)k_i}{M m_i^2}\quad(i=1,2),\qquad
 b_3=B-b_0-b_1-b_2 .
$$
The phase cost sums to $M$ exactly. The initial strength is $O(M^{-1})$ and the two intermediate strengths are $O(R^{-1})$, so the last strength tends to the fixed $B$. The variance is
$$
 V=\frac{k_0^2+(k_1+k_2)^2}{2M}+\frac{k_3^2}{b_3}.
$$
Since $|k_0|,k_1+k_2=1+O(R^{-1})$ and $M k_3^2=R^{-1}$, this gives $MV=1+O_B(M^{-1/11})$. The bound on the rate is for this particular construction. The small auxiliary harmonic $k_2$ supplies most of $m_1$ even though the final weight $k_3$ is already smaller than $M^{-1/2}$.

These impulses can be approximated by continuous strength and phase profiles at each fixed $M$. Divide the probe's strength, harmonic weight and phase coefficient proportionally within a narrow time window, and retune the harmonic weights to preserve both moments. The phase cost is unchanged and the continuous variance converges since the tail kernel $(t_j-t_i)_+$ is Lipschitz. The windows can be chosen narrow enough as $M$ grows to make the added error $o(M^{-1})$. The approximation uses arbitrarily short windows and permits their strength densities to grow.

## 3. Three probes have a larger sharp coefficient

A schedule of at most three probes can first be stretched to use the full drift span. If its span is $\ell\le1$, translate the first time to zero, divide the translated times by $\ell$, and multiply all harmonic and phase coefficients by $\ell$. The moments and $m_i$ are preserved, the phase cost and imprecision terms fall by a factor $\ell^2$, and the kick terms are unchanged. Thus for the lower bound we can take times $(0,x,1)$. Two probes have $V\ge1/B$ from their last imprecision alone, so only sequences of three probes can have bounded $MV$.

Consider any sequence of feasible three-probe schedules with $M\to\infty$ and bounded $MV$. From the final imprecision, $k_T=O(M^{-1/2})$. Consequently $k_1=(1-k_T)/x$ and $k_0=-k_1-k_T$. The first kick term gives $b_0=O(M^{-1})$, so the first imprecision imposes $k_0-c_0=O(M^{-1})$. The phase budget then bounds $|c_0|$, and hence bounds $|k_0|$ and keeps $x$ away from zero. At the middle probe, $k_1-c_1(1-x)k_T=O(M^{-1/2})$. Since $|c_1|\le\sqrt{M b_1}$ and $|k_T|\le\sqrt{C b_T/M}$ for a constant $C$, this keeps $1-x$, $b_1$ and $b_T$ away from zero. It also forces $\sqrt M\,|k_T|$ away from zero. The quantities $M b_0$ and $\sqrt M\,|k_T|$ can therefore be taken to converge along a subsequence, along with $x,b_1,b_T$.

In the limit, write $X_0=\lim M b_0$ and $\kappa=\lim\sqrt M\, k_T$ along a subsequence of fixed sign. Denote the limiting time and the two late strengths by the same symbols, so $b_1+b_T=B$. The initial and middle limiting phase fractions are
$$
 f=\frac{1}{x^2 X_0},\qquad
 g=\frac{1}{x^2(1-x)^2\kappa^2 b_1},\qquad f+g\le1 .
$$
The two kick terms and the final imprecision alone give
$$
 \liminf M V
       \ \ge\ \frac{1}{x^2}
          \left[\frac{1}{4f}+
           \frac{1/4+1/[(1-x)^2 b_1 b_T]}{g}\right].
$$
The best late split has $b_1 b_T=B^2/4$. Minimizing the two reciprocal-fraction terms with $f+g\le1$ gives precisely the scalar expression in (1). Its minimum is attained in the open interval because it diverges at both ends. It exceeds one at every finite $B$.

For equality in the asymptote, take a minimizing $x$ and split the phase according to $f:g=\tfrac12:\sqrt{\tfrac14+4/[B^2(1-x)^2]}$, with $g=1-f$. Choose
$$
 b_0=\frac{1}{M x^2 f},\qquad
 b_1=b_T=(B-b_0)/2,\qquad
 k_T=\frac{1}{x(1-x)\sqrt{M b_1 g}}.
$$
Use the moment constraints for $k_0,k_1$ and cancel the first two imprecision terms with $c_0=k_0$, $c_1=k_1/[(1-x)k_T]$. For large $M$, $|k_0|$ and $|k_1|$ are at most $1/x$, so the phase budgets used are at most $Mf$ and $Mg$. The omitted residuals vanish and the displayed lower coefficient is attained in the limit.

For evaluation, the unique minimizer can also be parametrized by $s>1$ satisfying
$$
 B\,\frac{s-1}{2s-1}\sqrt{s^2-1}=4,\qquad x=\frac{s}{2s-1}.
$$
This follows by differentiating the square root of the objective in (1), and the left side is strictly increasing in $s$.

## 4. Independent checks

I checked the scalar minimizer by root solving and direct minimization. At $B=1,4,12$ the limiting three-probe coefficients were $81.49582896$, $9.45911945$ and $3.14396405$. At $B=4$ the optimum middle time is $0.61076997$. Evaluating the three-probe attaining family at $M=10^3,10^5,10^7$ gave $MV=9.48958926$, $9.45942301$ and $9.45912249$.

For the four-probe construction with $B=4$, I checked both harmonic constraints, the phase sum, and all variance terms using rational arithmetic with integer $R$. At $R=4,8,16,32,64$, the products $MV$ were $4.16580909$, $1.81613575$, $1.32302821$, $1.14586833$ and $1.06952801$. These are checks of feasible schedules. The exact limiting coefficients follow from the bounds above.
