# Does a real photon click already say which ion emitted it?

**Result.** Liu et al. absorb a herald photon in an intermediate detector, then measure the quantum state of the remote ions. The archived Bell-test value is $S=2.575765$ at the end of 405,145 heralded rounds. If a permanent early source decision would leave the heralded ions separable, at most **30.5%** of the accepted Bell-round ensemble can have made such a decision at the point estimate, given independent settings and local measurements after the herald. The bound is **18.8%** if the accepted ions are qubits measured by the same two local observables throughout the tested ensemble. Separate archived tomography on the two signs gives consistent evidence. The physical herald records an output of a joint optical interference measurement while the matter state retains coherence between the two emitting alternatives. [Liu et al.](https://doi.org/10.1038/s41586-026-10177-4) [Deposited source data](https://doi.org/10.5281/zenodo.18218281)

## The detected photon is consumed, and the ions still carry the phase

The experiment weakly excites remote calcium ions. A single photon can be emitted by either ion, with the corresponding ionic excitation transferred to the other spin level. The optical signals are frequency converted, travel through separate fibers, interfere at a central coupler, and are detected by superconducting nanowires. The output port is a real classical herald. In the one-emission sector let $a,b$ be the weights of the two arriving amplitudes, $|A\rangle,|B\rangle$ be the two different ionic source states, and $\gamma$ be the overlap of any extra records that accompany the two alternatives. For a balanced receiver the two unnormalized conditional ion matrices are

$$
 \widetilde\rho_\pm(\phi)=\frac12
 \begin{pmatrix}
 a&\pm\sqrt{ab}\,\gamma e^{-i\phi}\\
 \pm\sqrt{ab}\,\gamma^* e^{i\phi}&b
 \end{pmatrix}.
$$

Each port has probability $(a+b)/2$, including when an extra source record makes $\gamma=0$. A click-rate measurement therefore cannot locate a prior source decision. The opposite signs of the conditional ionic coherence reveal the physical action of the optical receiver. An exact record of the emitting ion stored in an orthogonal external state would eliminate the off-diagonal term unless that record were coherently erased. Double emissions, loss and spurious heralds are real experimental contributions. The source-decision bounds below use the reported ion observables with those contributions still included. [Liu et al., protocol and error analysis](https://doi.org/10.1038/s41586-026-10177-4)

This is a realized transfer of phase information past disposal of the optical carrier. The herald photons are physically detected and later fluorescence measurements are on the two ions. The memory experiment further maps the entanglement to different internal levels of the ions. It is distinct from replacing an interacting qubit in the middle of the same hardware sequence, as proposed in the [cavity memory-break test](quantum-memory-break.md).

## Calibrate the inference from the published Bell score

Define the cut fraction $f$ in the ensemble accepted by the herald, before the independent, later Bell settings are chosen. On a cut trial the proposed which-source event destroys the cross-party coherence so that after the herald the two accessible sides share only a separable state. Local preparation, storage and outcome readout can act later. The bound requires that an additional quantum link does not re-entangle those sides and that the distribution of source-cut trials is independent of the later settings. A hidden source label that preserves the ability of the two branches to interfere lies outside this definition.

For arbitrary local quantum measurements a separable component has CHSH value at most 2 and a quantum component at most $2\sqrt2$. By linearity the point upper bound is $(2\sqrt2-S)/(2\sqrt2-2)$. For a common pair of qubit projective observables at each site one gets a sharper bound. Write their unit Bloch vectors as $a_0,a_1,b_0,b_1$. The real coefficient matrix of the CHSH operator is $a_0(b_0+b_1)^T+a_1(b_0-b_1)^T$. Its two nonzero singular values $s_1\ge s_2$ obey $s_1^2+s_2^2=4$, since $b_0+b_1$ and $b_0-b_1$ are perpendicular. The separable maximum for these fixed settings is $s_1$, and the quantum maximum is $s_1+s_2$, as follows by local rotations into the two singular axes. Hence

$$
 S\le s_1+(1-f)s_2\le2\sqrt{1+(1-f)^2},
 \qquad
 f\le1-\sqrt{(S/2)^2-1}.
$$

The stronger result is sharp from $S$ alone under these assumptions. Mix a Bell state with weight $1-f$ and its equal mixture of computational-basis product branches with weight $f$. Fixed settings $Z,X$ at one site and $Z\cos\theta\pm X\sin\theta$ at the other reach the bound at $\tan\theta=1-f$. This is the known two-qubit concurrence–CHSH boundary applied to a physical early-cut mixture. If the apparatus changes measurement axes depending on a hidden subensemble or uses higher-dimensional side systems, use the general local-quantum bound. [Verstraete and Wolf](https://doi.org/10.1103/PhysRevLett.89.170401)

The archived cumulative series ends at 405,145 heralded rounds, 386.135 valid hours, $S=2.575764990$ with reported deviation 0.005888213, and key-round QBER 0.0359873. The herald total includes both Bell and key rounds. The spreadsheets give cumulative figure values, so this check does not infer the Bell-only trial count or reconstruct a trial-level confidence interval.

| Score used | Upper cut fraction, general local quantum | Upper cut fraction, common qubit observables |
| --- | ---: | ---: |
| Published end point | 30.50% | 18.84% |
| Lowered by one reported deviation | 31.21% | 19.31% |
| Lowered by two reported deviations | 31.92% | 19.78% |

The last two rows are sensitivity checks using the authors' reported deviations. Collection losses can select a very different pre-herald population. A bound on all emission attempts requires a separate lower bound on the chance that even an already marked photon reaches and passes the receiver.

## A separate check on the two physical port labels

Use the fixed Bell-state overlaps $F_\pm=(1\pm\langle XX\rangle\pm\langle YY\rangle-\langle ZZ\rangle)/4$ in the two phase conventions of the herald. A separable two-ion state has overlap at most $1/2$, while any state has overlap at most one. The deposited Pauli contrasts give the following results.

| Herald sign | Direct fixed-phase overlap | Cut fraction point cap | Cap allowing each contributing contrast to vary by one reported deviation |
| --- | ---: | ---: | ---: |
| $+$ | 0.93212 | 13.58% | 25.95% |
| $-$ | 0.91768 | 16.46% | 29.01% |

This is a different preparation from the long Bell campaign. The uncertainty column is a rectangular sensitivity calculation using only three contrasts, without assumptions about their covariance. Raw linear inversion of all nine correlations gives small negative eigenvalues in both cases, so the table uses a fixed linear witness without treating the inverted matrices as physical density operators. The authors report physical tomography fidelities 0.923 and 0.910 for the same signs. The independent storage series at stronger excitation gives $F=0.645\pm0.055$ at 200 ms after local memory transfer, and $F=0.554\pm0.050$ at 450 ms. The last storage point alone has limited precision for distinguishing it from the separable threshold. [Liu et al., Fig. 3 and source data](https://doi.org/10.1038/s41586-026-10177-4)

## A late phase choice at the receiver

Set the receiver phase with an independent random drive after the photons leave the emitting nodes and before the herald detector sees the wavepacket. Keep both output ports. Use the sign and chosen phase to select the corresponding final Bell witness on the ions. In the coherent model the ionic off-diagonal term follows the receiver phase and reverses sign with the port. The total herald statistics can stay fixed. A calibrated recorder that logs the input fiber on randomly chosen trials supplies a positive control for the early permanent which-source hypothesis. Its calibrated optical efficiency should be matched to a blind insertion, and its flags should be kept so that it cannot preferentially remove the trials on which it finds a source. Compare the parity fringes by flag and port and independently monitor false heralds and optical overlap. The paper supplies measured heralding and storage without this added standard-control split.

An additional continuous-time control makes the timestamp itself capable of carrying partial source information. Insert a known differential delay ahead of the coupler and keep a gate broad enough to include both packets. Let $p_k,q_k$ be the normalized arrival probabilities for separately prepared input sources in bin $k$. For equal input weights, the greatest recoverable ionic visibility using phase corrections conditioned on the retained bins is bounded by $\sum_k\sqrt{p_kq_k}$. At each bin the path amplitudes have norms $\sqrt{p_k}$ and $\sqrt{q_k}$ and their off-diagonal product is bounded by Cauchy–Schwarz. Timing-dependent phase alignment can add the magnitudes, and reaches the bound for matched within-bin modes with no other record. A receiver that looks only at the times can guess the source correctly with probability $\tfrac12(1+\tfrac12\sum_k|p_k-q_k|)$ for equal priors. This compares physical distinguishability at fixed total throughput.

The Fig. 2(b) source file gives 6,128 counts in 39 bins spaced by 2.018 ns for one measured telecom packet. Treating a delayed copy as the second input and padding both archived vectors to avoid clipping gives the following design estimates. These are calculations on a single finite-window profile including its background, not measurements of actual packet differences at the two nodes. A real test would calibrate both inputs independently, and bound any tails outside the gate.

| Imposed delay | Maximum visibility from timing overlap in the profile calculation | Timestamp-only source guessing |
| ---: | ---: | ---: |
| 0 ns | 1.000 | 50.0% |
| 4.04 ns | 0.937 | 60.6% |
| 10.09 ns | 0.749 | 74.4% |
| 20.18 ns | 0.442 | 90.0% |

In this apparatus the joint optical absorption supplies a definite readable detector event with a predictable conditional matter state. The archival data bound one proposed earlier decision, namely that a component of the environment permanently fixed the photon source before that joint measurement. They leave open the mechanism that makes one particular detector port actual in a single run.

The [checker](ion_herald_selection_check.py) downloads no data and expects the five named original workbooks from the [public archive](https://doi.org/10.5281/zenodo.18218281). It verifies their published checksums, replays the figure series and both sign witnesses, and checks 500 random measurement-axis examples and 21 saturating mixtures.
