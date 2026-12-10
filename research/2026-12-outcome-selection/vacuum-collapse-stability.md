# How much must a local outcome law disturb the vacuum?

**Result.** An exact vacuum-preserving local instrument on standard quantum fields acts as the identity, with state-independent outcome probabilities, in the interaction picture. A quantitative version relates the candidate law's observable loss of detector coherence to a minimum probability of exciting the vacuum. An exactly solvable two-mode model gives the minimum energy cost of a sharp local record under number-conserving readout. The result includes a matched-energy phase measurement that leaves the detector alternatives unresolved.

## Test the proposed dynamics on two inputs

Take a bounded spacetime region \(O\) and factor out the known deterministic evolution. Model an additional stochastic law by an unread completely positive trace-preserving channel with Kraus operators \(K_j\in{\cal A}(O)\). The index can collect both the recorded events and any unobserved outcomes; sums can be replaced by integrals. The instrument is fixed on the field and any initially independent apparatus can be included in the channel. Compare two preparations:

- On the vacuum \(\Omega\), let \(q=1-\sum_j|\langle\Omega|K_j|\Omega\rangle|^2\) be the probability of finding a state orthogonal to the vacuum.
- On a detector probe in a pure state \(\Psi\), possibly entangled with a protected reference, let \(F=\sum_j|\langle\Psi|(K_j\otimes I)|\Psi\rangle|^2\) be the return fidelity with the undisturbed state after the same interval.

If \(q=0\), every \(K_j\Omega\) is proportional to \(\Omega\), because the vacuum output is pure. Then \((K_j-\langle K_j\rangle_\Omega I)\Omega=0\). The vacuum is separating for a bounded-region algebra, so every \(K_j\) is scalar. This is the local-Kraus version of the obstruction in Myrvold's relativistic Markovian collapse result. To quantify approximate stability in the same setting, the calculation below compares measurable return fidelity with the vacuum excitation probability. [Myrvold, relativistic Markovian collapse](https://doi.org/10.1103/PhysRevA.96.062116)

