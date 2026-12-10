# Can gravitational noise produce one permanent outcome?

**Result.** The Diósi–Penrose mass-density dephasing law sets an upper bound on the rate available to a sharp, permanent click with an independently acting Markovian residual. For three nearby positions of the same Gaussian-smoothed mass, the pairwise dephasing is quadratic in the separation, while the maximum common rate of exact outcome selection is quartic. For a profile that differs only to linear order, this common instantaneous rate can vanish even though every pair dephases. There is still a separate possibility of a delayed, exact record when a reader has access to the environment that stores the branch information.

## 1. Which gravity question are we asking?

Atom interference has been observed in sustained free fall in the International Space Station's Cold Atom Lab, with fringes persisting beyond 150 ms in the reported experiment. Free fall reduces the weight and support acceleration you feel. Gravity and its coupling to matter are still present there. Ordinary quantum mechanics also allows interference when the gravitational potential is omitted from the Hamiltonian. The exact zero-gravity-coupling limit is a theoretical comparison. [Cold Atom Lab interferometry](https://doi.org/10.1038/s41467-024-50585-6).

The repo's [original gravity-clock audit](../2026-09-catalog/artifacts/gravity-clock-audit/gravity_clock_audit.md) asked whether gravity could set the speed of a collapse process. The [gravity-feedback audit](../2026-09-catalog/artifacts/gravity-feedback-audit/gravity_feedback_audit.md) distinguished phase shifts from a rule that changes the weights of actual outcomes. Here the question is whether the proposed gravity noise can fund the sharp, one-way events in the [competing-trigger candidate](independent-trigger-law.md). This comparison separates a contribution to interference loss from a contribution to decisive clicks.

