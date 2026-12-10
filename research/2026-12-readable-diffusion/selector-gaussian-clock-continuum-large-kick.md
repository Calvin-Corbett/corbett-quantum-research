# The continuum clock limit at large kick budget

At fixed total readout strength, optimally timed independent Gaussian probes have a logarithmic correction to the leading large-kick variance. Even with an unlimited probe count, the excess in the scaled variance is of order $M^{-1/3}(\log M)^{4/3}$. A schedule with $O(\log M)$ probes attains this order. The same infimum holds for continuous strength densities that may concentrate with the budget. Attaining the rate requires putting a nonvanishing share of the strength into a terminal time interval of that same shrinking order.

This extends the [four-probe](selector-gaussian-clock-shrinking-probe-spacing.md) and [five-probe](selector-gaussian-clock-five-probe-crossover.md) results for the continuum question in [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). The independent Gaussian position measurement model and the use of imprecision–kick correlations come from established work. The result below concerns the normalized free-drift momentum harmonic with separate readout-strength and phase-kick budgets. [Caves and Milburn](https://doi.org/10.1103/PhysRevA.36.5543), [Khalili](https://arxiv.org/abs/gr-qc/0607028).

## Model and result

Use ordered times $t_i\in[0,1]$, strengths $b_i>0$, phases $c_i$ and signed harmonic weights $k_i$. Let $\sum k_i=0$, $\sum t_i k_i=1$, and $m_i=\sum_{j>i}(t_j-t_i)k_j$. With $B>0$ fixed, impose $\sum b_i=B$ and $\sum c_i^2/b_i\le M$. Minimize the added variance
$$
 V=\sum_i\left[\frac{(k_i-c_i m_i)^2}{b_i}+\frac{b_i m_i^2}{4}\right].
$$
Write $V_\infty(B,M)$ for the infimum over arbitrary finite counts. Then
$$
 M V_\infty(B,M)-1=\Theta_B\!\left(M^{-1/3}(\log M)^{4/3}\right).
 \tag{1}
$$
Here a two-sided order statement allows positive constants depending on the subscripts. Equation (1) gives the order including the logarithm. Determining its leading constant and the full system-and-record instrument are separate problems.

## Bounds uniform in the probe count

Put $e_i=k_i-c_i m_i$, $f_i=c_i^2/(M b_i)$, $\epsilon=(M+B/4)V-1$, and $E=\epsilon+1/M$. For $\sigma_i=\operatorname{sgn}k_i$ with either choice at zero, the concatenated vectors
$$
 (A_i,W_i)=\left(\sqrt{M/b_i}\,e_i,\ \sqrt{M b_i}\,m_i/2\right),\qquad
 (X_i,Y_i)=\left(\sigma_i\sqrt{b_i/(4M)},\ \sigma_i c_i/\sqrt{M b_i}\right)
$$
have squared norms $MV$ and at most $1+B/(4M)$, and inner product $\sum|k_i|/2\ge1$. Hence $\epsilon\ge0$ and their squared difference is $O_B(E)$. For $K_+=\sum_{k_i>0}k_i$, the two moments give
$$
 K_+-1=\sum_{k_i>0}(1-t_i)k_i+\sum_{k_i<0}t_i|k_i|\le\sqrt{1+\epsilon}-1 .
 \tag{2}
$$
Cauchy–Schwarz on the first components gives $\sum_i |e_i|=O_B(\sqrt{E/M})$, including the contribution of $X_i$. For any index set $S$,
$$
 F_S:=\sum_{i\in S}f_i\le C_B\left(\sum_{i\in S}|k_i|+E\right).
 \tag{3}
$$
Indeed $|k_i|=2f_i+2Y_i(W_i-Y_i)+\sigma_i e_i$. Summing the discrepancy bounds it by $O_B(\sqrt{F_S E}+\sqrt{E/M})$, which gives (3).

For a terminal block $S$ inside an interval of length $\ell$, put $U=\sum_{i\in S}|k_i|$, $A=\sum_{i\in S}|c_i|$, and $D=\sum_{i\in S}|e_i|$. The tail equation gives
$$
 U\le D\sum_{p\ge0}\frac{(A\ell)^p}{(p!)^2}\le D\exp(2\sqrt{A\ell}).
 \tag{4}
$$
To see this, expand $|k_i|\le |e_i|+|c_i|\sum_{j>i}(t_j-t_i)|k_j|$ backwards. The product of $p$ gaps on an increasing index chain is at most $(\ell/p)^p\le\ell^p/p!$. For each terminal residual, the sum of products of the preceding $p$ distinct phase magnitudes in increasing order is at most $A^p/p!$. The series in (4) is bounded by the square of the series for $\exp(\sqrt{A\ell})$.

Suppose $E\le s=aM^{-1/3}(\log M)^{4/3}$ for a small fixed $a>0$. By (2), the interval $[1-\ell,1]$ with $\ell=4s$ contains at least half the positive mass. Traverse its probes backwards to the first index $j$ where the absolute mass reaches $s$. The suffix $S$ strictly after $j$ has $U<s$. By (3), $A\le\sqrt{M F_S\sum_{i\in S}b_i}\le C_B\sqrt{Ms}$. Hence $2\sqrt{A\ell}\le C_B(Ms^3)^{1/4}=C_B a^{3/4}\log M$. Choose $a$ so this is at most $(\log M)/6$. Now
$$
 U\le C_B\sqrt{s/M}\,M^{1/6}=o(s),\qquad
 \sqrt M\,\ell U=o(\sqrt s).
$$
The crossing probe satisfies $|k_j|\le C_B\sqrt M\,\ell U\sqrt{|k_j|+s}+C_B\sqrt{s/M}$, which by absorption gives $|k_j|=o(s)$, a contradiction. Along small-excess sequences the difference between $E$ and $MV-1$ is $O_B(1/M)$. This proves the lower bound in (1).

For a family attaining the order in (1), let $s=K M^{-1/3}(\log M)^{4/3}$ bound its $E$ and again use $\ell=4s$. If the strength in $[1-\ell,1]$ falls below a sufficiently small positive constant depending on $B,K$, the bound on $A$ gains the square root of that strength. Then the exponent in (4) is again at most $(\log M)/6$, giving the same contradiction. This proves the necessary terminal concentration and excludes a uniformly bounded readout-strength density from attaining that variance order. The [hard rate-cap bound](selector-gaussian-clock-capped-readout-rate.md) gives the sharp capped order and distinguishes upper and mandatory strength budgets.

## A feasible schedule at the continuum rate

Take $\delta=M^{-1/3}(\log M)^{4/3}$, $H=B/4$, $J=\lceil\log_2\log M\rceil$, and $N=\lceil\log_2 M\rceil$. Use an initial probe at zero. Use $J$ positive probes starting at $1-2\delta$ with gap $\delta/J$ to the next positive probe, and $N+1$ further positive probes spanning $[1-\delta,1]$ with gap $\delta/N$. Label from zero and define
$$
 \lambda=\frac{2J^3}{M H\delta^2},\qquad u_1=2,\quad
 u_{i+1}=\sqrt{\lambda u_i}\ \ (1\le i\le J),\qquad w=u_{J+1}.
$$
Choose $k_i=u_i$ for $2\le i\le J$, and assign the final $N+1$ weights $w,w/2,\ldots,w/2^N$. Solve the moments for $k_0,k_1$. Since $w=\lambda(2/\lambda)^{2^{-J}}=O_B(\lambda)$ and $J u_2=o(1)$, one has $0<k_1<2$ at large $M$. All the positive weights lie in $[1-2\delta,1]$, so $K_+=1+O(\delta)$.

Use $c_i=k_i/m_i$ before the last probe and zero phase at the last probe. For $1\le i\le J$, choose $b_i=2k_i/(M m_i^2)$, so $f_i=k_i/2$. Each such strength is at most $H/J$ since $m_i\ge(\delta/J)k_{i+1}$ and $k_{i+1}^2=\lambda u_i$. Use $b_i=H/N$ for the $N$ preterminal probes in $[1-\delta,1]$, where $\delta k_i/(2N)\le m_i\le 2\delta k_i/N$. Their summed phase fraction is $O_B(N^4/(M\delta^2))=O_B(\delta)$, and their total scaled kick variance is $O_B(M\delta^2 w^2/N^3)=o_B(\delta)$. Choose $f_0=1-\sum_{i>0} f_i=1/2+O_B(\delta)$ by taking $b_0=c_0^2/(M f_0)$. Use all remaining strength at the last probe, bounded below by a positive constant since the two groups each use at most $H$ and $b_0=O_B(1/M)$. Both budgets hold with equality.

The combined scaled kicks of the initial and the first $J$ positive probes are $k_0^2/(4f_0)+\sum_{i=1}^J k_i/2=1+O_B(\delta)$. This uses $m_0=1$ and the fact that the final geometric weights have total $O(w)=o_B(\delta)$. The imprecision is zero before the last probe, and at that probe it contributes $O_B(Mw^2 4^{-N})=o_B(\delta)$ to $MV$. This proves the upper bound.

## Sharp exponents for fixed counts

For $n\ge4$, set $r=n-2$. Let $q_n$ be the unique $q\in(3/2,3]$ for which $\beta_r=0$ in
$$
 \beta_0=q+\tfrac12,\qquad
 \beta_{j+1}=\min\{2(\beta_j+1-q),\ \beta_j+\tfrac32-q\}.
 \tag{5}
$$
Then, for the infimum over up to $n$ probes,
$$
 M V_{\le n}(B,M)-1=\Theta_{B,n}(M^{-1/(2q_n)}).
 \tag{6}
$$
The exponents for $n=4,5,6,7,8$ are $1/6,2/9,1/4,7/26,9/32$. They increase to $1/3$. In (5), $\beta_1=2$, and $\beta_j$ for $j\ge2$ decreases strictly with $q$. At $q=3/2$ the iterates remain at $2$, and at $q=3$ they reach zero in two steps. At any $q>3/2$, they decrease by at least $q-3/2$ per step after the first. These facts give the root and the limit. Both branches of (5) matter because a weight that exceeds the noise correction can itself control the phase fraction in (3).

For the lower bound put $s=M^{-1/(2q_n)}$ and suppose $E=o(s)$. A positive weight bounded away from zero along a subsequence lies within $O(E)$ of time $1$ by (2). It cannot be the first probe, since the negative mass is at least one and (2) forces it mostly near zero. Thus at most $r$ probes follow it. The terminal residual gives $|k_T|=o(s^{q_n+1/2})$. In this late block, if the later weights are $o(s^\beta)$, the tail equation and (3) give
$$
 |k_i|\le A_i'\sqrt{|k_i|+E}+O_B(\sqrt{E/M}),\qquad
 A_i'=O_{B,n}\!\left(E\sqrt M\max_{j>i}|k_j|\right)
    =o(s^{1-q_n+\beta}).
$$
Absorbing the square root gives $|k_i|=o(s^{\beta_{\rm next}})$ with the exponent in (5). The exponents through $\beta_r=0$ are nonnegative and decreasing, so the selected positive weight would tend to zero. This proves the lower order in (6).

For the upper bound define $p_i=\beta_{n-1-i}$ for $1\le i\le n-1$. Use one probe at zero and $n-1$ probes at equal gaps $Ds$ ending at time $1$, for a sufficiently large constant $D$. Set $k_i=s^{p_i}$ for $i\ge2$ and solve the moments for $k_0,k_1$. The latter tends to $1$ and $K_+=1+O(s)$. Put $c_i=k_i/m_i$ before the last probe, and zero phase there. Whenever $p_i<1$ at a positive preterminal probe, (5) gives $p_i=2(p_{i+1}+1-q_n)$. Choose $b_i=2k_i/(M m_i^2)$ so $f_i=k_i/2$. Because the exponents $p_i$ strictly increase, $m_i$ is asymptotic to $Ds\,k_{i+1}$ and $b_i\to2/D^2$. At other positive preterminal probes use strength $B/(2n)$. There $p_i=p_{i+1}+3/2-q_n\ge1$, hence $f_i=O_B(s)$ and the scaled kick variance is $O_B(s^{2p_i-1})=O_B(s)$. The initial probe uses the remaining phase fraction $1/2+O_{B,n}(s)$ and the last takes the remaining readout budget, bounded away from zero for large enough $D$. The initial probe and those with $p_i<1$ together contribute $1+O_{B,n}(s)$. The final scaled imprecision is $O_{B,n}(s)$ because $p_{n-1}=q_n+1/2$. This gives (6) and also works for minimum gaps bounded by a constant times $s$ by increasing $D$.

## Continuous schedules and checks

Write $b$ for the positive strength measure, $u=dk/db$ for the weight density, and $v=dc/db$ for the phase density. The tail is $m(t)=\int(x-t)_+ u(x)\,db(x)$ and the variance is $\int[(u-vm)^2+m^2/4]\,db$. With finite variance and finite signed weight measure, $u,v\in L^2(db)$. Partition time into shrinking dyadic cells and put each cell's $b,k,c$ masses at a time in the cell. The phase budget is preserved as an inequality by Cauchy–Schwarz. The conditional densities converge in $L^2(db)$, and the tails converge uniformly by the Lipschitz kernel. Recover the exact unit moment by dividing all weights by their discretized first moment, which tends to one. The variances converge. Conversely, spread each finite atom into a smooth strength bump in its own arbitrarily short interval with constant $u,v$ on that bump and restore the moment in the same way. This proves equality of the infima for finite schedules, positive strength measures, and time densities without a uniform rate cap. For the terminal concentration bound, approximate with mesh shorter than the terminal interval and use the continuum strength in an interval twice as long to bound the discretized terminal strength.

An independent 115-digit calculation checked both moments, both budgets, and the variances of the fixed-count and growing-count schedules at $B=4$. For $M=10^{15},10^{30},10^{60},10^{90}$ the growing schedules used $58,109,210,309$ probes and gave $(MV-1)/\delta$ of $5.5777453,5.3195893,5.2088123,5.1565664$. Rational roots of (5) were checked at selected counts up to $50$, and the chain bound (4) was checked on 100 nonuniform test cases. The orders and timing requirement follow from the analytic bounds.
