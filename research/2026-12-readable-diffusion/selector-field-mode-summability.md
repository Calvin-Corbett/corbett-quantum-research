# Spatial summability for a continuous field reader

A field can have a convergent detector-timing calculation and convergent outputs on every finite set of spatial modes, while the full output has no density operator on the original Fock space. For the linear homodyne models here, the spatial criterion is summability of the squared one-particle coupling strengths. A separate sum of squared commutators controls the error from switching the detector in time. The two sums can have different convergence.

This advances the field part of [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11) from the [single canonical oscillator](selector-switched-canonical-homodyne.md). The vacuum homodyne representation and additive Gaussian displacement channel are standard. The calculation combines them with a time-switching bound and an explicit obstruction to a normal field output. For background see [Bouten, van Handel and James](https://arxiv.org/abs/math/0601741), [Holevo and Werner](https://arxiv.org/abs/quant-ph/9912067), and [Araki and Yamagami](https://doi.org/10.2977/prims/1195183576) on the general representation problem for quasifree CCR states.

## 1. When the field output is a density operator

Let the system be bosonic Fock space over a separable complex one-particle space $\mathfrak h$. Write $\Phi(f)=[a(f)+a^\dagger(f)]/\sqrt2$ and take the inner product linear in the second slot. Then
$$
[\Phi(f),\Phi(g)]=i\operatorname{Im}\langle f,g\rangle I,\qquad
W(f)W(g)=e^{-i\operatorname{Im}\langle f,g\rangle/2}W(f+g),\quad W(f)=e^{-i\Phi(f)}.
$$
Couple independent vacuum fields to the deterministic linear observables $\Phi(f_j(t))$. The input spectral variables used below are the conjugate field quadratures $W^j_t$, independent standard Wiener processes in vacuum. The measured outgoing homodyne quadrature is the other field quadrature.

For a finite detector cutoff the operator on a conjugate-field sample is a scalar phase times $W(G_t)$, with
$$
G_t=\sum_j\int_0^t f_j(s)\,dW^j_s.
$$
This follows by composing Weyl increments. Discarding the record gives the channel that averages conjugation by $W(G_T)$. On the vacuum input it is a mixture of coherent states with displacement $-iG_T/\sqrt2$.

Suppose
$$
A_T=\int_0^T\sum_j\|f_j(t)\|^2\,dt<\infty.
\tag{1}
$$
The series then defines a continuous Hilbert-valued Gaussian martingale, and $\mathbb E\|G_T\|^2=A_T$. The time-ordered phase is
$$
\frac12\sum_j\int_0^t \operatorname{Im}\langle G_s,f_j(s)\rangle\,dW^j_s.
$$
It exists in $L^2$ because its integrand without the prefactor meets
$$
\mathbb E\int_0^T\sum_j|\operatorname{Im}\langle G_s,f_j(s)\rangle|^2\,ds
\le \int_0^T\mathbb E\|G_s\|^2\sum_j\|f_j(s)\|^2\,ds=A_T^2/2.
$$
For a simple temporal partition the phase is the left stochastic sum obtained from the Weyl relation. Passing to its Itô limit and using strong continuity of Weyl displacements constructs adapted unitaries. Convergence in probability of the bounded unitary multipliers on the conjugate-field spectral space yields strong convergence on the joint Hilbert space. Homodyne measurement of the outgoing commuting algebra then gives a normal record instrument. In particular the cutoff instruments converge on each fixed normal input with reference, by applying the same homodyne measurement to the converging joint states. The record consists of output field values that can be copied after emission.

Conversely, assume each finite set of spatial modes sees finite total covariance and consider a vacuum input. It suffices to test projections onto the first $K$ modes of any complete orthonormal basis. For the block of modes $M+1$ through $K$, let $P_{M,K}$ be the one-particle projection and $C_{M,K}$ the covariance of $P_{M,K}G_T$ in the underlying real Hilbert space. The probability that the whole block is vacuum is
$$
\mathbb E e^{-\|P_{M,K}G_T\|^2/2}
=\det\nolimits_{\mathbb R}(I+C_{M,K})^{-1/2}.
\tag{2}
$$
If $A_T=\infty$, for each fixed $M$ the trace of this covariance diverges as $K\to\infty$. Since $\det(I+C)\ge1+\operatorname{tr}C$ for positive $C$, the probability in (2) tends to zero. A normal state matching all finite-mode outputs would assign zero probability to the projector $Q_M$ for vacuum in all modes above $M$, by continuity on the decreasing block-vacuum projectors. But $Q_M$ increases strongly to the identity as $M\to\infty$. This contradicts normalization. In fact the cutoff vacuum outputs tend to trace distance one, with the convention of half the trace norm, from every fixed normal field state. For any such comparison state choose $M$ with its $Q_M$ expectation close to one. For the cutoff states the same expectation is at most the probability of vacuum in $M+1,\ldots,K$, and that probability converges to (2) before taking $K$ large.

Thus (1) is necessary and sufficient in this class for a normal Fock-space output and hence for a normal Fock-space record instrument. The necessity uses the unconditional vacuum output alone. The finite-mode outputs themselves do converge in trace norm on a vacuum input, since each finite projected Gaussian displacement converges and the coherent-state density varies continuously with its displacement. If a deterministic quadratic system evolution is unitarily implemented, the same construction and criterion apply to its interaction-picture linear coefficients.

## 2. Switching time has a different bound

Take $f_j$ constant in the interaction picture and write $a=\sum_j\|f_j\|^2$ and $c_{ij}=\operatorname{Im}\langle f_i,f_j\rangle$. When $0<a<\infty$, use one detector port per time, with a slot of length $h\lambda_j$ for channel $j$ in each cycle of length $h$, where $\lambda_j=\|f_j\|^2/a$ for nonzero couplings. In its slot use $\Phi(f_j)/\sqrt{\lambda_j}$, reversing the sign halfway through. The one-particle norm of the active coupling coefficient is $\sqrt a$. Sign correction and rescaling of time identify this one physical output per cycle with countably many labelled paths on the common clock. The same real transformation of temporal modes maps the conjugate input to independent reference Wiener paths. Because the slots fit inside a cycle, the exact signed report can be published with latency at most $h$. The constant mode in each slot remains vacuum and independent of the system output when the controls are fixed.

Define $D(u)$ by applying $W(f_j u_j)$ in the order of increasing $j$ in one cell. At a finite cutoff the Weyl law gives
$$
D(u)D(v)=e^{-i\sum_{i<j}c_{ij}u_i v_j}D(u+v).
$$
The switched cycle unitary is $D(W_h)$. The simultaneous cycle has the same $D(W_h)$ times the field phase $e^{-iJ_h}$, with
$$
J_h=\sum_{i<j} c_{ij}\int_0^h W^j_t\,dW^i_t,\qquad
\mathbb E J_h=0,\qquad
\mathbb E J_h^2=\frac{h^2}{2}\sum_{i<j}c_{ij}^2 .
\tag{3}
$$
The phase follows from the left sums for successive time-ordered products. Different integrals in (3) are orthogonal by Itô isometry and independence of the Wiener coordinates. Under finite $a$, $\sum_{i<j}c_{ij}^2\le a^2/2$. The cutoff switched unitaries converge through the Hilbert-valued Gaussian displacement and their relative scalar phase from ordering the Weyl factors. That phase, a sum of constants times $W_h^i W_h^j$, converges in $L^2$ by the same square-sum bound. The partial-slot displacement in the physical clock is a continuous Hilbert-valued martingale with finite total quadratic variation. The ordered phase up to the end of the slot accumulation is a continuous stochastic integral against this martingale, so the construction also has the completed-cycle limit from the left.

The vacuum isometries for the two versions have scalar overlap $\mathbb E e^{-iJ_h}$ times identity on the system. With $J'_h$ an independent copy, $1-|\mathbb E e^{-iJ_h}|^2=\mathbb E[1-\cos(J_h-J'_h)]\le\operatorname{Var}(J_h)$. Therefore for $T=nh$ the operational distance of the two complete signed record instruments is bounded by
$$
d_{\mathrm{op}}\le \min\left\{1,\sqrt{\frac{Th}{2}\sum_{i<j}c_{ij}^2}\right\}.
\tag{4}
$$
Here the distance includes the final field system, the reported classical data and an arbitrary input reference. The scalar overlap multiplies across fresh cycles. The argument holds with common feedback at cycle boundaries, since corresponding dilated controls preserve the overlap at each history. The record measurement and disposal of any control environment can only reduce trace distance. The coefficient in (4) is also the leading square-root coefficient for the purified-vector trace distance when the commutator sum is positive, by $J_h\stackrel{\mathrm{law}}{=}hJ_1$ and the second moment expansion of its characteristic function. This supplies an upper bound on the reported-instrument distance.

