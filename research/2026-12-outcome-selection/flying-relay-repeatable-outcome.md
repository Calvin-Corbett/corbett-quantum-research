# Can one traveling excitation make a repeatable joint detector click?

**Result.** One traveling mode can carry the phase information needed for an exact joint click, and a return trip can restore the recorded state. The ideal process conserves excitation number and has separate causal times for recording the label and restoring the distributed source. Under pure loss, uniform marking of an exact label is still possible with a calculable success probability. Unobserved phase leakage closes that exact-readout option even when the number of surviving excitations is known.

## 1. Send a quantum signal to the detector and restore the source

Use the fixed total-energy code from the [paired detector eraser](paired-silent-energy-eraser.md), \(\lvert0_L\rangle=\lvert01\rangle_{AB}\) and \(\lvert1_L\rangle=\lvert10\rangle_{AB}\). Here the public label is the sign of the logical phase, with projections \(P_\pm=\lvert\pm_L\rangle\langle\pm_L\rvert\). Let a two-level carrier \(M\) of the same gap start in its ground state. At site \(A\), swap \(A\) and \(M\). The resulting source information is in \(M,B\) in their one-excitation space and \(A\) is again in its ground state. Send \(M\) to \(B\). There, an isometry within one energy block copies the two phase eigenlabels to orthogonal degenerate record states:
\[
 \lvert\pm_L\rangle_{MB}\lvert{\rm ready}\rangle_F
      \longmapsto \lvert\pm_L\rangle_{MB}\lvert\pm\rangle_F .
\tag{1}
\]
Record the label locally. A return trip of \(M\) and a second swap restore the distributed phase eigenstate to \(A,B\). Every swap and the isometry preserve excitation number, and the degenerate flag provides a physical classical readout in the model. The resulting operation on \(A,B\) is the exact repeatable instrument \(P_\pm\rho P_\pm\), including the Born law for the recorded label. Its construction uses the standard measurement instrument for the local readout of \(F\). It leaves open the origin of the single actual result in that readout.

