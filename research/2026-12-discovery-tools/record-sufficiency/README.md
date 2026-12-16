# Does a permanent, perfectly readable record force a unique event?

**No inference of a unique event follows from these two properties alone.** This is a sufficiency test for the [three-port receiver](../first-event/README.md), 16 December 2026. It does not settle the ontology of a mixed state or test every proposed thermodynamic collapse law. No laboratory data.

## 1. Novel work and ideas

Application of established results to Calvin's question. No priority claim. ChatGPT designed the comparison and supplied the proof. The frozen tools recovered the return gap and checked scalar steps.

### Separate two kinds of information

Use the asymptotic receiver. Its normalized, orthogonal branch vectors |j⟩ include all non-archive modes, with phases absorbed in their definition. Their weights are p=(31,4,31)/66. Start with |v⟩=Σ√pⱼ|j⟩. No branch is drawn. Add n blank memories and implement the linear isometry

    V|j⟩ = |j⟩ |j⟩₁ … |j⟩ₙ.

Only orthogonal labels are copied. Restrict subsequent storage to dynamics that preserve the label sectors. Any two memories disagree with probability zero in the record basis. Yet every sector still has its original weight. This works for every finite n. It assumes ideal stability, without deriving how a lab builds a permanent memory.

Now impose **exact irreversibility on the modeled state**. After copying apply D(ρ)=ΣΠⱼρΠⱼ with Πⱼ the label projectors. D²=D. Distinct relative phases give identical output, so no recovery channel can reconstruct every input. Every label is still preserved perfectly. The output is Σpⱼ V|j⟩⟨j|V†, with three nonzero eigenvalues. This rule can be taken as the entire allowed evolution on this state or realized by discarding an environment. Its output has no variable saying which j occurred. Interpreting the mixture as ignorance of one actual label adds a premise.

If preservation means the entire quantum state is recoverable, demanding irreversibility on that same domain contradicts recoverability by definition. Label preservation and phase loss are compatible.

### Attack the inference with a rival

Apply independent fair signs to the three branches, then forget the signs. Every signed vector still has three populated sectors. Averaging gives exactly D since different signs have zero mean product. The equality holds even on an entangled input with an untouched reference. Randomness here is an explicit control assumption. The signs never select a port. A model that samples j and discards the sample outside the retained record also gives the same density operator. Hence subsequent tests of these registers cannot decide which construction occurred. This extends the [earlier echo control](../../2026-12-echo-audit/README.md) to a perfectly agreeing archive.

### What a reversal actually tests

Undo accessible copies coherently and project the retained branch space onto v. Let c be the common real overlap of the three residual environment tags for distinct labels, from 0 to 1. The reduced off-diagonal entries are c√(pᵢpⱼ). Coherent return minus fully dephased return is

    Δ = c (1 − Σ pⱼ²) = 403c/726.

| Inaccessible evidence | Coherent return | Dephased return |
|---|---:|---:|
| At least one perfect copy | 323/726 | 323/726 |
| Residual overlap 1/2 | 1049/1452 | 323/726 |
| All copies and other modes coherently controlled | 1 | 323/726 |

Even one inaccessible perfect copy makes the entire accessible density matrices equal. This is stronger than a zero gap for this projection. Full reversal is an ideal control that relaxes the storage restriction. A successful reversal rules out prior complete dephasing on the controlled state under the stated assumptions. Failed reversal cannot isolate a cause. The overlap comparison concerns coherence, not whether a hidden configuration exists. The two observable-equivalent realizations of D have no finite separating trial count. Retire the inference. No new apparatus or experimental precision claim.

The [persistent flag argument](../hidden-exit/README.md) required first events to be defined on histories already. It equates a flag with the event on such histories. It cannot supply a history from the ensemble state.

### Reproduction

Run `bash run.sh` here. [Output](results/run.txt). Four paired search banks missed. Modular reconstruction recovered the gap polynomial from 168 formal algebra queries. Queries outside the probability simplex are polynomial evaluations only. SymPy checks normalized weights, sparse repetition encodings for one through six memories, all 27 counts of inaccessible copies across those sizes, and the eight sign patterns. The frozen scorer guided Z3 for two scalar checks. No training. These are model calculations, not shots from a detector.

## 2. Stuff people already did

- [Decoherence and the measurement problem](https://plato.stanford.edu/entries/qm-decoherence/) covers why interference suppression alone leaves interpretation open.
- [Information broadcasting](https://arxiv.org/abs/1401.1712) and a [photonic experiment](https://arxiv.org/abs/1808.07388) study redundant, accessible information.
- [Towards a definition of an observer in quantum physics](https://arxiv.org/abs/2612.24174) studies reading and retaining facts and explicitly leaves individual instantiation open.

## 3. Just ideas I have

A proposed causal law would need an independent prediction beyond label agreement and phase loss. No such law is inferred here.
