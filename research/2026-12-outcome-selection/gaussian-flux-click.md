# Can the probability current supply a detector's first click?

**Result.** No finite Gaussian blur in time turns free Schrödinger current into an exact click rate on a continuous band of forward momenta. There is a three-mode example in which every two-mode test passes but the full current predicts a negative rate. Clipping it at zero gives different rates for two preparations of the same mixed state. A state-independent first-click law needs a defined detector interaction or another physical input that determines a positive click effect.

## 1. Which probability is flowing?

In the helium analysis the first detected charge is created at a material interface. A proposed shortcut is to identify the first click with the wave's incoming probability current through the interface, allowing for finite detector timing. Test this shortcut on free motion with strictly positive momentum. Quantum backflow is the established result that the signed current may still reverse under interference. The point here is whether a finite time resolution repairs it on a narrow band. [Surface conversion and the first record](surface-electron-record.md), [Vona, Hinrichs and Dürr on arrival time and current](https://arxiv.org/abs/1307.4366).

For orthonormal plane-wave modes in a box of length \(L\), take velocities \(v_i>0\), angular frequencies \(\omega_i=mv_i^2/(2\hbar)\), and boundary \(x=0\). The instantaneous current operator is obtained by evaluating \(\frac{\hbar}{m}\operatorname{Im}(\psi^*\partial_x\psi)\). Average it with a normalized Gaussian in time of rms width \(\sigma\), centered at the phase reference. The resulting matrix is

\[
J_{ij}=\frac{v_i+v_j}{2L}\exp[-\sigma^2(\omega_i-\omega_j)^2/2].
\]

Shifting the center only conjugates the matrix by a diagonal phase. The Gaussian grants arbitrarily long time tails and tests the exact current prescription with this window. Actual gates and absorbers need their own response. A physical click probability in a gate comes from a positive effect. In particular, averaging any genuine click rate with a nonnegative time weight preserves its positivity.

For a pair of modes, positivity is equivalent to

\[
e^{-\sigma^2(\omega_i-\omega_j)^2/2}\le
\frac{2\sqrt{v_i v_j}}{v_i+v_j}.
\]

Smearing can meet this inequality. Even passing every such pair check leaves some coherent inputs unresolved.

## 2. Any finite Gaussian window fails on a continuous band

Pick a central frequency \(\omega_0>0\) strictly inside any open band and write \(x=(\omega-\omega_0)/\omega_0\), \(c=(\sigma\omega_0)^2\). Divide by \(v_0/L\) and use an invertible positive diagonal congruence to remove the factors \(e^{-cx^2/2}\) and \(e^{-cy^2/2}\). The kernel becomes

\[
K(x,y)=\tfrac12[\sqrt{1+x}+\sqrt{1+y}]e^{cxy}.
\]

If this kernel were positive on the band, smooth finite differences would make its mixed Taylor coefficient matrix at zero positive as well. Explicitly, use stencils for the \(n\)th and \((n+1)\)th derivatives, divide by their factorials, and apply both stencils to a positive Gram matrix of nearby evaluations. The two-by-two matrix thus obtained is positive for every step, and so is its limit. From the power series, the limiting two diagonal coefficients are \(a_n=c^n/n!\) and \(a_{n+1}\), and the off-diagonal coefficient is \(a_n/4\). For \(c>0\), their determinant is

\[
a_n^2\left(\frac{c}{n+1}-\frac1{16}\right).
\]

Choose \(n+1>16(\sigma\omega_0)^2\). The determinant is strictly negative. A sufficiently small nonzero stencil spacing therefore produces a finite set of modes with a negative current eigenvalue inside the band. The zero-width case already fails on two distinct velocities. On the momentum continuum, integrate the kernel against increasingly narrow disjoint wave packets around the witness frequencies. After the common packet-width normalization the Gram matrices converge to the point values, so a strict negative witness persists for sufficiently narrow packets. This argument uses only a regular free-particle dispersion and positive momentum support. Large \(\sigma\omega_0\) can require many modes and produce a small signal. The result concerns exact equality and gives no generic lower bound on experimental detectability.

## 3. Three modes can catch what pair calibrations miss

