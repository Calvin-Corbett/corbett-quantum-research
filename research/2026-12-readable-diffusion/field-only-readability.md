# When a field state cannot reveal its selection label

## 1. A test of R1 without an emitted record

A spontaneous selection proposal may specify a random label and a conditional field state, yet provide no separate register carrying the label. Suppose an observer can measure only a bounded-region von Neumann algebra $\mathcal M$ in a Hilbert-space representation, plus independently prepared ancillas. The question is whether any such measurement can recover the past selection exactly. This is a test of R1 before asking if the measurement qualifies as nondisturbing under R2.

Let the pre-selection state $\omega$ be faithful on $\mathcal M$. In a vacuum representation of a relativistic theory satisfying the Reeh–Schlieder hypotheses, vacuum cyclicity in an open spacelike complement makes the vacuum separating for $\mathcal M$, hence its restriction faithful. See [Fewster and Rejzner, Algebraic Quantum Field Theory, section 5.2](https://arxiv.org/abs/1904.04051). Let a possible realized label $j$ update the state by a nonzero $K_j$ in $\mathcal M$ with dense range, expressed in a common Heisenberg description. Its conditional state is $\omega_j(A)=\omega(K_j^\dagger A K_j)/\omega(K_j^\dagger K_j)$.

For every nonzero positive effect $E\in\mathcal M$, $K_j^\dagger E K_j$ is nonzero. Otherwise $E^{1/2}$ would vanish on the dense range of $K_j$ and therefore vanish everywhere. Faithfulness gives $\omega_j(E)>0$. Consequently each conditional state is faithful on the entire registered field algebra. A perfect binary reader for two possible labels would need an effect $E$ with expectation one under one conditional state and zero under the other. Faithfulness of the latter forces $E=0$, contradicting the first expectation. Any experiment using only the accessible algebra and independent auxiliaries induces a POVM there and obeys the same restriction. The argument also rules out a nonzero conclusive effect reserved for just one label.

Finite strings of bounded dense-range operators from the same algebra inherit the conclusion. A product has dense range because its adjoint is a product of injective operators. If a continuous-label or history law admits such conditional states almost everywhere, any positive-probability coarse class is a mixture of faithful states and is itself faithful. Exact recovery of the full history would recover every binary coarse class, which is impossible as soon as two disjoint classes each have positive probability. This does not assume a positive lower bound on how often all possible readers err over a family of different models.

## 2. A concrete Gaussian selection and a sharp control

Fix a nonconstant bounded self-adjoint observable $Q\in\mathcal M$. At a selection, take real-valued Kraus density

$$
K_x=(2\pi s^2)^{-1/4}\exp\!\left[-(Q-xI)^2/(4s^2)\right],\qquad s>0 .
$$

By the spectral theorem, $\int K_x^\dagger K_x\,dx=I$ in the weak operator sense. Each $K_x$ is boundedly invertible for fixed $x$ because $Q$ has compact spectrum and the Gaussian is strictly positive there. Both halves of any finite real threshold have positive probability under the label law. If the label is omitted from the record, no subsequent local field POVM can recover even which side of the threshold occurred, provided the collapse and measurement algebras satisfy the stated conditions. One may attach an independent finite-rate clock without changing this proof, conditional on the selection times, if the finite sequence's operators all belong to the same accessible Heisenberg algebra and the initial restriction is faithful. This is a bounded local Gaussian collapse example. It does not identify the localization or accessible algebra of a specific relativistic GRW theory. For the distinct role of the Gaussian collapse maps in one such theory see [Tumulka, A Relativistic GRW Flash Process With Interaction](https://arxiv.org/abs/2002.00482).

Replace the Gaussian operators by a nontrivial pair of orthogonal projections $P,I-P$ in the same algebra. Immediately after the jump, the two conditional states have disjoint support on this readout. Repeating the sharp read returns the original label with certainty and leaves the already selected state unchanged. This tests the dense-range assumption. Likewise, including a separate classical register with disjoint pointer sectors allows perfect discrimination of the joint states even when their field restrictions remain faithful, as in the [switched-meter example](weyl-record-instrument.md).

## 3. Consequence for the continuum selector

Faithfulness and dense-range updates give a field-only obstruction to exact readability of an endogenous label. A proposal can avoid it by supplying an accessible record algebra with exclusive support sectors, demonstrating a nonfaithful local preparation or an update that creates distinct support sectors, or specifying access beyond the bounded field region and independently prepared auxiliaries. Which option holds is a premise about the physical reader. The proof neither requires nor supplies an emitted record, and does not prohibit approximate recovery from many observations. Whether realistic spontaneous-collapse models admit such support-changing or independent recording mechanisms remains open.
