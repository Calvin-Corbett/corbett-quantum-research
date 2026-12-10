# Can nearby warm matter make gravity choose an outcome?

**Result.** An ordinary damped mass can produce gravitational dephasing that accumulates while the test paths are held apart. The same physical setup can lose essentially all fringe contrast while leaving arbitrarily little readable path information in the mass and its damping bath at the end of a slow closed pulse. This distinguishes thermally fluctuating Newtonian gravity from both [free gravitational waves](gravity-wave-noise.md) and a process that permanently declares a path.

## 1. Use an actual material source of gravitational noise

Keep the center of mass fixed in both assemblies. The test module's two tagged mass profiles have quadrupole difference \(q_s(\mathbf n\mathbf n^{\mathsf T}-I/3)\), with \(q_s=4ma\delta\) for the [balanced bead module](balanced-mass-noise.md). In the nearby material source, two beads of mass \(M\) each move from offsets \(\pm b\mathbf n\) to \(\pm(b+X)\mathbf n\) along its breathing coordinate \(X\). The change in the source's axial quadrupole amplitude is \(4MbX+O(X^2)\). At center spacing \(R\) large compared to both modules, the signed force difference on \(X\) is
\[
 F=\frac{24Gq_sMb}{R^5} P_4(\mathbf n\cdot\widehat{\mathbf R})
\tag{1}
\]
to leading order, by differentiating the quadrupole–quadrupole energy. Contributions from other moving parts must be included in the branch quadrupoles if appreciable. For nonoverlapping spherical beads use the derivative of the exact pairwise Newtonian energy if the multipole approximation is insufficient. Changing the test branch profile therefore changes the force on the resonator. By the same interaction, thermal motion of \(X\) shifts the relative phase of the test paths.

