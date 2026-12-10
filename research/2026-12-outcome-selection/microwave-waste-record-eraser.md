# Does the first conversion in a microwave counter pick the detector outcome?

**Result.** A working microwave photon counter converts an incoming excitation into a qubit record and a photon in a second output line. Its published tomography rules out a compulsory sharply timed outgoing photon on the click cohort in the tested model. It also suggests an outcome test distinct from a timing test. Mix the emitted photons from two such counters before reading either qubit. If the first conversion already projected onto one counter, the mixture cannot recover entanglement between the two qubits. If the conversion was coherent and only the outgoing photon carried the information, an appropriate measurement of that photon can reveal the entanglement.

## A qubit record and an outgoing photon in an actual detector

Lescanne et al. couple an input resonator, a transmon, and an outgoing resonator through a parametrically activated Josephson process. The effective driven interaction transfers an input excitation into one qubit excitation and one photon in the outgoing line, called the waste line in the experiment. The qubit is read afterward and gives the ordinary counter bit. The strong coupling of the waste resonator to its line supplies the practical irreversibility when that field is disregarded. The reported pulsed detection efficiency was 58%. In click-conditioned microwave tomography they recovered a single-photon probability in the dominant outgoing temporal mode of \(P_1=0.75^{+0.06}_{-0.09}\). The quoted range is from a gain calibration uncertainty, rather than a confidence interval for all measurement systematics. [Lescanne et al., experiment, Fig. 4 and Appendix H](https://doi.org/10.1103/PhysRevX.10.021038)

The test has three physical stages. The incoming excitation couples into the buffer. Parametric conversion switches the qubit and launches the waste photon. Qubit readout supplies the reported result. A rule that selects the detector at the second stage can agree with the same final click rate as ordinary coherent conversion. Its prediction differs when the waste photon is retained coherently.

## How sharp could the already-emitted photon be in time?

Let \(u(t)\) be the normalized temporal mode used in the tomography. If a component of the click cohort emits one photon whose state is confined to some interval of duration \(\Delta\), its single-photon overlap with \(u\) is bounded by
\[
m_\Delta=\sup_s\int_s^{s+\Delta}|u(t)|^2\,dt .
\]
This follows by projecting \(|1_u\rangle\) onto the interval subspace and applying Cauchy–Schwarz. The interval can vary arbitrarily from trial to trial. If a fraction \(f\) of the click cohort is of this sharply timed one-photon type and the rest is unrestricted, \(P_1\le f m_\Delta+1-f\). Hence \(f\le (1-P_1)/(1-m_\Delta)\). The interval is a restriction on the **outgoing photon state**. An earlier internal excitation of the waste resonator can still ring down coherently, so these data alone do not time a possible projection of the circuit.

I extracted the green envelope in the published Fig. 4(c) directly from its PDF vector path, squared it, and normalized its area over the plotted window. This provides a readback of the displayed mode, with neither raw traces nor an independent mode estimate. For plotted intervals up to 100 ns, \(m_\Delta\simeq0.13545\). The maximum fraction is about **29%** at \(P_1=0.75\), or **39%** at the lower reported calibration value of 0.66. A model in which every accepted click emits a photon confined to one interval would need intervals of at least about 0.66 microseconds at the central estimate.

Another check avoids an assumption of at most one photon in every run. Split the outgoing temporal mode at the median of its weight, about \(1.7355\,\mu{\rm s}\) on the published axis. Write \(u=(u_E+u_L)/\sqrt2\), with \(u_E,u_L\) normalized in their respective time halves. If a mechanism completely dephases the photon **numbers in each half**, the reduced state of these two modes is a mixture of \(|n,m\rangle\). The balanced sum and difference modes have symmetric number distributions on each such input: exchanging them only changes the sign of one original half mode. If \(n+m\ne2\), the events of one photon in the sum and one photon in the difference are disjoint and equally probable, so each probability is at most \(1/2\). For total number two the three Fock inputs give \(1/2,0,1/2\) for one photon in the sum mode. Therefore full half-number dephasing in any member of the mixture contributes at most \(1/2\) to \(P_1\). At the reported central estimate, at most 50% of the click-conditioned cohort can obey this fully number-dephased model, or 68% using the lower calibration value. For a field that carries one emission quantum, an exact early/late photon record implements the corresponding dephasing on that subspace. A tag on just one photon in a more complicated multiphoton field need not dephase all half-number sectors.

## Erase the origin of the waste photon from two working counters

Send one photon, prepared coherently in paths \(A,B\), to two otherwise independent converters. The qubit that switches indicates which detector could supply the public record. Delay the qubit readout. Route the two waste lines into a balanced microwave hybrid and register one photon in either output port. The hybrid and its common photon analyzer must preserve the alternatives until their fields overlap. There is no extra shared entangled input. Comparing separate-line detection to hybrid detection tests whether routing the waste photon is what controls recoverability. Microwave which-path erasure and time-resolved erasure of frequency differences were demonstrated in remote entanglement experiments based on emission from qubits. Here the two qubits are the latches of **absorptive counters**, and the proposed comparison tests collapse at their conversion stage. [Narla et al., microwave erasure](https://doi.org/10.1103/PhysRevX.6.031036) · [Frequency-distinguishable photon erasure](https://arxiv.org/abs/1409.0907)

For ideal single-quantum conversion and a genuine waste-photon herald, define \(w_A,w_B\) as the input path weights times conversion and collection efficiencies. Let \(u_A(t),u_B(t)\) be normalized complex waste modes. The only latch states after a true herald are \(|eg\rangle,|ge\rangle\). For a port sign \(\pm\) and an analyzer time bin \(I_k\), the unnormalized matrix is proportional to
\[
\begin{pmatrix}
 w_A\int_{I_k}|u_A|^2&
 \pm e^{i\phi}\sqrt{w_Aw_B}\int_{I_k}u_Au_B^*\\
 \pm e^{-i\phi}\sqrt{w_Aw_B}\int_{I_k}u_A^*u_B&
 w_B\int_{I_k}|u_B|^2
\end{pmatrix}.
\]
The known input phase is included in \(\phi\). After the herald, a calibrated phase correction for each bin and port makes each off-diagonal term real and nonnegative. Including all these heralds, the recovered coherence and Bell fidelity are
\[
C_{\rm erase}=\frac{2\sqrt{w_Aw_B}}{w_A+w_B}
 \sum_k\left|\int_{I_k}u_A(t)u_B^*(t)\,dt\right|,
\qquad F_{\rm Bell}=\frac{1+C_{\rm erase}}2 .
\]
This is the maximum obtained by per-bin phase correction for these waveforms without discarding bins. If the carrier frequencies differ, phases in different bins cancel when integrated without correction, even when the intensity profiles agree. The time tag in this test belongs to the **later erasing analyzer**. It does not identify which first counter switched.

For equal exponential envelopes of energy decay rate \(\kappa\), frequency difference \(\delta\omega\), and bins of duration \(\Delta\) starting at the common onset, the bin factor in the sum is exactly
\[
\frac{\kappa}{\sqrt{\kappa^2+\delta\omega^2}}\,
\frac{|1-e^{-(\kappa-i\delta\omega)\Delta}|}{1-e^{-\kappa\Delta}}.
\]
It tends to one for fine bins and to the ordinary mode overlap for a bucket detector. As a design example with balanced arms, \(\kappa/2\pi=2.38\) MHz and an imposed detuning of 5 MHz give ideal Bell fidelities of 0.715 without timing correction, 0.952 with 50 ns bins, and 0.992 with 20 ns bins. The example uses the published order of magnitude of the waste-resonator linewidth as an exponential-pulse scale. The actual waveform in Fig. 4 is not an exponential ringdown, and a design using it should use the complex mode integral above. These are predicted fidelities, with readout errors, latch decay, phase instability, and detector jitter omitted.

If an actual physical projection at conversion has already selected \(|eg\rangle\) or \(|ge\rangle\), the joint state is a mixture of such latch records with corresponding waste states. Measuring the waste field can condition the mixture but cannot create entanglement in the latches. Thus a measured \(F_{\rm Bell}>1/2\) rules out compulsory sharp selection of the counter identity on the accepted preparations, given the specified independent latches and readout. More generally if a fraction \(f\) of accepted heralds had already selected a product record, the separable-component bound is \(f\le2(1-F_{\rm Bell})\). This uses an actual measured fidelity, not a fitted emission probability. Photon loss, distinguishability, and ordinary leakage can reduce the recovered coherence even if no objective collapse occurs. A low fidelity by itself leaves those explanations open. A hidden detector label that preserves both coherent amplitudes makes the same erasure prediction as coherent conversion.

**Reproduction.** Run `python waste_latch_eraser_check.py <final Lescanne PRX PDF>` with Python, NumPy, SciPy, and PyMuPDF. The final PDF used here has SHA-256 `d7b94011a8213448b8572813d7390a5c7f86c0f9a259cf4990286c8b07d39f86`. The script extracts the plotted envelope with the figure axis calibration, tests 3,320 balanced-split Fock cases, and checks the closed-form eraser against 160 independent bin integrals and 128 heralded density matrices. The single-counter tomography is published evidence. The two-counter erase-or-read comparison is a proposed test of where the detector outcome becomes actual.
