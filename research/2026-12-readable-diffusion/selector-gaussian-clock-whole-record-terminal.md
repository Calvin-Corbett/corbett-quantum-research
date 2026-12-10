# The whole Gaussian record and the retained clock

A deterministic Gaussian readout of a drifting clock has two sufficient real statistics for the classical outcomes. Keeping the terminal clock can require four. The two extra numbers carry correlations with the final clock and can be removed by a record-conditioned displacement. The whole classical record also attains a smaller harmonic variance than a momentum-only test, by using the phase-space quadrature that is position at the end of unit free drift.

This extends the [unphased Gaussian record](selector-continuum-gaussian-record-optimization.md) and the [phase-kick budget](selector-gaussian-clock-finite-kick-budget.md) for the continuum question in [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). Sequential position readout, variational phase correlations and Gaussian joint observables are established. [Caves and Milburn](https://doi.org/10.1103/PhysRevA.36.5543), [Khalili](https://arxiv.org/abs/gr-qc/0607028), [Holevo](https://arxiv.org/abs/2007.02340).

## Joint characteristic function

Use normalized time $t\in[0,1]$, system quadratures $R=(X,P)^T$ with $[X,P]=i$, and a finite positive strength measure $db$ with total $B$. Write $h=dc/db$ for the phase density, with $\int h^2db\le M$. Discrete probes of strengths $b_i$ and phases $c_i$ are included as atoms. Set $\mathcal H=L^2(db)$, and let $H:\mathbb R^2\to\mathcal H$ have columns $1,t$. An integrated record $Y(f)$ with $f\in\mathcal H$ corresponds at atoms to ordinary readout weights $b_i f(t_i)$. Define
$$
 m_f(t)=\int_{s>t}(s-t) f(s)\,db(s),\qquad
 Nf=(f-hm_f,\ m_f/2),\qquad
 F=\begin{pmatrix}1&1\\0&1\end{pmatrix}.
$$
For a real terminal quadrature vector $\xi$, put $g_\xi(t)=(1-t)\xi_X+\xi_P$ and $L\xi=(-h g_\xi,g_\xi/2)$. The pairs from $N,L$ lie in $\mathcal H\oplus\mathcal H$. Define the covariance operators
$$
 C=N^*N,\qquad D=N^*L,\qquad E=L^*L.
$$
The joint characteristic function of the readout and the retained terminal clock is
$$
 \mathbb E_\rho\!\left[e^{iY(f)} W_{\rm out}(\xi)\right]
 =\exp\!\left[-\frac12\left(\langle f,Cf\rangle+
          2\langle f,D\xi\rangle+\xi^TE\xi\right)\right]
     \operatorname{tr}\rho\, W(H^*f+F^T\xi),
 \tag{1}
$$
where $W(v)=e^{i v^T R}$. The expectation on the left denotes a Weyl test on the conditional terminal output, averaged against the indicated record test.

For finite probes this follows in the Heisenberg picture. The $i$th output is $X+t_iP+\eta_i+\sum_{j<i}(t_i-t_j)\zeta_j$, where $\eta_i$ is its initial meter position and $\zeta_i$ its kick on the system. Their symmetric covariance is $-c_i/b_i$, with variances $1/b_i$ and $b_i/4+c_i^2/b_i$. The retained clock obtains kick increments $(1-t_i,1)^T\zeta_i$. This yields $N$ and $L$ by adding the noise contributions to the two tests.

The same formulas can be defined directly using vacuum quadratures on $\mathcal H\oplus\mathcal H$ with normalized cross commutator $[\mathsf Q(f),\mathsf P(g)]=-2i\langle f,g\rangle$ and each vacuum variance equal to the squared test norm. The noise in a test is $\mathsf Q$ of its first component plus $\mathsf P$ of its second. The identity $\langle f,m_g\rangle-\langle m_f,g\rangle=(H^* f)_X(H^*g)_P-(H^*f)_P(H^*g)_X$ cancels the system commutator between record tests. The corresponding noise commutator between record and terminal tests is $-i\int f g_\xi\,db$, which cancels the system term. Terminal quadratures keep their canonical commutator. Thus measurements of the commuting record algebra and terminal tests give (1), and its operator-valued form also holds with an untouched reference system. This specifies terminal joint laws for deterministic schedules.

The operator $C$ is boundedly invertible under these hypotheses. Indeed $A:f\mapsto h m_f$ is Hilbert–Schmidt. If $f=Af$, substitute into the tail integral for $m_f$. Iteration bounds its supremum by $\|m_f\|_\infty\|h\|_{L^1(db)}^n/n!$ for every $n$, by the strictly ordered integration chain. Thus $f=0$, and the compact-operator alternative makes $I-A$ boundedly invertible. Since $I-A$ is the first component of $N$, $C$ is coercive.

## Exactly which real statistics suffice

If only the classical record is wanted, two statistics suffice, from test functions spanning $\operatorname{ran}(C^{-1}H)$, provided that the strength is supported at more than one time. Their linear calibration gives covariance $V=(H^*C^{-1}H)^{-1}$ for the noisy joint observation of initial $X,P$. The other integrated tests can be reconstructed by adding independent classical Gaussian noise, as in the unphased calculation.

When the terminal quantum clock is kept unchanged, the requisite test space is
$$
 U=\operatorname{ran}(C^{-1}H)+\operatorname{ran}(C^{-1}D).
 \tag{2}
$$
To prove this, split any test into its projection on $U$ and its orthogonal residual in the $C$ inner product. That residual $r$ satisfies $H^*r=D^*r=0$. In (1) it contributes only an independent Gaussian factor, so all record tests and the unchanged terminal instrument can be reconstructed by sampling one independent Gaussian residual family from the retained statistics. This statement uses the integrated-test sigma algebra and includes reference-system correlations. It does not assume a Gaussian input clock state.

The number $\dim U$ is minimal among linear compressions with an independent Gaussian remainder. In fact a discarded test must have zero signal to be independent of the initial state, which can be tested on displaced inputs. It also must have zero cross covariance with the retained terminal test in (1). Taking an input with nonvanishing Weyl characteristic function makes this second necessity immediate. Orthogonality to the retained tests in the $C$ metric then forces the retained space to contain both ranges in (2).

Four can be necessary even with unphased meters. For four equal-strength probes at $t_i=i/3$, $i=0,1,2,3$, the two columns of $H$ are constant and linear polynomials in $i$. Up to fixed nonzero factors, $D_P$ is $\sum_{j<i}(i-j)$, of degree two, and $D_X$ adds the nonzero cubic term from $\sum_{j<i}(i-j)j$. The four columns are independent. Thus two classical sufficient numbers alone do not reconstruct this unchanged terminal instrument with an independent remainder.

### Two statistics after a terminal displacement

Let $U_0=\operatorname{ran}(C^{-1}H)$ and let $r_j$ be the $C$-orthogonal residual of $C^{-1}D e_j$ after projection onto $U_0$. Displace the final clock by $-(Y(r_X),Y(r_P))^T$. In (1) the new cross term for any remaining test $f\perp_C U_0$ is $\langle f,D e_j-C r_j\rangle=0$. The signal terms also stay unchanged since $H^*r_j=0$. Hence after the displacement only the two classical sufficient statistics are needed for the corrected terminal instrument. The residual family can be regenerated independently after this correction. Applying the inverse displacement using that family reconstructs the original joint instrument. The claim here concerns final readout and adjustment of the terminal clock. The [online recursion](selector-gaussian-clock-online-record.md) computes the sufficient statistics at each cut and gives a quantitative example of an earlier label lost on the same run.

## Large-budget visibility in the whole classical record

A Weyl harmonic of the record with rate vector $H^* f=(a,1)$ carries the initial clock operator $W(a,1)$ with attenuation $\exp[-V_f/2]$, where $V_f=\|Nf\|^2$. The position coefficient $a$ is free when a tester uses the whole record to reveal a specified unit separation in the position basis. At fixed $B$, the sharp optimized limits are
$$
 \lim_{M\to\infty} M \inf_{H^* f=(a,1)} V_f
       =\frac{(1+|a-1|)^2}{4},\qquad
 \lim_{M\to\infty} M \inf_{(H^* f)_P=1} V_f=\frac14 .
 \tag{3}
$$
The infima are over both deterministic probe schedules and their test functions. The first includes the momentum-only coefficient $1$ at $a=0$. The second is attained as a limit by the output-time position quadrature, with $a\to1$. In fact any sequence attaining the second limit must have $a\to1$.

For the lower bounds write $dk=f\,db$. The triangle inequality using $f=(f-hm_f)+hm_f$ and Cauchy–Schwarz on the concatenated two components give
$$
 \int |dk|\le\sqrt{(B+4M)V_f},\qquad
 \int |dk|\ge\left|\int t\,dk\right|+\left|\int(1-t)\,dk\right|
                 =1+|a-1|.
$$
These yield the bounds and the necessity of $a\to1$ near the whole-record optimum.

For attainment use $\delta=M^{-1/6}$, $t=(0,1-2\delta,1-\delta,1)$, and signed ordinary record weights $k_i$ with $\sum k_i=a,\sum t_i k_i=1$. Put $S=1+|a-1|$, $b_1=b_2=B/3$, $K=\sqrt{S/b_1}$, $k_2=K\delta^2$, and $k_3=\delta^{7/2}$. Set $k_0,k_1$ by the moments. Choose $c_i=k_i/m_i$ at $i=0,1,2$, where $m_i=\sum_{j>i}(t_j-t_i)k_j$, and take $c_3=0$. At $a\ne1$, the fractions $f_i=c_i^2/(M b_i)$ for probes $1,2$ are $f_1=1/S+O_B(\delta)$ and $f_2=O_B(\delta)$. Allocate $f_0=1-f_1-f_2$ by setting $b_0=c_0^2/(M f_0)$, and set $b_3=B-b_0-b_1-b_2$. For large $M$ these strengths are positive. The scaled kicks of probes $0,1$ tend to $S^2/4$ in sum, since $k_0\to a-1$, $k_1\to1$ and $f_0\to|a-1|/S$. The auxiliary kick and final imprecision vanish in $M V_f$.

For $a=1$, replace $K$ by $K(1+\gamma\delta)$ with $\gamma=3+1/(b_1b_2)$. Then the same construction has $f_0$ positive of order $\delta$, since $k_1=1+2\delta+O(\delta^2)$ and $f_2=\delta/(b_1b_2)+o(\delta)$. The initial kick is $O(\delta)$ in $M V_f$ as $k_0=O(\delta)$. For the whole-record optimum the probe at time zero can instead be omitted. Set $b_3=B-b_1-b_2$ and use the unused phase fraction as slack. The momentum coefficient remains one and the position coefficient tends to one.

### Two probes have a strictly larger coefficient

If at most two probes are allowed with the position coefficient free, the exact leading coefficient is
$$
 \min_{0<t<1}\left[\frac{1}{4t^2}+
                 \frac{4}{B^2 t^2(1-t)^2}\right]>\frac14 .
 \tag{4}
$$
Stretch the last time to one by dividing both times by their original terminal time and multiplying the phases and weights by that time. This preserves the momentum moment and tails, and cannot increase variance or phase cost. For the earlier time $t$, the last imprecision forces $k_2=O(M^{-1/2})$ along sequences with $MV_f=O(1)$. The first residual is $O(M^{-1/2})$, $|c_1|\le\sqrt{M b_1}$, and $m_1=(1-t)k_2$. Thus $k_1$ stays bounded, is asymptotic to $1/t$, and $t$ must stay away from zero and one. Along subsequential limits, writing $z=\sqrt M k_2$, the cancellation equation gives $z^2\ge[b_1t^2(1-t)^2]^{-1}$. Both limiting strengths are positive by this inequality and the terminal variance bound. The two variance terms give at least $1/(4t^2)+1/[b_1b_2t^2(1-t)^2]$ in $MV_f$. The product is maximized by the equal strength split. For attainment take $b_1=b_2=B/2$, $c_1=\sqrt{M b_1}$, $c_2=0$, and solve the unit moment with $k_1=c_1(1-t)k_2$. A single probe cannot attain variance of order $M^{-1}$. This proves (4).

### Whole-record separation exponent

The [whole-record Gaussian bound](selector-continuum-gaussian-record-optimization.md#3-the-optimal-separation-exponent-for-the-whole-record) applies to any centered covariant Gaussian joint observable with noise covariance $V$. Its separation exponent is $d^2/(2G_{PP})$, where $G=V^{-1}=H^*C^{-1}H$. The reciprocal $1/G_{PP}$ is exactly the least harmonic variance at unit momentum coefficient with the position coefficient free. Thus (3) gives the optimized exponent with large phase budget, $d^2(1+o(1))/(8M)$ in the unit-drift normalization. Here the tester is the classical record, with the same two-core and unrestricted preparation assumptions as in that bound. The two sufficient statistics have an operational role distinct from the extra coordinates needed when the terminal clock is kept.

## Numerical checks

Direct commutator and covariance calculations on four unphased and seven phased probes gave rank four in (2). Removing the terminal displacement correlations left residual cross covariance below $5.1\times10^{-15}$ in both calculations. A 70-digit evaluation of the late schedules at $B=4$, $M=10^{36}$ and $a=0,0.6,1,1.8$ gave $M V_f$ of $1.000005875$, $0.490003936$, $0.250002922$ and $0.810001570$, respectively. Both harmonic moments and both budgets were checked. Scalar minimization in (4) at $B=4$ gives $t\simeq0.54660235$ and leading coefficient $4.90716563$.
