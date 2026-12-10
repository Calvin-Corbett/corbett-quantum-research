# Finite kick budgets for phase-shaped clock probes

Independent Gaussian probes with outcome-dependent phases can change the best schedule for a momentum-only clock test even when both resource budgets are finite. Three explicit probes beat every two-probe schedule at the same total inverse position-noise variance and the same cap on total momentum-kick variance. A lower bound for all schedules fixes the attainable scale at large kick budgets.

This follows the [real Gaussian endpoint theorem](selector-gaussian-clock-optimal-probe-schedule.md) for the continuum question in [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). The phase changes measurement and kick correlations and adds to the kick variance. These correlations are standard in variational measurement. [Caves and Milburn](https://doi.org/10.1103/PhysRevA.36.5543), [Khalili](https://arxiv.org/abs/gr-qc/0607028).

## 1. Two resource budgets and a universal lower bound

Use $\hbar=1$, $u_i=t_i/\mu$, and $L=T/\mu$. The $i$th probe has strength $b_i>0$ and amplitude
$$
 f_i(y-X)\ \propto\
       \exp[-b_i(y-X)^2/4+i c_i(y-X)^2/2].
$$
Its position-noise variance is $1/b_i$ and its unconditional momentum-kick variance is $d_i=b_i/4+c_i^2/b_i$. The probes are independent and their settings fixed in advance. There is no intervening pointer control beyond free drift. Fix
$$
 \sum_i b_i=B,\qquad \sum_i c_i^2/b_i\le M,\qquad
 \sum_i d_i\le D=B/4+M.
$$
For a momentum-only harmonic with weights $k_i$, require $\sum_i k_i=0$ and $\sum_i u_i k_i=a$. Write $m_i=\sum_{j>i}(u_j-u_i)k_j$. The [sequential overlap formula](selector-sequential-clock-readout-bandwidth.md#2-a-joint-witness-and-the-role-of-phase-back-action) with the complex conjugate on the left amplitude gives transfer $e^{-V/2}$ for the initial $e^{iaP}$, with
$$
 V=\sum_i\left[\frac{(k_i-c_i m_i)^2}{b_i}
                     +\frac{b_i m_i^2}{4}\right].             \tag{1}
$$
Indeed the phase difference between the two amplitudes at midpoint coordinate $z$ is $-c_i m_i z$, which shifts the frequency from $k_i$ to $k_i-c_i m_i$.

Since $\sum k_i=0$, write $a=\sum_i (u_i-L/2)k_i$. Apply Cauchy–Schwarz to the two components $(k_i-c_i m_i)/\sqrt{b_i}$ and $\sqrt{b_i}m_i/2$. Their coefficients in $a$ are $(u_i-L/2)\sqrt{b_i}$ and $2(u_i-L/2)c_i/\sqrt{b_i}$, respectively. Thus
$$
 a^2
 \le V\sum_i (u_i-L/2)^2(b_i+4c_i^2/b_i)
 \le V L^2D ,
 \qquad
 V\ge\frac{a^2}{L^2D}.                                      \tag{2}
$$
This bound is independent of the number or placement of the probes. The measure version uses a strength measure $db$ and phase and harmonic measures $dc,dk$ absolutely continuous with respect to it. Replace $c_i^2/b_i$ by $\int (dc/db)^2 db$ and (1) by the corresponding integrals. The same Cauchy–Schwarz argument works with $m(u)=\int(s-u)_+dk(s)$.

## 2. A finite-budget three-probe counterexample

For any two probes, $\sum k_i=0$ forces their weights to be opposite and the final weight has magnitude at least $|a|/L$. The last probe has $m_i=0$, so its imprecision alone costs $a^2/(BL^2)$ or more, for every choice of phases. With $a=L=1$, consider
$$
 (u_i)=(0,3/4,1),\quad (b_i)=(1/10,2,19/10),\quad
 (k_i)=(-7/6,2/3,1/2),\quad (c_i)=(-7/6,16/3,0).
$$
Here $(m_i)=(1,1/8,0)$. The imprecision residuals of the first two probes vanish and the last weight is only $1/2$. The budget and variance are
$$
 B=4,\qquad M=167/6,\qquad D=173/6,\qquad
 V=1/40+1/128+5/38=1999/12160 \simeq 0.164391.
$$
Every two-probe schedule with $B=4$ has $V\ge0.25$ even if given extra kick variance. Thus the intermediate measurement strictly changes the optimum with both budgets finite. The comparison concerns the same target harmonic $e^{iP}$ and consequently the same input interference factor.

## 3. The large-kick scale and a regime with endpoint optimality

At fixed $B$ and $L$, a three-probe family attains the $M^{-1}$ scale in (2). Fix an interior time $s\in(0,L)$ and take
$$
 b_1=B/2,\qquad b_0=2/(Ms^2),\qquad b_T=B/2-b_0,\qquad
 r=\frac{\sqrt2}{s(L-s)\sqrt{M b_1}} .
$$
Use times $0,s,L$, weights $k_T=ar$, $k_1=(a-Lk_T)/s$, and $k_0=-k_1-k_T$. For sufficiently large $M$, $0<Lr<1$ and $b_T>0$. Set $c_0=k_0/a$ and $c_1=k_1/[(L-s)k_T]$, with $c_T=0$. The two chirps each spend at most $M/2$, since $|c_0|\le1/s$ and $|c_1|\le\sqrt{M b_1/2}$. Their first two imprecision terms cancel. Consequently
$$
 \frac{M V}{a^2}=\frac{1}{s^2}
       \left[1+\frac{2}{(L-s)^2 b_1 b_T}\right]
   \ \longrightarrow\
       \frac{1}{s^2}\left[1+\frac{8}{B^2(L-s)^2}\right].       \tag{3}
$$
The universal lower coefficient tends to $1/L^2$. The achievable coefficient reaches it in the nested limit that first makes $M$ large and then makes $BL$ large, choosing $s/L$ to tend to one while $B(L-s)\to\infty$. For fixed $B$, the two bounds give the same scaling and allow different constants. These pulse witnesses also persist for narrow continuous probe windows. Split each pulse proportionally into strength, phase and harmonic densities, and correct the weights by their window centroids to retain $\sum k_i=0$ and $\sum u_i k_i=a$. The tails $m(u)$ converge uniformly as the window widths shrink. The budget and variance therefore converge to those of the pulses.

Small phase budgets admit an exact endpoint certificate. To state it divide $V$ by $a^2$ and normalize the harmonic weights by $a$, so $m(0)=1$. For a two-endpoint schedule the optimal normalized variance is the minimum over $0<b<B$ of
$$
 \frac{(1/L-\sqrt{M b})_+^2}{b}+\frac b4+\frac{1}{L^2(B-b)} .
                                                               \tag{4}
$$
Its minimizer for $M>0$ has $\sqrt{M b}<1/L$. Once the early imprecision cancels, both the early kick and the final imprecision increase with $b$. In the uncanceled portion the derivative increases strictly from a negative divergence to a positive value, giving a unique minimum. Define
$$
 \eta=\frac{1}{L\sqrt{Mb}}-1,\qquad
 \lambda=\frac{1}{L^2(B-b)^2}.
$$
If $\eta\ge4\lambda$, (4) is optimal over all schedules satisfying both resource budgets. This condition holds for sufficiently small $M$ at fixed $B,L$. The [exact activation threshold](selector-gaussian-clock-intermediate-probe-threshold.md) gives the full endpoint-optimal range, including budgets beyond this sufficient condition.

For the certificate, augment normalized variance by $\lambda B+\eta M$. Minimizing each chirp locally reduces the quadratic in the normalized weight $k$ to $k^2\eta/[b(\eta+m^2)]$. Adding $b(\lambda+m^2/4)$ then bounds the augmented variance below by $2\int w(m)|dk|$, with
$$
 w(x)=\sqrt{\frac{\eta(\lambda+x^2/4)}{\eta+x^2}} .
$$
Under $\eta\ge4\lambda$, $w$ is nondecreasing in $|x|$ and $w(x)/x$ is decreasing for $x>0$. The line from $-w(0)$ at $0$ to $w(1)$ at $1$, extended constantly outside, therefore lies between $\pm w(x)$. Integration by parts against this clamped line as in the [real endpoint proof](selector-gaussian-clock-optimal-probe-schedule.md#2-why-intermediate-measurements-cannot-improve-2) gives $\int w(m)|dk|\ge(w(0)+w(1))/L$. It uses zero exterior slopes and $m(0)=1,m(L)=0$. The endpoint weights, optimal phases and strength split in (4) saturate each step. For example $L=1$, $B=4$, $M=0.1$ is certified and gives normalized variance $1.00985071$.

## 4. Independent checks

I evaluated the finite counterexample in rational arithmetic, then independently integrated its complex Gaussian measurement overlaps and kick variances. The resulting transfer was $0.921091661599$, agreeing with $e^{-V/2}$ within $10^{-13}$. The exact variance $1999/12160$ is below the two-probe lower bound even after allowing arbitrary phase choices in those two probes.

I also optimized a nine-point time grid numerically using the full chirped covariance. For $B=4,L=1,M=0.1$, it placed all non-negligible strength at the endpoints and returned $1.00985072$. At $B=4,M=40$ the grid found feasible variances below the optimal two-probe value, consistent with the constructed counterexample. These numerical comparisons test the schedules. The small-budget optimum and the two-probe obstruction use the analytic bounds above.

For the family in (3) with $B=4,L=1,s=1/2$, $MV/a^2$ was $12.08080808$ at $M=400$ and $12.00800801$ at $M=4000$, approaching the predicted value $12$. With $B=100,L=1,s=0.9$, the corresponding values were $1.33334553$ and $1.33333455$, approaching $4/3$.
