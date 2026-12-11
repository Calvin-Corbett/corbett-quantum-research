# Can one gravitational event finish several detector records?

**Result.** A Diósi–Penrose mass-density noise model with additive records cannot make a finite-rate sharp jump straight to the complete pattern of two or more binary detectors. The maximum chance of a complete exact record after a short interval \(t\) scales as \(t^n\) for \(n\) independent mass-profile directions, even if the noises are spatially correlated. For two detectors, a mass redistribution sensitive to their joint state can restore a probability linear in \(t\). The rate is bounded by the squared part of that redistribution that the individual detector profiles cannot supply.

## What the field can distinguish

Run two copies of the [two-counter conversion and erasure](quantized-pump-detector-record.md) independently to prepare two coherent latch bits. The following analysis concerns a hold interval with no transitions among the latches. Use one logical bit per module, so all four joint patterns are available. A single photon shared between two counters carries one bit and has only two available patterns.

For any \(n\) such bits take \(s=(s_1,\ldots,s_n)\in\{-1,1\}^n\) and assume the entire branch mass profile can be written
\[
\mu_s=\bar\mu+\tfrac12\sum_i s_i\,\Delta\mu_i.
\]
Each \(\Delta\mu_i\) includes the associated local support and recoil profiles. The model allows arbitrary overlap of the fields produced by these profiles. It assumes there is no change in the mass profile that depends on the joint settings of the latches. The static approximation also covers a diagonal Hamiltonian, whose phases can be calibrated and removed without changing the selection bounds below.

