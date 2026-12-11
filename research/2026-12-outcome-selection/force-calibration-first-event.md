# Can one first event supply the same force law for every preparation?

**Result.** A classical force that locally reads a two-path source cannot give accurate, noiseless readings on definite paths and preserve interference on superpositions. A sharp lower bound relates the force noise on definite preparations to the source coherence. If the force comes entirely from a first outcome event, there is also a unique causal response that reproduces the calibrated average force. With a rapid target response, each event must produce an overshoot before the force settles.

## 1. The force and the probability inferred from it

Use one stationary two-path apparatus with source projections \(P_\pm\). Fix the probe geometry, its retarded sampling windows and all other inputs. Let \(\mu_\pm\) be the laws of the local classical output \(R\) in definite-path preparations. The output can include a whole time record. The same apparatus must produce \(\mu_p=p\mu_++(1-p)\mu_-\) for a source mixture \(pP_++(1-p)P_-\). Diagonal, path-preserving readout gives the same law when those are the weights of a coherent source. The apparatus receives no separate description of how the source was prepared.

The posterior \(X_p(R)=\mathbb E_p[\eta\mid R]\) is a valid estimator for any specific prior \(p\), where \(\eta=\pm1\) denotes the stationary path. Trying to make the physical force equal to that estimator for *every* input fails if the two definite-path records overlap. For a pure-path preparation the proposed posterior force is always \(+1\) or always \(-1\). An affine force law would then have only those two possible output values for a mixture. For any interior prior, an overlapping part of the record distributions gives an intermediate posterior with positive probability. For example, with symmetric sign records that identify the path correctly with probability \(0.8\), the balanced posterior takes values \(\pm0.6\), while mixing the two definite-path force laws gives \(\pm1\). The means agree and the second moments differ.