Take \(v/v_0=(0.75,1,1.25)\) and \(\sigma\omega_0=0.33\). All three pair matrices have positive smallest eigenvalues, namely \(9.636\times10^{-5}\), \(0.02055\) and \(0.01217\) in units of \(v_0/L\). The full gate matrix has an eigenvalue \(-0.00146448\) in the same units, for amplitudes approximately \((0.63024,-0.75315,0.18856)\). Its magnitude is a lower bound on the operator-norm discrepancy of **any** positive click effect from the normalized current matrix. This is a rate comparison in a box normalization, not an absolute per-particle click probability.

The Kijowski free-arrival kernel replaces the arithmetic velocity mean by \(\sqrt{v_i v_j}\). Time averaging then gives a positive Gram matrix, and on the same witness its rate is \(+0.00176454\) in units of \(v_0/L\). This is a known positive arrival prescription and a concrete comparator with the same calibrated rates for the individual modes. It does not imply that every physical detector implements this kernel. [Kijowski kernel and arrival measurement models](https://doi.org/10.1016/j.physleta.2015.07.040), [Current-to-POVM analysis](https://arxiv.org/abs/2609.08458).

Clipping the flux to \(\max(J,0)\) at the level of each pure preparation also changes the physics. Prepare equal probabilities of the minimum and maximum eigenvectors, with rates \(\lambda_-<0<\lambda_+\) and \(\lambda_++\lambda_->0\). An equal mixture in the sum and difference basis of the same span is operationally the same input density matrix. The clipped averages are \(\lambda_+/2\) and \((\lambda_++\lambda_-)/2\) respectively. The difference is \(0.00073224\,v_0/L\) in the example. Spectral projection onto the positive part of the **operator** is a different, linear rule that changes the detector's calibration. Neither procedure derives the missing physical interaction from the incoming motion.

## 4. Compare with an observed reversal, then test the detector directly

The experiment by Zhang et al. measured local angular momentum in heralded single-photon states with a weak polarization coupling. I extracted 176 vector markers per curve from Fig. 2(g) of the preprint. Both individual mode curves have zero positive measured markers. The coherent superposition has 39 positive markers and a plotted maximum of \(rk_\phi\approx3.276\) at azimuth 4.021 radians. This checks the sign reversal in existing data. The markers are samples of local angular weak values and carry no independent trial counts in the figure. The angular geometry and the measured quantity differ from the time-gated atom current above. [Heralded photon backflow](https://arxiv.org/abs/2501.09952), [Published article](https://opg.optica.org/ol/abstract.cfm?uri=ol-50-2-333).

A prospective atom test prepares three overlapping positive momentum packets with a controlled relative phase and calibrates the gate from each separately. At \(6,8,10\) photon recoils of \(^{88}\mathrm{Sr}\) at 689 nm, the three-mode example corresponds to roughly 172 ns rms Gaussian timing for a weak, position-resolved absorber. The recoil and gate numbers are calculated design parameters. The cited large-momentum-transfer work models a two-arm preparation and has no result for this three-mode detector. Reconstruct the gated response using the three individual inputs and sum and difference superpositions with known phases. A separate density/current readout can check that the prepared waves have the intended signed current. Use absolute click statistics including all heralded no-click trials. A physical implementation needs to calibrate the spatial response, free-flight phases, momentum widths, and detection losses. [Large-momentum-transfer backflow preparation](https://arxiv.org/abs/2602.12767).

## 5. The physical extra input

For a specified detector with irreversible transfer channels \(L_j\) and no-click propagator \(K_0(t)\), the first-count effect is \(K_0(t)^\dagger L_j^\dagger L_jK_0(t)\,dt\). For a Markov model, the same \(\sum_j L_j^\dagger L_j\) reduces the no-count norm by the total click rate. If a single excitation is spent by the first transfer, that condition also excludes another click from that excitation. On independent static arms with equal loss rate \(\kappa\), the count law over a window of duration \(T\) is \(P_j=|c_j|^2(1-e^{-\kappa T})\) and \(P_\varnothing=e^{-\kappa T}\). The Born weights and exclusivity then follow for that assumed instrument, including the no-click trials. The detector interaction and the record determine the operators. The free current and its timing noise do not supply them. The remaining question is what physical rule realizes one count in an individual run. [The no-event state and the first count](no-event-filter-and-relativity.md).

The [checker](gaussian_flux_click_check.py) extracts 528 published markers, reproduces the three-mode and positive-kernel comparisons, and verifies finite-difference witnesses with 3, 6 and 27 frequencies. It uses NumPy, mpmath and PyMuPDF with the linked arXiv PDF.
