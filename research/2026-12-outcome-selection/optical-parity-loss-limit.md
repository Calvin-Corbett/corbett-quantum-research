# How much of a parity phase can escaping light keep?

In the diamond experiment of [van Dam et al.](https://doi.org/10.1103/PhysRevLett.123.050401), a nuclear parity is mapped onto the NV electron spin. The optical detector assigns the bright result at the first registered fluorescence photon, otherwise it reports silence at the deadline. The [previous timing analysis](nuclear-parity-record-timing.md) tested a sharper choice of individual spins. Here the test concerns the phase between the *two parities being reported*. A fixed-exposure optical eraser has a ceiling that can be estimated just from the original bright-versus-dark assignment rates and the collection paths.

## Which light must be under control?

Prepare a coherent superposition of the two parity sectors. In the ideal parity-preserving map let the two normalized conditional states of the apparatus be \(|\Psi_+\rangle_{AB},|\Psi_-\rangle_{AB}\). \(A\) contains the optical modes and other ancillary degrees of freedom that the eraser controls. \(B\) contains everything else, including any inaccessible purification. The analyzed target preserves its two parity components while the apparatus acquires a record. An eraser of a genuinely sharp early parity projection would have to restore the phase to an isolated reference, which operations on the target and apparatus alone cannot do after the projection has removed that entanglement.

Under the coherent map, the maximum all-trial phase contrast recoverable by an arbitrary measurement on \(A\) and parity-phase feedback on the target is
\[
V_{\max}=\left\|\operatorname{Tr}_B(|\Psi_+\rangle\langle\Psi_-|)\right\|_1
=F_{\rm root}(\rho^B_+,\rho^B_-),
\]
where \(F_{\rm root}(\rho,\sigma)=\|\sqrt{\rho}\sqrt{\sigma}\|_1\) is the root fidelity. The first equality follows by choosing the measurement basis of a unitary that attains the trace norm of the cross operator. Apply the phase correction for each eigenvalue of that unitary. The converse uses that a phase-weighted sum of POVM effects is a contraction. The second equality is [Uhlmann's fidelity theorem](https://doi.org/10.1016/0034-4877(76)90060-4). This is a coherent-erasure ceiling. It includes every shot and it assumes control of the accessible amplitude and phase modes needed by that measurement. Averaging only a selected set of successful heralds is a different task.

Suppose the uncontrolled optical port can reproduce the old detector's click/no-click probabilities \(p_\pm(r)\) on the same conditional emission. Performing that measurement on the uncontrolled port and applying fidelity monotonicity gives
\[
V_{\max}\le \sum_{r\in\{\mathrm{click},\,\mathrm{silent}\}}\sqrt{p_+(r)p_-(r)} .
\tag{1}
\]
This can happen even when the eraser collects considerably more light than the original counter. With passive optical loss, write \(\eta_{\rm read}\) for the original net detector transmission and \(\eta_{\rm erase}\) for the fraction coherently controlled in the proposed eraser. If \(1-\eta_{\rm erase}\ge\eta_{\rm read}\) in every relevant mode, the complement can be attenuated to the original detector modes before counting. The same implication holds with attenuation depending on frequency or polarization, when the actual count modes can be reconstructed from the complement. The bound requires this optical containment or a direct calibration of the lost-port record. It does not require Poisson counts, independent emissions, or a coherent-state field.

The first-click stopping rule permits use of the *binary* original calibration for a proposed fixed-exposure experiment. In a no-click run the stopping controller never acts, so the excitation protocol until the deadline is identical to fixed-duration illumination. The event of silence, and hence the binary click probability complementary to silence, agrees in both. This transfers the first-click probability when preparation, optical excitation in the absence of feedback, and counting window are matched. Conditional light emitted after a click and higher-count probabilities are not transferred by that argument. A clock-dependent or extra non-optical abort condition must be included in the comparison.

## Applying the published calibration

The central electron-state assignment probabilities in [Fig. 1a](https://arxiv.org/pdf/1902.08842) are \(0.950\) for the bright assignment on bright input and \(0.993\) for the silent assignment on dark input. Interpreting those as the one-click threshold bits used in the experiment, Eq. (1) gives \(V_{\max}\le 0.3044\) whenever the discarded light can reproduce that counter. For the end-to-end nuclear parity assignments in Fig. 1b the analogous central values are \(0.908\) and \(0.944\), giving \(V_{\max}\le0.5202\) **if** the discarded optical port reproduces that complete parity readout. The end-to-end probabilities also include the parity-to-electron mapping and its errors. They are a weaker but different calibration. Using the electron ceiling directly for a nuclear parity test requires the calibrated coherent parity-to-electron mapping. These numbers are model-dependent ceilings on the normalized, all-trial parity coherence, not recoveries measured by the original experiment. State-independent electronic false clicks can be included in the simulated old detector; a correlated artifact needs a separate lost-port calibration.

For orientation, if the original count efficiency in the relevant modes were 5%, even an eraser with 90% coherent collection would leave a complement large enough to imitate the old detector. It would still satisfy (1). That collection number is an example, not a measured efficiency assigned to the published device. A larger eraser collection than \(1-\eta_{\rm read}\) clears this particular obstruction without guaranteeing large recovery.

In a more restrictive example, take the fields to be single-mode coherent states and the registered probabilities of silence \(a_+,a_-\) to come entirely from attenuated Poisson counts. The recoverable contrast after pure loss is \(e^{-(1-\eta_{\rm erase})|\alpha_+-\alpha_-|^2/2}\). Under favorable phase alignment, the best possible value at fixed measured \(a_\pm\) is
\[
V_{\rm coh}=\exp\!\left[-\frac{1-\eta_{\rm erase}}{2\eta_{\rm read}}
\left(\sqrt{-\ln a_+}-\sqrt{-\ln a_-}\right)^2\right].
\]
Using \(a_+=0.05,a_-=0.993,\eta_{\rm read}=0.05\) gives about \(0.066\) at 90% eraser collection and needs about 99.2% collection for 80% recovery. This illustrates the possible scale when many weak optical marks carry the same parity information. A cycling atom need not emit a coherent state. Neither the plot's binary rates nor the pure-loss bound establish this stronger coherent-field estimate.

The weaker bound (1) is sharp if the only calibration is the binary count. For any fixed nonzero detector transmission below unity, use branch-dependent superpositions of the vacuum and the *same* sufficiently high-number Fock state. Choose their vacuum weights to match the two measured silence probabilities exactly. For any fixed nonunit eraser collection, the uncontrolled output approaches a mixture of vacuum and a common bright count state orthogonal to vacuum, with one mixture weight per parity. Its root fidelity approaches the binary overlap. This construction spends an unbounded photon number in its bright component. It shows why the binary probabilities cannot justify the much stronger Poisson prediction without another optical measurement.

## Route the field before the count is amplified

The proposed experiment uses the same parity map and matched optical exposure. In separate runs route the light either to the original counter for calibration or to a phase-referenced receiver with fixed-duration illumination. Keep a protected reference for the two parity alternatives. Measure the discarded path's ability to imitate the binary counter, including polarization and frequency channels that the receiver cannot erase. A recovered phase would show that the parity alternatives remained coherent until the controlled field was analyzed. A failed recovery is compatible with ordinary parity information in the escaping light, even if no sharp parity outcome had occurred at the time being tested. The rate and location of any additional physical selection still require an independently calibrated source and receiver.

**Verification.** Run `python optical_parity_loss_check.py` with NumPy and SciPy. The checker verifies the count transfer under attenuation, the root-fidelity erasure expression on small systems, and the sharp optical-state construction.