This sharpens the scope of the balanced-preparation [force clock](gravitational-force-clock.md) and [paired-pulse test](force-increment-selection.md). A controller with a fixed reference prior can implement a posterior-derived output. A conditional metric with access to additional past preparation records presents a different input to the instrument and must be analyzed with those inputs included. The affine test here concerns a fixed single-source apparatus with the preparation choice hidden from the force channel. Published hybrid models use measurement currents or events as sources, which can include direct force noise. [Tilloy and Diósi](https://arxiv.org/abs/1509.08705) [Piccione and Bassi](https://arxiv.org/abs/2502.04996) [Fedida and Kent](https://arxiv.org/abs/2611.24227)

## 2. The minimum force noise

Normalize the force in the chosen window so the two path-calibrated means are \(+1\) and \(-1\). Write the common physical readout as \(F(R)\) and the mean within-path variance as
\[
\sigma_F^2=\tfrac12\big[\mathbb E_+(F-1)^2+\mathbb E_-(F+1)^2\big].
\]
Any additional classical readout noise can be included in \(R\). Introduce \(Q=(\mu_++\mu_-)/2\) and the balanced posterior \(X=(d\mu_+-d\mu_-)/(d\mu_++d\mu_-)\). The calibrations imply
\[
\mathbb E_Q F=0,\qquad \mathbb E_Q(FX)=1,\qquad
\mathbb E_Q F^2=1+\sigma_F^2 .
\]
Suppose the record is committed to a classical output and the protected source reference is recovered without coherently reversing that write. Conditioned phases may be corrected. The maximal recoverable coherence \(V\) is bounded by the overlap of the two record laws. This follows by bounding the overlap of the conditional branch vectors for each record:
\[
V\le \int\sqrt{d\mu_+\,d\mu_-}
=\mathbb E_Q\sqrt{1-X^2}
\le \sqrt{1-\mathbb E_Q X^2}.
\]
This is the usual path-information and visibility constraint expressed through the record. [Englert](https://doi.org/10.1103/PhysRevLett.77.2154)

Cauchy–Schwarz applied to \(\mathbb E_Q(FX)=1\) now gives
\[
\boxed{\quad \sigma_F^2\ \ge\ \frac{V^2}{1-V^2}.\quad}
\]
In physical units multiply the right side by the squared half-difference of the calibrated forces. If \(|F|\le A\) in every run, then \(A\ge 1/\sqrt{1-V^2}\). In particular a force confined between the two calibrated means requires \(V=0\). At \(V=1\) no classical record of finite variance can have distinct path means.

The bound is attainable at a fixed window. Set \(b=\sqrt{1-V^2}\). Use a sign readout \(s=\pm1\) with \(\Pr(s\mid\eta)=(1+s\eta b)/2\) and report \(F=s/b\). The diagonal instrument with \(K_s=\sum_{\eta=\pm1}\sqrt{(1+s\eta b)/2}\,P_\eta\) retains coherence \(V\). This exposes the cost physically. Highly overlapping records can give the correct means only by reporting values far outside the two mean force levels.

## 3. What the first event would have to do

Arm a channel that has zero path-dependent force before its first event. Assume the event arrives at a constant rate \(\Gamma\) on either path and projects the source onto its recorded path \(\eta\). Once the influence reaches the probe, that event causes a fixed causal force response \(k(t-\tau)\eta\) at age \(t-\tau\). The positive-path calibration is measured against a target mean \(m(t)\) starting at the retarded time of arming. A preexisting ordinary force common to both paths cancels in the comparison. An additional path-dependent force before the event changes these premises.

Averaging on the plus preparation gives
\[
m(t)=\int_0^t \Gamma e^{-\Gamma s} k(t-s)\,ds,\qquad
\boxed{\quad k(t)=m(t)+\Gamma^{-1}m'(t).\quad}
\]
The second equation follows by differentiating the exponential convolution and also holds for causal distributions. Thus the event cannot simply turn the force onto the endpoint plateau if the observed average is required to settle there faster than the event clock. If \(0\le k(t)\le 1\) on a definite plus path, then \(m(t)\le1-e^{-\Gamma t}\), so the target cannot reach the plateau at a finite time. An ideal target step requires \(k(t)=\mathbf1_{t\ge0}+\delta(t)/\Gamma\). For a finite-bandwidth target \(m(t)=1-e^{-\beta t}\) for \(t\ge0\), the force after one event must be
\[
k(t)=1+(\beta/\Gamma-1)e^{-\beta t}.
\]
A target that rises ten times faster than the event clock requires an initial force ten times the eventual contrast. The same pulse with opposite sign occurs on the other path. A candidate in which every Poisson flash repeatedly sends a force kick is already in the literature. The inversion here concerns a *single* first event followed by a static source plateau, and gives the pulse required in that model. The pulse's existence and its stress-energy source remain to be demonstrated. [Prior Poisson flash model](gravity-flash-first-choice-test.md) [Conserved-source constraint](gravity-flash-conserved-source.md)

## 4. How to test the proposed process

Take the ideal step target and average the force up to a hold time \(h\). If the event occurs at \(\tau\le h\), the normalized readout has magnitude \((h-\tau+1/\Gamma)/h\). Otherwise the reading is zero. Write \(x=\Gamma h\). Integration on either definite-path calibration gives
\[
\mathbb E_\eta F_h=\eta,\qquad
\sigma_{F_h}^2 =\frac{1-e^{-x}}{x^2},\qquad V=e^{-x}.
\]
The per-event amplitude can vary with the time stamp. A general consequence of reading zero on every no-event run is \(\sigma_{F_h}^2\ge e^{-x}/(1-e^{-x})\) by Cauchy–Schwarz on the event runs. For comparison, a continuous Gaussian force record \(dJ=\eta\,dt+dW/\sqrt{2\Gamma}\) in the path calibrations has the same mean and record overlap \(V=e^{-x}\), with variance \(1/(2x)\) for \(J_h/h\). The ideal first-event candidate has about twice that variance at short holds. At \(x=0.025\), \(V=0.97530991\), the minimum universal noise is \(19.50416649\), the Gaussian example gives \(20\), and the first-event response gives \(39.50414075\), all in squared normalized force units. The event's rare high-amplitude readings would be a second observable in addition to the variance.

An experiment needs definite-path force distributions with the preparation description kept away from the force sensor, a matched protected-reference echo with the physical output still written, and sufficient bandwidth to sample an event pulse. A test of the noise bound needs a calibrated linear force readout or a reconstruction that accounts for Ramsey phase wrapping. In particular, a bounded sine readout cannot be identified with the underlying force. Checking the response kernel also needs a separately calibrated event rate and mean response as functions of time. These are theoretical predictions. None of the numerical controls records a gravitational event.

The [reproduction](force_calibration_check.py) checks 168 record and visibility cases, 25 posterior versus affine preparation cases, and 56 causal response cases.
