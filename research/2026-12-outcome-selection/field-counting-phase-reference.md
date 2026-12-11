# Can a field count finish an exact detector record?

**Result.** A quantum field with the same unread dephasing as the additive mass-density model can produce a complete two-bit record in two steps. One field count identifies whether the bits agree. A second count, made by interfering the remaining field with a phase reference, gives the exact pattern. The receiver attains the leading short-time bound on the average completion probability. A number-preserving receiver with phase-invariant resources can never finish this record through field counts alone, because both remaining patterns have exactly the same count statistics.

## An explicit continuous field

Take two stable latch bits and the equal-local-strength matrix \(K=k\begin{pmatrix}1&r\\r&1\end{pmatrix}\) of the [additive detector calculation](additive-gravity-detector-records.md), with \(k>0\) and \(|r|<1\). In a coherent quantum dilation, a latch pattern \(s=(s_1,s_2)\) displaces the outgoing fields during \(dt\) by \((s_1v_1+s_2v_2)\sqrt{dt}\), where the two real field vectors satisfy \(v_i\cdot v_j=K_{ij}\). Consequently the field overlap for \(s,s'\) at time \(t\) is \(B_{ss'}(t)=\exp[-t(s-s')^{\mathsf T}K(s-s')/2]\), the same unread dephasing as the mass-density channel. A coherent dilation is an additional physical hypothesis. A classical white potential with the same channel need not supply any of these quantum output modes.

Since \(\|v_1\|=\|v_2\|\), the sum and difference of the vectors are orthogonal. In those output modes the four field vectors, in order \(++,--,+-,-+\), are
\[
(\sqrt{\lambda_+},0),\quad(-\sqrt{\lambda_+},0),\quad
(0,\sqrt{\lambda_-}),\quad(0,-\sqrt{\lambda_-}),
\qquad \lambda_\pm=2k(1\pm r).
\]
The active mode identifies parity \(q=s_1s_2\). Its amplitude sign identifies \(s_1\), and with \(q\) this gives \(s_2\).

