# Can a gravity pulse choose an outcome within the detector's readout window?

14 December 2026 · [Horizon cut](horizon-outcome-record.md) · [Local field count](local-field-dark-port.md) · [Protected-reference eraser](gravity-record-erasure-test.md)

A difference in outgoing radiation can tell a detector which of two paths a mass took. For a receiver confined to a finite interval of the vacuum radiative field, the time profile sets how well it can tell. Two pulses with identical power at every instant and identical local relative entropy have different limits on reliable readout. Neither can supply a strictly error-free first mark in the window. This rules out a first-outcome mechanism that requires such a mark from this field alone.

## The event mechanism under test

Hold a source in two stationary path sectors with projectors \(P_0,P_1\). The two prescribed histories generate coherent shifts of the same vacuum covariance in one real outgoing chiral current, normalized in flux units. This models one transverse profile of free linearized radiative gravity, or a chiral electromagnetic analog. Write \(f(t)\) for the difference of their news in this profile. Its difference energy in the accessible interval \(0<t<T\) is \(E=\int_0^T f(t)^2dt\). The receiver may perform any operation on this interval algebra with independently prepared ancillary systems. Its catchment does not include the source, a complete positive-frequency mode, or an asymptotic charge. Gravitational radiation and a near-field force provide different observables. [Danielson and Satishchandran, radiative horizon algebras](https://arxiv.org/html/2512.20754v2).

The proposed mechanism is actualization at the first exact field mark. A mark labeled \(j\) must have positive probability on branch \(j\) and zero probability on the other branch. A fair exact instrument with common hazard \(\lambda(t)\) would choose label \(j\) by \(T\) with probability \([1-\exp(-\int_0^T\lambda(t)dt)]\operatorname{tr}(P_j\rho)\). This follows if its objective jump operators are \(\sqrt{\lambda(t)}P_j\) and survival acts equally on both labels. That jump postulate supplies an actual event and its probability rule. The proposed field mechanism has to supply the exclusive mark needed to implement it.

In a finite interval, the vacuum is separating for the current algebra. The coherent shifts of the two hypotheses act on the same algebra by Weyl phases. Thus each assigns positive probability to every nonzero positive effect. This also applies to the effect for a whole adaptive record completed by the deadline. With finite-interval square-integrable news, a smooth future completion or its finite-energy limit gives the same restricted covariance and means without requiring an infrared-normalizable complete memory waveform. [Local dark-port proof](local-field-dark-port.md) · [Finite-deadline completion](finite-time-soft-radiation-record.md).

An exclusive first mark has zero yield in every finite window. This rules out a nonzero \(\lambda\) supplied by this particular readout, including for a random stopping time, since a finite report must be complete by some integer deadline. A hidden clock can still be postulated independently. Its objective projection and its physical coupling to a record would need separate evidence.

## The exact finite-window discrimination parameter

Introduce the vacuum modular coordinate \(u=\log[t/(T-t)]\) and the current waveform \(h(u)=f(t)\,dt/du\). For a chiral vacuum interval the current has thermal covariance in the \(u\) coordinate with dimensionless inverse temperature \(2\pi\). This follows from mapping the interval to a half-line by the Möbius coordinate \(t/(T-t)\) and then taking its logarithm. The shifted mean transforms as a current. [Garbarz and Palau, vacuum interval modular flow](https://arxiv.org/abs/2209.00035).

The squared fidelity is \(F=e^{-I}\). For displacement of an oscillator at modular frequency \(k\), its squared-fidelity exponent is the squared coherent amplitude divided by \(2n(k)+1\), where \(n(k)=1/(e^{2\pi k}-1)\). In flux normalization the squared amplitude measure is \(|\widehat h(k)|^2dk/(\pi\hbar k)\), with \(\widehat h(k)=\int e^{iku}h(u)du\). Thus
\[
I=\frac{1}{\pi\hbar}\int_0^\infty
\frac{\tanh(\pi k)}{k}|\widehat h(k)|^2dk.
\tag{1}
\]
One may take the limit of smeared modes. The same argument as for the [horizon cut](horizon-outcome-record.md) gives matching bounds: optimizing the coherent purification of each thermal displacement gives \(e^{-I}\), and measuring the real quadrature with weights proportional to the inverse covariance acting on the mean difference yields that same classical fidelity. The continuum limit is finite for the pulses below because \(\tanh(\pi k)/k\le\pi\) and \(h\in L^2\). [Banchi, Braunstein and Pirandola, Gaussian fidelity](https://arxiv.org/abs/1507.01941).

Set \(t/T=(1-\cos\theta)/2\) with \(0<\theta<\pi\), and let \(a(\theta)=\sqrt{t(T-t)}\,f(t)\). The cosine transform of the multiplier in (1) is \(\log\coth(|u-v|/4)\). Since \(e^{u/2}=\tan(\theta/2)\), the kernel equals
\[
\log\frac{\sin[(\theta+\varphi)/2]}{|\sin[(\theta-\varphi)/2]|}
=2\sum_{n=1}^{\infty}\frac{\sin(n\theta)\sin(n\varphi)}{n}.
\]
The log singularity is integrable. The expansion can also be taken with an Abel factor. With \(b_n=\sqrt{2/\pi}\int_0^\pi a(\theta)\sin(n\theta)d\theta\), this gives
\[
\boxed{\quad
I=\frac{1}{\hbar}\sum_{n=1}^{\infty}\frac{|b_n|^2}{n},
\qquad \sum_n|b_n|^2=\int_0^T\sqrt{t(T-t)}\,f(t)^2dt.
\quad}\tag{2}
\]
This exact series distinguishes the effect of the waveform from the positive local power. In particular \(I\le TE/(2\hbar)\).

For zero accumulated difference news in the window, \(\int_0^T f(t)dt=\int_0^\pi a(\theta)d\theta=0\), the stronger bound is
\[
\boxed{\quad I\le\frac{1}{2\hbar}\int_0^T\sqrt{t(T-t)}\,f(t)^2dt
\le \frac{TE}{4\hbar}. \quad}\tag{3}
\]
The even sine coefficients have \(1/n\le1/2\). The zero-integral constraint on the odd coefficients is \(b_1=-\sum_{n\ge3,\ n\ {\rm odd}} b_n/n\). By Cauchy–Schwarz, \(|b_1|^2\le(\pi^2/8-1)\sum_{n\ge3,\ n\ {\rm odd}}|b_n|^2\). Since \(\pi^2/8-1<1/3\) and \(1/n\le1/3\) on the odd tail, its combined Rayleigh quotient with \(b_1\) is below \(1/2\). A pure \(n=2\) mode attains the weighted-energy bound in (3). A pure \(n=1\) mode attains the general weighted-energy bound \(I\le\sum_n|b_n|^2/\hbar\) from (2).

## The matched-power test

Compare \(f_{\rm reset}(t)=A(1-2t/T)\) with \(f_{\rm held}(t)=A|1-2t/T|\). They have the same \(E=A^2T/3\) and the same power at every instant. The first finishes with no integrated news difference, while the second leaves \(AT/2\). These are prescribed profiles in the observed interval. Smooth edge ramps and a smooth common zero near the midpoint can approximate the profiles with exact matched power. A reset after the observed interval is also permitted. The existing vacuum relative-entropy formula gives \(D=(2\pi/\hbar)\int_0^T[t(T-t)/T] f(t)^2dt=\pi ET/(5\hbar)\) in both cases. [Garbarz and Palau, interval relative entropy](https://doi.org/10.1103/PhysRevD.107.125016).

For the reset pulse, \(a(\theta)=(AT/4)\sin(2\theta)\), saturating the weighted bound in (3). For the held pulse, only the odd coefficients contribute, and \(b_n=\sqrt{2/\pi}\,AT\sin(n\pi/2)/(4-n^2)\). The series \(\sum_{n\ {\rm odd}}[n(4-n^2)^2]^{-1}=1/8\) follows by shifting the odd indices by two in the partial fractions. This gives
\[
I_{\rm reset}=\frac{3\pi}{64}\frac{ET}{\hbar},
\qquad I_{\rm held}=\frac{3}{4\pi}\frac{ET}{\hbar}.
\tag{4}
\]
For an equal-prior receiver that reports on every trial, the optimized quadrature gives error \(\Phi(-\sqrt I)\). Any receiver has error at least \((1-\sqrt{1-e^{-I}})/2\). For a symmetric three-result receiver that reports a label on fraction \(Y\) with conditional error \(\varepsilon\), the measured root fidelity is \(1-Y+2Y\sqrt{\varepsilon(1-\varepsilon)}\). Fidelity monotonicity implies \(Y\le (1-e^{-I/2})/[1-2\sqrt{\varepsilon(1-\varepsilon)}]\) for \(\varepsilon<1/2\). [Fuchs and van de Graaf, fidelity and discrimination](https://arxiv.org/abs/quant-ph/9712042).

At \(ET/\hbar=4\), the model predicts the following. The ceilings on report yield are bounds and may be above the attainable yield.

| Pulse | Optimized quadrature error | Lower bound on any always-report error | Upper bound on report yield at 1% conditional error |
|---|---:|---:|---:|
| Leaves accumulated news | 16.42% | 10.78% | 47.40% |
| Resets accumulated news | 22.14% | 16.64% | 31.85% |

The [earlier illustrative closed quadrupole pulse](finite-time-soft-radiation-record.md) gives \(E=2.12\times10^{-49}\,{\rm J}\) over \(T=1\,\mu{\rm s}\). Even granting collection of all orthogonal radiative profiles, (3) gives \(I\le 5.03\times10^{-22}\), since the exponents and difference energies add for independent profiles returning to zero integrated news. The largest possible advantage over a random guess is then at most \(1.13\times10^{-11}\). This uses a prescribed weak-field source benchmark.

In an electromagnetic test, send calibrated pulses down a cold transmission line. Fit the quadrature weights on independent branch-prepared trials using the measured vacuum covariance. Interleave waveforms, keep the readout window fixed, and keep inconclusive trials when estimating the yields. A finite detector band, amplifier noise and any carrier-mode approximation need independent calibration to compare with (1). Existing itinerant microwave quadrature experiments establish an apparatus precedent. They do not measure these two pulses or an objective outcome. A direct gravitational test requires a conserving source history with the prescribed observed waveform and a coherent receiver for its radiative mode. [Eichler et al., propagating field quadrature readout](https://arxiv.org/abs/1101.2136).

For the outcome test, interleave an untouched reference entangled with the source and attempt the [protected-reference eraser](gravity-record-erasure-test.md). A true sharp event before time \(T\) loses the reference coherence on that history even when the accessible waveform is erased. In the ideal matched-control limit, a fraction \(q\) of such events changes the optimized Bell fidelity from \(1\) to \(1-q/2\), with the path populations preserved. A coherent coupling gives full recovery if all its conditional field changes can be reversed. For an incomplete reversal, measure ordinary leakage independently. An exponential event time tied only to instantaneous power has the same \(q\) in the two preparations. Its echo prediction comes from the extra projection postulate. The finite-window field statistics supply no exact event to realize that projection. The data needed to decide between an extra projection and ordinary leakage have not been taken here.

Run the [numerical checker](finite_interval_gravity_readout_check.py) with NumPy and SciPy. The independent modular-frequency and sine-series calculations reproduced both matched profiles to within \(10^{-8}\) absolute error and agreed within \(3\times10^{-17}\) on 48 zero-integral polynomial pulses using seed 20261215. The outcome tests are prospective.
