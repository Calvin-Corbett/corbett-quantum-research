# Can the proposed gravity noise have the same law in every inertial frame?

18 December 2026 · [Equilibrium response test](dp-passive-noise-budget.md) · [Closed mirror hold](mirror-dp-hold-selector.md) · [Protected-reference erasure](gravity-record-erasure-test.md)

A stationary Lorentz-invariant scalar Gaussian noise cannot have the exact static Diósi–Penrose (DP) spectrum at all spatial wave numbers. Lorentz symmetry turns the \(1/k^2\) part of the static spectrum into a nonintegrable divergence at the light cone. An invariant regulator can make the long-hold rate close to DP. It still predicts a different response to finite pulses that reach the neighborhood of the light cone. With a classical Hamiltonian coupling, the regulated field changes phases and supplies no single-path selection by itself.

## The attempt to give static Newtonian noise a covariant spectrum

Let \(\Phi\) be a real stationary, homogeneous scalar Gaussian field. The matter coupling in this test is linear in a prescribed scalar source that reduces to a held mass profile in its rest frame. Let \(z=ct\) denote the time coordinate in length units, \(\nu=\omega/c\) its Fourier conjugate, and \(k=|\mathbf k|\) the spatial wave number. The invariant on the spacelike part of the spectrum is \(s=k^2-\nu^2>0\). Any scalar Lorentz-invariant density on this part must have the form \(S(\nu,\mathbf k)=F(s)\). This is a particular completion of the static DP rate by one scalar field, with no preferred timelike vector and a density on the open spacelike region. A full gravitational tensor theory with contractions constrained by stress-energy conservation is a different premise. Spacelike noise was proposed in relativistic collapse work in part to avoid first-order vacuum excitations. The calculation here asks for its compatibility with an exact DP static Coulomb kernel. [Pearle, spacelike collapse noise](https://doi.org/10.1103/PhysRevA.59.80) · [Bedingham, a different relativistic reduction construction](https://arxiv.org/abs/1003.2774).

At \(\nu=0\), demand the smoothed DP shape \(S(0,\mathbf k)=B e^{-\sigma^2k^2}/k^2\) for every \(k>0\), with \(B>0\) fixing the normalization and Fourier units. This convention puts the Gaussian smearing of width \(\sigma\) into the spectrum. Smearing the mass profile instead leaves the low-\(k\) Coulomb singularity and hence the obstruction below. The static shape fixes \(F(s)=B e^{-\sigma^2s}/s\) at every spacelike \(s>0\).

A positive spectral measure defining a Gaussian random distribution must give finite variance when tested on smooth, localized Fourier functions. Near either light-cone sheet at fixed nonzero \(k\), \(d\nu=|ds|/(2\sqrt{k^2-s})\). In any compact wave-number patch bounded away from zero, the integral of this candidate across the spacelike side therefore contains a positive multiple of \(\int_0^\epsilon ds/s\). A smooth Fourier test function nonzero on the sheet has infinite variance. Adding positive light-cone or timelike noise cannot cancel that variance. This excludes the proposed exact static match in the stated class. A match only over a finite static wave-number interval bounded away from zero does not force the \(s\to0\) behavior.

## A regulated match has different finite-pulse predictions

Take an invariant regulator \(\mu>0\) and use

\[
F_\mu(s)=\frac{B e^{-\sigma^2s}}{s+\mu^2}\,\mathbf1_{s>0}.
\tag{1}
\]

The static fractional change from exact DP at each \(k\) is \(1-k^2/(k^2+\mu^2)\). The regulator changes the static kernel only slightly for \(k\gg\mu\). For a finite pulse let \(\mathcal P(\nu)\) be the even squared Fourier amplitude of the applied time profile, normalized so \(\int \mathcal P\,d\nu=1\). The unmatched scale is the integrated squared source difference. In a sufficiently narrow spatial wave-number band, set its wave number to \(k\). The dephasing exponent divided by the common scale \(B\) and the band weight is

\[
I_\mu(k)=\int_{-k}^{k}
\frac{e^{-\sigma^2(k^2-\nu^2)}\mathcal P(\nu)}
     {k^2-\nu^2+\mu^2}\,d\nu
=\int_0^{k^2}
\frac{e^{-\sigma^2s}\mathcal P(\sqrt{k^2-s})}
     {\sqrt{k^2-s}\,(s+\mu^2)}\,ds .
\tag{2}
\]

The same normalized pulse in white DP gives \(I_{\rm white}(k)=e^{-\sigma^2 k^2}/k^2\). Equation (2) is obtained by averaging the relative phase of the two held profiles in the Gaussian field. At fixed finite pulse and nonzero \(k\), the part near \(s=0\) gives

\[
I_\mu(k)=\frac{\mathcal P(k)}{k}\log\!\left(1+\frac{k^2}{\mu^2}\right)+O(1)
\quad(\mu\to0).
\tag{3}
\]

Subtract the integrand numerator's value at \(s=0\) to see that the remainder has a finite limit for a smooth pulse. At a fixed nonzero regulator, a sufficiently long pulse instead concentrates its unit Fourier weight near \(\nu=0\). Then \(I_\mu(k)\to e^{-\sigma^2 k^2}/(k^2+\mu^2)\). Taking the long-pulse limit before removing the regulator gives the desired static value. Removing it first at fixed pulse gives divergent variance whenever \(\mathcal P(k)>0\). The same divergence follows by Fatou's lemma for any nonnegative family that converges pointwise to the exact \(F(s)\) on the spacelike side. For a physically extended source with spectral weight over a band, the logarithmic coefficient is integrated against that weight. A conserved recoil arrangement can suppress small spatial wave numbers and still have nonzero weight in a band at \(k>0\).

## Test the finite-pulse effect independently of a path choice

Use two time profiles with the same integrated squared amplitude. One is a Gaussian pulse. Make the other from two identical Gaussian pulses separated by \(\pi/k_0\) in \(z\), adding their amplitudes before normalizing. Its power is proportional to the first pulse's power times \(\cos^2(\pi\nu/(2k_0))\), so it has a zero at both light-cone frequencies of a mode of wave number \(k_0\). Equation (3) then loses its logarithmic term for that mode. In a narrow band around \(k_0\), the logarithmic coefficient is suppressed by the square of the relative band width. White temporal noise predicts the same exponent for the two profiles once their integrated squared amplitudes and spatial source profiles are matched.

For the illustrative dimensionless case \(k_0\sigma=1\) and Gaussian duration \(\sigma/c\), the [numerical checks](dp_lorentz_noise_check.py) give the following ratios to white DP for a single mode. The closure of the light-cone layer is checked using both a direct frequency integral and a logarithm-subtracted integral.

| Regulator \(\mu\sigma\) | Static/DP | Gaussian pulse/white | Two-pulse notch/white |
| ---: | ---: | ---: | ---: |
| \(10^{-1}\) | 0.990099 | 3.36634 | 1.25031 |
| \(10^{-2}\) | 0.999900 | 5.97824 | 1.26761 |
| \(10^{-3}\) | 0.999999 | 8.57670 | 1.26778 |

At \(\mu\sigma=10^{-3}\), increasing the Gaussian duration by a factor of \(100\) instead gives \(1.00010\) times the regulated static value. The large finite-pulse differences concern excitation near \(\omega=ck_0\), which is outside the usual operating frequencies for moving a tabletop mass. A narrow-band engineered field or simulator can test the filter calculation. Applying it to gravity requires a real coupling and a realistic band and pulse with measurable support in that neighborhood. Slow switching can make the logarithmic coefficient very small at finite regulator. [Numerical output](results/dp-lorentz-scalar-noise.txt).

A protected reference can distinguish reversible phase noise from an extra outcome rule. Prepare the two source paths in a Bell state with the reference. If the regulated field is an ordinary classical noise source and the integrated relative phase can be read, compensate that phase to restore the entanglement. With the record discarded, the Bell fidelity is \((1+e^{-D})/2\). For example, if the common white-DP exponent is \(0.1\), the table's last row gives a before-correction fidelity of \(0.712\) for the regulated single Gaussian pulse and \(0.940\) for the notched pulse. White DP gives \(0.952\) for either. By contrast a law that projects onto one path at a physical event produces separable trials. Its label could obey the Born rule if its relative hazards are stipulated to equal the held weights. Neither covariance nor the measured phase spectrum supplies that hazard or an independently readable choice mark.

Use identical spatial preparations, matched pulse energies, and separately calibrated differential phase injection. Measure the reference return with and without phase compensation, and check probe-off and unequal-ramp controls. This tests the spectral source of the noise separately from the existence of a physical path-selection event. The gravity experiment and access to the hypothesized phase record remain unverified.
