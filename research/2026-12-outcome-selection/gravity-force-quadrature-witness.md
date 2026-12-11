# Can ordinary probe readings test an early gravitational outcome?

The [mirror-force parity test](gravity-mirror-probe-parity.md) needs a rare output from the source interferometer. The same apparatus admits a test that takes ordinary position and momentum data on every trial, with no parity receiver. The test can certify entanglement between the source and the probe with arbitrary separable mixtures as its null. For the proposed gravity geometry it improves the readout requirements. The weak coupling still imposes an ideal trial cost of order \(10^{11}\).

## An exact bound for ordinary readings

After the force interaction, choose one of the source Pauli measurements \(X,Y,Z\), with \(Z\) distinguishing the two occupied locations. On the probe, \(Q,P\) are position and momentum in vacuum rms units, with \([Q,P]=2i\). Record signed quadrature values together with the source outcomes. Define \(C=\langle X\rangle\), \(A=\operatorname{Cov}(Y,Q)\), \(B=\operatorname{Cov}(Z,P)\), and \(E=\operatorname{Var}(Q)+\operatorname{Var}(P)-2\). Use the same calibrated probe mode in both settings. A separable state must obey

\[
 |A|+|B|\le \sqrt{(1-|\mathbf r|^2)E},
 \qquad \mathbf r=(\langle X\rangle,\langle Y\rangle,\langle Z\rangle).
 \tag{1}
\]

The weaker version with \(1-C^2\) in place of \(1-|\mathbf r|^2\) uses just one source mean. For a product mixture with weights \(w_j\), each cross covariance is a covariance of conditional means. The sum of the variances of the conditional means of \(Y\) and \(Z\) is at most \(1-|\mathbf r|^2\) by the qubit Bloch bound and Jensen's inequality. On the probe each component has \(\operatorname{Var}_j(Q)+\operatorname{Var}_j(P)\ge2\) by the uncertainty relation. By total variance, the sum of the variances of its conditional displacement means is at most \(E\). Center the means and apply Cauchy–Schwarz to the two-component source and probe vectors, absorbing the two signs into the latter. This proves (1).

