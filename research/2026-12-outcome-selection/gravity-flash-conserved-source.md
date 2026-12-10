# Can a gravitational flash carry its own energy and momentum?

The [first-flash candidate](gravity-flash-first-choice-test.md) makes a path actual at a random mass-dependent location and uses that event to source a Newtonian impulse. In the model the event has the Born label probabilities for separated supports. Here we ask whether the *same force pulse* can be supplied by an isolated event that obeys local energy and momentum conservation in weak-field general relativity. **A localized, temporary, conserved change cannot supply the model's long-range monopole impulse. Its integrated tidal signal falls at least as fast as a quadrupole.** This leaves a physical constraint on what a flash could do beyond marking the outcome.

## 1. A locally conserved flash has vanishing integrated monopole and dipole

Use linearized general relativity about Minkowski space with signature $(-,+,+,+)$ and $x^0=ct$. Let $\delta T^{\mu\nu}$ be the event's change in stress-energy relative to a stationary baseline. Assume it is symmetric, obeys $\partial_\mu\delta T^{\mu\nu}=0$, vanishes before and after a finite interval, and remains inside a ball of radius $a$. Include any supporting mechanism or compensating stresses in this stress-energy. Use the retarded perturbation with no added incoming radiation. These hypotheses cover local rerouting of energy that returns to the same macroscopic source. An event that leaves a permanent change or sends matter or energy out of the volume requires a different calculation. [Blanchet, Kopeikin and Schäfer, retarded fields and conserved sources](https://arxiv.org/abs/gr-qc/0008074).

Integrate the conservation equations over space. The total perturbation energy and momentum are constant and therefore zero at every time. The time derivative of the energy dipole is proportional to the integrated momentum, so the dipole also vanishes at every time.

The trace-reversed retarded field is

$$
\bar h_{\mu\nu}(t,\mathbf R)=\frac{4G}{c^4}
 \int\frac{\delta T_{\mu\nu}(t-|\mathbf R-\mathbf x|/c,\mathbf x)}
 {|\mathbf R-\mathbf x|}\,d^3x .
$$

Undo the trace reversal and integrate over the complete event at a fixed receiver. Retardation shifts the time integral at each source location. With $\Sigma(\mathbf x)=\int (\delta T_{00}+\sum_i\delta T_{ii})(t,\mathbf x)\,dt$,

$$
\int_{-\infty}^{\infty} h_{00}(t,\mathbf R)\,dt
=\frac{2G}{c^4}\int\frac{\Sigma(\mathbf x)}{|\mathbf R-\mathbf x|}\,d^3x .
\tag{1}
$$

