# Does a nanowire click come from the first photon to trigger it?

In one superconducting nanowire experiment, doubling the mean incident light from one photon per pulse to two produced **4.48 times** as many early reports. A race among unchanged per-photon responses cannot produce that increase. It remains incompatible with the archived counts after allowing for counting error and the experiment's stated optical-power uncertainty. A second calculation bounds the response to exactly two incident photons without identifying an individual pulse's photon number. By one deadline, the two-photon probability of a report exceeds twice the one-photon probability by at least **6.68 percentage points**. These are tests of how the detector generates its electrical timestamp. [Published nanowire timing experiment](https://doi.org/10.1063/5.0273752). [Schapeler et al., archived timing histograms](https://doi.org/10.5281/zenodo.14888685).

The [independent-trigger law](independent-trigger-law.md) uses the first of several candidate events to produce a public outcome. Here the test concerns a particular physical implementation of that assumption. The candidate events would have to be complete, unchanged single-photon responses feeding a common first-report circuit. In a shared nanowire, even independent hotspot starts can instead generate a collective electrical pulse. Sidorova et al. distinguish hotspot formation, growth of resistive regions and signal propagation, and develop a model combining those effects. The contribution here is a data test that does not fit those delay distributions or assign individual photons to the peaks.

## 1. Bound a race at two light powers

Let \(G_\mu(t)\) be the probability that a laser pulse of mean incident photon number \(\mu\) gives the selected electrical time tag in the archive window up through bin \(t\). No report in that window has time \(+\infty\) for this statistic. Model the detector as choosing the earliest of per-photon completed report times. Any one candidate may fail. Also allow common clock jitter, a shared but power-invariant distribution of detector states, and dark reports that are carried through both power settings.

Couple the bright and dim pulses by keeping each photon of the brighter Poisson input independently with probability \(r=\mu_{\rm dim}/\mu_{\rm bright}\). The retained photon number has the Poisson law at the dim power. Under the race model, retained candidates keep exactly the same report times as in the brighter pulse. Whenever the bright pulse's first report is in the chosen window up through bin \(t\), it is still first in the dim pulse if its photon was retained. A first dark report is retained automatically. Thus
\[
G_{\mu_{\rm dim}}(t)\ge rG_{\mu_{\rm bright}}(t).
\tag{1}
\]
The proof permits correlations among individual response times if removing photons leaves the surviving responses unchanged in law. In the special case of independent timestamps with per-photon success function \(F(t)\) and no early edge censoring or dark report, the stronger prediction is \(G_\mu(t)=1-e^{-\mu F(t)}\). Inequality (1) is enough to check the more general race premise.

The three archive settings used are nominal means 0, 1 and 2, with 570,000 pulse samples each. Their histogram totals are 0, 336,557 and 472,142. Use the authors' reported 5% power uncertainty as an interval for each nonzero setting. The largest possible bright-to-dim power ratio is then \(2.10/0.95=2.21053\). Taking each pulse as a draw, with unreported pulses included, a simultaneous 99% Dvoretzky–Kiefer–Wolfowitz band for the three cumulative distributions has half-width 0.00236883. The band holds over all delay bins, so the most separating bin can be chosen after examining the histograms. Its counting coverage assumes stable, independent pulse samples and is conditional on the stated power intervals.

| Through archive bin 330 ps | Nominal mean 1 | Nominal mean 2 |
|---|---:|---:|
| Early reports | 31,498 | 141,138 |
| Early report probability per pulse | 5.526% | 24.761% |

The conservative 99% lower bound on \(G_{\mu_2}- (2.10/0.95)G_{\mu_1}\) at that bin is **11.785 percentage points**. Testing a possible constant relative advance of the bright timing reference, the inequality still fails for every whole-bin advance through 41 ps. An advance of 42 ps is the first whole-bin shift that passes this necessary inequality over the bins with available data. This checks sensitivity to a systematic offset and is separate from the instrument's quoted random jitter. The archive times are relative to its photodiode reference.

## 2. Bound exactly one and exactly two incident photons

The coherent pulses have Poisson photon-number probabilities. Use the phase-insensitive timing response assumed in the published detector model, so different photon numbers contribute as a classical mixture. Let \(F_n(t)\) be the report probability through bin \(t\) for exactly \(n\) incident photons in the calibrated input mode, including losses and threshold failures. Assume that the detector's response at fixed \(n\) is the same at all three power settings, with the same pulse mode and reference. Then
\[
G_\mu(t)=\sum_{n\ge0}\Pr_\mu(N=n)F_n(t),\qquad 0\le F_n(t)\le1 .
\]
Even if two per-photon trigger times are arbitrarily dependent, a first-report rule with unchanged single-photon marginals obeys the union bound \(F_2(t)\le 2F_1(t)\). This can be tested directly despite the archive using coherent light.

At bin 370 ps minimize \(F_2-2F_1\) over the timing bands and the two uncertain nonzero means. For each rectangular cell in the mean intervals, bound each Poisson coefficient from below and above using its monotonicity on either side of its maximum at \(\mu=n\). Keep the variables \(F_0\) through \(F_{19}\) and enclose the remaining mass between zero and the largest Poisson tail in that cell. For a row with cumulative bounds \([L,U]\), the retained coefficients with lower bounds must give at most \(U\), and the retained coefficients with upper bounds plus the tail must give at least \(L\). Those are linear necessary conditions. Letting coefficients vary independently within their individual bounds enlarges the feasible set, which keeps the lower bound conservative.

The checker splits each uncertain mean into 12 subintervals. It uses linear-programming dual lower bounds for every feasible cell and a positive minimum-slack certificate for the 52 incompatible cells. The global lower bound is
\[
F_2(370)-2F_1(370)\ge0.0668181 .
\tag{2}
\]
This uses the same simultaneous counting band as (1). It avoids fitting exponentially modified Gaussians or assuming the two trigger times are independent. It still assumes stable optical calibration and a common response given the incident number. The result requires extra acceleration in the detector response or its readout beyond taking the first of two unchanged single-photon timestamps.

## 3. A physical route to the extra speed

An electrical threshold can be reached cooperatively even if several resistive regions start independently. In a common nanowire with inductance \(L\), readout load \(R_L\) and current bias \(I_b\), let \(I\) be the current remaining in the wire. With the wire resistance \(R(t)\), current division gives
\[
L\dot I+R(t)I=R_L(I_b-I).
\]
Define the normalized observed voltage \(v=(I_b-I)/I_b\). If \(n\) nonoverlapping resistive regions start together and initially grow approximately linearly, take \(R(t)=n a t\) for a slope \(a>0\) per domain. The response is
\[
\dot v=\frac{na t}{L}(1-v)-\frac{R_L}{L}v .
\]
In the early-rise approximation neglect the load term on the right. Starting at \(v=0\) gives \(v(t)=1-\exp[-na t^2/(2L)]\), so a fixed positive fractional voltage threshold has a rise time proportional to \(1/\sqrt n\). More generally with start times \(T_i\), sum \(a(t-T_i)_+\) in \(R(t)\), and the exponent becomes \(-a\sum_i(t-T_i)_+^2/(2L)\). Several incomplete individual responses can therefore reach the shared voltage threshold together. They can beat the earliest time at which any one region on its own would have crossed. This is a simple rise model, consistent with the mechanism considered in the published detector calculation. [Electrical growth of nonoverlapping resistive domains](https://arxiv.org/html/2503.17146#S2.SS2).

The model suggests a discriminator using two voltage thresholds on the same recorded pulse. An intrinsic delay that only shifts the beginning of a fixed waveform shifts both crossings by the same time. The difference between the two crossings then stays constant. With growth from \(n\) simultaneous separate domains, the time between crossings instead scales as \(n^{-1/2}\) in the early-rise approximation. That difference cancels a common reference delay and can be calibrated against readout filtering. The checker verifies the circuit equation's threshold prediction and shows the decreasing time gap persists in a numerical example including the shunt term. An experiment using independently prepared or heralded photon numbers and full bandwidth pulse recording could measure both crossings without assigning the input number from the very timing feature under test. The archived three-setting inequality alone locates no unique microscopic start time and allows both local hotspot acceleration and electrical cooperation.

A separate detector channel can still produce a definite public click from a single absorbed photon. These results concern multiple photons illuminating one shared detector. They constrain the physical step that creates the recorded voltage crossing and leave the choice of a final quantum outcome as a separate question.

The [waveform comparison](nanowire-waveform-growth.md) directly applies the proposed two-threshold measurement to an archived oscilloscope dataset. Higher illumination shortened the rise interval in every sampled period, including within a common narrow voltage-amplitude range.

## Reproduction

Download histograms.npy and mpn_incident.npy from the [CC BY 4.0 timing archive](https://doi.org/10.5281/zenodo.14888685) and run the following with NumPy and SciPy. The checker validates the archived file hashes and reproduces the timing, optical-calibration and circuit calculations.

    python nanowire_trigger_race_check.py histograms.npy mpn_incident.npy