The bound using \(C\) is tight at vanishing \(Y,Z,Q,P\) means. At any fixed \(C,E\), mix two source Bloch states with components \(X=C\) and transverse components \(\pm\sqrt{1-C^2}\), with oppositely displaced coherent probes of displacement length \(\sqrt E\). Align the displacements with the chosen transverse axis. That gives equality with either term alone. Mixing the two constructions gives equality at any desired split of the sum between the two terms. The null includes classical measurement and feedback across an initially separable source–probe pair when the interaction uses only local operations and a classical link. Attributing an observed violation to gravity additionally requires ruling out stray quantum couplings and preexisting entanglement. The test uses trusted local measurements. It is a moment witness, related to the broader [moment-inequality approach to entanglement](https://arxiv.org/abs/quant-ph/0507168) and to [gravitational source–oscillator proposals](https://doi.org/10.1103/PRXQuantum.2.030330).

## Predicted signals and the selection fraction

Use the balanced source and an uncorrelated thermal probe with quadrature variance \(v=2\bar n+1\). To linear order in the spatial dependence of the force, the signed force impulse has unitary \(U=\exp(i\kappa ZQ/2)\), with the two classically calibrated momentum shifts \(\pm\kappa\). Allow source coherence to be multiplied by a real \(\nu\in[0,1]\) during the interaction. The displacement transformation gives \(U^\dagger P U=P+\kappa Z\). The source rotates about \(Z\) by a \(Q\)-dependent angle, so \(\langle Q\sin(\kappa Q)\rangle=v\kappa e^{-v\kappa^2/2}\) for the thermal quadrature. Before local probe loss,

\[
C=\nu e^{-v\kappa^2/2},\qquad
 |A|=v|\kappa| C,\qquad
 |B|=|\kappa|,\qquad
 E=2(v-1)+\kappa^2.
 \tag{2}
\]

\(B\) verifies that ordinary momentum transfer occurred. \(A\) tests whether a read of the conjugate position quadrature still correlates with the source phase. A complete early path projection removes that phase correlation in the specified force model without altering \(B\) when it preserves the source populations and the per-path force. For a fraction \(q\) of arbitrarily path-dependent sharp projections before the pulse, the unselected source density has trace \(1-q\) and coherence magnitude at most \((1-q)/2\). With the probe initially independent of the selection and the same controlled impulse and aligned final source analyzer on all trials, this gives

\[
 q\le 1-\frac{|A|}{\sqrt\eta\,v|\kappa|e^{-v\kappa^2/2}},
 \tag{3}
\]

where \(\eta\) is the separately calibrated probe power transmission after the pulse. This is a bound on a defined early-selection process, conditional on the dynamics used to calibrate the denominator. An actual measurement would use a lower confidence limit for \(|A|\), an upper limit for that denominator and a separate bound on any spurious phase–position correlation. An uncontrolled force on the probe correlated with the source analyzer can invalidate this inference. Ordinary phase noise can also reduce \(A\). A low value therefore does not by itself identify an outcome process.

With vacuum entering the probe loss port, \(A,B\) are multiplied by \(\sqrt\eta\), \(E\) by \(\eta\), and \(C\) is unchanged. Thus the sign of the ideal violation survives at any \(\eta>0\). The measured signal and the statistical power still shrink as \(\eta\) falls. For a vacuum probe, condition (1) in this force model reduces under the null to \(1+C\le\sqrt{1-C^2}\) after dividing by \(\sqrt\eta|\kappa|\). Every \(C>0\) violates it. A thermal readout environment contributes extra energy and changes that conclusion. At ideal source coherence and small \(\kappa\), the same witness works before extra thermal readout noise for \(v<2+\sqrt5\). This comes from \((1+v)^2>2v(v-1)\). With a mean initial occupation of just \(0.01\), the geometry below would still require total source visibility loss below \(4.6\times10^{-9}\). Ground-state preparation changes the tolerance qualitatively.

## What existing optical data and the gravity scale say

The controlled displacement and joint probe readout already have an optical realization. As a check of this particular witness, the verifier decodes the four color raster panels of Fig. 5 in [Hacker et al., arXiv v2](https://arxiv.org/pdf/1812.09604). Integrating the displayed joint Wigner panels in rotated vacuum units gives approximately \(|A|+|B|=1.98\) and the right side of (1) about \(2.03\). The displayed windows and color levels are finite and their moments lack shot-level uncertainty. They do not give a violation with this statistic at the plotted settings. The paper independently reports entanglement from the full reconstructed state. A negative result of this compressed witness is compatible with entanglement. The [paper's data-availability statement](https://www.nature.com/articles/s41566-018-0339-5#data-availability) specifies that the underlying data are available on request.

For the \(10^{-14}\,\mathrm{kg}\) source and \(10^{-20}\,\mathrm{kg}\) probe in the [mirror-force benchmark](gravity-mirror-probe-parity.md), \(\kappa=9.49\times10^{-6}\). For a near-vacuum probe, ideal source coherence and unit collection, the measured sum is approximately \(2\kappa\), whereas the population-level bound for a separable state with the same measured energy and visibility is of order \(\kappa^2\). In a simple design with one third of the shots each for source \(X\), \(YQ\), and \(ZP\), the leading standard deviation of the two-term sum near the predicted signs is approximately \(\sqrt{6/N}\). Its nominal five-standard-deviation signal scale is \(4.2\times10^{11}\) preparations. This ideal calculation uses the same settings for the energy estimates and excludes experimental drift, loss, uncertainty in the force calibration and a power guarantee. The readout avoids waiting for dark heralds. It retains the inverse-square cost of resolving the impulse.

An independent discrimination bound establishes that scaling even for unrestricted collective measurements on independent preparations, if the null includes all separable states. In the pure coherent model the closest product vector is the bright source times its normalized even probe state, with squared overlap \(1-P_D=(1+e^{-\kappa^2/2})/2\). The trace distance from that particular separable null over \(N\) copies is \(\sqrt{1-(1-P_D)^N}\). To achieve false-positive probability at most \(\alpha\) and power at least \(1-\beta\), that distance must be at least \(1-\alpha-\beta\). At \(\alpha=2.87\times10^{-7}\) and \(\beta=0.1\) in this geometry the necessary count is \(7.4\times10^{10}\). This bound uses the closest product state and holds for the uncalibrated separability test. Independently excluding that state by new calibration data, changing the state preparation or increasing the physical impulse changes the comparison.

The experiment would interleave the three source analyzers with probe quadrature measurements, measuring the two held-source responses and the source interference with the force turned off. A force-sign reversal should reverse both correlations. A separate no-source control checks the probe energy and cross-talk. A violation tests whether gravity carries coherent force information before the source readout. It would leave the later mechanism that produces one actual outcome open.

**Verification.** Run `python gravity_force_quadrature_check.py` with NumPy and SciPy. Passing the linked Hacker v2 PDF as an optional argument also reproduces the display-based integration with PyMuPDF.
