# Did an optical interaction already choose the detector outcome?

The optical parity receiver in the [previous calculation](optical-parity-loss-limit.md) can lose extra photons carrying copies of its reported bit. A receiver built around one signal photon has a different failure mode. Collecting that photon leaves no second signal photon carrying the bit. An interferometer can still admit only the optical states that make an early choice look rare. The physically testable additional assumption is a calibrated bound on the chance of admitting **every** valid one-photon state, including states conditioned on an upstream choice.

## Put the choice at a defined physical stage

Prepare a protected reference \(R\) entangled with the parity of the system \(S\). Let \(|0_L\rangle\) and \(|1_L\rangle\) be encoded states of opposite parity. Couple \(S\) to a source so one optical excitation is emitted as either a photon in the early mode \(|e\rangle\) or one in the late mode \(|l\rangle\). The ideal state after emission is

\[
\frac{|0_R0_L\rangle|e\rangle+|1_R1_L\rangle|l\rangle}{\sqrt 2}.
\]

Test a trigger placed before analyzing the photon. Direct arrival-time readout reports parity. A phase measurement mixes \(|e\rangle,|l\rangle\), with both phase outputs registered and their signs used for a phase correction on \(S\). Under coherent evolution this restores the \(RS\) Bell state. If the proposed trigger already projected \(S\) onto one parity, then the later optical measurement and local correction on \(S\) leave \(RS\) separable on that run. The output has Bell fidelity at most \(1/2\). This uses a reference with no post-trigger coupling to the device and an analysis that applies no gates between \(R\) and \(S\).

