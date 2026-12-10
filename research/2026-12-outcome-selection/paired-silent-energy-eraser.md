# Can two silent detectors erase their energy records together?

**Result.** Two matched silent detectors can restore a fixed-energy logical Bell pair exactly, without a fresh phase reference and while retaining both public silence flags. Each detector alone can leave a complete energy record, yet the two alternative joint records have the same total energy. A coherent joint eraser is essential in the endpoint example. Separate energy-invariant operations with only classical communication give no recovery.

## 1. Encode the source in a single total-energy sector

Take two source qubits \(S_A,S_B\) of equal gap \(\Delta\). Encode a logical qubit in \(\lvert0_L\rangle=\lvert01\rangle\), \(\lvert1_L\rangle=\lvert10\rangle\), both at the same energy \(\Delta\), and entangle it with a protected reference. This requires coherence within a degenerate sector. No clock bridging energy sectors is needed for the encoding or the logical phase tomography. The role of such sectors in operating without a reference is established in the superselection literature. The proposed use here is to erase two already recorded silent detector histories. [Bartlett, Rudolph and Spekkens on reference frames](https://arxiv.org/abs/quant-ph/0610030). [Schuch, Verstraete and Cirac on jointly usable coherence](https://arxiv.org/abs/quant-ph/0404079).

Each source uses its own independently prepared, energy-conserving detector. Its successful record gives the exact \(X\) label, with input-independent acceptance. Keep the apparatus upon silence. In the endpoint example from the [single-detector energy eraser](silent-energy-record-eraser.md), use the optimal uniform \(d\)-level reference for odd \(d\). For a single silent detector, the coherent outputs on energy inputs \(0,1\) are \(\lvert F_0\rangle,\lvert F_1\rangle\), at total energies \(0,d\Delta\), respectively, after subtracting a common offset. That difference leaves no matched rest energy for a one-site recovery without an added reference.

For two matched detectors the logical outputs on double silence are instead
\[
  \lvert F_0\rangle_A\lvert F_1\rangle_B,\qquad
  \lvert F_1\rangle_A\lvert F_0\rangle_B.
\tag{1}
\]
Both vectors are orthogonal and have total energy \(d\Delta\). A joint energy-preserving unitary can map them to \(\lvert0_L\rangle\lvert\zeta\rangle\) and \(\lvert1_L\rangle\lvert\zeta\rangle\) with one common rest state of energy \((d-1)\Delta\). Add a stationary degeneracy if necessary to fit the unitary. This restores the full logical Bell pair on every double-silent trial in the coherent model. Orthogonal public silence flags can remain stored. For \(d=3\), the double-silence acceptance is \(1/9\), independent of the logical input.

## 2. The apparatus-only readout and its control

When the single-detector silence map preserves the pinned energy populations, write \(\lvert F_i\rangle=\lvert i\rangle\lvert a_i\rangle\). The apparatus tags have energy difference \((d-1)\Delta\). Their swapped tensor products \(\lvert a_0,a_1\rangle,\lvert a_1,a_0\rangle\) have the same total energy. The eraser can now use only the two apparatuses: measure the sum and difference of these swapped products and correct the known relative sign on the source. An invariant measurement in this degenerate subspace produces each result with probability \(1/2\) and restores the logical Bell pair for either result. A coherent exchange followed by ordinary readout implements this observable. Measuring the two tag energies separately instead reveals the full logical branch, and retains zero logical coherence.

In the endpoint model, allowing only local energy-conserving operations at each site, plus classical communication and stationary local ancillas, cannot implement the paired erasure. To produce the original logical source labels after those operations, the local rest energies differ by \((d-1)\Delta\) between the two logical histories at each site separately. When the rest is discarded those energy supports do not overlap locally. Conditioned local operations with classical communication do not change this fact on any classical transcript. The coherent joint operation in (1) is allowed because only the *sum* of the two energies is conserved by the recovery. The two-site comparison requires no spacelike intervention or shared external phase drive. If the tags are routed to one place, their exchange readout occurs after arrival.

At the endpoint each individual tag is enough to identify the logical branch. Losing either tag into an uncontrolled system therefore destroys the coherence available to the eraser. With ideal heralded access to both tags of independent efficiencies \(\eta_A,\eta_B\), the Bell fidelity averaged over double-silent trials, counting a dephased output when a tag is lost, is \((1+\eta_A\eta_B)/2\) in the ideal ordinary model. If a proposed process had irreversibly selected a logical branch on a fraction \(p\) before this late operation, those affected trials cannot acquire entanglement with the isolated reference through erasure. With full capture the Bell fidelity is at most \(1-p/2\). For independent capture and selection in the ideal endpoint model the cap becomes \([1+(1-p)\eta_A\eta_B]/2\). These predictions use the public double-silence cohort without further recovery postselection when reporting deterministic fidelity. A physical hypothesis that changes the probabilities of the original silence flags also needs calibration of those probabilities.

## 3. Match profiles instead of ideal endpoints

The exact recovery does not require endpoint preparations. With the block-symmetric single-detector construction, let \(t_{A0},t_{A1}\) be the shifted total-energy distributions of the local silent outputs, where the shifts subtract the source energies the eraser is to restore. Define \(t_{B0},t_{B1}\) in the other detector. The two logical profiles are
\[
 T_0=t_{A0}*t_{B1},\qquad T_1=t_{A1}*t_{B0}.
\tag{2}
\]
For identical detectors \(T_0=T_1\) by commutativity of convolution. Orthogonality of the local silent columns inside each total-energy block implies orthogonality of the two joint logical columns inside each joint block. Thus the conserving block eraser of the [single-detector recovery theorem](silent-energy-record-eraser.md) attains perfect logical Bell recovery without a second reference. A source-independent probability of silence and independent detector preparation are essential to this statement.

For imperfectly matched profiles, the optimum heralded exact recovery probability and deterministic coherence factor are \(\sum_n\min(T_0(n),T_1(n))\) and \(\sum_n\sqrt{T_0(n)T_1(n)}\), respectively, under the same block-orthogonality condition. In particular,
\[
 {\rm TV}(T_0,T_1)\le
 {\rm TV}(t_{A0},t_{B0})+{\rm TV}(t_{A1},t_{B1}),
\tag{3}
\]
by convolution contraction and the triangle inequality. Equation (3) gives a conservative calibration of recovery error for shaped profiles. At exact delta-function endpoints, rest tags at unequal gaps have disjoint supports however small the spacing mismatch. Finite spectral width or an additional coherent resource changes those calibrated distributions. Also, a mismatched preparation frequency for the original two source qubits spoils the fixed-energy encoding and is a separate control.

## 4. What more identical detectors can recover

Take \(n\) identical endpoint detectors and condition on all silent flags. An input word of Hamming weight \(w\) lies at source energy \(w\Delta\) and goes to apparatus–source total energy \(dw\Delta\). Thus every state in the corresponding fixed-weight subspace, of dimension \(\binom n w\), can be perfectly erased back to the source, while placing the rest at \((d-1)w\Delta\). This is an energy-conserving block map on mutually orthogonal word states. The acceptance of all silence is \(d^{-n}\) in the endpoint model. An arbitrary input across different weights retains no coherence across them after an eraser that returns the original basis states and discards its energy-bearing rest. Even allowing a general deterministic conserving eraser, the contribution to Bell fidelity from two distinct weights is zero because their required rest energies are unequal. For a maximally entangled input over the whole \(2^n\)-dimensional register the optimal fidelity to that input is then \(\binom{2n}{n}/4^n\), the sum of squared weight-sector fractions. Pairing the detectors makes the logical energy difference vanish in the tested sector, without making the apparatus capable of erasing arbitrary energy superpositions.

The lab comparison can retain identical public silence flags and choose between a local tag readout and a joint readout of the equal-energy swap basis. Recovery in the joint arm tests whether the silent record was coherent across the two possible histories. The model does not furnish an intrinsic physical mechanism that makes a recorded successful click occur in an individual run.

Run [the numerical check](paired_silent_energy_eraser_check.py) with Python and NumPy. It verifies 231 cases for paired readout, imperfect matching, and block recovery.
