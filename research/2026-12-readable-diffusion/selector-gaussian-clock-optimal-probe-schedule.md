# Optimal measurement times for a freely drifting clock

For independent real Gaussian position probes with fixed total strength, the best test of a prescribed initial clock quadrature uses at most two probes. A momentum-only test uses the start and end of the drift interval. Their strengths have a unique optimum, and adding probes in between cannot improve it. The proof allows signed record weights and continuous schedules of finite total strength.

This extends the [continuous Gaussian record optimization](selector-continuum-gaussian-record-optimization.md) for the continuum question in [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). The Gaussian probe model is the independent square-root position instrument. Its imprecision and momentum kick obey the familiar free-mass measurement tradeoff. [Caves and Milburn](https://doi.org/10.1103/PhysRevA.36.5543), [Caves](https://doi.org/10.1103/PhysRevD.23.1693).

## 1. Exact schedule optimum

Use units with $\hbar=1$, set $u_i=t_i/\mu$, and write $L=T/\mu$ for the total drift parameter. A probe of position noise variance $\sigma_i^2$ has strength $b_i=1/\sigma_i^2$ and unconditional momentum-kick variance $b_i/4$. The schedule is fixed in advance and satisfies $\sum_i b_i=B>0$. For a real record harmonic with weights $k_i$, the target Weyl observable is $W(q,a)=e^{i(qX+aP)}$ with
$$
 q=\sum_i k_i,\qquad a=\sum_i u_i k_i .
$$
The [joint Gaussian characteristic function](selector-sequential-clock-readout-bandwidth.md#3-weak-gaussian-monitoring-and-its-continuum-record) gives the transfer $e^{-V/2}$ multiplying the input Weyl expectation, where
$$
 V=\sum_i\frac{k_i^2}{b_i}+\frac14\sum_i b_i m(u_i)^2,\qquad
 m(u)=\sum_i(u_i-u)_+k_i.
                                                               \tag{1}
$$
At a fixed target $(q,a)$, optimizing this transfer optimizes the attenuation independent of the input state's Weyl value. Use $(q,a)\mapsto(-q,-a)$ to take $a>0$ and put $v=a/L$.

If $q\ge v$, the optimum is $V_{\min}=q^2/B$. It is attained by one probe of strength $B$ at $u=a/q$, with weight $q$. The kick at the last probe has no later report in which to appear. The imprecision lower bound follows from Cauchy–Schwarz, $\sum_i k_i^2/b_i\ge q^2/B$.

If $q<v$, the optimum is
$$
 V_{\min}=\min_{b_0+b_T=B}
        \left\{\frac{(v-q)^2}{b_0}+\frac{v^2}{b_T}
                    +\frac{a^2 b_0}{4}\right\}.
                                                               \tag{2}
$$
The probes are at $u=0$ and $L$ with weights $q-v$ and $v$. The strength split has the explicit form
$$
 b_0=\frac{v-q}{\sqrt{\lambda+a^2/4}},\qquad
 b_T=\frac{v}{\sqrt{\lambda}},
                                                               \tag{3}
$$
where the unique $\lambda>0$ makes them sum to $B$. This optimum is strict against allocating positive strength to any intermediate time. If $a=0$, a single probe at time zero attains the imprecision bound for all $q$, including the trivial zero-cost harmonic at $q=0$.

## 2. Why intermediate measurements cannot improve (2)

The argument treats arbitrary signs of the record weights. It also applies to a positive strength measure $db$ and a signed harmonic measure $dk$ on $[0,L]$, with $dk\ll db$, $\int db=B$, and $k_i^2/b_i$ replaced by the integral of $(dk/db)^2$. For a density of strength this is the continuum Gaussian version of (1). The function $m$ is continuous with bounded-variation slope. In distributional notation $dm'=dk$, with $m(0)=a$, $m(L)=0$, and exterior slopes $m'(0-)=-q$ and $m'(L+)=0$.

At any $\lambda>0$, put $w(x)=\sqrt{\lambda+x^2/4}$. The arithmetic-geometric mean inequality gives
$$
 V+\lambda B\ge 2\int w(m)\,|dk| .
$$
Let $h(x)$ be the line from $-w(0)$ at $x=0$ to $w(a)$ at $x=a$, extended by the corresponding constants on either side. It obeys $|h(x)|\le w(x)$. Below and above the segment this uses monotonicity in $|x|$. On the segment its slope $(w(a)+w(0))/a$ exceeds $w'(a)$, so the line stays below $w(x)$ as well as above $-w(x)$. Integration by parts, including the endpoint impulses, yields
$$
 \begin{split}
 \int w(m)|dk| &\ge -\int h(m)\,dk\\
 &=\frac{w(a)+w(0)}{a}
       \int_{\{0<m<a\}}(m')^2\,du-q\,w(a)\\
 &\ge \frac{a}{L}(w(a)+w(0))-q\,w(a).
 \end{split}                                                  \tag{4}
$$
The last inequality is Cauchy–Schwarz for the derivative of $m$ clamped to $[0,a]$, whose endpoints differ by $a$. This handles excursions and nonmonotone paths.

For the endpoint weights, $m(u)=a(1-u/L)$ inside the interval, and (4) is saturated. The AM–GM step is saturated by exactly the split (3). Equality in the clamped-path bound requires the clamped path to be affine, so $dk$ is zero in the interior. With $\lambda>0$, equality in the AM–GM step then requires zero interior strength. This proves the unique allocation of nonzero strengths in the two-endpoint case after merging any probes at the same time.

Smooth profiles can approach the same infimum when there is no prescribed cap on peak strength. Spread the two masses over narrow windows at the ends. Scale their harmonic weights using the two window centroids to preserve $(q,a)$. The imprecision term converges directly and $m$ converges uniformly because the kernel $(s-u)_+$ is Lipschitz in $s$. The kick integral then converges too. The argument allows continuous positive strength profiles and proves their lower bound at every fixed $B$.

## 3. What the strength budget does and does not control

For a momentum-only harmonic $q=0$, the endpoint weights are $\pm a/L$. The optimum added momentum variance $V_{\min}/a^2$ tends to $1/L$ as $BL\to\infty$. In this limit $b_0$ tends to $2/L$ while the remaining strength goes to the final probe. If the position coefficient is free, the optimal schedule instead puts all strength at the end and chooses $q=a/L$, giving $V_{\min}=a^2/(BL^2)$. The two tests use different initial quadratures. The first cancels dependence on initial position, which can matter for the input packet's coherence factor.

The real-amplitude assumption matters independently of the timing. To expose it, allow the first probe to have the same Gaussian position likelihood and an extra phase $e^{ic(y-X)^2/2}$ in its amplitude. For the shift $\omega$ at that probe, multiplying the two amplitudes in the [midpoint formula](selector-sequential-clock-readout-bandwidth.md#2-a-joint-witness-and-the-role-of-phase-back-action) replaces $k$ by $k-c\omega$. The first transfer exponent is therefore
$$
 \frac{\sigma^2}{2}(k-c\omega)^2+\frac{\omega^2}{8\sigma^2}.
$$
For $q=0$ with the endpoint weights, $\omega=a$ at the start and $k=-a/L$. Choosing $c=-1/L$ eliminates the first imprecision term for this harmonic. Its variance coefficient becomes $a^2/(b_TL^2)+a^2 b_0/4$, approaching $a^2/(BL^2)$ as $b_0\downarrow0$. The same probe then adds unconditional momentum variance $b_0/4+c^2/b_0$, obtained by integrating the squared derivative of its normalized amplitude. That variance diverges in this limit. Thus fixing only the total inverse position-noise variance does not fix the back-action resource once such phases are allowed. The [two-budget comparison](selector-gaussian-clock-finite-kick-budget.md) bounds the improvement at finite kick variance and shows when an intermediate probe can help. The role of measurement and kick correlations is established in variational measurement. [Khalili](https://arxiv.org/abs/gr-qc/0607028).

## 4. Independent checks

I optimized the probe strengths directly on a 16-point time grid using the full covariance matrix. At $a=L=1$, the twelve tests with $q=-0.6,0,0.6,1.5$ and $B=0.7,4,20$ matched the analytic optimum within $1.4\times10^{-8}$. The signed cases placed all non-negligible strength at the two ends. The same-sign case placed it at $u=2/3$. I also evaluated (4) on 300 separately generated schedules with signed record weights and verified the lower bound in every case.

For $q=0$, $a=L=1$, and $B=4$, the endpoint result is $V_{\min}=1.440824457$. Spreading the endpoint strengths over two windows of widths $0.08$, $0.02$, $0.005$, and $0.00125$ gave variances $1.621150610$, $1.481647260$, $1.450791004$, and $1.443301527$ after retuning their weights to the same target. I also integrated the phased Gaussian overlap and squared amplitude derivative directly. For $b_0=0.1$ with $c=-1$, they gave the two-probe variance $0.281410256$ and an early momentum kick variance of $10.025$.
