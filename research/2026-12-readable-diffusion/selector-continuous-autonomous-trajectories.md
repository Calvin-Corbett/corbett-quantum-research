# Continuous positions in the autonomous record selector

The autonomous detector admits a weak Bell trajectory law with continuous clock and particle positions, variable particle number, and discrete tape words. The trajectories follow the Schrödinger drift between jumps and use the positive quantum pair current for jumps. They have the Born configuration law at every time. The late-change bound for completed detector words survives this choice of microscopic variables.

This extends the [finite position refinements](selector-refined-completed-record-law.md) for [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). It treats the fixed-resolution [autonomous program-clock Hamiltonian](selector-autonomous-program-clock.md), including its actual quadratic dispersion and tape-write bins. Bell-type drift and jump currents are established. The existence argument here uses integrated Born fluxes and finite-dimensional smoothing, so it does not require a classical pointwise Lipschitz velocity at nodes or across the pointer-bin boundaries. [Dürr, Goldstein, Tumulka and Zanghì](https://arxiv.org/abs/quant-ph/0303056), [Teufel and Tumulka](https://arxiv.org/abs/math-ph/0406030), [Röckner, Xie and Zhang on nonlocal superposition](https://arxiv.org/abs/1910.11022).

## 1. The physical configuration and its fluxes

At each fixed apparatus resolution use the clock position, the finite tape words and outcome registers, and the positions and channel and guide labels of all guide quanta. Include the internal pointer coordinates for the detector guides where those degrees of freedom exist. The offset registers have stationary coordinates. They can be included in the configuration with zero velocity; the Hamiltonian is diagonal in them. The emitter and the remaining internal or reference factors are included in the wavefunction components. For the construction use an auxiliary ordering of the particles in each sector. Inserting a boson uses the symmetric sum over insertion positions; deleting a particle uses the adjoint. The quantum state is symmetric in this ordering, and the reported law forgets the auxiliary order.

Let $E$ be the configuration space and $\mu_t$ its Born probability, with density $\rho_t$ against the sector measures. The diagonal kinetic terms yield the usual Schrödinger probability current. The clock and each guide position have currents
$$
 j_Q=\frac{1}{I}{\rm Im}\langle\Psi,\partial_Q\Psi\rangle,\qquad
 j_{x_i}=\frac{1}{M}{\rm Im}\langle\Psi,\partial_{x_i}\Psi\rangle .
$$
These use the laboratory wavefunction including its carriers. During a pointer pulse, the corresponding $y_i$ current is
$$
 j_{y_i}=\frac{\lambda_j(Q)\kappa}{m}
          {\rm Im}\langle\Psi,\partial_{y_i}\Psi\rangle
       +\lambda_j(Q)\xi_j(Q-x_i)\rho_t .
$$
It is zero when that internal kinetic and translation pulse is off. On $\rho_t>0$ write $b_t=j_t/\rho_t$ for the velocity field, with arbitrary values on zero-weight configurations.

The off-diagonal terms give an antisymmetric signed measure $J_t(dz,dz')$ of quantum current from $z$ to $z'$. For instance a source creation changes particle number and adds its sampled spatial coordinate, a guide transfer changes the guide and attaches or removes a pointer coordinate, and a writer changes the tape at fixed spatial coordinates. Construct this measure from the kernel with the internal matrix element $2\,{\rm Im}\langle\Psi(z'),H(z',z)\Psi(z)\rangle$, summing Hamiltonian contributions before taking a positive part. Put $F_t=J_t^+$ and write
$$
 F_t(dz,dz')=\mu_t(dz)K_t(z,dz')
$$
by disintegration, using the outgoing coordinate first. Born-null source sets have zero current. The weak quantum continuity equation is
$$
 \frac d{dt}\int f\,d\mu_t
  =\int b_t\cdot\nabla f\,d\mu_t
   +\int (f(z')-f(z))\,F_t(dz,dz')
\tag{1}
$$
for smooth bounded cylinder tests, with derivatives in continuous coordinates within a sector. The proof uses the Hamiltonian form and the product rule for the kinetic terms, first on finite number test sectors or with a cutoff. Symmetric test functions and their ordered lifts give the same physical equation.

At fixed $h$, these fluxes have finite total integrals over the run. The semibounded Hamiltonian form controls the clock and field kinetic forms and the sum of the active pointer kinetic forms. Its expectation is finite and constant for the prepared input. Cauchy–Schwarz with the number moment bounds gives
$$
 \int_0^{T_*}\int\left(|b_Q|+\sum_i(|b_{x_i}|+|b_{y_i}|)\right)\,d\mu_t\,dt<\infty ,
 \qquad
 \int_0^{T_*}F_t(E,E)\,dt<\infty .
\tag{2}
$$
For the second estimate, the creation current between sectors $n$ and $n+1$ has integrated absolute value bounded by a constant times $\sqrt{n+1}\|g_\epsilon\|_2\|\Psi_n\|\|\Psi_{n+1}\|$. The sum over insertion places contributes exactly the indicated square-root bound in the symmetric normalization. Guide transfers have the one-particle pointer factor of unit $L^2$ norm and at most $n$ choices of particle in sector $n$. This costs a constant times $\mathbb E N$. The writer currents are local number weights times finite matrices, and the feedback outcome gates have bounded matrix blocks at fixed pulse widths. The number estimate of the [completed-record proof](selector-autonomous-completed-record-law.md#1-the-selected-variables-and-the-current-rule) controls all these terms, including the cutoff limit in (1).

## 2. A path construction from these integrable fluxes

For this device a weak trajectory law can be obtained directly from (1) and (2). The following construction uses only integrability in the Born ensemble; a supremum bound on $b_t$ or on the jump rate near nodes would be much stronger.

**Compact coordinate encoding.** Encode each real coordinate into a circle with a single point at infinity, for example by angle $2\arctan x$. Put the particle number first, as an integer tag embedded in a compact set with a single extra accumulation point. Pad unused ordered slots by fixed values. Guide, channel and tape labels are discrete tags with zero drift. This encodes the configuration in a countable product of circles, with a Borel image. Its velocity on circle coordinates is the pushforward of $b_t$. For any fixed finite list the corresponding velocity has finite expected total variation by (2). Smooth cylinder tests in the compact coordinates compose with bounded-derivative tests on the real positions, so (1) applies. The encoded jump-pair measure remains off the diagonal and of finite mass.

**Smoothed finite-coordinate processes.** Project to the first $m$ circle coordinates. On that torus take a smooth probability kernel $k_\eta$ which places $1-\eta$ of its mass within distance $\eta$ of zero and has an additional uniform part of mass $\eta$. Smooth the state marginal and its drift current in the projected coordinate. Smooth the jump-pair measure in *both* projected endpoints. Explicitly the smoothed measure at $x$ has density
$$
 \mu_t^{m,\eta}(x)=\int k_\eta(x-\pi_m z)\,\mu_t(dz).
$$
The smoothed drift is the conditional mean of the projected drift under this mixture. The smoothed jump kernel is obtained by dividing the smoothed outgoing pair measure by $\mu_t^{m,\eta}(x)$. Retain the original full pair $(z,z')$ as an auxiliary mark at each jump. Given a current $x$, its mark rate is $k_\eta(x-\pi_m z)F_t(dz,dz')/\mu_t^{m,\eta}(x)$, and its actual destination is sampled with density $k_\eta(y-\pi_m z')$.

Convolution commutes with the projected continuity equation, so the smoothed state solves the forward equation for these coefficients. At fixed $m,\eta$ the drift is spatially Lipschitz with an integrable-in-time bound, and the total rate has an integrable supremum. These follow from the positive lower bound on the kernel and the flux integrals. Thus one can run the ODE between jumps of an inhomogeneous dominating Poisson process and accept with the indicated rates. The smoothed state is its actual marginal. Indeed, transport by the Lipschitz drift gives a variation-of-constants formula for the measure equation, and the integrably bounded jump operator gives uniqueness by Gronwall in total variation. In particular, the expected auxiliary jump-mark measure is exactly $dt\,F_t(dz,dz')$ at every approximation.

**Tightness on each fixed block of coordinates.** The projected drift and total rate are conditional means of integrable original quantities. They are uniformly integrable against the time-marginal laws, by conditional Jensen or by bounding the tail above $R$ by twice the original tail above $R/2$. On a stopped interval of length $a$ the contribution with magnitude or rate at most $R$ is at most $Ra$, while the expectation of the remaining contribution tends to zero uniformly as $R\to\infty$. This gives the stopping-time tightness estimate on each fixed coordinate block. The jump counts are also uniformly integrable, since the low-rate part is dominated by a Poisson count of mean $RT_*$ and the high-rate part has arbitrarily small expectation. Two low-rate marks within time $a$ have probability bounded by their expected number of such pairs, at most $R^2 T_* a$. Taking high-rate marks separately excludes coincident marks in the limit. The time intensity of marks has no atoms. The same drift and jump bounds on deterministic shrinking intervals exclude fixed-time discontinuities. [Aldous's tightness criterion](https://doi.org/10.1214/aop/1176995579).

Extract a diagonal subsequence as $m\to\infty$ and $\eta\to0$, jointly on each fixed path block and the finite point measures of marks in the compact product. The path block limits are consistent because the coordinate projection maps are continuous for the corresponding Skorokhod topologies. They assemble into a product-valued càdlàg path. Right continuity and left limits in the product metric follow from the coordinate limits and the summable tail of that metric. Its single-time marginals are the encoded $\mu_t$. Uniform integrability of the mark counts gives convergence of their expectations. With probability tending to one, no approximate mark uses the uniform part of the smoothing at either endpoint, by the bound $2\eta\int F_t(E,E)dt$. On any fixed coordinate block, the drift displacement in a vanishing interval is negligible uniformly in probability, by splitting at $R$ as above. Together with the absence of clustered jumps this identifies the limiting source and destination marks with the actual left and right limits at their jump times.

**Identification of the law.** For a bounded continuous mark test $G(t,z,z')$ the smoothed jump compensator is the conditional smoothing of the integrable function $g_t(z)=\int G(t,z,z')K_t(z,dz')$. Approximate $g$ in $L^1(dt\,\mu_t)$ by bounded continuous cylinder functions of time and configuration. Conditional smoothing preserves the $L^1$ error, and its effect on a fixed continuous cylinder function tends to zero. Thus the compensated-mark identity passes to the limit when multiplied by bounded continuous past cylinder tests, and then by bounded past-measurable tests. Uniform integrability of the counts justifies the mark-sum limit. The limiting jump compensator is $K_t(Z_{t-},dz')\,dt$. For the drift identity, multiply a projected drift component by the derivative of a smooth circle test. Replacing the derivative at the smoothed coordinate by the derivative at the original coordinate costs a vanishing amount: use uniform continuity on bounded drift magnitudes and uniform integrability for the tail. The same cylinder approximation then passes the integrated drift identity between marked jumps. Hence no additional continuous martingale term is introduced by the smoothing.

The mark flux is supported on valid physical source and destination configurations. There are finitely many marks almost surely. Between marks the particle number and all discrete labels stay fixed. A physical position cannot reach the extra point at infinity on such an interval: invert its circle coordinate up to that point and use the finite integral of its physical speed from (2) and equivariance. The same reasoning applies to clock and pointer coordinates, and padding stays fixed. The lifted path therefore stays in the physical configuration space on the whole run. This yields a weak drift-and-jump realization with the stated Born marginals. The argument makes no uniqueness assumption at nodes.

## 3. The completed tape along these trajectories

The clock escape bound and the writer-zone estimate from the [completed-record construction](selector-autonomous-completed-record-law.md#2-bounding-late-changes-for-the-physical-clock) apply without modification to the local tape jumps. The continuous drift acts only within each tape sector. In a late write zone the tape-changing kernel is diagonal in the spatial configuration, with the same occupation weight and finite tape matrix as before. Sum its positive part before averaging over the spatial configuration. The current bound then uses the number-weighted amplitude in the union of mature write zones, just as in the finite position estimate. Because the process has the actual jump compensator, its expected number of late tape changes is bounded by
$$
 C_T\left[\sqrt{D_h}\,h^{-2}\delta_h^{5/3}
                      +h^{-3}\delta_h^2\right].
\tag{3}
$$
Here $D_h$ is the maximum detector word dimension and $\delta_h$ is the uniform clock reference error. At $\delta_h=O_T(h^2)$ the bound is $O_T(h)$ at the apparatus scales. The selected completed record and final emitter test therefore converge as before, now for a trajectory law in continuous clock and guide positions. This gives existence at each finite apparatus resolution. A [first-crossing comparison](selector-actual-crossing-time-match.md) subsequently matches actual plane crossings to detector timestamps at sufficient carrier scales. Uniqueness and convergence of the full microscopic paths remain open.

## 4. A continuous guide check

As a check on the drift and jump normalization, take one right-moving quantum in a linearized two-guide model. Its retarded coordinate $r$ has a standard normal initial law. A monotone guide rotation at that coordinate has angle $t\,a(r)$ for $0\le t\le1$, with $a(r)=(\pi/2)e^{-r^2/2}$. The particle keeps $r$ along a characteristic. The current is one-way and the conditional probability of a transfer by $t$ is $\sin^2(t\,a(r))$. This follows either from the wavefunction or by integrating the Bell hazard. I compared Gaussian quadrature of that probability to one million trajectories sampled by the inverse hazard. At $t=1/4,1/2,3/4,1$ the respective integrated probabilities were $0.085551,0.303210,0.555351,0.733754$ and the sampled values were $0.085536,0.303455,0.554932,0.733806$. This isolates a continuous-coordinate transfer rather than the full apparatus.

The persistent report follows from the local tape current and the prepared clock. The microscopic law uses a specified position configuration, Born equivariance, quantum drift, and minimal jump traffic. These choices go beyond the operational readability of the stored word.