A candidate may instead introduce a new field or a state- or geometry-dependent rule. Its physical premises and operational record need to be specified. Bedingham gives an example with an additional field, and Muciño et al. discuss state-dependent smearing as a possible way outside the state-independent assumptions. The tradeoff here applies whenever the two preparations are governed by one fixed local instrument. [Bedingham](https://arxiv.org/abs/1003.2774) [Muciño et al., sections 6.2–6.4](https://arxiv.org/abs/2608.26474)

## A quantitative constraint

For \(q<1\), normalize the vector of vacuum amplitudes as
\[
c_j=\frac{\langle\Omega|K_j|\Omega\rangle}{\sqrt{1-q}},
\qquad
A=\sum_j c_j^*K_j,\qquad
M=\tfrac12(I-\operatorname{Re} A).
\]
Here \(\operatorname{Re} A=(A+A^\dagger)/2\). Since the \(K_j\) form an isometry to the field and its record space, projecting that isometry onto the normalized vector \(c\) makes \(A\) a contraction. Hence \(M\) is a local effect. Its vacuum probability is \(y=(1-\sqrt{1-q})/2\). Its probability \(x\) on \(\Psi\) is at least \(x_F=(1-\sqrt F)/2\) by Cauchy–Schwarz applied to the return amplitudes of the \(K_j\). The effect is a proof device derived from the proposed channel. Calibration of \(q\) and \(F\) need not implement it.

Let \(D\) upper-bound the relative entropy of the probe's local state with respect to the vacuum restriction. This entropy is computed after ignoring the protected reference. For \(q<1-F\), \(y<x_F\le x\), so data processing and monotonicity of binary divergence above \(y\) give
\[
\boxed{D\ \ge\
d_{\rm bin}\!\left(\frac{1-\sqrt F}{2}\,\middle\|\,\frac{1-\sqrt{1-q}}{2}\right).}
\]
If \(q\ge1-F\) the vacuum disturbance is already at least the measured return loss. A simpler lower bound that applies in both cases follows from Pinsker's inequality,
\[
q\ \ge\ \max\{0,1-(\sqrt F+\sqrt{2D})^2\}.
\]
At a fixed \(F<1\) and finite \(D\), the binary divergence gives a strictly positive lower bound on \(q\). For \(F=1/2\) and \(D\le0.001\) nats it gives \(q\ge0.45568\). For the same return fidelity and \(D\le0.1\) nats it still gives \(q\ge0.14072\). These examples use dimensionless probabilities for one interval.

A protected detector record provides a way to constrain \(F\). If the two ideal alternatives have equal initial weights and orthogonal partner states in the reference and a candidate selects either one sharply on a fraction \(f\), the resulting mixture has return fidelity at most \(1-f/2\). This assumes no later operation acts jointly on the detector and the protected reference. The preparation can be calibrated using relative entropy. For coherent excitations localized with their receiver, the [opposite-wedge bound](local-field-dark-port.md) supplies \(D\) from the wave energy, momentum and enclosing region. If the reference-tagged preparation leaves a mixture on the field, convexity bounds \(D\) by the average of the separate branch budgets.

When the vacuum is the unique ground state of a Hamiltonian with gap \(\Delta\), the deposited mean energy is at least \(\Delta q\). The probability \(q\) remains an independent restriction for a gapless field. A particle-energy gap cannot be assumed for free gravitational radiation. The inequality concerns an experimentally different input from the fired detector. In a test of a candidate law, apply the same proposed activation and duration to the prepared probe and vacuum control.

## Exact energy cost in a two-mode vacuum

Consider two oscillator modes \(A,B\) with accessible collapse operators acting on \(A\) alone. Prepare the two-mode squeezed vacuum
\[
|\Omega_z\rangle=\sqrt{1-z}\sum_{j\ge0}z^{j/2}|j,j\rangle,\quad 0<z<1 .
\]
The local occupation distribution is geometric and has full support. Define the positive reference Hamiltonian \(H_\Omega=\hbar\omega(b_A^\dagger b_A+b_B^\dagger b_B)\), with \(b_A=(a_A-\sqrt z\,a_B^\dagger)/\sqrt{1-z}\) and the symmetric expression for \(b_B\). Its ground state is \(\Omega_z\). This is a finite-mode laboratory model of a vacuum entangled across an accessible and inaccessible division. Two-mode squeezed representations also occur for free fields in wedge calculations. [Su et al., accelerated two-mode fields](https://doi.org/10.1103/PhysRevX.9.011007)

Require the operation to preserve every local occupation eigenstate. Its isometry has the form \(|j\rangle\mapsto|j\rangle|v_j\rangle\), with each \(v_j\) a normalized record-state vector. Set \(\Gamma_{j,j'}=\langle v_{j'}|v_j\rangle\). Local occupation probabilities, including those of the vacuum control, stay fixed. Nonetheless the term \(a_Aa_B+a_A^\dagger a_B^\dagger\) in \(H_\Omega\) changes. The mean excitation energy of the vacuum after this operation is
\[
\Delta E_\Omega=4\hbar\omega\sum_{j\ge1} jz^j
     \bigl(1-\operatorname{Re}\Gamma_{j,j-1}\bigr).
\]
Indeed the \(j-1,j\) coherence of the coupled pair contributes \(j(1-z)z^{j-1/2}\) to the vacuum expectation of \(a_Aa_B\), and the isometry multiplies it by a record overlap. Measuring the two ordinary oscillator populations alone misses this energy. Undoing the original squeeze and then counting excitations measures \(H_\Omega\).

A sharp record distinguishing occupations \(m<n\) requires \(v_m\perp v_n\). For adjacent alternatives \(n=m+1\), the corresponding link in the sum must lose all its coherence. A threshold measurement with one common record for \(j\le m\) and the orthogonal record for \(j\ge m+1\) attains the exact minimum
\[
\Delta E_{\min}=4\hbar\omega(m+1)z^{m+1}.
\]
The associated vacuum excitation probability is \(2z^{m+1}(1-z^{m+1})\). This cost is small when the law responds only to a high-occupation sector, and it is positive at every finite threshold for \(z>0\).

For separated alternatives there is a lower-energy interpolation. With \(w_j=jz^j\) for \(m<j\le n\), the minimum is
\[
4\hbar\omega\min_{\theta_j\ge0,\ \sum\theta_j=\pi/2}
  \sum_{m<j\le n} w_j(1-\cos\theta_j).
\]
For any physical receiver, \(\theta_j=\arccos(\operatorname{Re}\langle v_{j-1}|v_j\rangle)\) is the angle in the real Hilbert space of its record. The triangle inequality bounds the sum below by \(\pi/2\). Restricting the sum to \(\pi/2\) can only lower the cost, and a single great-circle arc realizes the restriction. Choose vectors \(v_j=\cos\alpha_j|0\rangle+\sin\alpha_j|1\rangle\) with \(\alpha_j-\alpha_{j-1}=\theta_j\); hold the vector constant outside the marked interval. The optimizer has \(w_j\sin\theta_j=\lambda\), with \(\lambda\) chosen to make the angles sum to \(\pi/2\). The same proof works for a target record overlap at most \(s\in[0,1]\) by replacing \(\pi/2\) with \(\arccos s\). At \(z=0.5\) the sharp cost is \(1.5\,\hbar\omega\) for levels \(2,3\) and \(0.202766\,\hbar\omega\) for levels \(2,6\).

## How to distinguish a record from the heat it produces

The optimal oscillator coupling rotates one record qubit by an angle set by the number in mode \(A\). After the coupling, measuring the qubit in \(|0\rangle,|1\rangle\) makes an exact choice on the two endpoint occupations. Measuring it in the basis \((|0\rangle\pm i|1\rangle)/\sqrt2\) gives a uniformly random sign and the conditional phase factors \(e^{\mp i\alpha_j}\) on the oscillator states. That basis preserves the occupation probabilities on every conditional run. Both readouts produce the same unread field channel and the same vacuum excitation energy. The choice of measurement can be delayed until after the coupling. In a cavity experiment, calibrate the local rotations on number states, interleave squeezed vacuum preparations and protected superpositions of levels \(m,n\), and measure both the inverse-squeeze energy and the conditional oscillator coherence. Conditional phases are corrected in the analysis. Related microwave experiments have demonstrated number-selective cavity control and entangled two-mode preparations. [Heeres et al.](https://doi.org/10.1103/PhysRevLett.115.137002) [Wang et al.](https://doi.org/10.1126/science.aaf2941)

The [reproduction](vacuum_collapse_stability_check.py) checks 160 reference-protected channel cases and 100 two-mode energy cases against the independent Hamiltonian expectation and constrained optimization. These calculations give an operational vacuum constraint and an attainable model control. The instrument used by a natural collapse law remains to be identified. The proposed control remains unrun.
