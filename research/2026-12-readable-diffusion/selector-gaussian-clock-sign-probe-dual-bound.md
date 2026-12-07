# How accurately a clock can read the sign of a hidden kick

A clock with a regular unitary shift orbit can read a binary kick label exactly only if the two label supports have a positive gap. A gap is sufficient if the probe can be chosen freely with finite generator variance. A Gaussian kick has sign supports that meet at zero. Even with a continuum of generator values and an arbitrary receiver, a clock of bounded generator variance therefore retains a sign error. For a broad Gaussian kick, the optimum over probes and receivers obeys
$$
 0.1292190875 < C_* < 0.12922084,\qquad
 C_*=\lim_{Ks\to\infty}Ks\,P_{\rm err}^{\rm opt}(K,s),
$$
where $K$ bounds the generator standard deviation and $s$ is the kick standard deviation. The lower endpoint comes from a bound over all generator laws. The upper endpoint comes from the [explicit non-Gaussian probe and receiver](selector-gaussian-clock-energy-matched-sign-probe.md#a-finite-mode-receiver-beating-the-gaussian-probe). The optimizing law remains undetermined. This addresses the shift-only hidden-label model in the continuum question of [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11).

## Exact readability requires separated supports

Let $\nu_\pm$ be the two kick laws conditioned on the binary label, each with positive prior probability. Write $S_\pm=\operatorname{supp}\nu_\pm$. After purification, an input with generator law $\mu$ has a unitary orbit $\phi_z(p)=e^{-izp}$ in $L^2(\mu)$. The conditional mixed states are $\rho_\pm=\int |\phi_z\rangle\langle\phi_z|\,d\nu_\pm(z)$. A perfect receiver exists exactly when these states have orthogonal supports. Indeed, a binary effect that succeeds with certainty must be the identity on one support and zero on the other, and the support projections implement the converse. Equivalently,
$$
 \operatorname{tr}(\rho_+\rho_-)
   =\iint |\widehat\mu(z-z')|^2\,d\nu_+(z)\,d\nu_-(z')=0 .
$$
Continuity of the integrand and the definition of support make this equivalent to $\widehat\mu(z-z')=0$ for every $z\in S_+$ and $z'\in S_-$. Since $\widehat\mu(0)=1$ and $\widehat\mu$ is continuous, there must be a positive distance between $S_+$ and $S_-$. This argument uses only a normalized input and a strongly continuous unitary orbit, so it also rules out exact readout by a normal probe of unbounded generator variance. Purification grants the receiver extra access, so impossibility there covers mixed inputs with any originally allowed reference. [Helstrom, quantum detection and estimation theory](https://ntrs.nasa.gov/api/citations/19690016211/downloads/19690016211.pdf).

Conversely, if the supports have distance $\Delta>0$, take a canonical position wavefunction confined to an interval of width $\Delta$. For instance the normalized first Dirichlet sine on that interval, extended by zero, has momentum variance $(\pi/\Delta)^2$ in units $\hbar=1$. Translations whose labels differ by at least $\Delta$ have zero overlap. The criterion then gives exact readout. Thus a positive label gap is necessary and sufficient for the existence of some regular, finite-variance clock that reads the binary label exactly. For a Gaussian sign, exact recovery requires leaving this encoding model, for example by giving the receiver access to a separate readable record of the sign.

[The variance cost of exact readout across a kick interval](selector-gaussian-clock-kick-gap-variance.md) gives the sharp variance limits for one kick difference, a shrinking interval of differences, and a half-line of differences.

## A bound uniform over probes and receivers

Measure generator values in units of $K$ and kick values in reciprocal units. Then $\int p^2\,d\mu(p)\le1$ after centering the generator. For $L>0$ put
$$
 D_L^\mu=\int_{-L}^L\operatorname{sgn}(z)
                   |\phi_z\rangle\langle\phi_z|\,dz,\qquad
 c_L(\mu)=\frac{L-\|D_L^\mu\|_1/2}{\sqrt{2\pi}} .
$$
In the [variational formula for the broad-label coefficient](selector-gaussian-clock-energy-matched-sign-probe.md#compact-optimization-over-generator-laws), $C_*=\sup_L\inf_\mu c_L(\mu)$. A bound on the trace norm at any single $L$ yields a lower bound on $C_*$. At finite width, in the same units, $Ks\,P_{\rm err}^{\rm opt}(K,s)\ge e^{-L^2/[2(Ks)^2]}\inf_\mu c_L(\mu)$. The factor comes from the minimum Gaussian density weight on $[-L,L]$, applied to the nonnegative loss of any receiver.

Use the kick-label space $\mathcal H_L=L^2([-L,L],dz)$ and the Hilbert-Schmidt operator
$$
 (Tf)(p)=\int_{-L}^L e^{-izp}f(z)\,dz,\qquad
 D_L^\mu=T\mathsf S T^*,\qquad
 (\mathsf S f)(z)=\operatorname{sgn}(z)f(z).
$$
Let $P$ be any finite-rank orthogonal projection commuting with $\mathsf S$, $Q=I-P$, and $\mathsf S_P$ the restriction of $\mathsf S$ to $P\mathcal H_L$. Set $v_p=P e^{ipz}$ and $G=\int v_pv_p^*\,d\mu=P T^*T P$, restricted to $P\mathcal H_L$. The polar decomposition of $TP$ identifies the norm of the retained signed operator with $\|G^{1/2}\mathsf S_P G^{1/2}\|_1$. For any Hermitian matrix $Z\succeq\pm\mathsf S_P$, this is at most $\operatorname{tr}(GZ)$. In fact if $X$ is Hermitian and $Y\succeq\pm X$, then the traces on the positive and negative spectral spaces of $X$ give $\operatorname{tr}Y\ge\|X\|_1$. Apply this to the congruences of $Z$ and $\mathsf S_P$ by $G^{1/2}$. [Watrous, semidefinite formulations for the trace norm](https://arxiv.org/abs/1207.5726).

There are no cross terms between $P$ and $Q$ because they commute with $\mathsf S$. The discarded signed operator has trace norm at most $\|TQ\|_{\rm HS}^2=2L-\operatorname{tr}G$. Combining the two bounds gives
$$
 \|D_L^\mu\|_1
 \le \int \big[2L+\langle v_p,(Z-I)v_p\rangle\big]\,d\mu(p).
 \tag{1}
$$
It follows that a single feasible $Z$ and constants $\alpha,\beta$ satisfying
$$
 \beta\ge0,\qquad
 F(p):=2L+\langle v_p,(Z-I)v_p\rangle-\beta p^2\le\alpha
 \quad\text{for all real }p
 \tag{2}
$$
certify
$$
 C_* \ge \inf_\mu c_L(\mu)\ge
 \frac{L-(\alpha+\beta)/2}{\sqrt{2\pi}} .
 \tag{3}
$$
The bound covers unbounded momentum supports, arbitrary generator laws, and arbitrary detector dimension. The projection acts on the kick interval. At fixed $L$ its discarded norm can be made uniformly small. For example, project onto constants on cells of width $h$ that respect the sign split. Approximation by the exponential at each midpoint bounds the discarded squared norm for $e^{ipz}$ by $Lh^2p^2/6$. Integrating over $\mu$ makes the error in $\|D_L^\mu\|_1$ due to this projection at most $Lh^2/6$.

## Interval certificate

Take $L=10$ and the first $21$ normalized Legendre modes on each half interval. The positive modes are $\sqrt{(2j+1)/L}\,P_j(2z/L-1)$ for $j=0,\ldots,20$, and the negative modes are their reflections. For real $p$, the projected coefficients on the positive half are
$$
 g_j(p)=\sqrt{L(2j+1)}\,i^j e^{ik}j_j(k),\qquad k=Lp/2 ,
$$
where $j_j$ is the spherical Bessel function. The negative half has the conjugate coefficients. In the symmetric and antisymmetric basis, $\mathsf S_P$ exchanges the two halves. Take $Z=\operatorname{diag}(A,B)$ for real symmetric $21$-by-$21$ matrices. Feasibility for both signs follows from positivity of the block matrix with diagonal blocks $A,B$ and identity off-diagonal blocks. In this basis (2) becomes
$$
 F(p)=2L+2\big[(\Re g)^T(A-I)\Re g+(\Im g)^T(B-I)\Im g\big]-\beta p^2 .
$$
The coefficient formula follows from the Legendre expansion of the plane wave. [NIST DLMF, Eq. 10.60.7](https://dlmf.nist.gov/10.60.E7).

The [rational certificate](selector-gaussian-clock-sign-probe-dual-certificate.json) stores the upper triangles of $A$ and $B$ in row order, scaled by the common denominator $10^{10}$. It gives $\alpha=19.0282648945$ and $\beta=0.3239266683$. The [verifier](verify-sign-probe-dual-certificate.py) checks the block positivity using integer elimination and checks (2) using 65-decimal interval arithmetic. These checks use only integer and interval arithmetic.

For momentum tails, let $\rho$ be the larger absolute row-sum norm of $A-I$ and $B-I$. Then $\|Z-I\|\le\rho$ and $F(p)\le2L(1+\rho)-\beta p^2$, which suffices for $|p|\ge106$. Since $F$ is even, it remains to check $[0,106]$. The derivative estimate $\|\partial_p^k v_p\|\le\sqrt{2L}\,L^k$ gives
$$
 |F''|\le 2L\rho(2L)^2+2\beta,\qquad
 |F^{(4)}|\le 2L\rho(2L)^4 .
$$
On a cell of width $h$, linear interpolation has error at most $\sup|F''|h^2/8$. The cubic Hermite interpolant has Bernstein coefficients $F(a)$, $F(a)+hF'(a)/3$, $F(b)-hF'(b)/3$, $F(b)$ for endpoints $a,b$, and error at most $\sup|F^{(4)}|h^4/384$. The verifier subdivides until one of these two bounds succeeds on each cell. It encloses the spherical Bessel functions by an alternating series with a next-term remainder for $0\le k<1$, and by the interval recurrence for $k\ge1$. [NIST DLMF, spherical Bessel series and recurrences](https://dlmf.nist.gov/10.53), [DLMF §10.51](https://dlmf.nist.gov/10.51).

Run from this directory with Python and mpmath installed.

~~~sh
python verify-sign-probe-dual-certificate.py
~~~

The check certified the entire interval in 6,129 cells and enclosed the right-hand side of (3) at $0.12921908759992814586\ldots$. With the constructed receiver this puts the broad-label optimum within $1.76\times10^{-6}$ of the best upper bound. For a Gaussian of finite width, (3) also gives $Ks\,P_{\rm err}^{\rm opt}(K,s)>0.1292190875\,e^{-50/(Ks)^2}$ for $Ks>0$. This uniform bound allows the probe and receiver to be redesigned for each kick width.
