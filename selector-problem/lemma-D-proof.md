# Lemma D — proof

**Status:** proved in-file, 2 December 2026 (Jett, pass 2). **No direct
citation for the general-channel statement** — five literature sweeps
found no published source stating it. **But the dimension-free proof is
now anchored in a published theorem** (see below): Choi's 1974
multiplicative-domain theorem, M.-D. Choi, *Illinois J. Math.* 18,
565–574 (1974), DOI 10.1215/ijm/1256051007 — Lemma D is a short corollary
of it plus the bicommutant step. **The unitary case has a source** (see
§Adjacent literature below): it follows from Beckman–Gottesman–Nielsen–
Preskill 2001, Theorem 7. **No machine check** — `lean/Corbett/LemmaD.lean`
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
**multiplicative domain** — Φ† multiplies by it on both sides. (This
characterization is Choi's multiplicative-domain theorem: M.-D. Choi,
"A Schwarz inequality for positive linear maps on C\*-algebras",
*Illinois J. Math.* 18, 565–574 (1974), DOI 10.1215/ijm/1256051007 —
for a unital CP map the multiplicative domain is exactly
{a : Φ(a)\*Φ(a) = Φ(a\*a), Φ(a)Φ(a)\* = Φ(aa\*)}. Added 2 December 2026,
citation sweep #5.) Every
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

## Adjacent literature — what the literature does and doesn't give

Added 2 December 2026 (Jett, pass 3).

**The unitary case is published.** Beckman, Gottesman, Nielsen &
Preskill, "Causal and localizable quantum operations", Phys. Rev. A 64,
052309 (2001), DOI 10.1103/PhysRevA.64.052309, arXiv:quant-ph/0102043,
§VII, Theorem 7: "A bipartite unitary transformation U_AB is semicausal
if and only if it is a tensor product, U_AB = U_A ⊗ U_B." The proof shows
a non-product unitary allows signaling in *both* directions, so the
theorem applies with A and B swapped as well. Corollary (unitary case of
Lemma D): if a unitary U satisfies Tr_A[UρU†] = Tr_A[ρ] for all ρ, then
B's marginal cannot depend on A's input at all, so by Theorem 7 (A↔B
swapped) U = U_A ⊗ U_B; the hypothesis U†(I⊗Y)U = I⊗Y then forces
U_B† Y U_B = Y for all Y, so U_B is a phase and U = U_A ⊗ I up to phase.
The general-channel case is the new part: no published source found.

**Semicausality is not the same statement.** Eggeling, Schlingemann &
Werner, "Semicausal operations are semilocalizable", Europhys. Lett. 57,
782–788 (2002), DOI 10.1209/epl/i2002-00579-4, arXiv:quant-ph/0104027,
prove semicausal operations decompose as a local operation on A plus
one-way quantum communication A→B. That decomposition *allows* B's
marginal to change (the communication step acts on B), so it does not
imply Lemma D, whose hypothesis freezes B's marginal exactly. Adjacent,
not the same result.

**Citation sweep #5 (2 December 2026, Jett, pass 5) — the proof's key step
is published, the statement itself is not.** No paper stating Lemma D
was found in a fifth targeted search (multiplicative-domain /
fixed-point-algebra literature, Koashi–Imoto). But the dimension-free
proof above is a short corollary of a published theorem: Choi's
multiplicative-domain theorem, M.-D. Choi, "A Schwarz inequality for
positive linear maps on C\*-algebras", *Illinois J. Math.* 18, 565–574
(1974), DOI 10.1215/ijm/1256051007, characterizes the multiplicative
domain of a unital CP map as {a : Φ(a)\*Φ(a) = Φ(a\*a),
Φ(a)Φ(a)\* = Φ(aa\*)}; every I⊗Y satisfies this under the lemma's
hypothesis, and the bicommutant step does the rest. Koashi–Imoto is
about states, not channels fixing a factor, and does not imply it.
Choi–Johnston–Kribs, "The multiplicative domain in quantum error
correction", *J. Phys. A* 42, 245303 (2009),
DOI 10.1088/1751-8113/42/24/245303, is the multiplicative-domain-in-QEC
reference, adjacent. Status: the *statement* still has no direct
citation; the *proof* is now grounded in a published theorem.

**Citation sweep #6 (3 December 2026, Jett, pass 15) — the novelty audit's
KSW / Koashi–Imoto parenthetical checked, and it does not hold as stated.**
Kretschmann–Schlingemann–Werner, "The information-disturbance tradeoff
and the continuity of Stinespring's representation", *IEEE Trans. Inf.
Theory* 54, 1708–1717 (2008), DOI 10.1109/tit.2008.917696,
arXiv:quant-ph/0605009, exists as cited: its theorem is a continuity bound
(channels close in cb-norm ⟹ dilating unitaries close), from which an
information–disturbance tradeoff for channels is derived as a continuity
estimate. Abstract and introduction checked; no exact factorization of the
Lemma D form is stated — a continuity bound is not a zero-disturbance
factorization. Koashi–Imoto, "Operations that do not disturb partially
known quantum states", *Phys. Rev. A* 66, 022318 (2002),
DOI 10.1103/PhysRevA.66.022318, arXiv:quant-ph/0101144, exists as cited;
it classifies operations preserving a known family of states (abstract
checked), which is about states, not channels fixing a tensor factor —
pass 5's verdict stands. So the audit's row-8 parenthetical (Lemma D as
"the exact, zero-disturbance case" of these two papers) is a loose analogy,
not a stated result; the "FOLKLORE; corollary" verdict still rests only on
the Choi-1974 anchor above. The general-channel statement still has no
direct citation after six sweeps.

