# Can we rule out a sharp choice when the detector has memory?

A detector can temporarily hide coherence in its own memory and return that coherence later. A snapshot can then look exactly as if a path had already been selected. This note gives an exact test for a proposed sharp event at an accessible intervention point, allowing arbitrary ordinary quantum memory before and after that point. A small circuit hides the event from all passive snapshots at the tested checkpoints, while a single controlled pulse makes the event detectable. Applying a counting version of the test to published superconducting-qubit results limits an extra sharp projection on the qubit returned after the middle preparation to **1.660%** in the tightest tested run, conditional on the preparation calibration.

This extends the [three-path time-local test](three-path-selection-clock.md). It uses the process tensor, which describes the joint outcomes of a sequence of laboratory operations even in the presence of memory. The new bound tests a specified projection clock inserted into that process. [Quantum networks and testers](https://arxiv.org/abs/0904.4483). [Multi-time tomography on a superconducting qubit](https://doi.org/10.22331/q-2025-12-18-1952).

## 1. Put the proposed event at a physical intervention point

The [history-dependent extension](adaptive-detector-selection.md) allows an event rate to depend on path and on previous detector memory. It also enforces when a flag becomes available in the process, separating a real early selection from an end-of-process filter.

At an accessible time, let the tester receive a system from the detector and return a system to it. Call the returned wire \(B\). It can be entangled with an external reference or correlated with the detector memory through earlier interactions. The detector's Choi operator \(W\) describes the entire fixed-order sequence, including these possible laboratory operations. It is positive semidefinite and has the linear causal normalizations of a deterministic quantum comb. The Choi operator and ordinary quantum memory can have arbitrary finite dimensions.

Place the candidate event **after** the tester returns \(B\) and before the next detector interaction. In a fixed physical path basis define \(\Delta_B(X)=\sum_i P_i X P_i\), with each \(P_i\) acting trivially on all other wires. With a constant probability \(p\), independent of the system and memory input in that window, the candidate clock sharply projects the returned system in that basis. The rest of the apparatus continues with the same dynamics, with no extra feedback from the hidden clock beyond the projected state. Averaging over the invisible event produces the linear map
\[
\mathcal D_p(X)=(1-p)X+p\Delta_B(X).
\]
This acts on the returned wire even for an entangled input. In the process Choi operator, precomposing the future process by this local map acts by \(\mathcal D_p\) on the corresponding input index. In the chosen basis the transpose convention does not change the pinching map. An unread projective clock and a different physical process implementing the same local map remain operationally equivalent, even with memory.

## 2. An exact test from full multi-time data

Suppose \(W_0\) is the ordinary process operator if the candidate clock is removed. Then
\[
W=(1-p)W_0+p\Delta_B(W_0),\qquad \Delta_B W=\Delta_B W_0.
\]
For \(p<1\) there is precisely one possible residual process operator, \([W-p\Delta_B W]/(1-p)\). Removing the clock preserves every causal normalization. The inverse on this single wire is linear, trace preserving and unital, so it commutes with the appropriate partial traces and leaves an identity factor from a causal constraint unchanged. Positivity is then the only remaining condition on the residual comb. The exact largest compatible probability is
\[
p_{\max}=\lambda_{\min}\!\left[(\Delta_B W)^{-1/2}W(\Delta_B W)^{-1/2}
                         \ \big|\ \operatorname{supp}(\Delta_B W)\right].
\tag{1}
\]
Here the inverse is taken on the support of the pinched matrix. Positivity of \(W\) implies its support is contained in that support, since any zero diagonal sector also has zero cross blocks on its null space. At \(p=1\) the condition is \(W=\Delta_B W\), consistent with (1). For two sectors the generalized eigenvalue gives \(1-\|A^{-1/2}CB^{-1/2}\|_\infty\) in the normalizing block notation of the [electron–photon experiment](electron-photon-emission-selection.md).

If pure paths have different calibrated event probabilities \(p_i\), the correct silent update multiplies path \(i\)'s amplitude by \(\sqrt{1-p_i}\). The inverse keeps the diagonal blocks of \(W\) unchanged and divides an \(i,j\) cross block by \(\sqrt{(1-p_i)(1-p_j)}\). The same causal proof applies. For \(p_i<1\), the exact admissible region is \(W-\sum_i p_iP_i W P_i\succeq0\); endpoints follow by continuity on the surviving blocks. For independent clocks on several distinct accessible wires, apply their linear inverses on those wires and test positivity of the resulting tensor once. This checks joint compatibility and can be stronger than checking individual wires. The result concerns these specified local factors. It does not impose a Markov assumption or assume the returned system itself held all the coherence.

For example, a detector can store the first input qubit, emit a fixed dummy state to the tester and later measure the stored qubit and the second input with effects \((I\pm r X\otimes X)/2\), where \(0<r<1\). The only cross term lies off the diagonal on both input wires. Removing a candidate \(Z\)-projection with probabilities \(p_1,p_2\) divides that measured cross term by \((1-p_1)(1-p_2)\). Positivity therefore requires \((1-p_1)(1-p_2)\ge r\). Each port separately can allow \(1-r\), but both clocks cannot attain that maximum together. The same data can constrain their combined strength while leaving its distribution in time unresolved.

## 3. Use the existing detector as the control

For any fixed tester outcome, let \(q\) be its probability in ordinary runs and let \(q_\Delta\) be its probability when the tester inserts a calibrated, nonselective path dephasing immediately before the proposed clock. The added control pinches the returned wire even if the preceding history is coherent. Since \(\mathcal D_p\Delta=\Delta\), the probability in the forced control is that obtained from \(\Delta_B W_0\), and
\[
q=(1-p)q_0+p q_\Delta\ge p q_\Delta.
\tag{2}
\]
Thus an event that is rare in the ordinary run and common in the dephased control bounds \(p\) with just two types of tests. For exact data and full quantum control of the tester, these tests can attain (1). The minimum generalized Rayleigh quotient is the ratio for a positive rank-one tester effect. Scaling down that effect if necessary makes it part of a physical two-outcome tester. For example a deterministic tester formed from full-rank replacement preparations and a final identity effect has a full-rank normalization, so it can be split into that scaled effect and its positive complement. For selected laboratory controls the ratio remains a valid upper bound without reconstructing the full tensor.

Equation (2) can also use a bounded calibration error. If the actual forced preparation changes the ideal forced control probability by at most \(\epsilon\), a simultaneous counting upper bound \(q^+\) and forced-control lower bound \(q_\Delta^-\) give \(p\le q^+/(q_\Delta^--\epsilon)\) for a positive denominator. One way to certify \(\epsilon\) is a bound on the trace distance between the desired dephased replacement state and the implemented replacement mixture, provided preparation is independent of the stored detector memory. For joint operation errors a bound on half the diamond-norm difference of the instruments, including the handling of earlier outcomes, suffices. Fixed preparation and measurement imperfections need not resemble counting fluctuations.

## 4. A memory circuit that looks collapsed until it is challenged

Take a system bit \(S\) and a detector memory with levels \(0,1,2\). A controlled copy stores the \(S\) path label \(i\) in the initially ready memory, so the two alternatives are \(|0,0\rangle\) and \(|1,1\rangle\). This leaves the reduced system diagonal. Allow the tester one operation on \(S\). The following fixed unitary keeps \(|0,0\rangle\) and \(|1,1\rangle\) unchanged, swaps \(|1,0\rangle\) with \(|1,2\rangle\), and swaps \(|0,1\rangle\) with \(|0,2\rangle\). These last two swaps are controlled operations on a conventional finite-dimensional quantum memory.

If the tester does nothing, the outgoing \(S\) remains diagonal and the clock can change none of the passive system snapshots at the chosen checkpoints. If the tester flips \(S\) at the checkpoint, both populated joint states are sent to the same memory level \(2\). The detector retains their relative amplitude and the outgoing \(S\) restores the input coherence up to the known bit flip. If \(S\) began Bell-entangled with an untouched reference, the corrected final Bell fidelity is \(1\). Insert the proposed sharp event just after the flip and the fidelity becomes \(1-p/2\), because the fully projected component contributes fidelity \(1/2\). The failure probability in (2) is then \(q=p/2\) and the deliberately dephased control has \(q_\Delta=1/2\). No operation on the memory is needed from the tester. This example demonstrates why a snapshot with no interference cannot decide whether the detector already made a permanent choice.

## 5. A check using actual archived circuit results

Giarmatzi and colleagues produced data at three times. They prepared a state at \(A\), measured and prepared a replacement state at \(B\), and finally measured at \(C\). They recorded both measurement outcomes. Their archive includes the raw counts and the reconstructed process tensors for nine IBM Perth delay pairs and one University of Queensland delay pair. In their wire order the process operator has factors \(A_O,B_I,B_O,C_I\). The proposed extra event is a sharp \(Z\)-basis projection **on a prepared input to the studied process**, tested after \(A\) or after the replacement at \(B\). It is a distinct hypothesis about the freshly prepared system, not a test of whether the apparatus really reported its separately measured earlier result. [Publication, protocol and Table 1](https://doi.org/10.22331/q-2025-12-18-1952). [Authors' pinned data and software](https://github.com/Christina-Giar/NMN-tomo/tree/154235f8bbf5e70eb71c325370a67b1894490452).

Test \(B=-\) for a proposed event after the \(A\) preparation, and \(C=-\) for an event after the \(B\) replacement. Keep both readout settings at \(X\) and both nominal preparations at \(X_+\) on the coherent runs. For the dephased controls use equal mixtures of separate \(Z_+\) and \(Z_-\) preparations at the tested time, since \(Z\)-pinching of \(X_+\) gives that mixture. Keep the other settings fixed. Use the unconditional measured failure probability at the relevant time, including all outcomes at the other time. The equal mixture means averaging the two control probabilities, even when the two total shot counts differ. With one-sided exact binomial intervals and a union bound over three probabilities per port for all 20 port/run pairs, the following limits have simultaneous 95% counting coverage, conditional on the preparation equivalence and stable implementation of the controls.

| Run and tested prepared port | Ordinary failures | \(Z_+\) control failures | \(Z_-\) control failures | Sharp-event upper limit |
|---|---:|---:|---:|---:|
| IBM Perth, \(24.889,24.889\) ns, first | 58 / 7966 | 4035 / 8067 | 4103 / 8035 | 2.213% |
| IBM Perth, \(28.444,28.444\) ns, middle | 39 / 7996 | 3884 / 7988 | 3967 / 8012 | 1.660% |

The table shows the tightest observed run at each port. If independent calibration allows a 0.01 absolute error in the ideal dephased-control probability, the same counting intervals and (2) give **2.259%** and **1.696%** for those runs. That is a sensitivity calculation, not an estimate of the calibration error. A common noisy measurement can be included in both testers, but the equivalence of the preparations and the stability of the experiment across circuits are material premises. These are bounds on a specified extra projection, not measurements of the actual selection probability.

The checker independently reconstructs all ten of the archived linear-inversion process matrices from their raw counts, to a maximum matrix-entry discrepancy of \(2.24\times10^{-16}\). It verifies the causal normalizations of the archived positive fits. Inserting those point fits in (1) gives limits numerically indistinguishable from zero. That feature of the fitted matrices alone is not a confidence statement, because projecting a noisy tomographic estimate into the physical set can put it near a rank boundary. The reported counting limits above do not rely on that fit.

To reproduce, download the authors' four named files from the pinned archive and run:

    python selection_with_detector_memory_check.py Ws/Wexp_all.mat Ws/Wphys_all.mat NMN_tomog_rerun.json NMN_lab_rslts.json

The checker uses NumPy and SciPy. It also checks the memory circuit directly, its process-tensor predictions, the exact one-wire probability bound for five injected clock probabilities, and the joint two-port constraint.
