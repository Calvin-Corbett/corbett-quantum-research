# How much does a reciprocal classical force reveal about an outcome?

**Result.** A reciprocal two-system Markov model with a diagonal force and real local phase noise admits a local classical measurement-and-feedback implementation exactly when its noise covariance satisfies a determinant inequality. This statement includes correlated noise and gives an explicit implementation at equality. The boundary gives the same \(52.83\%\) force-readout ceiling at \(99\%\) source visibility as the matched Newtonian kernel, even if an ideal reference can cancel the source-correlated part of the probe noise. The averaged force and noise can still arise from two implementations with different physical communication records.

## 1. State the force model and calibration

Use two binary configurations \(Z_S,Z_P\) for a source and a nearby probe. In angular frequency units write the generator as
\[
 {\cal L}\rho=-ig[Z_SZ_P,\rho]
       -\tfrac12\sum_{j,k=S,P} C_{jk}[Z_j,[Z_k,\rho]],
 \qquad C=\begin{pmatrix}a&d\\d&b\end{pmatrix}\succeq0 .
\tag{1}
\]
Here \(g\) is the reciprocal force coupling once restricted to the two calibrated configuration pairs. The entries of \(C\) are rates of real phase increments, so the individual visibility exponents are \(2at\) and \(2bt\). To measure the source's intrinsic loss in this model, pin the probe in a calibration configuration while leaving its couplings and noise processes in place. Physically removing the probe can change the channel and its noise. The model assumes a time-local, population-preserving generator and no usable quantum communication resource between source and probe. It is an effective description on time scales for which Markovian feedback is justified, not a prescription for spacelike feedback.

