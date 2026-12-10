# Can a vacuum-dark absorption trigger stay inside the light cone?

**Result.** A trigger built from positive-frequency field modes can have exactly zero vacuum counts and a well-defined first-click law. It has a spacelike response to a local coherent source. For any nonzero passive absorption kernel the response cannot be made zero on all sources in a spacelike open region. The calculation gives the largest response of a single mode at fixed source energy, including a free gravitational tidal example whose leading click probability scales as \(R^{-12}\).

## An exact first-click model and its signal

Use a free field and an absorber that removes one quantum from normalized positive-frequency mode \(v\) with rate \(\kappa\). Observing the emitted absorber output gives a count. A single quantum in that mode is counted by time \(T\) with probability \(\eta=1-e^{-\kappa T}\). In the vacuum the probability is zero. With a coherent amplitude \(\alpha\) in the mode the probability of at least one count is \(1-e^{-\eta|\alpha|^2}\). This follows from the exact pure-loss channel, or from thinning the Poisson occupation distribution. Count times are actual records in this proposed trigger instrument.

Consider a larger passive absorber with possibly overlapping channels. Its one-particle loss operator \(B\) obeys \(0\le B\le I\). For a field coherent state with one-particle displacement \(w\), the output modes are coherent and the probability of at least one count is \(1-e^{-\langle w,Bw\rangle}\). The single-mode case is \(B=\eta|v\rangle\langle v|\). Allow any real smooth compact spacetime smearing \(g\) in a region spacelike to the claimed location of the receiver. The local Weyl operation \(e^{i\Phi(g)}\) prepares a coherent state with \(w=ig_+\), where \(g_+\) is its positive-frequency one-particle vector. Exact blindness to every such source would require \(B^{1/2}g_+=0\) for all those \(g\). The complex span of those vectors is dense by the one-particle Reeh–Schlieder property. This implies \(B=0\). Correlating passive count channels cannot solve the problem by destructive interference between probabilities. The proof already allows interference inside \(B\).

