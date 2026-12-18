# Can equilibrium gravity noise supply the proposed choice mechanism?

18 December 2026 · [Static mirror hold](mirror-dp-hold-selector.md) · [Warm material sources](thermal-mass-noise.md) · [Protected-reference erasure](gravity-record-erasure-test.md)

A passive ground-state field with the same static force response as the Diósi–Penrose (DP) kernel can produce at most \(72.46\%\) of the proposed white-noise dephasing exponent in an ideal fixed hold. Its dephasing per unit time vanishes for long holds. An equilibrium field at positive temperature can match the long-hold rate in the model, with a dissipative force response fixed by that rate. The force measurement can therefore test this source of noise separately from asking if a path became definite.

## Tie the proposed noise to the response of one physical field

Consider two prescribed static densities \(\mu_\pm\) of the held apparatus, including recoil. The difference \(\Delta\mu=\mu_+-\mu_-\) probes the Hermitian field observable \(X=\int d^3x\,\Delta\mu(\mathbf x)\Phi(\mathbf x)\). Use a passive equilibrium Gaussian field with linear coupling, so its noise spectrum determines the magnitude of the branch overlap exactly. Let \(S_X(\omega)=\int dt\,e^{i\omega t}\langle\{\delta X(t),\delta X(0)\}\rangle/2\) be the two-sided symmetrized spectrum. Let \(\chi\) be the field's retarded response in the same channel, defined by a drive \(-h(t)X\). For \(\omega>0\), the equilibrium fluctuation–dissipation theorem and the static dispersive sum rule give

\[
S_X(\omega)=\hbar\coth\!\left(\frac{\hbar\omega}{2k_{\rm B}T}\right)\chi''(\omega),
\qquad
A=\frac{2}{\pi}\int_0^\infty \frac{\chi''(\omega)}{\omega}\,d\omega ,
\quad \chi''(\omega)\ge0 .
\tag{1}
\]

Here \(A=\chi'(0)-\chi'(\infty)\) is the static response supplied by the fluctuating field. We assume finite \(A\) and no frozen classical zero-frequency component. Delta lines at positive frequencies can be treated as measures in (1). The essential physical assumption in the comparison is that this same response accounts for the projected Newton kernel,