The first possible read at \(B\) in this protocol is after the forward transit and local coupling. Restoration at \(A\) occurs after the return transit. A clock that reports the recorded label at \(B\) is therefore different from a clock that reports restoration at both sites. Single-mode coherent transfer between superconducting nodes has been demonstrated. The ideal equal-gap swap and the local readout in (1) are model operations; the auxiliary drives or their energy exchanges in any implementation need to be included in the experimental conservation calibration. [Kurpiers et al. on microwave transfer](https://www.nature.com/articles/s41586-018-0195-y). [Bienfait et al. on itinerant phonons](https://www.nature.com/articles/s41534-021-00511-1).

Separate local energy-invariant operations, classical messages and stationary local references cannot distinguish the two logical signs. Their effects are invariant under independent local energy rotations, which erase the off-diagonal \(\lvert01\rangle\langle10\rvert\). The two twirled inputs are identical. The same argument covers message carriers whose entire accessible Hamiltonian is a scalar fixed within their own usable space, since sending them never changes the conserved local charge relevant to the twirl. This assumes no shared charge-coherent apparatus resource. The excitation carrier in (1) removes the independent local constraint by enabling a real transfer and a joint measurement in a fixed total-energy sector. [Reference frames and superselection restrictions](https://arxiv.org/abs/quant-ph/0610030).

## 2. The exact label probability under forward loss

Take pure attenuation on the forward carrier with one-excitation survival probability \(\eta\in[0,1]\) and a vacant loss environment. If the receiving detector checks the total excitation of \(M,B\), the no-loss map on the code is \(D=\operatorname{diag}(1,\sqrt\eta)\). The loss output is common vacuum for both phase preparations. Before reading the phase, a conserving filter \(\operatorname{diag}(\sqrt\eta,1)\) on the one-excitation sector makes the combined map \(\sqrt\eta I_L\). Then (1) gives exactly the desired phase label with input-independent acceptance \(\eta\), including for a logical input entangled with a protected reference. The public failure flag has its own state update and carries information about excitation loss or about which branch the filter attenuated.

This acceptance is optimal for reporting exact phase labels by any readout of the receiving systems in this forward model. The two unnormalized nonvacuum calibration states are proportional to \(\lvert0_L\rangle\pm\sqrt{\eta}\lvert1_L\rangle\), with squared norm \((1+\eta)/2\). The maximum conditional unambiguous probability is one minus their normalized overlap, \(2\eta/(1+\eta)\), at equal phase-label priors. The vacuum cannot yield an exact declaration. Combining both parts gives \(\eta\). The bound follows since any inconclusive effect has to preserve their input cross amplitude, which lower bounds the failure probability by Cauchy–Schwarz.

Return fidelity has a distinct resource cost. After correctly obtaining a sign at \(B\), one can prepare the resident-excitation and traveling-excitation amplitudes with respective magnitudes \(\sqrt{\eta_r},1\), divided by \(\sqrt{1+\eta_r}\), with the sign fixed by the stored label. Here \(\eta_r\) is the return transmission. The heralded no-loss result has exactly the desired distributed eigenstate, with probability \(2\eta_r/(1+\eta_r)\). This is optimal in the direct single-excitation preparation scheme: with traveling population \(b\) the smaller surviving branch probability is \(\min(1-b,\eta_r b)\), and balancing to the two equal final amplitudes accepts at most twice that amount. A herald of vacuum loss on the return must preserve the relative phase on accepted trials. It can be implemented as a nondemolition total-excitation check or a calibrated environment flag, with any needed communication and readout time included. Without such a check, the return is a mixture including lost-state trials. When both links are calibrated at \(0.6\) transmission, this scheme gives a correct record on \(60\%\) of all preparations and the recorded distributed state on \(75\%\) of those trials. The combined exact repeatable fraction is \(45\%\). Further quantum resources or return paths are outside this single-carrier analysis.

## 3. A small amount of hidden phase noise changes what a click can establish

Let \(v\in[0,1]\) be the real calibrated visibility factor on the surviving forward branch. A known fixed phase can be corrected by an energy-invariant rotation, so only the magnitude of the retained phase matters here. The unnormalized one-excitation blocks of the two calibration states are
\[
 \sigma_\pm=\frac12
   \begin{pmatrix}1&\pm\sqrt\eta\,v\\\pm\sqrt\eta\,v&\eta\end{pmatrix},
\]
with the same vacuum weight \((1-\eta)/2\) outside them. For \(\eta>0\) and \(v<1\) both blocks have the same full support. No nonzero accepted effect then identifies a phase label with zero error. This rules out perfect declaration even if a perfect *energy* arrival flag was available.

For equal priors, let \(A\in(0,1]\) be the total accepted probability and allow an inconclusive outcome. The optimal conditional success for the sign on accepted trials is \((1+v R(A))/2\), where
\[
 R(A)=
 \begin{cases}
  1,& A\le\eta,\\[2pt]
  \sqrt{\eta(2A-\eta)}/A,& \eta\le A\le (1+\eta)/2,\\[2pt]
  \sqrt\eta/A,& A\ge(1+\eta)/2 .
 \end{cases}
\tag{2}
\]
To prove this, average a candidate POVM over sign inversion and label exchange. The two effects can have common diagonal entries \(e_0/2,e_1/2\) on the code and opposite off-diagonal entries of magnitude at most \(\sqrt{e_0e_1}/2\). This limit is attainable by matching the sign measurement phase to the surviving coherence. With \(x=e_0,\ y=\eta e_1\), the correct-minus-error probability is then \(v\sqrt{xy}\). Acceptance from the code is \((x+y)/2\) with \(x\le1,\ y\le\eta\). Balance \(x,y\) until \(y\) reaches its cap, then increase \(x\). Including the shared vacuum cannot improve the sign contrast, so it fills excess acceptance only after both code components are exhausted. This proves (2), including the optimal exact acceptance \(\eta\) when \(v=1\).

## 4. A delayed click and a reversible arrival control

Use an input entangled with a protected reference. The survival filter can store a public arrival bit independently of the logical state in the ideal pure-loss case. After this bit is recorded, choose between the phase-label measurement (1) and a coherent return without copying the sign. With pure loss, an independently calibrated return filter in the latter arm can restore the source–reference entanglement on accepted trials while leaving the arrival bit in place. An irreversible earlier choice of either encoded sign, or a prior projection onto either location of the excitation, would destroy the original entanglement on those affected trials. Ordinary phase leakage and unheralded return errors require calibration, so a low recovery alone cannot identify which physical mechanism acted. This test separates making a timed arrival record from reading out a relational quantum outcome. The distributed gate sequence gives an explicit physical detector interaction and a candidate experimental comparator for a law claiming that the traveling system already had a definite label.

Run [the numerical check](flying_relay_outcome_check.py) with Python, NumPy, and SciPy. It verifies 690 cases of exact filtering, optimal abstention and heralded return.
