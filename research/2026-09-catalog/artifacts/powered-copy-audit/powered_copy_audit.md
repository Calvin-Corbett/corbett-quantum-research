# Powered copying: a working amplifier still needs an outcome law

Working audit, 5 September 2026. Directed by Calvin Corbett; derivations, coding, and literature checks by the assistant. No human physics review, experimental confirmation, or novelty claim.

## Plain explanation

I tested a different way to avoid tuning two unrelated rates. Imagine many tiny red/blue switches that copy one another. If neither color is favored, 20% red at the start gives a 20% chance that eventually every switch is red. The balance follows from the copying rule. This is known classical mathematics, not a discovery or a derivation of quantum probabilities.

There is a major catch: we have not explained how a quantum state becomes that initial collection of definite red and blue switches. Loading 20% red because we want a 20% outcome would leave the desired answer in the initialization.

I made the copying operation explicit: a powered interaction writes the donor's value into the receiver, while a fresh memory component carries the receiver's old value away. This provides an ideal operation and an energy ledger, not a full hardware design.

When applied to quantum superpositions through ordinary quantum interactions, copying spreads the alternatives through the apparatus. It does not eliminate one. The difference is testable in the ideal mathematical model: undoing the entire copying process restores the original balanced state with certainty. If an extra rule has genuinely selected one branch, undoing the copying restores that starting state only with 50% probability.

That distinction is already known in measurement theory. It is not a claim that all alternatives to textbook quantum mechanics are impossible. It tells us exactly what this ordinary powered interaction fails to supply.

**Assessment:** this route gives a classical selection algorithm and a quantum record amplifier, but no derived bridge between them. More elaborate copying, fresh components, and power supplies alone do not supply that bridge in the construction tested here. The next proposed replacement law should act explicitly on the quantum system and apparatus, and face the reversal check from the outset. We should stop treating a fitted classical probability coordinate as though it were already a physical quantum mechanism.

## 1. The known classical mechanism and its limits

Take N definite bits, n of them equal to 1. At rate nu choose an ordered pair of distinct sites uniformly; the receiver copies the donor. Then

\[
r_+(n)=r_-(n)=\nu{n(N-n)\over N(N-1)}.
\]

The fraction n/N is a bounded martingale. The finite chain reaches an all-equal state almost surely, yielding

\[
P(\text{all 1}\mid n)=n/N.
\]