The stress trace matters as well as the energy density. Define $S_{ij}=\int\delta T_{ij}\,dt$. It is divergence free since the time boundary values of $\delta T_{0j}$ vanish. Integration of $\partial_i(x_k S_{ij})$ gives $\int S_{kj}\,d^3x=0$. Its trace has zero dipole too. In fact integration of $\partial_i(|\mathbf x|^2 S_{ij})$ gives $\int x_i S_{ij}\,d^3x=0$. Integration of $\partial_i(x_k x_j S_{ij})$, summing repeated indices and using symmetry, then gives $\int x_k S_{ii}\,d^3x=0$. Together with the energy moments, these show that the monopole and all three dipole components of $\Sigma$ vanish. These stress identities extend the familiar integrated-stress argument to the time-integrated transient. [Giulini, Laue's theorem and conserved stress-energy](https://arxiv.org/abs/1808.09320).

## 2. A gauge-invariant test of the integrated force

At first order the curvature component $R_{0i0j}$ determines the relative acceleration of nearby, initially comoving test masses. Use the sign convention in which $R_{0i0j}$ for a static metric perturbation is $-\partial_i\partial_j h_{00}/2$. The linearized curvature terms containing time derivatives integrate to zero on the complete event, since the retarded perturbation and its derivatives vanish at the ends at the receiver. The integrated curvature is therefore

$$
\mathcal I_{ij}(\mathbf R)=\int R_{0i0j}(t,\mathbf R)\,dt
=-\frac{G}{c^4}\partial_i\partial_j
 \int\frac{\Sigma(\mathbf x)}{|\mathbf R-\mathbf x|}\,d^3x .
\tag{2}
$$

A differential velocity change is $-c^2\mathcal I_{ij}$ times the unperturbed separation vector, to first order. This avoids inferring a gravitational force from a coordinate-dependent metric potential alone. The zero monopole and dipole leave the right side of (1) of order $R^{-3}$ at large radius, and (2) of order $R^{-5}$. A compact source may produce a radiative transient during the pulse. Equation (2) uses the complete time integral, so a peak signal in a short window would test a different quantity.

For a radial readout at $R>a$, let $\|\Sigma\|_1=\int|\Sigma|\,d^3x$. Expand the Newton kernel in Legendre polynomials about the source center and take two radial derivatives. The terms with degrees zero and one vanish. Since $|P_\ell|\le1$, the remaining sum is bounded by

$$
|\mathcal I_{rr}(R)|
 \le \frac{G\|\Sigma\|_1}{c^4R^3}
 \sum_{\ell=2}^\infty(\ell+1)(\ell+2)(a/R)^\ell
 \le \frac{12G\|\Sigma\|_1 a^2}{c^4 R^5(1-a/R)^3}.
\tag{3}
$$

A single pulse with nonzero positive mass-time integral $\mathcal M$ in the earlier Newtonian model instead has integrated potential $-G\mathcal M/R$ at large radius. Its corresponding radial tidal integral is $-2G\mathcal M/(c^2R^3)$. The phenomenological $\mathcal M$ is $M_A/\lambda_A$ for the source in the [two-body model](gravity-flash-probe-self-localization.md). A fixed propagation delay leaves this mismatch in distance scaling intact. Averaging a sequence of localized conserved transients at a finite rate cannot restore the missing monopole contribution. Generating ordinary Newtonian gravity from such events would require a persistent stress-energy contribution, energy or momentum exchange beyond the compact region, another field coupling, or a change to the gravitational equations. [Tilloy, Newtonian impulses sourced by flashes](https://doi.org/10.1103/PhysRevD.97.021502). [Piccione and Bassi, gravitational Poissonian localization](https://doi.org/10.1088/1361-6382/ae1540).

## 3. An explicit conserved pulse that does carry a local signal

The quadrupole order can occur in the stated model. Let $B^{ij}$ be smooth, symmetric, and compact in space and time, and use

$$
\delta T^{00}=\partial_i\partial_j B^{ij},\qquad
\delta T^{0i}=-\partial_0\partial_j B^{ij},\qquad
\delta T^{ij}=\partial_0^2 B^{ij}.
$$

Both groups of conservation equations follow by commuting derivatives. This is a signed perturbation and can be treated as a sufficiently small change relative to a nonzero background. It specifies a mathematically conserved source, with its microscopic realization left open. Choose $B^{ij}=b(t)f(\mathbf x)n^in^j$, with $f$ smooth, radial, compactly supported and normalized to unit spatial integral. The trace stress integral vanishes pointwise in this particular example. Two integrations by parts and the exterior field of a radial profile give

$$
\int\frac{\Sigma(\mathbf x)}{|\mathbf R-\mathbf x|}\,d^3x
=\left(\int b(t)\,dt\right)\partial_n^2(1/R)
$$

outside the source. On the $n$ axis, equation (2) gives $\mathcal I_{rr}=-24G\int b(t)\,dt/(c^4 R^5)$. Doubling the receiver distance divides the magnitude by 32 in this example. For the pointlike Newtonian mass impulse the corresponding factor is 8. A distant pair of calibrated differential accelerometers could discriminate these integrated profiles if their bandwidth and noise cover the pulse. This comparison would test what carries the gravitational record. Testing a link to actual selection would also require correlating the pulse with the proposed source-event record.

The mass-localization law can continue to specify one actual label with the Born weights independently of the proposed gravitational feedback. The obstruction concerns deriving the published Newtonian monopole impulse from a compact conserved event in linearized Einstein gravity. Relativistic flash models for matter may supply occurrence rules, but sourcing a metric with them is further work. Piccione's relativistic quantum-field proposal identifies a difference between its leading flash intensity and the mass-linear sourcing used for the Newtonian model. [Piccione, relativistic flash framework, section IX.6](https://arxiv.org/html/2610.10980v1#S9.SS6).

**Checks.** Symbolic differentiation verified all four conservation equations for a nontrivial tensor in the displayed construction. Independent retarded-time-integrated kernel quadrature for a compact radial profile matched the exterior potential at five radii to $4.0\times10^{-15}$ and the radial tidal derivative to $1.8\times10^{-15}$ in dimensionless units. A separate divergence-free stress-only source with nonzero local trace gave zero exterior integrated potential to $1.8\times10^{-14}$. The radial discriminator is a proposed experiment.
