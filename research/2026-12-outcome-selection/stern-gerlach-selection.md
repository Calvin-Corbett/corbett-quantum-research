# Can spatial separation make a Stern–Gerlach outcome final?

An atom's two spin paths can form separate wave packets and later interfere. In a published Stern–Gerlach interferometer, the fixed-geometry phase scan at a maximum separation of **1.31 μm** gives **0.475 raw population contrast** on refitting the plotted points. An irreversible choice on every measured atom before that separation would erase the phase dependence. A calibrated acceleration bound turns the same measured fringe into a bound on a slower, probabilistic choice during continuous transport. [Margalit et al., Fig. 6A and Methods](https://doi.org/10.1126/sciadv.abg2879).

## What was recovered

I read all seven green markers in Fig. 6A and the ten population points in its inset directly from the vector paths of the publisher's PDF. The inset is connected to the marker at 1.310 μm and normalized contrast 0.609. The inset points are at successive phases from 0° through 360°. The fit used an offset and fixed-frequency sine and cosine terms. Twice the fitted amplitude is 0.4745, with a population residual RMS of 0.0393. Weighting by the inverse square of the plotted error-bar half-width gives 0.5316. This is a sensitivity check on the published plotted points. The underlying shot counts and their covariances are unavailable. I use the smaller, unweighted raw contrast throughout the Fig. 6A rate calculation. The normalized contrast uses a separate Ramsey baseline. [Publisher PDF, Fig. 6A](https://pure.rug.nl/ws/portalfiles/portal/578666435/sciadv.abg2879.pdf).

| Maximum separation (μm) | Ramsey-normalized contrast |
|---:|---:|
| 0.212 | 0.958 |
| 0.428 | 0.858 |
| 0.641 | 0.699 |
| 0.903 | 0.726 |
| 1.310 | 0.609 |
| 1.703 | 0.321 |
| 1.970 | 0.080 |

The final RF phase was varied while the magnetic-gradient sequence was held fixed for the inset. The earlier spin flips permute the two arms, and the magnetic force moves the arms without restoring a lost relative phase. The final spin populations therefore test phase retained across separation and recombination. If a fraction $f$ of the measured ensemble underwent an exact, inaccessible path declaration, its contribution to the first phase harmonic is zero. The remaining fraction can contribute at most its full weight. Thus $f\le 1-C$, giving about 53% at the unweighted central contrast. The experiment rules out a compulsory choice in every measured atom on reaching 1.31 μm in this sequence. It does not calibrate the path assignment accuracy of an actual image taken at that turn. The final absorption image is taken after the phase analysis.

