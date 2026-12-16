# Can an exact finite-range click conserve energy?

16 December 2026 · [Momentum conservation at a relative latch](relative-latch-anchor-selection.md) · [Compact selection law](finite-range-click-boundary-wait.md) · [Protected-reference erasure](gravity-record-erasure-test.md)

The relative click can conserve momentum, but its exact spatial cutoff needs arbitrarily high relative momenta in the selected output. In a closed free-readout model, exact preservation of the total-energy distribution rules out this click if the ready apparatus has either a sharp energy ceiling or a finite exponential moment of total energy. A measured bound on the initial high-energy tail gives a quantitative limit on how often an exact click could occur. The result concerns compact localization as the mechanism for choosing a path.

## Specify what energy conservation means at the click

Use the [relative latch](relative-latch-anchor-selection.md). The two mechanical bodies are the pointer with mass \(m_m\) and the physical anchor with mass \(m_Z\). Their relative position is \(r=Y-Z\), with canonical relative momentum \(p_r\) and reduced mass \(\mu=m_m m_Z/(m_m+m_Z)\). Before and after the proposed click, suppose the same freely resolved total energy takes the additive form

\[
H=\frac{p_r^2}{2\mu}\otimes I+I\otimes H_{\rm rest},\qquad H_{\rm rest}\ge0 . \tag{1}
\]

Include the center-of-mass energy, battery, controller, and other retained energy carriers in the rest system. The energy zero is chosen so that the rest Hamiltonian is nonnegative. Equation (1) is a boundary condition for this test. The interaction can act during the event. A permanently confining potential or an unaccounted drive at the readout falls outside the free-readout premise.

Require that the unread instrument preserve the distribution of \(H\) on the calibrated input, including its high-energy probabilities. A closed energy-preserving unitary and a mark that does not itself add energy can satisfy this. Conservation of the mean alone is a weaker premise. The mark can be correlated with energy. We allow it to use rare high-energy sectors, subject to the same conserved total distribution across all trials.

