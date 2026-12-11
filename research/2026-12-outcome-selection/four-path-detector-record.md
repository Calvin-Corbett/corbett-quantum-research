# Can four paths tell phase noise from a detector making a choice?

Four paths coupled to one two-level detector give a phase pattern that no classical random phase can reproduce, even though undoing the detector interaction restores all four paths. The same pattern bounds how often an unobserved event could already have sharply reduced the system to one or two paths. The detector readout can be postponed throughout this test.

## 1. A two-level detector that leaves a four-path pattern

Label the paths \(j=0,1,2,3\) and initialize the detector in \(|0\rangle\). Use the path-controlled interaction \(U=\sum_j|j\rangle\langle j|\otimes U_j\) to prepare \(U_j|0\rangle=|e_j\rangle\) in the detector. Choose

\[
|e_0\rangle=|0\rangle,\qquad
|e_{j+1}\rangle=\frac{1}{\sqrt3}|0\rangle+\sqrt{\frac23}e^{2\pi ij/3}|1\rangle
\quad (j=0,1,2).
\]

The detector states have tetrahedral Bloch vectors and satisfy \(\sum_j|e_j\rangle\langle e_j|=2I\). The unread detector produces the coherence matrix \(C_{jk}=\langle e_k|e_j\rangle\), so the reduced channel multiplies each \(\rho_{jk}\) by \(C_{jk}\). The matrix has unit diagonal, off-diagonal moduli \(1/\sqrt3\), and eigenvalues 2, 2, 0, 0. Let \(P=C/2\). Starting from the equally weighted state \(|+_4\rangle=\sum_j|j\rangle/2\) gives the reduced state \(C/4\), which has score \(s=\operatorname{Tr}(P\rho)=1\).

The tetrahedral dephasing channel itself is known. Kayser, Luoma and Strunz studied its geometry and numerically investigated mixing it with complete dephasing. Buscemi, Chiribella and D'Ariano established that every population-preserving dephasing channel in dimensions two and three is a mixture of reversible phase rotations. The four-path example is the first dimension in which the single-time witness below can separate those descriptions. [Tetrahedral dephasing](https://doi.org/10.1103/PhysRevA.92.052117), [Environment-assisted recovery and low-dimensional dephasing](https://arxiv.org/abs/quant-ph/0611070).

## 2. The sharp score for classical phases

A random phase field applies a unit-modulus vector \(z_j=e^{i\phi_j}\) in each realization and averages \(zz^\dagger\) over its distribution. It allows arbitrary joint phase statistics. Write \(P=VV^\dagger/2\) where the rows of \(V\) hold the detector amplitudes. Maximizing over \(z\) and taking the dual norm of \(V^\dagger z\) gives

\[
\max_{|z_j|=1}\frac{z^\dagger Pz}{4}
=\frac18\max_{\|u\|=1}\Big(\sum_j |\langle u|e_j\rangle|\Big)^2
=\frac{2+\sqrt3}{4}.
\]

For the final equality, put \(p_j=|\langle u|e_j\rangle|^2\). Tetrahedral geometry fixes \(\sum_jp_j=2\) and \(\sum_jp_j^2=4/3\). The maximum of \(\sum_j\sqrt{p_j}\) occurs with entries \((1,1/3,1/3,1/3)\), up to permutation. On the boundary the moment constraints force this pattern or \((0,2/3,2/3,2/3)\). At any interior stationary point \(1/(2\sqrt{p_j})\) must equal an affine function of \(p_j\). Strict convexity allows at most two distinct entries. A one-plus-three split again requires a boundary entry. A two-plus-two split gives \((1\pm1/\sqrt3)/2\), twice each, and a sum of square roots strictly below \(1+\sqrt3\). The maximum is realized by choosing \(u=e_j\).

The bound \(s\le 0.933013\) is attainable. On the symmetric noisy family \(C_\nu=\nu C+(1-\nu)I\) the score is \((1+\nu)/2\). The family is exactly a classical phase mixture when \(\nu\le\sqrt3/2\), for \(0\le\nu\le1\). At equality take the four columns of \(Z=\sqrt3 C+(1-\sqrt3)I\) with equal probabilities. They are phase vectors and \(ZZ^\dagger/4=C_{\sqrt3/2}\). Mix with independent uniform phases to reach all smaller \(\nu\).

The exact diamond norm distance of the ideal channel from this set is \(1-\sqrt3/2\), using the convention without a factor of one-half. The projector test on the equal path input gives a trace norm lower bound of twice the score gap. The nearest point above attains that bound because the Schur multiplier of \(C-I\) is half the difference of the channels of \(C\) and \(2I-C\), each positive with unit diagonal, so its diamond norm is at most 1. The equal path input attains 1 for that multiplier.

## 3. What would an actual early choice cost?

Assume the tested interval preserves path populations, and that the proposed selection events can be represented by completely positive branches of an instrument. Operations before the score are path preserving. Every Kraus operator for the unread path-preserving channel must then be diagonal. Indeed a path input gives no probability on another path, and this probability is a sum of nonnegative squared Kraus entries. Write the diagonal of each Kraus operator as a vector \(v\). Its contribution to the equal-input density matrix is \(vv^\dagger/4\) and its weight is \(\|v\|^2/4\). An event that leaves only a set \(S\) of possible paths has \(v\) supported on \(S\) for every Kraus vector in that event.

For support on a single path, at least half of the event weight lands in \(I-P\). For support on two paths, the smallest such fraction is \(d_2=(1-1/\sqrt3)/2\), since every two-path principal submatrix of \(P\) has largest eigenvalue \((1+1/\sqrt3)/2\). All other events contribute nonnegative weight in \(I-P\). Consequently, with fractions evaluated on the equal path input,

