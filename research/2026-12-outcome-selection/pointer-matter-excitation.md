# Does a spacetime pointer field excite ordinary matter?

**Result.** A real causal coupling to the proposed spacetime pointer field writes matter information and also drives both upward and downward matter transitions. For the same coupling, a short nonnegative write kernel imposes a lower bound on the upward rate needed to write an exact record quickly. Allowing opposite signs in the kernel can notch out one transition frequency. The minimum integrated noise required for that notch grows as the inverse fourth power of the kernel duration at fixed calibration.

## One coupling, two measurements

Use the [auxiliary field](spacetime-pointer-positive-energy.md) with \([a(h),a^\dagger(k)]=\langle h,k\rangle\) on \(L^2\) of spacetime and its empty Fock state. In the laboratory rest frame couple a matter observable \(Q\) to \(A_t=a(k_t)+a^\dagger(k_t)\), with interaction Hamiltonian \(\hbar g Q A_t\). The writing profile is \(k_t(y)=k(y^0-t,\mathbf y)\), real and supported in a finite future window of duration \(L\). Its spatial support is within the future light cone of the write. A common time delay to allow a nonzero spatial aperture only adds an overall spectral phase. This is a controllable sector of the \(J(x)A(x)\) writing interaction discussed by Bedingham. The readout of the auxiliary field can be postponed, or performed on cells that are already in the past of the readout and will receive no later writes. The unread matter channel in this calculation is the same in either case. [Bedingham, sections 2 and 6–7](https://arxiv.org/abs/1003.2774)

These real quadratures commute. With the pointer vacuum they have zero mean and stationary Gaussian correlation \(C(t-s)=\langle k_t,k_s\rangle\), which is real and even. Define
\[
F_\omega(\mathbf y)=\int k(s,\mathbf y)e^{i\omega s}\,ds,\qquad
S(\omega)=\|F_\omega\|^2_{L^2(d^3y)},\qquad
C(\tau)=\int\frac{d\omega}{2\pi}e^{-i\omega\tau}S(\omega).
\]
In particular the vacuum of this pointer field gives an even spectrum. In the stationary limit it can supply the energy for a transition to a higher matter level, since the auxiliary spectrum also accommodates the corresponding negative energy. This argument concerns a transverse matrix element of the writer. A commuting coupling to a fixed Hamiltonian produces dephasing alone.

In the record-setting control, choose the matter basis so \(Q=Z\) is conserved. The two branches create opposite coherent displacements, \(\pm i g\int_0^T k_t\,dt\) up to a common choice of sign. The pointer-state overlap, and the matter visibility after ignoring the pointer, are both
\[
v(T)=\exp\!\left[-2g^2\left\|\int_0^T k_t\,dt\right\|^2\right].
\]
The rate at long times is \(\Gamma_0=2g^2 S(0)\). With equal initial weights, any measurement of the pointer states alone can produce a truly conclusive label on at most \(1-v(T)\) of the trials. The bound is attainable by optimal unambiguous discrimination of two known pure states if their modes are accessible. This grants the proposed process the best possible pointer readout. [Chefles, quantum state discrimination](https://arxiv.org/abs/quant-ph/0010114)

In the heating control use the same calibrated coupling coefficient and profile, with the probe Hamiltonian oriented so the same matter observable has transverse matrix element of magnitude one between two energy levels split by \(\hbar\omega\). A weaker transverse matrix element multiplies the transition rate by its squared magnitude. The leading excitation probability from the ground state is
\[
g^2\int_0^T\!\int_0^T C(t-s)e^{i\omega(t-s)}\,dt\,ds.
\]
In the weak-coupling rate regime, for an interval long compared with the correlation time and with population changes either small or fit to a two-state rate equation, the upward and downward contributions are
\[
\Gamma_\uparrow(\omega)=\Gamma_\downarrow(\omega)=g^2 S(\omega).
\]
The equality and the calibration \(2\Gamma_\uparrow/\Gamma_0=S(\omega)/S(0)\) apply to the pointer contribution. Other sources of relaxation and cold-state excitation need separate calibration. The finite-window integrals above are the appropriate controls when the rate regime is unresolved. [Schoelkopf et al., noise spectroscopy](https://arxiv.org/abs/cond-mat/0210247)

## Short positive kernels give a rate and deadline bound

Assume the real kernel has no sign changes in time at each \(\mathbf y\). A magnitude may vary across space and time. Put \(a=\omega L/2\). For \(0\le a\le\pi/2\), bring the center of the temporal support to zero. Every phase in \(F_\omega(\mathbf y)\) has real projection at least \(\cos a\) along the center phase. It follows that
\[
\frac{2\Gamma_\uparrow(\omega)}{\Gamma_0}=\frac{S(\omega)}{S(0)}
\ \ge\ \cos^2 a.
\]
Symmetric narrow positive bursts at the edges of the allowed interval approach equality. This restriction on the temporal kernel can be checked from the writer's impulse response. It is an assumption about this candidate's coupling.

The same sign condition bounds writing at any finite \(T\). Pointwise in space, the time-convolved profile \(\int_0^T k(y^0-t,\mathbf y)\,dt\) has magnitude at most \(|F_0(\mathbf y)|\) and its integral of absolute magnitude over \(y^0\) equals \(T|F_0(\mathbf y)|\). Together these give
\[
\left\|\int_0^T k_t\,dt\right\|^2\le T S(0),\qquad
P_{\rm exact}(T)\le 1-e^{-\Gamma_0 T}.
\]
Thus a calibrated limit \(\Gamma_\uparrow\le J\) at the same coupling bounds \(P_{\rm exact}(T)\) by \(1-\exp[-2JT/\cos^2 a]\) when \(a<\pi/2\).

As an experimental scale, Jin et al. report a \(4.97\,\mathrm{GHz}\) transition, about \(0.1\%\) residual excited population, and an \(80\,\mu\mathrm{s}\) lifetime. In a stationary two-state rate model those give an upward budget of roughly \(p_e/T_1=12.5\,\mathrm{s}^{-1}\) if all the observed excitation is assigned to the hypothetical field. If the matter matrix element and field coupling were matched across the two controls and the nonnegative writing window were \(20\,\mathrm{ps}\), the maximum \(\Gamma_0\) would be \(27.6\,\mathrm{s}^{-1}\) and the exact-label fraction by \(1\,\mu\mathrm{s}\) at most \(2.76\times10^{-5}\). Under these same calibration assumptions, \(99\%\) exact success by \(1\,\mu\mathrm{s}\) requires at least \(100.45\,\mathrm{ps}\) of temporal support for a nonnegative kernel. This is a necessary condition and the published qubit experiment supplies a rate scale, not a measurement of the hypothetical pointer coupling. [Jin et al., transmon residual population](https://arxiv.org/abs/1412.2772)

## The exact cost of a signed cancellation

For an arbitrary real temporal shape with \(S(0)>0\), use the independently calibrated spectral area to define a dimensionless ratio
\[
{\cal A}=\frac{L\int S(\omega)\,d\omega/(2\pi)}{S(0)}
       =\frac{L\int\|k(s,\cdot)\|^2\,ds}{\|\int k(s,\cdot)\,ds\|^2}
       \ \ge\ 1.
\]
Let \(\mu=\sin a/a\) and \(w=(1+\sin(2a)/(2a))/2-\mu^2\). These are the mean and variance of the cosine on the centered time interval. In the real part of the Fourier transform, write \(k(s,\cdot)=F_0/L+\delta k(s,\cdot)\) with \(\int\delta k\,ds=0\). The constant part contributes \(\mu F_0\), and Cauchy–Schwarz bounds the correction from the centered cosine by \(\sqrt{({\cal A}-1)w}\|F_0\|\). Therefore
\[
\frac{\sqrt{S(\omega)}}{\sqrt{S(0)}}\ \ge\
\left[|\mu|-\sqrt{({\cal A}-1)w}\right]_+ .
\]
This is sharp for a budget of at most \({\cal A}\). A separable real kernel consisting of a constant plus the centered cosine attains the bound, choosing the cosine coefficient to cancel as much of \(\mu\) as the budget permits. Its centered imaginary response is zero by symmetry. A fixed spatial profile can realize this shape within the future cone by delaying its entire support until that aperture is inside the cone. Smooth endpoint tapers approach the same optimum.

To remove a nonzero transition frequency exactly, a real kernel with \(\mu\ne0\) needs \({\cal A}\ge1+\mu^2/w\). For \(\omega L\ll1\), \(w\sim a^4/45\), so the required ratio grows as \(720/(\omega L)^4\). The \(20\,\mathrm{ps}\) exact notch at \(4.97\,\mathrm{GHz}\) has \({\cal A}_{\min}\simeq4646\). An exact notch at one frequency is allowed. A compact write kernel with \(S(0)>0\) cannot vanish on an open frequency band: each scalar projection of \(F_\omega\) is analytic in \(\omega\). A gap scan tests the signed-cancellation mechanism, and a measured spectral area gives a quantitative bound without presupposing the sign of the impulse response.

## Comparison in a detector experiment

Calibrate the same protected probe in the two orientations of its splitting. Measure its low-frequency visibility in the commuting setting, then measure ground-to-excited and excited-to-ground rates with a transverse matrix element and a varied gap. Determine the state-independent control backgrounds in both settings. If the inferred write strength would make a definite field record within a given deadline, compare the required excitation against the measured budget. Delaying auxiliary readout or counting a phase-only control cannot remove the positive matter excitation produced during the write in this model.

An exactly diagonal or independently gated coupling can leave a prepared energy ground state quiet. This work identifies the additional constraint when the same local writer is supposed to operate across different matter Hamiltonians. The transverse matrix elements of a universal mass-density coupling in real devices remain uncalibrated. The [reproduction](pointer_matter_excitation_check.py) verifies 96 kernel inequalities, 84 extremizers and 72 finite-window integrals. The comparison experiment is proposed and remains unrun.
