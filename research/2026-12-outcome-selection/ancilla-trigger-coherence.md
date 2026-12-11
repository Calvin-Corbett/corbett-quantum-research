# Does a recorded thermal excitation choose the cavity outcome?

A [fluorescence measurement on an encoded ion register](fluorescence-record-logical-recovery.md) gives a complementary test with a strong physical detector record and an unconditional logical process benchmark.

Goldblatt et al. recorded thermal excitations of a superconducting ancilla coupled to a cavity and used the record for phase feedback. A single detected excitation left about **86% of the no-flag coherence** at the shortest interval in their conditional plot. In a separate run with added ancilla heating, the dephasing rate rose about seven times more slowly with feedback. Since the correction is a cavity number-dependent phase rotation, it cannot rebuild coherence that a sharp choice of cavity photon number already destroyed. The measured heating response limits that proposed sharp choice under a specific event model. [Goldblatt et al., *Physical Review X* (2024), Figs. 2–4](https://doi.org/10.1103/PhysRevX.14.041056) · [Plot source, arXiv v3](https://arxiv.org/pdf/2403.02081v3)

## The recorded event perturbs phase without reading the cavity bit

The cavity initially holds \((|0\rangle+|1\rangle)/\sqrt2\). The dispersive coupling \(H/\hbar=-\chi\,n\,|e\rangle\langle e|\) gives the cavity a relative phase \(\chi\tau\) when the ancilla spends a time \(\tau\) excited. The ancilla readout can register a definite excitation without knowing which cavity number would be measured. It tells the controller which interval to compensate. For a rare excitation uniformly distributed inside a read interval of length \(t_m\), and negligible decay before the read, the average phase factor is

$$
\frac1{t_m}\int_0^{t_m}e^{i\chi\tau}d\tau=e^{i\chi t_m/2}\operatorname{sinc}(\chi t_m/2).
$$

If survival until readout reweights the excitation duration by \(e^{-\Gamma\tau}\), the phase factor becomes \(\Gamma[1-e^{-(\Gamma-i\chi)t_m}]/[(\Gamma-i\chi)(1-e^{-\Gamma t_m})]\). The interval can therefore suppress the ensemble phase and allow it to reappear at a later interval, using the same type of detected event. I extracted 31 markers from Figure 2(b). Their phase-visible amplitudes include 0.8636 of the no-flag amplitude at 2.30 µs and 0.1572 at the revival near 16.3 µs. These are conditioned on one **reported** ancilla excitation. False flags make that a different ensemble from a sample of certain thermal excitations.

## Positive records can coexist with cavity phase

For Figure 3 the no-flag shots are a subset of the feedback shots. Let \(S\) be their survival fraction and let \(c\) denote the complex Ramsey coherence amplitude in a common readout convention. Linearity gives \(c_{\rm fb}=S c_0+(1-S)c_{\rm flag}\), where \(c_0\) is the no-flag amplitude. Thus

$$
|c_{\rm flag}|\ge\frac{|c_{\rm fb}|-S|c_0|}{1-S}.
$$

I fit 101 plotted probability markers per trace to independent exponential Ramsey fringes, allowing their phases and baselines to differ. The recovered total coherence times are 2.23 ms without feedback, 2.83 ms with feedback and 3.09 ms without positive records, close to the reported 2.24, 2.85 and 3.10 ms. A free-intercept exponential from the nonzero-delay survival markers gives 4.46 ms. At 0.50 ms the mixture formula gives a **0.499 lower amplitude from the fitted curves** for the flagged subset. It uses the plotted absolute probability, a common linear decode, and the normalized coherence scale on which an ideal balanced qubit has amplitude one. It is a point-estimate bound from digitized plots. The finite initial survival loss and the paper's documented false-positive readouts leave the fraction of genuine thermal excitations uncertain in this subset. [Feedback and postselection curves, Figure 3](https://arxiv.org/html/2403.02081v3)

## Varying the real excitation rate tests a thermal trigger

Figure 4(a) proactively increases the physical excitation rate with an incoherent drive. Consider a dilute Poisson model in which each real excitation produces a corrected cavity factor \(c_e\). If fraction \(q\) of those excitations instead irreversibly selects the cavity number, that fraction contributes zero to \(c_e\). Since a phase rotation cannot increase the surviving coherence above one, \(\operatorname{Re}c_e\le1-q\). Summing independent excitations gives an added log-coherence loss per unit time of \(\lambda(1-\operatorname{Re}c_e)\). Thus the slope against added excitation rate is at least \(q\). The uncertainty in the intra-interval excitation time already uses part of this slope. At \(\chi/2\pi=73.06\) kHz and \(t_m=2.6\) µs, the ideal uniform-time residual is approximately 0.058 per excitation.

Fitting the ten pairs of vector markers gives incremental dephasing slopes of **1.0254 without feedback** and **0.1401 with feedback**. The ratio is **0.1366**, varying from 0.1286 to 0.1404 when omitting one paired point. In this independent-event model the slope caps the fraction of induced excitations that could have sharply selected the cavity number at about **14%**. This uses the experiment's heating calibration, phase-only cavity correction, and an additive background that stays fixed as heating is varied. If using only the slope ratio with an unknown common heating scale, an offset-free exponential excited dwell makes the no-feedback slope at most one per event. Without that dwell assumption the no-feedback loss coefficient is at most two per event, yielding a weaker ceiling of about **27%**. These are model-scoped point estimates from the published curves, not confidence limits. [Heating sweep and model, Figure 4 and Appendix C](https://doi.org/10.1103/PhysRevX.14.041056)

The physical process supported by the data is a random excitation of a coupled device that adds a correctable, time-dependent phase to the cavity. A detector's positive record of that excitation can coexist with phase in the cavity. Making that same event select the cavity number on every occurrence would require a different interaction and would remove the observed benefit of phase-only feedback. This tests the ancilla excitation as a universal choice mechanism for this cavity. It leaves open what makes the readout device itself register one outcome. [Related test using only two-spin coherence](paired-coherence-event.md)

Run `python research/2026-12-outcome-selection/ancilla_trigger_coherence_check.py 2403.02081v3.pdf` with PyMuPDF, NumPy and SciPy. The verifier reads vector marker centers from the pinned arXiv PDF, independently fits the displayed curves and recomputes the bounds. Individual experimental shots are not used.
