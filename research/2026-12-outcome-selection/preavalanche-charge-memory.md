# What can a photon deposit before the detector clicks?

A silicon avalanche diode can retain a physical trace of an optical pulse while avalanche gain is disabled. A later bias gate reads some of that trace as clicks. The delay and temperature data show that a single carrier lifetime cannot account for the observed response. An independent-release model makes different predictions for two late gates depending on whether there is one stored carrier or a Poisson number of carriers.

## Illuminate with the gain off, then read the stored charge

Lunghi et al. timed short pulses at 655 nm against an electrically gated reach-through silicon avalanche diode. At long positive delays the optical pulse had finished before the diode was armed for avalanche multiplication. Their remaining clicks in the delayed gates were attributed to optically generated carriers that can become trapped and later enter the multiplication region. The paper reports no avalanche at the time of the off-gate illumination. This differs from charge trapped by a prior avalanche. In a separate experiment, promptly quenching a real primary avalanche reduced that later afterpulsing by up to a factor of 12. Both processes can seed a late click. They deposit the carriers at different stages. [Delayed-gate data, Figs. 4 and 5](https://arxiv.org/pdf/1208.4205v1) · [Prompt-quench experiment](https://doi.org/10.1109/JLT.2014.2346736) · [NIST terminology for charge persistence and afterpulsing](https://doi.org/10.6028/NIST.IR.8486r1)

We extracted the red and black vector markers of the temperature scan in Fig. 5 and calibrated the axes from the decade ticks. The values below are medians of markers within 10% of the stated delay. The authors already subtracted the dark count rate. This scan used incident pulses with about \(10^5\) photons and a 10 kHz repetition rate.

| Nominal delay | Excess counts per second at \(20^\circ\mathrm C\) | Excess counts per second at \(-40^\circ\mathrm C\) |
| ---: | ---: | ---: |
| 100 ns | 130.24 | 204.05 |
| 200 ns | 30.84 | 113.02 |
| 400 ns | 8.03 | 62.18 |
| 1,000 ns | 1.53 | 26.40 |
| 2,000 ns | 1.33 | 12.60 |

At 1 µs the cold device retained about \(2.64\times10^{-3}\) excess clicks per optical pulse, compared with \(1.53\times10^{-4}\) at 20 °C. These are burst-conditioned click probabilities. The warm data there are close to the plotting floor, and the digitized data have no underlying shot-level uncertainty available in the source. Consider a single exponential plus an unknown nonnegative constant residual in the cold curve. The residual cannot exceed the measured rate near 2 µs. For any residual in that interval, the early slope between 100 and 200 ns gives an effective lifetime at most 167 ns, and the later slope between 400 and 1,000 ns gives a lifetime of at least 467 ns. Converting the plotted rates to no-click log probabilities leaves the intervals disjoint. This is a consistency check on the extracted markers, not a statistical confidence interval or identification of particular trap species.

In the lower-power Fig. 4 traces, we digitized the curves for nominal mean incident photon counts of 100 and 1,000, using the dotted dark-rate line and 10 kHz repetition rate. At 70 ns the effective late click contributions per incident photon are about \(1.30\times10^{-6}\) and \(1.17\times10^{-6}\). At 225 ns they are about \(3.82\times10^{-7}\) and \(4.09\times10^{-7}\). The \(100\) and \(1{,}000\) curves are roughly consistent with scaling by incident photon count at these settings. These values come from the raster plot, after subtracting the dark line on the no-click log scale. The 10-photon curve is close to background and supplies no precision check. This is a weak-coherent-pulse calibration. There is no heralded single-photon measurement here. [Published experimental procedure and curves](https://doi.org/10.1364/AO.51.008455)

## Make the pre-avalanche reservoir measurable

Consider independent traps populated by a short pulse with Poisson mean \(\mu\) incident photons. For one incident photon let the nonnegative measure \(\nu(d\lambda)\) describe the chance of writing an effective carrier with release rate \(\lambda\), including a constant probability of registration when that release occurs within an armed gate. Let \(I=[t,t+w]\) be the gate after illumination, and let \(d_I\) be its independently calibrated dark probability. Under exponential release unaffected by the gate, thinning the incident pulse gives

$$
K(t,w)=\int e^{-\lambda t}(1-e^{-\lambda w})\,\nu(d\lambda),\qquad
\frac{P_0(I)}{1-d_I}=\exp[-\mu K(t,w)].
$$

Here \(P_0(I)\) is the probability of no registered click. For fixed \(w\), the logarithmic decay rate \(-\partial_t\log K\) is the mean release rate among contributions to that late gate. Its derivative is the negative variance of those rates. The long-lived traps therefore contribute disproportionately at long delays. The shape check is falsifiable with more statistics, because any nonnegative passive rate mixture requires \(K\) to be decreasing and log convex. A gate that changes the charge release or a source other than independent exponential releases can violate the shape. The temperature scan indicates multiple timescales or another mechanism, beyond a one-lifetime response.

An armed window can itself drive carriers out or alter their ability to trigger a click. Vary the width and the ordering of two gates while keeping the initial pulse, the bias between gates, and the comparator calibration fixed. Under the passive release model \(K(t,w_1+w_2)=K(t,w_1)+K(t+w_1,w_2)\). More generally, for disjoint gates \(I,J\), the dark-corrected no-click probability in *both* gates equals the product of the two corresponding probabilities measured with each gate alone. This requires the independent Poisson-carrier preparation and equivalent gate response. Failure of this comparison can identify a breakdown of those assumptions. Both-null trials avoid an avalanche in the first gate seeding an afterpulse in the second, and the dark-only both-null probability needs its own calibration.

The same test distinguishes two independent click opportunities from a *single* stored carrier with no replacement. With one carrier and independently removed background, let \(p_I,p_J\) be its probabilities of triggering in the two disjoint windows. Each carrier releases at most once, so

$$
P_{00}^{\rm one}=1-p_I-p_J,\qquad
P_{00}^{\rm independent}=(1-p_I)(1-p_J),\qquad
P_{00}^{\rm independent}-P_{00}^{\rm one}=p_Ip_J.
$$

The models can match the individual gate statistics and differ on the joint null. In the historical device, extrapolating the plotted per-photon probabilities to a heralded single-photon input would put the difference around \(10^{-12}\) per trial. A single-carrier version needs a substantially more efficient trap and charge readout. A practical first test on the same diode is the Poisson-pulse width and split-gate comparison.

For a first-click model whose state includes only the current bias, the armed flag and the public click history, an earlier optical burst during a disabled gate leaves no way to predict the later excess. The experiment supplies a concrete missing physical variable, the carrier reservoir populated during absorption, with timing set by release, bias and avalanche gain. The observations establish a trace before the click and a mechanism for moving the registration time. Deciding whether an individual outcome was already fixed when that trace was written would require a phase-sensitive test of the carrier alternatives. These intensity and count measurements do not supply that test.

Run `python research/2026-12-outcome-selection/preavalanche_charge_check.py` with PyMuPDF, Pillow and NumPy. It verifies the source PDF, recovers the plotted points and traces, and checks the gate predictions. A local copy of the source PDF can be passed as an optional argument.
