# Can the emitted microwave signal account for a detector’s lost phase?

In a dispersive superconducting-qubit detector, a microwave pulse leaves the cavity and reaches an amplifier. Measuring the pulse in one quadrature reveals which qubit state changed the field. Measuring a conjugate quadrature supplies a phase correction instead. De Lange et al. used this correction in real time and recovered qubit coherence across the full ensemble. This identifies a physical carrier of the recoverable disturbance: the outgoing electric field. The same data bound a compulsory earlier choice of the qubit's energy state, and a calibration of the remaining microwave ports would tighten the test. [Published experiment](https://doi.org/10.1103/PhysRevLett.112.080501), [figures and supplement](https://arxiv.org/pdf/1311.5472)

## Recompute the constraint from the published feedback scan

Let $V=|\langle X\rangle+i\langle Y\rangle|$ be the qubit's transverse Bloch-vector length. The experiment measured it with the drive off ($V_{\rm off}$), with the drive on but without tracking the phase ($V_{\rm open}$), and with the drive and phase correction on ($V_{\rm corrected}$). At 0.4 V, Figure 2 reports that following the integrated microwave quadrature increases $V$ from 0.40 to 0.56. The pulse lasts 500 ns and the field acquisition window is 1.25 µs. The controller changes the phase of the analysis rotation instead of replacing the qubit state. [Figures 2–3](https://arxiv.org/html/1311.5472)

The table follows from the six vector-marker centers in Figure 3(b). Its axes are $V_{\rm open}/V_{\rm off}$ and $V_{\rm open}/V_{\rm corrected}$, so their ratio gives the corrected visibility relative to the no-drive reference. The dashed line in Figure 3(a) gives $V_{\rm off}\simeq0.785$. Use the Figure 3 values together, since the illustrative 0.40 and 0.56 in Figure 2 need not be exactly the same averages. These are published figure point estimates without shot-level uncertainties.

| Microwave drive setting (V) | Corrected visibility | Relative to drive off | Upper sharp fraction from absolute visibility | Upper sharp fraction with matched baseline |
|---:|---:|---:|---:|---:|
| 0.2 | 0.715 | 0.910 | 28.5% | 9.0% |
| 0.3 | 0.651 | 0.829 | 34.9% | 17.1% |
| 0.4 | 0.568 | 0.724 | 43.2% | 27.6% |
| 0.5 | 0.472 | 0.600 | 52.9% | 40.0% |
| 0.6 | 0.383 | 0.487 | 61.7% | 51.3% |
| 0.7 | 0.296 | 0.377 | 70.4% | 62.3% |

An earlier exact energy-state projection in a state-preserving coupling erases the input phase on the affected trials. A subsequent phase correction cannot restore it. Since each unaffected trial can contribute at most one unit of visibility, the unconditioned recovered visibility bounds the unaffected fraction from below. The absolute column treats the reported transverse signal as visibility of the phase transmitted through this instrument. The matched-baseline column additionally assumes a common independent multiplicative loss of contrast between preparation and readout, represented by the drive-off signal. Correlation between the loss and an early event can defeat this normalization. The published experiment uses one initial Ramsey phase. Repeating with opposite and quadrature-shifted Ramsey phases, or with a protected reference qubit, would independently certify that the analysis transmits the input phase and bound phase created by imperfections in the controls. The bound concerns a projection on the qubit's energy state before feedback within the state-preserving interval.

## Calibrate the ordinary records before bounding an extra selection process

Consider the stage from preparation through the emitted pulse, with the two qubit labels preserved in the tested interval. Denote the accessible output field by $A$ and the calibrated output field set aside during recovery by $L$. Other unmeasured degrees of freedom may be present. On the two eigenstate preparations, calibrate the joint field states to have fidelities at least $1-\epsilon_i$ with pure targets $|a_i\rangle|\ell_i\rangle$, for $i=0,1$. The fidelity here is the expectation of the projector onto the target. Set $d=|\langle\ell_1|\ell_0\rangle|$.

Allow a sharp early outcome branch with probabilities $1-q_i$ on the two basis preparations. The event may depend on the label and the prior record. In a coupling that preserves the labels through the tested interval, an exact earlier projection contributes zero to the linear transfer of the input coherence. On an equal superposition the selected fraction is $p=1-(q_0+q_1)/2$. Write $q=1-p$. For the surviving operation, the joint block matrix on the output fields has the form

$$
\begin{pmatrix}\sigma_0&K\\K^\dagger&\sigma_1\end{pmatrix}\succeq0,
\qquad \operatorname{Tr}\sigma_i=q_i.
$$

