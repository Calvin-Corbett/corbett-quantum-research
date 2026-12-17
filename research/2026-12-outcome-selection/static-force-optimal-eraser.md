# Can a static gravitational force write a record without making it final?

17 December 2026 · [Mirror radiation calculation](mirror-graviton-first-event.md) · [Protected-reference erasure](gravity-record-erasure-test.md)

A held source can pull a nearby detector differently on the two paths while producing no new gravitational waves. In the model below, the force writes a coherent displacement into a meter. A matched return pulse erases that record, leaving a calculated amount of ordinary meter leakage. I derive the smallest possible leakage for a specified path-label probability and a bounded force. A candidate that projects the path at the detector mark predicts a larger loss of recovered entanglement.

## Let the static near field drive a reversible pointer

Hold the three masses of the [mirror source](mirror-graviton-first-event.md) at either of the fixed mirror displacements. The Newtonian field at a nearby meter differs between the branches. Remove a common acceleration by calibration. An undamped passive harmonic meter of frequency \(\omega_m\) subjected to a suddenly applied constant force \(sF_0\) has displacement magnitude \((g_0/\omega_m)|1-e^{-i\omega_m t}|\), with \(g_0=|F_0|x_{\rm zpf}/\hbar\). A longer wait alone cannot make this displacement grow without bound. It returns to zero at integral oscillator periods.

For a controlled test, allow a phase-locked driving or sensing sequence to turn the static force into a resonant displacement with a calibrated maximum amplitude per unit time \(g\). The model supplies this coherent control. The control can draw energy from its own drive; it is not passive radiation from the held source. Start the meter and its Markov damping bath in vacuum. On held path \(s=\pm1\), the meter stays in a coherent state of amplitude \(s\alpha(t)\), with

\[
\dot\alpha=-\lambda\alpha+u(t),\qquad |u(t)|\le g,\quad
\lambda=\kappa/2 .
\]