## 3. A cutoff that passes the timing test and fails the field test

Take paired probes $g_{q,k}Q_k,g_{p,k}P_k$ on independent modes, with $g_{q,k}=k^{-1/2}$ and $g_{p,k}=k^{-3/2}$. The sum in (4) converges to $\sum_k k^{-4}$. Every finite cutoff therefore obeys the same $O(\sqrt h)$ bound, although $a=\sum_k(k^{-1}+k^{-3})$ diverges. For $T=1$, the probability of vacuum in modes $M+1,\ldots,K$ is
$$
\prod_{k=M+1}^{K}\big[(1+k^{-1})(1+k^{-3})\big]^{-1/2}
\le\sqrt{\frac{M+1}{K+1}}.
$$
This tends to zero for every fixed $M$. The exact unsigned unconditional channel agrees between the switched and simultaneous versions at each cutoff and completed cycle, so making the switching faster cannot restore a normal vacuum output. The same obstruction is possible with all commutators zero, by dropping the momentum probes. Changing the position strengths to $g_{q,k}=k^{-1}$ makes the squared strengths summable and restores the normal instrument.

For an example with a spatial response, use real standing modes of a massive scalar field on a $d$-dimensional torus with $\omega_k\asymp\langle k\rangle$. A diagonal position-field monitor with Fourier response $R(k)$ has strengths proportional to $R(k)/\sqrt{\omega_k}$ in the interaction picture. Under $|R(k)|\asymp\langle k\rangle^{-s}$, condition (1) is $s>(d-1)/2$. For a momentum-field monitor with strengths proportional to $\sqrt{\omega_k}R(k)$ it is $s>(d+1)/2$. In particular a spatially white position-field monitor already fails in one dimension. These tests use the finite-volume mode probes, the free interaction picture and a fixed positive measurement duration.

