# Can two photons erase which detector emitted first?

17 December 2026 · [Gravity-shifted decay clock](gravity-decay-clock-selector.md) · [Finite timestamp resolution](finite-clock-reversal-bound.md) · [Protected-reference erasure](gravity-record-erasure-test.md)

Two emitters can exchange their emitted waveforms when the source path changes. A balanced beam splitter then gives a protected-reference reversal that needs only the two output photon numbers. Ordinary coherent emission returns a perfect Bell state in the model, even when neither emitted waveform is time-resolved. A record of which emitter went first can spoil this recovery without selecting a source path. The two effects give different photon-count and Bell-coherence signatures.

## Arrange the source alternatives to exchange the clocks

Prepare two identical emitters \(A,B\) with one excitation each. Hold the source in two alternatives such that the two detector conditions are exchanged. In the gravity proposal the clocks sit on opposite sides of the source positions and the potentials at \(A,B\) are interchanged. For a controllable surrogate use opposite calibrated frequency and damping changes. The model assumes independent vacuum output channels before a common beam splitter, identical collection under exchange, and no extra hidden record. The detector clocks and their propagation delays are referred to a common receiver.

On a complete two-photon trial the normalized joint photon state is \(|u\rangle=|f\rangle_A|g\rangle_B\) on one path and \(|v\rangle=|g\rangle_A|f\rangle_B=S|u\rangle\) on the other, with \(S\) the two-mode exchange of internal photon waveforms. The states \(f,g\) can have different envelope, phase and frequency. Conditional on both photons emitting, both atoms end in the same internal state, and any deterministic source phase can be calibrated. Let \(D=|\langle f|g\rangle|^2\).

With matched stops and instantaneous rates \(r_+\kappa(t),r_-\kappa(t)\), the probability that neither emitter has emitted by exposure \(U\) is \(e^{-(r_++r_-)U}\) on either source path, with \(U=\int\kappa(t)dt\). The time of the first emission from either emitter therefore has identical statistics on the two source paths. If its port is known, it has different positive likelihoods on both paths for both rates positive. A proposed first-emission source projection with a rate proportional to the source populations produces the Born weights for a completed first emission. A label in a later source analyzer would then read that projection. Source selection here is a separate premise. The first-emission clock and the two-photon acceptance give neither exact path evidence by themselves.

## Use a joint optical count as an eraser

Prepare a Bell state of the source and an isolated reference. At the beam splitter, two photons in one output port correspond to the symmetric projector \(\Pi_+=(I+S)/2\). A coincidence across output ports corresponds to \(\Pi_-=(I-S)/2\). One photon per input, complete two-photon detection, matched optical transfer and measurement of output number are assumed. The relation is the optical \(\mathrm{SWAP}\) test. [Hong, Ou and Mandel](https://doi.org/10.1103/PhysRevLett.59.2044) · [García-Escartín and Chamorro-Posada](https://arxiv.org/abs/1303.6814).

For either count \(m=\pm1\), \(\Pi_m|v\rangle=m\Pi_m|u\rangle\). So the source and reference are in \((|00\rangle+m|11\rangle)/\sqrt 2\), irrespective of the detailed photon waveforms left in that sector. A source phase flip for coincidences returns the initial Bell state. The probabilities of the two counts are \((1+mD)/2\) on either source path. Even when \(D=0\) and the photon states from the two clocks are orthogonal, each count is usable in this protocol. The joint count reads exchange symmetry. It does not read the source path.

A source projection at first emission leaves the source side separable from the reference on the two-photon sector. Beam splitting, counts and local feedback on the source side give conditional Bell fidelity at most \(1/2\), even with postselection. This conclusion does not depend on the photon states produced after a projection. Compare the Bell fidelity on the two-photon sector and report the measured acceptance across all trials. No selection at the emitters is needed to explain the retained parity count under the ordinary model.

## Distinguish a record of the first emitter from a source selection

An ordinary hidden record can spoil the interference even when the source path remains coherent globally. On the two-photon sector let \(R_A\) and \(R_B\) project onto the continuous regions \(t_A<t_B\) and \(t_B<t_A\) of incident temporal modes after calibrating delays. They sum to the identity up to zero-probability ties, and \(S R_A S=R_B\). If some environment stores which input emitted first, model its two normalized states as having real overlap \(\eta\in[0,1]\). The reduced channel multiplies off-diagonal blocks between the two order regions by \(\eta\). An orthogonal record has \(\eta=0\). It leaves same-order blocks intact.

Since \(R_A S R_A=R_B S R_B=0\), the order-record channel sends the swap observable to \(\eta S\) in the adjoint picture. The measured imbalance between bunching and coincidence on the two-photon sector is therefore \(V_{\rm count}=\eta D\). The phase-corrected Bell fidelity is \((1+\eta)/2\) with ordinary source evolution. Coarse input-order recording is enough to change both quantities, even though it records no exact source path.

In a model with a separate source-only projection on a fraction \(\alpha\) of the accepted pairs, the reduced source off-diagonal term is multiplied by \(1-\alpha\), leaving order records and each path's photon state unchanged. It gives

\[
V_{\rm count}=\eta D,\qquad 2F_{\rm Bell}-1=(1-\alpha)\eta .
\]

Thus if \(D>0\), calibrated photon overlap and observed output counts determine the order-record reduction independently of the Bell test. If \(\eta>0\), the remaining Bell deficit constrains \(\alpha\) in this model. A complete order record gives zero for both contrasts. A complete source-only choice with no order record erases the Bell contrast while preserving the count imbalance. An event law that also writes a clock or other ordinary tag requires further calibration. A mixed output, a complex or waveform-dependent tag or additional path leakage can invalidate the two-parameter fit. [Hidden-record obstruction](first-emission-leakage-calibration.md).

## Fix a synthetic benchmark and independent controls

For \(r_+=1.2\), \(r_-=0.8\), deadline \(U=3\) and one radian of frequency difference per unit exposure, the truncated exponential waveforms give \(D=0.597563\). In the ideal collection model the pair probability per attempt is \((1-e^{-3.6})(1-e^{-2.4})=0.884437\). With no order marker, **79.88%** of pairs bunch and the protected Bell fidelity is **100%**. An order marker of overlap \(\eta=0.8\) gives **73.90%** bunching and **90.00%** Bell fidelity. Adding source projection on \(30\%\) of those accepted pairs preserves that bunching fraction and gives **78.00%** Bell fidelity. These are calculations.

Calibrate the two reciprocal waveforms on each held path, including delay, loss and multiphoton contributions. Use a synthetic early/late implementation to inject a known input-order tag, and a separate deliberate source projection for a positive control. Retain both kinds of two-photon counts, apply the calibrated phase feedback, and record pair failures as well as accepted pairs. Run a matched control with no redshift difference. A direct gravity test also needs held source alternatives, a measured frequency or decay effect and a bound on unobserved path records. Interference of photons with different frequencies has been observed, and optical-clock redshift has been measured in other arrangements. The two-clock reversal with a protected source has not been run here. [Legero et al.](https://arxiv.org/abs/quant-ph/0406096) · [Bothwell et al.](https://www.nature.com/articles/s41586-021-04349-7).

The [checker](swapped_photon_emission_echo_check.py) verifies the optical exchange measurement, the order-record formulas and the numerical benchmark. [Saved check output](results/swapped-photon-emission-echo.txt).
