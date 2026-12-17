# Can ordinary non-Gaussian detector noise mimic a path choice?

17 December 2026 · [Gaussian recovery limit](gaussian-field-recovery-limit.md) · [Warm-meter field eraser](warm-meter-field-eraser.md) · [Protected-reference erasure](gravity-record-erasure-test.md)

Two detector fields with the same energy and quadrature covariance can give different optimal recovery. An ordinary one-quantum state can even remove all source coherence when its output is lost. For the weak residual noise of the warm-meter experiment, there is still a useful guarantee from covariance alone. I derive a lower bound that makes the comparison to a path projection independent of whether the ordinary noise is Gaussian.

## Match the energy and covariance while changing the field state

Use a single outgoing field mode. The source is initially Bell-entangled with a protected reference and displaces the field by \(\pm\alpha\), with \(\alpha\) real. A vacuum beam-splitter tap transmits fraction \(\eta\) of the energy to the receiver. Compare an undisclosed initial thermal state of mean occupation one with the pure number state \(|1\rangle\). Both have zero mean and quadrature covariance \((3/2)I\) in vacuum-variance \(1/2\) units. Their displacements, average outgoing energy and collection calibration agree. Both preparations use ordinary unitary dynamics before taking the partial trace over the inaccessible output. [Quantum-limited attenuation](https://arxiv.org/abs/2003.08895) · [Flühmann and Home, oscillator characteristic-function tomography](https://arxiv.org/abs/1907.06478).

Let \(x=4(1-\eta)\alpha^2\). For the thermal state, the [Gaussian result](gaussian-field-recovery-limit.md) gives the optimum deterministic visibility

\[
\mathcal V_{\rm th}=e^{-3x/[2(1+2\eta)]}.
\]

The centered one-quantum state after the splitter is the pure superposition of a quantum in \(K\) or \(L\). Its lost port has populations \(p_0=\eta\), \(p_1=1-\eta\), and is displaced by \(\pm\sqrt{1-\eta}\alpha\) on the two branches. In this case the norm of the kept cross operator is the trace norm of the two-by-two matrix of lost displaced number-state overlaps, weighted by \(\sqrt{p_i p_j}\). This follows by writing the branch vectors in the respective kept Schmidt bases. For real positive displacement difference \(\sqrt{x}\), the unweighted matrix of lost overlaps in the zero- and one-quantum sectors is

\[
e^{-x/2}\begin{pmatrix}1&-\sqrt x\\ \sqrt x&1-x\end{pmatrix}.
\]

Use the squared trace norm of a two-by-two matrix, \(\operatorname{Tr}(M^\dagger M)+2|\det M|\). The optimum ordinary visibility is therefore

\[
\mathcal V_1=e^{-x/2}
\sqrt{1+2(1-\eta)(2\eta-1)x+(1-\eta)^2x^2}.
\]

The recovery norm is attainable using the polar unitary of the kept cross operator and a coherent source-controlled correction. Equivalently, measure the spectral outcomes of an appropriate unitary on the kept mode and feed back the phase. This follows from the trace-norm erasure bound. [Miatto et al.](https://arxiv.org/abs/1410.2313).

At \(\alpha=1/2\) and no collection the number-state overlap is zero, giving **50.00%** Bell fidelity under ordinary evolution, while the thermal prediction is **61.16%**. With 1% collection the respective optima are **56.07%** and **61.66%**. Matching covariance has not matched the ordinary physics of the return.

For a one-quantum input the simple conjugate-quadrature measurement need not attain the trace norm. In the centered output momentum wavefunction the factor relative to two vacua is proportional to \(\sqrt\eta\,p+\sqrt{1-\eta}\,p_L\). Integrating the lost vacuum momentum with its branch phase gives the best visibility from the kept momentum measurement,

\[
e^{-b^2}\int\frac{e^{-p^2}\,dp}{\sqrt\pi}
\left|2\eta p^2+(1-\eta)(1-x)
-4i\sqrt{\eta(1-\eta)}bp\right|,qquad b=\sqrt{x/2}.
\]

For \(\eta=0.60\) and \(\alpha=1/2\), it gives **90.21%** Bell fidelity, while the optimal ordinary recovery gives **92.73%**. The equal-covariance thermal prediction is **88.07%** at this setting. The Gaussian approximation can err in either direction, and the optimal hardware can change.

## Obtain a check that uses variance without assuming Gaussianity

Consider the real-drive experiment with a conjugate homodyne record. The true phase variable \(X\) and the collected data \(Y\) are commuting quadratures. Their joint probability law is well defined even for a non-Gaussian initial state. With a path-independent collection channel and measurement of the conjugate quadrature, their common centered distributions follow from the state without a displacement. After a fixed linear phase correction \(\widehat X(Y)\), set \(R=X-\widehat X\) and remove its known mean. The ordinary source/reference contrast is \(\mathbb E e^{-2iR}\). The linear estimator that minimizes \(\sigma^2=\mathbb E R^2\) uses the covariance regression of \(X\) on \(Y\). Its optimal residual variance is the same covariance formula used for the Gaussian filter, even though conditional means and full probabilities can differ.

On \(0\le y\le\pi^2\) the function \(g(y)=\cos\sqrt y\) is convex. Its derivative reaches zero at \(\pi^2\), so continuing it as the constant \(-1\) preserves convexity and is a lower bound on \(\cos\sqrt y\). Jensen's inequality applied to \(y=4R^2\) gives \(\operatorname{Re}\mathbb E e^{-2iR}\ge \cos(2\sigma)\) for \(2\sigma\le\pi\). Hence for \(\sigma<\pi/4\) this particular linear phase return guarantees

\[
F_{\rm ordinary}\ge\frac{1+\cos(2\sigma)}2 .
\]

The bound is tight among unconstrained classical residual phase distributions of that variance, as shown by the equally likely two-point distribution \(R=\pm\sigma\). It does not assert that this distribution is realizable with a specified full quantum covariance and optical receiver. This is the same variance scale that enters overlap-based quantum speed limits, here applied after a calibrated feedback operation. [Variance-based quantum speed limits](https://doi.org/10.1088/1751-8121/aa86c6).

## Compare a physically actual choice at the unchanged mark

The earlier read operation has conclusive effects \(qP_s\), with Born weights when a source label is read. A proposed law projects onto one such path at the mark, before the ordinary reversal. Those trials are separable across the reference, giving the all-trial ceiling \(1-q/2\) for every source-side receiver. A practical sufficient condition for separating this candidate from the calibrated ordinary model is therefore \(2\sigma<\arccos(1-q)\). It uses no Gaussian tail assumption. It does require the linear displacement model, correct closure, a phase-only homodyne record and calibrated control of the residual variance, including other phase noise. It cannot exclude an unmodeled ordinary path tag. [Hidden-output calibration](first-emission-leakage-calibration.md).

For the warm double loop at 60% collection the covariance gives \(\sigma^2=0.0698833\). The distribution-independent ordinary lower bound is **93.17%**, compared with **93.48%** under the Gaussian model and the **50.43%** ceiling for a projection at every conclusive mark. Vary the collection tap and characterize the phase variance with independent force and field calibrations. A prepared one-quantum field at the same covariance gives a separate positive control for the failure of a covariance-only Gaussian model. Decisive claims also require accounting for any separate path record. The stated numbers are model predictions; the joint source/reference experiment remains proposed.

The [checker](non_gaussian_field_echo_control_check.py) verifies the one-quantum and thermal bounds with a Fock-space tap, checks the homodyne comparison, and constructs saturating residual phase distributions for the variance bound. [Saved check output](results/non-gaussian-field-echo-control.txt).
