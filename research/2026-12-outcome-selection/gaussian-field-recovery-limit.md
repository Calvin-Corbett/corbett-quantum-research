# Can a more elaborate receiver recover more than one quadrature?

17 December 2026 · [Warm-meter field eraser](warm-meter-field-eraser.md) · [Hidden-output calibration](first-emission-leakage-calibration.md) · [Protected-reference erasure](gravity-record-erasure-test.md)

For a common Gaussian detector field with opposite displacements on the two paths, a measurement of one calibrated quadrature achieves the best possible deterministic recovery from the collected field. The bound also applies to arbitrary joint quantum operations on the source and the returned field. The inaccessible modes set the limit. This makes the ordinary loss prediction independent of the available recovery hardware within the model.

## Write the ordinary field and the allowed return

Start with the source entangled with an isolated reference. Let \(K\) be the field modes the reversal can access and \(L\) the inaccessible modes. The centered common state just before the two path-dependent displacements is Gaussian with block covariance

\[
V=\begin{pmatrix}A&C\\C^\mathsf T&B\end{pmatrix}
\]

in quadrature coordinates \(R_K,R_L\) with vacuum variance \(1/2\). It may be squeezed, correlated or mixed. In the [warm force detector](warm-meter-field-eraser.md), the source dependence has this form after the meter closes and a calibrated collection tap separates the output field. Any remaining thermal purifier is inaccessible unless included in \(K\). The displacements are \(U_s=e^{-is(a^\mathsf T R_K+b^\mathsf T R_L)}\) on the held source path \(s=\pm1\). Known deterministic source phases are corrected. The protocol returns a source qubit on every trial using any operation on source and \(K\). The reference stays untouched.

Let \(X=\operatorname{Tr}_L(U_+\rho U_-^\dagger)\) be the cross operator. The off-diagonal Bell block is \(X/2\). For any deterministic quantum channel on source and \(K\), the total diagonal contribution to the recovered Bell overlap is at most \(1/2\). Each output off-diagonal matrix element is a contraction paired with \(X\): the adjoint of a quantum channel is unital and contractive in operator norm, and taking a source block cannot raise that norm. Thus the Bell fidelity obeys

\[
F\le(1+\|X\|_1)/2.
\]

A path-controlled inverse on \(K\) gives the familiar trace-norm erasure bound. Here the next step identifies a receiver that attains it with one ordinary quadrature measurement. [Gregoratti and Werner](https://arxiv.org/abs/quant-ph/0403092) · [Miatto et al.](https://arxiv.org/abs/1410.2313).

## Find the trace norm and a receiver that attains it

Take the Weyl characteristic function \(\chi_X(z)=\operatorname{Tr}(X e^{iz^\mathsf T R_K})\). Since the displacements appear with the same sign on the two sides of \(\rho\), the symmetric Weyl product gives \(\chi_X(z)=\chi_\rho(z-2a,-2b)\). The scalar Weyl phases cancel in this product. Completing the square in the Gaussian exponent gives

\[
\begin{aligned}
\ell&=a+A^{-1}Cb,\\
\mathcal V_*&=\exp[-2b^\mathsf T(B-C^\mathsf T A^{-1}C)b],\\
\chi_X(z)&=\mathcal V_*\chi_{\rho_K}(z-2\ell).
\end{aligned}
\]

Therefore \(X=\mathcal V_* e^{-i\ell^\mathsf T R_K}\rho_K e^{-i\ell^\mathsf T R_K}\). Multiplying the normalized positive state \(\rho_K\) by unitaries on either side leaves its trace norm equal to one. The exact bound is \(F_*=(1+\mathcal V_*)/2\). [Gaussian characteristic functions and Weyl operators](https://arxiv.org/abs/1110.3234).

Measure the single collective quadrature \(\ell^\mathsf T R_K\) and apply twice the measured phase to the source coherence with the opposing sign. In its spectral basis the conditional cross element is \(\mathcal V_*e^{-2ix}\) times the nonnegative probability for the quadrature value \(x\) in \(\rho_K\). Correcting that phase and averaging attains the bound. No further field decoder or joint source–field operation can improve this all-trial fidelity with the same access and calibrated Gaussian state.

For the thermal meter with real drive and no position–momentum cross correlations, \(\ell\) is in the conjugate quadrature. The outcome probabilities are the same on the two held paths. For tilted squeezing and other covariance correlations, the optimal quadrature may have a component along the path displacement. The formula still holds, but this latter measurement need not leave path likelihoods identical. In the thermal case the Schur complement is exactly the residual variance from the [loss-aware homodyne calculation](warm-meter-field-eraser.md).

## Separate an actual mark from the best ordinary loss prediction

Keep the same conclusive-label interaction at the detector mark. Its effects are \(qP_s\), giving the Born weights for the accepted labels. The ordinary echo undoes that interaction before applying the field correction. A proposed rule that physically projects the source at those marks is a separate event premise. If it acts on a fraction \(q\) of all runs, then whatever field the experiment returns, that fraction is separable from the isolated reference. Its all-trial Bell fidelity is capped at \(1-q/2\). A source-side receiver cannot regenerate the erased entanglement. The Gaussian proof concerns the ordinary field and supplies its independently calibrated optimum. It does not assign an outcome to the conjugate quadrature.

In the earlier warm-meter example at **60% field collection**, the optimal ordinary Bell fidelity is **93.48%** for the same-sign pulse sequence, and the earlier **50.43%** projection ceiling is unchanged. A separate example with a rotated squeezed input gives **82.07%** optimum at 57% collection and **80.65%** if the receiver reads only the unrotated conjugate quadrature. See the verifier for its drive and squeezing values. These are modeled results. Calibrate the Gaussian covariance and displacements on held paths before predicting the echo. Deliberately change the collection tap and the measured quadrature, and compare with an injected source projection at the same mark. Additional inaccessible records beyond the calibrated Gaussian model require their own controls.

Field-based reversal of detector phase noise has been demonstrated in a superconducting system. The warm static-force reversal and its direct gravity implementation remain proposed. [de Lange et al.](https://arxiv.org/abs/1311.5472).

The [checker](gaussian_field_recovery_limit_check.py) verifies the bound by propagating displaced Fock-space density matrices through a physical loss channel and independently calculating the cross-operator norm and measured recovery. [Saved check output](results/gaussian-field-recovery-limit.txt).
