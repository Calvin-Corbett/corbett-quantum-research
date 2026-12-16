# Can a delayed force distinguish a sudden choice from gradual measurement?

15 December 2026 · [Force clock](gravitational-force-clock.md) · [Force moment limits](force-moments-first-choice.md) · [Protected-reference gravity test](gravity-record-erasure-test.md)

A sharp Born projection clock and a continuous weak detector can give exactly the same two-time force correlations. A fourth moment of the difference between two adjacent force averages distinguishes them. The distinction survives a calibrated one-pole response. A protected-reference reversal tests whether either force history came from an irreversible record.

## Two clocks with the same force covariance

Hold two mass paths fixed and calibrate their endpoint forces at a nearby probe. The candidate force is the normalized difference \(X_t\) of source path probabilities conditioned on an actual local record, read at causal retarded time. When paths are preserved, a force that reads a physical record this way must be distinguished from a quantum force that correlates probes coherently. Here the link transports the record inside the light cone. The model does not try to derive a relativistic field equation or the force during a collapse transient. Local conditioned-state sourcing has been proposed in semiclassical gravity. [Fedida and Kent](https://arxiv.org/abs/2611.24227).

For the continuous detector take a balanced source, a record \(dY_t=\sqrt\gamma\,J\,dt+dB_t\) calibrated on each path \(J=\pm1\), and Gaussian observation noise of unit variance per unit time. Here \(J\) in the two likelihoods labels a definite preparation. The same record law on a superposition follows from diagonal Gaussian measurement amplitudes with weights given by the initial Born probabilities. The posterior on a balanced input is
\[
X_t=\tanh(\sqrt\gamma\,Y_t),\qquad
dX_t=\sqrt\gamma\,(1-X_t^2)dW_t
\]
with \(dW_t=dY_t-\sqrt\gamma X_t\,dt\) the innovations increment. Substitution in Itô's formula for the hyperbolic tangent cancels the drift. This is the nondemolition weak-measurement model. At any finite time the two Gaussian likelihoods overlap and \(|X_t|<1\) almost surely. The probabilities approach a definite result as the observation time tends to infinity, with the Born weights. Let \(m(t)=\mathrm E[X_t^2]\). Itô's formula gives \(m'=\gamma\,\mathrm E[(1-X_t^2)^2]\), with \(0\le m'\le\gamma(1-m)\). The martingale identity gives \(\mathrm E[X_s X_t]=m(s)\) for \(s\le t\). [Jacobs and Steck, continuous quantum measurement](https://arxiv.org/abs/quant-ph/0611067).

For the sharp candidate, set the local rate \(r(t)=m'(t)/(1-m(t))\). Use the jump operators \(L_\pm(t)=\sqrt{r(t)}P_\pm\) on the two source paths and the short-interval no-jump operator \((1-r(t)dt/2)I\) to first order. This is a regular finite-rate rule, since \(r\le\gamma\). At an actual jump the corresponding projector makes the path state exact. The proposed detector can write that sign in a durable register and send its force setting after the event. For a general initial weight \(p\), the two jump intensities before the first event are \(r(t)p\) and \(r(t)(1-p)\); the normalized no-jump state is unchanged. Survival is \(1-m(t)\). Because \(m(t)\to1\), the eventual labels have exactly the input Born weights. On the balanced input, the normalized force is \(X_t=J\,1_{T\le t}\) with \(\Pr(T\le t)=m(t)\). Its full two-time covariance is again \(m(\min(s,t))\). This clock supplies a specific choice law for the experiment. The physical jump, the sourcing by its record, and the rate matching are assumptions of the model.

## Extract a short-time force difference through a smooth receiver

Let \(F(u)\) be the normalized measured response before readout noise. Suppose an independent held-path step calibrates \(\tau_b\dot F(u)+F(u)=X_{u-\tau_g}\), where \(\tau_g\) is the causal propagation delay and \(\tau_b>0\) the response time. For each receiver-time interval \([a,b]\),
\[
\int_a^b X_{u-\tau_g}\,du=\int_a^b F(u)\,du+\tau_b[F(b)-F(a)] .
\tag{1}
\]
This identity needs neither a derivative of noisy data nor an initially empty receiver. Apply it to both adjacent intervals. In source time let the contrast be
\[
D_h(t)=h^{-1}\left(\int_t^{t+h}X_sds-\int_{t-h}^t X_sds\right)
=\int_{t-h}^{t+h} w_h(s)\,dX_s,
\qquad w_h(s)=1-\lvert s-t\rvert/h
\tag{2}
\]
on the integration interval. The stochastic-integral form follows from integration by parts with the continuous triangular weight. Require \(t\ge h\) after source preparation.

Use two force transducers on the same trajectory to estimate \(\mathrm E[D_h^2]\) and four to estimate \(\mathrm E[D_h^4]\) by products. Each transducer can use its own calibrated response in (1). The calculation assumes additive zero-mean errors, independent between transducers conditional on the whole force history, and no change to that history from the readouts. With independent errors of variance \(\sigma_e^2\) at the three response samples, the boundary part of each contrast contributes \(6\sigma_e^2(\tau_b/h)^2\) to its variance. The integral and its correlations with those samples also need calibration. Equation (1) recovers the mean statistic under the model, while small windows can be expensive in precision.

## Fourth moments separate the matched clocks

On the sharp path \(D_h(t)=J w_h(T)\) if the event is inside the two windows, and it is zero otherwise. Its second and fourth moments are \(\int w_h^2 m'\,ds\) and \(\int w_h^4 m'\,ds\). For the continuous clock Itô isometry gives exactly the same second moment. For its fourth moment, write \(M_s\) for the running integral of \(w_h dX\) from the left window edge. The diffusion amplitude of \(X\) is bounded by \(\sqrt\gamma\). Applying Itô's formula to \(M_s^4\) and then to \(M_s^2\) gives
\[
\mathrm E[D_h^4]\le 6\gamma^2\int w_h(s)^2\left[\int_{t-h}^s w_h(v)^2,dv\right]ds
=3\gamma^2\left(\int w_h^2ds\right)^2=\frac43\gamma^2h^2 .
\tag{3}
\]
For a time with \(m'(t)>0\) continuous, the sharp jump predicts \(\mathrm E[D_h^4]=2hm'(t)/5+o(h)\), whereas the continuous model is at most quadratic in \(h\). The common second moment is \(2hm'(t)/3+o(h)\). The ratio of fourth to second moment therefore tends to \(3/5\) for the calibrated sharp switch and to zero for the bounded diffusion. Detecting jumps through short-window high powers is established for stochastic processes. The comparison here applies it to these two physically specified source instruments, with a calibrated force response and a separate coherence test. [Aït-Sahalia and Jacod, jump tests](https://arxiv.org/abs/0903.0226).

For example, use units with \(\gamma=1\), center time \(t=0.50\), and half-width \(h=0.01\). Both models give \(\mathrm E[D_h^2]=0.00337373\). The sharp clock gives \(\mathrm E[D_h^4]=0.00202423\). The continuous clock cannot exceed \(0.00013333\). These are dimensionless detector parameters. A classical force spike unrelated to source selection can also change a fourth moment, so this contrast needs a separate source-phase test.

## Reverse the force interaction with the reference protected

Use separate trials with the same interaction and keep the reference entangled with the source. For the balanced input, the sharp jump makes the cross-path term zero on event runs. The no-jump runs retain it, giving optimal recovered contrast \(1-m(t)\) if the other writes can be undone. For the actual Gaussian record of the continuous detector, optimal recovered contrast is \(\mathrm E[\sqrt{1-X_t^2}]=e^{-\gamma t/2}\). The equality follows by integrating the square root of the product of the two Gaussian likelihoods for \(Y_t\) with means \(\pm\sqrt\gamma t\) and common variance \(t\). Each record is an efficient diagonal measurement in this model. Extra leakage can lower either recovered value. At \(\gamma t=0.50\) the predicted contrasts are **0.64989** for the sharp clock and **0.77880** for the Gaussian record. The coherent versions can store equivalent instrument records and apply reversible controlled writes to their force carriers. They give the same corresponding forward readout in calibration trials and ideal contrast \(1\) when all those writes are reversed. This uses the protected reference to distinguish restoration from preparing a new state. [Protected-reference calculation](gravity-record-erasure-test.md).

Use a controlled force transducer to calibrate the pulse, lag, bandwidth and cross-probe correlations before trying a gravity implementation. Interleave held-branch, no-force and sham readout trials, test the fourth moment across multiple window widths, and bound ordinary record leakage for each reversal arm. A more complicated transfer function or a sharp force transient needs separate response calibration. Force contrast without recovery data can locate a jump in the measured force model. It cannot by itself show that the jump made a quantum outcome actual. Analog quantum-trajectory reversal has been demonstrated in circuit QED. The proposed joint test and causal gravitational implementation remain unrun. [De Lange et al., reversal experiment](https://arxiv.org/abs/1311.5472).

The [checker](filtered_force_jump_test_check.py) tests recovery through the one-pole filter, conditional noise products, the matched covariance and fourth-moment bounds, and the two echo predictions.
