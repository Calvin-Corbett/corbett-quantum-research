# Can absorption begin by choosing the photon’s input direction?

A heralded photon enters a two-port absorber in a coherent superposition of two directions. Changing the relative phase moves the photon between a bright absorption mode and a dark one. I used the published raw counts of a programmable optical absorber to bound the fraction of recorded events compatible with a complete input-direction record before the directions were combined. The bound is about 2.5% at the central counts under fixed-flux and calibration assumptions. A separate experiment demonstrated the same phase-sensitive transfer in an actual thin absorbing film. [Programmable absorber](https://doi.org/10.1038/s41467-026-72850-6) [Thin-film absorber](https://doi.org/10.1038/ncomms8031).

## What the suppression of an output tells us

Write the one-photon input as \(|\psi_\phi\rangle=(|L\rangle+e^{i\phi}|R\rangle)/\sqrt2\). A fixed circuit followed by a registered outcome \(j\) has a positive effect \(E_j\) on these two input modes. Suppose part of outcome \(j\) comes from events for which a complete earlier record selected \(L\) or \(R\), with the optical phase unavailable to the later circuit through any other channel. Its effect \(D_j\) is then diagonal and satisfies \(0\le D_j\le E_j\). The contribution

\[
d_j=\langle\psi_\phi|D_j|\psi_\phi\rangle
=\tfrac12\operatorname{Tr}D_j
\]

is independent of \(\phi\). At any phases where outcome \(j\) is suppressed, its remaining counts upper-bound \(d_j\). We can use a different phase window \(W_j\) for each port. With \(p_j(\phi)\) the probability per incident trial, the maximum contribution of early direction records to all reported clicks obeys

\[
q_{\rm recorded}
\le \frac{\sum_j \langle p_j(\phi)\rangle_{W_j}}
{\left\langle \sum_j p_j(\phi)\right\rangle_{\rm scan}}.
\]

The averages use the same phase grid as the data. The comparison needs stable incident flux, or a separately counted incident exposure for each setting. It allows a phase-dependent total click probability. In particular it does not depend on treating the observed, near-zero dark counts as zero. With unknown exposures known only to be between \(H_{\min}\) and \(H_{\max}\), multiply the bound made with raw rates by \(H_{\max}/H_{\min}\).

For a single output, write \(E_j=\begin{pmatrix}a&c\\c^*&b\end{pmatrix}\) in the input-direction basis. If \(a,b\ge |c|\), the exact largest diagonal contribution on a balanced input is \((a+b)/2-|c|\). The AM–GM inequality applied to the remaining diagonals gives the upper bound, and taking both remaining diagonals equal to \(|c|\) attains it. If \(\min(a,b)<|c|\), the limiting remaining diagonal is \(u=\min(a,b)\) and the other must be at least \(|c|^2/u\). This gives \([a+b-u-|c|^2/u]/2\) when \(u>0\). If one incident direction has zero outcome probability, positivity gives \(c=0\) and the whole effect is diagonal. An ideal dark fringe is especially strong. A positive effect that annihilates a balanced dark input leaves no diagonal contribution on either direction. For an absorption channel described by a coupling to an environment, this rank constraint means the amplitudes from the two input directions must enter a common lossy mode before a phase-insensitive report of the transfer. [Lossy optical beam splitter and ancilla construction](https://doi.org/10.1038/s41467-026-72850-6).

## Results from prepared single photons

At the maximum programmed absorption, the chip routes one superposition into a third waveguide that represents absorption, and the orthogonal superposition into the two signal ports. The herald is supplied by the other photon of a down-converted pair. For each of the two beam splitter configurations I reanalyzed all 62 equal-duration settings. The suppression windows are within 15 degrees of zero for the third port and within 15 degrees of \(\pi\) for both signal ports, as predicted by the programmed setting. Each window contains six settings. The table uses raw coincidence counts with the separately published relative detection-efficiency correction. It keeps the sums in count units until the final ratio.

| Beam splitter configuration | Dark counts in signal 1, signal 2, third port | All coincidences across the scan | Bound from central counts | 95% count-only upper bound |
| --- | ---: | ---: | ---: | ---: |
| Type 1 | 248, 111, 323 | 297,791 | 2.410% | 2.833% |
| Type 2 | 247, 162, 323 | 311,106 | 2.468% | 2.891% |

The count-only bound uses six one-sided Poisson intervals with a union bound, separately for each configuration. It treats relative channel calibrations as fixed and does not include incident-flux drift or other systematic error. Reproducing the paper's per-setting normalization by all three outputs gives very similar central fractions of 2.43% and 2.46%. The archive has coincidence counts and relative calibrations, without an independent record of incident herald counts for each phase. The source reports heralded \(g^{(2)}(0)=0.014\), supporting its operation in the single-photon regime. The positivity bound limits the contribution of direction-recorded single photons to *all* recorded events even if some coincidences came from multiphoton emissions. To quote a fraction strictly within the accepted single-photon cohort, divide by an independently calibrated lower bound on that cohort's fraction. [Raw counts and normalization files](https://zenodo.org/records/19596162).

The 2015 physical experiment sent a heralded photon to opposite faces of a plasmonic film. The summed monitored optical transmission varied from about 90% to 10%. In a calibrated two-outcome description made up of monitored passage and inferred loss, the same argument limits a complete early direction record to about \(0.10+(1-0.90)=0.20\) of all incident trials, using the reported central extrema. The loss was inferred from photons absent from the monitored outputs and can include scattering away from them. The two-outcome comparison shows phase-sensitive transfer in a material. It does not individually time an irreversible energy deposition. [Physical film experiment, Fig. 4c](https://doi.org/10.1038/ncomms8031).

## Which event remains a candidate?

The input-direction race would give every port a phase-independent contribution. Near-dark counts disallow that contribution on nearly all the recorded runs in the programmed circuit under the stated assumptions. A phase-sensitive microscopic trigger can still act after the two amplitudes have reached the common coupling. Its candidate basis is the interfering mode itself. For an actual absorber, a direct electrical or thermal deposition tag would let the same dark-window comparison test that candidate using a physical material record.

The programmable circuit also permits a test of when the **output** alternative becomes definite. Keep the third waveguide, split an input so the third port and surviving signal sector have equal weights, and apply the inverse calibrated circuit before any output report. A fixed-frame unitary predicts full return in the ideal lossless control. A complete inaccessible record of third port versus signal, present in a fraction \(f\) before inversion, lowers that return by \(f/2\) in the ideal model. Ordinary propagation loss and timing mismatch have to be measured in a matched inverse-circuit control. The published data count the output ports and do not implement this inverse step.

Run `python coherent_absorption_direction_check.py ZENODO_ZIP` with Python, NumPy and SciPy to reproduce the raw count extraction, statistical bounds and positive-effect calculation.
