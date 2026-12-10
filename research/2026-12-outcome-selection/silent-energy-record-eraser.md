# Can the energy record from a silent trial be erased?

**Result.** Capturing all the apparatus of a silent trial can make its lost entanglement recoverable, but an energy-conserving eraser has to match the two total-energy profiles. For the optimal three-level detector, that requires an additional coherent reference spanning two energy quanta. A balanced pair at that spacing restores an exact Bell pair on half the silent trials and gives \(3/4\) Bell fidelity deterministically. A reference with the same energy probabilities and scrambled phase gives no recovery in that example.

## 1. Why access to the whole apparatus still leaves an energy constraint

Consider the [silent energy-exchange benchmark](silent-energy-exchange-recovery.md). A qubit and a protected reference start in \((\lvert00\rangle+\lvert11\rangle)/\sqrt2\), in the energy basis of the source qubit, whose gap is \(\Delta\). The detector gives exact \(\pm_X\) clicks at total probability \(P\) independent of input. Condition on its silence flag. For pinned inputs \(i=0,1\), the normalized post-silence states \(\lvert F_i\rangle\) contain the source and **all** ordinary degrees of freedom of the apparatus that interacted. The model in this note assumes these states have not been objectively projected and no additional channel holds an inaccessible copy. Their total-energy profiles, shifted by the original input energy, are
\[
 t_0(n)=\frac{p_n-\zeta_n}{1-P},\qquad
 t_1(n)=\frac{p_n-\zeta_{n+1}}{1-P}.
\tag{1}
\]
Here \(p\) is the detector's input reference distribution, and \(\zeta_m\) is its unnormalized distribution of total energy on exact click. The equality of the two success profiles for original energy inputs follows from the exact label effects. The shift only accounts for the energy of the source state that a successful eraser must recreate.

