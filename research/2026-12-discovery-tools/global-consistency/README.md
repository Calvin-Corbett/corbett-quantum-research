# Can consistency across time select a port in advance?

**16 December 2026. Consistency alone leaves three possibilities.** For the existing receiver, a positive final condition can make just one port possible, but only if it excludes every competing branch. Requiring one unchanged effective condition to support two separate, complementary history families is stronger. That leaves no port preference at all. Neither result determines when a fact becomes actual.

## 1. Novel work and ideas

Model audit for review. No priority claim. Calvin posed the question. ChatGPT chose the boundary assumptions and supplied the proof. The frozen tools handled rational reconstruction and checks. No training or physical observations.

### One family

Compress the [asymptotic receiver](../first-event/README.md) to the span of its three normalized orthogonal port histories. Include every other mode in their definition and absorb phases. The forward vector v has coefficients √pᵢ with p=(31,4,31)/66. This uses the receiver dynamics to construct all possible branches, without sampling one. It does not use a known result from a particular run.

Represent a future constraint by a positive operator F pulled back to this span, scaled to 0≤F≤I. For this single branching time use the time-neutral decoherence functional before normalization

    Dᵢⱼ = √(pᵢ pⱼ) ⟨j|F|i⟩.

Require medium decoherence (all off-diagonals zero), not just vanishing real parts. All pᵢ are positive, so F must be diagonal here. Write its entries a,b,c. Exclude zero total support. Conditional history weights are

    qᵢ = pᵢ Fᵢᵢ / Σⱼ pⱼ Fⱼⱼ.

No final restriction gives F=I and all three alternatives. Exactly one survives iff precisely one diagonal entry is positive. That is a property of the effective boundary. A more fundamental law could independently imply such a boundary, but consistency has not furnished that law. An actual later filter can also pick one subset of runs. Including its complement gives pᵢFᵢᵢ+pᵢ(1−Fᵢᵢ)=pᵢ. A retrospective certainty does not establish advance causation.

### Stress test with a different history question

Ask separately whether the same forward vector and same pulled-back F admit a family formed from the three Fourier superpositions Uⱼₖ=exp(2πijk/3)/√3, indices 0,1,2. These are alternative mathematical descriptions on the coherent span. No joint probability over incompatible histories is used. This requirement is optional and stronger than the ordinary one-family condition. A physical change of apparatus can change the pulled-back F. The Fourier description would require coherent control over all relevant modes to implement.

All components of U†v are nonzero. The Fourier diagonal of U†FU equals (a+b+c)/3. The magnitude of every off-diagonal D'ᵢⱼ divided by √(D'ᵢᵢD'ⱼⱼ) is the same number g. Direct multiplication, also recovered from polynomial queries, gives

    g² = (a²+b²+c²−ab−bc−ca)/(a+b+c)².

Thus both families pass exactly iff a=b=c. The boundary then has no effect. This also follows from the fact that a diagonal matrix diagonal in the Fourier basis is scalar. g measures inconsistency of a proposed family, not an observed error rate or a chance of retrocausation.

| Binary restriction | Number of masks | g | Possible original ports |
|---|---:|---:|---:|
| All allowed | 1 | 0 | 3 |
| One excluded | 3 | 1/2 | 2 |
| Two excluded | 3 | 1 | 1 |

### Does an approximate selector evade the test?

Normalize f=(a,b,c) to sum to one. Then g²=(3‖f‖²−1)/2. To give the first port at least 99% conditional weight requires 31a≥396b+3069c. The closest feasible point to uniform is r=(396,31,0)/427. Indeed r·(f−r)≥0 by the linear constraint and c≥0. Expanding ‖f‖² about r proves minimality. The last port is symmetric. For the middle port 4b≥3069(a+c), so b≥3069/3073. At fixed b minimize by splitting the remainder equally, giving r=(2,3069,2)/3073 at the optimum. The least g is about 0.893316 for either edge and 0.998048 for the middle.

### Try to break the conclusion

A setting register allows a single larger boundary with independent blocks F₀ and F₁. Choose one projector onto a port in block 0 and one onto a Fourier vector in block 1. Each setting then admits one history in its own basis. This defeats any extension of the scalar result to arbitrary joint boundaries. It explicitly supplies a choice for each setting. No reason for those choices, their frequencies or their physical timing follows. A persistent archive can also decohere records in an enlarged space, outside the fixed three-mode comparison.

**Decision.** The no-filter rival already matches the receiver probabilities. Even choosing one-hot boundaries externally in proportions p reproduces the same port histogram. This assumes a draw, and is only an identifiability control. No finite number of such counts separates the explanations. Retire this inference absent an independently justified boundary law with a different observable prediction. No experiment or claim against all retrocausal theories.

### Reproduce

Run `bash run.sh` here. [Log](results/run.txt). The modular worker reconstructed g² in 99 queries. SymPy independently used the Fourier matrix and checked the seven nonempty masks, extremizers and filter complements. The tactic scorer guided Z3 for equality and the supporting-plane inequality. Two executions matched. No laboratory shots.

## 2. Stuff people already did

- [Gell-Mann and Hartle](https://arxiv.org/abs/gr-qc/9304023) study initial and final conditions and the restrictions on decoherent histories. [Consistent set selection](https://arxiv.org/abs/1402.3733) discusses conflicting retrodictions.
- [Two-state-vector measurement](https://arxiv.org/abs/1406.6382) explicitly uses specific forward and backward states for definite results.
- [Cramer's transactional interpretation](https://faculty.washington.edu/jcramer/TI/tiqm_1986.pdf) and [Adlam's laws as constraints](https://arxiv.org/abs/2109.13836) motivate broader time-symmetric and global questions. The calculation does not test those entire frameworks.

## 3. Just ideas I have

The missing ingredient is a physical reason that fixes which complete history is allowed on a given run. A formula conditional on that history does not supply it.
