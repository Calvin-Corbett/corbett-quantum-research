# What phase reference lets an emitted mode make one exact choice?

16 December 2026 · [Emitted-mode choice](loss-mode-choice-and-reversal.md) · [Energy-conserving readout](energy-conserving-repeatable-selection.md) · [Protected-reference erasure](gravity-record-erasure-test.md)

The emitted mode of the one-quantum force detector has no readable path information for an occupation-only receiver. A finite coherent phase reference can make exact labels available while the total excitation number is conserved. In the mixed emitted-mode model, two occupied reference levels never suffice for an error-free mark. Three consecutive coherent levels suffice, with a calculable success rate. This locates an explicit physical resource for the conclusive detector event. It does not turn the earlier emission into a path choice.

## Use a shared excitation budget for the measurement

Take the emitted states \(\rho_\pm=D(\pm\beta)(\eta|0\rangle\langle0|+\ell|1\rangle\langle1|)D(\pm\beta)^\dagger\) from the [force receiver](loss-mode-choice-and-reversal.md), with \(\ell=1-\eta\), \(0<\eta<1\), and \(\beta>0\). Both states mix two orthogonal displaced number states. The phase of the displacement is defined relative to the preparation control. Introduce a separate phase reference oscillator of the same gap \(\hbar\Omega\), prepared in \(|r\rangle=\sum_k c_k|k\rangle\) with a calibrated relative phase. The untouched Bell reference is a different system and never enters this measurement.

