# Can a detector report its earliest microscopic transition as the outcome?

**Result.** A reversible detector can return to exactly the same ready state after each probe pulse, while a proposed first-event law still accumulates a different winner. In a finite example, ordinary readout gives outcome \(B\) with probability 90%. Treating the first unobserved minimum-current jump as the reported outcome gives **6.24%** on coherent inputs with the same populations. The best possible fixed quantum readout still makes at least **45.20 percentage points** of worst-case error against that bare law over all inputs. A bounded-drive calculation shows how much interaction time is needed and when the discrepancy disappears in a short-pulse continuum limit.

The [earlier returning-detector example](what-fixes-the-first-outcome.md) established a smaller preparation-dependent effect from branches turning around at different times. The repeated-loop construction below makes the gap tunable, solves the best approximation problem exactly, and identifies the drive scaling needed to retain it when pulses become short. The operational distinction between hidden arrival and a physically registered event is established in the arrival-time literature. [Vona, Hinrichs and Dürr](https://arxiv.org/abs/1307.4366) · [Goldstein, Tumulka and Zanghì](https://doi.org/10.1007/s10701-024-00798-y).

## Watch the detector return without reporting

Let \(A,B\) be stable orthogonal source states. The ready detector mode \(r\) can coherently swap with pointer mode \(a\) in the \(A\) sector. In the \(B\) sector the detector stays ready throughout these cycles. A pulse with bounded matrix element \(\hbar\Omega_{\max}\) increases the \(A\)-sector pointer probability from 0 to \(a_i\), where \(0<a_i<1\). The reverse pulse returns it to zero and restores the joint unitary to the identity for both preparations, up to any known and compensated phase. The same pointer is used repeatedly. A final, calibrated transfer sends \(A\) to pointer label \(a\) and \(B\) to orthogonal pointer label \(b\), with monotone transfer probabilities. Controlled transitions between qutrit levels and conditional gates are available in superconducting circuits. The calculation assumes continuous controlled rotations in the chosen physical pointer basis, with no readout or leak that records the intermediate excursions. [Qubit–qutrit conditional transitions](https://doi.org/10.1038/s41598-019-49657-1).

For a pure input with \(A\)-weight \(p\), let \(x\) be the conditional pointer population during the outward part of loop \(i\). The ready Born probability is \(1-px\), and the outgoing current is \(p\,\dot x\). Apply the Bell-type minimum jump rule to the prescribed unitary evolution. Its first-exit hazard from ready is \(p\,\dot x/(1-px)\). A reversing current can return the actual pointer to ready, but it generates no exits on that interval. In the proposed law the first historical label is kept for purposes of the calculation even after the pointer is back to ready. [Dürr et al., stochastic quantum currents](https://arxiv.org/abs/quant-ph/0303056).

The chance of no bare exit in the outward part is \(1-pa_i\) conditional on no previous exit. So the surviving fraction at the end of \(m\) loops and the eventual bare winner probability are
\[
 S(p)=\prod_{i=1}^m(1-pa_i),\qquad
 f_B(p)=(1-p)S(p).
\]
Only a history with no earlier exit can assign \(B\) as its first label. The final common transfer assigns \(B\) with probability \(1-p\) on that surviving group. The history law is calculated from the uninterrupted detector wavefunction and a hidden actual configuration.

Compare the ensemble with preparations \(|A\rangle,|B\rangle\) in proportions \(p,1-p\) to the equal mixture of the two pure inputs \(\sqrt p|A\rangle\pm\sqrt{1-p}|B\rangle\). The ensembles have the same density matrix. In the first ensemble, pure \(B\) always wins \(B\), so the bare \(B\)-fraction is \(1-p\). In the second it is \(f_B(p)\). An ordinary fixed detector must report the same probabilities for both ensembles. For 32 loops with \(a_i=0.8\) and \(p=0.10\), the bare \(B\)-fraction differs by 83.756 percentage points. The reversible device with terminal readout predicts 90% for both.

The discrepancy also has a simple excursion-calibration control. Suppose the \(A\) branch's ready occupation before each outward stroke is at least \(1-\epsilon\) and its minimum is at most \(1-a+\epsilon\), with \(2\epsilon<a\). The \(B\) branch still stays ready, and the only outgoing channel on those strokes enters \(a\). Each stroke leaves a bare first-survival factor no larger than \([1-p(a-\epsilon)]/(1-p\epsilon)\). This gives an upper bound on any later \(B\) winner without assuming perfect returns or a perfectly calibrated terminal transfer. Independently verify the two branch occupations on matched calibration runs and use only the final result on the unprobed trials. A terminal record with poor \(B\)-assignment fidelity must be included when comparing the predictions.

## The best possible fixed readout

Let the error be the largest total variation distance between the binary record and the bare pure-input probabilities, over all pure inputs. Averaging any fixed readout over input phases cannot increase this error, since the target law is phase independent. Its \(B\)-probability can therefore be taken as affine in \(p\) with endpoint values in \([0,1]\). An error at most \(e\) at \(p=0\) requires that endpoint to be at least \(1-e\). At \(p=1\) the other endpoint must be nonnegative. Hence every candidate line lies above \((1-e)(1-p)\). To remain within \(e\) of the bare curve it is necessary that \(e\ge (1-p)[1-S(p)]/(2-p)\) for every \(p\). The line \(g(p)=(1-e)(1-p)\) satisfies the opposite inequality \(g(p)\ge f_B(p)-e\), since \(S(p)\le1\). Thus the exact minimax error is
\[
 e_*=\max_{0\le p\le1}\frac{(1-p)[1-S(p)]}{2-p}.
\]
It can be attained by an ordinary detector that reports \(B\) with efficiency \(1-e_*\) on the \(B\) eigenstate and always reports \(A\) on \(A\). This construction attains the approximation bound. If the reader is required to retain perfect pure-branch calibrations, the only phase-averaged affine line is \(1-p\).

For the 32-loop example the maximizing \(p\) is 0.141738 and \(e_*=0.452046\). At fixed nonzero excursion \(a\), the exact error tends to \(1/2\) as \(m\to\infty\). The upper bound is immediate from the maximand. For a lower bound take \(p=m^{-1/2}\), so \(p\to0\) and \((1-ap)^m\to0\). This is a statement about exposing the bare history with a single standard instrument. A theory can retain a hidden first transition while predicting a separate outcome for a real reader with its own dynamics.

## A reader changes the sequence

At the peak of each excursion, add a real readout of whether the pointer is in \(a\), and reset the pointer based on that readout. Stop at any positive flag, or proceed to the terminal measurement after \(m\) nulls. The two calibrated source operations before reset have amplitudes
\[
 K_{\mathrm{flag},i}=\sqrt{a_i}\,P_A,\qquad
 K_{\mathrm{null},i}=\sqrt{1-a_i}\,P_A+P_B .
\]
The null branch has a smaller \(A\) amplitude. Its total probability after \(m\) nulls is \(1-p+p\prod_i(1-a_i)\). The probability that the first actual registered label is \(B\) is \(1-p\), because such a run passes all the null tests and then gets the \(B\) terminal record. This gives the specific physical change that restores preparation equivalence. Resetting a measured pointer does not undo that change to the source. The unprobed trajectories and the registered ones are different protocols, including the required null filter. [Related null-event result](no-event-filter-and-relativity.md).

## What survives the continuum limit

Write \(u_i=\arcsin\sqrt{a_i}\). With the absolute excursion coupling at most \(\Omega_{\max}\), each completed outward-and-return loop takes at least \(2u_i/\Omega_{\max}\). A common positive shift of the Hamiltonian makes the driven blocks nonnegative without changing occupations or currents. A loop of total duration \(\Delta_i\) therefore has \(a_i\le\Omega_{\max}^2\Delta_i^2/4\). At fixed total loop time \(T\), as \(\max_i\Delta_i\to0\),
\[
 1-S(p)\ \le\ p\sum_i a_i
 \ \le\ \tfrac14 p\,\Omega_{\max}^2 T\max_i\Delta_i\ \to 0 .
\]
A formal nontrivial limit chooses \(a_i=\lambda/m\) and has bare survival \(e^{-\lambda p}\), as opposed to real-message survival \(1-p+p e^{-\lambda}\) in the monitored protocol. Realizing those cycles within time \(T\) requires \(\Omega_{\max}T\ge 2m\arcsin\sqrt{\lambda/m}\sim 2\sqrt{\lambda m}\). This constant-rate limiting discrepancy cannot arise from squeezing the specified cyclic rotations into a fixed time with uniformly bounded coupling.

For a long finite time \(T\), the sharp asymptotic upper rate of accumulating \(-\log S(p)\) in this protocol is
\[
 \frac{\Omega_{\max}}2\,\max_{0<u\le\pi/2}\frac{-\log(1-p\sin^2u)}{u}.
\]
To prove it, bound each loop's contribution by the maximum times that loop's rotation angle and sum the time costs. Repeating the maximizing angle attains the rate up to a final unused fraction of a loop. For \(0<p<1\), \(h(u)=-\log(1-p\sin^2u)\) has \(h''(u)\) changing from positive to negative once, at \(\sin^2u=1/(2-p)\). Thus \(u h'(u)-h(u)\) increases and then decreases, and has precisely one zero inside \((0,\pi/2)\). At \(p=0.10\) the best \(u\) is 1.188537 radians and the best excursion is 0.860858. The earlier 32-loop, 0.8-excursion example would take at least 2.2555 µs of loop time at an illustrative \(\Omega_{\max}/2\pi=5\) MHz, before terminal readout and reset overhead. This is a drive requirement, not a demonstrated hardware timing.

## Reproduction

Run `python research/2026-12-outcome-selection/verify_repeated_first_winner.py`. The standard-library checker independently integrates the current survival over individual outward strokes, checks the optimal fixed-reader bounds by direct search, and tests the continuum and rate estimates. The protocol rules out identifying the bare earliest transition with the public winner under an unchanged detector evolution. It does not assign a physical value to the hidden first transition or derive a universal law for single measurement outcomes.
