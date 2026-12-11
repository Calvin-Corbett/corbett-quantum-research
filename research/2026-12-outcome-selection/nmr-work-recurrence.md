# An exact work recurrence measures phase loss without fitting work peaks

Reconstruction of ten published NMR traces gives a median attenuation rate of $2.074\,\mathrm{s}^{-1}$ for the forward sequence and $7.054\,\mathrm{s}^{-1}$ for the reverse sequence on the displayed time axis. The paper reports a roughly fourfold difference and attributes the fitted decay chiefly to magnetic field inhomogeneity. The two directions give a concrete control problem for the proposed independent outcome-selection clock. A calculable phase recurrence provides a way to test such a clock with a finite-energy spectrum and a separate calibration of the apparatus. A second ambiguity persists even after calibration. Random, unrecorded phase flips can reproduce the same signal as irreversible selection.

## Readback of the NMR experiment

Batalhão et al. encode the work of a driven $^{13}\mathrm{C}$ spin in the transverse magnetization of a $^{1}\mathrm{H}$ probe. The four work lines have nominal $W/h=\{-3.5,-1.5,1.5,3.5\}\,\mathrm{kHz}$. The paper compares forward and reverse probabilities at those lines. Appendix F fits an exponential envelope to ten time traces, with five initial spin temperatures in each direction. It reports approximately four times the decay rate in the reverse direction and finds the fitted rate independent of spin temperature. It also attributes the widths seen in the reconstructed work spectra to finite Fourier resolution. [Article](https://doi.org/10.1103/PhysRevLett.113.140601), [arXiv v2, Figs. 3, 7, 8 and Appendix F](https://arxiv.org/abs/1308.3241v2).

I digitized the blue magnetization markers in the native Fig. 7 and Fig. 8 images. The real component was fitted independently in each panel to an offset plus a damped sum of two sinusoids, with free phases and frequencies. Rates refer to the physical time plotted on the figure's axis, which is the duration of the shorter coupling interval.

| Panel row from top | Forward markers | Forward rate ($\mathrm{s}^{-1}$) | Reverse markers | Reverse rate ($\mathrm{s}^{-1}$) |
| --- | ---: | ---: | ---: | ---: |
| 1 | 338 | 1.890 | 347 | 6.815 |
| 2 | 344 | 2.329 | 323 | 6.930 |
| 3 | 350 | 2.021 | 325 | 7.123 |
| 4 | 357 | 2.074 | 348 | 7.054 |
| 5 | 357 | 2.312 | 352 | 7.079 |

Changing the pixel estimate of the last marker's radius by two pixels in either direction gives reverse-to-forward median ratios from 3.233 to 3.403. This is a digitization sensitivity check. The original experiment fitted the complex magnetization. These fits use the real component, replace the original measurements with figure pixels, and do not give a statistical confidence interval for the physical rates. The magnitude asymmetry reproduces the direction of the authors' result. Whole-sequence elapsed times and the noise exposures for both protocols would have to be calibrated before using these rates to constrain a physical selection clock.

## The ideal recurrence and a bound that survives imperfect lines

Write $\nu=W/h$ and $\chi_0(u)=\mathbb E[e^{2\pi i\nu u}]$. For work on a lattice $\nu_0+n\Delta\nu$, each work phase agrees at $u_m=m/\Delta\nu$. Consequently

$$
\chi_0(u_m)=e^{2\pi i\nu_0 u_m},
\qquad |\chi_0(u_m)|=1.
$$

Temperature, quench transition probabilities and work-line weights drop out. The four NMR work lines give $\Delta\nu=1\,\mathrm{kHz}$ and phase $(-1)^m$ at $u_m=m\,\mathrm{ms}$. The Fourier-conjugate setting $u_m$ differs from the plotted physical duration. The digitized frequencies near $0.161$ and $0.376$ cycles per plotted millisecond imply nominal recurrences roughly every $9.3$ plotted milliseconds. An experiment should obtain the timing and work lattice from independent calibrations.

Suppose the probability outside the calibrated lines is at most $\epsilon$, and each in-line frequency is within $\delta$ of its lattice value. For $2\pi\delta |u_m| \le \pi/2$, the real part after removing the common phase is at least $(1-\epsilon)\cos(2\pi\delta u_m)-\epsilon$. The in-line phasors lie within the corresponding arc and each leaked phasor can contribute as little as $-1$. Thus

$$
B_-\le|\chi_0(u_m)|\le 1,\qquad
B_-=\max\{0,(1-\epsilon)\cos(2\pi\delta u_m)-\epsilon\}.
$$

A timing error $|\eta|$ in $u_m$ can be included by replacing the arc half-angle with $2\pi[\delta|u_m+\eta|+M|\eta|]$, where $M$ bounds the in-line lattice frequencies relative to the phase reference $\nu_0$. The leakage term still applies.

Consider the specific hypothesis that a selection process independently multiplies the signal by $e^{-\gamma T}$ during a known active physical interval $T$. For direction $j$, let $D_j$ be the independently measured complex apparatus transfer for a matched sequence at that recurrence. With $R_j=|\chi^{\rm obs}_j|/|D_j|>0$ and the multiplicative model, $R_j=|\chi_{0,j}|e^{-\gamma T_j}$. For $R_j\le1$,

$$
\max\!\left(0,\frac{\log(B_-/R_j)}{T_j}\right)
\le\gamma\le-\frac{\log R_j}{T_j}.
$$

The lower endpoint is zero if $B_-=0$. For an interval estimate $R_j\in[R_-,R_+]$, use its upper endpoint for the lower rate bound and its lower endpoint for the upper rate bound. The predicted common rate has to lie in the intersection over both directions and all recurrences. For illustration, with $u=7\,\mathrm{ms}$, $\delta=1\,\mathrm{Hz}$, $\epsilon=0.002$, $T=65\,\mathrm{ms}$, and $R$ between $0.978$ and $0.982$, the bound is $0.203$ to $0.342\,\mathrm{s}^{-1}$. These values are design inputs. The NMR publication supplies neither the matched transfer nor the independent line tolerance for this bound.

## What would identify a physical process?

First test whether ordinary field noise accounts for the missing phase. Interleave each active sequence with a matched reference calibrated for its own pulse order and noise exposure. Independently change the refocusing of the probe while holding the elapsed time fixed and keeping the encoded work recurrence. For a static angular detuning $b$, a probe sensitivity $y(t)=\pm1$ gives the ordinary transfer $\mathbb E[e^{ib\int y\,dt}]$. Balancing $\int y\,dt$ cancels loss from that source for any detuning distribution. The specified independent selection factor depends on $T$ and survives a change that only reverses the sign of probe detuning. The work recurrence must be calibrated again after changing the pulse sequence. A clock that acts equally in the active and reference sequences cancels from this ratio.

An excess loss by itself leaves an exact ambiguity. For two outcomes let $P_+$ and $P_-$ be the projectors, $Z=P_+-P_-$, and $\Delta(\rho)=P_+\rho P_++P_-\rho P_-$. Ignoring the hypothetical selection record, an independent Poisson clock of rate $\gamma$ gives

$$
\mathcal E_T(\rho)=e^{-\gamma T}\rho+(1-e^{-\gamma T})\Delta(\rho).
$$

A physical random phase flip $Z$ at rate $\gamma/2$ gives the same channel for every input, including a probe entangled with an external reference. The probability of an odd number of flips is $(1-e^{-\gamma T})/2$, and $\Delta(\rho)=(\rho+Z\rho Z)/2$. Even phase flips specific to the active part of the sequence can produce an excess calibrated recurrence loss. The recurrence measures the extra phase-loss rate. Identifying what selects an outcome requires an independently accessible physical effect of an individual event or recovery by reading out and reversing the candidate noise. A recoverable phase rules out exact selection on that recovered part of the ensemble.

## Reproduce

Pass the arXiv v2 PDF to the verifier.

```text
python nmr-work-recurrence.py 1308.3241v2.pdf
```

The verifier uses PyMuPDF, Pillow, NumPy and SciPy. It extracts the embedded figures and fits all ten real traces with three marker-edge settings. It also checks the recurrence and rate bounds on 500 synthetic spectra that vary line weights, detuning, timing, leakage, loss rate and readout transfer, and verifies the phase-flip channel identity for 500 two-qubit states.