A potential uniform across all branches of equal total mass contributes one common phase. A uniform field also contributes a common term when the branches of the complete apparatus have the same mass dipole $D=\int x\mu(x)\,d^3x$. In an expansion of a smooth potential across a recoiling detector with the same mass and dipole, the first term capable of giving a relative phase is the tidal term $(1/2)\partial_a\partial_b\Phi\,\Delta\int x_ax_b\mu(x)\,d^3x$. For the rate calculation below the noise has the Newtonian spatial kernel of the Diósi–Penrose model, which is a specific hypothesis about spatial correlations and differs from uniform ambient jitter. Diósi and Penrose proposed gravity-related reduction based on differences between the mass distributions in alternative branches. The Gran Sasso radiation experiment excluded the particular natural parameter-free version of the Diósi–Penrose model that it tested. [Diósi, gravitational master equation](https://doi.org/10.1016/0375-9601%2887%2990681-5). [Penrose, gravitational state reduction](https://doi.org/10.1007/BF02105068). [Donadi et al., underground test](https://doi.org/10.1038/s41567-020-1008-4).

## 2. A sharp bound for a gravitational clock that chooses an outcome

Let $|j\rangle$ be finite, stable detector alternatives with prescribed regularized classical mass profiles $\mu_j(x)$. Work in an interaction picture removing any known diagonal phase evolution. For real densities define the Coulomb quadratic form
$$
 \langle\mu,\nu\rangle_C=
 \iint\frac{\mu(x)\nu(y)}{|x-y|}\,d^3x\,d^3y .
$$
It is positive on the finite-energy density differences used here, for example by the Fourier transform $4\pi/|k|^2$. Use the Diósi–Penrose convention
$$
 \dot\rho_{ij}=-\Gamma_{ij}\rho_{ij},\qquad
 \Gamma_{ij}=\frac{G}{2\hbar}\|\mu_i-\mu_j\|_C^2,\qquad
 \Gamma_{ii}=0 .
 \tag{1}
$$
This is the static branch restriction of a mass-density double commutator. For example, a classical white stochastic potential with covariance $\hbar G\,\delta(t-s)/|x-y|$ gives (1) by averaging Gaussian relative phases. In that representation every individual realization is unitary and leaves the branch weights fixed. A real-noise collapse state equation can implement the same averaged dephasing with different histories. The rate matrix (1) is the common input to the test, with no additional collapse interpretation assigned to it. [Diósi, mass-density resolution](https://arxiv.org/abs/1302.5365). [Tilloy and Diósi, least decoherence](https://arxiv.org/abs/1706.01856).

Let $P_j=|j\rangle\langle j|$. Take the candidate first-click rule with a common waiting rate $\kappa$ and mark-specific maps $\rho\mapsto\kappa P_j\rho P_j$ per unit time. After an exact click the branch is absorbing and any remaining phase noise leaves its label fixed. The unread generator of these clicks is $\kappa(\Delta-I)$ with $\Delta(\rho)=\sum_jP_j\rho P_j$. It damps every off-diagonal at rate $\kappa$. Ask to split (1) into this click law and another independent, completely positive, time-homogeneous dephasing law. The residual rate matrix must be $\Gamma-\kappa(\mathbf1\mathbf1^{\mathsf T}-I)$.

Let $P=I-\mathbf1\mathbf1^{\mathsf T}/n$ be the numerical projector onto zero-sum contrasts in the branch labels, distinct from the system's label projectors $P_j$. Define $K=-P\Gamma P$. A real, symmetric, hollow rate matrix $R$ generates a completely positive Schur dephasing semigroup exactly when $-PRP$ is positive semidefinite. Necessity follows by testing the derivative at zero of the positive Schur symbol $(\exp[-tR_{ij}])_{ij}$ on zero-sum vectors. For sufficiency take $-PRP$ as twice a centered Gram matrix. The corresponding vectors have squared distances $R_{ij}$, because $R$ is symmetric with diagonal zero. Brownian phases with those vectors as coupling amplitudes give the required Gaussian Schur symbol. This is the finite-dimensional squared-distance criterion behind Schoenberg's theorem. [Schoenberg, Metric Spaces and Positive Definite Functions](https://doi.org/10.1090/S0002-9947-1938-1501980-0).

The residual therefore exists exactly when $K-\kappa P\ge0$. Thus
$$
 \boxed{\kappa_{\max}
      =\lambda_{\min}\!\left(K\big|_{\mathbf1^\perp}\right).}
 \tag{2}
$$
For two alternatives this is the ordinary pairwise dephasing rate. Three or more alternatives can have a much smaller bound even though all of their pairwise rates are individually positive. The saturating residual can always be represented abstractly by diagonal Gaussian phase noise on these branches. This construction does not establish its realization as another physical field.

One may also allow exact click maps of intensity $k_jP_j\rho P_j$. In the ready sector these produce label-dependent no-click filtering and change the waiting law. Their off-diagonal contribution is $(k_i+k_j)/2$ for $i\ne j$, and zero on the diagonal. The same argument gives the full feasibility condition
$$
 K-P\operatorname{diag}(k)P\ge0 .
 \tag{3}
$$
Here an exact click makes label $j$ absorbing; applying its diagonal click noise again would have no further effect to the unread branch state. Equations (2) and (3) are conditional statements about a decomposition with sharp projective clicks and a completely positive independent Markovian residual. They do not impose the same restriction on all possible collapse dynamics.

## 3. Three nearby positions and the role of recoil

Take one Gaussian-smoothed mass $M$ with one-coordinate standard deviation $\sigma$, in three possible positions $-d,0,d$. A constant apparatus profile common to all three alternatives cancels in (1). Define
$$
 A=\Gamma(d),\qquad B=\Gamma(2d),\qquad
 \Gamma(d)=\frac{GM^2}{\hbar}
 \left[\frac{1}{\sqrt\pi\,\sigma}
       -\frac{\operatorname{erf}(d/(2\sigma))}{d}\right].
$$
The Coulomb integral for two displaced Gaussian densities equals $M^2\operatorname{erf}(d/(2\sigma))/d$ since their relative displacement has coordinate variance $2\sigma^2$. The centered vectors $(1,0,-1)/\sqrt2$ and $(1,-2,1)/\sqrt6$ diagonalize $K$ on the two-dimensional contrast space. Its eigenvalues are $B$ and $(4A-B)/3$. Therefore
$$
 \kappa_{\max}=\min\{B,(4A-B)/3\} .
$$
For $x=d/\sigma\ll1$ and $C=GM^2/(\hbar\sqrt\pi\,\sigma)$, expansion gives
$$
 A=C\,[x^2/12-x^4/160+O(x^6)],\qquad
 \kappa_{\max}=C\,[x^4/40+O(x^6)].
$$
In particular, $\kappa_{\max}/A=(3/10)x^2+O(x^4)$. At $d/\sigma=0.1$, the ratio is about $0.002993$. Thus a common independent sharp-click rate can be at most about $0.30\%$ of the neighboring pair dephasing rate in this geometry. Allowing label-dependent rates does not recover the quadratic scaling: the second contrast and (3) imply $k_1+4k_2+k_3\le2(4A-B)$, so all three nonnegative rates are individually fourth order.

The fourth-order upper bound need not rely on the pointer moving without its recoil source. Take any twice differentiable curve $\mu(a)$ of full apparatus profiles in the Coulomb norm, including recoil wherever it affects the relative mass distributions. For the three preparations at $a=-d,0,d$, the contrast $(1,-2,1)/\sqrt6$ in (2) gives
$$
 \kappa_{\max}\le
 \frac{G}{6\hbar}\|\mu(-d)-2\mu(0)+\mu(d)\|_C^2
 =\frac{Gd^4}{6\hbar}\|\mu''(0)\|_C^2+o(d^4).
$$
The first-order mass change drops out of this contrast, even though it can control ordinary pairwise dephasing. This is a curvature bound on the full branch profiles. Actual apparatus rates would need the complete recoil and mass-resolution model. [Earlier recoil calculation](../2026-09-catalog/artifacts/recoiling-pointer/recoiling_pointer.md).

## 4. A delayed record can behave differently

For a fixed elapsed time $t$, put $C(t)_{ij}=\exp[-t\Gamma_{ij}]$. Suppose a reader has an accessible pure environment realizing this Schur channel. The largest probability $\eta(t)$, equal for each prepared label, that a conclusive exact label can be declared at this deadline is
$$
 \eta(t)=\lambda_{\min}(C(t)).
 \tag{4}
$$
The resolved outcome maps contribute the symbol $\eta I$, so the residual is positive exactly when $C(t)-\eta I\ge0$. Conversely the remaining positive matrix is a Gram matrix. An isometry can place the resolved contributions in orthogonal label registers and the other contributions in an inconclusive register, as in unambiguous state discrimination. This is the equal-efficiency case of the [previous deadline calculation](causal-outcome-deadlines.md). [Eldar, semidefinite formulation of unambiguous discrimination](https://arxiv.org/abs/quant-ph/0206093).

Under the earlier deadline calculation's assumption of fresh field fragments whose overlaps multiply, (4) is compatible across any finite list of times. By the Schur product theorem $\eta(t)$ is nondecreasing, since $(C(t)-\eta(t)I)\circ C(s)=C(t+s)-\eta(t)I\ge0$. After retaining an inconclusive memory at time $t$, the next field interval updates its Gram matrix to $C(t+s)-\eta(t)I$. Declare an additional exact-label mass $\eta(t+s)-\eta(t)$ at that time. The residual $C(t+s)-\eta(t+s)I$ is positive, so the isometry can be performed and earlier declarations retained. This asserts an ideal causal receiver on a finite schedule with a suitable accessible dilation. The gravitational master equation alone supplies neither access to such a field nor an actual observation law.

For an exactly linear displacement profile in the squared-distance representation, $B=4A$ and (2) gives zero common memoryless sharp-click rate. Nevertheless (4) gives
$$
 \eta(t)=1+\frac12e^{-4At}
           -\frac12\sqrt{e^{-8At}+8e^{-2At}}
        =\frac43(At)^2+O((At)^3)
$$
near zero. Thus a growing environment record can in principle provide delayed exact labels even when the same dynamics cannot supply an independent positive constant sharp-click rate. This is an observable distinction between a Markovian latch and a rule that uses accumulated physical evidence.

## 5. Checks and physical scope

Independent radial Fourier quadrature of the Coulomb energy agreed with the Gaussian expression to $2\times10^{-13}$ in units of $C$ for six ratios $d/\sigma$ between $0.05$ and $8$. Direct projection and diagonalization gave $\kappa_{\max}/C=2.49257468961\times10^{-6}$ at $d/\sigma=0.1$, with $A/C=8.32708705176\times10^{-4}$. Separate semidefinite optimizations checked both the common rate and the unequal-rate constraint in three cases. Numerical diagonalization of the linear-profile finite-deadline symbol gave $\eta(t)/(At)^2=1.33324444$ at $At=10^{-4}$ and agreed with the closed expression to $2\times10^{-14}$. Matrix updates checked the nested residual along a five-deadline schedule in two Gaussian cases.

Within this Newtonian toy model, turning the gravitational coupling $G$ to zero makes the proposed gravity-driven coherence-loss rates and click budget vanish. Lowering the external gravitational field alone is a different test. The evidence currently supplied is a bound on one candidate use of gravity-related noise. A physical outcome law must still identify what turns gravitational fluctuations or their accumulated record into one actual event.
