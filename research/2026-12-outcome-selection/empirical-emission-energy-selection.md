# Do released photons already have one definite energy split?

**Result.** Published interference data exclude a universal rule that assigns each released pair a definite frequency split and destroys the other amplitude at emission. Directly reanalyzing a silicon photonic source's archived state reconstruction gives an upper bound of about \(0.25\%\) on sharp early frequency declarations in its best retained sample, at the published point estimate. Separately, an experiment with two trapped ions and spontaneously emitted photons gives a \(23\%\) point upper bound on at least one such declaration in the heralded sample. The distinct hypotheses and accepted ensembles are specified below.

## 1. Compare possible energy splits directly

The [bath-assisted release experiment](bath-assisted-radiation-selection.md) proposed looking for coherence between two ways of sharing the same initial energy. Clementi et al. implemented the relevant optical version with two coherently pumped silicon rings. In their \(\Phi\) configuration a common pump feeds both rings. Spontaneous four-wave mixing creates a signal–idler pair. Each ring supplies a different correlated pair of frequency bins, so the two assignments involve different photon frequencies with the same pump frequency sum in the ideal frequency-matched configuration. The pair leaves the chip before the output electro-optic frequency analyzers. Their full tomography of the two-bin pair is in Fig. 5. [Clementi et al., published experiment](https://doi.org/10.1038/s41467-022-35773-6). [Technical supplement](https://arxiv.org/abs/2212.13191).

Write the pair's reconstructed state in order \((00,01,10,11)\), and \(c_0=\rho_{00,11},\ c_1=\rho_{01,10}\). Suppose that on some fraction \(f\) of the retained pair ensemble an early event made the signal frequency bin or the idler frequency bin definite and left that declaration irreversible. An event that makes the correlated source-ring branch definite fits the same hypothesis in the two matched alternatives of the \(\Phi\) configuration. This supposes that the frequencies of the possible early outputs are carried to the analyzed state without coherent mixing that could recreate the off-diagonal elements after the putative choice. In each such contribution both \(c_0\) and \(c_1\) vanish, because both photon labels differ across each matrix element. The marked contributions may include arbitrary within-bin state variation of the unselected photon. No independence or equal mark rate between the arms is required.

Choose Hermitian \(W\) with unit-magnitude couplings between \(00,11\) and between \(01,10\), choosing the two phases to make \(\operatorname{tr}(W\rho)=2(|c_0|+|c_1|)\). It has operator norm one because it acts on two disjoint two-dimensional blocks with eigenvalues \(\pm1\). The marked contribution has zero expectation of \(W\). The rest has trace \(1-f\) and expectation at most \(1-f\). Thus
\[
 \boxed{f\le 1-2(|c_0|+|c_1|).}
\]
A single pair of matrix elements gives the valid bound \(1-2|c_0|\). With a known trace-distance uncertainty \(\delta\) on the reconstructed state, any fixed witness expectation can fall by at most \(2\delta\), so the upper bound increases by at most \(2\delta\). Choosing the phases from the point reconstruction yields a valid conditional inequality for a confidence region covering the full state. A confidence statement estimated from separate phase-fringe data would need to account for phase fitting or use phases fixed by separate calibration.

## 2. Reproduce the bounds from the open data

The public archive for the paper gives the real and imaginary parts of the state reconstructions. The checker verifies the archive checksum and reads the \(\Phi^\pm\) sheets in **fig5.xlsx** and the additional \(\Psi^\pm\) comparison sheets in **fig6.xlsx**. The latter use a differently pumped configuration and are included as comparisons, without an inference about having the same pump energy in both branches. [Clementi et al., open data, CC BY 4.0](https://doi.org/10.5281/zenodo.7464081).

| Archived state | Bell fidelity at the prepared phase | Bound from target coherence | Bound using both coherences |
| --- | ---: | ---: | ---: |
| \(\Phi^+\) | 92.92% | 9.21% | 4.85% |
| \(\Phi^-\) | 97.11% | 1.56% | 0.244% |
| \(\Psi^+\) | 91.08% | 11.00% | 10.05% |
| \(\Psi^-\) | 89.475% | 15.61% | 10.32% |

The archived \(\Phi^-\) numbers are \(c_0=-0.47811-0.11696i\) and \(c_1=-0.00649+0.00102i\). Using the fixed, prepared-phase witness \(-X\otimes X\) alone gives \(f\le3.08\%\). The stronger point bound uses the measured imaginary part as well as both coherences. Allowing half a unit of rounding in the last displayed decimal of each of those four real numbers raises it by about \(0.003\) percentage points. The archived matrices are rounded figure values. The checker does not project them back to positive trace-one matrices or treat display precision as experimental uncertainty. These are transformations of the published maximum-likelihood estimates, without a new confidence interval. The fractions apply to the reconstructed pair ensembles. They do not bound events that take light out of the collection modes altogether.

This also bounds a weaker hypothesis in which the emission leaves an imperfect classical record of which matched energy split would later be found. Condition on the matched \((00,11)\) sector, and let its unnormalized populations be \(p,q\) and coherence \(c_0\). For any subsequent reading of such a record with outcomes \(m\), its contributions obey \(|c_m|\le\sqrt{p_m q_m}\). Since \(c_0=\sum_m c_m\), the overlap of the two record distributions for the two labels is at least \(|c_0|/\sqrt{pq}\). If \(D\) is the total variation distance between the two normalized record distributions, Cauchy–Schwarz on the difference and sum of their square roots gives
\[
 D\le\sqrt{1-|c_0|^2/(pq)}.
\]
This comparison balances the two labels before guessing. The best guess from the record then succeeds with probability at most \((1+D)/2\). Using only \(|\operatorname{Re}c_0|\) for \(\Phi^-\) gives an upper point bound of \(61.9\%\) for that balanced guess. The same argument includes any measurement of an environment correlated with the bins, provided it can be treated as a separate record and the optical paths preserve the alternatives. It makes the physical claim testable even when the proposed record is partial.

## 3. A spontaneous atomic decay also preserves the alternatives

Maunz et al. independently prepared two ytterbium ions. Each emitting ion had two conditional hyperfine states associated with two photon colors separated by \(14.7\ \mathrm{GHz}\). The color alternatives were well resolved relative to the reported natural linewidth of roughly \(20\ \mathrm{MHz}\). A photon-only coincidence at the beam splitter heralded an antisymmetric state of the separated ions. The reported tomography for that particular Bell input used 601 heralded events and gave fidelity \(F=0.87(2)\) and concurrence \(C=0.77(4)\). These numbers are for the two-ion Bell output. [Maunz et al., published experiment](https://doi.org/10.1103/PhysRevLett.102.250502). [Methods and Fig. 3](https://arxiv.org/abs/0902.2136).

If at least one ion–photon pair were projected at emission onto its uniquely correlated frequency and atomic state, that ion would be separated from the remaining degrees of freedom on the corresponding subensemble. A later optical-only herald and local atomic controls cannot entangle an already separated ion with the other ion in that subensemble. Let \(f_{\ge1}\) denote its probability in the heralded ensemble. A separable output gives fidelity at most \(1/2\) with a Bell state and zero concurrence. Convexity of concurrence then gives
\[
 f_{\ge1}\le\min[2(1-F),\,1-C]=0.23
\]
at the reported estimates, with the fidelity alone giving \(0.26\). If the true concurrence were \(0.73\) instead, the bound would be \(0.27\). The reported uncertainty is retained here as a sensitivity and does not define an independent confidence interval. [Wootters, concurrence of two qubits](https://doi.org/10.1103/PhysRevLett.80.2245).

One narrower hypothesis assigns each otherwise unchanged emitted ion–photon pair an independent, identical probability \(s\) of undergoing a complete frequency projection, independent of its populated branch. Orthogonal atomic states make the optical marginal diagonal in the frequency labels before any putative projection. The unread projection leaves that marginal unchanged. Hence every optical-only herald effect, with any loss or pair interference it includes, has identical probability in the no-projection and projected processes for these tagged states. In this model \(f_{\ge1}=1-(1-s)^2\), so \(s\le1-\sqrt C\), about \(12.3\%\) per emission at the point estimate. If the hypothesized mechanism changes losses, mixes or changes frequencies, or chooses tags at branch-dependent rates, the equality with the pre-herald fraction needs its own calibration. The bound on separable weight in the heralded ensemble does not use this independence assumption.

The silicon pair experiment tests the sharing of one pump energy across two photons. The ion experiment tests whether spontaneous release alone commits the emitted color and its correlated atomic state. Neither result assigns a time or a microscopic process for the final detector choice. Both constrain a strong version of an early-choice law with existing experimental data.

Run `python empirical_emission_energy_check.py open_data.zip` with the linked archive. The calculation uses the existing archived reconstructions and does not reproduce the original tomography from coincidence counts.
