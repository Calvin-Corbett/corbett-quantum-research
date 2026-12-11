# Can a definite charge direction precede the tunnel outcome?

**Result.** Fluxonium experiments show that electron-like and hole-like contributions to a quasiparticle transition can cancel. The published interference coefficient of at least 0.99 allows a perfectly readable permanent record of the charge direction on at most 1% of the phase-averaged transition rate, within the calibrated two-amplitude model. The bound counts unambiguous records and allows unequal rates and arbitrary inaccessible readout degrees of freedom. An added charge meter with a late complementary readout gives a concrete test of whether an initially readable charge record remained reversible.

## What the junction has to preserve

Near half a flux quantum, the phase across the small fluxonium junction is near \(\pi\). The electron-like and hole-like amplitudes carry opposite phase factors and interfere in the quasiparticle-assisted relaxation of the qubit. Pop et al. measured suppressed relaxation near that bias and obtained a conservative lower bound of \(0.99\) on the cosine coefficient \(\epsilon\) in their quasiparticle admittance model. Their fitted lower bound was \(0.991\) with a reported standard error of \(0.002\). The bound uses the flux-dependent qubit matrix element and a fit near the symmetry point. Taking a ratio of total lifetimes at different flux biases would mix these effects with other loss channels. The result below uses the authors' calibrated interference coefficient. [Pop et al., Methods and Extended Data Figure 9](https://doi.org/10.1038/nature13017) · [Full paper](https://rsl.yale.edu/sites/default/files/2024-09/2014-I.M.%20Pop-Coherent%20suppression%20of%20electromagnetic%20dissipation.pdf)

