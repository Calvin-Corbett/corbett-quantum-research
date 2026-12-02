# Lemma D — proof

**Status:** proved in-file, 2 December 2026 (Jett, pass 2). **No citation
found** — three literature sweeps plus the December 2026 pass found no
published source for it. **No machine check** — `lean/Corbett/LemmaD.lean`
is deliberately empty; formalizing the Choi proof below needs Choi-state
machinery in Lean and is out of scope for this pass. The statement lives in
`selector-statement-v3.md` §4.

## Statement

Let Φ be a channel (completely positive, trace-preserving map) on a
bipartite system H_A ⊗ H_B. Suppose the restriction of Φ to the B factor
is **completely** the identity — that is, for every state ρ on A ⊗ B,

$$\operatorname{Tr}_A[\Phi(\rho)] = \operatorname{Tr}_A[\rho].$$

Then Φ factorizes:

$$\Phi = \Lambda \otimes \mathrm{id}_B$$

for some channel Λ on A.

## Reading of the hypothesis

"Completely the identity" means the B-marginal is preserved for **all**
inputs, including entangled ones — not just for product inputs, and not
just for basis states. Two observations about what that costs:

- **Product inputs already suffice.** The map ρ ↦ Tr_A[Φ(ρ)] − Tr_A[ρ]
  is linear in ρ, and product states linearly span the space of operators
  on A ⊗ B. So "the B-marginal is preserved for every product state" and
  "the B-marginal is preserved for every state" are the *same* hypothesis.
  What does not suffice is checking it only on basis states or only on
  classical distributions (see the CNOT caveat below).
- **The hypothesis is about the full bipartite action.** A channel that
  acts as the identity on B "when A is in a fixed state" does not satisfy
  it. The marginal must survive whatever A does, including A being
  entangled with B.

## Proof (Choi state; finite-dimensional case)

Let J_Φ be the Choi state of Φ, on (A_out A_ref)(B_out B_ref):

$$J_\Phi = (\Phi \otimes \mathrm{id})(|\Phi^+\rangle\langle\Phi^+|_{AA'} \otimes |\Phi^+\rangle\langle\Phi^+|_{BB'}).$$

**Step 1 — the B-marginal of the Choi state is pure.** Tracing out
A_out gives the Choi state of the map Tr_A ∘ Φ, viewed as a map
A ⊗ B → B. By hypothesis Tr_A ∘ Φ = Tr_A, so this is the Choi state of
the partial trace itself, which is (I_{A′}/d_A) ⊗ |Φ⁺⟩⟨Φ⁺|_{B_out B_ref}.
Tracing out A′ as well, the marginal of J_Φ on (B_out B_ref) is the pure
maximally entangled state |Φ⁺⟩⟨Φ⁺|.

**Step 2 — a pure marginal forces a product.** J_Φ is a state on
X ⊗ Y with X = (A_out A_ref) and Y = (B_out B_ref), and its marginal on Y
is pure. A bipartite state with a pure marginal factorizes, so

$$J_\Phi = \sigma_{A_{out} A_{ref}} \otimes |\Phi^+\rangle\langle\Phi^+|_{B_{out} B_{ref}}$$

for some state σ.

**Step 3 — the other factor is a channel's Choi state.** From Step 1,
Tr_{A_out}[J_Φ] = (I_{A′}/d_A) ⊗ |Φ⁺⟩⟨Φ⁺|, while from Step 2 it is
Tr_{A_out}[σ] ⊗ |Φ⁺⟩⟨Φ⁺|. Hence Tr_{A_out}[σ] = I_{A′}/d_A, which is
exactly the condition for σ to be the Choi state of a channel Λ on A.
So J_Φ = J_{Λ ⊗ id}, and therefore Φ = Λ ⊗ id_B. ∎

## Dimension-free version (Heisenberg picture)

The Choi proof uses finite-dimensional Choi states. The same conclusion
runs without any dimension assumption. In the Heisenberg picture the
hypothesis is Φ†(I ⊗ Y) = I ⊗ Y for all Y ∈ B(H_B), where Φ† is the
unital completely positive dual map. For a unital CP map, an operator A
with Φ†(A\*A) = Φ†(A)\*Φ†(A) and Φ†(AA\*) = Φ†(A)Φ†(A)\* lies in the
**multiplicative domain** — Φ† multiplies by it on both sides. Every
I ⊗ Y satisfies this (its image is itself), so for any X ∈ B(H_A),

$$\Phi^\dagger(X \otimes I)\,(I \otimes Y) = \Phi^\dagger((X \otimes I)(I \otimes Y)) = \Phi^\dagger((I \otimes Y)(X \otimes I)) = (I \otimes Y)\,\Phi^\dagger(X \otimes I).$$

So Φ†(X ⊗ I) commutes with every I ⊗ Y, hence lies in B(H_A) ⊗ I by the
bicommutant theorem: Φ†(X ⊗ I) = Λ†(X) ⊗ I for some channel Λ, i.e.
Φ = Λ ⊗ id_B. This is the version to formalize if the Lean work ever
happens — it needs the multiplicative-domain lemma, not Choi states.

## Why "completely" is the load-bearing word (CNOT caveat)

CNOT with control A and target B maps every computational-basis product
state |a⟩|b⟩ to another basis state, and preserves the B-marginal on every
classical point distribution. It still fails the hypothesis: on
|+⟩_A ⊗ |0⟩_B it produces a Bell state, whose B-marginal is I/2, not
|0⟩⟨0|. A channel can look like "identity on B" on all classical inputs
and still entangle — the hypothesis has to be checked on superpositions and
entangled inputs. That is what "completely" buys, and it is also why the
statement is worth writing down rather than assuming: the naive check (basis
states only) does not establish it.
