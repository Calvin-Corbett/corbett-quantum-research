# Can a conserved mass redistribution make the outcome pulse?

**Result.** A compact positive-energy source can transmit a first event as a change in its mass quadrupole, with compensating mass currents and stresses. There is a sharp geometric limit on how far the quadrupole can overshoot, and finite mass currents limit how fast it can change. Three synchronized tidal probes can recover the source's outgoing quadrupole waveform even when a single probe sees a transient produced by time-derivative terms in the exterior field. The construction implements a record after a prescribed trigger. It leaves the physical origin of that trigger open.

## 1. Separate the source from the field transient

Use weak gravity at first order about flat spacetime and retarded boundary conditions. Hold the common monopole and center of mass fixed and subtract the stationary tidal baseline. Take the changing exterior field to be a mass quadrupole. Along its symmetry axis let \(Q(u)\) be its outgoing \(zz\) moment, with \(u=t-R/c\) at radius \(R\). The longitudinal relative acceleration per unit probe separation is
\[
\mathcal T(R,u)=-c^2R_{0z0z}(t,R)
=\frac{18G}{R^5}
 \left[Q(u)+\frac{R}{c}\dot Q(u)+\frac{R^2}{3c^2}\ddot Q(u)\right].
\tag{1}
\]
The sign convention is the one that gives a positive \(\mathcal T\) along the axis for a positive static quadrupole. In linearized harmonic gauge the axial components can be written in terms of \(f(t,R)=Q(t-R/c)/R\):
\[
h_{00}=\frac{G}{c^2}\left(\partial_R^2 f-\frac{\partial_R f}{R}\right),\qquad
h_{0z}=\frac{2G}{c^3}\partial_R\dot f,\qquad
h_{zz}=h_{00}+\frac{2G}{c^4}\ddot f .
\]
Take radial derivatives at fixed \(t\), then label the result by \(u\). In \(-c^2 R_{0z0z}\) the terms with three and four time derivatives cancel. The surviving longitudinal response has orders \(1/R^3\), \(1/R^4\), and \(1/R^5\). It reduces to the second spatial derivative of the Newtonian potential with the static sign above. [Nichols et al., dynamical mass quadrupole](https://arxiv.org/abs/1108.5486) [Blanchet et al., linearized exterior multipoles](https://arxiv.org/abs/2011.10000)

Put probes on the same axis at \(R,2R,3R\). Rescale each reading as \(Y_i=R_i^5\mathcal T_i/(18G)\) and compare them at the same retarded time \(u\), delaying the comparisons by the calibrated propagation times. The rescaled field is quadratic in \(R_i\), so
\[
\boxed{\quad Q(u)=3Y_1(u)-3Y_2(u)+Y_3(u).\quad}
\tag{2}
\]
For other distinct radii the weights are \(R_jR_k/[(R_i-R_j)(R_i-R_k)]\). This removes both derivative terms using only the observed curvature. A fast excursion in one raw tidal readout can arise from \(Q\)'s derivatives when the moment itself stays between its endpoints. The combined measurement tests for an actual overshoot in the outgoing quadrupole. One more radius provides a consistency check on the pure quadrupole model. Higher moments, unequal response kernels and additional moving masses must be calibrated for this reconstruction. With independent equal errors on the *rescaled* readings the \(R,2R,3R\) combination multiplies their standard deviation by \(\sqrt{19}\).

## 2. An explicit locally conserved source

For a constructive weak-field example, let \(\chi(r)\) be a smooth nonnegative radial function of integral one supported within radius \(a\), and \(\mathsf S=\operatorname{diag}(-1/2,-1/2,1)\). Prescribe the time waveform \(w(t)\) and set \(W_{ij}=w(t)\chi(r)\mathsf S_{ij}\). In mass-density, mass-current and stress units define
\[
\delta\rho=\partial_i\partial_j W_{ij},\qquad
j_i=-\partial_t\partial_j W_{ij},\qquad
\Pi_{ij}=\partial_t^2 W_{ij}.
\]
Then \(\partial_t\delta\rho+\partial_i j_i=0\) and \(\partial_t j_i+\partial_j\Pi_{ij}=0\) identically. Add a static, compact positive background \(\rho_0\), bounded away from zero on the support of \(\chi\). The total stress-energy has \(T^{00}=c^2(\rho_0+\delta\rho)\), \(T^{0i}=cj_i\) and \(T^{ij}=\Pi_{ij}\). For sufficiently small waveform amplitude and bounded derivatives the pointwise sufficient condition
\[
c^2(\rho_0+\delta\rho)\ \ge\ 2c|\mathbf j|+\|\Pi\|_{\rm op}
\]
holds. This makes the energy flow future causal for every timelike observer: its time component divided by the observer's \(u^0\) is at least \(c^2(\rho_0+\delta\rho)-c|\mathbf j|\), and its spatial magnitude divided by \(u^0\) is at most \(c|\mathbf j|+\|\Pi\|_{\rm op}\). The background is static at zeroth order and self-gravity corrections to its motion are neglected at this order. Integration by parts gives zero change in total mass and center of mass and a physical \(zz\) quadrupole change of \(2w(t)\).

This particular source gives a pure changing quadrupole exterior at first order. Integrating the radial retarded Green function over angles gives an exact finite-size average
\[
Q(u)=2\int_{-a}^a \omega(s) w(u+s/c)\,ds,\qquad
\omega(s)=2\pi\int_{|s|}^a r\,\chi(r)\,dr,\qquad
\int_{-a}^a\omega(s)\,ds=1.
\tag{3}
\]
The spatial derivatives in the retarded solution can be taken outside the scalar convolution of \(w\chi\), which equals \(Q(u)/(2R)\) for \(R>a\). This produces the harmonic-gauge quadrupole above without a point-source approximation. The smoothing has width \(2a/c\) in center-retarded time. A near-side contribution can arrive before a signal traveling the full center-to-probe distance, as expected for an extended source. If one central event commands the redistribution, the script prescribing \(w\) must begin after a delay sufficient to reach the whole support. The stress tensor specifies admissible currents and stresses for a waveform. It contains no actuator dynamics or autonomous outcome selector.

## 3. Limits on a first-event quadrupole

Suppose the [first-event mechanism](force-calibration-first-event.md) of common rate \(\Gamma\) is responsible for the entire path-dependent quadrupole. Write its single-run underlying moment as \(Q_0+\eta Q_* k(v)\) at time \(v\) after the event and any fixed relay delay, with no change beforehand. Here \(\eta=\pm1\), \(Q_*\) is the settled half-contrast and \(k\) tends to one. The two endpoint moments are \(Q_0\pm Q_*\). For a calibrated mean build-up \(m\) of that moment, the earlier convolution inversion now requires
\[
k=m+\dot m/\Gamma.
\tag{4}
\]
The same identity applies to the outgoing moment in (2), since the moving average in (3) and the exterior differential operators commute with the convolution. In the compact example one can calibrate the smoothed version of any proposed physical build-up by applying (3) to that build-up.

For nonnegative mass density confined to \(r\le a\) at fixed total mass \(M\),
\[
-\frac{Ma^2}{3}\le \int (z^2-r^2/3)\rho(\mathbf x,t)\,d^3x
\le\frac{2Ma^2}{3}.
\tag{5}
\]
Both signed event waveforms must fit inside that range. Consequently \(|Q_* k|\le Ma^2/2\), with a tighter limit if \(Q_0\) is away from the midpoint. The same range bounds a positive weighted average of the moment as in (3). Conservation and compact support also give
\[
|\dot Q_{\rm mass}|=\left|\int \nabla(z^2-r^2/3)\cdot\mathbf j\,d^3x\right|
\le\frac{4a}{3}\int|\mathbf j|\,d^3x.
\tag{6}
\]
For a source with \(|\mathbf j|\le v_{\max}\rho\), this is at most \(4Ma v_{\max}/3\). A flux limit at \(v_{\max}=c\) follows from a causal energy current. Thus \(Q_*|\dot m+\ddot m/\Gamma|\) must respect the current limit if \(m\) describes the physical moment. The simple exponential mean from the earlier note has an abrupt initial slope and would require a discontinuous mass quadrupole at the event. Compact conserved matter with bounded flux cannot make that exact onset. A force spike in one uncorrected detector can still come from the derivative terms in (1).

For a smoother activation, let \(m(u)=1-e^{-z}\sum_{j=0}^3 z^j/j!\) with \(z=\beta u\ge0\), and take \(m=0\) before activation. Put \(r=\beta/\Gamma\). The required event moment is continuous and starts with zero slope and acceleration. When \(r>1\) it peaks at \(z=3r/(r-1)\). At \(r=10\) the peak is \(k=2.62911236\). If the two settled source configurations differ by \(Ma^2/2\), then \(Q_*=Ma^2/4\) and at least one required event exceeds the support bound (5). A source with a smaller contrast and adequate current can implement the same shape, as the compact stress construction shows. The example holds for a prescribed physical moment and for an outgoing target with the same normalized required overshoot. In the compact slow-change regime \(\beta a/c\ll1\), the finite-size correction in (3) can also be measured directly.

## 4. What the measurements would determine

A conventional driven quadrupole gives a way to calibrate the sensor geometry and waveforms. Experiments already measure the dynamic gravitational near field of ordinary moving masses. Those measurements use driven macroscopic sources. They do not test the spontaneous outcome trigger assumed here. [Brack et al.](https://www.nature.com/articles/s42005-023-01389-5)

In the proposed selection test, condition tidal traces on a separately identified event time and compare the reconstructed moment with the mean-response prediction and the independently known mass motion. Compare the event timing to the [source reference and force controls](force-increment-selection.md) on matched runs. An ordinary detector that commands mass motion after registering its output can reproduce the conserved pulse. Observing that pulse would establish a gravitational record in the tested setup. It would leave open whether the source event was intrinsic or caused by the ordinary detector.

The [reproduction](quadrupole_outcome_pulse_check.py) verifies six symbolic identities and 250 numerical finite-size, three-radius and clock-response cases. No new gravitational data were taken.
