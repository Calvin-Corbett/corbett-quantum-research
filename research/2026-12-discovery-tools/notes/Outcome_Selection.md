# Which outcome happens, and what could select it?

**Conclusion.** A real detector can make the alternatives disappear one at a time, leaving a unique conditional state in finite time. This note gives a specific causal mechanism, its timing law and a sharp short-time bound. Even the complete record of this experiment cannot establish whether the winning label was already fixed or emerged during those events. The actual occurrence of a random event is a premise in the second account. No universal explanation of actuality or claim of novelty follows.

## 1. Physical assumptions

Let a stable pointer have n ≥ 2 labels with distinct real signal amplitudes aᵢ. A pointer eigenstate sends a continuous coherent optical signal into one field, amplitude aᵢ√t over a duration t in the normalized constant temporal mode. Amplitudes have units of inverse square root time. There is no Hamiltonian mixing of labels. The observer can use the outgoing field, independent auxiliaries and feedback, but cannot directly measure the pointer. Assume unit efficiency, exact displacements, instantaneous feedback and zero background counts. A real apparatus only approximates these conditions.

The unconditional off-diagonal matrix element ρᵢₖ acquires the factor exp[−(aᵢ−aₖ)²t/2]. This fixes loss of interference. It does not prescribe an observed click. For example, averaging the random diagonal phase exp(−i aᵢ Wₜ) over a unit Brownian motion W gives the same factor with constant label weights on every path.

## 2. A causal process of exclusion

Let S be the remaining labels, initially all labels. Divide the output into ports j in S, with positive power fractions μⱼ summing to one. Interfere port j with a reference that cancels the field it would receive from label j. Then count photons. On input label i the port rate is

    rⱼᵢ = μⱼ (aᵢ−aⱼ)²,     Rᵢ = Σⱼ rⱼᵢ.

A count on j rules out j exactly. Delete the corresponding port, reset the fractions and continue. A null result over finite time does not itself eliminate an alternative. Every time two or more labels remain, each possible true input has a strictly positive total rate. With probability one, n−1 counts finish the procedure in finite time.

For a superposition with current populations pᵢ, the next-event law, without first sampling a terminal label, is

    P(no count by u) = Σᵢ pᵢ exp(−Rᵢ u)
    P(first count on j in du) = Σᵢ pᵢ exp(−Rᵢ u) rⱼᵢ du
    pᵢ after (j,u) ∝ pᵢ exp(−Rᵢ u) rⱼᵢ.

Normalize after updating. These equations use ordinary quantum probability. The diagonal jump operators are √μⱼ (A−aⱼ I), A=diag(aᵢ). The no-count operator is diag(exp(−Rᵢ u/2)). Their averaged infinitesimal dephasing generator is independent of the fractions and displacements, since the sum of squared differences of jump amplitudes on i and k equals (aᵢ−aₖ)². The receiver can change when records become definite while preserving the averaged pointer evolution.

## 3. How to split the field

I chose the criterion of maximizing the worst input's probability of a correct, unambiguous declaration at very short times. It does not minimize mean waiting time. Compute these weights once on the original alphabet, retaining them as labels are deleted.

    wᵢ = 1 / ∏_{k≠i}(aᵢ−aₖ)²
    W(S) = Σ_{i in S} wᵢ
    μⱼ(S) = [W(S)−wⱼ] / [(|S|−1) W(S)].

The frozen arithmetic worker obtained the last formula from weighted permutations. The modular solver independently recovered the initial three-port fraction. For signals a,b,c the port nulling a receives

    [(a−b)²+(a−c)²] / [2((a−b)²+(a−c)²+(b−c)²)].

The derivation uses weighted orders for designing the splitter. No permutation or winning label is drawn by the apparatus at setup.

## 4. Why no field-only detector can beat the leading coefficient

Write m=n−1 and W for the initial weight sum. Given eigenstate i, let qᵢ(t) be the probability of a correct declaration by t, allowing inconclusive records but zero errors. For any ordering of the m eliminated labels other than i, the product of its splitter fractions telescopes to wᵢ/(m! W). The product of the squared amplitude differences along that order is 1/wᵢ. The ordered integration region for m count times has volume tᵐ/m!, and the exponential survival factors equal 1+O(t) uniformly. Summing the m! orders gives, for every i,

    qᵢ(t) = tᵐ/(m! W) + O(tᵐ⁺¹).

