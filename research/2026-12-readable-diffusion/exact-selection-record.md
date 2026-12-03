# Exact selection records and indistinguishable system dynamics

## 1. Same system process, different records

A local quantum jump can carry an exactly readable mark when it occurs. The existence of that reader cannot be inferred from the time evolution of the qubit alone, even with arbitrary system-only interventions. This is an application of the familiar nonuniqueness of quantum trajectory unravelings to the selector's R1 and R2. The comparison is stronger than observing that two models share a master equation for a single preparation.

Write $Z=P_+-P_-$ and $\mathcal D(\rho)=P_+\rho P_++P_-\rho P_-$. Consider two autonomous continuous-time instruments with fresh Markov noise:

- **Marked projective measurements.** At the times of a Poisson clock of rate $\lambda>0$, the instrument acts by $\rho\mapsto P_j\rho P_j$ on outcome $j=\pm$. It emits the event time and mark as a classical record. Between events the qubit is idle. The discarded-record generator is $\lambda(\mathcal D-\mathrm{id})$.
- **Phase flips.** An independent Poisson clock of rate $\lambda/2$ generates the unitary update $\rho\mapsto Z\rho Z$. It can emit its event times. Its discarded-record generator is $(\lambda/2)(Z(\cdot)Z-\mathrm{id})$. Since $\mathcal D=(\mathrm{id}+Z(\cdot)Z)/2$, the generators coincide.

For both constructions the next inter-event increment is independent of the past of the underlying clock. Summing all results between externally scheduled intervention times gives the same CPTP propagator $\exp[h\lambda(\mathcal D-\mathrm{id})]$ on every gap of length $h$. Thus any finite transcript of system-only instruments, including arbitrary ancillary quantum memories and future choices based on earlier system-only outcomes on a deterministic grid, has exactly the same probability in both constructions. Apply the equal propagators tensored with the memory identity and compose with the same intervention maps branch by branch. This comparison excludes monitors and controls acting on the emitted record, because those are precisely the extra access being tested.

For the initial state $|+\rangle=(|0\rangle+|1\rangle)/\sqrt2$, the marked instrument gives a $Z$ eigenstate at its first event. The phase-flip instrument gives $|-\rangle$ at its first event, with no $Z$ selection mark. One common averaged evolution therefore supports different event types and conditional states.

## 2. Exact readability at an event

At a marked projective event the apparatus can write the mark into an orthogonal classical register. The event label can be read as soon as it is written. A sharp read of the already classical register gives the mark with certainty and acts trivially on the conditioned qubit. Ignoring a copy of the readout preserves every future joint record and qubit statistic under the same controls, since the original register and qubit are unchanged. This supplies R1 and R2 for the declared selection events in an instrument class that includes the emitted register. The initial pointer bit is absent before the first event, which differs from the question of inferring a previously chosen, hidden bit.

For comparison, if the same marked instrument is exposed only through an unmarked clock output, then timing alone gives no information about the selected label for the initial $|+\rangle$ run with no intervening control. Conditional on the first arrival time, the two marks are still equiprobable. Guessing from that output has error $1/2$ even after an arrival. This control is limited to access to the clock record. A $Z$ probe on the freshly projected qubit could recover the mark in that example. The distinction is which degrees of freedom and interventions the theory actually admits as readers.

A second control illustrates the role of finite delay. If the input is instead an equiprobable mixture of the two $Z$ eigenstates and the task is to identify the input label from the full marked record by a fixed deadline $T$, the minimum error is $e^{-\lambda T}/2$. Any mark identifies the label, while a no-click record has the same likelihood under either label. Exact readout at an actual event and exact inference by a predetermined finite deadline are separate requirements.

## 3. Frontier implication and literature

A selector formulation that aims for event-level exact readability must specify the actual instrument for record production, the observable record algebra, and which of its measurements are admitted as operations. Both jump processes above are causal and have the same system-only intervention statistics, but only the first has the stipulated projective selection and its emitted mark. Adding a readable mark explicitly is a consistent continuous-time construction. Deriving its existence from an autonomous selector that only specifies the reduced evolution remains open.

- Projective measurements at Poisson times are established tools in continuous monitoring. [Continuously monitored quantum systems beyond Lindblad dynamics](https://doi.org/10.1088/1367-2630%2Fad1f0a).
- Gauge freedom in quantum-jump unravelings and the distinction between conditional states and measurement records are treated directly in [Gauge freedoms in unravelled quantum dynamics](https://doi.org/10.22331/q-2025-07-09-1787). The comparison here uses the elementary dephasing identity to articulate a selector-specific operational scope test.
