# Can gravitational time dilation choose a path by changing a decay clock?

17 December 2026 · [Frequency-shift receiver](redshift-emission-time-choice.md) · [Protected-reference erasure](gravity-record-erasure-test.md)

A gravitational change to a decay rate gives the arrival time a small amount of path information. In the shared-reservoir model below, every finite time record still has positive probability on both paths. The entire effect of changing the release schedule is a change of clock coordinates and an optional deadline. An exact path at the first emission would need an additional projection. It would block reversals that are possible after the ordinary timed emission.

## Include both the rate and phase of a clock running at two speeds

Hold the source in two alternatives with path projectors \(P_\pm\). The detector is an initially excited emitter coupled to a shared vacuum output. In the emitter's proper frame, assume the same controlled decay schedule in each branch after factoring out the local time change. In the receiver's time coordinate \(t\), model its instantaneous damping as \(r_s\kappa(t)\) with \(r_\pm=1\pm\delta/2\), \(0<\delta<2\). The shared \(\kappa(t)\) is set in receiver time. This keeps only the static proper-time scaling of the decay. It assumes common collection, a flat Markov reservoir, the same radiated mode at a given time, and no additional path-dependent local density of states or recoil. A real system can violate these assumptions. There is also a calibrated path-dependent optical phase, as in the earlier frequency-shift model. Work on gravitational time dilation of radiating atoms develops related microscopic effects, including cases outside this fixed-path approximation. [Paczos et al.](https://quantum-journal.org/papers/q-2024-05-07-1338/).

Let \(u(t)=\int_0^t\kappa(t')dt'\) be the accumulated exposure. By the deadline \(T\), set \(U=u(T)\). A click reported at exposure \(u\) has density \(p_s(u)=r_s e^{-r_s u}\) for \(0\le u\le U\). The no-click probability is \(p_s(\varnothing)=e^{-r_s U}\). Closed intervals of the gate have zero click probability for both paths. Other schedule changes simply relabel the times by \(u\).

A timed click in the ordinary shared reservoir has a single diagonal operation on the source,

\[
K(u)=\sum_{s=\pm}\sqrt{p_s(u)}e^{i\theta_s(u)}P_s .
\]

The no-click operation has the same form with the no-click probabilities and the known survival phases. Both operations retain amplitudes in both paths. Classical processing of the observed clock record cannot give an error-free label with nonzero probability because the two record distributions have the same support. In particular the log posterior odds at a click equal the initial log odds plus \(\log(r_+/r_-)-\delta u\). For silence the correction to the initial log odds is \(-\delta U\). Even the long, slow tail gives only arbitrarily high confidence.

## Calculate exactly how much the record can tell us

For equal priors, the best clock-only guessing accuracy is \((1+d_U)/2\), where \(d_U\) is the total variation distance of the two record laws. The click densities cross once at \(u_*=\log(r_+/r_-)/\delta\), with earlier clicks favoring the faster path. No click at fixed \(U\) favors the slower one. Integration of the difference over the part favoring the faster path gives

\[
d_U=e^{-r_-m}-e^{-r_+m}, \qquad m=\min(U,u_*).
\]

It saturates after \(u_*\) regardless of how slowly the schedule spreads the emission times. At small \(\delta\), the saturated difference is \(\delta/e+O(\delta^3)\). Thus changing the envelope alone cannot amplify this clock-only information.

Suppose the source stays held and an ideal apparatus reloads the same one-excitation detector for \(n\) independent complete decay records. Their likelihood ratio depends only on the sum of the \(n\) exposures, through \(n\log(r_+/r_-)-\delta\sum_i u_i\). It is finite on both paths for every finite nonzero record. The overlap of the square-root densities is \(b=\sqrt{r_+r_-}\) per complete decay, or \(b^n\) for \(n\). Cauchy–Schwarz gives \(d_n\le\sqrt{1-b^{2n}}\). Therefore 95% guessing accuracy requires at least \(\log(0.19)/\log(1-\delta^2/4)\) decays under these assumptions. This is a necessary bound, not an exact sufficient sample count. [Fuchs and van de Graaf](https://arxiv.org/abs/quant-ph/9712042).

For the [90 mg weak-field benchmark](redshift-emission-time-choice.md) at radii 2 and 4 mm, \(\delta\simeq|\Delta\Phi|/c^2=1.67\times10^{-29}\), assuming the differential effect at the receiver is negligible. One complete timestamp gives an advantage over a fair guess of only **\(3.07\times10^{-30}\)**. The necessary repeated-record bound is **\(2.38\times10^{58}\)** complete decays. These are calculations for the stipulated source geometry and rate model. They do not bound mechanisms involving other signals, such as the coherently measured photon phase. Classical optical-clock redshift has been observed. [Bothwell et al.](https://www.nature.com/articles/s41586-021-04349-7).

## The actual-jump premise and its Born weights

A candidate law can add two path-resolving jumps \(P_s K(u)\), with the label copied to an external memory. For initial populations \(\pi_s\), its joint time and label probabilities are \(\pi_s r_s e^{-r_s u}du\). Thus a fully completed decay has the initial Born weights, while accepting only trials which emit before \(U\) biases the labels by \(1-e^{-r_s U}\). The conditional hazards among survivors are \(r_s\) times their **updated** path weights \(\pi_s e^{-r_s u}/\sum_j\pi_j e^{-r_j u}\).

Keeping the initial weights fixed and instead racing constant hazards \(r_s\pi_s\) gives eventual labels proportional to \(r_s\pi_s\). It also gives a single exponential waiting law, while the calibrated survival above is a mixture of exponentials. For equal initial weights and rates \(1.2,0.8\), the fixed-weight race would give a **60%** fast label even with complete decay. The model with the updated weights gives **50%**. This is an explicit condition on a candidate detector clock law. The physically missing step is the extra path projection or a separately measured path record. A shared timestamp does not furnish that label.

## Run the same time receiver as a reversal

Prepare the source with an isolated Bell reference. Retain the calibrated time or silence and correct the diagonal phase for that record. The ordinary unfiltered fidelity is

\[
F_{\rm ord}=\frac{1+ B_U}{2},\qquad
B_U=e^{-U}+\sqrt{r_+r_-}(1-e^{-U}).
\]

The survival term and integral of \(\sqrt{p_+(u)p_-(u)}\) give the two contributions. Unequal rates leave a small ordinary amplitude backaction even after phase correction. If every emission instead projects a real path, the emission sector contributes zero coherence, the same time distribution is observed, and \(F\le (1+e^{-U})/2\). The condition uses the same measured silence rate on both models.

With a heralded local filter there is also an exact recovery calculation. For each observed record \(h\), undo its diagonal phase and attenuate the larger amplitude until both squared amplitudes are \(\min(p_+(h),p_-(h))\). When the filter succeeds its operation is a scalar times the identity on any input. This is optimal because a successful operation composed with \(K(h)\) must be scalar on the unknown input and the filter is contractive. Integrating the successful weight gives \(1-d_U\). A path projection can never be exactly reversed on an input entangled with the protected reference, even in a heralded subset reached by local operations. For the model that selects on every emission, at most the no-click weight \(e^{-r_+ U}\) can give exact successful returns. Confirm the returned Bell state and count both success and failure flags. The protocol is an application of established probabilistic measurement reversal. [Korotkov and Jordan](https://doi.org/10.1103/PhysRevLett.97.166805) · [Katz et al.](https://arxiv.org/abs/0806.3547).

For an engineered surrogate with \(r_+=1.2\), \(r_-=0.8\), and \(U=3\), clock-only guessing accuracy is **57.41%**. The ordinary phase-corrected fidelity is **99.04%**, versus an upper bound of **52.49%** if there was a choice at every emission. The optimal exact-return filter succeeds on **85.19%** of all ordinary trials, while the projection model can return exactly on at most **2.73%**. These distinct signatures do not depend on separating the time-resolved photons by frequency.

An experiment would prepare each held path to calibrate the two time laws, apply the phase correction from that independent calibration, and check that changing the gate at fixed \(U\) leaves the predictions intact. Equalize or measure collection by path, inject a known physical projection at a count, and account for unobserved path-dependent modes. The earlier [hidden-record analysis](first-emission-leakage-calibration.md) applies if there is another irreversible record. Weak-measurement reversal has been demonstrated experimentally. The proposed gravity-induced rate difference and its connection to actual outcome selection remain unmeasured.

The [checker](gravity_decay_clock_selector_check.py) verifies the clock distinguishability, conditioned Born-weight update, fidelity, and tight exact-return probability. [Saved check output](results/gravity-decay-clock-selector.txt).
