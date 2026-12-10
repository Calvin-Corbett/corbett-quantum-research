# Can ordinary gravitational waves supply the proposed outcome noise?

**Result.** In a closed, weak-field quadrupole interferometer, free gravitational radiation gives a finite coherence cost of opening and closing the paths. It gives no sustained noise rate while the same mass profiles are held apart. For two identical balanced modules in an isotropic background, long waves give a positive, almost orientation-independent correlation. The hypothesized Newtonian white noise instead gives the signed \(P_4\) pattern and steady hold-time rate derived in the [balanced-mass test](balanced-mass-noise.md). A finite energy bound quantifies how much a nonthermal background could imitate the second law.

## 1. Calculate the radiative overlap

Use weak linearized general relativity in Minkowski spacetime and two prescribed, conserved nonrelativistic source histories that agree before opening and after recombination. The leading radiative branch difference is a trace-free mass quadrupole \(\Delta Q_{ij}(t)=\mathcal Q_{ij}f(t)\). Here \(f(t)\) is a real smooth dimensionless pulse, with value one at the calibrated branch separation during a hold. Include the supporting matter and the branch recoil in the quadrupole. Use the quadrupole approximation at the active frequencies, meaning the source extent is small compared to the wavelength. Outside that regime the full conserved source form factor is needed.