Finite mean energy injection is a stronger condition. For vacuum and physical energy $d\Gamma(\omega)$, the added energy is $\frac12\int_0^T\sum_j\|\omega^{1/2}f_j(t)\|^2dt$, by the coherent displacement formula and monotone convergence. The corresponding thresholds in the torus example are $s>d/2$ and $s>(d+2)/2$. The normality criterion concerns whether a density operator exists even if the mean energy of that state is infinite.

## 4. Numerical checks

For a nondisjoint three-probe test on two modes, take $f_1=e_1$, $f_2=i e_1+e_2/2$, and $f_3=(1+i)e_1+i e_2$. The commutator squares sum to $2.25$. I discretized the area into 96 time increments. For its symmetric standard-Gaussian quadratic-form matrix $R$, the finite approximation has variance $2\operatorname{tr}R^2$ and squared characteristic modulus $\det(I+4R^2)^{-1/2}$. The former matched the finite-partition variance from (3) with factor $95/96$. At $T=1$ the resulting purified-vector distances divided by $\sqrt h$ were $0.99286,1.02472,1.04016,1.04771$ for $h=0.2,0.1,0.05,0.025$, below the continuous-time upper bound $1.06066$.

For the diagonal example at $T=1$ and $h=0.01$, the exact product of the canonical one-mode phase overlaps gives purified-vector distance about $0.07346$ at all four cutoffs $K=64,1024,16384,65536$. Over the same cutoffs the vacuum probabilities beyond mode eight were $0.37085,0.09338,0.02336,0.01168$. The summable position-strength control gave $0.94719,0.94028,0.93985,0.93983$.