In the [mass-density convention used in this repo](gravity-noise-and-one-outcome.md), define
\[
\begin{aligned}
\langle f,g\rangle_C&=\iint \frac{f(x)g(y)}{|x-y|}\,d^3x\,d^3y,\\
K_{ij}&=\frac{G}{4\hbar}\langle\Delta\mu_i,\Delta\mu_j\rangle_C,\qquad
\Gamma_{ss'}=\tfrac12(s-s')^{\mathsf T}K(s-s').
\end{aligned}
\]
The \(K\) matrix is positive semidefinite. The unread dynamics multiplies the \(ss'\) density-matrix entry by \(B_{ss'}(t)=e^{-t\Gamma_{ss'}}\). The same matrix is obtained by averaging a Hamiltonian with a white Gaussian gravitational potential of covariance \(\hbar G\,\delta(t-t')/|x-y|\), applied to these profiles. That Hamiltonian leaves the latch weights fixed in every realization. One can also put the same dephasing into a model with stochastic state updates. [Diósi, mass-density resolution](https://arxiv.org/abs/1302.5365). [Tilloy and Diósi, least decoherence](https://arxiv.org/abs/1706.01856).

## A finite-time bound on a finished pattern

Require the record to be exact and permanent, with each marked outcome described by a completely positive instrument. This ensures that the classical record and any protected quantum reference have a consistent joint channel. A convex split of the unread channel into instrument outcomes preserves each pointer projector. In a Kraus representation this forces every operator to be diagonal, since the positive contributions on a pure pointer input must each lie in the same one-dimensional subspace. An exact label \(s\) therefore contributes the map \(\rho\mapsto p_s |s\rangle\langle s|\rho|s\rangle\langle s|\). This includes a record made before the deadline and retained to time \(t\).

On the balanced preparation the total probability is \(2^{-n}\sum_s p_s\). The exact feasibility condition at time \(t\) is
\[
p_s\ge0,\qquad B(t)-\operatorname{diag}(p_s)\succeq0.
\]
The necessity follows from complete positivity of the unread residual. Conversely factor that positive matrix to give the diagonal Kraus amplitudes for an inconclusive branch. In particular the maximum probability of an exact record with common success \(p_s=p\) from each input pattern is \(\lambda_{\min}(B(t))\). With varying \(p_s\), a normalized vector \(v\) gives \(2^{-n}\sum_s p_s\le v^\dagger B(t)v/(2^n\min_s |v_s|^2)\) when the denominator is positive. This finite-time optimization is the usual unambiguous-state-discrimination semidefinite program in Gram matrix form. Its construction is a fixed-deadline instrument. The measurement of the necessary field modes has to be physically supplied. [Eldar, optimal unambiguous discrimination](https://arxiv.org/abs/quant-ph/0206093).

For two bits, the alternating vector on \(++,+-,-+,--\) is orthogonal to the constant and both individual sign patterns. The two mass sums \(\mu_{++}+\mu_{--}\) and \(\mu_{+-}+\mu_{-+}\) agree. The constant and linear terms of \(v^\dagger B(t)v\) vanish for this vector, which has \(|v_s|=1/2\) for every label. No complete-pattern click can have probability proportional to \(t\), even if the model proposes to favor some labels. The result does not restrict a jump that narrows the pattern to a set of labels.

For positive definite \(K\), the sharp leading finite-time result, with or without equal success, is
\[
p_{\rm exact}(t)=2^n\,\operatorname{perm}(K)\,t^n+o(t^n).
\]
The permanent is the sum \(\sum_\pi \prod_i K_{i,\pi(i)}\) over permutations. To see the scaling, write \(B\) as the Gram matrix of \(e^{i\sqrt t\,s\cdot X}\) for \(X\sim{\cal N}(0,K)\). A normalized Walsh transform on the signs replaces those functions by products of \(i\sin(\sqrt t\,X_i)\) on a subset \(S\) and \(\cos(\sqrt t\,X_i)\) on its complement, times \(2^{n/2}\). Dividing each by \(i^{|S|}t^{|S|/2}2^{n/2}\) gives a Gram matrix converging to that of the square-free monomials in \(X\). These are independent for positive definite \(K\). In the inverse of the unscaled matrix only the full-subset diagonal entry contributes at order \(t^{-n}\). Its coefficient is the inverse of the squared norm of \(X_1\cdots X_n\) after projection off the proper-subset monomials, divided by \(2^n\). Gaussian Wick ordering gives that residual. All contractions internal to the monomial subtract proper-subset monomials, and its squared norm sums only pairings between the two copies, giving \(\operatorname{perm}(K)\). The eigenvector for the smallest eigenvalue tends to the full-subset Walsh vector with equal entry magnitudes. Its upper bound and the equal-success construction thus agree to leading order.

For two bits, let \(\gamma_i=2K_{ii}\) and \(r=K_{12}/\sqrt{K_{11}K_{22}}\). The coefficient becomes \(\gamma_1\gamma_2(1+r^2)\). With \(\gamma_i t=0.01,\ r=0.5\), the maximum exact single-bit probability for a separate two-alternative control is about \(0.995\%\). The two-bit equal-success probability is \(0.01238\%\), and varying success by label still gives at most \(0.01244\%\). At \(r=0\) the Gram matrix factorizes, and independent exact local exponential clocks attain the exact bound \(\prod_i(1-e^{-\gamma_i t})\). For the singular example \(\Delta\mu_1=\Delta\mu_2\), the \(+-\) and \(-+\) field profiles coincide. That pair can stay coherent indefinitely under this model. No exact gravity record can distinguish the two labels on that sector.

## Two different histories with the same dephasing

For two identical local strengths \(K_{ii}=k\), the Gaussian covariance can be written as a local part \(k(1-|r|)I\) plus one correlated part. Let \(Z_i\) be the sign operator of bit \(i\), and \(P_{i,\pm}=(I\pm Z_i)/2\). The jump operators \(\sqrt{2k(1-|r|)}\,P_{i,\pm}\), plus a correlated operator \(\sqrt{k|r|}(Z_1+\operatorname{sgn}(r)Z_2)\), reproduce the required unread generator. The local jump time at each bit has rate \(2k(1-|r|)\), and the label probabilities are its conditional Born weights. Those jumps can supply two successive exact bits when \(|r|<1\).

A different detection of the same environment uses jumps \(\sqrt{k(1\pm r)/2}(Z_1\pm Z_2)\). Each jump projects onto one parity sector up to a known relative sign. The waiting and subsequent click probabilities within that sector are identical for its two patterns. Monitoring only these channels can reveal the parity without completing the pattern. The operator identity for real diagonal jumps \(L_\ell\), namely \(\Gamma_{ss'}=\tfrac12\sum_\ell |L_\ell(s)-L_\ell(s')|^2\), checks both descriptions. These are explicit instruments with different records under the same averaged gravitational noise. Identifying a physical process requires explaining which instrument the field actually implements.

## The additional mass response required for a single jump

For two bits allow a shared term \(\mu_{12}s_1s_2\) in the mass density, where \(\mu_{12}=(\mu_{++}+\mu_{--}-\mu_{+-}-\mu_{-+})/4\). Also write \(\mu_i=\Delta\mu_i/2\) for the individual contrasts. The centered first derivative of \(B\), in the three nonconstant normalized Walsh directions, is
\[
\frac{4G}{\hbar}\left[\langle\mu_S,\mu_{S'}\rangle_C\right]_{S,S'\in\{1,2,12\}}.
\]
The maximum common first-order exact-record rate is its smallest eigenvalue. All three contrasts must be independent for this rate to be positive. For fixed independent \(\mu_1,\mu_2\) and \(\mu_{12}=\epsilon f\), the leading rate is \(4G\epsilon^2\|f_\perp\|_C^2/\hbar\), where \(f_\perp\) is the component outside the span of the individual contrasts. This extends the centered-Gram condition for a [sharp gravitational click](gravity-noise-and-one-outcome.md) to the missing joint mass response.

Even a linearly responding actuator can supply a small such contrast because its density is translated. For a shared cloud with mass \(M\) and Gaussian width \(\sigma\), take its axial shift to be \(x_A s_1+x_B s_2\). The Fourier transform of the parity contrast is \(-\widehat\rho(k)\sin(k_e x_A)\sin(k_e x_B)\) with \(k_e=k\cdot e\). By \(|\sin x|\le |x|\) and the Coulomb Fourier norm, its contribution gives the bound
\[
\kappa_{\max}\le \frac{3GM^2 x_A^2 x_B^2}{5\sqrt{\pi}\hbar\sigma^5}
\]
when this cloud is the only source of the joint mass term. For a balanced pair of identical clouds translating oppositely the mass dipole stays fixed and the bound increases by at most a factor four, by the triangle inequality. The rate is fourth order in a common displacement scale. Here \(\sigma\) represents the full smooth density width used by the model, and the estimate refers to that density. A change of regularization or material granularity changes the calculation.

For scale, take a source mass \(10^{-9}\,\mathrm{kg}\) at distance \(L=100\,\mu\mathrm m\) making a static axial shift of \(\pm a\), with \(a=1\,\mu\mathrm m\). In a trap of frequency \(\omega=2\pi\,\mathrm{s}^{-1}\), its leading gravitational deflection is \(2Gm_{\mathrm{src}}a/(\omega^2L^3)\simeq3.4\times10^{-15}\,\mathrm m\). For two such displacements on a shared cloud of \(M=10^{-12}\,\mathrm{kg}\) and \(\sigma=5\,\mu\mathrm m\), the one-cloud contribution bounds the common jump rate by \(9.0\times10^{-33}\,\mathrm{s}^{-1}\). The scale is illustrative for a static translating cloud and treats the separate source profiles as additive. A different shared actuator would need its own mass-profile measurement.

Experimental radiation bounds constrain some choices of mass-density smearing in the white-noise Diósi–Penrose model. [Donadi et al.](https://doi.org/10.1038/s41567-020-1008-4)

## What to measure

Prepare two coherent latch bits with the local optical or microwave records recovered, then vary the hold time. Measure both individual coherences and the \(++\leftrightarrow--\) and \(+-\leftrightarrow-+\) coherences. Their decay rates in the additive model are \(\gamma_1,\gamma_2,\gamma_1+\gamma_2+4K_{12},\gamma_1+\gamma_2-4K_{12}\), respectively. These controls determine the predicted process matrix in this model, and direct short-time tomography can check its alternating direction. A run with a shared coherent mass motion provides the comparison in which a first-order term is allowed. The change concerns the total field profile and must include recoil or any other actuated masses. Ordinary decoherence and a deterministic interaction phase need to be calibrated to interpret the excess.

This test bounds a hypothesized complete-pattern jump and identifies the physical mass response it would need. The endpoint dynamics alone do not choose between a phase-noise history, a parity record, or sequential local records. The [reproduction](additive_gravity_record_check.py) checks 60 high-precision asymptotic cases, 42 independent semidefinite optimizations, two explicit jump instruments across 24 correlations, 21 independent-clock controls, the degenerate pair, and 28 shared-displacement integrals. The proposed experiment is unrun.
