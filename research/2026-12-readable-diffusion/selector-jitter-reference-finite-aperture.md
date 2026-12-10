# Finite apertures for a shared-jitter continuum clock

A shared reference can cancel common timing jitter when both pointers reach the reader. A finite preparation aperture reserves momentum variance just to confine the common coordinate. A finite readout aperture can erase both pointers before subtraction. These constraints produce separate bounds, one on timing precision and one on capture probability. The [differential-meter construction](selector-differential-clock-before-capture.md) treats joint access before the common-coordinate window and bounds coherent readers with localized couplings.

This extends the [jitter reference and momentum bound](selector-jitter-reference-momentum-threshold.md) for the continuum question in [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). At latent time $r$, the private position vector $Q$ is translated by $rd+Bz$, where $d\ne0$, $z$ is standard normal, and $N=BB^T$ is the shift covariance. The shift value is hidden. Let $P$ be the conjugate momentum vector in units with $\hbar=1$, let $M$ be its symmetric covariance, and impose $\operatorname{tr}M\le K^2$ in the carrier frame. The pointer state can be mixed and include ancillas. A release slot can carry its own independent, smoothly varying time information.

## 1. A finite RMS preparation aperture

Let $U$ have orthonormal columns selecting the confined directions. Require
$$
 \operatorname{Cov}(U^T Q)\preceq S_U,\qquad S_U>0 .
$$
For any vector $v$, Robertson's inequality applied to $v^TP$ and $b^TU^TQ$ gives $\operatorname{Var}(v^TP)\ge (b^TU^Tv)^2/(4b^TS_U b)$ for each $b$. Maximizing over $b$ yields
$$
 M\succeq A,\qquad A=\tfrac14 U S_U^{-1}U^T .
$$
Thus at most $\ell=K^2-\operatorname{tr}A$ remains as free momentum variance. Assume $\ell>0$ and set $G=A+\ell I$. The sharp squared inverse width is
$$
 J_A=d^T\bigl(N+(4G)^{-1}\bigr)^{-1}d .                         \tag{1}
$$
For arbitrary input and receiver the pointer trace distance is at most $\tfrac12\sqrt{J_A}|r-r'|$. Gaussian position readout attains, or approaches, variance $1/J_A$ under the same budgets. The Gaussian also makes the infinitesimal fidelity bound sharp. [Robertson](https://doi.org/10.1103/PhysRev.34.163).

