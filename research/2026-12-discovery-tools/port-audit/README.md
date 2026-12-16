# What the first click can tell us without observing every silent interval

**Verdict, 16 December 2026.** The first click is still assumed. An ordinary detector model reproduces the ideal joint distribution of first port and time on every input. It permits a better advance guess than the ideal instrument. Timing alone therefore cannot certify the [earlier 49.52% ceiling](../notes/First_Click.md). One independent measurement of the surviving coherence, averaged over two reflected settings, rules out this particular rival. It cannot identify a fundamental selector.

## 1. Novel work and ideas

These are model calculations for review. No priority claim or laboratory observations. The question is how often someone who knows an input-independent detector variable in advance can name the first port. The answer depends on which detector properties have actually been calibrated.

| Constraints on the average instrument | Best advance success in that class |
|---|---|
| Ideal port and time probabilities only | 2/3 |
| Ideal port totals and a single side coherence, without enforcing the time distribution | 983/1920 + 33√5/640 ≈ 62.73% |
| Full ideal time-resolved click maps and silent maps at every interruption | About 49.52%, subject to the assumptions of the earlier note |

The middle row is an upper bound if timing is also imposed. Its attaining example is for the untimed data only. None of these numbers is the probability that a particular physical outcome is real.

### Observable and assumptions

Use the [three-port receiver](../notes/Outcome_Selection.md), with input labels A,B,C corresponding to −1,0,1 and ports L,M,R. A predictor commits to a port before the trial, without access to the preparation or any subsequent record. Group detector variables by their prediction g. The conditional operations must be quantum instruments on every input. Thus the joint operations for g and output j are completely positive and their input trace for fixed g summed over every output is q_g independent of the input. This premise excludes responses that need not be quantum-linear after conditioning.

Let G be the probability of guessing the port on a uniformly chosen private basis input. Given ideal dark ports and only three final outcomes, this equals success for an equal coherent superposition as well. For each guess, positivity makes the effect for each port vanish on its dark basis vector. Any off-diagonal pair can consequently occur in only one effect, and summing the effects gives q_g I. Hence every effect is diagonal. Use the private basis score for noisy data. A timeout or lost run scores zero. Do not divide by the number of detections.

Use these independent measurements, all as unconditional averages.

- δ is the average chance of the nominally dark port (A,L), (B,M) or (C,R) given the corresponding basis input.
- b is the mean of P(L|C) and P(R|A).
- K is the mean of the real part of ⟨B|E_L(|B⟩⟨C|)|C⟩ and its reflected counterpart with R and A. E_j is the unnormalized operation when the detector stops after the first port j. To measure the left term, prepare (|0,B⟩+|1,C⟩)/√2 with a protected reference. On L, measure the exchange observable |0,B⟩⟨1,C| plus its adjoint, including zero on the orthogonal complement. Score zero for all other ports. Reflect and average. This requires coherent access to a retained pointer and a trusted reference. It is not a statistic of photon arrival times.

The ideal model gives δ=0, b=10/11 and K=∫₀^∞ (5/6)exp(−4t/3)dt=5/8. The last integral uses same-sign displaced amplitudes and the two survival factors. Real efficiencies, phase drift, dead times and leakage are unknown.

### A bound with finite calibration inputs

    G ≤ δ + 17/18 + b/9 − 2K/3.

Here is a proof. Average the experiment with its left-right reflection, including guesses. All quantities above are unchanged. Let r be the mass of middle guesses, q=(1−r)/2 that of each edge guess. For an L output, form the joint probabilities of that output and each guess, given an input.

| Input | Guess L | Guess R | Guess M |
|---|---:|---:|---:|
| B | x | p | h |
| C | y | u | v |

Then x+p≤q, h≤r/2, y≤q, y+u+v=b. Write m for the probability of an M output and M guess given C. Then m≤r−v and G≤δ+2(x+y+m)/3. Complete positivity applied to each guess gives K≤√(xy)+√(pu)+√(hv) by the two-dimensional principal minors of its Choi matrix. This also accommodates output leakage since the measured diagonal elements cannot exceed the port probabilities.

For X,Y>0 write k=Y−X. Weighted arithmetic-geometric mean gives

    2K ≤ Xx + y/X + Yp + u/Y + h + v.

Add k(x+y+m) and use the inequalities above. If k>0, Y≥1 and k+1/Y≥1, the coefficients left on r and v are respectively (1−X−1/X+1/Y)/2 and 1−1/Y−k, both nonpositive. Thus

    2K + k(x+y+m) ≤ (Y+1/X−1/Y+k)/2 + b/Y.

Choose X=1,Y=3 to obtain the displayed bound. For the ideal inputs it gives 83/132, about 62.88%.

### Matching lower bound for the untimed ideal constraints

