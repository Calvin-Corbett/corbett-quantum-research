# How often could a classical force have already selected the mass path?

**Result.** At a fixed interaction time, the observed force and dephasing can be reproduced by a local classical communication process with a sharp source measurement on some trials. The same complete unread channel can also be reproduced with the sharp step omitted. For a two-path source and probe at a controlled-\(Z\) phase, a measured source visibility \(u\) and probe visibility \(v\) give an exact maximum sharp-step fraction \(1-u(1+v)\) under the model below. If the probe retains its calibrated conditional phase and visibility even on the sharp trials, the maximum drops to \(1-u(1+v)/(1-v)\) for \(v<1\). This quantifies what an additional measurement of the hit-conditioned probe buys.

## 1. A finite force pulse has a different test from an instantaneous law

Use a source \(A\) and probe \(B\) with two stationary mass configurations each. Their force Hamiltonian in angular-frequency units is \(gZ_AZ_B\). Let \(a,b,d\) be the two local dephasing rates and their correlation in the [reciprocal force model](reciprocal-classical-force-readout.md), with \(a,b\ge0\) and \(ab\ge d^2\). Let the fixed interval last \(T\). Remove any calibrated one-system phases. Define
\[
u=e^{-2aT},\quad v=e^{-2bT},\quad w_\pm=uv\,e^{\mp4dT},\quad \varphi=2gT.
\]
Here \(u,v\) are the single-system visibilities when the other system is pinned. The two correlated visibilities \(w_\pm\) connect \(00\) to \(11\) and \(01\) to \(10\), respectively. The channel acts on each density-matrix entry by multiplying it by a factor from a matrix \(G\):
\[
G=\begin{pmatrix}
1&v e^{-i\varphi}&u e^{-i\varphi}&w_+\\
v e^{i\varphi}&1&w_-&u e^{i\varphi}\\
u e^{i\varphi}&w_-&1&v e^{i\varphi}\\
w_+&u e^{-i\varphi}&v e^{-i\varphi}&1
\end{pmatrix}.
\]
The same matrix divided by four is the output state when both inputs are equal coherent superpositions. In this population-preserving model it determines the whole unread channel. Positivity of \(G\) is complete positivity of that map. A separable operation on source and probe has a separable \(G/4\), and conversely a separable decomposition of \(G/4\) gives a sum of product diagonal Kraus maps. The latter does not by itself supply a protocol of local operations and classical communication.