These are standard neutral voter-model results; [Sood, Antal and Redner (2008)](https://arxiv.org/html/0712.4288v2) discuss conservation and exit probabilities. Common rate changes alter timing, while a preference for either value changes the winner probabilities. The code checks neutral and biased cases using the exact chain of state-changing events.

This mechanism assumes definite initial bits and neutral copying. A finite N represents only a grid of fractions; an arbitrary quantum weight is not an exact deterministic bit count. No preparation interaction deriving these counts from a wavefunction is supplied. These limitations prevent calling the result a Born-rule derivation.

## 2. An explicit powered copying operation

Let d denote a donor bit, r a receiver, and e a fresh memory bit initially zero. Use

\[
|d,r,0\rangle\longmapsto|d,d,r\rangle.
\]

The receiver's old information leaves in e. This is an isometry on the ready-input subspace, with a full unitary realization

\[
U_{\rm copy}=\operatorname{CNOT}_{d\to r}\operatorname{SWAP}_{r,e}.
\]

It copies the selected computational-basis value, not an arbitrary unknown quantum state into an independent identical state. The discarded memory is part of the physical account; treating it as inaccessible does not mean its information vanished globally.

One ideal controlled pulse implementing the CNOT factor has effective interaction Hamiltonian

\[
H_{\rm int}(t)={\hbar\Omega(t)\over2}
|1\rangle\langle1|_d\otimes(I-X_r),\qquad
\int\Omega(t)dt=\pi.
\]

The exponential of the integrated interaction is exactly CNOT. This describes an ideal controlled gate in an appropriate interaction frame; no specific drive hardware or control-error model has been derived. The pulse calibration specifies the copy operation rather than an outcome frequency.

For a simple energy ledger, give every bit energy 0 in state 0 and Delta in state 1. On a definite ready input, the total bit energy changes from Delta(d+r) to Delta(2d+r), so the control supplies Delta d. This ledger includes the outgoing memory. It excludes the cost of preparing an indefinitely large fresh tape, routing it, timing gates, and maintaining control. No thermodynamic efficiency or complete autonomous machine is claimed. A finite-temperature realization would generally have errors and finite record lifetimes.

Thus powered copying is an explicit ideal operation, not a full microscopic measurement theory. The quantum action of that operation is what must be checked next.

## 3. The quantum action preserves alternatives

With a receiver and memory both initially ready, the operation sends

\[
(\alpha|0\rangle+\beta|1\rangle)|0,0\rangle
\longmapsto\alpha|0,0,0\rangle+\beta|1,1,0\rangle.
\]

For the same reason, copying one system into m ready records gives

\[
U\big[(\alpha|0\rangle+\beta|1\rangle)|0\rangle^{\otimes m}\big]
=\alpha|0\rangle^{\otimes(m+1)}+\beta|1\rangle^{\otimes(m+1)}.
\]

This is an exact consequence of the declared linear interaction, including when a work source and outgoing records are added coherently to the description. Their states can become additional branch records; no term selecting a single branch has been derived.

Randomizing a prescribed gate sequence does not establish a selection mechanism either. Conditional on the classical control history, the enlarged quantum evolution still preserves its coherence. Averaging over unobserved controls produces a reduced description, not by itself a proof that a unique branch occurred.

This is familiar territory: [Knott's discussion of decoherence and quantum Darwinism](https://arxiv.org/html/1811.09062v2) distinguishes environmental records and loss of accessible interference from destruction of the global superposition. More detailed apparatus models already exist, including [Allahverdyan, Balian and Nieuwenhuizen's magnet-and-bath model](https://arxiv.org/abs/cond-mat/0408316). Our small circuit is an audit of our proposed route, not an advance over those models or a verdict on their interpretations.

## 4. A reversal check that separates amplification from added selection

Let

\[
|\psi\rangle=\sqrt{1-p}|0\rangle+e^{i\phi}\sqrt p|1\rangle.
\]

After copying, compare two explicitly different descriptions:

1. The coherent enlarged state generated by U.
2. An added outcome law selecting the all-zero or all-one branch with probabilities 1-p and p, represented across runs by the corresponding diagonal mixture.

The second law is a comparison assumption, not something produced by the copying calculation. It assumes genuine selection in the full relevant description, rather than lost access to further coherent records.

Applying U inverse restores the initial pure state in the first case. In the second, the system returns to a mixture of zero and one. The probability of passing a projector test onto the original |psi> is

\[
F_{\rm coherent}=1,\qquad
F_{\rm selected}=(1-p)^2+p^2.
\]

Thus a balanced input gives 1 versus 1/2. At p=0.2 the comparison is 1 versus 0.68. These are ideal mathematical predictions, not experiments, and the final test probabilities use ordinary quantum readout as the stated comparison interface.

A second check uses the global correlation X tensor ... tensor X. Its expectation is 2 sqrt[p(1-p)] cos(phi) for the coherent state and zero for the selected mixture. For balanced relative phases zero and pi it is respectively +1 and -1 before selection. A state description containing only p would miss this distinction.

Reversal requires control of **all** the components carrying the coherence. Failing to reverse an uncontrolled environment in a laboratory is not evidence for genuine collapse. No existing experiment is claimed to exclude a proposed collapse timescale here, and no practical reversal of a macroscopic detector is promised.

## 5. What this changes in the research direction

The classical balance problem can be solved structurally within a known copying model. That achievement is insufficient: the map from a quantum state into a single classical configuration is precisely what remains unexplained. We must not insert it during initialization, discard it during averaging, or assume it when reading the final pointer.

For a genuinely new candidate, specify the combined state of the system, detector, and added physical ingredients. Write the proposed replacement evolution there, show how the preparation is represented, and calculate both ordinary outcome frequencies and the reversal or global-correlation prediction. Ordinary unitary evolution is an explicitly tested candidate in this audit, not an unchangeable rule for all future candidates. Extra ontology or modified evolution remains possible, but has to be supplied rather than inferred from an amplifier.

No new physical collapse mechanism was found in this step. The result is a concrete identification of where this construction would otherwise hide the answer. There is no reason from this calculation to identify the missing ingredient with dark matter.

## 6. Reproducible checks

The script checks six neutral initial-population cases and two biased cases, each with 20,000 independent histories. All outcome comparisons were within 1.68 standard errors of the analytical predictions. Removing state-preserving contacts is exact for winner probabilities; these simulations do not test physical completion times or work consumption.

It also checks the pulse exponential, all four classical inputs to the three-bit replacement operation, and coherent/replaced-mixture comparisons for two, three, and five qubits with three initial states each. The pulse-to-CNOT maximum error was 2.49e-16 or less. The reversal and global-correlation identities passed at tolerance 1e-12. An initial dictionary-syntax error was corrected before running these checks; the output records the completed calculation.

Passing these checks validates the computations of the declared models, not their physical truth.

- [check_powered_copy.py](check_powered_copy.py)
- [powered_copy_checks.json](powered_copy_checks.json)
- Previous step: [reservoir_audit.md](../reservoir-audit/reservoir_audit.md)