The [matched-kernel force bound](near-field-force-noise-limit.md) used the same spatial kernel for the gravitational interaction and diffusion. The [earlier feedback calculation](../2026-09-catalog/artifacts/gravity-feedback-audit/gravity_feedback_audit.md) obtained the uncorrelated noise-product inequality for a particular two-way protocol. Here we analyze the full real \(2\times2\) covariance and distinguish what can be read from the force versus from a feedback current. Classical-channel gravity and the corresponding determinant bound for linear force noise are established topics. [Kafri, Taylor and Milburn](https://arxiv.org/abs/1401.0946). [Miki et al., linear monitoring and feedback](https://arxiv.org/abs/2611.17642).

## 2. The determinant is the exact classical boundary in this model

A local classical implementation means local quantum instruments, classical communication, and local feedback, with no shared entangled resource. Such a channel preserves separability. Starting from \(\lvert+\rangle_S\lvert+\rangle_P\), consider the derivative of the partial transpose at zero time. In the two-dimensional subspace spanned by \(\lvert-+\rangle\) and \(\lvert+-\rangle\), the state is initially zero and its derivative is
\[
 \begin{pmatrix}
 a&-d-ig\\
 -d+ig&b
 \end{pmatrix}.
\]
Here the Hamiltonian contributes the imaginary off-diagonal and the dephasing correlation contributes the real off-diagonal. If the matrix has a negative eigenvalue then an arbitrarily short interval can create entanglement. Thus the local classical model requires
\[
 ab-d^2\ge g^2 .
\tag{2}
\]
The witness is a short-time test. For time-varying Markovian coefficients, apply it on each subinterval allowing a newly prepared product input.

There is a constructive converse. For \(g\ne0\), (2) implies \(a,b>0\). Put
\[
 \lambda=(a/b)^{1/4},\quad U=\lambda Z_S,\quad V=\lambda^{-1} Z_P,\quad
 h=\sqrt{ab},\quad r=d/g .
\]
Both local quantities are monitored in the same convention with \(L_1=\sqrt m\,U\), \(L_2=\sqrt m\,V\), and independent shot noise on their two currents. On a short interval \(dt\) the current for a fixed local eigenvalue is normal with mean \(2L_j\,dt\) and variance \(dt\). Apply the classical current increments as phase rotations using feedback operators
\[
 F_1=(mr U+(g/2)V)/\sqrt m,\qquad
 F_2=((g/2)U+mr V)/\sqrt m .
\tag{3}
\]
Each is a sum of local operations. The local self-feedback terms in (3) permit correlated total phase noise. To verify the channel directly, let \(L_z,F_z\) denote the two-component current and feedback vectors on a joint configuration \(z\). The product of the two Gaussian measurement amplitudes on \(z,z'\) is a Gaussian centered at \((L_z+L_{z'})dt\), times \(\exp[-\|L_z-L_{z'}\|^2dt/2]\). Averaging the feedback phase multiplies this by
\[
 \exp[-\tfrac12\|F_z-F_{z'}\|^2dt-i(F_z-F_{z'})\cdot(L_z+L_{z'})dt].
\]
The cross phase cancels because the feedback coefficients are symmetric in \(U,V\). The remaining diagonal Hamiltonian is \(gUV=gZ_SZ_P\), up to local square terms which are scalars for these binary configurations. The real phase-rate matrix in \(U,V\) is diagonal \(m(1+r^2)+g^2/(4m)\) with off-diagonal \(d\). Choose
\[
 m=\frac{h\pm\sqrt{h^2-d^2-g^2}}{2(1+r^2)} .
\tag{4}
\]
These are positive and meet the required diagonal value \(h\); rescaling back gives exactly \(C\) in (1). The Gaussian calculation gives the exact map for constant coefficients and any interval length, since the measurements and feedback are all diagonal. Time-dependent coefficients can be reproduced by a product of local implementations. For \(g=0\), any positive \(C\) is a shared classical random phase with no force. Thus the small-time obstruction and the construction have the same boundary.

## 3. What a nearby probe can learn about the source

In a source branch calibration \(Z_S=\pm1\), tracing out the hidden Markovian record makes the probe respond to
\[
 dY_P=\pm g(t)\,dt+dB_P,\qquad
 d[B_P,B_P]_t=b(t)\,dt ,
\]
through the phase generator \(Z_P\). This random-unitary representation is exact for the probe's unconditioned channel. It is an information upper bound to give the receiver all of \(Y_P\): arbitrary branch-independent quantum controls, memory and probe readouts produce only a subsequent processing of that waveform. Giving it the full source phase **noise** record \(B_S\) as well is favorable. This is a hypothetical ideally calibrated reference, carrying no signal about the source branch by itself. Joint Gaussian regression leaves probe variance rate \(b_0=b-d^2/a\) for \(a>0\). Exactly zero noise in a remaining direction cannot carry a reciprocal force under (2). At equal priors the Gaussian likelihood bound, with the ideal noise reference, gives
\[
 P_{\rm succ}\le
   \Phi\!\left(\sqrt{\int_0^T\frac{g(t)^2}{b_0(t)}dt}\right)
 \le \Phi\!\left(\sqrt{\int_0^T a(t)dt}\right)
 = \Phi\!\left(\sqrt{-\log V_S/2}\right).
\tag{5}
\]
Here \(V_S=\exp[-2\int a(t)dt]\) is the intrinsic source calibration visibility in the reciprocal setup. Intervals with zero coupling contribute zero. Without the noise reference, use \(b\) instead of \(b_0\), which only tightens the bound. Additional independent losses can reduce the observed visibility, so a measured lower limit on visibility can be used in (5) if no noise record is erased or used in that calibration. With finite exposure, the two Gaussian laws are equivalent for finite histories and cannot furnish an unambiguous branch declaration. At \(V_S\ge0.99\), (5) gives at most \(52.8257\%\) success, even after granting the ideal noise reference. Beating the bound with matched calibrations rejects the reciprocal classical implementation in (1). More general delayed, non-Markovian or nonlinear force models need their own calculation.

## 4. Identical force and noise can leave different physical records

The hypothetical \(B_S\) in the bound carries only phase noise. It differs from a direct observation of the communication current in the explicit implementation. With the source held at \(Z_S=\pm1\), that actual current has drift \(\pm2\sqrt m\,\lambda\) in unit white noise, and a receiver given the raw current can guess the branch with probability \(\Phi(2\lambda\sqrt{mT})\). Whenever (2) is strict and \(g\ne0\), the two roots in (4) are distinct and give different current discrimination with exactly the same force Hamiltonian, local dephasing and correlated noise on the two systems. For example, \(a=b=1,\ d=0.4,\ g=0.3,\ T=1\) in common units gives \(62.1941\%\) and \(87.6795\%\) success from the two source currents. Their force dynamics and available probe-only discrimination are identical. Access to the true communication record therefore matters, even when all ordinary averaged detector dynamics have been calibrated.

Each implementation supplies an explicit measurement-and-feedback process in a lab, with a finite-accuracy source signal and a paid noise cost. Neither the averaged channel nor the existence of a classical implementation identifies an underlying gravitational record or the physical event that selects a single outcome. The model supplies experimental criteria for separating limited force information from an independently readable record.

Run [the numerical check](reciprocal_classical_force_check.py) with Python, NumPy, and SciPy. It verifies 911 cases for the exact feedback maps, entanglement below the boundary, and the source and probe record predictions.
