# Can a metric tensor avoid the light-cone obstruction for gravity noise?

18 December 2026 · [Scalar light-cone result](dp-lorentz-scalar-noise.md) · [Conserved source for a flash](gravity-flash-conserved-source.md) · [Protected-reference erasure](gravity-record-erasure-test.md)

For spacelike Fourier modes, a Lorentz-invariant classical metric covariance with nonnegative variance on conserved sources can respond only to the trace of their stress tensor. A tensor field of this kind therefore inherits the scalar light-cone obstruction to an exact static Diósi–Penrose (DP) spectrum. Using the ordinary graviton exchange numerator as the covariance would give negative noise for a conserved energy-current contrast. These are constraints on this proposed source of outcome noise, under linear coupling and without a preferred frame.

## Require positivity only on physically coupled sources

Use signature \((-+++)\), fixed Fourier mode \(p^\mu=(\nu,\mathbf k)\), and a symmetric stress contrast \(T^{\mu\nu}(p)\) between two apparatus histories. Assume it includes supporting matter as needed for \(p_\mu T^{\mu\nu}=0\). The candidate couples a classical random metric \(h_{\mu\nu}\) linearly to \(T^{\mu\nu}\). Translation invariance gives a covariance diagonal in Fourier momentum. Write its contracted spectral density as a Hermitian quadratic form \(Q_p(T)\) on conserved symmetric tensors. A field with classical records must have \(Q_p(T)\ge0\) for every conserved test stress. This is a gauge-invariant condition on the coupled observable. Longitudinal metric shifts proportional to \(p_\mu\xi_\nu+p_\nu\xi_\mu\) vanish on those tests. Positivity of a gauge-dependent matrix of unconstrained metric components is unnecessary. Standard stochastic gravity also requires positivity of its noise kernel. Its usual stress noise is a separate construction. [Hu and Verdaguer, stochastic gravity](https://arxiv.org/abs/0802.0658).

For a spacelike mode with \(s=p_\mu p^\mu>0\), choose a frame where \(p=(0,\sqrt{s},0,0)\). Conservation removes row and column 1 of \(T\). The remaining components form a symmetric tensor on the time, \(y\) and \(z\) axes. Lorentz transformations leaving \(p\) fixed include boosts mixing time with either of those axes. Covariance requires invariance of \(Q_p\) under those boosts. The argument uses a density on the open spacelike region, where the proposed static DP slice has support. It leaves lightlike graviton radiation and other momentum sectors outside this reduction. [The spacelike little group](https://www.mdpi.com/2073-8994/17/8/1257).

## Nonnegative spacelike tensor noise has only a trace channel

Let \(e_0,e_y,e_z\) denote the three basis vectors in that subspace. A boost in the time–\(y\) plane sends \(n_\pm=(e_0\pm e_y)/\sqrt2\) to \(e^{\pm\theta}n_\pm\), while \(e_z\) stays fixed. The tensors \(n_\pm n_\pm\) and \(n_\pm\odot e_z\) are therefore multiplied by \(e^{\pm2\theta}\) and \(e^{\pm\theta}\), respectively, with \(\odot\) denoting the symmetric product. If a tensor is multiplied by \(e^{w\theta}\) with \(w\ne0\), invariance and homogeneity of the quadratic form give

\[
Q_p(T)=e^{2w\theta}Q_p(T),
\qquad Q_p(T)=0.
\]

For a positive semidefinite form, each such zero is in its kernel. This follows from Cauchy–Schwarz for the associated sesquilinear form. The first boost puts \(e_0^2+e_y^2\), \(e_0\odot e_y\), \(e_0\odot e_z\) and \(e_y\odot e_z\) in the kernel. The time–\(z\) boost adds \(e_0^2+e_z^2\). The five tensors span the entire traceless subspace of conserved tensors. Therefore

\[
Q_p(T)=a(s)\,|\eta_{\mu\nu}T^{\mu\nu}|^2,\qquad a(s)\ge0.
\tag{1}
\]

This proves the restriction even when the originally proposed covariance is given only on conserved sources. It also applies to complex Fourier amplitudes. The [numerical check](dp_spacelike_tensor_check.py) independently solves the real boost-invariance equations and finds two invariant forms before positivity. These are the trace square and \(T_{\mu\nu}^*T^{\mu\nu}\). The latter contraction has both signs on the traceless subspace, consistent with (1).

In the static slow-matter limit the trace is approximately minus the energy density. Exact DP matching for it at every spatial wave number fixes \(a(s)\propto e^{-\sigma^2s}/s\). Conservation does not make the trace vanish on approach to the light cone. In an open patch about nonzero \(\mathbf k\), choose a smooth spatial unit vector \(e\) perpendicular to \(\mathbf k\), with \(e^0=0\), and take the test \(T^{\mu\nu}=\varphi(p)e^\mu e^\nu\). It is conserved for all \(\nu\) there and its trace is \(\varphi(p)\). A smooth \(\varphi\) nonzero on the cone tests the same \(\int_0^\epsilon ds/s\) divergence as the [scalar calculation](dp-lorentz-scalar-noise.md). The conjugate patch can be added so the test is real in spacetime. Extra longitudinal terms cannot modify the contracted variance. Matching DP only on a finite static band, or changing the small-\(s\) trace spectrum, can avoid this divergence.

## Test the proposal to turn graviton exchange into the noise

The contraction for ordinary one-graviton exchange between conserved currents has the tensor numerator

\[
Q_{\rm exchange}(T)=T^*_{\mu\nu}T^{\mu\nu}
-\frac12|\eta_{\mu\nu}T^{\mu\nu}|^2 .
\tag{2}
\]

This describes an interaction amplitude. Using the same expression as the variance of a classical metric is a separate candidate. At \(p=(0,\sqrt{s},0,0)\), consider three unit-Frobenius-norm stresses with their common band factor removed.

| Stress contrast | Nonzero entries | \(Q_{\rm exchange}\) | Trace-squared noise |
| --- | --- | ---: | ---: |
| Held energy density | \(T^{00}=1\) | \(+1/2\) | \(1\) |
| Transverse energy current | \(T^{0y}=T^{y0}=1/\sqrt2\) | \(-1\) | \(0\) |
| Transverse shear | \(T^{yz}=T^{zy}=1/\sqrt2\) | \(+1\) | \(0\) |

The signs come from lowering one time index on the current components. All three contrasts meet \(p_\mu T^{\mu\nu}=0\). The current example can arise as a difference of ordinary positive-energy streams moving with opposite transverse velocities and the same stationary density profile. In an ideal periodic transverse direction, an envelope varying only along \(x\) gives no longitudinal flux. A finite apparatus must also include its return flows or supports. A negative \(Q_{\rm exchange}\) on a current contrast is an obstruction to the proposed covariance. It places no restriction on using (2) as a gravitational response or exchange amplitude. [Datta, Gabrielli and Mele, graviton exchange with conserved currents](https://arxiv.org/abs/hep-ph/0406149).

For example, calibrate the proposed exchange-as-noise spectrum on the density contrast to a dephasing exponent \(D=0.1\). It then predicts \(D=-0.2\) on the equal-norm transverse current. A matched source/reference pair would have coherence multiplier \(e^{0.2}>1\). The purported reduced state has a negative eigenvalue \((1-e^{0.2})/2=-0.1107\). This is a direct failure of the quantum channel required for the proposed event mechanism, even before assigning events or their statistics.

## Compare a real record with the trace-only control

For a positive trace-only covariance whose light-cone spectrum has been regulated, the conserved energy-current and shear channels have no spacelike noise in this model. A density contrast can still acquire a random phase. With a classical stochastic Hamiltonian, that phase leaves the path weights fixed in every run. If a phase record is accessible, correcting it can restore the initial entanglement. To make that noise choose a path would require a different conditional update law and a physical mark. For example, a sharp first event with hazards proportional to the held path weights can reproduce the Born probabilities by construction. A source-reference state is separable after such a projection and cannot return above Bell fidelity \(1/2\) on those trials.

A prospective test would compare the density and current contrasts in the same spacelike Fourier band, including the mechanical stresses of the complete source. Calibrate the synthesized traces and common hold ramps separately, then measure the protected-reference return with the candidate channel absent and with independently injected phase noise. An engineered stress or phase analog can test the covariance and reversal logic. No new gravitational fluctuations or outcome records are measured in this work. The result rules out repairing the exact static DP spectrum by replacing the scalar with a positive Lorentz-invariant metric covariance of this particular kind.
