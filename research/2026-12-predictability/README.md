# When does a collective prediction become reliable?

## 1. Calvin's boundary question

A practical threshold can be crossed repeatedly. We found no basis here for treating the first crossing as physical collapse. The earlier visibility scan measured a different quantity. [Protocol](predictions.md) committed before extracting the comparison numbers. Run sh run_all.sh with Python, NumPy and SciPy. [Two runs matched](results/output.txt). The 95% coverage check and particular synthetic rivals are exploratory.

Predict the centered average of N equal-weight readings to be zero. Measure error in units of a single reading's standard deviation. Fresh preparations at each size. This models collective position or spin readout, without a microscopic billiard Hamiltonian. No individual result is selected by this calculation.

| Mechanism | First RMS ≤ 0.10 | First 95% within ±0.10 | Above or equal thereafter through 4096 |
|---|---:|---:|---:|
| Independent Gaussian positions | 100 | 385 | 385 |
| Gaussian, 0.1% common variance | 111 | 624 | 624 |
| Gaussian, 0.5% common variance | 199 | none | none |
| Independent binary spins | 100 | 371 | 399 |
| Binary, identical within groups of two | 200 | 742 | 797 |
| Binary, identical within groups of eight | 800 | 2968 | 3186 |

**Local explanations.** Independent position variance falls as 1/N. With shared displacement fraction f it is f+(1−f)/N, so a persistent floor can prevent a crossing. For k complete independent groups of size b and a remainder r, spin mean variance is (kb²+r²)/N². Exact binomial sums include both signs of the last group. The allowable integer counts jump when the tolerance window gains or loses an outcome. Exhaustive enumeration checks sizes 1–12. The Gaussian RMS at 99, 100 and 101 is 0.10050, 0.10000, 0.09950. Nothing singular occurs at 100. Halving the tolerance quadruples the independent RMS threshold size.

**Across models.** Variance of an average is the sum of all covariances divided by N². This known identity unifies RMS error when second moments exist. In 8,192 synthetic signed-coupling sequences × 4,096 sizes, variance is (1−f)/N + f(S/N)² for signed sum S. 4,405 crossed the RMS threshold, 1,820 later lost it. With every sign positive only 833 crossed. These are parameter sweeps, not independent experiments. A new sign changes how well shared displacements cancel.

**Failure test.** At 400 independent sites both Gaussian and rare impulses have RMS 0.05 for the average. The latter take ±50 with probability 0.0002 each and zero otherwise. Exact convolution gives 85.76% coverage versus 95.45% for Gaussian. Thus covariance fails as a complete predictor of reliability. A distribution-free 95% sufficient condition from Chebyshev is variance ≤0.0005 for this tolerance. It is conservative.

## 2. Checks against independent publications

* [Ion clock, Fig. 4 and conclusion](https://arxiv.org/abs/2611.37644). Authors report consistency with inverse square root scaling through eight clock ions, with cycle times accounted for. Qualitative pass only. Title indicated expected direction. No independent raw exponent fit.
* [Split gas, Fig. 3 and surrounding text](https://arxiv.org/abs/1005.1922). The independent variance ratio of one misses the best squeezed result of −4.9 dB (+0.5/−0.4), about 0.324 even before allowing for its uncertainty. Gap exceeds twice the stated upper error in dB. Near the transition +3.8 dB means about 2.40. No significance assigned to the latter. Temperature and preparation vary. These are reported summaries, not a size sweep or a blind validation of a new law.
* [C70, Table 1](https://arxiv.org/abs/quant-ph/0307238). Previously seen control only. Half visibility at ln(2) times measured characteristic pressure ranges from 3.19 to 9.15 in units of 10⁻⁷ mbar. It says nothing by itself about accuracy of predicting the next arrival.

## 3. Remaining test

Obtain raw repeated outcomes for unseen sizes, with independent calibration of common noise and rare tails. Predict the entire distribution before scoring coverage and persistence. Keep the visibility and trajectory tests separate. No universal microscopic transition or outcome mechanism established.
