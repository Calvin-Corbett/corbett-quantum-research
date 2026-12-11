# Can separation of a mass make a quantum outcome permanent?

**Result.** A published trapped-ion interferometer recovered a Ramsey fringe after two paths of a single ytterbium ion separated by as much as 209 nm and recombined. This puts a direct bound on an exact, permanent path choice during the resolved motion, under the experiment's two-path interpretation. A second control can compare a position-sensitive rate with a rate that responds to any distinguishable motional state. The usual single-particle Diósi–Penrose dephasing kernel gives the same motion-echo signal as random phase shifts, even though only an outcome instrument would specify a single path.

## 1. What recovered interference tells us

A spin-dependent momentum kick sends two spin amplitudes into two oscillator packets. Undo the displacement after one trap period and read out the spin with an adjustable Ramsey phase. The phase of the final readout measures the coherence of the spin labels after recombination. Johnson et al. implemented this sequence with one \(^{171}\mathrm{Yb}^{+}\) ion, a 1.0 MHz trap frequency, and maximum path separation \(A=209\) nm at their reported \(\Delta\alpha=20\). Figure 3c gives fitted revival contrast \(C=0.19(3)\). The main text gives \(0.19(2)\). Use the larger figure-caption uncertainty. [Johnson et al., Fig. 3 and Methods](https://doi.org/10.1038/s41467-017-00682-6)

Define \(p_{\rm mark}\) as the probability of a permanent declaration of one of the two tracked path labels before the readout phase is applied. A perfectly marked path carries no relative phase between the two labels. If subsequent controls carry those labels forward, an arbitrary readout can give a phase-independent bias on those runs. Write the first harmonic as \(P(\phi)=a+\tfrac12\operatorname{Re}(v e^{i\phi})\), with fringe contrast \(C=|v|\). Positivity gives \(|v|\le 1\) for a normalized ensemble because \(0\le P(\phi)\le 1\) for every phase. If the marked ensemble has normalized fringe contrast at most \(\epsilon\), the triangle inequality on its weighted harmonic gives
\[
 C\ \le\ (1-p_{\rm mark})+\epsilon p_{\rm mark},\qquad
 p_{\rm mark}\ \le\ \frac{1-C}{1-\epsilon}\quad(\epsilon<1).
\tag{1}
\]
No independent detector-noise model is needed for this inequality. The marked part may have a different spin population or phase-independent detector offset. The phase must be applied only after the interval being tested, and the readout phase scan must act on the tracked spin label. An intentional complete dephasing of the tracked spin during the separation, followed by the same reversal and readout, can calibrate a residual marked-trial fringe. Vary the dephasing time if the later controls depend on it.

On the published two-path fit and with \(\epsilon=0\), \(C=0.19\) bounds the marked fraction by \(0.81\). Using \(0.13\), two of the larger reported errors below the central value, gives \(0.87\). This sensitivity calculation is conditional on attributing the revival to the resolved paths. The published fit provides neither a separately calibrated \(\epsilon\) nor a bound for arbitrary alternative trajectories caused by imperfect kicks. The \(0.13\) value is an error-bar check, with no new confidence interval inferred here. A rule that permanently picks a tracked path every time those two masses separate would give zero revival in the ideal readout. The observed revival is consistent with imperfections that leave substantial room for weaker or intermittent selection.

For a Markov hypothesis with an input-independent instantaneous probability rate \(\lambda(t)\) of the first exact mark, \(1-p_{\rm mark}=\exp[-\int\lambda(t)dt]\). At \(\epsilon=0\) the same \(C=0.13\) bounds the integrated hazard by \(2.04\), or the mean rate during one \(1\,\mu\mathrm{s}\) free period by \(2.04\times 10^6\,\mathrm{s}^{-1}\). This is a conservative upper bound even if extra marks are possible during preparation and reversal, since adding marks in those stages also reduces the survival probability. For a quadratic spatial rate \(\lambda(t)=\kappa d(t)^2\) and \(d(t)=A\sin(2\pi t/T)\), the one-period exposure is \(A^2T/2\). Hence \(\kappa\le 9.34\times 10^{19}\,\mathrm{m}^{-2}\mathrm{s}^{-1}\) in this model. For a rate \(\lambda_*\) active only when \(|d|\ge d_*\), the exposure for \(0\le d_*/A<1\) is \(T(2/\pi)\arccos(d_*/A)\). The bound becomes \(\lambda_* T(2/\pi)\arccos(d_*/A)\le 2.04\). A threshold above \(A\) is untested by that trace.

## 2. Compare equal motional distinguishability and different spatial separation

For an oscillator of mass \(m\) and angular frequency \(\omega\), write \(x_0=\sqrt{\hbar/(2m\omega)}\). Coherent states with amplitude difference \(\Delta\alpha\) have overlap magnitude \(\exp[-|\Delta\alpha|^2/2]\) and maximum center separation \(A=2x_0|\Delta\alpha|\). A rotate-in-phase-space operation leaves the overlap unchanged. For packets centered at opposite amplitudes it keeps both motional energies the same. Use two intervals \(u\in[-\tau/2,\tau/2]\) centered at, respectively, the largest position separation and the largest momentum separation:
\[
 d_X(u)=A\cos(\omega u),\qquad d_P(u)=A\sin(\omega u).
\tag{2}
\]
The labels track the same pair of coherent states up to an oscillator phase rotation. A rate depending only on their overlap predicts equal exposure in the two intervals. A spatial rate that increases with \(|d|\) produces greater exposure for \(X\) whenever the rate grows across these separations and \(0<\omega\tau\le\pi/2\). In the quadratic case the two exposures are
\[
 I_X=\frac{A^2}{2}\left(\tau+\frac{\sin(\omega\tau)}{\omega}\right),\qquad
 I_P=\frac{A^2}{2}\left(\tau-\frac{\sin(\omega\tau)}{\omega}\right).
\tag{3}
\]
For instance at \(\omega\tau=\pi/2\) the position exposure is \((\pi+2)/(\pi-2)\simeq 4.50\) times the momentum exposure. A full period or any integer multiple of it would obscure this difference.

In a new run, interleave the settings, record the calibrated path center histories and recover both fringes with a late phase scan. Keep the control and survival statistics for both settings. If preparation and return also differ in their exposures, include those measured trajectories or use a sweep of the added dwell with independent control runs for the opening and closing pulses. Equal-duration free intervals alone do not guarantee matched complete histories. This control compares the variable in the rate. An ordinary fluctuating electric field can also couple to position, so even a clear difference between \(X\) and \(P\) would leave a separate task of identifying the source and determining whether it makes permanent outcomes.

## 3. Why this fringe alone cannot identify a choice process

For a single particle, one form of a translation-invariant Markov dephasing law uses random momentum kicks \(e^{iq\hat x/\hbar}\) with symmetric intensity measure \(\nu(dq)\) per time. The position-space coherence rate is
\[
 \gamma(d)=\int \nu(dq)\,[1-\cos(qd/\hbar)] .
\tag{4}
\]
The same expression covers the projection of a three-dimensional isotropic kernel along the motion. For ideal harmonic controls, a closed spin-dependent displacement, and no spin mixing in the frame that tracks the labels, the controlled interaction-picture position has the form \(\hat x_I(s)=\hat x_{\rm free}(s)+x_{\rm com}(s) I+d(s)Z/2\). Each momentum kick factors into an oscillator operator common to the two labels and a spin phase with relative angle \(qd(s)/\hbar\). A common sequence of oscillator operators drops out when the oscillator is traced, independently of its starting thermal state. The characteristic function of the Poisson sequence therefore gives a fringe multiplier \(\exp[-\int \gamma(d(s))ds]\). The result is exact in this model without assigning a position eigenstate to either finite-width wavepacket. In a symmetric tracking-label model of permanent marks with the same rate \(\lambda=\gamma\), the phase disappears on each marked run and the mean fringe has the same multiplier. The original ion data do not distinguish these mechanisms. Experiments with deliberately fluctuating electric fields already realize a controlled motional noise version of this effect. [Trapped-ion decoherence experiments](https://www.nature.com/articles/35002001)

For an illustrative gravitational scale, consider the single-point-source Diósi–Penrose kernel with a Gaussian smoothing of standard deviation \(r\) and rate normalization \(E_G/\hbar\). Applying the Newtonian difference self-energy \(G\int \Delta\rho(\mathbf x)\Delta\rho(\mathbf y)/[2|\mathbf x-\mathbf y|]\,d^3x\,d^3y\) to two Gaussian translates of a mass \(m\) yields
\[
 \gamma_{\rm DP}(d)=\frac{Gm^2}{\hbar}
 \left[\frac{1}{\sqrt{\pi}r}-\frac{\operatorname{erf}(|d|/(2r))}{|d|}\right].
\tag{5}
\]
At \(d=0\) use the continuous limit \(0\). The expression increases from a quadratic at small separation to \(Gm^2/(\sqrt{\pi}\hbar r)\) at large separation. At the illustrative \(r=10^{-15}\,\mathrm m\), treating all 171 atomic mass units as a point source before smoothing gives a rate ceiling \(2.88\times10^{-11}\,\mathrm{s}^{-1}\) and an integrated one-period exponent below \(2.88\times10^{-17}\). The value of \(r\) here is a numerical benchmark, and the calculation omits the trap and other material degrees of freedom. It is a comparison in a specified model, far below the resolving power of these data. [Diósi–Penrose model and radiation test](https://doi.org/10.1038/s41567-020-1008-4)

This connects the [gravitational readout of a material transducer](gravity-polarization-readout.md) to a measured reversal of actual matter motion. The ion's differing spatial histories satisfy a necessary condition for ordinary mass-density coupling to carry a tag. The recovered phase limits how often such histories can already have declared it, and the two phase-space intervals test which variable any additional trigger would sample. A gravity-conditioned outcome test still requires an accessible gravity record, or a control that can exclude reversible and unread ordinary phase noise.

Run [the check](ion_motion_selection_check.py) with Python, NumPy, and SciPy. It verifies 295 cases spanning the fringe bound, quadratic and threshold exposures, the Poisson phase law, and the Gaussian Newton kernel. The published contrast and separation are inputs, not fitted or simulated evidence.
