# Can a change in gravity shift the phase without changing either path's force?

**Result.** An ideal spherical source can change an atom's relative phase while keeping the change in acceleration and tidal field zero at both held paths. I reproduced the measured beyond-deflection phase in the published rubidium interferometer and derived a shell-based control for separating phase noise from a persistent path record. A coherent shell would also give a sharply different prediction for a specified Diósi–Penrose benchmark. The shell comparisons are prospective.

## 1. What the atom experiment actually measured

Overstreet et al. placed a 1.25 kg tungsten source near one part of a pair of rubidium interferometers. They compared narrow and widely separated paths and separated the measured phase into a midpoint term associated with deflection and a beyond-midpoint term. I extracted the six plotted markers and their error bars from Fig. 2C. At the two positive approach distances highlighted in the paper, the values read back as −124.6 ± 23.9 mrad at 4.31 cm and −181.5 ± 28.0 mrad at 8.95 cm, agreeing with the rounded values in the text. These are figure readbacks. The published experiment contains gravitational forces along the paths, even when an integrated deflection contribution cancels. It demonstrates gravitational phase accumulation with interference still observable. [Overstreet et al., Fig. 2 and discussion](https://doi.org/10.1126/science.abl7152), [Public article PDF](https://par.nsf.gov/servlets/purl/10340035N).

## 2. A matched force comparison

Hold two atom packets during a specified interval \(T\). One is well inside a spherical shell, the other well outside it. Use the same shell mass \(M\) and center, and alternate its radius \(R_1\) or \(R_2\), where \(R_1<R_2\). Keep the inner packet inside both radii and the outer packet outside both. Prepare and recombine the paths with matched source histories during passage through the annulus, and switch radii only while the packets are held. Compare the source settings in the Newtonian limit and use a shared time and phase reference. Holds, source ramps, optical paths and other backgrounds must be calibrated in a physical implementation. [Hohensee et al., force-free gravitational phase proposal](https://doi.org/10.1103/PhysRevLett.108.230404).

For a static spherical source, the exterior potential depends only on its total mass. Its interior potential within the empty cavity is spatially constant. Changing the shell radius therefore changes neither arm's local acceleration under this ideal model, nor any derivative of the potential within either occupied region. The potential difference between the two **source settings** is \(-GM(1/R_1-1/R_2)\) on the inner path and zero on the outer path. The shell changes the relative phase acquired during the hold by magnitude

\[
\chi=\frac{GmM T}{\hbar}\bigg(\frac1{R_1}-\frac1{R_2}\bigg).
\]

The same result follows from the weak-field proper-time difference of the two held paths with the common reference fixed. A spatially constant offset applied to both paths cancels. For \(^{87}\mathrm{Rb}\), \(M=10\,\mathrm{kg}\), \(R_1=0.10\,\mathrm m\), \(R_2=0.20\,\mathrm m\), the rate is 4.567 rad/s and a 0.25 s hold gives 1.142 rad. With a baseline of 0.30 m, even a source-correlated uniform acceleration of \(1.11\times10^{-9}\,\mathrm{m/s^2}\) relative to the reference would give 10% of that phase. This is a calibration scale for an illustrative configuration, with the effects of shell apertures, supports and finite ramps still to be modeled. The exact null is for the shell contribution during the matched hold. It does not remove Earth gravity or mechanical acceleration of the apparatus.

For a classical source fluctuating between the two radii with equal probabilities, the uncorrected contrast multiplier is \(|\cos(\chi/2)|\). A saved radius log restores the predicted contrast after correcting the branch phase. A complete early projection onto either atom arm remains diagonal under every such correction. A candidate that uses only the local acceleration and tidal histories in the two held packets as its inputs has no access to which modulation was applied. This constrains a force-only account of the observed phase difference or of modulation-dependent selection. A separate selection mechanism could coexist with a potential-dependent coherent phase. The recovery test probes that possibility. [Associated gravity and phase recovery test on helium paths](helium-motional-gravity-test.md).

## 3. A coherent source and a model of actual localization

An ideal quantum shell could serve as a two-level source with two orthogonal radius states. In the shell and atom path bases the gravity interaction has one relative controlled phase \(\chi\) after removing single-system phases. From equal superpositions it generates an entangled pure state with negativity \(|\sin(\chi/2)|/2\). A classical setting drawn independently of the atom and coupling only through its phase would give a mixture with a classical label and no such entanglement. The source does not have to exert a setting-dependent local force at either held site for this quantum prediction. Maintaining a coherent superposition of a kilogram-scale shell and its supports is a theoretical comparison.

For a specified Diósi–Penrose ensemble law with Newtonian kernel, let \(\delta M(r)\) be the signed difference of the mass enclosed by radius \(r\) in the two source states. Suppose the radial signed difference is confined to \(R_-\le r\le R_+\), with equal total mass. Define the following two different quantities.

\[
P=\int_{R_-}^{R_+}\frac{\delta M(r)}{r^2}\,dr,
\qquad Q_s=\int_{R_-}^{R_+}\frac{\delta M(r)^2}{r^2}\,dr.
\]

The change in potential in the interior is \(-GP\). The Newtonian quadratic norm of the two density profiles is \(Q_s\), by the field-energy identity or by integration by parts against the shell potential. The regularization must be small enough that the shell difference and the atom's packets satisfy the stated separation. For the rate convention \(\Gamma_s=GQ_s/(2\hbar)\), Cauchy–Schwarz gives an exact bound at fixed phase and radial support,

\[
Q_s\ge\frac{P^2}{1/R_- - 1/R_+},
\qquad \Gamma_s T\ge\frac{\hbar\chi^2}{2Gm^2 T(1/R_- -1/R_+)}.
\]

Equality for this ideal kernel requires a constant signed enclosed mass throughout the active annulus, achieved by opposite thin surface shells at its endpoints. For two radii of the same thin shell, \(Q_s=M^2(1/R_1-1/R_2)\), and the predicted source dephasing exponent per radian of atomic phase is \(M/(2m)\). At 10 kg and rubidium mass that ratio is \(3.46\times10^{25}\). This number applies to a quantum superposition of the two source structures in the specified law. A classically driven, definite source in each trial does not acquire that source-superposition exponent. [Diósi, original gravitational decoherence proposal](https://doi.org/10.1016/0375-9601%2887%2990681-5), [Localization and semiclassical gravity](https://doi.org/10.1103/PhysRevD.93.024026).

Correlated source and atom dephasing cannot cancel this large thin-shell contribution. For an inner–outer difference of the atom packets, the cross Newtonian pairing with the shell difference is \(mP\), because each packet sees the same potential change throughout its occupied region. The rate for any off-diagonal element between distinct shell radii is at least \(G\max(0,Q_s-2m|P|)/(2\hbar)\). This follows by discarding the nonnegative atom self-term. For the equal-superposition input, each of the four elements joining the two shell sectors is bounded in magnitude by \(e^{-\Gamma_{\min}T}/4\), where \(\Gamma_{\min}\) is that lower rate. The trace norm of the partially transposed off-diagonal block is at most \(e^{-\Gamma_{\min}T}/\sqrt2\), bounding the negativity by the same number. The block diagonal part is positive after partial transpose because each block belongs to a single radius. For the thin shell the relative cross correction is at most \(2m/M\). These predictions concern the specified Newtonian diffusion model, not all gravity theories or a unique stochastic trajectory for that model.

The laboratory-scale comparison with a classically varied source can isolate a gravitational phase while keeping source-dependent local forces fixed. Its corrected interference tests prior path selection. The coherent-source comparison explains which additional prediction would arise if gravity preserves the shell alternatives or if a particular mass-density law suppresses them. Neither calculation identifies the physical event that picks one detector result.

The [checker](gravity_shell_phase_check.py) reads Fig. 2C directly from the public PDF and verifies the radial field identity, phase correction, shell entanglement and numerical scales. Run it with Python, NumPy and PyMuPDF.