The paper gives a separate full-loop contrast of $0.48\pm0.05$ at two free-drift segments of 450 μs in Fig. 5. At 350 μs per segment it reports the split-and-stop fringe amplitude at 16% of its original value, with strong recovery on the full loop. The two results use different sequences and contrast estimates and are kept separate below. The absolute contrast also leaves room for technical losses. The authors report that their wave-packet calculations underpredict the observed loss. [Fig. 5 and Discussion](https://doi.org/10.1126/sciadv.abg2879).

The other published Stern–Gerlach test by Jayaseelan et al. derives a statistical arrow of time from forward absorption images and a model of the inverted measurement. Its suggested physical reversal uses a slit and a second spin measurement. The phase image in its Supplementary Fig. 1 compares Raman preparations on separately imaged clouds. The coherence-checking Raman pulses precede the spin-position readout, so that image does not establish phase recovery after the destructive record. [Arrow-of-time experiment, Eqs. 3–5 and Supplementary Notes 1–2](https://doi.org/10.1038/s41467-021-22094-3) · [Source archive](https://doi.org/10.5281/zenodo.4524924).

## A continuous-time bound from the turning point

Let $d(t)$ be the calibrated separation on the achieved path, with internal maximum $D=d(t_\ast)$ and $\dot d(t_\ast)=0$. Suppose the relative acceleration is bounded in magnitude by $A$ and the initial and final separation lie below the separation threshold $s$. The bound can use a piecewise-constant acceleration, as long as the relative velocity stays continuous. Integrating the acceleration twice gives

$$
d(t_\ast+u)\ge D-\frac{A u^2}{2}.
$$

The time above $s$ is therefore at least $\tau_s=2\sqrt{2(D-s)/A}$ for $0\le s<D$. The endpoint conditions guarantee that this entire interval lies inside the trip. The same argument gives a lower bound on the integrated hazard for any nonnegative nondecreasing rate $\lambda(d)$:

$$
H = \int \lambda(d(t))\,dt
\ \ge\ \sqrt{\frac{2}{A}}\int_0^D \frac{\lambda(z)}{\sqrt{D-z}}\,dz.
$$

The integral uses the parabolic envelope around the turn and requires recombination at zero separation for the lower limit shown. It also holds for a rate with a jump, such as a constant hazard that starts at a fixed threshold. A cap on acceleration near the turn is essential, since an instantaneous momentum change would evade the exposure bound.

Consider a Poisson process whose events make the two paths irreversibly incoherent, with this same rate on the calibrated path. If atoms are retained independently of selection and later dynamics cannot recreate the relative phase, then $C\le e^{-H}$. Technical contrast loss can lower $C$ further and makes the resulting upper bound conservative at a specified measured $C$. For a nondecreasing hazard, $H\ge \lambda(s)\tau_s$. This bounds a broad class of physical rules triggered by separation, without assigning the observed loss to such a rule.

| Separation threshold $s$ (μm) | Minimum exposure (μs) | Central ceiling on $\lambda(s)$ (per second) |
|---:|---:|---:|
| 0.50 | 49.54 | 15,047 |
| 0.75 | 41.19 | 18,096 |
| 1.00 | 30.65 | 24,320 |
| 1.20 | 18.26 | 40,813 |

These values use the Fig. 6A inset and take the largest reported acceleration setting, 2,641 m/s², as the upper bound on the *actual full trajectory's* relative acceleration. Neither that instantaneous cap nor a bound on loss conditioned on selection is directly confirmed by the plot. The table is a conditional translation of central plotted values and has no confidence-level interpretation. Microscopic rates depending on individual atom coordinates would require averaging over their trajectories.

Fig. 5 also supplies a more specific check. With the Methods' symmetric nominal force waveform, $a=367$ m/s² and outer kick time 5.4 μs imply a speed of 1.98 mm/s and a maximum separation of 0.903 μm. The two drifts and the turning pulses give 412 μs above 0.50 μm, implying a central rate ceiling of 1,783 per second from the separately reported $C=0.48$. Substituting 306 to 428 m/s², the endpoints of the authors' quoted acceleration uncertainty, gives 311 to 484 μs and 2,360 to 1,518 per second at the same contrast. This tighter check requires the nominal symmetric waveform on the return, including equal impulse magnitudes. Fig. 5 optimized pulse lengths in practice, so those exposure estimates are model-dependent. [Fig. 5 caption and Methods, calculation of spatial coherence length](https://doi.org/10.1126/sciadv.abg2879).

## Change the record while keeping the paths fixed

The missing control is what happens when a separate device physically copies the path label during the split. At the turning point, hold the paths at the same separation and randomize the strength of a path-sensitive optical probe. Use the same magnetic transport and RF phase analyzer in all arms. Include idle probe pulses and no-gradient Ramsey controls, and measure atom loss by preparation and probe setting. On basis-prepared atoms, calibrate the distribution $p_i(r)$ of the **entire** outgoing optical record for each path. Check that the probe preserves the path labels and that neither basis preparation generates a phase fringe. On superposed atoms, keep those records and scan the final RF phase. Count flagged atom losses in the contrast's original-trial denominator for this comparison.

For a balanced input, the maximum contrast consistent with the retained record is

$$
C_{\rm out}\le B,\qquad B=\int \sqrt{p_0(r)p_1(r)}\,dr.
$$

For each $r$, positivity bounds the off-diagonal amplitude by $\sqrt{p_0(r)p_1(r)}/2$. Summing over the records gives the ceiling even if the analyzer corrects a known phase on each record. A single diagonal Kraus operator with the calibrated amplitudes saturates the bound in the ideal apparatus. An exact escaped path record has disjoint distributions and gives $B=0$. Changing $B$ at fixed $d(t)$ tests whether loss follows physical record formation. Changing hold time at fixed $B$ tests for extra loss intrinsic to separation. Additional technical losses require independent calibration before a residual can be attributed to a new process. In the unprobed full-loop data, a compulsory declaration at 1.31 μm is already excluded for the detected ensemble under the stated transport assumptions.

## Reproduce

With Python, PyMuPDF, NumPy and SciPy installed, run the following on the cited publisher PDF. The verifier checks 64 exposure bounds and 192 integrated examples using parabolic and rest-to-rest trajectories. The source figure is read from vector paths. No atom-by-atom shots were reconstructed.

```text
python stern-gerlach-selection.py sciadv.abg2879.pdf
```