\[
A=G\iint d^3x\,d^3x'\,
\frac{\Delta\mu(\mathbf x)\Delta\mu(\mathbf x')}{|\mathbf x-\mathbf x'|}
=2\hbar\Gamma_{\rm DP}.
\tag{2}
\]

The densities in (2) use the same smearing as the force/noise model being tested. A separately specified instantaneous force is excluded from the dispersive budget \(A\). If there are additional forces or noise sources, calibrate the dispersive response of the tested channel itself. Equations (1)–(2) define a class of ordinary field explanations, without assuming that the Newtonian constraint of general relativity itself is a dissipative mode. [Callen and Welton](https://doi.org/10.1103/PhysRev.83.34) · [Kubo](https://doi.org/10.1143/JPSJ.12.570).

In a hold of length \(H\), take the branch coupling difference constant and remove deterministic phases. The visibility is \(e^{-D(H)}\), where

\[
D(H)=\frac{1}{2\hbar^2}
\int_{-\infty}^\infty\frac{d\omega}{2\pi}\,
S_X(\omega)\left|\int_0^H e^{i\omega t}\,dt\right|^2.
\tag{3}
\]

A white spectrum at \(S_X=\hbar A\) would give \(D_{\rm DP}=\Gamma_{\rm DP}H\). Equation (3) is the usual Gaussian influence functional in this held, pure-dephasing limit. [Feynman and Vernon](https://doi.org/10.1016/0003-4916%2863%2990068-X).

## A passive vacuum cannot supply the full hold loss

At zero temperature define the positive unit measure \(dP(\omega)=2\chi''(\omega)d\omega/(\pi A\omega)\). Equations (1)–(3) give the exact identity

\[
\frac{D_0(H)}{\Gamma_{\rm DP}H}
=\int_0^\infty dP(\omega)\,
\frac{\sin^2(\omega H/2)}{\omega H/2}
\le 0.724611354\ldots .
\tag{4}
\]

The filter has its global maximum at \(\omega H/2=1.165561\ldots\), the first positive solution of \(\tan x=2x\) in \((0,\pi/2)\). After \(\pi\), the envelope \(1/x\) lies below that maximum. A passive single oscillator with its entire static response at the maximizing frequency attains (4) for that hold. For any fixed field spectrum, the bounded filter tends pointwise to zero at every positive frequency as \(H\to\infty\). Dominated convergence therefore gives \(D_0(H)/H\to0\) without fixing a low-frequency power law. A smoothed rectangular pulse made by convolving the hold with a normalized nonnegative ramp has a Fourier magnitude no larger than the rectangle and obeys the same bound relative to \(\Gamma_{\rm DP}H\). The test requires control of any additional ramp dynamics.

At an illustrative hold with \(\Gamma_{\rm DP}H=1\), a vacuum following (1)–(2) gives protected Bell fidelity at least \(0.7423\) even when the bath is discarded. White DP gives \(0.6839\). This differs from the [earlier radiative calculation](gravity-wave-noise.md), which used the specific graviton spectrum of a conserved source. Equation (4) only requires the calibrated response and equilibrium Gaussian model and does not assume a propagating spectrum.

There is also a spectral version of this restriction. If \(S_X(\omega)\ge b\hbar A\) throughout an interval \([\omega_1,\omega_2]\), with \(b>0\), then (1) requires

\[
\frac{2b}{\pi}\int_{\omega_1}^{\omega_2}
\tanh\!\left(\frac{\hbar\omega}{2k_{\rm B}T}\right)\frac{d\omega}{\omega}
\le1 .
\tag{5}
\]

In vacuum a full DP-level band has \(\omega_2/\omega_1\le e^{\pi/2}=4.81048\ldots\). Such a band cannot extend down to zero frequency. At positive temperature, a full-level band starting at zero has upper edge \(\Omega\hbar/(2k_{\rm B}T)\le2.10908\ldots\). The inequality bounds the bandwidth of this equilibrium explanation, as well as its finite-hold decay.

## A warm field can imitate the long-hold rate, with a force lag

Suppose \(\chi''(\omega)/\omega\to A\tau\) at low frequency. Then \(S_X(0)=2k_{\rm B}TA\tau\). A long hold reproduces the DP rate only at

\[
\tau=\frac{\hbar}{2k_{\rm B}T}.
\tag{6}
\]

Thus a small calibrated drive \(h(t)=h_0\cos(\omega t)\) that probes the same channel produces a dissipative quadrature \(h_0\chi''(\omega)\) and mean work per cycle \(\pi h_0^2\chi''(\omega)\) on the bath. The low-frequency response must have a phase lag of approximately \(\omega\tau\), after calibrating the finite static field response \(A\). An ordinary equilibrium bath with weaker measured dissipation cannot supply the required low-frequency noise. At \(1\,\mathrm{mK}\) the required lag coefficient is \(3.82\,\mathrm{ns}\). This is an illustrative temperature for a response calibration.

An explicit ordinary model realizing the low-frequency rate is a damped linear mode with \(\chi(\omega)=A/[1-(\omega/\omega_0)^2-i\omega\tau]\), where \(\omega_0\tau=1\). It has passive poles, finite static response and a well-behaved high-frequency spectrum. With the equilibrium noise in (1) and the temperature in (6), the ratio \(D/(\Gamma_{\rm DP}H)\) at \(H=100\tau\) is \(1.0032\). For the same mechanical response in vacuum it is \(0.03684\). These are calculated controls for the projected bath coordinate. They do not constitute a spatially causal gravitational field theory. [Checks and output](results/dp-passive-noise-budget.txt).

## Check whether the noise made anything irreversible

The ordinary bath explanation supplies branch-dependent unitary evolution of the bath. If the relevant bath record is completely accessible and can be measured in a correcting basis, the held source and its isolated reference can recover their initial Bell state. For two branches with bath unitaries \(U_+\) and \(U_-\), a fully resolved spectral read of \(U_-U_+^\dagger\) on the outgoing bath gives bins with equal path probabilities and known relative phases. Correct those phases on the source. This ideal control is independent of whether the same bath, when discarded, gives the DP long-hold slope. Physical access to the correcting basis must be demonstrated. [Environment-assisted correction](https://arxiv.org/abs/quant-ph/0209025).

A candidate that makes a definite path at a first Poisson event of rate \(\Gamma_{\rm DP}\) gives a different prediction after correction. If its hazards are \(\Gamma_{\rm DP}p_\pm\), with \(p_\pm\) the held weights, the event time is exponential and its label follows the Born weights. The normalized state is then in exactly one path and a separate physical mark must carry the label. On these event trials the reference and source are separable, so even an ideal correction gives all-trial fidelity at most \((1+e^{-\Gamma_{\rm DP}H})/2\). The equilibrium rate and susceptibility alone supply neither such a jump nor such a mark.

Use a weak drive to measure the absorptive response in the same mass channel, with independently measured temperature, then compare the static-hold fringe and the protected reference with the phase correction enabled. Independently calibrate the hold ramps, ordinary environmental loss and phase-tag coverage. Repeating the response and visibility scans with altered temperature can test the equilibrium relation without treating an unexplained loss as a path choice. The [checker](dp_passive_noise_budget_check.py) verifies the filter extremum, bandwidth limit and damped-mode example. There is no experimental detection of the proposed gravitational bath or selection event in this calculation.
