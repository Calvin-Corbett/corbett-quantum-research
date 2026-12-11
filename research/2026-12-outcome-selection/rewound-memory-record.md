# What survives when a physical memory and its actions are rewound?

**Result.** I replayed 400,000 released IBM hardware shots and 80,000 separate tracking-calibration shots. In the betting circuit, both memory bits and both wallet bits were read as zero in about 67.5% of reversal trials. The coherent signal weighted over all trials remained 0.556 after counting other ancillary outcomes as zero. Under the ideal intended analyzers, an early projective choice contributes zero to this signal. Independently, a model with a fixed early value on every shot needs substantial remote-setting dependence after conditioning on that value, if the separate calibration transfers to the circuit.

## 1. Read or rewind the actual register

Laux and Cavalcanti's single-friend preprint implements a two-party protocol on IBM Marrakesh. Alice's system first writes a computational-basis value into memory through a controlled gate. In two of the circuits the system is rotated and copied again, and the memory also controls computational wallet bits. The device then measures setting qubits. Alice can inspect the first memory bit or invert the writing and controlled operations before measuring the system. Bob measures one of two rotated bases. The setting choices are made on the same chip. The hardware run lacks certified independence and spacelike separation for an assumption-free locality inference. [Preprint, circuit and hardware details](https://arxiv.org/abs/2609.12527), [Pinned source archive](https://github.com/lauxj/agent-like-observers-ewfs/tree/0a88471958887f5400137844d223be08c030d495).

I decoded the declared classical bit positions in the archived raw count dictionaries and reproduced all 40 published per-run Local Friendliness scores. All protocol shots enter the correlators. For Alice's reversal setting, I additionally counted the shots in which every measured spare memory, action or wallet bit, including the first memory bit, is zero. The implemented wallet inverses include undoing their initialization, so zero is the intended endpoint. The all-zero diagnostic uses the end-of-circuit readouts. It says nothing on its own about the branch phase.

Let \(R\) be that reset flag and \(E^R_{2y}=\langle RAB\rangle_{2y}\), using the whole setting sample. The intended reversal analyzer is \(X_A\), and Bob's two analyzers sum to \(-\sqrt2 X_B\). Averaging the two signed outcomes with that normalization gives

\[
K=-\frac{E^R_{21}+E^R_{22}}{\sqrt2}.
\]

| Circuit | Pooled CHSH excess over 2 | Reset probability over the two reversal settings | All-trial \(K\) |
|---|---:|---:|---:|
| Reflex | 0.4653 | 0.9497, 0.9475 | 0.8167 |
| Guessing | 0.4347 | 0.8945, 0.8941 | 0.7764 |
| Always 3/4 | 0.3785 | 0.6922, 0.6956 | 0.5918 |
| Betting | 0.3057 | 0.6741, 0.6761 | 0.5560 |

If an early event fully projects the first copied branch and later gates implement the intended inverse, that part of the state is diagonal in Alice's logical path after reversal. It contributes zero to \(X_A X_B\) even if all memory bits return to zero. The ideal all-trial observable \(\Pi_0\otimes X_A X_B\), with \(\Pi_0\) the clean-register projector, has norm one. If the calibrated combined observable differs from the ideal one by at most \(\delta\) in operator norm on the relevant subspace, a setting-independent projected fraction obeys \(f\le1-\max(0,|K|-\delta)\). This combines reset and coherent interference without dividing by reset probability. For the betting circuit it would give \(f\le0.444\) in the ideal-analyzer limit. The archive does not certify the required \(\delta\) on the prepared and leaked states. The numerical ideal-analyzer value is a sensitivity calculation, and \(K\) is the measured diagnostic. Calibrating only the memory bit at setting 1 cannot certify the reversal observable.

## 2. How much conditional dependence would an always-fixed record require?

The paper's score is \(S=-E_{11}+E_{12}-E_{21}-E_{22}-2\). Give each run an early definite value \(c\in\{+1,-1\}\) with frequency \(p_c\) independent of both setting bits. Allow local outputs to depend on the remote setting once conditioned on \(c\). Write \(e_y=P(A_1\ne c\mid x=1,y)\) averaged over \(c\). For a fixed \(c\), let \(d_A(c)\) be the absolute change in Alice's plus probability at \(x=2\) when Bob switches settings. Let \(d_{B,y}(c)\) be the absolute change in Bob's plus probability at setting \(y\) when Alice switches. Define the summed conditional dependence by

\[
\Lambda=\sum_c p_c\big[d_A(c)+d_{B,1}(c)+d_{B,2}(c)\big].
\]

In the two \(x=1\) correlators, replacing the measured \(A_1\) by \(c\) has total cost at most \(2(e_1+e_2)\), since each mismatch changes a product by at most two. Transfer the corresponding Bob marginal terms to \(x=2\), with cost at most \(2\sum_c p_c(d_{B,1}+d_{B,2})\). For a given \(c\), the remaining expression is the sum of expectations of \(-B_1(c+A_2)\) and \(B_2(c-A_2)\). Bounding the two by their magnitudes gives at most \(2+2d_A(c)\). Subtracting the reference value of two yields

\[
S\le 2(e_1+e_2+\Lambda).
\]

The stored calibration writes a known sign to the first memory qubit and reads it after the remaining operations. I re-estimated each error \(\epsilon_{cy}\) separately for the two preparations and two Bob settings. If these errors apply to the unknown early records, then \(e_1+e_2\le\max_c\sum_y\epsilon_{cy}\), without assuming that the hidden signs are equally common. The original study notes that omitting the entangling write and replacing the schedule can change the errors. Transferring the calibration to the main experiment is an assumption. [Preprint, relaxed locality calibration and Appendix C](https://arxiv.org/abs/2609.12527).

To use all observed outcomes, the checker decomposes each pooled table into two nonnegative subnormalized tables, one per early sign. Their normalizations must remain fixed across settings and their sum must be the observed table. The four transferred tracking constraints are linear. Six nonnegative slack variables majorize the absolute changes in the two tables. Minimizing their sum gives the exact smallest \(\Lambda\) for these descriptive frequency tables and constraints.

| Circuit | Observed sum of marginal changes before conditioning | Minimum \(\Lambda\) with transferred calibration | Minimum allowing 1 percentage point more error in every cell |
|---|---:|---:|---:|
| Reflex | 0.0143 | 0.2010 | 0.1810 |
| Guessing | 0.0089 | 0.1849 | 0.1646 |
| Always 3/4 | 0.0227 | 0.1587 | 0.1386 |
| Betting | 0.0106 | 0.1227 | 0.1027 |

These numbers are sums of three probability shifts. They are neither a measured speed or rate of physical influence nor a fraction of shots that signalled. Small changes in unconditional marginals can hide larger changes inside groups defined by the hypothetical early record. The analysis uses pooled point estimates, with the last column showing sensitivity to tracking errors. It does not transfer the chip's behavior to a spacelike experiment or certify that either side actually sent a signal.

A direct detector test would interleave calibrated, deliberately written irreversible records with otherwise matched coherent writes. Read or reverse after the proposed selection time and keep all register and no-count outcomes. The deliberately dephased preparation calibrates unwanted reconstructed \(X_A X_B\) signal and tests whether a zero register already masks later phase regeneration. A spacelike late-choice implementation would test the conditional-locality premise. This gives constraints on an always-fixed, locally readable result even if its unconditional correlations look consistent, and provides a direct diagnostic of the coherence in a rewound physical register. The microscopic rule that realizes one result remains unresolved.

The [checker](rewound_memory_record_check.py) reads only the public JSON count summaries in the pinned archive, verifies the published scores, and reproduces both the all-trial reset diagnostics and conditional-dependence optimizations. It uses Python, NumPy and SciPy.
