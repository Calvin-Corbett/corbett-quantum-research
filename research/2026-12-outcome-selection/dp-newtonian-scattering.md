# Can ordinary gravitational scattering supply the flash record?

18 December 2026 · [Delayed read of the same record](dp-flash-delayed-eraser.md) · [Static mirror source](mirror-dp-hold-selector.md) · [Protected-reference erasure](gravity-record-erasure-test.md)

An incident particle can carry a record of a Newtonian gravitational interaction. In the weak elastic scattering model it cannot supply the matched Diósi–Penrose (DP) record proposed in the previous calculation. Its spectrum gives too much weight to small kicks, for any nonnegative mixture of incident speeds. In the recoil-balanced mirror geometry a first resolved kick also acts as a reversible phase, leaving both path weights unchanged. Declaring that one of those paths became definite at the kick would require extra dynamics.

## Derive the kick spectrum from the physical force

Take a heavy detector held in either of two static mass profiles \(\mu_s(\mathbf x)\). Consider independent nonrelativistic probe particles of mass \(m_p\), isotropic incident directions, and number density per unit incident speed \(n(v)\ge0\). Assume weak elastic scattering from the Newtonian potential with no internal excitations, and use the first Born approximation. Include any heavy detector recoil in the relative mass \(\mu_{\rm red}\). Treat each mass profile as fixed during the passage. The basis states here correspond to specified mass profiles of the complete source, including the counterweights when modeling the mirror apparatus. [Hornberger and Sipe, elastic scattering and decoherence](https://arxiv.org/abs/quant-ph/0303094) · [Bahrami, Smirne and Bassi, DP and momentum-transfer models](https://doi.org/10.1103/PhysRevA.90.062105).

Write \(\mathbf k\) for the wave-vector transfer and \(k=|\mathbf k|\). With \(\tilde\mu_s(\mathbf k)=\int d^3x\,e^{i\mathbf k\cdot\mathbf x}\mu_s(\mathbf x)\), the Newtonian Fourier potential energy of a probe is \(-4\pi Gm_p\tilde\mu_s/k^2\), up to the recoil-transfer sign convention. The Born amplitude is therefore

\[
f_s(\mathbf k)=\frac{2\mu_{\rm red}Gm_p}{\hbar^2 k^2}\,\tilde\mu_s(\mathbf k).
\]

At speed \(v\), the incoming wave number is \(K=\mu_{\rm red}v/\hbar\). The scattering angle \(\vartheta\) gives \(k=2K\sin(\vartheta/2)\). The solid-angle measure integrated over azimuth is \(2\pi k\,dk/K^2\). Multiplying \(|f_s|^2\) by this measure and the incident flux \(n(v)v\,dv\) yields the radial count spectrum

\[
\frac{d\lambda_{\rm sc,s}}{dk}
=\frac{8\pi G^2m_p^2}{\hbar^2}\,\frac{J(k)}{k^3}
\left\langle|\tilde\mu_s(k\mathbf n)|^2\right\rangle_{\mathbf n},
\qquad
J(k)=\int_{\hbar k/(2\mu_{\rm red})}^\infty\!\frac{n(v)}{v}\,dv .
\tag{1}
\]

Under isotropic incidence the direction \(\mathbf n\) of the transfer is uniform at fixed \(k\) before weighting by the detector form factor. The factor \(J(k)\) is nonincreasing because the minimum incoming speed increases with \(k\). The same monotonicity holds if independent species with different masses are present, after including each positive prefactor. Formula (1) is used on bands with finite nonzero lower limits where the Newtonian Born cross section applies. Unscreened inverse-square scattering has an infrared divergence in its total cross section. A finite apparatus or angular cutoff matters for any claimed total collision clock. The band result does not use that total rate. [Born amplitude and Rutherford limit](https://courses.physics.illinois.edu/phys580/fa2013/three_d_scatt.pdf).

For comparison in a single Gaussian cloud of mass \(m\) and coordinate width \(\sigma\), \(|\tilde\mu_s|^2=m^2e^{-\sigma^2 k^2}\). In the [full-rate DP register](dp-flash-delayed-eraser.md) the count spectrum is proportional to \(e^{-\sigma^2 k^2}\,dk\), since the DP Newton kernel scales as \(1/k^2\) before integrating the \(d^3k\) measure. The Newtonian scattering spectrum has the additional factor \(J(k)/k^3\). For \(k_2>k_1\),

\[
\frac{[d\lambda_{\rm sc}/dk]/[d\lambda_{\rm DP}/dk]\big|_{k_2}}
     {[d\lambda_{\rm sc}/dk]/[d\lambda_{\rm DP}/dk]\big|_{k_1}}
\le \left(\frac{k_1}{k_2}\right)^3
\tag{2}
\]

whenever the denominator is nonzero. No choice of positive speed mixture can make this ratio equal one on two separated Newtonian bands with nonzero counts. Adjusting the gas density rescales both bands together. A screened model would change the test. For a Yukawa denominator \(k^2+k_0^2\) in the amplitude, the prefactor \(kJ(k)/(k^2+k_0^2)^2\) still decreases strictly with \(k\) in bands above \(k_0/\sqrt3\) with nonzero \(J\).

## Check that recoil cannot fix the spectral mismatch

For different held profiles, the collisional contribution to coherence loss in the frozen-source approximation is half the integrated squared scattering-amplitude difference. This follows from the overlap of the two conditional outgoing states and is the same factor that multiplies the off-diagonal element in the diagonal jump representation. Set \(W(k)=\langle|\tilde\mu_+(k\mathbf n)-\tilde\mu_-(k\mathbf n)|^2\rangle_{\mathbf n}\). The two differential loss rates are

\[
\frac{d\Gamma_{\rm sc}}{dk}
=\frac{4\pi G^2m_p^2}{\hbar^2}\,\frac{J(k)}{k^3}\,W(k),
\qquad
\frac{d\Gamma_{\rm DP}}{dk}=\frac{G}{\pi\hbar}\,W(k).
\tag{3}
\]

Recoil and the shape of the detector change \(W(k)\) in both equations. Wherever the dressed profiles give a nonzero contrast, the two radial weights still differ by \(J(k)/k^3\). This is a statement about the spectrum of records. A single measured integrated decay rate, for a single pair of profiles, could always be fit by adjusting an overall strength if both rates are positive.

For a simple calibrated comparison, use the bands \(0.4\le k\sigma\le0.5\) and \(1.0\le k\sigma\le1.2\). For a translated Gaussian, divide each count rate by the integral of \(e^{-\sigma^2k^2}\) over its band. DP gives equal normalized rates. Ordinary Newton scattering gives a high-band rate at most one eighth of its low-band rate after this normalization. The bound holds across the full two bands since every high-band wave number is at least twice every low-band one. The monochromatic Born example with both bands allowed gives a normalized ratio \(0.0689\). A mixed-speed example gives \(0.0192\). The [checker](dp_newtonian_scattering_check.py) integrates the original angle formula and the transformed radial spectrum independently. It also gives the illustrative one-body rates with a \(10^{-14}\,\mathrm{kg}\), \(1\,\mu\mathrm m\) cloud and an isotropic \(87\,\mathrm u\) gas at speed \(100\,\mathrm{m/s}\) and density \(10^{12}\,\mathrm{m^{-3}}\). The low-band Newtonian count rate is \(1.94\times10^{-31}\,\mathrm{s^{-1}}\) versus \(3.29\,\mathrm{s^{-1}}\) for the specified full-rate DP register law. These are theoretical rates on the same band, and the gas example is not a proposal for a detectable gravity signal. [Numerical output](results/dp-newtonian-scattering.txt).

## Does the first resolved kick choose a path?

On a momentum record \(\mathbf k\) with known incoming momentum and a resolved scattering channel, the first Born update on the source is diagonal with entries \(f_+(\mathbf k),f_-(\mathbf k)\). For the [mirror source](mirror-graviton-first-event.md) the two real profiles obey \(\mu_-(\mathbf x)=\mu_+(-\mathbf x)\). Consequently \(\tilde\mu_-=\tilde\mu_+^*\). Every such count has equal likelihood on the two paths. After normalization the recorded update is just a relative phase, so it preserves both Born weights. This extends the phase-only result for a rigid translation to a source with equal center of mass and different detailed profiles. It assumes the specified first Born elastic channel. Higher-order rescattering or unobserved inelastic degrees of freedom would need their own calculation.

Keep the source entangled with an isolated reference. On every retained one-kick event, use that record to undo the phase. This restores unit Bell fidelity in the ideal mirror calculation. A law that makes the same kick collapse onto one of the mirror paths produces a separable conditioned state, with Bell fidelity at most \(1/2\) even if the path label is supplied. Such a law can assign the two labels their Born probabilities by stipulating hazards proportional to the path weights at a common total rate. The measured momentum has no such label. An additional physical record would have to carry it. The numerical check evaluates both mirror amplitudes on resolved channels and verifies the reference return before and after correction.

An experiment would compare both bands and both readouts on the same defined momentum channels, with an independently calibrated incident flux and detector acceptance. To test phase recovery, log the incoming as well as outgoing momentum, use matched source holds without the scattering probe, and inject known differential phase shifts to validate the correction. Retain every registered event in the chosen bands regardless of measured phase or final outcome. An engineered scattering analog can test the reference prediction while the Newtonian rates above remain an illustrative calculation. No experiment here detects a gravitational scatter from the mirror apparatus or an objective position record. The result closes ordinary weak elastic Newton scattering as a source of the particular DP-matched kick record, while specifying the additional channel a first-kick selection would require.
