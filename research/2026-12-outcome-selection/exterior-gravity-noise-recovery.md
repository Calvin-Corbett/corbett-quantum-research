# How much gravitational phase can an outside reference recover?

A lost source fringe can come from a random relative phase even when neither path became definite. The [array calculation](gravity-probe-array-limit.md) bounded how much a probe can learn from the force produced by the source. Here the reference tries to learn the fluctuating *phase* of the source from the same proposed noise field. For two spherical source configurations there is an exact boundary between the phase available outside the source and the part that even perfect exterior monitoring misses.

## The optimal exterior correction

Consider the random-phase representation with a classical Gaussian potential \(\Phi\), white in time, with covariance
\[
\mathbb E[\Phi(\mathbf x,t)\Phi(\mathbf y,t')]
=\frac{G\hbar}{|\mathbf x-\mathbf y|}\,\delta(t-t').
\]
This is the spatial kernel used in [Diósi's model](https://doi.org/10.1016/0375-9601(87)90681-5). The same averaged double commutator also admits state-selecting descriptions. For this calculation the hypothesis is that the field acts as a random phase and that exterior references can read specified averages of that same field. Those hypotheses require independent evidence beyond the averaged decay curve.

Write \(b^\pm_R\) for unit-mass uniform balls of radius \(R\) centered at the two possible mass locations, distance \(D>2R\) apart. The source's mass difference is \(\Delta\mu=M(b^+_R-b^-_R)\). A field average uses the same charge-density pairing as the Newtonian kernel
\[
K(f,g)=\int\!\int \frac{f(x)g(y)}{|x-y|}\,dx\,dy .
\]
For a stationary hold of duration \(T\), the relative phase is Gaussian with variance \((GT/\hbar)K(\Delta\mu,\Delta\mu)\). The raw visibility is \(e^{-\Gamma_{\rm raw}T}\), with
\[
\Gamma_{\rm raw}=\frac{GM^2}{\hbar}\left(\frac{6}{5R}-\frac1D\right).
\]

Allow the reference to observe the whole exterior, excluding disjoint radius-\(B\) balls around the two locations, with \(R\le B<D/2\). Let \(s^\pm_B\) be unit-mass uniform shells at those boundaries. For any exterior test density \(f\), the shell theorem gives \(K(b_R^\pm-s_B^\pm,f)=0\). Gaussianity then means that the difference between the volume and shell records is independent of *every* exterior record, including the other sphere's corresponding residual. The shell averages are the mean-square limits of exterior averages approaching the boundaries. Thus the difference of the two shell averages, multiplied by \(M\) and integrated over the hold, is the exact conditional mean of the phase. This is a spherical instance of the [spatial Markov property of a Gaussian free field](https://arxiv.org/abs/math/0312099).

The optimal phase correction on each trial removes that conditional mean. Because the residual is independent and Gaussian, the maximum recovered visibility is \(e^{-\Gamma_{\rm rem}T}\) where
\[
\Gamma_{\rm rem}=\frac{GM^2}{\hbar}\left(\frac{6}{5R}-\frac1B\right),
\qquad
\Gamma_{\rm raw}-\Gamma_{\rm rem}=\frac{GM^2}{\hbar}\left(\frac1B-\frac1D\right).
\]
The inner-ball self-integral is \(6/(5R)\). The shell self-integral and shell–ball cross-integral are both \(1/B\). This accounts for the entire leftover rate. More generally, given any classical record \(Y\) the best average fringe after record-dependent phase rotation is \(\mathbb E|\mathbb E[e^{i\phi}\mid Y]|\). Here the conditional characteristic function has the same magnitude in every record. The result already gives the probes all accessible noise history, with zero measurement error and no cost for feedback latency or backaction.

The formulas use the macroscopic continuum approximation with effectively unsmeared \(1/r\) covariance and exterior-supported averages. They also apply to compactly supported spherical mass profiles when their actual self-integrals are used and the full profile lies inside the reference boundary. With Gaussian smearing, exact exterior support is lost. In particular, noiseless observations of an entire analytically smoothed field are a different oracle and cannot be bounded by this proof. For a finite number of noisy sensors, penetration of their smearing tails can be included explicitly. The residual has covariance with a sensor only through the part of its density inside the excluded balls, since the ball-minus-shell potential vanishes outside. Conditional on the perfect exterior record, if the independent readout noise has covariance at least \(nI\), then extra recovery of phase variance from these finite sensors is bounded by \(\|c\|^2/n\), where \(c\) is their residual cross-covariance vector obtained from those interior tails.

## The proposed nanoparticle geometry

Use \(M=10^{-14}\,\mathrm{kg}\), the spherical diamond radius \(R=0.879\,\mu\mathrm m\), and \(D=4\,\mu\mathrm m\) from the [mirror force calculation](gravity-mirror-probe-parity.md). The total source phase decay rate is \(70.58\,\mathrm{s^{-1}}\). An ideal shell at the material boundary leaves \(14.40\,\mathrm{s^{-1}}\). Even that correction would recover visibility at most \(3.13\times10^{-8}\) after a \(1.2\,\mathrm s\) hold. A shell set back to \(B=1.10\,\mu\mathrm m\) leaves \(28.86\,\mathrm{s^{-1}}\). On the [shorter 22.6 ms hold](gravity-probe-array-limit.md), the raw visibility is about \(0.203\). The ideal boundary and \(1.10\,\mu\mathrm m\) shell yield about \(0.722\) and \(0.521\), respectively.

A finite illustration puts six spherical sensors around each location at the Cartesian directions, \(1.35\,\mu\mathrm m\) from the center. Set each sensor's radius to \(1.35\,\mu\mathrm m-R-40\,\mathrm{nm}\), so sensors miss the source by at least \(40\,\mathrm{nm}\). Mutual sensor and source support separations can be checked directly. With ideal readout, the sensor covariance matrix has entries \(K_{ij}=1/d_{ij}\) for distinct sensors and diagonal \(6/(5r_{\rm sensor})\). The source cross-covariance vector \(c\) is the difference of the inverse sensor-center distances to the two branch centers. In normalized potential units the optimal weights are \(K^{-1}c\), which sum to zero by reflection, so the correction uses only potential differences. This array leaves \(46.16\,\mathrm{s^{-1}}\) and recovers about \(0.353\) visibility on the short hold. Adding independent sensor imprecision at 25% of each uncorrected sensor variance leaves about \(50.0\,\mathrm{s^{-1}}\) and \(0.323\) visibility. These are model benchmarks for passive volume-average potential readouts. A physical implementation would require a phase sensor and a calibration of its gravitational backaction on the source.

If the proposed potential also changes clock rates through the usual weak-field relation \(d\tau/dt-1=\Phi/c_{\rm light}^2\), the ideal material-boundary correction on the short hold has an rms proper-time difference of \(1.87\times10^{-37}\,\mathrm s\). This follows by converting the source's recoverable rms phase \(\sqrt{2(\Gamma_{\rm raw}-\Gamma_{\rm rem})T}\) using \(\hbar/(Mc_{\rm light}^2)\). A 400 THz optical reference with those exact spatial profiles would acquire only \(4.70\times10^{-22}\) rad of rms differential optical phase on one run. This calculation assumes a metric coupling to clocks, which the source-only master equation does not specify. The experimentally measured [millimetre-scale terrestrial redshift](https://doi.org/10.1038/s41586-021-04349-7) is a different, stable signal.

A smooth external Newtonian disturbance generated entirely outside the two balls is harmonic inside. The mean-value theorem predicts *complete* cancellation of its contribution through the same ideal shells. A co-run calibration can quantify the finite-array loss with a deliberately imposed smooth disturbance. If a fraction \(q\) of trials also undergo completed sharp path selection independently of the residual phase, with no coherence rebuilt and every trial included, the corrected visibility in the model is at most \((1-q)e^{-\Gamma_{\rm rem}T}\). When the event timing depends on the unobserved field, that factorization requires a new analysis. The general bound \(1-q\) still holds for an all-trial balanced interference measurement with no coherence rebuilt. A failed recovery alone cannot establish selection, because noise inside the excluded region already leaves an unavoidable phase in the stated random model.

## An outcome geometry invisible to every exterior reference

Consider two concentric homogeneous spheres with the same total mass but different radii \(a<b\). Their exterior Newtonian potentials agree exactly, while their interior potentials differ. The gravitational phase difference from the \(1/r\)-covariance field is therefore independent of all exterior measurements even just outside \(b\). For the normalized mass distributions, the cross-integral is \(3/(2b)-3a^2/(10b^3)\), from averaging the larger ball's potential over the smaller. The rate left after exterior correction is the entire rate
\[
\Gamma_{\rm radial}
=\frac{3GM^2}{10\hbar b}\frac{(1-\xi)^2(\xi+2)}{\xi},
\qquad \xi=a/b .
\]
For a \(1\,\mathrm{nm}\) radius difference and the same \(M,b\) as above it is \(8.39\times10^{-5}\,\mathrm{s^{-1}}\) in the continuum estimate. This is a geometry calculation with prescribed radial densities. Preparing such a superposition, its strain and its supporting fields are separate physical problems. It supplies an exact limitation for a mechanism that requires an external Newtonian field to carry a readable record of every outcome. Ordinary external harmonic disturbances give the same potential average in either concentric distribution. A radial experiment therefore targets the internal noise component or an actual selection process, and their distinction would still need an independent internal noise control.

**Verification.** Run `python exterior_gravity_noise_check.py` with NumPy and SciPy. It checks the radial energy integrals, exact shell projection, finite-sensor rates and visibility numbers.