For two qubits, separability of \(G/4\) is decided by positivity of its partial transpose. In the simultaneous bit-flip even and odd sectors the unnormalized partial transpose has two blocks
\[
B_\pm=\begin{pmatrix}
1\pm w_- & ve^{i\varphi}\pm ue^{-i\varphi}\\
ve^{-i\varphi}\pm ue^{i\varphi} & 1\pm w_+
\end{pmatrix}.
\]
The positive-sector determinant is automatically nonnegative. The negative-sector determinant yields the exact finite-time criterion for a separable operation:
\[
\boxed{\sinh(2aT)\sinh(2bT)
\ \ge\ \sinh^2(2dT)+\sin^2(2gT).}
\tag{1}
\]
It reduces to \(ab-d^2\ge g^2\) at leading order near \(T=0\), as in the [Markovian classical force test](reciprocal-classical-force-readout.md). A channel at one later duration can satisfy (1) even when the earlier, shorter evolution could entangle the two systems. For example, at \(gT=\pi/4\) with \(a=b=0.6g\) and \(d=0\), the finite-time criterion passes and the short-time determinant test fails. Resolving the shorter evolution is essential to deciding whether the pulse arose from an ongoing classical interaction. [Peres, partial transpose](https://arxiv.org/abs/quant-ph/9604005). [Horodecki et al., the two-qubit converse](https://arxiv.org/abs/quant-ph/9605038). [Kafri, Taylor and Milburn, continuous classical-channel gravity](https://arxiv.org/abs/1401.0946).

## 2. A constructive classical protocol at the controlled phase

Specialize to \(gT=\pi/4\) and \(d=0\). The unitary \(U=\exp(-i\pi Z_AZ_B/4)\) is locally equivalent to controlled-\(Z\) and is a Clifford gate. With noise included, the unread map is this phase gate followed by ordinary random local \(Z\) flips. The condition for \(G/4\) to be separable now simplifies to \(u+v+uv\le1\). At this phase there is also a converse for implementability by classical communication. It applies to any mixture of \(Z_A,Z_B\) phase flips after \(U\), including correlated flips.

Embed each site's \(|a\rangle\) isometrically into a local pair \(|a,a\rangle\). Under the two embeddings, \(G/4\) becomes the Choi state of the two-site channel, with each site holding its own two qubits. When \(G/4\) is separable, shared classical randomness suffices to sample and prepare this resource locally. The two sites then teleport their inputs using their local halves of the resource and exchange the classical Bell outcomes. Given any input Pauli correction \(P_A\otimes P_B\), the required correction on the outputs is its conjugate by \(U\). The Clifford property makes this a product of local Pauli corrections. The random local \(Z\) channel is Pauli covariant, so its presence does not change the correction. This constructs the full unread channel by local operations and classical communication after the messages arrive. It works with inputs entangled with an external reference. The argument concerns the fixed-duration channel and requires physically available local ancillas and communication. [Gottesman and Chuang, gate teleportation](https://arxiv.org/abs/quant-ph/9908010).

## 3. Put a sharp selection inside the classical protocol

Consider an actual local instrument with a flagged branch of probability \(q\), constant across the calibrated mass configurations, that first measures \(A\) projectively. The result is stored and can be used to control \(B\). The branch with no flag is also required to use local operations and classical communication. Both branches preserve the calibrated mass populations. The flag is ignored when defining the observed unread channel. The same upper bound applies to the balanced-input event fraction if the original flag probabilities depended on the local configuration and the candidate class is closed under shared random relabeling.

The hit branch loses all coherence between the two \(A\) paths. Within either fixed path it can give \(B\) a different visibility than the average one. One can average the proposed instrument with simultaneous flips of the two labels. One can also average with its complex conjugate followed by \(Z_AZ_B\) conjugation of the coefficient matrix. Both transformations preserve the target \(G\), product implementability and the hit fraction. After this symmetrization, the hit-branch probe coherence has the target phase convention with a real coefficient \(h\in[-1,1]\), opposite imaginary phases on the two paths, and no coherence across \(A\). If the hit fraction originally depended on configuration, averaging this way gives the common probability equal to its balanced average. Both the quantum map and its coarse-graining over any randomization used by the apparatus are included in the calculation.

After subtracting the hit subchannel, write \(r=1-q\) for the remaining diagonal weight and \(y=v-qh\) for the remaining coefficient on the probe's single-path coherence. The source coefficient and the two double-flip coefficients are unchanged at \(u\) and \(uv\). The residual and its partial transpose each have two blocks with diagonal entries \(r\pm uv\). Across the two positivity tests the magnitudes on the off-diagonal include both \(|y+u|\) and \(|y-u|\) in the smaller-diagonal sector. Hence the residual is positive and separable exactly when
\[
1-q-uv\ \ge\ u+|v-qh|.
\tag{2}
\]
For any admissible \(q,h\), a local implementation exists. The normalized residual is the same Clifford gate followed by correlated local \(Z\) noise. Undoing the ideal phase on its coefficient matrix gives a real matrix that depends only on the bitwise difference of the two configurations. Its four Walsh eigenvalues, divided by four, give the probabilities of the four possible local \(Z\) errors. Its positivity and separability then give the implementation in section 2. The hit subchannel itself is produced by the actual projective measurement, followed by the phase rotation on \(B\) conditioned on the recorded label and the chosen probe dephasing.

For a free hit-conditioned probe response, the smallest possible \(|v-qh|\) is \(\max(v-q,0)\). In the classical region \(u+v+uv\le1\), the largest \(q\) is
\[
q_{\rm max}=1-u(1+v).
\tag{3}
\]
This is attained with \(h=v/q_{\rm max}\) when \(q_{\rm max}>0\). The probe has zero single-path coherence in the no-hit branch at that maximum. A preselected classical coin starts either the marked projective protocol or the residual classical protocol, making the event fraction explicit. With \(q=0\), the whole channel is instead reproduced by the classical protocol of section 2, with no flagged sharp source projection before the force. Both implementations give the same final unread channel.

If the mark is claimed to leave the probe with its calibrated \(v\) and phase conditioned on the pinned source path, set \(h=v\) in (2). For \(v<1\) this gives the smaller attainable maximum
\[
q_{\rm calibrated}=1-\frac{u(1+v)}{1-v}.
\tag{4}
\]
At \(v=1\) the classical condition requires \(u=0\), and a sharp local source measurement on every trial can implement the channel. If the proposed flag reports exact projections of *both* masses, all off-diagonals in that branch vanish. The largest simultaneous hit fraction is then \(q_{\rm joint}=1-u-v-uv\), by subtracting \(q_{\rm joint}\) from all diagonal entries and applying the same positivity tests.

For example, with \(u=v=0.40\), an apparatus reproducing the same unread phase and all three coherences can include a sharp source event on as many as **44%** of trials. At that maximum the marked probe visibility is \(0.9091\). If marked trials instead have the calibrated probe visibility and phase, at most **6.67%** of runs can contain that sharp source event. At most **4%** can contain a single flag declaring both exact mass paths. These fractions follow from calculated channel bounds and constructive examples.

## 4. Measure separately what the force does on the reported-hit runs

Pin each source path in turn and measure both probe phase quadratures with the proposed hit archive open. Measure the hit fraction, and separately reconstruct the probe coherence on hit and no-hit runs. Then prepare coherent inputs, with a protected reference if available, and verify that a reported hit removes source coherence and reports the correct label on pinned calibrations. Measure the full unread \(G\) with the archive ignored. This tests the assumptions needed to use (2) and discriminates between the explicit processes in section 3, even when they share the whole average channel. A borrowed quantum link or entangled resource between the two masses changes the classical-channel premise.

The experiment can first be implemented as an engineered two-qubit communication and feedback circuit. Applying the same inference to gravity would require a calibrated gravitational conditional phase and a physically accessible hit archive. A valid classical simulation supplies a candidate sequence of operations and an observable limitation on a sharp outcome event. It leaves open the physical origin of the first actual record in a gravitational or ordinary detector.

### Reproduction

Run python finite_force_selection_check.py with NumPy. The checker compares (1) with direct partial-transpose spectra for 320 noise maps, checks both sides of the three optimum boundaries on 192 calibrated channels, and verifies 576 pairs of local Bell outcomes and correction operations on the full and marked channels.
