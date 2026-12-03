# Which original selections can be read in continuous time?

[PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11) supplied passive Brownian records and isolated a spatial locality gap. For Claim 1, a different question comes first: can the selector's own label be copied at the time it is assigned, with all later intervention statistics preserved? On a fixed quantum realization, the answer depends on whether later tests can recover coherence between the label sectors. Fresh output records give a sufficient structure. A bath with persistent memory can also satisfy this condition.

## The test at a cut

Fix a time $\tau$, a physical realization, and the public history available to the reader by $\tau$. Include every degree of freedom persisting across the cut, and include any reference used in later tests. Let $\mathcal S_\tau$ be the attainable normalized cut states for that public history, using the allowed preparations and interventions. Let $\mathcal F_\tau$ contain the effects of every permitted later test, pulled back to the cut through the original continuation. A test can specify a finite sequence of instruments, including feedback on their own outcomes, and a final event in the joint transcript. The probability of that event at cut state $\rho$ is $\operatorname{tr}(F\rho)$ for $F\in\mathcal F_\tau$.

Suppose the proposed selection is encoded at the cut by a specified finite projective readout $\{P_j\}$, with the identity on any untouched reference. This is an assumption about the original label and where it can be accessed. Agreement with the label's single-time probabilities alone would leave R1 unverified. A Lüders copy implements $\rho\mapsto P_j\rho P_j$ on branch $j$. Ignoring its outcome implements $\Delta(\rho)=\sum_j P_j\rho P_j$. Thus this copy satisfies R2 for the prescribed continuation exactly when
$$
\operatorname{tr}\big[(F-\Delta(F))\rho\big]=0
\quad\text{for every }\rho\in\mathcal S_\tau,\ F\in\mathcal F_\tau .
$$
The comparison uses the same public test strategy, with the extra copy outcome ignored. The formula follows by moving $\Delta$ from the state to the effect in the trace. It tests the off-diagonal blocks that the original preparations can populate **and** the later tests can see. If the reachable states span all Hermitian operators, it reduces to $[P_j,F]=0$ for every $j,F$. Commutation suffices for any reachable set. Block-diagonal reachable states also suffice, even when the later apparatus can test inter-sector coherences on other inputs.

