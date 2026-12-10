# Energy-matched probes for the sign of a hidden kick

The Gaussian probe is not optimal for reading the sign of a broad hidden displacement at fixed generator variance. A small sixth-excited-state admixture, together with a finite-mode receiver, improves on the best Gaussian probe even when the Gaussian probe has its own optimal quantum receiver. The improvement is small but exceeds the numerical bracket on the Gaussian benchmark. An exact variational problem over generator probability laws describes the optimum over arbitrary probes.

This extends the [optimal Gaussian-probe sign receiver](selector-gaussian-clock-optimal-kick-sign-receiver.md) and the continuum readability question in [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). The relevant established tools are binary quantum discrimination and the projective speed bound at fixed generator variance. [Helstrom](https://ntrs.nasa.gov/api/citations/19690016211/downloads/19690016211.pdf), [Anandan and Aharonov](https://doi.org/10.1103/PhysRevLett.65.1697).

## Compact optimization over generator laws

Encode a centered Gaussian displacement of standard deviation $s$ by $e^{-izP}$ and guess its actual sign. Impose generator variance at most $K^2$, with the receiver allowed any POVM and an untouched reference. Normalize $K=1$ for the variational problem, equivalently use label width $Ks$ for the original probe. A scalar shift of the generator changes only an overall phase. It is therefore enough to center its spectral law.

For any pure joint input, the translation orbit is characterized up to an isometry of its closed span by the probability law $\mu$ of the centered generator. Its inner products are $\widehat\mu(z-z')$. The equivalent orbit is $\phi_z(p)=e^{-izp}$ in $L^2(\mu)$. Purifying a mixed input and granting the purifying reference can only help, which covers mixed inputs in the lower bound. Conversely, for the canonical generator $P$, any absolutely continuous probability law is realized by taking a momentum amplitude equal to the square root of its density.

Allow the compact relaxation
$$
 \mathcal K=\{\mu:\ \mu\text{ a probability law},\
                      \int p\,d\mu=0,\ \int p^2\,d\mu\le1\}.
$$
Uniform bounded second moments give tightness and uniform integrability of the first moment, while the second-moment bound is weakly closed. For each $L>0$ define
$$
 D_L^\mu=\int_{-L}^L \operatorname{sgn}(z)
                |\phi_z\rangle\langle\phi_z|\,dz,\qquad
 c_L(\mu)=\frac{L-\|D_L^\mu\|_1/2}{\sqrt{2\pi}}.
$$
The function $c_L$ is weakly continuous on $\mathcal K$. Approximate the integral by a common finite quadrature on the two half intervals. The trace-norm approximation is uniform in $\mu$ because
$\|\phi_z-\phi_{z'}\|\le |z-z'|$ under the second-moment bound, and the difference of two pure-state projections has trace norm at most twice the vector difference. For the finite quadrature the trace norm is determined by the Gram matrix with entries $\widehat\mu(z-z')$, which are continuous under weak convergence. The nonzero eigenvalues are those of the corresponding finite matrix obtained by inserting the Gram square root on each side of the diagonal signed weights.

Let $c(\mu)=\sup_L c_L(\mu)$. This is the optimal flat-weight sign loss divided by $\sqrt{2\pi}$. For a fixed law, take weak-* limits of receiver effects minimizing the losses on increasing bounded intervals, using boundedness of the effects and continuity of every restricted trace-class pairing. Monotone convergence gives the flat loss of the limiting receiver. Compactness of $\mathcal K$ and the increasing family $c_L$ then give
$$
 \min_{\mu\in\mathcal K}c(\mu)
   =\lim_{L\to\infty}\min_{\mu\in\mathcal K}c_L(\mu)
   =: C_* .
 \tag{1}
$$
For the second equality, take a convergent subsequence of minimizers of $c_L$ and test any fixed smaller interval. The minimum in the compact relaxation is achieved. The [spectral readability result](selector-gaussian-clock-generator-spectrum-readability.md) proves that every minimizing law has a square-integrable density, so a canonical probe realizes a minimum.

The canonical clock has the same optimal coefficient. To see this, convolve any minimizing law with a narrow centered Gaussian of variance $\delta^2$ and scale the generator by $\gamma=(1+\delta^2)^{-1/2}$ to restore its second-moment bound. The convolved spectral law is realized by a canonical wavefunction. Its translation orbit is isometric to the cyclic span of the product orbit of the original law and the auxiliary Gaussian law, because their overlaps multiply. A receiver on that product can use only the original factor. Compressing that receiver onto the cyclic span gives a valid receiver on the canonical orbit, with flat cost at most $c(\mu)/\gamma$. Letting $\delta$ tend to zero shows that the relaxed coefficient is approachable with ordinary wavefunctions. An optimal law in the relaxation can be chosen symmetric: superpose the two cyclic orbits with law $\mu$ and its reflection in orthogonal summands and use the mirrored receiver in the reflected summand. The spectrum is the average and the error is unchanged. Positive finite cost also forces saturation of the variance constraint in a minimizing law, since a strict variance slack could be used to enlarge the generator and reduce the flat cost.

For the Gaussian label of finite width $s$, the rescaled error is the flat loss with weight $\exp[-z^2/(2s^2)]$. Uniformly over probes it is at least $e^{-L^2/(2s^2)}\min_{\mu\in\mathcal K}c_L(\mu)$. The opposite limiting bound follows by taking a fixed canonical probe and receiver approaching the relaxed flat minimum above. Thus, putting back $K$,
$$
 \lim_{Ks\to\infty} Ks\,P_{\rm err}^{\rm opt}(K,s)=C_* .
 \tag{2}
$$
The optimum here includes the probe and receiver, so (2) also covers probes optimized separately at each width. The [projective-speed lower bound](selector-gaussian-clock-optimal-kick-sign-receiver.md#generator-variance-bound-for-arbitrary-probes) gives $C_*\ge0.11385739\ldots$.

## A finite-mode receiver beating the Gaussian probe

Use the position wavefunction
$$
 \psi_\alpha(x)=\frac{(2\pi)^{-1/4}e^{-x^2/4}}{\sqrt{1+\alpha^2}}
             \left[1+\alpha\,\frac{\operatorname{He}_6(x)}{\sqrt{720}}\right],
 \qquad
 \alpha=\frac{3}{2000},\qquad
 \operatorname{He}_6(x)=x^6-15x^4+45x^2-15 .
 \tag{3}
$$
This is a vacuum and sixth oscillator state superposition in the scale where the vacuum position variance is one. Its momentum variance is
$$
 K_\alpha^2=\frac{1+13\alpha^2}{4(1+\alpha^2)}
              =0.2500067499848127\ldots .
$$
The cross term vanishes because the square of momentum changes the oscillator level by at most two. The state is even and real, so the mean momentum vanishes. Dilating its spatial scale by $K_\alpha/K$ makes the momentum standard deviation exactly $K$.

For a real translated probe, define the flat signed kernel
$$
 T_\alpha(x,y)=\int_{\mathbb R}\operatorname{sgn}(z)
                        \psi_\alpha(x-z)\psi_\alpha(y-z)\,dz .
$$
Let $B_0$ be the position-sign decision observable. Keep it outside a finite-dimensional span $P$ which splits across the two position signs. On that span use the sign of $P T_\alpha P$. The resulting upper coefficient in the original units of $Ks$ is
$$
 \frac{K_\alpha}{\sqrt{2\pi}}
 \left[
  \langle |X|\rangle_{\psi_\alpha}-
  \frac12\left(\|P T_\alpha P\|_1-\operatorname{tr}(B_0 P T_\alpha P)\right)
 \right].
 \tag{4}
$$
The first term is the flat loss of measuring position and reporting its sign: for each position noise value the displacement labels yielding a wrong sign form an interval of length equal to its absolute value. The finite-dimensional change in decision observable gives the second term by the trace-norm argument of the Gaussian-probe receiver.

Use normalized Legendre modes of degrees zero through three on each cell of width $1/4$ in $[-12,12]$, so $P$ has rank 384 and no cell straddles zero. For (3) the absolute position moment and the trace-norm gain are
$$
 \langle |X|\rangle_{\psi_\alpha}=0.7981576767290794\ldots,\qquad
 \|P T_\alpha P\|_1-\operatorname{tr}(B_0 P T_\alpha P)
     =0.3006984760260\ldots .
$$
Equation (4) gives $0.1292208323443\ldots$. By contrast, the [Gaussian receiver bounds](selector-gaussian-clock-optimal-kick-sign-receiver.md#numerical-bracket) give an energy-matched coefficient of at least $0.129222455$ for every pure Gaussian probe even with its optimal quantum receiver. The minimum-uncertainty Gaussian with $\operatorname{sd}P=K$ has position noise $1/(2K)$, yielding half the coefficient in those bounds when expressed in units of $Ks$. Other pure Gaussian covariances reduce to the same displaced-vacuum experiment under a Gaussian unitary at the same variance. A mixed Gaussian probe at the same variance can be purified and tested with the purification, whose pure Gaussian translation orbit has the same variance. The known Gaussian coefficient therefore lower-bounds the mixed case as well. The explicit non-Gaussian probe proves $C_*<0.12922084$. A [uniform lower bound](selector-gaussian-clock-sign-probe-dual-bound.md) puts the coefficient above $0.1292190875$. The minimizing law remains to be determined.

## Checks on the comparison

Write $x=m+u$, $y=m-u$ in the kernel, where $m=(x+y)/2$. Expand the two polynomial factors in (3) against a standard normal variable $Z$ with signed moments $S_k(m)=\mathbb E[Z^k\operatorname{sgn}(m-Z)]$. These obey $S_0=\operatorname{erf}(m/\sqrt2)$, $S_1=-2\varphi(m)$ and $S_k=(k-1)S_{k-2}-2m^{k-1}\varphi(m)$, where $\varphi$ is the standard normal density. This computes the kernel directly under the Gaussian product envelope. Twelve-point quadrature in each position variable projects it onto the specified modes. The kernel is analytic in either variable and has modulus less than two on a complex circle of radius one around any real midpoint with the other variable real. This follows by Cauchy–Schwarz in the translation integral and bounding the shifted Gaussian-polynomial norm, using $|\operatorname{He}_6(x+iy)|\le(|x|+1)^6+15(|x|+1)^4+45(|x|+1)^2+15$ for $|y|\le1$. The Taylor polynomial of degree 20 in either variable times a degree-three basis function lies within quadrature exactness. The remainder is at most $2(1/8)^{21}/(1-1/8)$ on a half-cell. With normalized basis functions, the resulting trace-norm allowance on the projected matrix is below $3\times10^{-15}$ before floating-point rounding.

An independent matrix calculation integrated the translated probe amplitudes first, then formed the signed outer products and integrated over label intervals. It gave coefficients $0.1292208323443291$ and $0.1292208323443294$ at two label quadrature resolutions. The omitted label tails were bounded by projection norm in the active position window, at separation at least 14 from that window. The optimal Gaussian comparator was evaluated previously by the independent finite-label trace-norm lower bound. The gap persists with conservative rounding of both values.