Require the analyzer's effects to commute with the total excitation number of the emitted mode and phase reference. It may use a final label register whose states are energy degenerate. The excitation-preserving readout can act independently in each total-number sector \(N\). Including the sector label in the analysis does not change the available statistics. The coherent reference is prepared in advance and is part of the readout's input resource. For an incoherent mixture of reference number states, these effects see only the emitted number populations. Those populations are identical on the two paths, since their states differ by number parity. This is an instance of the role of a phase reference in number-conserving measurements. [Bartlett, Rudolph and Spekkens](https://arxiv.org/abs/quant-ph/0610030) · [Ahmadi, Jennings and Rudolph](https://arxiv.org/abs/1209.0921).

For a pure reference the two support vectors of the plus state in sector \(N\) have amplitudes indexed by emitted occupation \(m\) and reference occupation \(N-m\). They are

\[
w_m=c_{N-m} e^{-\beta^2/2}\frac{\beta^m}{\sqrt{m!}},
\qquad \frac{m-\beta^2}{\beta}w_m . \tag{1}
\]

The two vector projectors have weights \(\eta,\ell\). The minus state has the same vectors with an alternating sign \((-1)^m\), and an extra global sign for the second vector. An exact effect must annihilate the rival support. If only one occupied reference level contributes to a sector, both supports coincide with that one-dimensional space. If two contribute, the two values of \((m-\beta^2)/\beta\) are distinct. Each pair of vectors then spans the whole supported two-dimensional sector. The zero-error probability is again zero. This proves the obstruction for a reference supported on any two excitation numbers, even with phase coherence or arbitrary abstention. It uses the positive weights of both mixed components. [Rudolph, Spekkens and Turner](https://arxiv.org/abs/quant-ph/0303071).

## Three consecutive reference levels give an exact receiver

Prepare \(|r\rangle=(|0\rangle+|1\rangle+|2\rangle)/\sqrt3\). In each \(N\ge2\) sector the allowed emitted occupations are \(m=N-2,N-1,N\). The plus support has a unit normal proportional to \((1/w_{N-2},-2/w_{N-1},1/w_N)\), because the second difference of a constant or linear function on three consecutive integers vanishes. The minus normal differs by the alternating parity sign. Write

\[
A_N=\frac{1}{w_{N-2}^2}+\frac{1}{w_N^2},\qquad
B_N=\frac{4}{w_{N-1}^2} .
\]

The two normals have absolute overlap \(s_N=|A_N-B_N|/(A_N+B_N)\). For the two conclusive effects, take the two rival-normal projections with common prefactor \(1/(1+s_N)\), leaving a positive inconclusive effect. This prefactor is optimal for balanced reporting in this sector. Reflection exchanges the two path hypotheses, so averaging any equal-prior optimum with its reflected version makes the two prefactors equal without changing the mean yield. The largest eigenvalue of the sum of the two unit-rank projectors is \(1+s_N\). Positivity of the inconclusive effect then gives the upper bound, attained by the stated prefactor.

Computing the overlap of each normal with the two true-state vectors in (1) gives the optimal equal held-path success probability contributed by this sector,

\[
q_N=\frac{8}{\max(A_N,B_N)}
       \left[\eta+\ell\left(\frac{N-1-\beta^2}{\beta}\right)^2\right],
\qquad q=\sum_{N\ge2}q_N . \tag{2}
\]

These contributions are probabilities on all input trials, with no renormalization by the sector count. Ancillas and a binary label register can implement these effects by a block-diagonal dilation with an additional inconclusive flag. In the ideal model the dilation can preserve the entire total-energy distribution. An actual conclusive latch then gives a definite original label with probabilities \(q p_+\), \(q p_-\) for initial source weights \(p_+,p_-\). The scale \(q\) is the same on each path, so conclusive marks have the Born proportions. With fresh reference and probe states and no source path transfer, the first conclusive attempt has survival \((1-q)^n\) after \(n\) attempts. The analyzer has an explicit way to make an exclusive record. The occurrence of a physical projection on that record is still the extra event rule.

If the same three-level reference is dephased in the number basis, its number statistics and mean energy are identical. It nevertheless supplies zero path information to this analyzer. More generally, if its density matrix has full rank on the three-level span, the conditional support in each total sector fills the accessible sector for both inputs. Projecting the product support contains every occupied \(|m,N-m\rangle\), since the displaced vacuum amplitude is nonzero at every \(m\). Thus any full-rank contamination of this kind removes strictly exact labels even when some approximate path information remains. The exact model requires the stated coherence and support of the ready reference, not an energy budget alone.

## Check the rate and the timing of a possible physical choice

At \(\eta=\ell=1/2\) and unit input displacement difference, the emitted amplitude is \(\beta=1/(2\sqrt2)\). Equation (2) gives **7.696%** exact marks with the equal three-level reference. The total-number sector \(N=2\) contributes **6.499%** on its own. The previous [unrestricted emitted-mode measurement](loss-mode-choice-and-reversal.md) can give **19.723%** at this displacement. That comparison and the number-dephased control distinguish an available optical mode from a calibrated, finite detector that can actually report a label.

Prepare the source with its isolated Bell reference. Keep the emission fixed, then choose the emitted-mode analyzer. A number-count analysis with source-controlled recovery can give unit all-trial Bell fidelity in the ideal [monitored model](monitored-loss-force-selector.md). The coherent finite reference in the alternative arm supplies the calibrated exact marks. If emission itself had already made the original path definite on the full fraction of runs that this later receiver can certify, the number-count recovery would have fidelity at most \(1-q/2=\mathbf{96.152\%}\). This is a bound on a specified early-selection rule, with the same emission fixed before choosing either analyzer. Exact readout with a later reference does not establish that early rule.

Use a phase-randomized reference at fixed number populations, known wrong-port injections, loss monitoring, and force-off controls. For a gravity version, the ordinary force producing the displacement and the retention of the emitted mode would need separate calibration. The quantitative predictions here are for the finite-reference model. The proposed gravity experiment remains unrun. [Protected-reference control](gravity-record-erasure-test.md).

The [checker](emitted_mode_finite_phase_reference_check.py) verifies the rank obstruction and the three-level effects, computes the sector weights and fidelity ceiling, and checks the dephased reference control.