This is the precise difference between an absorptive mode instrument and a receiver localized in the field algebra. If the latter is spacelike separated from the source, its outcome effects commute with the source unitary and every outcome probability is unchanged. Causality violations from discarding the creation part of a local field in a rotating-wave approximation are known. Here the absorber is tested as a law for a first outcome, with a specified exact count observable. [Martin-Martínez](https://arxiv.org/abs/1509.07864) [Funai and Martin-Martínez](https://arxiv.org/abs/1905.02235) [Free finite-helicity local subspaces](https://arxiv.org/abs/1806.04967)

## Largest scalar response from a source of fixed energy

Use \(\hbar=c=1\). At equal time, choose a real smooth spatial smearing \(f\) for the scalar field, and set \(v=f_+/\sqrt{\nu_f}\), where \(\nu_f=\|f_+\|^2\) is the vacuum variance of \(\Phi(f)\). A real source impulse \(e^{i\Phi(g)}\) in a disjoint region \(D\) changes the conjugate momentum of the field by a classical profile of magnitude \(g\). It deposits energy \(E=\tfrac12\int_D g^2\,d^3y\). Its amplitude in the absorption mode is \(i\int_D W_f(y)g(y)\,d^3y/\sqrt{\nu_f}\), where \(W_f\) is the equal-time Wightman kernel convolved with \(f\). Thus the exact largest false-response exponent over source profiles of energy \(E\) is
\[
X_{\max}=\frac{2\eta E}{\nu_f}\int_D |W_f(y)|^2\,d^3y,
\qquad
p_{\max}=1-e^{-X_{\max}} .
\]
The maximizing \(g\) is proportional to \(W_f\) restricted to \(D\). Smooth compact sources approach the same supremum. The equal-time result is a limit of spacelike-separated narrow pulses. Compact spatial smearing keeps the formulas finite, and the nonzero response persists for sufficiently narrow finite pulses with a spacelike separation margin.

For a scalar of mass \(m\), the kernel at distance \(R>0\) is \(W_m(R)=mK_1(mR)/(4\pi^2R)\). For a massless scalar it is \(1/(4\pi^2R^2)\). A compact smearing with nonzero integral and finite apertures therefore gives an \(R^{-4}\) massless click tail at fixed energy. In the massive case the point-kernel squared decays as \(e^{-2mR}R^{-3}\). Fixed compact apertures change the prefactor and matching details. This suppression cannot make a finite spacelike open region completely dark. In the scalar equal-time calculation, the inverse square-root spatial operator underlying \(W_f\) is anti-local: its output and its forward square root cannot both vanish on an open set unless the output is zero. And \((-\Delta+m^2)^{1/2} W_f=f/2\) does vanish outside the receiver's smearing. [Segal and Goodman, anti-locality](https://iumj.org/article/1598/) [Ghosh, Salo and Uhlmann, fractional unique continuation](https://arxiv.org/abs/1609.09248)

## Tidal gravity gives a calculable angular signature

Take the two transverse traceless helicities of the free linearized gravitational field. In canonical normalization call the spatial field \(\chi_{ij}\). Use the tidal component \(C=-\partial_t^2\chi_{zz}\), proportional to the linearized curvature component with both spatial axes along \(z\). Work with this rescaled curvature for both source and receiver. The \(zz,zz\) entry of the polarization projector is \((1-\hat k_z^2)^2/2\). The two curvature operators contribute \(k^4\). Hence the equal-time two-point function at nonzero separation is \(\tfrac12\Delta_\perp^2W_0\), where \(\Delta_\perp=\partial_x^2+\partial_y^2\) and \(W_0=1/(4\pi^2R^2)\). This is
\[
W_C(\mathbf R)=\frac{8}{\pi^2 R^6}
\left(1-6\cos^2\vartheta+6\cos^4\vartheta\right),
\]
where \(\vartheta\) is the angle between the separation and \(z\). The coefficient convention fixes the two helicity tensors to unit Euclidean norm. The angular nodes are at \(\cos^2\vartheta=(1\pm1/\sqrt3)/2\). These formulas are for the free radiative curvature. A gravitationally dressed matter observable or an interacting gravitational state requires separate analysis. [Perche, Ragula and Martín-Martínez, linearized tidal coupling](https://arxiv.org/abs/2210.14921) [Vieira, Ford and Bezerra, vacuum curvature correlators](https://doi.org/10.1103/PhysRevD.98.086001)

In this case a real source \(e^{iC(g)}\) deposits energy \(E=\tfrac14\int |\Delta_\perp g|^2\,d^3x\), by the same polarization projector in the one-particle energy after displacement. The receiver uses mode \(f_+/\sqrt{\nu_C}\) from \(C(f)\), with \(\nu_C=\langle C(f)^2\rangle_{\rm vac}\). For a compact receiver with \(\int f=1\), take a disjoint cylindrical source aperture parallel to \(z\), of radius \(b\) and length \(\ell\). If the separation \(R\) is large compared with both apertures and the angle is away from a node, \(W_f\) is \(W_C(\mathbf R)\) throughout the source region to leading order.

The optimal quadrature impulse for this leading term solves a clamped transverse biharmonic problem. At each axial position the function \((b^2-\rho^2)^2/64\) has \(\Delta_\perp^2=1\) on the disk and vanishing value and normal derivative at its boundary. Integrating by parts and applying Cauchy–Schwarz with the \(\Delta_\perp g\) energy norm gives
\[
\sup_{E(g)=E}\left|\int g\,d^3x\right|^2=\frac{\pi E\ell b^6}{48}.
\]
Smooth compact profiles can approach the clamped transverse solution and an axially constant profile. The energy expression has no axial derivative term. With this aperture the leading optimal exponent of the unphysical spacelike count is
\[
X_{\max}\ \sim\ 
\frac{4\eta E\ell b^6}{3\pi^3 \nu_C R^{12}}
\left(1-6\cos^2\vartheta+6\cos^4\vartheta\right)^2 .
\]
The nodes suppress this leading term for the chosen orientation and finite apertures can contribute higher multipoles. As an illustrative normalization, a radial receiver of radius \(a\) with \(f(r)\propto (1-r^2/a^2)^4\) inside the radius gives \(\nu_C a^6=9.65464\). At \(b=a,\ \ell=2a,\ E a=1,\ R=20a,\ \eta=1/2\), on the \(z\) axis, the leading optimal probability is \(1.09\times10^{-18}\). The energy refers to the free field in natural units. This example uses a hypothetical absorber and ideal coherent source.

## Compare the full local interaction before claiming a click

A useful controlled test uses a scalar or analog oscillator field with positive-frequency mode overlap calibrated on separate preparations. Use \(\Phi(f)=a(f_+)+a^\dagger(f_+)\) in the receiving pulse \(U_A=e^{-i\theta\sigma_x\Phi(f)}\), and drive the spacelike source with \(U_D=e^{i\Phi(g)}\). The two unitaries commute in the impulsive equal-time limit for disjoint spatial supports. The initially ground-state qubit click probability is \((1-e^{-2\theta^2\nu_f})/2\), on both source-on and source-off trials. This follows by integrating \(\sin^2(\theta\Phi(f))\) over the vacuum quadrature distribution. The vacuum has a nonzero click probability. The full local counter-rotating terms preserve the equality between spacelike trials.

For the corresponding positive-frequency-only pulse with normalized mode \(v\), the vacuum never clicks. A coherent source with mode occupation mean \(n_\alpha=|\langle v,g_+\rangle|^2\) gives the exact probability
\[
\sum_{n\ge0}e^{-n_\alpha}\frac{n_\alpha^n}{n!}\sin^2(\theta_+\sqrt n).
\]
Here \(\theta_+\) is the fitted or specified pulse area of the normalized absorption mode. This second control and the passive loss formula give the same conclusion about causality, with different conditional time laws. A receiver claiming an exact vacuum-dark physical outcome would have to pass the spacelike source-on/source-off test. A full local receiver in ordinary field theory supplies the source independence and the finite-window dark-count constraint developed in the [local field analysis](local-field-dark-port.md).

The [reproduction](positive_frequency_trigger_check.py) checks 48 massive kernels, 64 independent tidal Fourier integrals and the two nodes, 48 aperture variational controls, and 56 exact count controls. These are calculations using prospective source and receiver preparations. The proposed tests are unrun.
