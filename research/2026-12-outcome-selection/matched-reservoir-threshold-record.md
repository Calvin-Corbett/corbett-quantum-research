# Can both lossy detector ports still give an exact outcome?

15 December 2026 · [Causal threshold receiver](causal-exact-threshold-record.md) · [Thermal purification receiver](thermal-reference-record.md) · [Protected-reference erasure](gravity-record-erasure-test.md)

Both ports of a detector can attenuate the signal and still preserve an exact path record if the noise entering them has the right joint quantum state. Changing only the phase of those noise correlations can remove every error-free label, while both individual ports and the source's unread interference remain identical. The lost modes also change how much coherence ordinary quantum mechanics can recover. That change can be calculated and checked separately from a proposed irreversible event.

## An explicit two-port detector with a matched noise supply

Use the [Gaussian threshold receiver](causal-exact-threshold-record.md) for the public clock. Its complementary signal writes a displacement \(\pm\alpha\) into mode \(H\), with no displacement in a reference mode \(I\). Before the write, \(H,I\) are a pure two-mode squeezed vacuum. Each marginal has occupation \(n>0\), and the conditional displacement changes only its mean. This is a preparation resource of the detector. It need not be present in an uncontrolled gravity bath.

Then pass \(H,I\) through separate beam splitters of intensity transmissions \(\eta_H,\eta_I\in(0,1)\). The unused inputs are a second, independently prepared two-mode squeezed vacuum with the same \(n\) and adjustable squeeze phase \(\theta\). Keep the two transmitted outputs and discard the two reflected outputs. Each individual port is a thermal attenuator with the same local environmental marginal for every \(\theta\). The source-field interaction, the threshold and the signal transmissivities do not change when \(\theta\) changes. The control is downstream of the source coupling, so its complete unread operation leaves the source marginal invariant.

