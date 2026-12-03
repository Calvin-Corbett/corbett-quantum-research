# A local quantum record that can be read during the experiment

## 1. Scope and prior work

The [time-grid analysis](time-grid-consistency.md) separates a terminal path instrument from an online reader. This note supplies a positive control for the latter using standard diffusive nondemolition monitoring. The actual record is the classical measurement current faithfully stored as it is produced. The monitored qubit eigenvalue is a different candidate selection variable and need not be exactly readable. The continuous measurement and nondemolition framework is established in [Bouten, van Handel and James](https://arxiv.org/abs/math/0601741). Pointer-state inference and its large-time behavior are treated by [Bauer, Benoist and Bernard](https://arxiv.org/abs/1206.6045) and [Benoist and Pellegrini](https://arxiv.org/abs/1306.1430). The contribution here is to apply the model to the selector's reader criteria and to exhibit a two-site control that separates record locality from Bell locality.

## 2. Continuous local instrument and grid consistency

On one qubit let $Q$ be a chosen Pauli observable, with projections $P_+$ and $P_-$. For an interval of length $h$, use real Wiener path increments as the reference probability measure. For a path with endpoint increment $y$, the standard diagonal diffusive instrument has Kraus density

$$
K_h(y)= e^{-a^2 h/4}\big(e^{ay/2}P_+ + e^{-ay/2}P_-\big),
$$

where $a>0$ sets measurement strength. The instrument on a path event integrates $K_h(y)\rho K_h(y)^\dagger$ against the reference measure. The Gaussian moment generating function gives $\mathbb E[K_h^\dagger K_h]=I$. For a fixed $Q$, both factors commute and $K_k(z)K_h(y)=K_{h+k}(y+z)$. Independent reference increments then give exact equality of the terminal CP maps on old path events under subdivisions with no new intervention. Marginalizing record samples is separate from changing the monitoring schedule.

At a scheduled boundary, allow any local CP instrument on the qubit, and allow the next observable and control to depend measurably on the earlier local record. Construct the instrument chronologically by composition across the finitely many boundaries. Grids containing the boundaries are compatible because one may insert an identity and subdivide a constant-observable interval without changing its CP instrument. Past recorded probabilities are independent of later deterministic controls by trace preservation when later outcomes are summed. The path is continuous on each interval and joins continuously at the boundaries. The same construction at two sites uses local monitors and independently sampled reference Wiener noises. The qubits may share an initial entangled state prepared before settings or policies are chosen. No communication occurs in this construction.

## 3. Which read is nondisturbing

For an already emitted classical history $w$, a reader copies any measurable function of its prefix into a new classical register. Conditional on $w$ the reader acts as the identity on the qubit, while the old history remains $w$. Consequently, summing the copy outcome preserves the joint instrument for every old history event, every future record event and every future tester under an unchanged policy. The reader is adapted and meets R1 and R2 at the granularity of the stored current. For operations that already use the original history, copying adds no new information to the policy. Changing the control to act on a copy is a different intervention.

There are two distinct negative controls. First, inserting the **monitor itself** in an otherwise idle interval multiplies the off-diagonal block in the $Q$ basis by $e^{-a^2h/2}$. A qubit initially in an eigenstate of a Pauli operator orthogonal to $Q$ has expectation one for that Pauli before insertion and $e^{-a^2h/2}$ after averaging over the inserted monitor. This tests why R2 must be applied to reading the emitted record. Second, even for a fixed $Q$, the full finite-time current cannot exactly identify the initial eigenvalue. Conditional on the two eigenstate inputs, the path measures have strictly positive densities $e^{\pm ay-a^2h/2}$ against the same Wiener measure. The laws are equivalent, so no event perfectly distinguishes them. R1 for a latent sharp label therefore needs a further accessibility assumption.

## 4. A Bell control with local generation

Use two such monitors on the two halves of a Bell pair, with settings fixed during $[0,T]$ and Pauli axes chosen for the standard CHSH test. The local readout is the sign of the terminal current. For input eigenvalue $\pm1$, the endpoint is Gaussian with mean $\pm aT$ and variance $T$. The sign therefore implements the binary qubit observable $\eta Q$, where $\eta=2\Phi(a\sqrt T)-1$ and $\Phi$ is the standard normal CDF. This follows from the two eigenstate probabilities and diagonality of the sign POVM. Both sites together give CHSH $2\sqrt2\,\eta^2$. The control gives zero at $a=0$, exceeds the classical limit when $\eta>2^{-1/4}$, and approaches $2\sqrt2$ as measurement strength or time increases.

The raw continuous records in this example have zero cross quadratic variation. At fixed settings their law is a mixture over the Born-distributed pair of local eigenvalues for that setting pair, followed by independent Wiener currents with the corresponding drifts. Conditional on each pair of eigenvalues, independent Brownian parts have zero cross variation and finite-variation drifts contribute zero. The conditional eigenvalue law can depend jointly on the two settings even though the instrument is generated locally from a shared state. Thus local generation can support Bell-violating record statistics without a cross variation, unlike the state-independent joint noise used in the Brownian obstruction. A covariance test on infinitesimal noise alone cannot certify locality of the whole record.

## 5. What this construction leaves open

This provides local online readers for an explicitly classical output of a continuous qubit instrument, with arbitrary local quantum operations at finitely many declared control times and exact compatible refinements. It leaves open whether a proposed endogenous selector has such an accessible output and whether its declared A2 class includes the corresponding reader. Allowing unrestricted interventions on a coherent apparatus before it releases a classical record can change the reader condition. Infinite sequences of controls with accumulation times require a separate existence and convergence argument.