\[
f_1\le \min\{1,2(1-s)\},\qquad
f_{\le2}\le \min\{1,2(1-s)/(1-1/\sqrt3)\}.
\]

These bounds need only the observed score, even for nonsymmetric noise. On \(C_\nu\), they are sharp. Full dephasing \(I\) can be made entirely of sharp path projections. The channel \(C_{1/\sqrt3}\) can be made entirely of two-path events. Use the normalized vectors \((e^{i\arg C_{jk}}|j\rangle+|k\rangle)/\sqrt2\) on the six unordered pairs, with weight \(2/3\) in the coherence matrix for each outer product. Their diagonals sum to 1 and their off-diagonal entries are \(C_{jk}/\sqrt3\). Mixing with the ideal channel attains the upper bounds above those visibility thresholds. Mixing the two-path construction with \(I\) attains a two-or-fewer-path fraction of 1 below its threshold. At the illustrative \(\nu=0.96\), sharp single-path events can account for at most 4% of runs, and two-or-fewer-path events can account for at most 9.46%.

The test also accommodates finite resolution. Suppose a flagged event leaves probability at least \(1-\epsilon\) in its reported set of \(k\) paths. Replace \(d_k\) in \(f_{\le k}\le (1-s)/d_k\) by

\[
\left[\sqrt{d_k(1-\epsilon)}-\sqrt{(1-d_k)\epsilon}\right]_+^2,
\qquad d_1=1/2.
\]

For a vector with actual probability outside the set \(\eta\le d_k\), its overlap with any unit vector in \(\operatorname{ran}P\) is at most \(\sqrt{(1-d_k)(1-\eta)}+\sqrt{d_k\eta}\) by separating the components inside and outside the set. For larger \(\eta\), the trivial overlap bound 1 suffices. The resulting lower bound on residual weight is convex in \(\eta\), including its zero extension, so the same result holds for average leakage within a flagged event. A zero denominator gives no bound. Four disjoint coarse cells of a continuum pointer can implement the four paths if a proposed choice preserves their populations and restricts the state to the reported cells. This constrains selection at the stated resolution and leaves open rules that change populations or have no such event instrument.

## 4. Distinguish a measured record from a reversible interaction

If the detector qubit is measured and only the classical report is available, the best deterministic entanglement fidelity for correcting this ideal channel is \((2+\sqrt3)/4\). Refine the measurement to rank-one effects \(|m\rangle\langle m|\). For one effect the conditional operation has diagonal amplitudes \(d_j=\langle m|e_j\rangle\). Its optimum contribution to entanglement fidelity is \((\sum_j|d_j|)^2/16\), attained by correcting the phases. Even a general trace-preserving correction cannot exceed it, by the triangle inequality on the vector of diagonal entries of the correction Kraus operators and their trace-preserving normalization. Summing over effects and using \(\sum_m\|m\|^2=2\) gives the result by the maximization above. The tetrahedral measurement with effects \(|e_j\rangle\langle e_j|/2\) attains it. This fidelity tests preservation of an unknown state with a protected reference, so simply preparing the known equal superposition does not count as recovery.

If the coherent detector is retained, the controlled inverse \(U^\dagger\) restores the input exactly, including its entanglement with an untouched reference. A complete path projection before that inverse gives an equal-input joint return probability of 1/4 instead of 1. If a fraction \(f\) has suffered such a projection, a return probability above \(1-3f/4\) excludes that fraction under calibrated reversal with no postselection. Thus loss after measuring the detector, even with optimal feedforward, can occur in a wholly reversible interaction. The two tests probe how much information is available through a classical receiver and how much coherence persists jointly.

## 5. Run the score before the proposed click time

Use two path qubits or four interferometer paths and one detector qubit. Prepare the equal path state and apply the controlled detector rotations. Read \(s\) on the path system alone. For the explicit states above the Pauli expansion, with the path labels in binary order, is

\[
P=\tfrac12 II+\tfrac{1}{4\sqrt3}\big[I(X+Y)+(X-Y)I+(X+Y)(X-Y+Z)+Z(X-Y)\big],
\]

where adjacent factors act on different qubits. Eight joint Pauli settings suffice, with single-qubit marginals taken from the same settings. Calibrate path populations and phases with the detector off and on. An intentionally applied complete sharp path projection gives a score of 1/2. The classical control using the four equiprobable columns of \(Z\) gives 0.933013. On a separate set of trials keep the detector coherent and perform the inverse. Scan the time of the putative selection interval separately from the final readouts. Keep all prepared trials and use the lower confidence limit of \(s\) in the fraction inequalities. An independent photonic experiment demonstrated the tetrahedral measurement used here for classical feedback. The path-controlled detector and its inverse are proposed. [Photonic tetrahedral measurement](https://doi.org/10.1126/sciadv.aaw6664).

For the linear oscillator in the [matched pulse threshold experiment](closed-mediator-record.md), the ordinary bath dephasing after phase compensation is \(e^{-k(q-q')^2}\), exactly the characteristic function of a single Gaussian random phase times \(q-q'\). A forward coherence measurement in that model alone has no test against such a phase explanation. The four-path test requires branch-dependent rotations of a coherent detector that probe different, noncommuting observables. A classical gravitational potential producing four scalar phases along prescribed paths remains inside the classical score bound. A score above the bound would exclude that phase-only description of the calibrated interaction. Identifying gravity as the carrier would require varying a gravitational coupling independently of the detector controls and observing the predicted change. The score and joint return can bound a proposed early selection event, and these predictions still need a laboratory test.

Run the [checker](four_path_detector_record_check.py) with Python and NumPy. It constructs the controlled interaction, checks the path populations and pairwise readout, verifies the saturated classical and selection decompositions, and compares the joint inverse with and without a prior sharp projection.
