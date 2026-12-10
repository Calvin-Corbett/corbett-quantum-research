# What does the first escaped photon actually select?

**Result.** In a four-rail detector, exactly one excitation can escape and be counted without destroying any encoded quantum information. With the same emitters and the same outgoing pulse, changing the phase at the photon receiver can instead make that count an exact measurement of the logical qubit. The change can occur after the photon has left the emitter. Below is the exact recovery fidelity for a calibrated, imperfect photon receiver and a test of whether emission already made either the source rail or the logical result definite.

## 1. Use an excitation loss that can be recovered

Use four occupied-or-empty modes, each coupled at rate \(\kappa\) to a distinct monitored output. Hold the modes without tunnelling in the loss window. The two logical states have two excitations each:
\[
|0_L\rangle=(|1100\rangle+|0011\rangle)/\sqrt2,\qquad
|1_L\rangle=(|1010\rangle+|0101\rangle)/\sqrt2.
\]
For a loss from mode \(i\), the two possible residual one-excitation states are different modes. In each logical input the occupancy of mode \(i\) averages to \(1/2\), with zero cross matrix element between the two logical states. The loss operator satisfies \(P a_i^\dagger a_i P=P/2\) on the code projector \(P\). Therefore a site-resolved count occurs with the same rate for every logical state, and after this count a known relabelling of the surviving modes recovers the state including its entanglement with an isolated reference. This is the detected-jump error-correction principle. [Alber et al., detected-jump codes](https://arxiv.org/abs/quant-ph/0208140).

For equal Markovian loss rates and negligible other evolution, the no-emission amplitudes between events are scalars in each fixed-total-occupation sector. The probability of exactly one emission by time \(T\) is
\[
\int_0^T 2\kappa e^{-2\kappa t}e^{-\kappa(T-t)}\,dt
=2e^{-\kappa T}(1-e^{-\kappa T}).
\]
It reaches \(1/2\) at \(\kappa T=\log 2\). Conditional on one emission, its site is uniform and the normalized emission-time distribution is independent of the logical input. Retarded flight and propagation can be calibrated. The one-loss cohort should be certified by one count in the output lines and a one-excitation terminal herald or verified photon accounting that preserves the surviving rail superposition. Missed clicks, multiphoton losses, extra drives and an initially mixed logical state change the model.

To see the information carried in the output, relabel the four possible surviving modes so that a loss from site \(i\) leaves state \(|i\rangle\) for logical 0. For logical 1 the corresponding mode is \(|\tau(i)\rangle\) with \(\tau=(1\,4)(2\,3)\). Thus a photon receiver can first distinguish the pair \(\{1,4\}\) or \(\{2,3\}\) without gaining logical information. It can then choose which observable to measure within that pair. The surviving excitation stays in the matching pair. In either pair, after a fixed local relabelling, the loss isometry takes the form
\[
|\psi\rangle\ \longmapsto\
\frac{|i\rangle_{\rm field}\,|\psi\rangle_{\rm remaining}
      +|j\rangle_{\rm field}\,X|\psi\rangle_{\rm remaining}}{\sqrt2}.
\tag{1}
\]
The pair itself has probability \(1/2\) for either logical input. A site-resolved receiver can reverse the known \(X\) from the second term.

## 2. A phase change in the receiver changes what its click means

Within a pair of emission paths, use a balanced mixer with receiver modes \((|i\rangle\pm e^{i\phi}|j\rangle)/\sqrt2\). With perfectly overlapping waveforms, the two reported output ports give the logical operators
\[
M_\pm=\bigl(I\pm e^{-i\phi}X\bigr)/2 .
\]
At \(\phi=0\), they are the two logical \(X\) projectors. A real count in one output is an exact \(X\) label and the prior logical superposition in that basis is lost. At \(\phi=\pi/2\), they are proportional to known unitaries. An actual count still gets written to the same kind of register, and its sign tells which unitary to undo. The original logical state is recoverable for either reported click. For a logical input entangled with a reference and with reduced state \(I/2\), the two phases produce the same two port frequencies, the same loss-time distribution for matched envelopes, and the same one-photon yield.

The phase can be chosen in a delayed part of the output line after emission. With this choice, the energy transfer at the emitter cannot specify in advance that the emitted photon is already an irreversible projective measurement of the logical qubit. In standard quantum dynamics the physical coupling and subsequent receiving mode specify which question the click can answer. A theory may still posit an actual outcome rule for the receiver's final port. [Gregoratti and Werner, recovery conditioned on an environment record](https://arxiv.org/abs/quant-ph/0209025).

## 3. The exact limit for an imperfect receiver

Let \(y\) label any observable receiver result within one pair. In the two emitted-path basis, write
\[
a_y=\langle i|E_y|i\rangle,\quad
b_y=\langle j|E_y|j\rangle,\quad
z_y=\langle j|E_y|i\rangle,\qquad |z_y|^2\le a_y b_y .
\]
Here \(E_y\) is the effective calibrated outcome effect on paths. It can include unobserved timing, polarization or frequency differences through a path-coherence factor. The effects sum to the identity over the retained complete one-loss measurement. For an instrument with additional rejection, include the rejected mark and account for its probability, or verify that the selected set realizes the stated normalization. The unnormalized remaining-qubit map for result \(y\), conditioned on this pair before the receiver measurement, is
\[
\mathcal M_y(\rho)=
\tfrac12\big(a_y\rho+b_yX\rho X+z_y\rho X+z_y^*X\rho\big).
\]
Use the overlap with the original Bell state of the logical qubit and an untouched reference to quantify recovery. Allow any trace-preserving quantum recovery of the remaining qubit conditioned on \(y\). The maximum averaged Bell fidelity is
\[
\boxed{F_{\rm rec}^{\max}=\sum_y
\frac{a_y+b_y+\sqrt{(a_y-b_y)^2+4(\operatorname{Im}z_y)^2}}4.}
\tag{2}
\]
For distinct emission pairs, average their independently calibrated values with the pair probabilities.

One proof expands each recovery Kraus operator in \(I,X,Y,Z\). Write \(r_I,r_X,r_Y,r_Z\) for its coefficients. The trace-preserving conditions give \(\sum_{k,\ell}|r_{\ell,k}|^2=1\) and
\[
2\left|\operatorname{Re}\sum_k r_{I,k}r_{X,k}^*\right|
\le \sum_k(|r_{Y,k}|^2+|r_{Z,k}|^2)=t.
\]
In the fidelity contribution from \(y\), real cross terms can improve the upper bound by at most \(|\operatorname{Re}z_y|t/2\). The imaginary cross term and the difference of the \(I,X\) weights together give at most \((1-t)\sqrt{(a_y-b_y)^2+4(\operatorname{Im}z_y)^2}/4\), by positivity of their \(2\times2\) coefficient Gram. Adding the term \((1-t)(a_y+b_y)/4\) shows the overall maximum occurs at \(t=0\), since \(|\operatorname{Re}z_y|\le(a_y+b_y)/2\). A conditional unitary \(\cos\beta_y I+i\sin\beta_y X\) attains it. Choose its real coefficient pair as the leading normalized eigenvector of the matrix with diagonal \(a_y,b_y\) and off-diagonal \(\operatorname{Im}z_y\).

For a balanced mixer with unobserved mode overlap \(\eta\in[0,1]\), use \(a_\pm=b_\pm=1/2\) and \(z_\pm=\pm\eta e^{i\phi}/2\). The distinguishing power \(D_X\) of the entire receiver record for the programmed \(X\) eigenstates is their classical total variation distance \(D_X=\sum_y|\operatorname{Re}z_y|\). The balanced case gives
\[
D_X=\eta|\cos\phi|,\qquad
F_{\rm rec}^{\max}=\frac{1+\eta|\sin\phi|}{2}.
\]
For arbitrary effects in (2), the same calibration obeys \(D_X^2+(2F_{\rm rec}^{\max}-1)^2\le1\). This follows by applying the triangle inequality to the sum of two-component vectors with entries \(2|\operatorname{Re} z_y|\) and \(\sqrt{(a_y-b_y)^2+4(\operatorname{Im}z_y)^2}\). Each vector has length at most \(a_y+b_y\), and those lengths sum to at most two. A site-resolved receiver has \(F_{\rm rec}=1\) and \(D_X=0\), while a receiver that ignores the relative site entirely with no coherent mixing has \(F_{\rm rec}^{\max}=1/2\). Keeping only a coarse photon count can thus hide recoverable information even when the input suffered no logical projection.

## 4. Use a real count to test for an earlier outcome

Prepare the code entangled with an independent reference. Send the emitted photon through a coherent delay and interleave three measurements on it. Record the emitting site on one group of trials, the mixed ports with \(\phi=0\) on another, and the mixed ports with \(\phi=\pi/2\) on the last. Calibrate the waveform overlap and false-count fraction independently on pinned emitting paths. Also send each \(X\) eigenstate to measure the logical label that the \(\phi=0\) readout actually learns. Decode the surviving excitation conditioned on the recorded result. Keep the real click archive in every group. The optical version can use four paths, equal transmission taps, standard two-port mixers and photon-number-resolving heralds. A microwave version needs calibrated capture or conversion of the traveling modes. Existing microwave counters and cavity recovery experiments demonstrate relevant components. [Balembois et al., microwave counter](https://arxiv.org/abs/2307.03614). [Cai et al., local cavity recovery](https://doi.org/10.1038/s41567-024-02446-8).

A law that sharply projects the *logical* qubit at the first emission breaks its entanglement with the isolated reference. The Bell fidelity of those trials is at most \(1/2\) even after site-resolved recovery, so their fraction is at most \(2(1-F_{\rm site})\). A different law could fix only the *emitting site* before the paths meet. That is harmless with the site-resolved detector. If an equally fed pair is already dephased between its two emission sites and there is no extra readable site flag, the mixed-port detector at \(\pi/2\) can recover fidelity at most \(1/2\). Under those calibration premises its observed recovery thus bounds the fraction with an earlier site projection by \(2(1-F_{\rm erase})\). These two tests separate the proposed logical projection from early destruction of source-path interference. Ordinary imperfect mode matching also lowers \(F_{\rm erase}\). If a single \(\eta\) is independently established as an upper bound for the unprojected cohort, any early-projecting fraction in the erase test obeys the tighter limit \(1-(2F_{\rm erase}-1)/\eta\). For example, \(\eta=0.96\) predicts a ceiling of 0.98 without the early projection. A measured Bell fidelity of 0.97 under these premises would bound that fraction by 2.08%. The numbers are an experimental target.

Ofek et al. already observed that a recorded syndrome indicating one photon loss can accompany a recovered logical qubit. Their parity controller stored positive records \(01\) and \(10\), together representing \(25.5\%\) of the reported two-step trajectories, and applied a corresponding decode. The conditional process tomography used the six initial cardinal states and showed the expected logical rotation. This is experimental evidence for recovering encoded information after a positive disturbance report. Its optical analogue with a delayed interferometer replaces the cavity parity report with direct measurement of the escaped photon. The four-rail version tests an additional claim about which source path or logical label was already chosen *at the emission*. [Ofek et al., figure 3 and conditional tomography](https://arxiv.org/html/1602.04768).

### Reproduction

Run python emitted_photon_selection_check.py with NumPy, SciPy and CVXPY. It constructs the loss maps for all four rails, checks 64 calibrated receiver models and 96 balanced-mixer settings, and independently verifies (2) by optimizing 20 full trace-preserving recovery maps. The calculation gives a mechanism that can be tested with actual clicks. The added stochastic rule, if any, that makes one recorded result actual remains to be established.
