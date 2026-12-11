# Does absorbing a photon choose its polarization?

Absorption can transfer a polarization superposition to matter. In a calcium-ion experiment, the incoming photon disappeared, a different photon reported successful transfer, and the ion was still entangled with the incoming photon's distant partner. This rules out a sharp polarization choice on every accepted absorption. A model of a weaker choice during excitation predicts a linked change in the absorption line and the surviving coherence.

## A successful absorption can leave the alternatives coherent

Arenskötter et al. sent one photon of an 854 nm entangled pair to a \(^{40}\mathrm{Ca}^+\) ion. The incoming polarization drives one of two Zeeman pathways. The subsequent 393 nm Raman photon carries opposite circular polarizations for those pathways, with an associated spin in the ion. Detecting the Raman photon in a linear polarization basis reports that a transfer happened. The two linear detector outcomes give a known relative phase for the retained spin, allowing recovery of the spin–partner correlations. After the hypothesized complete local polarization projection, the source partner and all of these local degrees of freedom would be in a separable mixture. A detector on the local Raman photon, even followed by conditioned spin operations, could not turn that mixture back into entanglement with the distant partner. [Transfer experiment, Eqs. 2–6 and Table I](https://doi.org/10.1103/PhysRevResearch.6.023061)

If a fraction \(q\) of the accepted trials suffered such an entanglement-breaking projection, their overlap with any specified maximally entangled state would be at most \(1/2\). The remaining trials can have overlap at most one. Hence \(q\le 2(1-F)\) for Bell-state overlap \(F\). Applying it to the published uncorrected overlaps gives

| Accepted events | Reported \(F\) | Ceiling on \(q\) at the point estimate | Ceiling at \(F\) minus one reported error |
| --- | ---: | ---: | ---: |
| First passage, all accepted events | 0.780(9) | 0.440 | 0.458 |
| First passage, first 50 µs of exposure | 0.84(2) | 0.32 | 0.36 |
| Second passage, all accepted events | 0.52(1) | 0.96 | 0.98 |

The 50 µs window is measured from preparation, so changing it also changes the magnetic phase noise accumulated before transfer. It does not resolve a nanosecond interval inside a single absorption. These bounds use the authors' tomographic reconstruction and apply to the accepted ensemble. The published herald-detection efficiency was 1.64%, and their estimate of absorption per incoming photon on the first passage was about \(10^{-3}\). Extending the bounds to all physical absorptions would require a calibration of selection-dependent acceptance. The raw overlap is evaluated from the reported measurement without subtracting background or correcting phase binning. [Reported acquisition and gating details, section V and Appendix E](https://universaar.uni-saarland.de/bitstream/20.500.11880/38090/1/PhysRevResearch.6.023061.pdf)

## Calculate what a continuous physical choice would change

Consider a single-pass Raman model with matched dipole couplings for the two polarization paths. The incoming temporal mode is \(f(t)\) with unit norm, the detuning is \(\delta\), the total natural decay rate of either excited state is \(\gamma\), and the rate into the collected Raman channel is \(\gamma_R\). Let the proposed irreversible choice act with jump operators \(\sqrt{\lambda}P_0,\sqrt{\lambda}P_1\), where \(P_i\) projects onto excited Zeeman state \(i\). There is only one incident excitation and spontaneous emission into a collected or lost mode terminates that excitation. The apparatus retains all arrival times in the accepted output mode, and later optical processing erases the pathway label. This is a matched-path Markov model, with no return of previously emitted light.

In the absence of a selector jump or Raman emission so far, the excited-state amplitude in each path after factoring out its input coefficient follows

$$
\dot a = g f(t)-\big[(\gamma+\lambda)/2+i\delta\big]a .
$$

Here \(g\) is the coupling to the incident mode. A selector jump puts the full remaining single excitation in the chosen atomic level, leaving the incoming field in vacuum. Subsequent selector jumps preserve that population. Denote the resulting accumulated excited-state population by \(b\); it obeys \(\dot b=\lambda|a|^2-\gamma b\) with \(b(-\infty)=0\). A Raman photon is produced at instantaneous rate \(\gamma_R(|a|^2+b)\). Its path coherence comes only from the trajectories without a selector jump. Integrate the population equation for a complete arrival gate with \(b(\infty)=0\):

$$
\int b\,dt=\frac{\lambda}{\gamma}\int |a|^2dt,\qquad
\frac{\text{coherent transfer weight}}{\text{total Raman transfer weight}}
=\frac{\gamma}{\gamma+\lambda}.
$$

The result holds for an arbitrary input wavepacket within this model. It does not assign a classical absorption timestamp to a photon mid-wavepacket. If the accepted gate stops at \(T\), the integral acquires a term \(-b(T)/\gamma\) for a gate starting before the pulse, so the ratio can change even when the dynamics do not. For orientation, the first-passage \(F=0.780\) would imply \(\lambda/\gamma\le1/(2F-1)-1=0.786\) for a complete gate in the matched model. With Ca\(^{+}\) lifetimes around 6.6–6.9 ns this would be about \(1.1\)–\(1.2\times10^8\,{\rm s}^{-1}\). That translation depends on the instrument matching the model and on acceptance of all Raman arrival times. The experiment establishes the heralded Bell overlap, with no direct calibration of a selector rate. [Ca\(^{+}\) lifetime measurements and their discrepancy](https://doi.org/10.1103/PhysRevA.101.012509)

The absolute Raman yield per input photon is also predicted. With the Fourier convention for which \(\int|\tilde f|^2\,d\omega/(2\pi)=1\),

$$
Y(\delta)=\gamma_R |g|^2\left(1+\frac{\lambda}{\gamma}\right)
\int\frac{|\tilde f(\omega)|^2}{[(\gamma+\lambda)/2]^2+(\delta-\omega)^2}\,
\frac{d\omega}{2\pi}.
$$

This is the input spectrum convolved with a Lorentzian of angular-frequency width \(\gamma+\lambda\). The line area is independent of \(\lambda\) because the Lorentzian integral cancels the prefactor. For a narrowband input and unchanged optical coupling, both the normalized peak yield and the coherence fraction equal \(\gamma/(\gamma+\lambda)\). A prompt dephasing of the orthogonal incident polarization modes that preserves each mode's intensity and spectrum reduces the surviving coherence but leaves the summed Raman yield unchanged in the same matched-path model.

## Separate what the experiment can identify

Scan the detuning and measure the absolute Raman yield together with the two-outcome, phase-corrected spin–partner coherence. Calibrate the natural linewidth or lifetime, incident spectrum, unequal path efficiencies, magnetic phase noise, and the timestamp acceptance. A longer, narrowband photon would make the linewidth prediction easier to test. Varying the optical decay rate with a calibrated branch-preserving cavity gives another test. After accounting for collection, an excited-state mechanism with a fixed \(\lambda\) predicts the same excess width and a coherence loss that is smaller for faster decay. A prompt path choice supplies no such connection. The absolute rate scan also tests whether a shorter time gate is hiding the selected trajectories.

There is an exact limit to that inference. In the convention \(\mathcal D[A]\rho=A\rho A^\dagger-\{A^\dagger A,\rho\}/2\), the proposed jump generator satisfies

$$
\lambda\big(\mathcal D[P_0]+\mathcal D[P_1]\big)
=\frac{\lambda}{2}\big(\mathcal D[P_0+P_1]+\mathcal D[P_0-P_1]\big).
$$

The right-hand side comes from independent classical white Hamiltonian fluctuations in a common and a differential excited-state energy. With the corresponding noise strengths and both fluctuation records discarded, it gives the same averaged dynamics, including under the same optical coupling. Thus a measured width and coherence relation could identify dephasing on the occupied excited levels, while still leaving its physical source undetermined. A selector needs a specified physical field or record that can be tested separately from those ordinary fluctuations, or a prediction outside this shared generator. Absorption and a readable herald already occur with usable entanglement across the alternatives.

Run `python research/2026-12-outcome-selection/raman_selection_check.py` with NumPy and SciPy. It computes the limits from the published inputs, integrates the finite-pulse model, checks the line-area identity, and verifies the generator equality on a basis of matrices.