Here $K$ is the output field operator multiplying the input off-diagonal element. An input phase recovery test (all records included) has visibility $C=|\operatorname{Tr}[(B_A\otimes I_L)K]|$ for a contraction $B_A$. For example, a readout with effects $M_y$ followed by a phase correction chosen from record $y$ gives $B_A=\sum_y e^{i\theta_y}M_y$. This is a contraction because the effects sum to the identity and the phases can be represented as a diagonal unitary on a dilation of the readout.

If the targets are exactly pure, positivity forces $K$ to be proportional to $|a_0\ell_0\rangle\langle a_1\ell_1|$. The proportionality has magnitude at most $\sqrt{q_0q_1}$ by positivity of the two-by-two surviving block. It follows that

$$ C\le d\sqrt{q_0q_1}\le dq. $$

Thus if $d>0$, $p\le1-C/d$. The ceiling is attainable by a state-preserving instrument that distributes the selection probability equally between labels. For coherent output pulses the accessible field states can be read in a quadrature perpendicular to their displacement difference, giving equal probability densities and a record-dependent relative phase. Correcting that phase attains the accessible-field factor one. The loss overlap $d$ remains. [Environment-assisted correction](https://arxiv.org/abs/quant-ph/0209025), [homodyne phase correction in circuit QED](https://arxiv.org/abs/1202.2386)

For imperfect calibrations let $P_i=|a_i\ell_i\rangle\langle a_i\ell_i|$. Each surviving diagonal block is a positive part of the total calibrated output for its input, so $\operatorname{Tr}[(I-P_i)\sigma_i]\le\epsilon_i$. A positive two-by-two block has $K=\sqrt{\sigma_0}\,F\sqrt{\sigma_1}$ for a contraction $F$. Cauchy–Schwarz in the Hilbert–Schmidt norm applied to $(I-P_0)K+P_0K(I-P_1)$ then gives

$$
\|K-P_0KP_1\|_1\le\sqrt{\epsilon_0q_1}+\sqrt{\epsilon_1q_0}
\le\sqrt{2q(\epsilon_0+\epsilon_1)}.
$$

The projected term still has magnitude at most $d\sqrt{q_0q_1}$ in the recovery test. Therefore $C\le dq+\sqrt{2q(\epsilon_0+\epsilon_1)}$. Given a lower bound on $C$ and upper bounds on $d$ and the two errors, invert this inequality to bound $p$. For illustration, a calibrated $C=0.685$ and $d=0.72$ leave at most 4.9% room for a sharp choice with exact pointer calibration. With error ceilings of $10^{-4}$ per label this example gives 7.5%. These are example inputs. The published experiment did not report these independent port calibrations. Its feedback efficiency was inferred from qubit visibility and cannot supply an independent check of the unexplained part of that visibility.

## Locate the physical record with independently varied collection

Use the same cavity drive and place a calibrated routing element after the pulse leaves the cavity, with reverse isolation checked to keep the cavity interaction fixed. Let $\nu$ be the fraction sent to the phase readout. If the pulse is coherent and the alternative output amplitudes before the splitter are $\beta_0(t),\beta_1(t)$, the unused port then contributes a known overlap

$$ d(\nu)=\exp\!\left[-\frac{1-\nu}{2}\int|\beta_0(t)-\beta_1(t)|^2\,dt\right]. $$

Include any fixed rejected ports and residual cavity field in the measured overlap when practical. Independently calibrate each target pulse using basis-state inputs. Displace the calibration pulse by the negative of its target amplitude. A bound on the mean residual photon number in the calibrated modes also bounds the probability of a non-vacuum result and hence bounds the pointer infidelity. Use separate calibration runs on both ports. During the recovery runs read the accessible quadrature and apply only the phase correction. Use the complementary quadrature on separate repetitions to locate the readable energy-state information. A late routing selection can move the same emitted record between monitored and rejected ports without varying the source or its coupling.

If the corrected visibility tracks $d(\nu)$ and reaches it within calibration error, the transfer of phase information into those fields accounts for the tested dephasing, with the inequality above bounding any earlier exact selection. A common multiplicative deficit below $d(\nu)$ can come from another unobserved carrier or a phase-destroying event. A candidate physical law for the unique outcome must give an independent prediction for that residual, or a joint prediction for the additional carrier. The historical recovery already shows that processing emitted microwave noise can undo part of what looked like measurement-induced loss of phase. It leaves the law for one definite final outcome open.

Run `python homodyne_record_recovery_check.py 1311.5472.pdf` with NumPy and PyMuPDF. Use the [arXiv PDF](https://arxiv.org/pdf/1311.5472) whose SHA-256 is pinned in the script. The checker extracts both panels' vector coordinates and verifies the calibrated bound for exact pointer states and for perturbed states correlated with an extra environment.

The [traveling-pulse analysis](flying-microwave-record.md) tests whether the emitted field holds a quantum record through joint entanglement and works out a direct correlation measurement at that physical stage.
