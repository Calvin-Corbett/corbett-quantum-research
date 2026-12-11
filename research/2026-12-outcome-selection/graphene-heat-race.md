# Can heat spreading across detectors choose the photon outcome?

A photon can heat graphene and make a Josephson junction switch to a resistive state. The archived data let us test a proposed explanation of which detector switches first. In that proposal, a photon in a superposition deposits deterministic fractions of its energy in the different detectors, and independent thermal fluctuations decide which one clicks. The thermal escape model fails the partition-invariance requirement of the repo's [independent-trigger law](independent-trigger-law.md). I used the actual switch-current data to estimate the size of the discrepancy and identify a three-detector control.

## What was measured

In Huang et al.'s device, a near-infrared photon heats the graphene electrons. The switching rate increases because the phase of the current-biased graphene Josephson junction can escape its potential barrier. A sustained resistive transition becomes the amplified voltage click. The paper reports an effective hot-electron temperature near 2–2.5 K and illustrates a 75 ns characteristic time in its 20 mK thermal model. These parameters are inferred from detector response. The measurement does not resolve the quantum state of the electrons in the interval between absorption and switching. [Huang et al., Nature Communications, Figs. 1, 3 and 4](https://doi.org/10.1038/s41467-026-70648-0)

I reprocessed 46 archived 240-second traces from Fig. 1e, containing 39,471 clicks. Fitting Poisson counts with a dark offset and a rate proportional to optical flux to the power $a$ gave $a=0.97679$. Relative to this fit, fixing $a$ to 1 raises the deviance by 12.01, while fixing it to 2 raises it by 9,115.73. The power fit is nearly linear with detectable departure from exact linearity in the simple count model. This calibration changes the arrival rate of whole 1550 nm photons. It supplies no direct measurement of response to a single smaller heat deposit.

Separately, I used the 9,982 dark and 9,987 illuminated current ramps underlying the 2.25 V slice of Fig. 3e. At the authors' nominal current ramp rate and bin width, the switch rate is the negative log ratio of adjacent survival fractions divided by the bin traversal time. I subtracted the dark rate and divided by the archived optical absorption calibration, 46.4047 absorbed photons per second at 1 fW. The resulting single-photon signal probability estimate is 0.675 at a barrier $\Delta U/k_B=7$ K, by interpolation of the native current bins. This calibration applies in the sparse-photon, slowly ramped bias regime used to infer a per-photon response. It does not supply a time trace of the nanosecond switch hazard after an individually timed absorption. [Huang et al., archived Fig. 1e event times and Fig. 3e switch-current data](https://doi.org/10.5281/zenodo.18497494)

## What a thermal trigger would do with part of a photon

The candidate mechanism sends a fraction $w$ of one photon's energy into one otherwise identical detector. At cold bath temperature, model the electron heat capacity as $C(T)\propto T^{p-1}$ and the cooling power as $T^\delta$. After an impulsive deposit, the peak temperature is $T_w(0)=w^{1/p}T_1(0)$ and $dT/dt=-K T^{\delta-p+1}$ for a common positive coefficient $K$. The corresponding temperature trajectories obey

$$
T_w(t)=w^{1/p}T_1\!\left(w^{(\delta-p)/p}t\right).
$$

The paper's thermal analysis uses a heat capacity proportional to $T$, corresponding to $p=2$, and illustrates $\delta=4$. The $p=3$ case explores the idealized neutral Dirac heat-capacity power as a sensitivity check within the same model. I use the low-temperature limit, neglect residual heating and assume temperature-independent attempt rate $g(u)$ at barrier $u=\Delta U/k_B$. The archived washboard model supplies the bias dependence of $g$.

For thermal escape at rate $g(u)\exp[-u/T_w(t)]$, denote the integrated hazard up to time $D$ by $H_w(u,D)$. Then

$$
H_w(u,D)=
w^{-(\delta-p)/p}\frac{g(u)}{g(u/w^{1/p})}
H_1\!\left(u/w^{1/p},D w^{(\delta-p)/p}\right).
$$

This converts an available full-photon bias scan into a prediction for reduced energy at one fixed bias when the window covers the thermal pulse. It uses the stipulated cooling model and the calibrated junction prefactor. In the paper's effective constant-duration hot-pulse approximation, the time factor $w^{-(\delta-p)/p}$ drops out of the integrated result if the duration is held fixed across doses. I compute both cases.

