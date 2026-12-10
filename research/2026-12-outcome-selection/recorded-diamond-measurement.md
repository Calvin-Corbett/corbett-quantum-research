# Did a recorded photon result irreversibly select the diamond nuclear spin?

**Result.** Blok et al. recorded an optical probe result in real time and used it to set a second measurement on a diamond nuclear spin. Their final spin still carried coherence that a sharp earlier assignment of its measured spin value would destroy. Reanalyzing their published feedback plot at the \(8\,\mu\mathrm s\) readout setting excludes a compulsory earlier sharp spin projection in the successful cohort, under a calibrated absence of transverse re-preparation. The central values also constrain a projection triggered only by a detected first photon, with weaker evidence for that branch. This is an analysis of existing bench data.

## 1. Which system made which record?

Blok et al. used the nitrogen nucleus as the measured qubit and the nitrogen-vacancy electron spin as a meter. A controlled hyperfine interaction correlates the meter with the nuclear \(Z\) basis. The meter is read by driving a spin-selective optical transition. Fluorescence is counted in \(1\,\mu\mathrm s\) intervals and the laser is stopped at the first detected photon, or at the deadline when the detector remains silent. The first meter answer determines the strength of the second nuclear measurement in real time. The nuclear spin is subsequently analyzed by tomography. The Methods report that direct nuclear single-qubit rotations are used in preparation and tomography, with the feedback itself performed through the measurements. In particular the feedback experiment in Fig. 4 has a completed, useful first meter record before later nuclear analysis. The separate tomography of Fig. 2 moves a nuclear basis rotation before the meter readout, so its process fidelities are excluded from this timing inference. [Blok et al., Nature Physics, Figures 2–4 and Methods](https://doi.org/10.1038/nphys2881). [Published PDF hosted by QuTech](https://qutech.nl/wp-content/uploads/2017/03/Manipulating-a-qubit-through-the-backaction-of-sequential-partial-measurements-and-real-time-feedback.pdf).

The apparatus makes a definite **meter** answer. The hypothesis tested here is the extra step that the first meter reading irreversibly makes the **nuclear** \(Z\) value definite. For that step to imply a verifiable prediction, assume all subsequent operations before the tomography preserve mixtures diagonal in nuclear \(Z\), including when conditioned on feedback success. The ideal diagonal measurement filters and phase evolution have this property. Stochastic nuclear flips between the two basis states also preserve it. A process that can coherently re-prepare nuclear spin from such a mixture needs separate calibration. This divides the role of the recorded fluorescence from the dynamics of the spin it partly measures.

## 2. Convert the measured state to a bound on early selection

At the first strength in the feedback demonstration, \(\theta_1=20^\circ\), the target nuclear state has \(X\) component \(\cos\theta_1\) and a \(Z\) component of magnitude \(\sin\theta_1\). Both conventions for the sign of \(Z\) give the same bound. Its ideal-state overlap with any nuclear \(Z\)-diagonal state is at most
\[
 M=\frac{1+\sin20^\circ}{2}=0.6710101\ldots .
\]
Let \(S\) be the adaptive protocol's probability of announcing success, and let \(F\) be the measured target-state fidelity among those announcements. If a fraction \(f_s\) of the successful runs had already undergone the proposed irreversible nuclear projection and the remainder follows any physical preparation, then \(F\le(1-f_s)+Mf_s\). This bound allows arbitrary selection bias in which runs later announce success. It gives
\[
 f_s\le\frac{1-F}{1-M},\qquad
 \Pr(\text{success and no earlier sharp nuclear projection})
 \ge S\max\left(0,\frac{F-M}{1-M}\right).
\]
The second result bounds a fraction of **all** trials without assuming anything about rejected trials. If feedback can move a selected nuclear state by trace distance at most \(\delta\) from some \(Z\)-diagonal state, use \(M+\delta\) in both inequalities. The \(8\,\mu\mathrm s\) central fidelity requires a deviation of about \(0.149\) above the strictly diagonal ceiling to explain the entire successful cohort by such a later coherent re-preparation.

## 3. Separate the detected-photon branch as far as the data allow

In Fig. 4a a first bright result goes directly to success. The alternative can add successes through a second measurement. Let \(B\) be the first-bright probability, using the single-measurement success probability from the matched control in Fig. 4b. This uses the experiment's assignment of the bright electron state to \(|0\rangle\) and assumes the first readout statistics are the same in the feedback and single-measurement sequences. If \(F_B\) is the fidelity of initial-bright trials, the other successful branch contributes at most one per run to the fidelity, so
\[
 F_B\ge 1-\frac{S(1-F)}{B}.
\]
This calculation uses no tomography collected only on the bright branch. If the proposed projection is tied only to a detected photon, the resulting lower bound on \(F_B\) constrains the relevant cohort through \(f_B\le (1-F_B)/(1-M)\).

The following point values are read from the vector elements in the published Fig. 4b. The protocol success probabilities are from the lower panel and the state fidelity from the upper panel. The checker extracts the plot coordinates from the identified public PDF and applies its plotted axes. These are figure values, rather than a re-fit of raw photon counts.

| Maximum readout time | Successful-state fidelity \(F\) | Adaptive success \(S\) | First-bright probability \(B\) | Upper bound on \(f_s\) | Lower bound on \(F_B\) |
| ---: | ---: | ---: | ---: | ---: | ---: |
| \(4\,\mu\mathrm s\) | 0.780 | 0.158 | 0.096 | 0.669 | 0.638 |
| \(6\,\mu\mathrm s\) | 0.818 | 0.270 | 0.164 | 0.552 | 0.701 |
| \(8\,\mu\mathrm s\) | 0.820 | 0.322 | 0.201 | 0.547 | 0.711 |
| \(10\,\mu\mathrm s\) | 0.753 | 0.418 | 0.287 | 0.751 | 0.640 |
| \(15\,\mu\mathrm s\) | 0.720 | 0.518 | 0.375 | 0.851 | 0.614 |

At \(8\,\mu\mathrm s\) the central numbers require at least \(45.3\%\) of the successful cohort, or \(14.6\%\) of all trials, to have avoided the stipulated early projection. The paper's displayed fidelity bar at that point extends down to about \(0.791\), still above the diagonal ceiling. The inferred first-bright fidelity at the point estimate is at least \(0.711\). Taking the low displayed \(F\) and \(B\) and high displayed \(S\) gives a lower bound of about \(0.64\), below \(M\). The plotted error bars are 68% intervals. This last calculation is a sensitivity to jointly varying figure values, without an assumed covariance or a new joint confidence level. The successful ensemble provides the stronger evidence, while inferring a fluorescence-only collapse limit calls for tomography explicitly conditioned on the first photon. The bound formula for that direct measurement is \(f_B\le(1-F_B)/(1-M)\).

For comparison, the separate readout-dephasing control in Fig. 3c held the nuclear spin initially transverse and read the electron meter. Conventional illumination brought the target-state fidelity to \(0.5\); stopping illumination dynamically left \(0.615\pm0.002\). This corresponds to a residual transverse component \(0.230\pm0.004\) along the prepared axis in that control. This is an aggregate meter-illumination test with the ancilla initially prepared, not a first-bright-conditioned measurement of the partially measured spin. It identifies a physical control over ordinary loss of coherence: continued optical exposure after the meter has already produced a result can suppress coherence that a faster stop leaves available.

## 4. Test the first photon directly

In a follow-up, retain the time bin of the first detected meter photon, turn off optical excitation by that recorded bin, and verify the nuclear state without accepting only feedback successes. Separate first-bright and first-silent trials before choosing the verification basis. The most robust version prepares the nuclear spin entangled with a protected reference. A local nuclear reset or feedback pulse could then create new single-spin coherence, but cannot restore entanglement with an isolated reference after a sharp projection. A recovered Bell fidelity \(F_{\rm Bell}\) on a specified cohort would imply \(f\le2(1-F_{\rm Bell})\) for such projections. Conventional and dynamical-stop exposures can be compared at the same first-report definition. This relates the [silent-photon test](repeated-photon-silence.md) to a meter that makes real, durable recorded decisions in a laboratory. The existing feedback data exclude a universal rule that its completed first measurement always irreversibly selects nuclear \(Z\), under the stated dynamics. The fluorescence-only follow-up has not been run here.

Run `python recorded_diamond_measurement_check.py /path/to/blok-2014.pdf` with the linked QuTech version. It verifies the public PDF hash and extracts the values from Fig. 4b using its vector coordinates.
