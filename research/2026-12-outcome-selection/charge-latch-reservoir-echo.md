# Did loading the latch choose the qubit's state?

A silicon quantum-dot detector converts a qubit-dependent transition into a long-lived charge state by taking one electron from a reservoir. Closing the barrier holds the charge signal for much longer than the loading pulse. A separate reset opens the barrier again. In the archived resets, **988 of 1,000** trials with reset pulses and **802 of 1,000** without them ended on the high-current side at the 2 ms readout. This is evidence of charge reset. The missing measurement is whether returning charge can restore the original qubit phase when it fills the very reservoir hole created by the loading event. [Park et al., Fig. 2 and Methods](https://doi.org/10.1038/s41534-025-01094-x).

## Calibration from the published charge data

The operating pulse lets the logical-one branch load the latch during a nominal 250 ns step. The electronics acquire the later charge signal over 600 μs. The basis mapping, loading event, analog readout and digital threshold are distinct stages. At 1.9–2.1 ms on the archived example traces, the mean currents are 511.63 pA for logical zero, 484.12 pA for logical one with reset and 482.48 pA for logical one without reset. At 2.6–2.9 ms the same three examples read 512.18, 518.75 and 486.53 pA. These are three selected traces. The reset counts above come from two independently measured 1,000-shot histograms in Fig. 2g. I multiplied each density bin by its width and by 1,000, verifying integer counts and the total for each histogram. A threshold at 235.7 pA lies in a gap with no occupied bin crossing it. [Archived HDF5, Fig. 2d and 2g](https://doi.org/10.5281/zenodo.13368027).

The no-reset signal histogram in Fig. 2e also reconstructs 1,000 counts. Refitting the archive's published Gaussian curves gives the reported SNR of 10.200. The complete bins between 218 and 224 pA contain 23 observed counts, whereas integrating those same fitted curves gives 2.25. The excess could include changes of charge during integration, noise or other detector imperfections. The mixed histogram supplies no truth labels for the intermediate-current trials. The Gaussian peak separation is therefore insufficient to infer when an individual trial acquired a stable charge. [Archived HDF5, Fig. 2e](https://doi.org/10.5281/zenodo.13368027).

## A charge-conserving reversal

Consider an engineered version at low temperature with one possible electron transfer and a coherent single reservoir channel. Denote the bright input by $|B\rangle$, the loaded charge by $|L\rangle$, and the dark input by $|D\rangle$. Take the reservoir to start in a pure filled reference state $|0_E\rangle$. In a flat-band one-transfer model the two branches just after the pulse have the form

$$
|D\rangle|0_E\rangle,\qquad
\sqrt p\,|B\rangle|0_E\rangle+\sqrt{1-p}\,|L\rangle|1_h\rangle.
$$

Here $p$ is the bright-branch probability of no transfer. $|1_h\rangle$ is a normalized one-hole state. The extra electron on the dot is balanced by the hole in the reservoir. The coherent transfer in this model uses no external source of charge. The historical data do not establish a pure outgoing hole mode or coherence of the device after loading.

Let $\eta$ be the capture efficiency for the accessible receiver mode $u$. The probability of catching the hole conditional on transfer is $\xi=\eta|\langle u|h\rangle|^2$. The remainder leaves in orthogonal inaccessible modes. Assume a possible early declaration damps just the coherence between transfer and no transfer by a factor $g\in[0,1]$ at fixed populations. One implementation of this model is a mixture with an ideal projective measurement of whether transfer occurred, applied with probability $1-g$. Starting with an entangled reference or an equatorial qubit, the magnitude of the recoverable spin fringe is exactly

$$
C_{\rm opt}=\sqrt{p+(1-p)\xi g^2}.
$$

Tracing out the inaccessible modes leaves an off-diagonal operator from $|D,0_u\rangle$ to the vector $\sqrt p\,|B,0_u\rangle+g\sqrt{(1-p)\xi}\,|L,1_u\rangle$, with a known phase absorbed into $u$. Any local decoder is bounded by the trace norm of this operator. A unitary in the fixed total-charge sector aligns the vector with $|B,0_u\rangle$ and attains the norm. Both components of the vector have the same charge. The phase-insensitive population of the lost-hole sector cannot contribute to this fringe.

In the model where the first transfer always makes an irrevocable declaration, $g=0$ and the maximal contrast is $\sqrt p$, even with a good receiver. With all controls calibrated, a contrast $C>\sqrt p$ excludes that model. More generally, using $\xi\le1$ gives $g\ge\sqrt{(C^2-p)/(1-p)}$ when $C^2>p$ and $p<1$. In the ideal number-conserving model this constrains the fraction of trials with a perfect declaration of transfer versus absence. The conclusion requires that the transport and analyzer do not regenerate a relative phase from new preparation.

## Change the hole mode at fixed charge dynamics

Use two nonoverlapping loading windows. With a time-dependent transfer rate $\Gamma(t)$, the survival probability in a flat-band irreversible-propagation approximation is $p=\exp(-\int\Gamma\,dt)$. The mode leaving the barrier has an amplitude proportional to

$$
\sqrt{\Gamma(t)}\exp\!\left(-\tfrac12\int_0^t\Gamma(t')\,dt'\right)e^{i\phi(t)}.
$$

Choose the first window to have integrated rate $-\log[(1+p)/2]$. The two windows then each carry half the total transfer probability. Apply a relative phase of 0 or $\pi$ to the second temporal component. The two generated hole modes $h_+$ and $h_-$ are orthogonal and have the same transfer-time density and final charge populations. This phase can be implemented by a calibrated detuning step while the barrier is off. Check population and timing for both programs and compensate any phase added to the undecayed spin. Hold the phase reference of the receiver fixed.

Program the coherent receiver to return first $h_+$ and then $h_-$. Without an early declaration, recovery follows the match between the pulse and receiver. An exact transfer declaration gives the same $\sqrt p$ ceiling in all four settings. In a synthetic design check with $p=0.20$ and $\eta=0.75$, the matched and orthogonal recoveries are 0.894 and 0.447. Mesoscopic capacitors provide experimental precedent for timed electron and hole emission. The proposed latch test still requires a receiver that catches and refills a specified hole mode, a separate calibration of its capture probability, and a protected phase readout. The current archive measures occupancy after opening the ordinary reset barrier. [Fève et al., coherent single-electron source](https://doi.org/10.1126/science.1141243).

## Reproduce

Run `python charge-latch-reservoir-echo.py figure_data.hdf5` with NumPy, SciPy and h5py on the archived HDF5. The verifier checks 128 equal-probability loading pairs, 512 explicit reduced states, and the recovered contrast against each cross-block singular value. It can run without the HDF5 to check the model alone. [Source data](https://doi.org/10.5281/zenodo.13368027).