Take the source to be a linear damped oscillator with effective mass \(M_{\rm eff}\) (\(2M\) for the ideal bead coordinate), frequency \(\Omega>0\), and viscous damping rate \(\gamma>0\). An oscillator plus a passive Ohmic bath is one microscopic realization. Approximate its susceptibility by
\[
 \chi(\omega)=[M_{\rm eff}(\Omega^2-\omega^2-i\gamma\omega)]^{-1},
 \qquad \chi''(\omega)\simeq \kappa\omega\ \text{at low positive }\omega,\qquad
 \kappa=\frac{\gamma}{M_{\rm eff}\Omega^4}.
\tag{2}
\]
Use the retarded response and the two-sided frequency convention with \(\widehat f(\omega)=\int e^{i\omega t}f(t)\,dt\). The source and damping bath start in global thermal equilibrium at inverse temperature \(\beta=1/(k_BT)\), independently of the test bit. The two controlled Hamiltonians differ by \(-Ff(t)X\), taking branch forces \(+Ff/2\) and \(-Ff/2\) about a common equilibrium. The real smooth closed pulse \(f\) starts and ends at zero and is one at the calibrated branch separation. Any common drive is removed in calibration. The analysis concerns a material tidal field and its ordinary fluctuations. Material bodies with low-frequency response as external causes of gravitational decoherence are already studied. [Danielson, Satishchandran and Wald](https://doi.org/10.1103/PhysRevD.111.025014) [Fluctuation and dissipation in gravitational decoherence](https://doi.org/10.1103/PhysRevD.110.045002)

## 2. The lost fringe and the readable record use different weights

Diagonalize a finite regularization of the joint oscillator and bath. Write \(X=\sum_j x_j(a_j+a_j^\dagger)\) in its normal modes, with \(x_j\) the zero-point matrix element of \(X\) in mode \(j\). The two branch forces induce a difference of coherent displacements \(|\Delta\alpha_j|=|F x_j\widehat f(\omega_j)|/\hbar\). The symmetrized thermal characteristic function gives the unread path fringe magnitude \(C=e^{-D}\) with \(D=\tfrac12\sum_j|\Delta\alpha_j|^2\coth(\beta\hbar\omega_j/2)\). The two physical final states of the source and bath are displaced Gibbs states. Their root fidelity is \(B=e^{-I}\) with \(I=\tfrac12\sum_j|\Delta\alpha_j|^2\tanh(\beta\hbar\omega_j/2)\). Root fidelity here is \(B=\|\sqrt{\rho_+}\sqrt{\rho_-}\|_1\). This contrast between decoherence and thermal record overlap is known for oscillator environments. [Gaussian-state fidelity](https://doi.org/10.1103/PhysRevLett.115.260501) [System information broadcasting](https://doi.org/10.1103/PhysRevLett.118.150501)

For the continuum of damped modes, \(\chi''(\omega)=(\pi/\hbar)\sum_j x_j^2\delta(\omega-\omega_j)\) on the positive-frequency side in the finite regularization. It gives
\[
\begin{aligned}
 D[f]&=\frac{F^2}{2\pi\hbar}\int_0^\infty
        |\widehat f(\omega)|^2\chi''(\omega)\coth(\beta\hbar\omega/2)\,d\omega,\\
 I[f]&=\frac{F^2}{2\pi\hbar}\int_0^\infty
        |\widehat f(\omega)|^2\chi''(\omega)\tanh(\beta\hbar\omega/2)\,d\omega .
\end{aligned}
\tag{3}
\]
These are the continuum limits of the Gaussian characteristic function and fidelity expressions. A smooth pulse ensures ultraviolet convergence in the Ohmic oscillator model. Any experiment that reads just the resonator or a proper subset of the bath can only get less distinguishability. Even if all the physical modes are available after the pulse, the best equal-prior probability of guessing the path is at most \((1+\sqrt{1-e^{-2I}})/2\). The probability of an error-free declaration with an inconclusive result allowed is at most \(1-e^{-I}\), from the root fidelity of the two outcome distributions. For a finite number of thermal modes at positive temperature the two physical states have full support, so exact declarations have probability zero. The fidelity bound applies without a full-support argument when taking the continuum limit. The experiment does not supply a purification of the initial bath or an additional in-flight monitor. Logging thermal fluctuations before or during the interaction can change what information is available. 

The absorbed work \(W\) in either branch above equilibrium after a closed drive is
\[
 W[f]=\frac{F^2}{4\pi}\int_0^\infty
                \omega|\widehat f(\omega)|^2\chi''(\omega)\,d\omega.
\tag{4}
\]
For each displaced mode its work is \(\hbar\omega_j|\Delta\alpha_j/2|^2\). Summing gives (4). Since \(\tanh x\le x\), there is a useful independent comparison:
\[
 I[f]\le\beta W[f],\qquad B\ge e^{-W/(k_BT)} .
\tag{5}
\]
Thus a calibrated differential force and mechanical work measurement can bound how legible the hypothetical path record would be in this passive mechanism. The low-frequency thermal limit approaches equality in (5). The work and record refer to the force pair centered at zero. A large common excitation or heat source would not by itself imply a difference of the two bath states.

## 3. Measure the two trends by holding and stretching the same pulse

For opening and closing ramps with fixed smooth shape \(r\), \(\int r=1\), write \(f'_H(t)=r(t)-r(t-H)\). At positive temperature, the low-frequency fluctuation–dissipation weight is \(\chi''\coth\to2\kappa/(\beta\hbar)\). The leading loss is \(D=\Gamma_{\rm th}H+O(1)\) at long holds, with
\[
 \Gamma_{\rm th}=\frac{F^2\gamma k_BT}{\hbar^2 M_{\rm eff}\Omega^4}.
\tag{6}
\]
One obtains it by subtracting the constant spectral weight, using Parseval's identity for the constant, and applying the integrability of the residual after multiplying by \(|\widehat r|^2/\omega^2\). The record exponent instead tends to a finite constant: the low-frequency record weight \(\chi''\tanh\) vanishes as \(\kappa\beta\hbar\omega^2/2\), so the remaining integral from the separated ramps is convergent without the low-frequency divergence. An isolated, undamped oscillator has a discrete line and does not produce this long-hold limit. The continuum and its nonzero low-frequency response are necessary here.

Now stretch the entire pulse \(f_\tau(t)=f(t/\tau)\), including both ramps and any hold. For fixed positive \(T\), substituting \(u=\omega\tau\) into (3) gives
\[
 D[f_\tau]\sim\frac{F^2\kappa}{\beta\hbar^2}\,
              \tau\int f(v)^2\,dv,\qquad
 I[f_\tau]\sim\frac{F^2\kappa\beta}{4\tau}\int |f'(v)|^2\,dv.
\tag{7}
\]
Here \(v\) is dimensionless pulse time and \(f'\) in the shape integral is its derivative with respect to \(v\). The rapidly decreasing Fourier transform of a smooth compact pulse suppresses higher-frequency contributions, giving the stated low-frequency asymptotic in the viscous model. The physical picture is that a slow force lets the source follow and return nearly to its starting equilibrium, while its thermal fluctuations keep accumulating relative phase on the test paths. In the model the fringe tends to zero and the two physically accessible final bath states become indistinguishable in the same limit. A theory that treats the lost fringe as evidence of a finished path declaration cannot infer one from this mechanism alone.

## 4. Calibrate the geometry and size

Use the earlier test geometry \(m=10^{-14}\,\mathrm{kg}\), \(a=50\,\mu\mathrm m\), \(\delta=10\,\mu\mathrm m\), and choose an aligned source with \(M=10^{-7}\,\mathrm{kg}\), \(b=1\,\mathrm{mm}\), \(R=10\,\mathrm{mm}\), \(\Omega/2\pi=1\,\mathrm{Hz}\), \(\gamma=0.1\,\mathrm{s}^{-1}\), and \(T=300\,\mathrm K\). In this model the exact Newtonian differential force is \(3.37\times10^{-32}\,\mathrm N\), compared with \(3.20\times10^{-32}\,\mathrm N\) from (1). The static displacement difference of the source is \(4.27\times10^{-27}\,\mathrm m\), while the source's thermal rms displacement is \(2.29\times10^{-8}\,\mathrm m\). Equation (6) gives \(1.36\times10^{-13}\,\mathrm{s}^{-1}\). The calculation assumes disjoint spherical beads and negligible uncontrolled coupling to the support. These are illustrative inputs with no claimed achievable contrast measurement. Existing small-mass gravitational measurements establish ordinary source coupling in quite different geometries. [Westphal et al.](https://doi.org/10.1038/s41586-021-03250-7)

An experiment can vary the material source temperature while calibrating \(\chi''\) and compare fixed-ramp and stretched-pulse fringes. The thermal contribution follows the measured low-frequency noise in (6). Reorient or move the material source to check the \(P_4^2/R^{10}\) scaling of the leading dephasing rate. A direct source or bath readout and an independent phase/noise correction would help test whether there is a persistent path record. A separate irreversible mechanism would need its own coupling and a prediction beyond the thermal phase loss and recoverable source dynamics derived here.

Run [the numerical check](thermal_mass_noise_check.py) with Python, NumPy, and SciPy. It checks 182 finite-temperature displacement, slow-pulse, and hold-time cases and reproduces the example.