Direct count both outgoing modes until one clicks. The other parity is in exact vacuum in the clicked mode, so this is an exact parity mark. Its arrival conditioned on parity \(q\) has rate \(\lambda_q\). The operator within the surviving pair is proportional to a diagonal sign. The count leaves the relative probabilities inside the pair intact. This stage is the same mode-identification principle used for unambiguous pulse-position readout. Passive optics with displacements and photon counting are established methods for unambiguous coherent-state discrimination. [Sidhu et al.](https://arxiv.org/abs/2109.00008) [Experimental binary receiver](https://doi.org/10.1038/s41534-022-00595-3)

## Why a second raw count cannot finish the job

For the two remaining patterns the full field histories differ by the global phase flip \(e^{i\pi N}\). Every measurement obtained by number-preserving signal and ancilla operations, number counting, and feedforward from earlier counts is invariant under a global number rotation if the ancilla state is invariant. A passive interferometer with vacuum ports is one example. This is true for an entire adaptive record since each outcome operation is covariant and later settings are functions of that record. It follows that every full count record has the same probability on the \(s\) and \(-s\) inputs. The symmetry also gives sign blindness for any receiver whose effects commute with global parity and whose ancillary state is parity invariant. A mixed or pure fixed photon number supplies no sign reference. [Bartlett, Rudolph and Spekkens, reference frames and superselection](https://doi.org/10.1103/RevModPhys.79.555)

After the parity count, mix the still-arriving field with a mode-matched coherent reference of flux \(R\) and known relative phase. Two possible sign fields at the next stage have amplitudes \(\pm\sqrt{\lambda_q}\) per square root second. Two interferometer outputs can be chosen with amplitudes
\[
\sqrt{\frac{\min(\lambda_q,R)}{2}}(s_1+1),\qquad
\sqrt{\frac{\min(\lambda_q,R)}{2}}(1-s_1).
\]
Vacuum inputs and an unused excess port complete the transformation to a passive isometry. Exactly one of the two sign channels is active. Its first registered count completes the pattern, at rate \(b_q=2\min(\lambda_q,R)\). Both sign hypotheses have the same no-count probability at this stage. Switching is local to the receiver and depends only on the already recorded parity. Displaced counting and fast feedback have been demonstrated for binary photonic signals. [DiMario and Becerra](https://doi.org/10.1038/s41534-022-00595-3)

With ideal detectors and instantaneous switching, the full record time conditioned on a pattern of parity \(q\) is the sum of independent exponentials of rates \(\lambda_q,b_q\). For \(b_q\ne\lambda_q\) its distribution function is
\[
P_q(T)=1-\frac{b_q e^{-\lambda_q T}-\lambda_q e^{-b_q T}}{b_q-\lambda_q}.
\]
At equality the expression is \(1-(1+\lambda_q T)e^{-\lambda_q T}\), and at \(b_q=0\) it is zero. Each conclusive wavefunction update is supported on one exact pattern. If the two rates are positive in both parities and the feed is maintained, every pattern is read eventually and the eventual frequencies are the original Born weights. At a finite deadline the completed sample may favor the faster parity.

For \(R\ge\max_q\lambda_q\), \(P_q(T)=(1-e^{-\lambda_q T})^2\). On the balanced four-pattern state the leading term is
\[
\frac{P_+(T)+P_-(T)}2=4k^2(1+r^2)T^2+O(T^3).
\]
This reaches the leading finite-deadline optimum of the previous calculation with a causal receiver that measures successive counts. The equality applies to the leading average probability. At \(k=0.5\,\mathrm{s}^{-1},\, r=0.5,\, T=1\,\mathrm s\), an abundant reference gives a completed fraction \(0.37917\), while the fixed-deadline channel admits the equal-success value \(0.45608\) with a more general measurement. The corresponding fraction with \(R=0.2\,\mathrm{s}^{-1}\) in this receiver is \(0.12079\). At \(|r|=1\) one parity has no field and this process can never identify its two patterns.

## How much reference the sign measurement needs

Once parity is known, a finite coherent signal pulse of photon number mean \(S\) and a coherent reference of mean \(J\) have two possible joint states with amplitudes \((\pm\sqrt S,\sqrt J)\). The pair can have a wholly unknown common optical phase. After averaging this phase, the total photon number \(m\) has Poisson weights of mean \(S+J\). In each number sector the two normalized states are \(m\)-photon excitations of two single-particle mode vectors with overlap \((J-S)/(S+J)\). Optimal equal-prior unambiguous success in that sector is one minus the absolute overlap to the \(m\)th power. The Poisson sum gives the optimum over measurements that respect the phase symmetry,
\[
P_{\rm sign}=1-e^{-2\min(S,J)}.
\]
The same pair of nulling outputs attains it. The relative phase must be prepared and preserved. Independent phase randomization of the reference gives identical joint density operators under the two sign hypotheses even with the same signal and reference photon number distributions.

A stored coherent reference with mean \(J\) can be routed only after the first count and emitted at rate \(\lambda_q\) until its available pulse is used. Given parity was determined at time \(u<T\), the optimum sign success with the subsequent field segment is \(1-e^{-2\min(J,\lambda_q(T-u))}\). Integrating over the first count gives
\[
P_q(T)=
\begin{cases}
(1-e^{-\lambda_q T})^2,& \lambda_q T\le J,\\
1-e^{-2J}-2e^{-\lambda_q T}(1-e^{-J}),& \lambda_q T>J .
\end{cases}
\]
Here the reference phase persists while waiting for the first count. A finite stored coherent reference leaves a probability \(e^{-2J}\) of an unfinished sign even with arbitrarily long subsequent exposure. A mean of at least \(2.303\) phase-locked reference quanta is needed for \(99\%\) sign success with coherent resources, along with the same minimum mean in the measured signal.

Other reference states can change this number. A pure reference with number probabilities \(q_j\) and a stable phase relation to the signal gives an overlap numerator in total-number sector \(m\) of \(\sum_{j=0}^m q_j(-1)^{m-j}\Pr_S(m-j)\), where \(\Pr_S\) is the Poisson law of the signal. Summing the absolute values gives the optimum failure probability with general number-preserving measurements. It is at least \(|\sum_j(-1)^j q_j|\) and at least \(e^{-2S}\), by taking the alternating and ordinary sums, respectively. In particular success is at most \(2J\) for any such reference with mean \(J\le1/2\). A phase-coherent superposition of the vacuum and one photon with equal weights has failure \(\Pr_S(\lfloor S\rfloor)\). This follows because the overlap sum reduces to \(\mathbb E|1-N/S|/2\) for \(N\sim\operatorname{Poisson}(S)\). Its sign success tends to one as \(S\) increases. That optimal measurement may require processing of entire fixed-number sectors, beyond the passive coherent receiver above.

## A test of when the complete record exists

The proposed field test can be implemented first with controllable coherent output modes. The ingredients are a register that leaves latches unchanged while only writing their amplitudes into the output field, optical or microwave mixing, and photon detection. A longitudinal qubit-oscillator coupling is one way to give a qubit-state-dependent coherent output. The particular two-mode circuit and its switched readout are a proposed experiment. [Didier, Bourassa and Blais](https://arxiv.org/abs/1504.04002)

Entangle the four latch patterns with a protected reference register and accept on a true parity count. Choose whether to introduce the phase-locked reference only after that first count, so the parity statistics and the interaction on the latches are fixed. In the control keep counting in the sign-blind parity basis. A known count number \(m\) changes the relative phase inside that parity pair by \((-1)^m\). Correct this phase in the analysis after the output pulse ends. With uniform monitored efficiency \(\eta\) and no other leakage, the lost coherent modes leave a phase-corrected Bell fidelity
\[
F_q=\tfrac12(1+e^{-2(1-\eta)\lambda_q T})
\]
in the selected parity sector and its two-dimensional reference. This follows from tracing the two lost fields with amplitudes \(\pm\sqrt{(1-\eta)\lambda_q T}\). A compulsory sharp sign selection at or before the parity count would instead leave the latch-reference state separable within the pair. Measurements of the outgoing fields and local phase corrections could then give at most \(F_q=1/2\). In the other control, introduce the reference and verify the predicted exact sign records and their delay distribution. Loss, mode mismatch, dark counts and residual fields can be calibrated on the fixed latch preparations. This is a test of a claimed early complete selection, with the same field generation before the choice of receiver.

The calculation identifies what the proposed gravity process would need to supply physically. In this realization it needs coherent output modes, a relative phase standard, and a way of converting their interference into permanent counts. The Diósi–Penrose averaged noise law supplies the pattern overlaps. Those overlaps also permit phase-only histories and parity-only count histories. The [reproduction](field_counting_reference_check.py) verifies the interferometer, fixed-number overlaps, causal timing, stored-reference version, and protected coherence controls. The required output receiver remains to be established in gravity.

A [finite-region analysis](local-field-dark-port.md) gives the error bound when the receiver couples only to a bounded region of a relativistic field. A pure mode and a strictly local field interval have different dark-count limits.