Allow joint processing of the source and all captured apparatus after silence, with an invariant energy-conserving interaction and an optional fresh, independently prepared coherent reference of populations \(w_n\). The protected qubit is never touched. The silence flag can remain in a separate classical register. At the recovery input, the shifted total-energy distributions are \(\widetilde t_i=t_i*w\). No unaccounted phase reference may participate in the recovery, while independent coherent tomography controls can be used to verify its output after it ends. This is the nondegenerate version of the [heat-record eraser](heat-marker-eraser.md), where coherent tags were available within a single apparatus energy sector. Energy resources in restricted measurements are treated in [Navascués and Popescu](https://arxiv.org/abs/1211.2101).

## 2. The optimal eraser is set by two overlaps

The best deterministic Bell fidelity is bounded by
\[
 F_{\rm Bell}\le\frac{1+\sum_n\sqrt{\widetilde t_0(n)\widetilde t_1(n)}}2 .
\tag{2}
\]
Apply any conserving recovery in a dilation. The good source output from input \(0\) at rest energy \(n\) has norm at most \(\sqrt{\widetilde t_0(n)}\), since it lies in total-energy block \(n\). For input \(1\) the analogous bound is \(\sqrt{\widetilde t_1(n)}\) from block \(n+1\). Only equal rest energies can contribute a cross amplitude after the rest is discarded. Cauchy–Schwarz bounds that amplitude by the sum in (2), while each correct-population term contributes at most one in its branch. Any monitor, feedback and extra stationary registers used by the eraser can be included in the same dilation.

An exact heralded recovery for every source input has maximum success bounded by
\[
 P_{\rm erase}\le\sum_n\min(\widetilde t_0(n),\widetilde t_1(n)).
\tag{3}
\]
A successful Bell pair must factor from its final rest state, so the unnormalized rest population at energy \(n\) must fit both input budgets.

Both bounds are attained for the block-symmetric detector construction in [the repeatable-readout calculation](energy-conserving-repeatable-selection.md). In that construction the two failure columns are orthogonal within each total-energy block. Indeed the success Gram matrix is equal for the declared signs, and subtracting it from the input Gram matrix leaves a diagonal matrix in the computational energy basis. Appending a pure independent energy reference preserves the requisite orthogonality inside the new larger energy blocks. Map the two failure columns in a common total-energy block to orthogonal source energy outputs, aligning the rest vectors indexed by \(n\) across the two output branches. A stationary degeneracy can be added to fit the dilation. This attains (2). For (3), use a contraction in each block that retains only the common populations, with a separate success flag, and complete the contraction with an inconclusive flag. Its conditional map is proportional to the identity on the original source input, including its correlations with the protected qubit. If an unknown detector is not block-symmetric, the overlaps are still upper bounds, and the same sufficiency argument need not apply.

## 3. A two-quantum eraser for the three-level silent trial

For the optimal uniform odd-\(d\) detector, a click occurs with probability \(1-1/d\). On silence, \(\lvert F_0\rangle\) lies entirely at total energy zero and \(\lvert F_1\rangle\) at energy \(d\Delta\), up to their common offset. Thus \(t_0\) is a mass at zero and \(t_1\) a mass at \(k=d-1\). The recoverable coherence in (2) and the exact recovery probability in (3) reduce to
\[
 V_{\rm rec}=\sum_n\sqrt{w_nw_{n-k}},\qquad
 P_{\rm erase}=\sum_n\min(w_n,w_{n-k}),
\tag{4}
\]
with populations beyond the reference support set to zero. Without the extra coherence both quantities vanish in this endpoint example despite access to the whole original apparatus. A finite ladder restricted to \(D\) consecutive levels splits into residue chains modulo \(k\), with maximum length \(L=1+\lfloor(D-1)/k\rfloor\). The maxima over pure references are
\[
 V_{\rm rec}^{\max}=\cos\!\frac{\pi}{L+1},\qquad
 P_{\rm erase}^{\max}=1-\frac1L .
\tag{5}
\]
For the first maximum set the amplitudes to the sine eigenvector of the path adjacency matrix with edge weight \(1/2\) on a longest chain. For the second, the overlap of a shifted nonnegative sequence is its mass minus half of its total variation including zero boundaries. That variation is at least twice its peak, and a chain of length \(L\) has peak at least its mass divided by \(L\). A uniform coherent state on a longest chain attains equality. The two objectives have different optimal reference preparations when \(L>2\).

If only the mean energy \(\mu\Delta\) is constrained, the exact heralded optimum has a simple envelope. In each residue chain sort the populations in descending order starting from its lowest level. This lowers mean energy and minimizes the variation for a given peak and mass. Moving all sorted chains to the residue-zero chain and adding their populations lowers energy further and preserves the sum of the chain overlaps. A decreasing sequence is a mixture of uniform sequences of lengths \(L\), with each uniform profile using mean energy \(k(L-1)\Delta/2\) and attaining \(1-1/L\). Optimizing that mixture gives the piecewise-linear interpolation of these points, since their successive slopes decrease. High heralded fidelity therefore requires energy support at the correct *gap*, not only energy spread or a coherent external phase at some other frequency.

For \(d=3\), use the added reference \((\lvert0\rangle+\lvert2\rangle)/\sqrt2\) at spacing \(2\Delta\). The only common shifted block in (4) gives \(F_{\rm Bell}=0.75\) for the deterministic eraser and exact recovery on \(50\%\) of silent trials. Since silence occurs on one-third of all trials, the latter accepts one-sixth of all preparations. If that added reference is dephased in energy with the populations held fixed, decompose it into its energy eigenstates. In each component the two shifted profiles are disjoint, so \(F_{\rm Bell}\le1/2\) and no exact Bell pair can be heralded. Moreover exact heralded erasure cannot return an unchanged pure finite reference in this example: a common output rest containing that reference has energy width at least its input width, while the overlap of the two shifted input supports has strictly smaller width. The clock is a consumed or altered resource of the eraser.

## 4. The experiment and the distinction it tests

Keep the original silence flag and reserve coherent control of the complete old apparatus. Interleave the coherent and phase-scrambled second references with identical energy histograms. Measure the recovered Bell fidelity deterministically, and verify both the acceptance and conditional Bell fidelity for the separate exact eraser. If an extra irreversible source projection had destroyed entanglement with the protected reference before the recovery, the corresponding trials would be separable and could contribute at most \(1/2\) Bell fidelity. A recovery strictly above that level therefore rules out compulsory early projection in the calibrated silent branch. Ordinary inaccessible leakage also reduces recovery, so observing no recovery would need independent apparatus and reference checks before supporting a physical collapse claim. This experiment keeps a real public silence record throughout. It tests whether the rest of the apparatus carried a reversible record that could account for the lost coherence.

The [paired-detector eraser](paired-silent-energy-eraser.md) removes the extra reference requirement for a logical state encoded in one joint energy sector.

Run [the numerical check](silent_energy_record_eraser_check.py) with Python, NumPy, and SciPy. It verifies 484 cases for energy-block recovery, finite-width optima, and the mean-energy tradeoff.
