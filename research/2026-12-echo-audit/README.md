# Two-click audit, 15 December 2026

**Retire the inference that the return signal alone identifies physical collapse or its timing.** The optical path readout remains a separate engineering proposal. No lab data were taken.

## 1. Work on Calvin's proposal

[Draft tested](https://github.com/Calvin-Corbett/corbett-quantum-research/blob/1dfdfe4ab32e33015f55c6af48470f1ce140fa91/research/2026-12-outcome-selection/difference-mode-temporal-mark.md). Use its uniform single switch, coherent reversal, equal efficiency and ideal reference example. For either trigger probability p the proposed return-weighted coherence C is (1-p)^2. At unit efficiency the values are 0.973413 and 0.989496.

Let P0, P+, P− project onto no trigger and the two triggered paths. Average four unitaries P0 ± P+ ± P− with independent fair signs. All cross terms cancel, exactly reproducing the nonselective projection channel, including with an external reference. Forward populations agree. This needs path-dependent phase coupling and unobserved randomness. It does not establish such noise is present. No downstream measurement on the same accessible systems can break this equivalence. The script tests a compressed flag register, 408 states/settings, including inverse and population controls. It does not simulate an entire optical bench.

Even a path-blind phase flip on the trigger sector with probability r gives C = 1 − 4r p(1−p). Choose r = (2−p)/(4(1−p)) separately per setting to match. Test this imitation by also counting blank returns B. It predicts B=C, while projection gives B=C+p² from the two incoherent return alternatives. Gaps are 0.00017911 and 0.00002773. A single fixed r cannot match both exactly. The stronger channel mimic survives.

Run `sh run_all.sh` here with Python 3 and NumPy. [Output](results/echo.txt) repeated identically. Gaussian RMS is an alternative scalar attenuation exp(−σ²/2). For two independent bounded [−1,1] echo means, Hoeffding plus a union bound gives simultaneous half-gap precision at 95% with ceil(8 ln(80)/gap²) trials per arm, ignoring systematics. This is an illustrative precision calculation, not power against an equivalent channel.

## 2. Prior art and feasibility

[Random unitary dephasing](https://arxiv.org/abs/0910.5364) is known. [Another collapse discrimination proposal](https://arxiv.org/abs/2512.02838) uses optomechanics. [Temporal mode sorting](https://arxiv.org/abs/2410.03606) reports up to 0.958 ± 0.030 detector fidelity, a different metric from coherent return. This limited search establishes neither novelty nor a lab capable of reversing the records and switch register at the required accuracy. An absorbing count cannot simply be inverted.

## 3. Reopening condition

Require independent bounds on path-conditioned leakage and reversal errors, or access to an additional environmental record. First inject known blind flips, measure B and C on all trials, and vary p without retuning the noise. Stop if the allowed ordinary channel still includes the proposed projection. No claim about collapse in general.