An NV spin experiment demonstrated early and late emission with a spin flip between them, followed by conversion from 637 to 1588 nm. For the proposed receiver, delimit the trial before any setting choice and characterize vacuum, reexcitation, frequency-conversion noise, dark counts, and modes outside the calibrated optical band. Calibration of other records, such as phonons or light coupled to the pump, is necessary to interpret a reduction in recovered phase. A verified one-signal-photon emission removes the extra signal-photon copy in the accepted genuine signal events. [Tchebotareva et al.](https://doi.org/10.1103/PhysRevLett.123.063601)

## The condition that makes the result apply to all attempts

Write the two-dimensional acceptance effect of the optical receiver as \(E\). The probability for a state \(\rho\) to count as accepted is \(\operatorname{Tr}(E\rho)\). Use a lower and an upper eigenvalue bound \(0<a\le b<1\), so \(a I \preceq E \preceq b I\). The attempts are defined at the entrance of this calibration. Collection and transfer before that point must be included in the calibration or in a measured invalid-trial budget if they are part of the proposed trigger test.

For balanced components in a passive unbalanced interferometer, one central output has effect

\[
E_+=\frac{\eta}{2}|+\rangle\langle+|,\qquad
|+\rangle=\frac{|e\rangle+|l\rangle}{\sqrt2},
\]

where \(\eta\) is the common transmission and detector efficiency. Both basis inputs pass with probability \(\eta/4\). The orthogonal coherent input has zero acceptance. Monitoring the two central outputs instead gives \(\eta I/2\). An ideal active switch and delay that convert early and late to orthogonal polarizations in a single common time window give \(\eta I\) when both output channels are accepted. Active coherent conversion has a laboratory precedent. [Kupchak et al.](https://doi.org/10.1103/PhysRevA.96.053812)

Calibrate the real receiver with \(|e\rangle, |l\rangle, (|e\rangle+|l\rangle)/\sqrt2, (|e\rangle+i|l\rangle)/\sqrt2\). Absolute acceptance frequencies determine both diagonal entries and both components of the off-diagonal entry. Take an eigenvalue bound over the calibration uncertainty and across any spectral, polarization, or timing modes allowed into the test. Include additional settings and time intervals in the calibration when they change acceptance. This makes the bounds apply to conditional states after the hypothesized choice as well as to the usual signal. Photon-count statistics alone on the two time bins leave the dark coherent mode unconstrained.

## Sharp upper bound on the fraction chosen early

Let \(p\) be the overall probability of acceptance and \(q\) the pre-analysis fraction in which the candidate has made a sharp choice. With Bell-state fidelity \(F_H\) conditional on acceptance, put \(\gamma=p\max(0,2F_H-1)\). At least \(\gamma\) of all attempts must have been accepted without a prior sharp choice. The same calculation applies to a signed contrast \(C\) with selected mean at most zero and arbitrary mean at most one by setting \(\gamma=p\max(0,C)\). Where some accepted shots can fake that witness even after a sharp choice, subtract an upper bound on their accepted probability from \(\gamma\) and truncate at zero.

Let a fraction up to \(\epsilon\) be outside the calibrated sector, with arbitrary acceptance. Model this sector as flagged or as a mixture for the acceptance and witness statistics. A block-diagonal instrument between the valid sector and its complement suffices. A leakage probability by itself supplies no such decomposition if relevant effects couple the sectors coherently.

Split the invalid mass into \(x\) selected and \(y\) unselected. The accepted selected mass ranges from \(a(q-x)\) to \(bq+(1-b)x\). The accepted unselected mass ranges from \(a(1-q-y)\) to \(b(1-q)+(1-b)y\). The two masses must sum to \(p\) and the second must be at least \(\gamma\). Thus feasibility requires

\[
\begin{aligned}
q&\le 1-\gamma,\\
x&\ge \max\{0,q-(p-\gamma)/a\},\\
y&\ge \max\{0,[\gamma-b(1-q)]/(1-b)\},\\
x+y&\ge\max\{0,1-p/a,(p-b)/(1-b)\}.
\end{aligned}
\]

These conditions suffice with \(x\le q,\ y\le 1-q,\ x+y\le\epsilon\). The last condition in the display lets the two accepted intervals sum to \(p\). The conditions on \(x\) and \(y\) ensure the interval of achievable accepted unselected mass reaches \(\gamma\) when the total is fixed at \(p\). If the first two minimum allocations for \(x,y\) give too little total invalid mass, increase either allocation up to its population size. This can only widen the accepted intervals. Eliminating those allocations gives the sharp bound from these data alone

\[
q \le \min\left\{
1-\gamma,\;
\epsilon+\frac{p-\gamma}{a},\;
1-\frac{\gamma-(1-b)\epsilon}{b},\;
b-\gamma+(1-b)\left(\epsilon+\frac{p-\gamma}{a}\right)
\right\}.
\]

Compatibility requires \(0\le\gamma\le p\) and \(a(1-\epsilon)\le p\le b+(1-b)\epsilon\). The final term accounts for the same invalid budget having to cover missed selected trials and accepted unselected trials. For \(a=0.15\), \(b=0.25\), \(\epsilon=0.10\), \(p=0.20\), and \(C=0.55\), it bounds \(q\) by \(0.665\), below either term containing a single divided fraction. Extremizers can be realized in the statistical model by mixtures with the admissible acceptance probabilities and witness scores. The bound makes no independence assumption about loss and prior choice. The [checker](single_photon_parity_acceptance_check.py) verifies the interval reduction against 516 linear programs.

With \(a=b=p=\eta>0\) and \(\epsilon=0\), \(q\le1-\gamma/p\), so \(q\le 2(1-F_H)\) for \(F_H\ge1/2\) or \(q\le1-C\) for positive contrast. A small calibrated common efficiency increases the shot requirement while preserving the population bound. Using a receiver whose minimum acceptance is zero removes the lower-acceptance constraint on selected trials. A known upper acceptance can still constrain the unselected trials through \(\gamma\le b(1-q)+(1-b)\epsilon\).

## What the archived optical counts already show

I reprocessed the 1,595 archived, arrival-gated spin-readout records for the equatorial settings in Tchebotareva et al. The \(-X\) and \(-Y\) settings reverse the **spin** analyzer while continuing to measure the same photonic output for the respective basis. I used the archived spin-readout response with slope \(0.9352\). The common additive readout offset cancels when taking the difference of opposite-setting frequencies. All archived rows are included and the results have no background subtraction or correction for interferometer visibility. [Original experiment](https://doi.org/10.1103/PhysRevLett.123.063601) · [Trial archive and calibration notes](https://doi.org/10.4121/uuid:b0b73eda-f654-49d1-a5bc-5896c8016502)

| Basis | Spin zero, standard setting | Spin zero, reversed setting | Contrast with spin-readout calibration | Upper fraction chosen in accepted shots, central | Upper fraction, counting-only 95% |
| --- | ---: | ---: | ---: | ---: | ---: |
| \(X\) | 156/233 | 239/562 | 0.2612 | 0.7388 | 0.8520 |
| \(Y\) | 201/548 | 169/252 | 0.3249 | 0.6751 | 0.7856 |

The test in this dataset is a sharp selection of the NV spin's computational basis following emission and before its equatorial analysis. A projected spin has zero equatorial expectation, provided intervening operations preserve the spin basis up to the calibrated readout pulses, and the recorded cohort is independent of the later spin outcome given the herald. The absolute frequency difference is the magnitude of the equatorial score in an equal-weight mixture of the two accepted setting groups. It gives the individual basis bounds \(1-C\) on that mixture. The intervals use separate two-sided Hoeffding bounds on the difference, with radius \(\sqrt{\log(40)(1/n_++1/n_-)/2}/0.9352\) and independent counting at fixed readout calibration. They omit calibration uncertainty, readout bias drift, and any spurious spin contrast from uncalibrated additional operations.

These fractions refer to the recorded shots, including noise clicks. If a proposed trigger acts only on genuine signal emissions, spurious accepted events that could contribute their own spin contrast require a separate budget before applying the bound to that signal population. The original experiment's second optical output was unavailable during metrology. Consequently the archive provides an accepted-shot phase check and no verified positive lower eigenvalue for the trial acceptance. The two separate spin contrasts above are also insufficient to reconstruct a common recovered Bell state across settings. [Figure 3 and experimental readout](https://repository.tudelft.nl/file/File_0f6348a2-a806-4fe3-8fa1-d6a7f3cea0c5#page=3)

## How to test a trigger

Insert the candidate interaction at a clocked time. Prepare the same \(RS\) state and receiver in two runs and calibrate \(p,a,b,\epsilon\) in each. Turn the interaction on in one and bypass it in the other. Reverse its controlled coupling before the parity analysis and test both the direct bit and recovered Bell fidelity. Near-unit recovered fidelity with a calibrated acceptance floor excludes a compulsory irreversible choice at the candidate stage. A loss of fidelity alone admits ordinary leakage before the reversal. A positive claim needs a quantitative excess over the independently measured leakage and apparatus errors, with the time and strength dependence specified by the candidate. This applies to a reversible force interaction as well as to optical emission. For a gravity candidate one can repeat the reversal with different controlled mass configurations and compare against a specified gravitational rate and probe response. [Force-parity protocol](gravity-mirror-probe-parity.md) · [Concrete gravitational trigger model](gravity-flash-first-choice-test.md)