Use dimensionless quadratures with vacuum covariance \(I_2/2\), and define \(a=n+1/2,\ c=\sqrt{n(n+1)}\). The centered covariance of the two received modes has diagonal blocks \(aI_2\), and its anomalous correlation is \(c\kappa\), with
\[
\kappa=\sqrt{\eta_H\eta_I}+e^{i\theta}\sqrt{(1-\eta_H)(1-\eta_I)}.
\tag{1}
\]
The reflected pair has the same diagonal blocks and coefficient \(\kappa_{\rm loss}=\sqrt{(1-\eta_H)(1-\eta_I)}+e^{i\theta}\sqrt{\eta_H\eta_I}\), of the same modulus. The displaced signal amplitude is \(\pm\sqrt{\eta_H}\alpha\) in the received pair and has magnitude \(\sqrt{1-\eta_H}|\alpha|\) in the reflected pair. These results follow by mixing the two input covariances with the two beam-splitter matrices. The correlated attenuator is an established communication model. Here its phase is used as a control for exact path reports and recoverable source coherence. [Gaussian-channel conventions](https://arxiv.org/abs/1110.3234) · [Pirandola, correlated noise in two-mode transmission](https://arxiv.org/abs/1210.2119).

Both symplectic eigenvalues of the received covariance are
\[
\nu=\sqrt{a^2-c^2|\kappa|^2}
=\sqrt{\frac14+c^2(1-|\kappa|^2)}.
\tag{2}
\]
Rotate the correlation phase to zero and undo a two-mode squeeze with \(\tanh(2r)=c|\kappa|/a\) to obtain two independent thermal modes of occupation \(\nu-1/2\). Equality \(|\kappa|=1\) occurs exactly when \(\eta_H=\eta_I\) and \(\theta=0\) modulo \(2\pi\). In (1), this requires equality in both the triangle inequality and the scalar product of the two unit transmission vectors. If either condition fails, both thermal factors have full support. Every nonzero positive effect of the two collected modes then has positive probability under both paths, even with an arbitrary joint detector or an independent ancilla. Thus the exact-label probability is zero for this receiver when the reservoirs are mismatched.

In this symmetric covariance family a separable Gaussian replacement environment of the same local occupation has anomalous correlation of modulus at most \(n\). The partial transpose has lowest symplectic eigenvalue \(a-|c_{\rm env}|\), which must be at least \(1/2\) for a separable state. At common transmission \(\eta\), the received correlation is then bounded by \(\eta c+(1-\eta)n<c\), and both received modes remain mixed. The aligned pure setting uses a nonseparable noise supply.

With equal transmission \(\eta\) and aligned squeeze phase, the two beam splitters commute with the common squeezing applied to both input pairs. Centered fluctuations of the received and lost pairs are independent in that setting, and each pair is pure. After undoing the squeezing, the total squared coherent amplitude per received path is \(\eta(2n+1)|\alpha|^2\). A passive combiner concentrates it into one mode, and a balanced splitter with a displacement in each arm gives one dark counting port for each of the two inputs. A click in a dark-port test excludes one path exactly. There is also an inconclusive outcome. The pure-state unambiguous success on either path is
\[
q_{\rm mark}=1-\exp[-2\eta(2n+1)|\alpha|^2].
\tag{3}
\]
This is the standard optimum for two pure coherent states with symmetric success. The physical comparison is the same two thermal attenuators used with two different joint noise preparations. [Banaszek, coherent-state receiver](https://arxiv.org/abs/quant-ph/9901067).

## Timing and what the click selects

Calibrate the complementary displacement as \(|\alpha(x)|^2=\rho x/8\) in terms of the normalized public clock \(x\) and its added variance fraction \(\rho\). The clock is upstream of the noise-supply phase and remains the Gaussian first-threshold clock of the [causal receiver](causal-exact-threshold-record.md). On its first flag at \(x\), use the detector in (3) once. With matched reservoirs the completed exact path probabilities at any deadline are the Born weights times
\[
Q(X)=\int_0^X
\left(1-e^{-\eta(2n+1)\rho x/4}\right)(-S_L'(x))\,dx,
\tag{4}
\]
where \(S_L\) is the survival at likelihood thresholds \(\pm L\). Both the clock survival and the accept probability conditional on a given clock value are the same on the two definite paths. If the hold lasts until the first attempt, the yield is \(1-\cosh(L/2)/\cosh(\tfrac L2\sqrt{1+\eta(2n+1)\rho})\). These are statistics of the specified receiver. Ordinary quantum mechanics implements a conclusive mark as a branch-exclusive effect. A model which treats the formation of that mark as an objective irreversible selection adds a physical event rule.

The exact readout bound concerns the modes actually collected by the detector. With mismatched reservoirs the underlying field or source could carry additional information. Nor can the presence or absence of a support kernel in the calibrated reduced state simply be declared an objective trigger. [Preparation-mixing obstruction](prepared-memory-selector.md). In practice a small mismatch gives a smooth increase in ordinary false counts. At equal \(\eta\), (2) gives
\[
\nu-\tfrac12=c^2\eta(1-\eta)\theta^2+O(\theta^4)
\]
near alignment. When an arm of the balanced split receiver is calibrated to have zero displacement, its false-click probability from this occupation alone is \(1-1/[1+(\nu-1/2)/2]\) for ideal on–off counts. This control uses the noise calibration in the actual decoded basis. It is separate from detector dark events.

## An independently calibrated protected-reference echo

At a chosen exposure prepare the source entangled with an untouched reference. The following benchmark uses a fixed exposure of the complementary detector, with the public clock disabled in the calibration or coherently erased. Keep all controllable detector modes and the undecoded record coherent in the reversal arm. Compare coherence recovered from the transmitted pair, with the reflected pair uncollected. Optimize over operations on the transmitted pair and the source in a common causal future. The branch overlap of the lost pair, quantified by its root fidelity \(B_{\rm loss}\), determines the best ordinary recovered Bell fidelity \((1+B_{\rm loss})/2\). In fact the transmitted cross block is the partial trace of the two pure total marker states over the lost pair, and its trace norm is the root fidelity of their lost marginals. A controlled alignment or an optimized eraser attains the trace-norm bound. [Protected-reference recovery](gravity-record-erasure-test.md).

The lost states have a common Gaussian covariance and a displacement difference in one mode. In the stated quadrature units \(B_{\rm loss}=\exp[-\Delta d^{\mathsf T}V_{\rm loss}^{-1}\Delta d/8]\), with \(\Delta d\) the difference of means. The single-mode part of \(V_{\rm loss}^{-1}\) is \(aI_2/(a^2-c^2|\kappa|^2)\), which gives
\[
B_{\rm loss}=\exp\!\left[-\frac{(1-\eta_H)|\alpha|^2 a}{a^2-c^2|\kappa|^2}\right].
\tag{5}
\]
This ordinary loss changes with \(\theta\). Identical local port calibrations and identical source-only interference do not establish identical recoverability. The joint noise covariance is needed, along with an independent check that the loss modes are the only uncontrolled coupling. [Banchi, Braunstein and Pirandola, Gaussian-state fidelity](https://arxiv.org/abs/1507.01941).

In the aligned setting the lost states are pure and factor from the received states on each path. If the dark-port write is followed by an objective path projection on every conclusive trial, the all-trial received cross block retains a fraction \(1-q_{\rm mark}\) of its trace norm, from the common inconclusive marker. The predicted optimized Bell recovery is \((1+B_{\rm loss}(1-q_{\rm mark}))/2\). Ordinary coherent marking and erasure gives \((1+B_{\rm loss})/2\). This comparison uses the same downstream settings and a coherence-preserving read of the mark registers in the reversal version. Any ordinary extra copy of a conclusive mark would need its own leakage control.

For \(n=1/2,\ \eta_H=\eta_I=1/2,\ |\alpha|^2=1/4\), the source-only unread fringe is \(e^{-1}=0.3679\) at either phase. At \(\theta=0\) the exact symmetric mark probability is \(0.3935\), the ordinary optimal Bell recovery is \(0.8033\), and the conclusive-projection model gives \(0.6839\). At \(\theta=\pi\) there is zero exact mark yield and the ordinary recovery increases to \(0.9412\). The change in ordinary recovery comes from the lost pair alone. Comparing phases without this calibration could misidentify ordinary record redistribution as an objective event.

An optical control would use two independent squeezers, matched couplers, a controlled relative pump phase, and covariance checks on both output pairs in separate runs. Phase-sensitive Gaussian sources and optical two-state conclusive receivers have been demonstrated separately. The threshold, reservoir match and protected-reference comparison here are proposed. [Jia et al., two optical entangled sources](https://arxiv.org/abs/quant-ph/0407024) · [Clarke et al., conclusive two-state readout](https://doi.org/10.1103/PhysRevA.63.040305).

The [checker](matched_reservoir_threshold_record_check.py) verifies the full four-mode covariance, loss-fidelity exponents, detector support boundary, and the two recovery predictions.