A conclusive mark \(b\) of the proposed law says that the conditional output is strictly confined to \(I_b=[b-w,b+w]\) in \(r\). The earlier operator \(f(r-b)\) enforces this support and gives mark density \(\|f(r-b)\Psi\|^2\) at the scheduled event. If the held path intervals, after allowing for the ready pointer and anchor uncertainty, give disjoint marks, one click then removes the other source path with the original Born probabilities. This update and its actual occurrence are the candidate's physical postulates. We ask whether an included energy reservoir can supply that update under (1). The bare multiplicative update leaves total momentum unchanged and adds mean relative kinetic energy \(\hbar^2\int|f'|^2/(2\mu)\) per hit. [Spontaneous localization and energy increase](https://arxiv.org/abs/1408.6115) · [Recoil derivation](relative-latch-anchor-selection.md).

## A quantitative bound from a finite energy calibration

Let \(\epsilon=\Pr_{\rm in}(H>E_*)\) bound the total preparation tail above an energy \(E_*\). Set \(p_*=\sqrt{2\mu E_*}\) and \(c=wp_*/\hbar\). Write \(P_I\) for the position projector onto an interval of half-width \(w\) and \(P_*\) for the relative-momentum projector onto \([-p_*,p_*]\). The greatest possible concentration in both windows is controlled by

\[
\|P_*P_I\|^2=\lambda_0(c)<1 . \tag{2}
\]

Here \(\lambda_0(c)\) is the largest eigenvalue of the operator on \([-1,1]\) with kernel \(\sin[c(x-y)]/[\pi(x-y)]\). The kernel comes from Fourier transforming the momentum cutoff and rescaling the position interval. The operator is compact. If its norm were one, an eigenvector would give a nonzero state of both bounded position support and bounded momentum support. The inverse Fourier transform of a band-limited state is analytic and cannot vanish outside the position interval. This proves strict inequality for every finite \(c\). The concentration eigenvalue is a standard result. [Slepian and Pollak](https://doi.org/10.1002/j.1538-7305.1961.tb03976.x).

Every conditional state that is exactly confined after a mark therefore has at least \(1-\lambda_0(c)\) of its probability in \(|p_r|>p_*\), including states entangled with the rest of the apparatus. Since the additional energies in (1) are nonnegative and commute with relative kinetic energy, that momentum sector is contained in \(H>E_*\). Let \(q\) be the total probability of the exact conclusive marks, including all possible record centers. The output high-energy probability must be at least \(q[1-\lambda_0(c)]\). Applying conservation of the unread total-energy distribution gives

\[
q\le\min\!\left(1,\frac{\epsilon}{1-\lambda_0(c)}\right) . \tag{3}
\]

A strict finite energy ceiling gives \(q=0\). A light measured tail still gives a finite bound. For \(c=1\), \(\lambda_0=0.57258178\). Thus if at most **1%** of ready trials exceed \(E_*\), at most **2.34%** of trials can carry an exact compact mark. For \(c=2\), the same initial tail permits at most **8.37%** with \(\lambda_0=0.88055992\). These examples use known width and reduced mass. A report above the bound conflicts with the compact output, conservation, or the calibrated energy tail.

Strict spatial zeros cannot be established by a finite number of trials. For a real window calibration, suppose every accepted conditional output is inside its recorded interval with probability at least \(1-\eta\). Splitting its state into the momentum band and its complement gives \(\|P_I\psi\|\le\sqrt{\lambda_0}+\|(I-P_*)\psi\|\). The argument also applies using a purification for mixed outputs. Replace \(1-\lambda_0\) in (3) by \((\sqrt{1-\eta}-\sqrt{\lambda_0})_+^2\) to obtain a sufficient finite-precision bound, whenever its denominator is positive. The sharper bound (3) applies to the exact support hypothesis.

## Even some reservoirs without an upper energy cutoff fail

Suppose instead that \(\operatorname{Tr}[\rho_{\rm in}e^{\beta H}]<\infty\) for some \(\beta>0\). Exact conservation of the unread energy distribution gives the same finite moment on output. The exponential moment of each normalized conditional output is nonnegative. Its average over records is finite, so it is finite on almost every record. By (1), each of those output states also has finite exponential moment of the relative kinetic energy.

To see why that excludes a compact mark, consider a pure component of one such output, with a relative momentum wave function \(\widehat\psi(p)\) taking values in the rest Hilbert space. Its squared norm in momentum is integrable with weight \(e^{\beta p^2/(2\mu)}\). Cauchy–Schwarz then makes \(\int e^{ipz/\hbar}\widehat\psi(p)\,dp\) and its derivatives converge uniformly on bounded complex sets. The Gaussian weight defeats the factor \(e^{|p\operatorname{Im}z|/\hbar}\). The position wave function is entire and cannot vanish identically on a real open interval unless it is zero everywhere. This applies to each nonzero pure component of a mixed state of finite exponential moment. An exact compact record therefore has zero probability under this preparation and conservation rule.

The obstruction does not require a maximum energy. It requires the stronger preparation statement about the tail. Finite mean energy alone still allows a compact wave packet with unbounded momentum support. The result also leaves open an energy-compatible choice between discrete internal labels that does not need a compact relative position output. The [finite-dimensional energy-reference construction](energy-conserving-repeatable-selection.md) provides an example with a different measurement mechanism.

## Read out the energy and reversibility controls

For a proposed gravity version, calibrate the total high-energy tail at the free-readout boundary on separate matched preparations. Specify which pointer, anchor, battery and control modes can supply energy. Measure the spatial window and the rate of marked trials independently. Varying the allowed energy and the relative window width changes \(c\) in (3). A coherent force probe can be reversed with the source entangled with an isolated reference. A genuine exclusive record destroys that branch coherence. Reverse all accessible pointer and anchor outputs and compare with injected ordinary recoil and matched force-off runs. This separates the energy budget for making an exact record from the test for irreversible selection. The closed free-readout assumptions and the proposed gravity test remain unverified experimentally here. [Protected-reference erasure](gravity-record-erasure-test.md).

The [checker](compact_jump_energy_tail_bound_check.py) computes the concentration eigenvalues using two representations, checks the numerical event-rate limits, and tests the cutoff scaling and finite-precision inequality.
