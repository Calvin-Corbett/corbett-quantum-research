# How well can a nearby gravity probe read a source outcome?

**Result.** In a Newtonian model that uses the same smoothed Coulomb kernel for the force and the Diósi–Penrose (DP) noise, a nearby force probe has an exact information ceiling. The bound applies to arbitrary quantum processing of the probe, including ancillas or many correlated probes with no independent access to the noise. If the source retains \(99\%\) visibility when the probe is omitted, the probe can identify its source branch with probability at most \(52.83\%\) for equal priors. A microscopic quadrupole example lies far below even this ceiling.

## 1. Compare prescribed source histories and a calibrated force receiver

The [closed mass cycle](closed-quadrupole-radiation-budget.md) considered readout through outgoing radiation. Instead place a probe near the source during its two calibrated histories \(\mu_0(t),\mu_1(t)\), treated as prescribed c-number mass densities for the branch-readout experiment. Assume the source motion is independently controlled and probe backaction does not change these calibrations. Assume the near zone and the following two terms use exactly the **same** positive regularized Newton kernel \(K\):
\[
 H_j(t)=-G\langle\hat\mu_P,\mu_j(t)\rangle_K,\qquad
 {\cal L}_{\rm DP}\rho=-\frac{G}{2\hbar}
          \int d^3x\,d^3y\,K(x,y)[\hat\mu_P(x),[\hat\mu_P(y),\rho]] .
\tag{1}
\]
All source and probe form factors can instead be included in the densities on the unsmoothed Coulomb inner product. The model includes a Newtonian force due to a fixed branch, and a universal localizing term acting also on the probe. It is related to the matched force-and-noise example of Tilloy and Diósi. The coefficients and matching in (1) are explicit assumptions for this bound. [Tilloy and Diósi, principle of least decoherence](https://arxiv.org/abs/1706.01856). [Kafri, Taylor and Milburn on a classical gravitational channel](https://doi.org/10.1088/1367-2630/16/6/065020). Unlike an experiment directly reading a hypothesized [mass-density record](gravity-field-record-resolution.md), the receiver here operates on the nearby probe and its own readout apparatus.

In the real Hilbert space defined by the Coulomb inner product, expand \(\hat\mu_P\) in an orthonormal basis. Truncation to finitely many modes and bounded probe operators suffices for the argument, with a limit when the coupled channels converge and \(\Delta\mu=\mu_1-\mu_0\) is square-integrable in space and time in this norm. The dissipator in (1) has a random-unitary realization obtained by coupling those Hermitian probe observables to independent standard Wiener increments, with stochastic Hamiltonian strength \(\sqrt{\hbar G}\). This representation reproduces the unconditional probe dynamics. It does not identify the physical stochastic trajectory of a collapse theory.

The deterministic force then enters that same Wiener representation by shifting the trajectory mean by \(-\sqrt{G/\hbar}\,\mu_j(t)\,dt\) in kernel coordinates. Given the shifted waveform, all the probe dynamics and any branch-independent measurements, conditional controls or ancillas are the same for the two hypotheses. Therefore the law of any observed probe history is a classical or quantum operation applied to the two shifted Gaussian laws. Processing those laws can only reduce their distinguishing power. The argument does not rely on a Gaussian probe state, an oscillator approximation, or a fixed readout quadrature. It excludes access to an independent physical record of the unshifted noise, direct access to the source, and feedback that changes the prescribed source pair.

## 2. A force-reading ceiling from a separate visibility measurement

Let
\[
 \Lambda_s=\frac{G}{2\hbar}\int_0^T\|\Delta\mu(t)\|_K^2dt .
\]
For the same two source histories with the probe omitted, the model damps the branch coherence by \(e^{-\Lambda_s}\). This follows by applying the double commutator to the branch off-diagonal, assuming the density histories are well localized and can be externally recombined. The two complete shifted-waveform hypotheses in section 1 have squared mean separation \(S=2\Lambda_s\) in their whitened noise. The sufficient statistic is the inner product of the record with the mean difference. With equal priors its threshold detector gives
\[
 P_{\rm probe}^{\rm succ}\le \Phi(\sqrt{\Lambda_s/2}).
\tag{2}
\]
The hypotheses remain equivalent for finite \(\Lambda_s\), so the probe cannot supply an exact error-free outcome declaration at a finite stopping time with finite accumulated exposure. Accessible Gaussian waveforms with a calibrated disagreement or an inconclusive flag obey the same data processing restriction. The bound concerns reading a prescribed source branch through its force, independently of whether the source had already selected one branch during a separate dynamical run.

With a protected-reference calibration on the source alone, a measured visibility at least \(V\) implies \(\Lambda_s\le-\log V\) when the remaining mechanisms only reduce visibility and the calibration does not feed back a record of the candidate noise. Thus \(V=0.99\) gives the ceiling \(0.528257\). Conversely, \(99\%\) force discrimination requires \(\Lambda_s\ge2[\Phi^{-1}(0.99)]^2\), hence intrinsic source visibility \(e^{-\Lambda_s}\le1.992\times10^{-5}\) in the corresponding probe-omitted experiment. High source-only visibility and higher-than-allowed force discrimination on the same calibrated histories would rule out (1) as the full channel. Low visibility or poor force discrimination alone would not establish an intrinsic selection process. Additional ordinary dephasing and ordinary force noise can degrade both measurements.

## 3. What several nearby mechanical probes actually collect

For small probe displacements \(x_j\) expand \(\hat\mu_P=\mu_{P,0}+\sum_j f_j\hat x_j\), where \(f_j\) is the calibrated density derivative of the complete probe assembly with respect to that coordinate. Let \(\mathsf B\) map the coordinate coefficients to these density modes. The force difference and white force covariance are
\[
 \Delta\boldsymbol F=G\mathsf B^\dagger\Delta\mu,\qquad
 C=\hbar G\,\mathsf B^\dagger\mathsf B.
\]
The probe momentum increments have covariance \(C\,dt\) in the random-unitary realization. Optimizing over measurements of the full classical force trajectory gives squared mean separation
\[
 S_P=\int\Delta\boldsymbol F^{\mathsf T} C^+
               \Delta\boldsymbol F\,dt
     =\frac{G}{\hbar}\int\|P_{\operatorname{ran}\mathsf B}\Delta\mu(t)\|_K^2dt
     \le 2\Lambda_s ,
\tag{3}
\]
with \(+\) the Moore–Penrose inverse. The optimal waveform success bound is \(\Phi(\sqrt{S_P}/2)\). The projection follows from \(\mathsf B(\mathsf B^\dagger\mathsf B)^+\mathsf B^\dagger=P_{\operatorname{ran}\mathsf B}\). A combination with exactly zero DP force noise has zero source signal as well, because it corresponds to a zero density mode. Different probe locations and correlations can improve the projection, but redundant probes or squeezing cannot lift the full-field ceiling. Arbitrary time-dependent access to these calibrated linear modes gives the same pointwise projection integrated in time. Other inaccessible noise can only reduce the modeled receiver's performance when independently added. Different kernels for the force and localization need a separate analysis.

For one Gaussian probe of mass \(M\) and effective density width \(\sigma\), with all bodies smeared at the stated weights, the kernel for two matching-width Gaussian densities is \(K_\sigma(r)=\operatorname{erf}(r/(2\sigma))/r\). More directly, the probe self-overlap curvature contains
\(K_\sigma(0)-K_\sigma(d)=d^2/(12\sqrt\pi\sigma^3)+O(d^4/\sigma^5)\).
Thus \(C/M^2=\hbar G/(6\sqrt\pi\sigma^3)\) for the acceleration noise in this small-displacement approximation. Increasing \(M\) at fixed form factor amplifies both the signal and this intrinsic noise by the same amount. Changing the width, geometry, or force-to-record transduction is a different operation. In a squeezed free mechanical probe, integrating momentum for a constant force can approach the ceiling from this diffusion in the limit of negligible initial momentum noise. The useful signal for a nonconstant force is a calibrated matched temporal mode, and actual receiver bandwidth and backaction further constrain it.

For the preceding cubic-cycle example, the acceleration impulse is \(2.929\times10^{-23}\,\mathrm{m/s}\). Use its quadrupole near-zone approximation at \(r=500\,\mu{\rm m}\), pulse duration \(1\) ms, and illustrative common smearing width \(1\,\mu{\rm m}\). Its squared waveform norm is \((4900/3003)\) times the squared impulse divided by the pulse duration. Equation (3) for one axial probe then predicts at most \(9.17\times10^{-9}\) success above chance, even with ideal access to that noisy force. Computing the bare DP exponent directly from the same smoothed bead densities gives \(0.03278\). Thus the one probe samples only a tiny part of the model's source-sensitive mass directions. These numbers are a matched-kernel calculation with idealized bead profiles and negligible actuator contributions. Existing gravitational force measurements on small laboratory masses are a distinct calibration regime. [Westphal et al., gravity between millimetre-sized masses](https://doi.org/10.1038/s41586-021-03250-7).

Run [the numerical check](near_field_force_noise_check.py) with Python, NumPy, and SciPy. It verifies 109 cases for the kernel projection, the diffusion coefficient, the visibility threshold, and the calibrated example.
