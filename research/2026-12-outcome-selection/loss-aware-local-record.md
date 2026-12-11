# Can the early-record test keep every missed detection?

**Result.** Yes, with separate efficiency targets for reading a record and reversing it. The original photon settings need about 96.23% efficiency per side in an independent-loss design model. A Hardy-state design with 99% record-read efficiency and 70% reversal efficiency gives a prospective upper bound of 94.38% on the fraction of all trials with even one locally consistent early mark, at a specified 1% white-state admixture. The new design has yet to be run. Its bound uses the missed detections and permits arbitrary losses in the model being tested.

## 1. Put absence of a click in the data table

The [earlier audit](local-record-fraction.md) used the accepted coincidences from Bong et al. Their optical paths play the role of reversible memory registers. Choice 1 reads the path; choices 2 and 3 recombine the paths and measure polarization. To audit all trials, a herald must be established independently of the later choices. In each trial retain the local outcomes \(+, -, \varnothing\), where \(\varnothing\) includes absence of a registered output in the gate. This model tests a prior readable sign. A hypothesis that fixes only whether a detector will be silent poses a different record question. [Bong et al., optical experiment](https://www.nature.com/articles/s41567-020-0990-x).

On a marked run, the side and sign of the early mark are independent of the subsequent settings, and the full output marginals are no-signalling conditional on that tag. In setting 1 the marked side may be missed. A detected sign must match its mark, up to a calibrated wrong-sign probability conditional on detection within that tag. Neither the miss probability nor its correlation with the hidden mark is assumed known. On unmarked runs allow any no-signalling behavior. These assumptions retain the conditional locality premise of the earlier audit, with misses as outcomes instead of a filter on the dataset.

Let \(P\) be the all-trial distribution. Give the four possible marks their own subnormalized components \(Q_g\). Maximize their total mass subject to positivity, conditional no-signalling, and the readout condition on each. Enforce \(\sum_g Q_g\le P\) entrywise. The difference is the unmarked component, automatically no-signalling when \(P\) and all the \(Q_g\) are. This is a linear program and gives the sharp fraction compatible with the full probability table under those assumptions. Either side can have the mark on any given trial. A deployment would use confidence bounds or a prespecified score test on the recorded all-trial frequencies. The calculations here use exact input distributions.

For comparison, reconstruct an ideal probability table using Bong et al.'s angles and fitted source parameter \(\mu=0.992293\). Add independent erasures with probability \(1-\eta\) to each side to predict a possible experiment. This independent-loss assumption is used to build the predicted table. The early-record model fitted to that table still has free losses. The critical \(\eta\) is 96.23% in this design calculation, or 96.54% with a 1% sign-error allowance on marked readouts. At \(\eta=95\%\) the table is consistent with an early mark on one side in every run. At 97% the maximum marked fraction is 95.35%. Changing to the usual maximally entangled CHSH angles, with setting 1 designated as the record readout, reduces the calculated equal-efficiency threshold to 90.62%. None of these model thresholds estimates the efficiency of the original experiment. [Published angles and state family](https://arxiv.org/abs/1907.05607).

## 2. A two-setting score with a separate readout requirement

Use settings 1 and 2. For this simple score only, combine a missed result with the minus output at either setting. Place a bar over an output to denote this deterministic grouping. Define the Hardy score

\[
H=P(\bar A_2+,\bar B_2+)-P(\bar A_1+,\bar B_1+)
-P(\bar A_2+,\bar B_1-)-P(\bar A_1-,\bar B_2+).
\]

Each probability is relative to **all** trials of its setting pair. The score equals one quarter of a CHSH expression minus two, with a sign choice appropriate to the four terms. It is at most \(1/2\) on a no-signalling behavior.

If Alice has an early plus mark, write \(e=P(\bar A_1-)\) within that component. By no-signalling the first term is at most \(P(\bar A_2+)\), which is at most \(P(\bar B_1+)+P(\bar A_2+,\bar B_1-)\). Then \(P(\bar B_1+)\le P(\bar A_1+,\bar B_1+)+e\), giving \(H\le e\). If Alice has a minus mark, the first term is at most \(P(\bar B_2+)\le P(\bar A_1-,\bar B_2+)+P(\bar A_1+)\), with \(P(\bar A_1+)\) the error. Bob's cases follow by exchanging sides. The aggregate contribution of missed marked readouts is at most the **observed** sum of setting-1 missed rates \(d_A+d_B\). If an additional error \(\epsilon<1/2\) is allowed on detected marked readouts, it adds at most \(\epsilon f\). Thus

\[
H\le\tfrac12(1-f)+d_A+d_B+\epsilon f,
\qquad f\le\frac{\tfrac12+d_A+d_B-H}{\tfrac12-\epsilon}.
\]

The missed-rate penalty can be estimated from the complete setting-1 marginals. There is no penalty for the missed reversal events beyond their contribution to the four all-trial probabilities. This is a conservative witness with a direct proof. The full three-outcome linear program can tighten it.

## 3. A state that keeps the signal under reversal loss

Use the readout basis \(\{|0\rangle,|1\rangle\}\) for plus and minus on each side. Prepare

\[
|\psi\rangle=\frac{|01\rangle+|10\rangle+\sqrt u\,|11\rangle}{\sqrt{2+u}},
\qquad |+_2\rangle=\frac{\sqrt u\,|0\rangle-|1\rangle}{\sqrt{1+u}}.
\]

The setting-1 positive pair is absent, and the two other subtracted probabilities vanish because \(|+_2\rangle\) is orthogonal to the conditional state given the other side's setting-1 minus outcome. The setting-2 positive pair has probability \(p_H=u/[(1+u)^2(2+u)]\). It is largest at \(u=(\sqrt5-1)/2\), where \(p_H=0.09017\), and either setting-2 positive marginal is \(M=1/[(1+u)(2+u)]=0.23607\). This is the standard Hardy cancellation, here applied to reversible memory records and the one-mark bound. [Hardy test of local realism](https://arxiv.org/abs/2401.03505), [Observable-asymmetric Bell efficiencies](https://doi.org/10.1103/PhysRevA.81.032106).

If setting 1 is read perfectly and there is no source noise, independent reversal losses at efficiencies \(s_A,s_B\) give \(H=s_As_Bp_H\). Any positive reversal efficiency on both sides gives an exclusion in the ideal probability table. The signal shrinks quadratically for matched reversal losses. Finite trial counts, imperfect record readout, and background noise restore a practical threshold. With symmetric read and reversal efficiencies \(r,s\), independent in the design model, \(H=s^2p_H-2s(1-r)M\) and the missed-readout penalty is \(2(1-r)\). At zero sign error, sufficient reversal efficiencies are 15.16% for \(r=99.9\%\), 34.64% for \(r=99.5\%\), and 49.79% for \(r=99\%\), with a pure Hardy state and the conservative witness. These are design targets, with the actual test still using recorded outcomes instead of assuming these loss probabilities.

At \(r=99\%\), \(s=70\%\), and state \(0.99|\psi\rangle\langle\psi|+0.01I/4\), the model gives \(H=0.0357093\) and a missed-readout penalty of 0.020. The simple witness caps the early-mark fraction at 96.86%; the full three-output program caps it at 94.38%. A reduction in one setting's read efficiency can erase this advantage, so the readout calibration is part of the physical design. Independently, Zhao et al. measured a positive Hardy score in a photonic Bell experiment with 82.22% average efficiency. Recombining their six printed probability terms gives \(4.644\times10^{-4}\), consistent with their value of \(4.646\times10^{-4}\). That experiment tests local realism. It does not implement reversible early records or demonstrate the unequal read and reversal efficiencies modeled here. [Zhao et al., measured Hardy score](https://doi.org/10.1103/PhysRevLett.133.060201).

The physical test is to write a branch into a reversible register and late-select whether to read or recombine it, while keeping a predetermined trial clock and all no-click outcomes. Use a separate calibration that writes a definite record deliberately and checks its sign on each side. The test can constrain gravity or other noise hypotheses that predict a local, consistently readable sign before that choice. It has to retain independent settings and the conditional locality across the labs. A model in which the early value is inaccessible, or its conditional behavior is nonlocal, falls outside this bound. The calculations give a loss-tolerant way to test a proposed outcome process. They do not furnish the trigger.

The [checker](loss_aware_record_check.py) verifies the erasure thresholds, the Hardy state and finite-loss scores, the full probability bounds, and the rounded published comparison. It uses NumPy and SciPy.