The cold-cooling equation for the full pulse also gives an analytic test at small weights. With $\delta>p$,

$$
H_w(u,\infty)=
\frac{g(u)}{K}u^{p-\delta}\,
\Gamma\!\left(\delta-p,\frac{u}{w^{1/p}T_1(0)}\right),
$$

where $\Gamma(s,x)=\int_x^\infty z^{s-1}e^{-z}\,dz$. For a fixed nonzero barrier the hazard vanishes faster than $w$ as $w\to0$. Lengthening the thermal pulse by a power of $w$ cannot offset the exponential dependence on inverse peak temperature. Dividing the heat among $n$ identical detectors therefore gives $nH_{1/n}\to0$ as $n$ grows. This limiting statement uses a zero-temperature bath and the specified cooling and activation laws. The real finite-temperature, few-detector prediction requires calibration at the actual reduced doses.

## A three-detector comparison

The repo's independent trigger model gives an additive cumulative hazard in the channel weight. The first-click probability by a matched deadline is therefore $1-e^{-H_1}$ for any partition of the weights, and the conditional winner has the usual squared-amplitude distribution. A balanced split can hide a failure of that mechanism because symmetric detectors give equal winner probabilities whenever a click occurs. The total probability, including trials without a click, distinguishes the models.

For independent fractional-heat triggers the balanced $n$-arm click probability is $1-\exp[-n H_{1/n}]$. At the illustrative 7 K barrier I interpolated the reconstructed dark-subtracted full-photon efficiencies at the shifted barriers $u/w^{1/p}$, used $H_1=-\log(1-\eta_1)$, and applied the bias prefactor ratio. Every shift in the table lies inside the archived scan. The paper's Figure 4 model uses a junction capacitance of 9 fF and resistance of 50 ohms. Here the critical current comes from the archived dark ramps at the selected gate setting.

| Equal arms | Heat-capacity power $p-1$ | Fixed-duration prediction | Cooling prediction |
| ---: | ---: | ---: | ---: |
| 1 | either | 0.675 | 0.675 |
| 2 | 1 | 0.204 | 0.366 |
| 2 | 2 | 0.681 | 0.763 |
| 3 | 1 | 0.004 | 0.011 |
| 3 | 2 | 0.261 | 0.354 |

The difference for three arms is large under both parameter choices. The $p=2$ prediction at three arms uses bins near the observed zero-response tail and is sensitive to sparse events. Resampling the dark and illuminated ramp histograms 2,000 times gives marginal percentile ranges of 0.597–0.761 for one arm and 0.254–0.452 for three arms at $p=3$ under the cooling model. A separate ±10% sensitivity check on the absorbed flux moves those point estimates to 0.614–0.750 and 0.326–0.386. These are model predictions with sampling sensitivity, not measured outcomes of a split-energy experiment. The checks do not account for model error, differences between detectors, or systematic variation in the linked thermal and electrical calibrations.

One control uses independently calibrated full, half and third heat doses and triggered bias gates. This measures the local dose law and the joint no-click probability for three independent copies. Calibrate dark survival separately. If dark and excess escape hazards add independently, the lit-to-dark survival ratio isolates the excess hazard without treating every click as a photon event. Record the first switch time and label and retain no-click trials.

A second control uses a single photon and three matched optical paths. Randomly send a whole photon to one path in one setting. In the other, send an equal coherent superposition and randomize the relative phases across the trials. The two preparations then have the same local density operator, so a local detector must give the same complete record distribution. A phase-insensitive fractional-deposition rule applied to each pure preparation predicts the one-arm value in the first setting and the three-arm value in the second. When matched and correctly calibrated, those different probabilities would contradict preparation equivalence. Whole-energy absorption followed by a thermal latch is consistent with that equivalence. The calculation locates a failure of deterministic fractional heating as an origin of Born-weight triggers. It leaves open what makes one quantum absorption branch actual.

Reproduce with [graphene_heat_race_check.py](graphene_heat_race_check.py), Python, NumPy and SciPy. Pass the ZIP from the [archived data](https://doi.org/10.5281/zenodo.18497494) as the positional argument. The checker verifies the archive digest, reads data files without running the archived MATLAB scripts, and checks the cold-cooling identity against direct quadrature.

