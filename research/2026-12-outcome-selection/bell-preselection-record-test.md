# Can a field or detector record decide the outcome before the settings are chosen?

**Result.** Shared classical noise in the common past, followed by separate local detector rules, cannot be the whole process that selects outcomes. The archived superconducting Bell run constrains even a mixture that switches between local and unrestricted rules based on the previous trials. Under independent uniform setting choices, at least 3.14% of the 1,048,576 trials must use the unrestricted rule at one-sided 99% confidence if that distinction is made before each pair of settings is chosen. A separate prediction constrains a readable early record even when the underlying rule is nonlocal.

## 1. From the independent-clock test to an entangled pair

The [spacelike click-race test](spacelike-click-race-test.md) used one photon and two separated detectors. It left open an assignment in the common past, such as a path label set at emission. In the Bell version, the source and any classical field can provide arbitrary shared information, and each detector can retain its previous signals. Each station then receives a new setting. A local explanation permits the outcome to depend on that setting and on all the available past information, including preexisting correlations between field values at the two stations. It uses independent setting choices and excludes influences from one station's new setting to the other station's outcome within the trial.

[Storz et al.](https://doi.org/10.1038/s41586-023-05885-0) prepared and measured entangled superconducting qubits. Their conservative shortest station-to-station distance from the setting generators to the remote digitizers was 32.824 m, corresponding to 109.489 ns at light speed. Their setting-to-digitizer interval was 107.40 ns. These are reported timing boundaries for the Bell test. The public [ETH archive](https://doi.org/10.3929/ethz-b-000624026) contains both settings and both binary classifications per trial. The calculations use every row of the main archive file. The file contains no separate microscopic trigger timestamp or third outcome code for a missing click.

| Alice setting | Bob setting | ++ | +− | −+ | −− |
| --- | --- | ---: | ---: | ---: | ---: |
| 0 | 0 | 100529 | 31780 | 29926 | 99965 |
| 0 | 1 | 30638 | 101342 | 96592 | 33131 |
| 1 | 0 | 94661 | 30018 | 35565 | 102060 |
| 1 | 1 | 96291 | 29186 | 32104 | 104788 |

Use the paper's CHSH signs \((+,-,+,+)\) in setting order \(00,01,10,11\). A win means that the product of the two outcomes equals the sign for that pair. There are 796,228 wins out of 1,048,576 trials, a win rate of \(0.759342194\). The correlators calculated separately for each setting pair give \(S=2.074724469\), reproducing the paper's value. The [reproduction script](bell_preselection_bound.py) checks the SHA-256 of the source archive before counting. This calculation uses the published Bell test to constrain the proposed detector process and quantify a mixture on this specific run. It uses no readout-error correction.

## 2. A bound that allows detector memory

A deterministic local table \((x_0,x_1,y_0,y_1)\) has four setting-pair products whose product is \(+1\). The four required signs have product \(-1\). Every local table thus loses at least one setting pair. A stochastic classical local rule gives the same constraint by conditioning on the random instructions that define the table. These instructions can encode ordinary detector states, classical gravitational fluctuations, any other shared field values, and arbitrarily detailed memory of earlier trials.

Suppose \(L_i=1\) on trials assigned to the local rule before the current settings and \(L_i=0\) on the other trials. The type may depend on the earlier trials. Let \(m\) be a lower bound on each setting-pair probability given the pre-setting information, including the type and the local instructions. Two uniform bits independent of that information give \(m=1/4\). If \(W_i\) is the win indicator and \(\mathcal F_i^-\) contains the pre-setting information, then
\[
\mathbb E[W_i\mid\mathcal F_i^-]\le 1-mL_i .
\]
This uses only \(W_i\le1\) on unrestricted trials. Write \(q=N^{-1}\sum_i(1-L_i)\) for the realized fraction of unrestricted trials in the hypothesis and \(\bar W=N^{-1}\sum_iW_i\). Conditional Hoeffding bounds the upper tail of \(\sum_i(W_i-\mathbb E[W_i\mid\mathcal F_i^-])\) by \(\exp(-2N\delta^2)\) at \(N\delta\). Thus the one-sided \(1-\alpha\) lower bound on \(q\) is
\[
q\ \ge\ \left[\frac{\bar W-1+m-\sqrt{\log(1/\alpha)/(2N)}}{m}\right]_+ .
\]

The table treats each setting assumption as a separate calculation. For the sensitivity checks the two bits are assumed conditionally independent, each with a probability of 0 or 1 at most \(\varepsilon\) away from one half. This gives \(m=(1/2-\varepsilon)^2\). These are hypothetical bounds on what the latent instructions could know about the settings. The observed setting frequencies alone cannot give such bounds.

| Assumed \(\varepsilon\) | Setting-pair floor \(m\) | 99% lower bound on unrestricted trials |
| ---: | ---: | ---: |
| 0 | 0.250000 | 3.1441% |
| 0.001 | 0.249001 | 2.7555% |
| 0.005 | 0.245025 | 1.1776% |
| 0.010 | 0.240100 | 0 |

The uniform-setting bound gives at least 32,969 unrestricted assignments in this model for the run. This is a count constraint on a proposed decomposition. The argument cannot name the affected trials or decide when their outcomes became actual. On a separate check of eight equal blocks in archive order, applying the same uniform-settings bound with \(\alpha=0.01/8\) gave positive lower bounds in seven blocks. The first block was inconclusive at that confidence threshold. The block calculation has 99% simultaneous coverage separately from the full-run interval.

As a second check, a local trial has conditional loss probability at least \(m\), so for fixed \(\lambda>0\) the product
\[
\frac{\exp[-\lambda\sum_i(1-W_i)]}
{[1+m(e^{-\lambda}-1)]^{\sum_iL_i}}
\]
has expectation at most one. A union bound over the fixed grid \(\lambda=2^{-1},\ldots,2^{-8}\) gives a similar 3.1271% lower bound under the uniform-setting assumption. An independent numerical check enumerated all 16 local tables and eight extremal parity correlations. Linear programming on 120 seeded mixtures of local tables and perfect CHSH correlations confirmed saturation of the population lower bound, with absolute residual below \(4\times10^{-16}\).

The population version is the familiar CHSH bound on the weight of the unrestricted part in a local decomposition. If a single setting-independent mixture has \(S=(1-q)S_{\rm local}+q S_{\rm other}\), then \(S\le2+2q\), giving a point estimate of the lower bound of 3.7362% at the observed \(S\). The separate finite-run calculation above applies to a predictable assignment with memory. See [Elitzur, Popescu and Rohrlich on local content](https://doi.org/10.1016/0375-9601(92)90952-I) and [Pironio et al. on Bell-certified randomness](https://doi.org/10.1038/nature09008).

## 3. What an early physical record would have to show

A classical field might have an accessible record \(Z\) before the settings, even though the detector rule fails the local table test. Assume \(Z\) is independent of the future settings and the outcome distribution remains no-signaling when conditioned on \(Z\). These are assumptions about a readable record that can be included in the experiment. A single shared hidden variable in an arbitrary nonlocal theory need not satisfy conditional no-signaling.

Relabel Bob's setting-1 outcome so the CHSH signs are \((+,+,+,-)\), and fix Alice's setting to 0 for the prediction. For a given \(Z=z\), let \(A_a,B_b\) be the corresponding single-station means, and let \(E_{ab}\) be the outcome product mean. Positivity of the binary probabilities gives
\[
-1+|A_a+B_b|\ \le\ E_{ab}\ \le\ 1-|A_a-B_b|.
\]
The four absolute differences in the upper bound on \(S_z\) trace \(A_0,B_0,A_1,-B_1,-A_0\). Their sum is at least \(2|A_0|\) by the triangle inequality. As a result, \(S_z\le4-2|A_0|\). The best predictor given \(z\) gets Alice's result with probability \((1+|A_0|)/2\). Averaging over \(Z\) shows
\[
P_{\rm guess}(X\mid Z,a=0)\le\frac32-\frac S4 .
\]
This is the no-signaling guessing bound. Its value at the archived \(S\) is 98.13%, using the point estimate. Under uniform settings and the same conditional assumptions at each trial given its past, the Hoeffding check on the win rate yields an upper bound of 98.43% on average guessing probability at one-sided 99% confidence. This is a constraint on a hypothetical readable record. The archive does not contain its measurements. See also [Bierhorst et al. on experimentally verified no-signaling randomness](https://doi.org/10.1038/s41586-018-0019-0).

A direct experiment would sample the proposed record before either setting is generated, then perform the Bell trial with the probe in place. Predeclare the mapping from the record to a guess for Alice's setting 0, or freeze it using separate calibration runs. Keep every Bell trial and every probe response, including a missing probe response as one possible value of \(Z\). Check setting independence and the marginal outcome distributions conditional on \(Z\), then compare the same run's guessing accuracy and Bell score with joint statistical coverage. If the probe measures a gravitational variable, specify the coupling and independently calibrate ordinary electromagnetic and mechanical leakage. The experiment tests a field claimed to hold the finished outcome before the choices. The predictions must use the actual Bell score with the probe installed.

For a detector process that still fits the result, the correlated event model can sample local records by a joint quantum instrument. For spacelike-separated tensor factors the local Kraus operators commute, so
\[
P(x,y\mid a,b)=\left\|K^B_{y|b}K^A_{x|a}\lvert\psi\rangle\right\|^2
             =\left\|K^A_{x|a}K^B_{y|b}\lvert\psi\rangle\right\|^2 .
\]
With complete local instruments the marginals are independent of the distant setting. This states a consistent joint law for the outcomes. A physical selector still needs to explain why one pair of records becomes actual and predict an intervention that distinguishes that event from the same detector evolving coherently. A classical gravity field acting only through separate local responses to its common-past fluctuations cannot supply that joint law. The bound leaves open gravity models in which the field participates through nonfactorizable quantum dynamics.