Here \(\kappa\) is its occupation damping rate and \(u(t)\) is the common calibrated control in the rotating frame, with the opposite sign on opposite paths. The emitted meter field has amplitude \(s\sqrt\kappa\,\alpha(t)\). This is the usual vacuum input-output model and keeps the meter damping separate from gravitational radiation. Displacement loops from controlled forces are established in other platforms. [Gardiner and Collett](https://doi.org/10.1103/PhysRevA.31.3761) · [Leibfried et al.](https://www.nature.com/articles/nature01492).

At a chosen read time, require \(|\alpha|=A\). The two meter states have overlap \(e^{-2A^2}\). A balanced measurement that permits an inconclusive result has an optimal exact-label probability \(q=1-e^{-2A^2}\), with the two conclusive source effects \(qP_\pm\). Thus the conclusive labels have the initial Born weights, and their values can be copied to orthogonal registers. This is a detector instrument. To make one exact label physically actual before an unread coherent reversal requires an added event premise. [Clarke et al.](https://arxiv.org/abs/quant-ph/0007063).

## Minimize the ordinary leakage at the required readout strength

In the reversal arm start at \(\alpha=0\), reach magnitude \(A\) once, then return to zero. Let \(B=g/\lambda\) for \(\lambda>0\). Reaching \(A\) in finite time requires \(A<B\). The fastest possible write and return times are

\[
\tau_w=-\lambda^{-1}\log(1-A/B),\qquad
\tau_e=\lambda^{-1}\log(1+A/B).
\]

The same pair of maximum-rate pulses minimizes \(J=\int |\alpha(t)|^2dt\) among all allowed controls reaching the same mark and returning the meter. To prove it, put \(r=|\alpha|\). Its radial velocity lies between \(-g-\lambda r\) and \(g-\lambda r\). At an interval \(t\) before the mark any trajectory must have \(r\ge [B-(B-A)e^{\lambda t}]_+\) to reach the mark under the fastest allowed increase. At an interval \(t\) after it, \(r\ge[(A+B)e^{-\lambda t}-B]_+\) by the limit on decrease. Both inequalities are saturated by keeping \(\alpha\) along one direction, waiting at zero before the write if needed, and applying the maximum allowed force and its inverse. Adding transverse motion cannot lower the radial bounds. For a deadline the mark must leave at least \(\tau_w\) before it and \(\tau_e\) after it.

The minimum integral is therefore

\[
J_{\min}=\int_0^A \frac{r^2\,dr}{g-\lambda r}
         +\int_0^A \frac{r^2\,dr}{g+\lambda r}
         =\frac{2B^3}{g}\left[\operatorname{atanh}(A/B)-A/B\right].
\]

At small damping this approaches \(2A^3/(3g)\). For \(\kappa>0\) the reachable exact-label probability is bounded above by \(1-e^{-2B^2}\). In the ordinary reversal, once the meter has returned to vacuum, the inaccessible emitted field has branch displacement difference of squared norm \(4\kappa J\). With an isolated Bell reference and a calibrated source phase, the best ordinary fidelity under these force and access assumptions is

\[
F_{\rm ord}=\frac{1+\exp(-2\kappa J_{\min})}{2}.
\]

The source's mirror forces can be calibrated on each definite path. The integral of the independently measured meter occupation during both pulses fixes the ordinary loss prediction before the protected-reference measurement.

## Compare making the detector mark actual

In both experiment arms coherently write the same conclusive-label register at \(A\). In the read arm, read it to calibrate \(q\). In the reversal arm, undo the register operation before the return pulse, without recording its label outside the reversible apparatus. The model treats that operation as ideal and fast. Under an objective rule that projects the source when this register first contains a conclusive label, fraction \(q\) has become definite there. Conditional on those histories the reference is separable from everything accessible on the source side. Its final Bell fidelity is at most \(1/2\), including with arbitrary source-side recovery. Thus the all-trial fidelity is bounded by \(1-q/2\). The modeled gravitational force itself supplied the displacement and the weights, while the event rule supplied the projection at the registered outcome.

For a controllable example with \(g=1\,\mathrm{s}^{-1}\), \(\kappa=0.1\,\mathrm{s}^{-1}\) and \(A=1\), the write and return take \(1.026\,\mathrm{s}\) and \(0.976\,\mathrm{s}\). The ordinary model gives **93.75%** Bell fidelity even when the bath is discarded. With \(q=86.47\%\), the proposed event gives at most **56.77%**. Verify the detector's vacuum damping independently, inject a known source projection with the same conclusive weight, and reverse the same register operation at the same amplitude. A run with deliberately increased damping checks the ordinary \(J\)-dependent effect. Score every trial. Losses from a finite-duration analyzer and other path tags need their own calibration. [Hidden-path-record test](first-emission-leakage-calibration.md).

The setup also distinguishes a different law that projects the source at a constant rate \(\gamma\) whenever the gravitational alternatives remain separate. Add idle time \(H\) at the same held source geometry while the meter is effectively decoupled, before the write. The meter's calculated leakage and the final read probability stay fixed. The constant-rate hypothesis multiplies the Bell contrast by \(e^{-\gamma H}\) relative to a matched run without this wait. A rule acting only at the conclusive mark gives no such idle-time factor. Any ordinary source dephasing or other path record during the extra wait must be independently measured for this comparison.

## Direct-scale calculation

At \(r=250\,\mu\mathrm m\) on the axis of the earlier mirror source with \(x=1\,\mu\mathrm m\), the Newtonian acceleration difference from its three masses is \(4.54\times10^{-20}\,\mathrm{m\,s^{-2}}\). For a \(10^{-14}\,\mathrm{kg}\), \(1\,\mathrm{Hz}\) meter, taking half that difference as its signed force acceleration gives \(g_0\simeq 6.24\times10^{-11}\,\mathrm{s^{-1}}\). Even if the whole force can be used as a resonant envelope at that rate, one unit of displacement takes about **508 years** with zero damping. At the illustrative damping rate \(10^{-6}\,\mathrm{s^{-1}}\), the amplitude ceiling is \(1.25\times10^{-4}\), giving an exact-label ceiling of **\(3.11\times10^{-8}\)**. These are optimistic model numbers, with a chosen damping rate and no measured quantum gravitational drive. The separate engineered-force reversal is an experiment proposal.

The [checker](static_force_optimal_eraser_check.py) checks the integral and optimal waveforms, independently propagates a discretized meter and damping bath, and evaluates the gravity benchmark. [Saved check output](results/static-force-optimal-eraser.txt).