To use this criterion at several cuts, include states reached with earlier copies inserted when checking the next copy. Replacing the original experiment by the copied one in chronological order then preserves every finite public transcript, one insertion at a time. An emitted classical history contained in a commuting, adapted output algebra that all future operations preserve gives this uniform condition. A specified continuum record still needs compatible histories on one filtration and the appropriate path regularity. The test at the cut only uses finite continuation tests at each physical time. See also the [reporting-grid and intervention-time criteria](continuum-memory-rank.md#16-a-common-limit-with-coherent-quantum-memory).

## Binary labels and a bound for every reader

For two projectors write $Z_P=P_0-P_1$. Suppose $\mathcal S_\tau$ is closed under $\rho\mapsto Z_P\rho Z_P$ with the same public history. Define
$$
L=\sup_{\rho\in\mathcal S_\tau,\ F\in\mathcal F_\tau}
   \big|\operatorname{tr}F(\rho-Z_P\rho Z_P)\big| .
$$
This is the largest change in the probability of a later event obtainable by flipping the relative phase of the proposed label sectors. Among all exact sharp readers for this projective readout, the least worst-case change in the probability of a public continuation event is **$L/2$**.

For the lower bound, an instrument that measures the sharp label has completely positive branches $\mathcal M_j$ with effect $\mathcal M_j^*(I)=P_j$. Every Kraus operator in branch $j$ vanishes on the complementary sector: the sum of its squared output norms there is zero. Thus $\mathcal M_j(\rho)=\mathcal M_j(P_j\rho P_j)$ and the two phase-related inputs give the same entire reader output, including its label and any quantum registers. Applying the same continuation to both can produce only one probability for a given event. The original continuations can differ by $L$, so their worst error is at least $L/2$ by the triangle inequality. This argument also allows reader-dependent repair, as long as it has no independent access to which input was chosen. For the upper bound use the Lüders copy, since $\Delta(\rho)=(\rho+Z_P\rho Z_P)/2$. Phase closure supplies the pair for the lower bound, while the upper bound on the Lüders disturbance holds without it.

An imperfect reader gives a related test. Take two orthogonal, attainable sector vectors $u\in P_0$, $v\in P_1$ and their two superpositions $(u\pm v)/\sqrt2$, all presented with the same public history. Write $p_m,q_m$ for the reader's outcome probabilities on $u,v$ and $d=\tfrac12\sum_m|p_m-q_m|$. Write $L_{\pm}$ for the difference in probability of a fixed later event between the original superpositions, in absolute value. If the reader causes worst error $\delta$ in that test on the two superpositions, then
$$
2\delta+\sqrt{1-d^2}\ \ge\ L_{\pm}.
$$
In fact the trace distance of the two reader outputs is at most $\sum_m\sqrt{p_m q_m}$. To see this, retain the classical label and expand the image of $|u\rangle\langle v|$ in branch Kraus operators $K_{mk}$. The trace norm of each rank-one term is $\|K_{mk}u\|\|K_{mk}v\|$. Cauchy–Schwarz within a branch gives $\sqrt{p_mq_m}$, and the input difference is $|u\rangle\langle v|+|v\rangle\langle u|$. Another Cauchy–Schwarz estimate on $|\sqrt p-\sqrt q|(\sqrt p+\sqrt q)$ gives $\sum_m\sqrt{p_m q_m}\le\sqrt{1-d^2}$. Any subsequent intervention sequence and decision event contracts the trace distance. The triangle inequality with the two original probabilities gives the stated bound. The probabilities $p_m,q_m$ quantify calibration on the two sectors. They do not assert that an unobserved microscopic label has already been identified.

## A smooth echo and a commuting control

Take a system qubit $S$ and memory qubit $E$ initialized in $|0\rangle_E$. A controlled flip writes the computational basis of $S$ into $E$, the experiment dwells for a nonzero interval, and an inverse pulse undoes the flip. Both pulses can be generated by smooth compactly supported rates multiplying $|1\rangle\langle1|_S\otimes(I-X_E)$, with integrated rates $\pi/2$ and $-\pi/2$, in units with $\hbar=1$. During the dwell, the proposed sharp label is $Z_E$. The original continuations of $(|00\rangle\pm|11\rangle)/\sqrt2$ yield opposite certain $X_S$ outcomes after the undo pulse. Here $L=L_{\pm}=1$ at every cut in the dwell.

An exact sharp reader therefore changes some original probability by at least $1/2$. A reader that reports the sector with worst error at most $\varepsilon\le1/2$ on $|00\rangle,|11\rangle$ must have $d\ge 1-2\varepsilon$, so the least worst-case disturbance is
$$
\delta_{\min}(\varepsilon)=\tfrac12-\sqrt{\varepsilon(1-\varepsilon)}.
$$
For equality, use Kraus operators $\sqrt{(1-\varepsilon)P_0+\varepsilon P_1}$ and $\sqrt{\varepsilon P_0+(1-\varepsilon)P_1}$. The ignored-outcome channel is $c\,\mathrm{id}+(1-c)\Delta$, where $c=2\sqrt{\varepsilon(1-\varepsilon)}$. Its displacement in trace distance from the unmodified cut state is at most $(1-c)/2$ on every input, including with a reference, since conjugation by $Z_P$ moves any state by at most one in trace distance. This bounds every future test, and the echo attains it. The same bound holds on every mesh with a read inside the dwell because its probabilities depend only on the pulse integrals. A terminal commuting read after the undo would address a different label.

For a control with memory and exact readability, put an equiprobable classical bit in the $Z_E$ register and evolve under $H=g\, Z_S\otimes Z_E$ with $g\ne0$. The **same register** couples to $S$ throughout. Every future operation on $S$ and every copy of $Z_E$ preserves the pointer sectors. Thus each copy reads the original bit exactly while preserving all joint public statistics with its outcome ignored, including after intervening system operations. The reduced evolution multiplies the system coherence by $\cos(2gt)$. The trace distance between initial $X_S$ eigenstates falls to zero and later returns to one, so these reduced dynamics are not CP-divisible. Bath memory itself does not force a failure of R2.

## Consequence for the selector

The additional physical premise for this class is **an adapted, nondemolition encoding of the original selection at its declared granularity**. For the binary sharp case when both phase-related preparations are available the operational condition is exactly $L=0$. A valid public instrument or a well-defined guidance flow does not establish this premise for internal configurations. [PR #15](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/15) tests bath disturbance and record freezing. [PR #16](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/16) addresses the existence of a regular guidance representation. The criterion here applies once the proposed label, its physical encoding and its release time have been specified. Unrestricted interacting-field selectors still need an existence argument for such an encoding and its path law.

The algebraic input is standard measurement nondisturbance and the coherence bound uses the usual visibility and which-way information estimate. The application here is to allowed past preparations and later continuations of the original selector, with the minimum disturbance attained in a smooth finite-dimensional model. No priority claim is made. [Heinosaari and Wolf](https://arxiv.org/abs/1005.5659), [Englert](https://doi.org/10.1103/PhysRevLett.77.2154), [Bouten, van Handel and James](https://arxiv.org/abs/math/0601741), [Wiseman and Gambetta](https://doi.org/10.1103/PhysRevLett.101.140401).
