# Can a detector choose which runs collapse?

The [previous detector-memory test](selection-with-detector-memory.md) bounded a sharp event with the same probability on every input. A real detector could instead choose whether to click using its earlier memory, with different probabilities in different paths. This note gives a test that allows such selective events. It also enforces that an event claimed to have happened at an early checkpoint cannot be defined by a later readout. A small memory circuit illustrates the distinction exactly. Reanalyzing archived superconducting-qubit counts gives a **2.76%** upper bound on an additional \(Z\)-path declaration at the middle prepared input in the tightest tested run, even when its rate can depend on history or path.

The derivation uses the representation of a fixed-order quantum process by a positive Choi matrix with causal trace constraints. Classical flags are represented by positive components of that matrix. The question here is whether such a component was available by a specific deadline and had already eliminated one of the alternatives. [Quantum networks and probabilistic combs](https://arxiv.org/abs/0904.4483).

## 1. Keep the event flag tied to the claimed time

Consider the laboratory sequence \(A\), \(B\), \(C\) in the [previous memory test](selection-with-detector-memory.md). The device receives a prepared input \(A_O\), sends a system \(B_I\) to an intervening laboratory operation, takes back \(B_O\), and eventually sends \(C_I\) for a final measurement. A memory internal to the device can persist through all of these operations. Write its full Choi matrix as \(W\) in that wire order.

A hidden exact declaration of value \(j\) at a proposed input wire is a completely positive component of the process. Call its Choi matrix \(D_j\). Its support on that input is the physical path projector \(P_j\), because that component must act through the projection onto \(j\), even when the input is entangled. The remaining unselected component is positive too:
\[
D_j\succeq0,\qquad D_j=P_jD_jP_j,\qquad W-\sum_jD_j\succeq0.
\tag{1}
\]
These conditions allow an arbitrary dependence of the event rate on earlier settings and memory. They also allow the device to have different future dynamics conditional on the flag. The trace of \(D_j\) against a specified deterministic tester gives its occurrence probability in that protocol. The alternative components need not occur with the same probability when the tester executes a different intervention.

If the declaration is made after \(B_O\) and before \(C_I\), with no further choices sent to the device, (1) is sufficient. To see this, dilate the causal prefix from \(A_O\) to \(B_I\) with a memory. Write its Choi matrix as \(W_\mathrm{prefix}=TT^\dagger\) with \(T\) of full column rank. Every admissible \(W\) then has the form
\[
W=(T\otimes I)J(T^\dagger\otimes I),
\qquad \operatorname{tr}_{C_I}J=I_\mathrm{memory}\otimes I_{B_O}.
\]
Indeed \(W\) has support in the prefix support tensored with the later wires by positivity and its causal trace constraint. Applying the left inverse of \(T\) gives the positive \(J\) and the displayed trace identity. The same congruence turns \(D_j\) and the positive remainder into Choi components of a single instrument on the returned system and the memory. Each selected component retains its support on \(P_j\), since the congruence only uses the prefix wires. That instrument can issue the flag when it receives \(B_O\) and hold its output until the scheduled final measurement. Thus maximization of the selected tester probability under (1) is exact at this cut.

An earlier declaration after \(A_O\) also has to satisfy, separately for every flag,
\[
\operatorname{tr}_{C_I}D_j=K_j\otimes I_{B_O}
\quad\text{in the wire order }A_O,B_I,B_O,
\qquad K_j\succeq0 .
\tag{2}
\]
This requires its probability to remain independent of the later laboratory operation when that operation is summed over its outcomes. It rules out a supposedly early flag inferred only from a later measurement. Equations (1)–(2) give an exact finite-dimensional optimization at this cut as well. Put \(E_j=\operatorname{tr}_{B_I}K_j\), in the Choi convention. Then \(0\preceq E_j\preceq P_j\), and the \(E_j\) and the unselected remainder form a POVM after transposing in the input basis. Implement this filter and flag at \(A_O\). Conjugating each nonzero \(D_j\) by \(E_j^{-1/2}\) on its support normalizes the residual comb for that branch. The remainder has the same causal trace factorization, and is normalized in the same way on its own support. These residual combs have ordinary memory-channel realizations, which completes the construction. With additional future intervention times, the corresponding causal trace identities must hold through the whole suffix for each claimed early flag.

## 2. A final filter can create a false impression of an early choice

Use the [system and three-level memory circuit](selection-with-detector-memory.md#4-a-memory-circuit-that-looks-collapsed-until-it-is-challenged). The first copy stores \(A_O\)'s path in the memory. With the identity intervention at \(B\), the final unitary leaves the memory at 0 or 1 and the device output is dephased when the memory is ignored. With a bit flip at \(B\), the final unitary instead sends both alternatives to memory level 2 and preserves their relative coherence.

If one only imposes (1) on \(A_O\), the two final memory outcomes 0 and 1 give path-supported components. On the identity intervention these two flags have total probability **1**. On the flip they have total probability **0**. They are an end-of-process filter and cannot be flags already present at \(A_O\). Equation (2) excludes them from the early claim. A true early projection would remove the phase, and the flip could then never recover both of the complementary input states exactly. Thus the exact causal maximum after \(A_O\) is **0**, even when the event rate can depend on the path.

After the tester returns \(B_O\), a conditional declaration based on the joint system and memory is compatible with this same process. If the returned path matches the stored one, issue the matching path flag. If they differ, keep the two mismatched states coherent. The final memory readout discards precisely the coherences affected by the matching-path flags. This rule at \(B_O\) reproduces the entire accessible process. It attains probability **1** on the identity intervention and **0** on the flip, or **1/2** on an equal mixture of the two interventions. The rate depends on the intervention, and the process data leave the physical implementation open.

## 3. Count complementary preparations without fitting a full process

At the tested input, inject either \(X_+\) or \(X_-\) on the returned qubit. Keep the same earlier device history distribution for both and use the same downstream readout. These two preparations have the same \(Z\)-path populations and opposite phase. An event branch that projects onto either exact \(Z\) path cannot distinguish the phase, even when its rate depends on the path or quantum memory. Thus its contribution to the output, including any future classical outcomes, is the same subnormalized distribution for both preparations. Its trace \(p\) is the average selected fraction of these two cohorts, which are equal under the ideal calibration.

If \(q_+\) is the observed probability of reporting minus after the plus preparation and \(q_-\) is the probability of reporting plus after the minus preparation, every selected run contributes in total to exactly one of those two tests. Consequently
\[
p\le q_+ +q_- .
\tag{3}
\]
No model of the subsequent binary measurement's readout fidelity is needed if it uses the same two complementary effects for both preparations. More generally, for any common readout of the complete subsequent record, the sum of the smaller probabilities assigned to each record in the two cohorts bounds \(p\) from above. The \(Y_+,Y_-\) preparation pair supplies another test. This is a phase-preservation test, with the same readout rules and physical stage used in both cohorts. The label of the preparation must not be sent to the detector through another channel.

If the two joint preparations of system and detector memory are \(\omega_\pm\), an independently known difference
\(\epsilon=\tfrac12\|(\Delta_Z\otimes I)(\omega_+-\omega_-)\|_1\)
allows the upper bound \(q_++q_-+\epsilon\) on the average selected fraction. Indeed the selected branch is trace-nonincreasing and completely positive on the dephased joint states. The difference of its two subnormalized output states has trace norm at most \(2\epsilon\). The difference between the sum of selected wrong-label probabilities and their mean selected fraction is one half the expectation of that difference against an effect difference of norm at most one. Thus the error bound accounts for path-population mismatch, or a bounded leak of the preparer's setting into the detector memory. It does not estimate either imperfection from the observed counts.

## 4. Check the loophole against archived counts

Use the two already archived preparations of opposite phase from Giarmatzi et al.'s three-time superconducting-qubit experiment. For the first input, compare both signs of the chosen preparation at \(A\) and the corresponding common readout axis at \(B\), holding the replacement and final settings fixed. For the middle input, hold the \(A\) and first readout settings fixed, compare both signs of the replacement at \(B\), and use the corresponding readout at \(C\). Sum over the outcome at the other readout time. The tested event would occur on the freshly prepared input in the relevant case. It is distinct from the separately recorded preceding measurement at \(B\). [Published multi-time protocol](https://doi.org/10.22331/q-2025-12-18-1952). [Pinned raw counts and experiment code](https://github.com/Christina-Giar/NMN-tomo/tree/154235f8bbf5e70eb71c325370a67b1894490452).

Use exact one-sided binomial counting limits with a union bound over 80 probabilities, comprising ten delay pairs, two tested inputs, two axes and two phase signs. This gives simultaneous 95% counting coverage for all the bounds in the checker, under the common-apparatus and preparation assumptions above. The strongest IBM results are both from the \(21.333,21.333\) ns delay pair and the \(X\) preparations:

| Tested input | Wrong labels after plus | Wrong labels after minus | Upper bound on selected fraction |
|---|---:|---:|---:|
| First preparation | 60 / 7990 | 67 / 7981 | 2.339% |
| Middle replacement | 42 / 7990 | 115 / 8010 | 2.758% |

The middle value permits an arbitrary choice of favorable paths and histories under the causal projection model. It applies to the average fraction over the two opposite-phase preparations. An independently bounded 0.01 mismatch in the dephased joint preparations would raise the bound by at most one percentage point. These limits constrain how often a path could already have been chosen under this model. The physical law for the final outcome remains open.

With NumPy, SciPy and CVXPY with CLARABEL, run the following on the archived JSON files named in the authors' repository. The run independently verifies the constrained and unconstrained causal optima in the memory example and calculates all 40 two-cohort bounds.

    python adaptive_detector_selection_check.py NMN_tomog_rerun.json NMN_lab_rslts.json