For the upper bound, write Gᵢₖ=exp[−(aᵢ−aₖ)²t/2] for the Gram matrix of the possible field states. Every error-free measurement leaves G−diag(qᵢ) positive semidefinite. Indeed the successful records have mutually orthogonal supports for the different inputs and the remaining inconclusive components have a positive Gram matrix. This also applies to adaptive measurements up to a fixed time by retaining the record and auxiliary degrees of freedom. Hence min qᵢ ≤ λ_min(G).

Let bᵢ=1/∏_{k≠i}(aᵢ−aₖ) and vᵢ=bᵢ exp(aᵢ²t/2). Comparing highest coefficients in Lagrange interpolation of xʳ gives Σᵢ bᵢ aᵢʳ=0 for 0≤r<m and 1 for r=m. Consequently

    vᵀGv = Σ_{r≥0} tʳ (Σᵢ bᵢ aᵢʳ)²/r! = tᵐ/m! + O(tᵐ⁺¹)
    vᵀv = W + O(t).

The Rayleigh quotient proves the matching upper bound. Thus the receiver reaches the optimal leading coefficient for the least favorable input. No claim of exact optimality at later times is implied. In fact each individual qᵢ is O(tᵐ), since Σ qᵢ vᵢ² ≤ vᵀGv and each vᵢ has nonzero limit. This is a probability scaling law, not a minimum nonzero time delay.

## 5. Three signals and the first actual click

For amplitudes −1, 0, 1, the fractions are 5/12, 1/6, 5/12. Each label's declaration probability begins at t²/3. With equal initial weights and a count on the −1 port immediately after starting, the limiting posterior is (0,1/5,4/5). A later first count requires the waiting-time factors too. If the next count is on the +1 port, the survivor is 0. If it is on the 0 port, the survivor is +1.

Integration gives the exact conditional probabilities of having finished by time t.

    q₀(t) = 1 − 25 exp(−4t/5) + 24 exp(−5t/6)
    q₊(t) = q₋(t) = 1 + exp(−2t) − [50 exp(−t/5)+48 exp(−11t/6)]/49.

The mean times are 49/20 for the middle input and 113/22 for each outer input. A background count can exclude the correct alternative, so the exact guarantee relies on genuinely dark ports.

## 6. Why even the entire timing record cannot identify the first cause

For a record h multiply the appropriate factors exp(−Rᵢ u) rⱼᵢ over its counts and include the final no-count interval. Call that product Lᵢ(h). The diagonal measurement operators give

    P(h) = Σᵢ pᵢ(0) Lᵢ(h).

This has two consistent sampling descriptions. One draws a label i once at the start with weight pᵢ(0), then generates the record with likelihood Lᵢ. The other uses the next-event law of section 2 repeatedly with no preassigned label. The normalizing factors telescope to the same P(h). Every completed history has just one surviving term, and completion occurs almost surely. Therefore the final frequencies are pᵢ(0). The quantum probability rule has been used in constructing the event law, so this is not an independent derivation of that rule.

The equivalence holds for this nondemolition record, including adaptive fractions. It does not make a classical mixture equivalent to a superposition under arbitrary coherent interventions. For example, reversing an ideal pointer-field coupling before any irreversible readout restores the prepared superposition under unitary dynamics. If an actual projective collapse has already destroyed the coherence in the pointer basis, reversal instead gives return probability Σᵢ pᵢ². For three equal weights those predictions are 1 and 1/3. Uncontrolled environmental records could also suppress the return. This comparison distinguishes specific dynamics under ideal control, not all possible hidden-label theories.

A theory can postulate that the count law in section 2 describes fundamental physical jumps. That is a consistent event rule for this model. The calculation supplies no reason that nature must choose this rule, or where a fundamental cut between field evolution and an actual count would occur.

## Sources and scope

This analysis builds on the project's causal-outcome-deadlines and exact-selection-record notes. Related literature includes [Eldar on error-free discrimination](https://arxiv.org/abs/quant-ph/0206093), [van Enk on coherent signals](https://arxiv.org/abs/quant-ph/0207138), [Nair, Guha and Tan on sequential nulling](https://arxiv.org/abs/1212.2048), and [Szigeti and colleagues on no-knowledge monitoring](https://arxiv.org/abs/1401.4493). The derivation above concerns distinct real amplitudes and an ideal field-only readout. It has not been peer reviewed.
