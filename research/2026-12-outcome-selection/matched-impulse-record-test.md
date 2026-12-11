# Can matched force pulses reveal a hidden outcome record?

**Result.** Three probe pulses can have the same calibrated mean force impulse and reveal the strength of a hidden measurement current. The signed difference between their Ramsey losses cancels even a correlated Gaussian phase background. A second gain scan distinguishes continuous Gaussian feedback from finite-rate jumps in a specified link. This tests independently measurable parts of a proposed outcome process without opening the link to observe its raw current.

## 1. Hold the total force fixed while changing how the current is used

The [retarded feedback calculation](retarded-force-record-ambiguity.md) gave two hidden record strengths with identical visible dynamics for a lossless delay. Consider an experiment where the experimenter controls the final actuator gain, with a bounded deterministic envelope \(w(t)\) over a Ramsey probe duration \(T\). The source is held in a known calibration configuration \(s=\pm1\). The hypothesized current before the actuator has the normalized law
\[
 dY_s=2\sqrt m\,s\,dt+dW ,
\tag{1}
\]
where \(m\) includes the scale of the source coordinate and \(W\) is standard white noise. A linear link \(K\) may delay and filter it. Normalize its steady response to a constant to one, or absorb its calibrated DC response into the definition of the mean pulse area below. Preload its noise so the distributions agree at the start of all settings, and pin the source early enough for the calibrated mean to be steady during the gate. Let \(\beta\) be the unknown phase actuation coefficient. Using a \(Z\) phase generator for the probe, the random relative phase in the interferometer is
\[
 \varphi_s[w]=4\beta\sqrt m\,s\, A[w]
                   +2\beta W[K^\dagger w]+B_0,\qquad
 A[w]=\int_0^T w(t)\,dt .
\tag{2}
\]
Here \(W[f]\) is the white noise integrated against filter weight \(f\), \(K^\dagger\) is the adjoint of the calibrated causal link used for computing that weight, and \(B_0\) is the other phase noise in the Ramsey acquisition. The hypotheses concern the gated part of the force. A comparison between a flat gate and a pulsed gate matches the total impulse, while their instantaneous force profiles can differ. For the commuting phase readout in (2), the branch phase shift depends only on the total area. [Soare et al. on experimental control filter functions](https://www.nature.com/articles/nphys3115). [Wiseman on continuous quantum feedback](https://doi.org/10.1103/PhysRevA.49.2133).

For a pure delay or flat white link, \(Q[w]=\|K^\dagger w\|^2=\int_0^T w(t)^2dt\). If \(0\le w\le1\) and \(A\) is fixed, \(A^2/T\le Q[w]\le A\). The constant gate minimizes the noise exposure by Cauchy–Schwarz, and using full gain for total time \(A\) attains the maximum since \(w^2\le w\). The separation is largest for \(A=T/2\). If \(B_0\) is independent of the transmitted quantum-limited record noise, it cancels in the ratio of the two Ramsey visibilities, even when \(B_0\) is non-Gaussian and its fixed characteristic function is known only through a nonzero visibility. This two-setting result is also the mean-matched counterpart of changing the bandwidth in the earlier retarded link.

## 2. Three settings cancel correlated Gaussian noise

Use gates \(w_0=\eta\) and \(w_\pm=w_0\pm v(t)\) over the same window, with \(\int_0^T v=0\) and all gates inside their permitted range. They have the same area \(A=\eta T\). For example, use \(\eta=1/2\) and complementary on–off gates on the two halves, with \(v=+1/2\) in the first half and \(-1/2\) in the second. Assume \(B_0\) and the transmitted link noise are jointly Gaussian under a pinned branch, and their joint law does not change with the programmed gate. They may be correlated. Let \(V_0,V_\pm\) be the ensemble Ramsey visibilities. From the phase-variance quadratic form,
\[
 \mathcal C=(-\log V_+)+(-\log V_-)-2(-\log V_0)
             =4\beta^2\|K^\dagger v\|^2.
\tag{3}
\]
The background phase variance cancels, as does its cross-covariance with the changed force weight. The same design can calibrate each pinned source sign in a separate interleaved sequence to test whether the covariance is branch independent. For the white link the half-window complementary gates maximize \(\|v\|^2\) at the shared mean \(1/2\), since \(|v(t)|\le1/2\) and the gate pair attains the bound throughout. A colored link uses the measured \(K^\dagger v\) instead of the white-noise normalization.

Independently fit \(\phi\), half the signed difference of probe phases for the two pinned source configurations due to the gated force. Equation (2) gives \(\phi=4\beta\sqrt m\,A\), after removing any other known branch-dependent drive. Therefore the probe tests the claimed measurement rate in the current even without an independent gain estimate:
\[
 \beta^2=\frac{\mathcal C}{4\|K^\dagger v\|^2},\qquad
 m=\frac{\phi^2\|K^\dagger v\|^2}{4A^2\mathcal C}.
\tag{4}
\]
This derivation requires nonzero \(A,\phi,\mathcal C\) and known filter normalization. A change in the gain that also changes the local detector environment or probe response invalidates the cancellation. Interleave the gates at identical preparation and readout, and use a source-independent calibration of noise introduced by the actuator itself.

For the two feedback implementations already calibrated to the same averaged channel, \(a=b=1,\ d=0.4,\ g=0.3\), take \(T=1\) in their common units and a white or pure-delay link. The flat and two complementary gates all give \(|\phi|=0.3\) radians. Their diagnostic curvatures are \(0.933013\) and \(0.0669873\) for the two implementations. Equations (1) and (4) then imply optimal direct source-current discrimination of \(62.19\%\) and \(87.68\%\) after one time unit. The equality of unmodified source–probe dynamics does not survive an intervention that changes the link gain independently.

There is a separate coherence test of the physical interpretation. If (1) is a real classical record of the source which is left intact, its two pinned likelihoods have overlap \(e^{-2mT}\). Consequently the source's visibility in a coherent calibration is at most \(e^{-2mT}\) after retaining or ignoring that classical record, even if per-record phases are corrected deterministically. Apply Cauchy–Schwarz to the conditional coherence on each retained record and integrate their probabilities. Recovered visibility larger than this bound under a matched calibration rejects the claim that the inferred current already exists as a classical branch record at that time. Access to a coherent purification and putting the record into a complementary basis changes the experiment. A compatible low visibility can also come from ordinary inaccessible noise and does not establish intrinsic selection. [Earlier record-versus-coherence force calibration](force-calibration-first-event.md).

## 3. Scan the gain to test for a finite jump rate

A continuous record and a jump record can have the same variance. With control of the same link one can compare their full phase statistics. For this test use three signed gains \(0,\delta v,-\delta v\), where \(v\) has zero total area and the sign flips are part of the probe phase actuation. All three have zero deterministic branch phase under the same constant-source calibration. With a Gaussian link the resulting log-visibility curvature is exactly quadratic in \(\delta\) under the Gaussian background condition of section 2.

As a different candidate take symmetric compound Poisson increments of rate \(\nu\) and independent jump sizes \(J\). For clarity use a white or pure-delay link and an unchanged independent background; a correlated non-Gaussian background need not cancel. The same curvature is exactly
\[
 \mathcal C_{\rm jump}(\delta)
    =2\nu\int_0^T \big[1-\operatorname E\cos(2\beta\delta v(t)J)\big]dt .
\tag{5}
\]
This follows from the Poisson characteristic functional. If \(J\) has finite fourth moment, its small-gain expansion is
\[
 4\nu\beta^2\operatorname E[J^2]\delta^2\!\int v^2
 -\frac43\nu\beta^4\operatorname E[J^4]\delta^4\!\int v^4+o(\delta^4).
\tag{6}
\]
The quartic term differs from a Gaussian waveform even after matching the curvature at zero gain. Writing \(C_2=\mathcal C''(0)\) and \(C_4=\mathcal C^{(4)}(0)\), in a *pure* compound Poisson model the combination
\(C_2^2\int v^4/[-2C_4(\int v^2)^2]\) is \(\nu(\operatorname E[J^2])^2/\operatorname E[J^4]\). It bounds the jump rate from below and equals it for fixed jump magnitude, without a separate gain estimate. Extra Gaussian link noise changes \(C_2\) and invalidates that pure-model rate inference. The quartic test detects jumps in the force record under the stipulated calibrations. Showing that those jumps select the source requires outcome-dependent marks and an independent source-coherence test. [Related two-pulse force-increment test](force-increment-selection.md).

Run [the numerical check](matched_impulse_record_check.py) with Python, NumPy, and SciPy. It verifies 396 cases for matched impulses, correlated noise, retained-record visibility, and jump statistics.
