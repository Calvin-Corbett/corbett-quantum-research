# How much of a nanowire timestamp identifies the start of the pulse?

At a fixed photon count rate of about 10 million per second, a published nanowire experiment changed its readout circuit time constant and measured single-photon timing widths ranging from about 140 ps to 38 ps. The pre-event baseline broadened too. I recovered both series from the figure. Their endpoint ratios show that a single fixed voltage-to-time slope with an unchanged independent residual jitter cannot explain both widths. A separate analysis of archived waveforms shows why extracting the pulse start from the rising edge alone is ill-conditioned when the baseline and amplitude are free. [Stochastic baseline experiment, Fig. 5](https://arxiv.org/abs/2605.14316), [independent waveform archive](https://doi.org/10.5281/zenodo.10600595).

## A readout circuit can change the time stamp substantially

The baseline experiment varied external coupling capacitance while holding the nominal count rate, laser repetition rate and nanowire bias fixed. The authors fitted a Gaussian component to the single-photon peak of the arrival histogram. Its plotted width is a fitted full width at half maximum (FWHM). I read the five marker centers from the two panels of Fig. 5.

| Circuit time constant (ns) | Baseline RMS (mV) | Fitted single-photon FWHM (ps) |
| ---: | ---: | ---: |
| 96.5 | 2.604 | 140.14 |
| 188.8 | 2.108 | 90.79 |
| 330.7 | 1.808 | 64.26 |
| 698.9 | 1.359 | 41.53 |
| 830.8 | 1.239 | 37.89 |

A fixed voltage discriminator converts a small baseline offset $\delta B$ to a crossing shift $-\delta B/S$, where $S$ is the calibrated voltage slope at that crossing. In the restricted model where this term is independent of a common residual Gaussian width $J_0$, the total fitted width $J$ is

$$
J^2=J_0^2+(2\sqrt{2\ln2}\,\sigma_B/S)^2.
$$

The endpoint FWHM ratio is 3.698, above the baseline ratio of 2.101. If $S$ were common, adding the same $J_0^2$ would move the FWHM ratio closer to one. If $J_0$ is common while $S$ is allowed to vary, then

$$
\frac{S_{\rm long}}{S_{\rm short}}=
\frac{\sigma_{B,\rm long}}{\sigma_{B,\rm short}}
\sqrt{\frac{J_{\rm short}^2-J_0^2}{J_{\rm long}^2-J_0^2}}
\ \ge\ 1.76 .
$$

The estimate uses figure centers and the Gaussian-independent-jitter model. A change in slope, correlations, or other readout changes can account for the extra width. This calculation narrows the calibration needed to attribute a width to baseline noise. The source measurements demonstrate that changing the electrical chain changes the detector's recorded timing distribution. [Fig. 5 and the fitted peak definition](https://arxiv.org/abs/2605.14316).

## A leading edge can carry an exact ambiguity

Let $V(t)=B+A P(t-t_0)$ be a calibrated pulse template $P$ with trial-specific baseline $B$, amplitude $A>0$, and start parameter $t_0$. For a fixed threshold $q_i$, first-order changes obey

$$
S_i\,\delta t_i=S_i\,\delta t_0-\delta B-P(t_i-t_0)\delta A,\qquad
S_i=A P'(t_i-t_0).
$$

Three or more thresholds can solve for the three changes only if their columns $S_i,1,P(t_i-t_0)$ are linearly independent. Factors that move all threshold times together and factors that change the shape are distinguishable only with that rank condition and a calibrated slope.

For the exponential rise $P(u)=1-e^{-u/\tau}$, every observed voltage after onset is

$$
V(t)=B+A-Ae^{t_0/\tau}e^{-t/\tau}.
$$

Changing $t_0$ to $t_0+\delta$, $A$ to $Ae^{-\delta/\tau}$, and $B$ to $B+A-Ae^{-\delta/\tau}$ leaves the entire overlapping leading-edge segment unchanged. Adding more thresholds inside that segment supplies no new constraint. In a locally linear rise, a constant offset is likewise indistinguishable from a start-time shift. Earlier baseline samples, the peak, a calibrated curvature outside the degenerate window, or an independent sensor can break the ambiguity.

## The archive quantifies the near-degeneracy of a real leading edge

I used the earlier set of 44 randomized acquisition blocks from the public 128 GSa/s nanowire waveform archive. The same pulse-picker and empty-shot cuts leave 2,992 aligned pulses. In each block the template is the median baseline-subtracted and peak-normalized voltage, aligned to each waveform's 50% crossing and smoothed on a 5 ps grid. That alignment is a reference for the shape calculation. It supplies no absorption timestamp, and the nominal powers do not label an individual pulse's photon number. [Archive](https://doi.org/10.5281/zenodo.10600595) and [sampling and preprocessing](nanowire-waveform-growth.md).

The template's start-time derivative is proportional to $P'$ and its baseline and gain derivatives are proportional to $1,P$. With a white voltage-error model and fixed shape, the fraction of local timing information remaining after fitting both nuisance terms is

$$
\mathcal I_{\rm rel}=
\frac{\|(I-\Pi_{1,P})P'\|^2}{\|P'\|^2}.
$$

Here $\Pi_{1,P}$ is least-squares projection on the two fitted shapes, over the specified voltage segment of the median template. This follows by minimizing over baseline and gain in the local likelihood. These ratios are conditioning diagnostics. The actual waveform noise after smoothing is correlated. A rate or confidence interval would require independent noise-covariance and pulse-shape calibration.

| Nominal incident photons | Free baseline and gain, 40–60% | Free baseline and gain, 20–80% | Free baseline and gain, 10–90% | Fixed baseline, 20–80% | Fixed gain, 20–80% |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0.5 | 0.0179% | 0.8139% | 4.0021% | 19.2735% | 2.1237% |
| 1 | 0.0282% | 0.8442% | 4.0796% | 19.0806% | 2.0691% |
| 2 | 0.0126% | 0.5993% | 3.2985% | 19.5331% | 2.0781% |
| 5 | 0.0067% | 0.4372% | 2.5578% | 19.7912% | 2.1433% |

Each value is a median across 11 block templates. The 20–80% edge retains less than 1% of its ideal local timing information when both terms are free. Calibrating the baseline independently recovers more of this timing information than calibrating amplitude alone for these templates. The two figures come from different experiments. The archive's shape measurements are not measurements of $S_{\rm long}/S_{\rm short}$ for the other detector's circuit settings.

## Test whether a proposed start survives a change in detector readout

Record the baseline before the event and use a separately calibrated reference for gain or end-to-end shape. Digitize the same analog pulse at multiple thresholds; calibrate their local slopes under each readout setting. If feasible, inject a small randomized offset **downstream** of the detector through an isolated port to measure the predicted effect $-\delta B/S_i$ at each threshold. Verify that the injection cannot change the detector current. Compare timing distributions after conditioning on the offset, and in a separate calibration vary the downstream memory circuit while independently holding the detector operating point fixed. Changing thresholds only in software provides a same-pulse control.

This distinguishes the recorded time from contributions of the electrical chain. Even a calibrated common start of an electrical waveform is still a physical milestone in the detector, rather than a direct measurement of an earlier quantum selection time. Connecting it to a source claim requires an independent probe of the proposed energy-transfer or state-selection event.

## Reproduce

Use the published waveform prefix cache from the earlier script and the baseline preprint PDF.


```text
python nanowire-onset-identifiability.py 2605.14316.pdf nanowire-waveform-cache
```

The script uses PyMuPDF, Pillow, NumPy and SciPy. It reads the two panels of Fig. 5, processes the 44 cached acquisition prefixes, and checks the threshold equations on 500 synthetic pulse examples.