These contributions are terms in the quasiparticle transfer operator that lead to a common final transition. An exact record could tag the opposite electrical charge transfers before the amplitudes combine. The question is how much of the calibrated transition could already have carried such a tag. A record of the common relaxation event, or of which macroscopic junction subsequently amplified it, is a different physical record. [Number-sensitive superconducting junctions](https://doi.org/10.1103/PhysRevLett.87.197006) · [Preceding detector-stage analysis](fermion-parity-eraser.md)

## How much exact route record can be present?

Represent the two amplitudes by unnormalized vectors \(|a\rangle,|b\rangle\) in a space containing the same final channel, all records, and purification labels for an initial mixture. In the weak-transfer rate description,

\[
\begin{aligned}
R(\phi)&=\|e^{i\phi/2}a+e^{-i\phi/2}b\|^2,\\
D&=\|a\|^2+\|b\|^2,\qquad V=2|\langle a|b\rangle|/D .
\end{aligned}
\]

The rates have units of inverse time and the vectors have units of square root of rate. The phase-averaged rate is \(D\). A marked mode and an unmarked mode may contribute very differently to \(D\). The bound applies to their rate weight. It relies on using the same \(a,b\) during the phase change, or on a validated transfer model that factors known changes in those amplitudes out of the interference coefficient.

Suppose a measurement with outcomes \(a,b,?\) could read the record with no identifying errors. Its conclusive effects \(M_a,M_b\) satisfy \(M_a|b\rangle=M_b|a\rangle=0\), by positivity. Thus all of the amplitude overlap comes from \(M_?\). Cauchy–Schwarz implies

\[
\langle a|M_?|a\rangle+\langle b|M_?|b\rangle
\ \ge\ 2|\langle a|M_?|b\rangle|=D V.
\]

The unambiguous rate is at most \(D(1-V)\), without an independence assumption between recordability and the norm of the accepted route. Saturation is possible with equal amplitudes, one common record on fraction \(V\), and orthogonal exclusive records on fraction \(1-V\). More generally, the usual visibility–distinguishability inequality gives at most \((1+\sqrt{1-V^2})/2\) correct guesses if every output must receive a label. The priors for that counterfactual discrimination task are \(\|a\|^2/D,\|b\|^2/D\), from the separately calibrated contributions. [Englert on fringe visibility and distinguishability](https://doi.org/10.1103/PhysRevLett.77.2154)

With \(\epsilon\ge0.99\) identified as the normalized interference coefficient in the calibrated quasiparticle model, at least 99% of that rate weight has to remain outside any perfectly readable charge-direction record. The unconditional guess bound in the corresponding discrimination task is \(57.1\%\). At a fully constructive setting of a fixed-amplitude device with the same coefficient the exact-record fraction can be at most \((1-V)/(1+V)\le0.503\%\) of detected quasiparticle events. At the destructive setting, the small residual rate could consist entirely of exact records. These detection-conditioned examples follow from the rate model. They do not require that Pop et al. measured a constructive and a destructive setting at the same circuit parameters.

This is an operational bound on an extra route-resolving process. It does not count all attempted transfers, including attempts with no quasiparticle transition. A putative definite charge direction with no readable trace and with unchanged interference falls outside the bound. A permanent environmental or gravitational record that resolves the two contributions before interference would have to obey it if the calibration incorporates that coupling.

For a specific continuous-time law, suppose a route-selecting event has an independent hazard \(\lambda(s)\) while the alternatives can still interfere, and an event erases their cross term while leaving the diagonal transition rates unchanged. The observed factor is at most \(\exp[-\int\lambda(s)\,ds]\) because all other contrast factors are at most one. The same calibration then requires \(\int\lambda(s)\,ds\le -\log(0.99)=0.01005\) for that interval. Converting this to a rate requires an independent microscopic interaction time. An event tied to the final common transition is outside this early-route test.

## Vary the readability and erase the meter

Consider a weak charge-transfer detector built so the two calibrated transfer terms displace a common mechanical or microwave pointer in opposite directions. A counting field coupled to the transported current is an established way to model such a meter. Its coupling must be placed at the junction, where it distinguishes the two transfer terms. Simply tagging the common final qubit relaxation would record the shared event. Electronic erasure has a laboratory precedent in spatial interferometers. [Levitov and Lesovik on current counting](https://arxiv.org/abs/cond-mat/9401004) · [Weisz et al. on electronic quantum erasure](https://doi.org/10.1126/science.1248459)

Use a minimum-uncertainty Gaussian pointer with position standard deviation \(\sigma\), displacement separation \(d\), and \([\hat x,\hat p]=i\). Its magnitude of overlap is \(r=\exp[-d^2/(8\sigma^2)]\). For balanced charge contributions, an ideal pointer position test guesses the direction with probability \(\Phi(d/(2\sigma))\). Between the interaction and its readout, let a fraction \(\eta\) of the pointer mode be collected in a vacuum loss channel. Reading the conjugate quadrature gives the same distribution \(w(p)\) in both route calibrations. The **joint event rate density** in that readout becomes

\[
R(\phi,p)=D\,w(p)\big[1+V_0 r^{1-\eta}\cos(\phi-d\sqrt\eta\,p+\phi_0)\big] ,
\]

where \(V_0\) and \(\phi_0\) are the visibility and phase with the pointer decoupled. The convention for the sign of \(p\) is fixed by calibration. Averaging over the conjugate results gives ordinary visibility \(V_0r\). A phase-aligned analysis of the joint outcomes recovers \(V_0 r^{1-\eta}\). This is the maximum average recovered visibility for this pointer and vacuum-loss model. For any pointer measurement, the sum of the magnitudes of the conditional overlaps on the collected part is at most one by Cauchy–Schwarz. Conjugate quadrature attains one because the two collected wavefunctions have the same magnitude at each outcome. The inaccessible part supplies the remaining factor \(r^{1-\eta}\).

For \(d=4\sigma\), the position sign correctly reads the calibrated charge direction 97.7% of the time, and the ordinary fringe drops to 13.5% of its original visibility. A fully captured meter can still recover the original fringe in the joint analysis. Recovery of 95% of the original visibility at this setting requires about 97.4% collection of the marker intensity. These are model values for a meter coupled to the two amplitudes, independent of the 0.99 literature coefficient measured without that meter. [Reproducible numerical check](quasiparticle_charge_direction_check.py)

Run the phase scan at several marker strengths and calibrate the separate transition rates, pointer displacements, and loss at each setting. Compare the same rate data with position readout and with a late conjugate readout. A compulsory prior route selection would remove phase dependence even from the aligned joint outcomes, whereas a reversible record gives the recovery just calculated. Both analyses sum to the same already recorded relaxation statistics. Continued phase coherence through the charge-transfer alternatives constrains a selector there. The actual event that fixes the final macroscopic detector outcome still requires the joint site experiment, where the common relaxation record and the two possible detector sites are independently controlled.