Set U=√(2b−1), V=2K, W=√(1+U²−V²). Let a=(V+UW)/(1+U²), d=(UV−W)/(1+U²). These solve a+Ud=V, Ua−d=W and satisfy a²+d²=1. Set X=1/a and Y=U/d in the preceding bound. At the ideal values they meet the required inequalities.

Use two equiprobable advance guesses L,R. For the L output, give these joint probabilities of the output and guess, conditional on the row input.

    A     0          0
    B     a²/2       d²/2
    C     1/2        b−1/2

Reflect both rows and columns for the R output. Fill the M table so each row sums to 1/2 in each guess column across all three outputs. All entries are nonnegative. For each output and guess use a diagonal Kraus operator with the square roots of its column as entries. For a conditional instrument given a guess multiply the operators by √2. This gives K=(a+Ud)/2 and G=(1+a²)/3. All inequalities used in the optimized bound are equalities here. The calculation does not fix the coherence for the M output.

### An ordinary explanation that passes the entire timing test

Replace a by 1 and d by 0 in the table. For each basis input i multiply each joint probability by Rᵢ exp(−Rᵢt) to obtain its time density, with R=(11/6,5/6,11/6). Use the square roots of the densities as diagonal Kraus amplitudes. This is causal. For each guess the no-click amplitudes are exp(−Rᵢt/2), and the conditional jump rates are twice the corresponding table entries times Rᵢ. The total rate for every input is independent of the guess.

Summing over guesses gives the original first-port density for every input and time, even for superpositions because the effects are diagonal. Success is 2/3, also the maximum by the exact dark-port constraint. The time-resolved construction gives K=√55/16≈0.46351. The untimed square-root instrument gives 1/2 instead. Neither matches 5/8. This is why a calibrated independent coherence readout matters. The ordinary ideal quantum instrument itself still fits K=5/8. Ruling out the high-predictability rival would not demonstrate objective collapse or exclude general contextual or nonlocal theories.

## 2. Stuff people already did

- [Senno, Strohm and Acín, Theorem 2](https://arxiv.org/pdf/2211.03581) on measurement guessing with side information. [D’Ariano, Perinotti and Sedlák](https://arxiv.org/abs/1101.4889) on generalized instruments. These are the relevant starting points for refinements with independent advance information.
- [Sequential weak measurement randomness experiment](https://arxiv.org/abs/2101.12074) and [Rudinger et al.](https://arxiv.org/abs/2103.03008) provide related precedents for randomness and instrument characterization. [Nondestructive detection of photonic qubits](https://www.nature.com/articles/s41586-021-03290-z) is a different task from preserving an entire three-state pointer with a reference.
- The [prior review](../notes/Frontier.md) covers elimination, noise and the distinction between outcome updates and occurrence. Additional searches on post-measurement coherence, guessing, no-click tomography and retained quantum states did not establish priority for this exact tradeoff. No matching calibration data were found. No claim of novelty.

## 3. Just ideas I have

**Experimental decision.** Only consider the extra measurement if the apparatus actually retains both modes and provides an independent reference. For the particular rival above, the ideal K gap is about 0.16149. For the more general 2/3 prediction claim the gap to the simple inequality is only 5/132≈0.03788. An example planning budget for testing a precommitted predictor uses separate independent, randomly interleaved settings for δ,b,K,G. The setting must be hidden from the detector except through the input. Keep every trial. Fully randomize reflected settings. Use a fixed deadline and count timeouts as zero. The ideal numbers above use infinite time, so bound or include truncation in the error budget.

For an absolute statistical allowance of 0.008 per statistic, Hoeffding's two-sided bound and a union bound give 99% simultaneous coverage with 52,224 trials each for δ,b,G and 208,896 for K, which is in [−1,1]. Total 365,568. The combined allowance for G−δ−17/18−b/9+2K/3 is 0.02223 or less. To resolve the nominal gap, independently bound the combined systematic shift below 0.0156, preferably below 0.01. This is a confidence-width calculation, not a power guarantee. It assumes a stationary independent-trial experiment, trusted preparations and readout, and a predictor available to score. Without one, only a theoretical capacity can be bounded. A violation calls for auditing trust and isolation assumptions before any physical interpretation. No evidence this apparatus meets those tolerances. No lab run recommended on present evidence.

**Replay.** From this folder run `bash run.sh` in the environment described [here](../README.md), also with SciPy. [Raw results](results/run.txt). The numerical search suggested the active constraints. The assistant supplied the symmetry reduction, oracle equations, proof and physical construction. All four paired search arms missed the projection formula. The frozen modular worker recovered it, SymPy checked substitution and the density equalities, and the trained tactic ranker with Z3 checked two local implications. The numerical search is unnecessary for the proof. No weights changed.
