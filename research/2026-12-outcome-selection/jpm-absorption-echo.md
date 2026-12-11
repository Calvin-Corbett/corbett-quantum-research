# Does absorption in a Josephson detector already fix the outcome?

**Result.** A published Josephson photomultiplier separates intrawell absorption, interwell tunneling, and voltage readout. In its bright-state duration scan, the eventual click probability falls from 98.4% at 6 ns of absorption to 31.8% at 12 ns, then rebounds to 74.3% at 14 ns. A stable click label already written by 6 ns could account for at most 32.3% of the early reports if that label is read reliably by the later sequence. This rules out a simple permanent positive latch during the initial absorption. A two-detector echo gives a direct test for a sharp loss of phase during absorption, including when no stable label is available. In a model calibrated by the reported circuit parameters, approximately 42% of one-photon trials return a photon under either hypothesis, while the predicted interference visibility is near one for coherent absorption and zero for a complete which-detector projection. [Opremcak et al., Fig. 4 and Appendix F](https://doi.org/10.1103/PhysRevX.11.011027)

## The counter has distinct physical stages

Opremcak et al. move energy from a readout resonator into the shallow well of a Josephson element by briefly tuning the two into resonance. Their usual sequence then applies a 5 ns flux pulse to induce tunneling into the deep well, allows 30 ns for relaxation, and separately reads the flux state in reflection. They report that omitting the relaxation step causes roughly 5% of the tunneled population to return to the shallow well. They also independently show that resetting the resonator after a forced tunnel removes an observed spin-echo difference in a neighboring qubit, consistent with ordinary circuit crosstalk. That spectator echo is prepared after the forced tunnel. It cannot certify phase survival across an actual tunnel or test whether the tunnel selected a branch of the measured qubit. [Opremcak et al., Figs. 4, 7 and 8](https://doi.org/10.1103/PhysRevX.11.011027)

The [reproduction script](jpm_absorption_echo.py) recovers both 101-point curves from the vector paths in [the arXiv PDF](https://arxiv.org/pdf/2008.02346). Values below are digitized probabilities. The plotted traces do not supply individual shots or statistical confidence intervals for these points.

| Programmed absorption time | Report after the bright preparation | Report after the dark preparation |
| ---: | ---: | ---: |
| 0 ns | 0.57540 | approximately 0 |
| 5 ns | 0.98360 | 0.00120 |
| 6 ns | 0.98399 | 0.00220 |
| 8 ns | 0.60279 | 0.00061 |
| 10 ns | 0.85980 | approximately 0 |
| 12 ns | 0.31760 | approximately 0 |
| 14 ns | 0.74280 | 0.00021 |
| 100 ns | 0.00540 | 0.00100 |

Let $E$ be a positive, permanent mark already written by 6 ns during the common prefix of the early and extended sequences. Assume that when the sequence is extended to 12 ns this mark gives a later positive result with probability at least $\eta$. Then $p_{12}\ge\eta P(E)$, and even if every marked trial would also give a positive early report, its share of early reports is at most $p_{12}/(\eta p_6)$, capped at one. The ideal-retention value is $0.32277$. A model in which every early reported click already has a permanent mark must allow the later protocol to report fewer than a third of those marks. The observed 66.6 percentage-point drop between 6 and 12 ns makes it unsafe to identify the measured duration curve with the cumulative distribution of a persistent first positive trigger. The bright pointer contains approximately 27 photons on average and gives a substantial threshold signal even at the nominal zero hold time. These are probabilities of a later thresholded tunnel measurement, not direct measurements of the intrawell occupation or coherence.

## Interrupt the real detector just before the tunnel pulse

Use two resonator–junction pairs and prepare a coherent single excitation in the resonators, $(|r_A\rangle+e^{i\phi}|r_B\rangle)/\sqrt{2}$. Each $|r_i\rangle$ is a one-photon state on rail $i$ with both junctions ready, and $|j_i\rangle$ is the corresponding excitation in the shallow well of junction $i$. The pairs can have different microwave frequencies. The preparation and recombination must define the relative phase at those frequencies. Calibrate both arms separately with a single excitation. Numbers below use the two pairs on chip 1 of the published experiment.

1. Apply the absorption pulse for a calibrated duration on each arm. Choose the first cavity-amplitude zero, so surviving excitation sits in the two junctions rather than in either cavity. Check the occupancy with destructive probes on separate runs.
2. Omit the tunnel pulse. Reverse the resonant exchange by changing its phase by $\pi$, using phase control on one mode of each pair. Apply the same pulse widths on the way back. Calibrate the forward and reverse transfer, their phase references and the ordinary relative phase noise. An optional hold while the excitation sits in the junction can time the onset more closely at the cost of extra loss.
3. Recombine the two returning modes in a balanced mixer and count both output ports. Count vacuum and all other rejected outcomes. Accept either port of a single-excitation return, with identical acceptance for the two ports after calibration. One implementation adds coherent transfer back into the two transmons and mixes their single-excitation states before final readout. The quoted apparatus supplies the absorption and relaxation parameters. This two-rail phase-echo sequence is a proposed experiment.

Acceptance requires a surviving excitation, but does not tell which rail carried it. With an initially cold loss bath and negligible repopulation, ordinary amplitude loss removes the excitation from an accepted event. Test repopulation with empty inputs and pulse-matched runs. Use localized one-rail inputs to calibrate unbalanced transmission and output assignment. A calibrated random relative phase at the junction dwell provides a positive control for loss of interference at the same acceptance.

## Separate energy loss from selecting a detector

In the linear one-excitation approximation, the surviving state on each arm evolves during a flat resonant pulse by

$$
 M_g(t)=\exp\left[t\begin{pmatrix}-\kappa_r/2&-ig\\-ig&-\kappa_j/2\end{pmatrix}\right],
 \qquad M_{-g}(t)=M_g(t)^\dagger .
$$

This treats ordinary energy loss as Markovian with independent vacuum loss channels and uses the same rates on the reverse pulse. Write $a=|\langle r|M_g|r\rangle|^2$ and $b=|\langle j|M_g|r\rangle|^2$. Under coherent absorption the round-trip return amplitude is $a+b$. A sharp location event at the turnaround is modeled by a projective update with three sectors, junction $A$ excited, junction $B$ excited, and neither excited. The projection retains the excitation and deletes coherence between those sectors. If that event acts with probability $q$ at the turnaround and the arms are matched, the return probability $P$ and accepted fringe visibility $V$ are

$$
 P=(1-q)(a+b)^2+q(a^2+b^2),\qquad
 VP=(1-q)(a+b)^2+q a^2.
$$

The $a^2$ term in the fringe comes from the coherent cavity component in the common neither-junction sector. At the first cavity zero $a=0$, the models have exactly the same $P=b^2$ and $V=1-q$. An actual junction choice that physically erases the other branch would remove the fringe while preserving the return population. A hidden choice that preserves the other branch's ability to interfere remains compatible with this echo. For unequal arms at their individual zeros, use $b_A$ and $b_B$ for the one-way surviving junction populations. The return is $(b_A^2+b_B^2)/2$, and $V=(1-q)2b_A b_B/(b_A^2+b_B^2)$ before other phase loss.

With $d=(\kappa_j-\kappa_r)/4$ and $\Omega=\sqrt{g^2-d^2}$, the first cavity zero is $t_*=(\pi/2+\arctan(d/\Omega))/\Omega$ for the reported underdamped couplings. At this time $b=\exp[-(\kappa_j+\kappa_r)t_*/2]$. Appendix F reports $g/2\pi=62$ and $63$ MHz, junction energy lifetime 5 ns measured with the junction detuned, and cavity lifetimes 1.53 and 1.51 μs. If these measured rates carry over to the resonant pulses and flat-pulse reversal is realized, the two cavity zeros are 4.398 and 4.322 ns, giving one-way populations 0.6433 and 0.6482 and a round-trip acceptance of 0.4170. The resulting imbalance alone permits visibility 0.99997. An alternative estimate taking 5 ns as the undamped half-swap gives a matched-arm zero at 5.580 ns and acceptance 0.3276. Flux ramps, resonant loss and finite pulse duration need independent calibration. These are single-photon model predictions and do not fit the bright-state threshold curve.

In the ideal cold-bath model at the cavity zero, the probability of a photon in the two final ports is $P(1\pm V\cos(\phi+\phi_0))/2$. Thus calibrated recovery excludes a complete sharp selection at absorption even with substantial measured energy loss. Loss of contrast alone is consistent with ordinary unobserved phase noise or another record in the bias or microwave circuit. With calibrated balance factor $D=2b_A b_B/(b_A^2+b_B^2)$ and no false accepts, $q\le 1-V/D$ if additional phase loss only reduces the coherent term and the mark leaves subsequent acceptance unchanged. If a putative event also changes the survival probability, the conditional phase data constrain the accepted ensemble and the return rate becomes a separate observable. A claim about the fraction marked across all trials then requires a loss model or bounds on the survival of the marked subgroup.

The same count-matched comparison extends to states with a small fixed photon number in a linear model when all photons must return. With the quoted parameters the ideal acceptance is 17.4% for two photons and 7.25% for three. The linear extrapolation for 27 photons gives $5.6\times10^{-11}$, illustrating why an all-return control at the published bright drive is impractical under that loss model. The single-excitation test directly addresses a law tied to the first absorbed photon. A later threshold or tunnel-triggered law requires a further stage-specific test and independent control of radiation produced by the tunnel.

The [existing first-click echo](finite-detector-collapse-echo.md) supplies the abstract distinction between a coherent detector and a physical projection. Here the new checks are the real duration-dependent latch limit and a loss-matched interruption at a calibrated cavity zero in a Josephson counter. The script validates the echo law against 500 independently propagated density matrices with stochastic rates, pulse durations and projection fractions. It checks the analytic zeros with matrix exponentials. For reproduction, use Python with PyMuPDF, NumPy and SciPy and the linked arXiv PDF checked by hash.