Let \(\widehat f(\omega)=\int e^{i\omega t}f(t)\,dt\) and \(Q^2=\sum_{ij}|\mathcal Q_{ij}|^2\). From the usual radiated power \(G\,\dddot Q_{ij}\dddot Q_{ij}/(5c^5)\), the positive-frequency energy spectrum of the difference waveform is \(GQ^2\omega^6|\widehat f(\omega)|^2/(5\pi c^5)\). Divide the spectrum by \(\hbar\omega\) to obtain the squared displacement in the coherent graviton modes. The vacuum overlap is the exponential of minus half this squared displacement. For a stationary, homogeneous, isotropic, unpolarized Gaussian state, let \(n(\omega)\) be the occupation per helicity. The trace of a mode displacement in that Gaussian state multiplies its vacuum exponent by \(2n(\omega)+1\). Thus in the radiative approximation
\[
 D_1=-\log C_{\rm rad}
   =A_{\rm rad}\int_0^\infty
       \omega^5[2n(\omega)+1]|\widehat f(\omega)|^2\,d\omega,\qquad
 A_{\rm rad}=\frac{GQ^2}{10\pi\hbar c^5}.
\tag{1}
\]
Retain the same preparation and readout in the no-radiation calibration of \(C_{\rm rad}\). Conservative Newtonian phases are separate observables of the controlled source dynamics. The external, prescribed-source calculation does not include stochastic motion of nearby matter that can add Newtonian noise. The bounded vacuum loss for inertial paths and the role of switching already appear in the linearized-gravity literature. [Danielson, Satishchandran and Wald](https://doi.org/10.1103/PhysRevD.105.086001) [Sperzel, sections 3 and 4](https://hexagonmath.org/2611.00499v2)

## 2. Change the time spent apart in two ways

For a pulse stretched in its entirety, \(f_\tau(t)=f(t/\tau)\), the vacuum exponent is exactly proportional to \(\tau^{-4}\) in (1). In a thermal state at inverse temperature \(\beta\), \(2n+1=\coth(\beta\hbar\omega/2)\). At large \(\tau/(\beta\hbar)\), the leading exponent is proportional to \(\tau^{-3}/(\beta\hbar)\). The inequality \(0\le\coth x-1/x\le x/3\) bounds the correction by a constant times \(\beta\hbar\,\tau^{-5}\) for a fixed smooth pulse. It follows by summing the simple-pole expansion of \(\coth x-1/x\). By contrast the Diósi–Penrose potential has a rate specified by the instantaneous mass-density difference. Under time dilation of the same path through mass configurations it gives an exponent proportional to \(\tau\). In the linear response case where that density difference is proportional to \(f_\tau(t)\), the exponent is \(\Gamma_*\int f_\tau(t)^2dt\) for unit separation rate \(\Gamma_*\).

For a second control, hold the two switching ramps fixed and move only the closing ramp. Write \(f'_H(t)=r(t)-r(t-H)\), with a normalized nonnegative smooth ramp \(r\) of compact support and \(H\) the shift between the starts of the opening and closing ramps. For nonoverlapping ramps the extra hold grows linearly with \(H\). Equation (1) becomes
\[
 D_1(H)=2A_{\rm rad}\int_0^\infty
     \omega^3[2n(\omega)+1]|\widehat r(\omega)|^2(1-\cos\omega H)\,d\omega.
\tag{2}
\]
Vacuum or a free thermal bath gives an integrable weight before the cosine. Its oscillatory contribution tends to zero at large \(H\), leaving a constant switching loss. The white-noise law continues accumulating dephasing during the hold. The two controls use different time operations and agree on this distinction.

## 3. Bound any finite-energy free background

The occupied graviton modes carry an energy density measure \(d\mathcal E=\hbar\omega^3n(\omega)d\omega/(\pi^2c^3)\) including both helicities and excluding the vacuum contribution. Equation (1) gives the excess exponent
\[
 D_{\rm occ}=\frac{\pi GQ^2}{5\hbar^2c^2}
                 \int_0^\infty |\widehat {f'}(\omega)|^2\,d\mathcal E(\omega).
\tag{3}
\]
The derivation also applies to a finite nonnegative isotropic spectral measure, including narrow spectral lines. With the fixed nonnegative ramps, \(|\widehat {f'_H}|\le2\), so for every hold length
\[
 D_{\rm occ}(H)\le\frac{4\pi GQ^2}{5\hbar^2c^2}\,\mathcal E_{\rm tot}.
\tag{4}
\]
For a fully stretched smooth pulse, \(\widehat{f'_\tau}(\omega)=\widehat{f'}(\tau\omega)\) tends to zero at each positive \(\omega\). It is uniformly bounded, and it vanishes at zero frequency for the closed pulse. Dominated convergence gives \(D_{\rm occ}\to0\) for any finite energy measure, even if it has no thermal spectral shape.

The spectrum required to imitate a white rate gives a complementary bound. A white exponent \(\Gamma_*\int f(t)^2dt\) has positive-frequency weight \(\Gamma_*/\pi\) multiplying \(|\widehat f|^2\). Requiring the occupied waves to supply at least that much weight at every frequency in \([\omega_l,\omega_h]\) forces
\[
 n(\omega)\ \ge\ \frac{5\hbar c^5\Gamma_*}{GQ^2\omega^5},\qquad
 \mathcal E_{[\omega_l,\omega_h]}\ \ge\
 \frac{5\hbar^2c^2\Gamma_*}{\pi^2GQ^2}
       \left(\frac{1}{\omega_l}-\frac{1}{\omega_h}\right).
\tag{5}
\]
The divergence as \(\omega_l\to0\) agrees with the infrared obstruction for a white radiative floor. Equations (3)–(5) compare occupied free modes with a prescribed target. They do not bound arbitrary nonradiative fluctuations of matter or a gravitational field in a different spacetime. [Linearized gravity and the low-frequency obstruction](https://hexagonmath.org/2611.00499v2)

## 4. Rotate the balanced pair and compare signs

Use two identical modules with \(\mathcal Q=q(\mathbf n\mathbf n^{\mathsf T}-I/3)\), centers separated by \(R\widehat{\mathbf R}\), and the same \(f\). Set \(z=\omega R/c\) and \(\zeta=\mathbf n\cdot\widehat{\mathbf R}\). The transverse-traceless quadrupole contractions give an angular weight proportional to \([1-(\widehat{\mathbf k}\cdot\mathbf n)^2]^2\). For the paired coherences of the [balanced-mass test](balanced-mass-noise.md), interference between the two field amplitudes introduces the normalized angular correlation
\[
\begin{aligned}
 \mathcal K(z,\zeta)
   &=\frac{\int d\Omega_k\,[1-(\widehat{\mathbf k}\cdot\mathbf n)^2]^2
                          \cos(z\,\widehat{\mathbf k}\cdot\widehat{\mathbf R})}
           {\int d\Omega_k\,[1-(\widehat{\mathbf k}\cdot\mathbf n)^2]^2}\\
   &= j_0(z)+\frac{10}{7}j_2(z)P_2(\zeta)+\frac{3}{7}j_4(z)P_4(\zeta).
\end{aligned}
\tag{6}
\]
For the second line, expand the weight as \(8/15-(16/21)P_2+(8/35)P_4\) with argument \(\widehat{\mathbf k}\cdot\mathbf n\). The plane-wave integral of each order \(\ell\) yields \(4\pi i^\ell j_\ell(z)P_\ell(\zeta)\). The factor \(i^2=-1\) reverses the sign of the quadrupolar coefficient from the angular weight. The branch waveforms add or subtract, so their squared mode differences have spectral factors \(2(1\pm\mathcal K)\) relative to a single module. Hence
\[
 \log(C_-/C_+)_{\rm rad}=D_+-D_-
   =4A_{\rm rad}\int_0^\infty
        \omega^5[2n(\omega)+1]|\widehat f(\omega)|^2\mathcal K(z,\zeta)\,d\omega.
\tag{7}
\]
In a band with \(z<\pi/2\), the weighted cosine in (6) is positive at every angle. At small \(z\), \(\mathcal K=1-[1/6-(2/21)P_2(\zeta)]z^2+O(z^4)\). Its \(P_4\) coefficient has magnitude at most \(3z^4/(7\cdot945)\), from the integral representation of \(j_4\). Thus a low-frequency free-wave signal has the same sign on the three angular settings. The leading Newtonian white-noise prediction has signs \(+,-,+\) at \(0^\circ,45^\circ,90^\circ\) from its \(P_4(\zeta)/R^5\) kernel. Check the actual spectrum and ramp bandwidth before using the low-frequency sign prediction. Measurements with comparable or shorter wavelengths can have different radiative signs.

With the earlier benchmark separation \(R=500\,\mu\mathrm m\) and \(Q^2=2.67\times10^{-46}\,\mathrm{kg}^2\mathrm m^4\) per module, a free-wave background supplying a flat \(\Gamma_*=139.25\,\mathrm{s}^{-1}\) throughout 100 Hz–1 kHz would need at least \(5.67\times10^3\,\mathrm{J\,m}^{-3}\) in that band by (5). Its in-band \(P_4\) coefficient in (6) would still be at most \(5.47\times10^{-36}\). The flat target equals the single-module rate in the earlier benchmark. The band is illustrative rather than an assumed spectrum of the experiment. The numbers describe the quadrupole model and do not supply a measurement.

A reproduced sign-and-time dependence of the white-noise model would require a source of low-frequency fluctuations other than free radiation of this class. A material source, a distinct spacetime setting, or a new stochastic interaction would need its own dynamical test. Even an observed dephasing rate gives no individual outcome law without evidence of a corresponding irreversible record. The [finite-time radiation test](finite-time-soft-radiation-record.md) addresses a different question, namely whether an accessible part of emitted radiation can distinguish the branches by a deadline.

Run [the numerical check](gravity_wave_noise_check.py) with Python, NumPy, and SciPy. It verifies 238 angular integrals, finite-energy bounds, and pulse-scaling cases and reproduces the benchmark.