For the upper bound, write $M=A+H$ with $H\ge0$ and $\operatorname{tr}H\le\ell$. In the [shifted-noise purification](selector-jitter-reference-momentum-threshold.md#1-a-sharp-width-under-a-total-momentum-budget), the squared speed for a noise-coordinate shift $a$ is
$$
 (d-Ba)^TM(d-Ba)+\|a\|^2/4
 \ \le\
 (d-Ba)^TG(d-Ba)+\|a\|^2/4 .
$$
The positive matrix $H$ is bounded by $\ell I$, which gives the inequality. The minimizing $a_*$ satisfies $a_*=4 B^TGv_*$ for $v_*=d-Ba_*$. Thus $4Gv_*=(N+(4G)^{-1})^{-1}d$ and the minimum is $J_A/4$. This is the squared-speed upper bound for every input and also gives the stated finite-separation trace-distance bound. [Escher et al.](https://arxiv.org/abs/1207.3307).

The same minimizing shift gives a preparation attaining the bound. Set $e=v_*/\|v_*\|$ and $M_*=A+\ell ee^T$. Since $M_*v_*=Gv_*$, the stationarity equation holds with $M_*$ in place of $G$, and the minimizing quadratic has the same value. If $M_*>0$, prepare the real pure Gaussian of position covariance $S=(4M_*)^{-1}$. It obeys the aperture cap because $S^{-1}\succeq U S_U^{-1}U^T$ implies $U^T S U\preceq S_U$ by the induced norm bound for $S^{1/2}U S_U^{-1/2}$. The Gaussian position distribution has covariance $N+S$. Its minimum-variance linear estimate of $r$ has squared inverse width $d^T(N+S)^{-1}d=J_A$, and this is also the coefficient in the Gaussian fidelity formula. For singular $M_*$ use $(1-b)M_*+b(A+\ell I/n)$ in $n$ modes and let $b\downarrow0$. These inputs keep the same trace and aperture constraint. The limiting optimization is continuous, since the minimizing noise-coordinate quadratic has an always positive $\|a\|^2/4$ term. [Monras](https://arxiv.org/abs/1303.3682).

## 2. Common-motion aperture with two pointers

For one signal pointer and one reference, use common and differential coordinates
$$
 Q_+=(Q_s+Q_R)/\sqrt2,\qquad Q_-=(Q_s-Q_R)/\sqrt2 .
$$
In the order $(-,+)$ the signal vector is $d=(1,1)/\sqrt2$, and exactly common component shifts of standard deviation $\tau$ give plus-coordinate noise variance $\nu=2\tau^2$. An RMS cap $\operatorname{Var}Q_+\le R^2$ reserves $m_R=1/(4R^2)$ of the momentum variance. Equation (1) specializes to
$$
 J_{\rm RMS}=2(K^2-m_R)+\frac{1}{2(\nu+1/(4K^2))}.
                                                               \tag{2}
$$
For $K^2>m_R$, the Gaussian in §1 is a finite-width state here. The rank-one allocation has a nonzero differential component, so $M_*$ is positive definite and attains (2) with no divergent unused mode.

A hard preparation slit $|Q_+|\le R$ has a different constant. For finite kinetic variance its pointer wavefunction vanishes at the edges in the Sobolev trace sense. For $v_+\ne0$, shear coordinates to $(Q_--(v_-/v_+)Q_+,Q_+)$, in which the directional momentum $v^TP$ differentiates only the second coordinate with coefficient $v_+$. A phase along that coordinate removes the mean momentum. Apply the lowest Dirichlet eigenvalue of $[-R,R]$ on each line and integrate over the other coordinates. This gives
$$
 {\rm Var}(v^TP)\ge m_D v_+^2,\qquad
 m_D=\frac{\pi^2}{4R^2}.
$$
For $v_+=0$ this is positivity of variance. The argument holds for Hilbert-space-valued wavefunctions, including purifications. Thus $M\succeq m_D e_+e_+^T$ and the same all-receiver argument gives an upper bound on the attainable timing precision,
$$
 J_{\rm upper}=2(K^2-m_D)+\frac{1}{2(\nu+1/(4K^2))}.           \tag{3}
$$
Here $\sqrt{J_{\rm upper}}/2$ bounds the maximum pointer speed in trace distance. The sharp one-dimensional support uncertainty is established. [Schürmann and Hoffmann](https://arxiv.org/abs/0811.2582).

For $K^2>m_D$, prepare the common-coordinate ground state $\chi_R(q)=R^{-1/2}\cos(\pi q/(2R))$ inside the slit and zero outside, and an independent real Gaussian in the differential coordinate using the remaining momentum variance. The common position variance is $v_\chi=R^2(1/3-2/\pi^2)$. Reading the two coordinates and taking the inverse-variance weighted estimate gives noise variance $1/J_{\rm read}$, with
$$
 J_{\rm read}=2(K^2-m_D)+\frac{1}{2(\nu+v_\chi)} .
                                                               \tag{4}
$$
The common output is the convolution of the slit density with Gaussian jitter. The inverse-variance calculation uses only its second moment. Smooth compactly supported approximants to the slit ground state can reproduce these budgets with arbitrarily small slack in kinetic variance. The comparison budgets second moments.

The ratio $J_{\rm read}/J_{\rm upper}$ lies between $(\nu+1/(4K^2))/(\nu+v_\chi)$ and one. Consequently the hard-slit bound becomes sharp in the large-common-jitter regime $\nu/R^2\to\infty$, including near the minimum confinement budget. For smooth release slots and $\Delta/h\to0$, the [paired-bin lower bound](selector-jitter-reference-momentum-threshold.md#2-what-this-means-for-a-continuum-bin-record) gives error at least $(m-1)/(8m)\min(1,1/(\Delta\sqrt{J_{\rm upper}}))$ on $m\ge2$ complete bins. The position read has error at most $1/(\Delta\sqrt{J_{\rm read}})$ by its mean absolute displacement bound. In particular when $\Delta/\sqrt\nu\to0$ as well, the hard-slit condition for vanishing error when both pointers are always available is $\Delta^2(K^2-m_D)\to\infty$ in this regime.

## 3. A finite window can erase both pointers

Now suppose the reader first admits the pair only if the **shifted** common position lies within $[-W,W]$. On failure it returns an erasure flag and the release slot remains accessible. This models a capture window before the joint timing read. Conditional on any prepared common position and any time, the capture probability is the mass of a length-$2W$ interval under a Gaussian of variance $\nu$. It is maximized when centered, so the erasure probability is at least
$$
 q_0=2\Phi(-W/\sqrt\nu).
$$
Here $\Phi$ is the standard normal distribution function. On the erasure branch a receiver can act on the slot. If the slot-only optimal probability of a correct bin is $p_{\rm slot}$ under the original uniform prior, the total bin error is at least
$$
 e_*\ \ge\ q_0(1-p_{\rm slot}).
                                                               \tag{5}
$$
Indeed, for any rule on the erasure branch the total error there is the slot-only error density weighted by the erasure probability at that time. The pointwise lower bound $q_0$ applies even when the flag itself depends on the latent time.

For $m\ge2$ uniform complete bins of total length $T=m\Delta$ and a fixed smooth normalized aperture, $p_{\rm slot}\le1/m+C\Delta/h$, where $\|w_{\rm slot}'(r)\|\le C/h$. To see this, for the slot density $D_r$ the positive operator $D_{\rm left}+\int (D_s')_+\,ds$ dominates every slot density on the block and has trace at most $1+CT/h$. Applying it to any bin POVM gives the claimed success bound. Dephasing the slot only decreases the slot-only success. Thus vanishing bin error in this capture model also requires $W/\sqrt\nu\to\infty$.

For the hard preparation slit, if the deterministic common displacement is bounded by $B_0$ across the block after calibration, then erasure probability is at most $2\Phi(-(W-R-B_0)/\sqrt\nu)$ when $W>R+B_0$. The aperture test commutes with a position read. The ordinary timing error of (4) plus this erasure probability is an achievable total error. A detector can therefore meet the momentum requirement and still require a wider capture window to retain the common-mode reference.

## 4. Independent numerical checks

I solved the finite-RMS matrix optimization for 120 random positive aperture matrices and rank-deficient jitter covariances in dimensions two through seven. The relative mismatch between the speed minimization and the attaining Gaussian's width was below $5\times10^{-15}$, and the aperture excess was below $4\times10^{-15}$ in the matrix checks.

For a hard slit of half-width $0.7$ and $K^2=1.1\,m_D$, direct quadrature reproduced the slit ground state's norm, momentum variance and position variance. At $\nu/R^2=0.05,1,20,200$ the readout precision divided by (3) was $0.812746$, $0.983579$, $0.999908$ and $0.999999$, respectively.

Separately I simulated 300,000 common-coordinate reads with that slit, $\tau=4R$, and uniform latent times on eight bins of width $0.2$. The integrated erasure probabilities and measured frequencies both obeyed the centered-window lower bound.

| Window $W/\sqrt{\nu}$ | Centered lower bound | Integrated erasure | Simulated erasure |
|---:|---:|---:|---:|
| 0.5 | 0.617075 | 0.618980 | 0.619610 |
| 1 | 0.317311 | 0.319933 | 0.320020 |
| 2 | 0.045500 | 0.046678 | 0.046390 |
| 3 | 0.002700 | 0.002846 | 0.002787 |
