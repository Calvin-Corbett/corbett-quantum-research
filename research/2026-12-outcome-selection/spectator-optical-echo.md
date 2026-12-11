# Can an optical readout's disturbance be refocused?

In a diamond device, the electronic spin used for optical readout also shifts the energy of a nearby nuclear-spin memory. If the electron changes spin during readout, the memory acquires an uncertain phase. This gives an ordinary physical source of measurement disturbance. A rapid sign reversal of that coupling can bound the disturbance from finite spin-flip histories while leaving a hypothetical complete projection of the memory basis detectable.

## Locate the disturbance in the experiment

Loenen et al. use an NV electronic spin and nearby carbon nuclear spins. During an emulated remote-entanglement sequence, stochastic electronic spin evolution shifts the nuclear frequencies through the hyperfine coupling. The apparatus can learn about the accumulated memory phase by optically reading spectator spins, or it can use the spectators coherently to control a phase correction. In the optical version the electron is driven until the first detected photon or a 98 µs timeout. The 100 pW single-shot calibration has a bright detection probability of 0.8843 and a dark no-click probability of 0.9655 at the timeout. These values calibrate the final report rather than resolving the electron's spin history throughout a trial. [Experiment and supplemental optical calibration](https://doi.org/10.1103/zgm8-6b8l) · [Public figure data and code](https://doi.org/10.4121/3929b39b-06e7-45c3-967a-6801e2ea3ae1.v1)

We recomputed the contrast in Supplementary Figure 3 from the authors' numeric files. For this comparison both spectators are prepared and there are zero emulated link attempts. The readouts of the spectators are varied before the final memory readout. The archive stores \(2F-1\) and its listed uncertainty.

| Spectators read | Memory signal \(2F-1\) | Relative reduction from no spectator readout |
| --- | ---: | ---: |
| None | \(0.9383\pm0.0132\) | |
| One | \(0.8307\pm0.0234\) | 11.47% |
| Two | \(0.7573\pm0.0380\) | 19.30% |

The reduction localizes disturbance to the spectator readout operations, including the optical exposure, controlled gates and conditional corrections in those operations. It does not isolate their separate contributions. The data use an NV-center emulator, with no remote Bell link established by these trials. [Supplementary Note V](https://arxiv.org/html/2505.05582v1)

In the gate-based experiment after 30 emulated attempts, we independently computed \(\sqrt{\langle X\rangle^2+\langle Y\rangle^2}\) from the measured axes, excluding the \(Z\) component of the authors' plotted Bloch vector length. It is 0.445 at the shortest wait of 0.250 µs, 0.521 at 9.627 µs, and 0.141 at 28.382 µs. The waiting gate changes phase conditioned on the electron and uses no optical spectator readout before the correction. A completely \(Z\)-projected memory has zero off-diagonal block even when its full correlations with the electron and spectators are included. For an ideal phase-only correction, the blocks \(B_0,B_1\) in \(U=|0\rangle\langle0|\otimes B_0+|1\rangle\langle1|\otimes B_1\) send that zero block to zero. Thus the 0.521 point would require at least 52.1% of accepted trials to have avoided a complete \(Z\) projection before correction, assuming phase-only operations on the memory before tomography. This is a point-estimate witness with a bound of one on the transverse signal of each surviving trial. It does not assign the measured optical loss to that projection. The gate and the optical controls are separate runs. [Figure 3 and its numeric data](https://github.com/sjoerdloenen/Spectator_Qubit_Figure_Data/blob/95ae9a22efb89243f72f20b7d467b192a0c6f611/Fig_03/00_Gate_Based_FullFigure.ipynb)

## A phase reversal separates finite spin flips from an erased phase

In the longitudinal approximation, remove the calibrated memory precession and write \(s(t)\in\{0,1\}\) for the electron spin state during readout. The memory frequency shift is \(A_\parallel s(t)\), with \(A_\parallel=24.4\) kHz for the C0 memory in the main sequence. Alternate the sign \(y(t)=+1,-1,\ldots\) of the memory's \(Z\) coupling by ideal memory \(\pi\) pulses separated by \(\Delta\), and keep track of the final pulse parity. The remaining unknown phase is

$$
\phi_\Delta=2\pi A_\parallel\int_0^T y(t)s(t)\,dt.
$$

The primitive of \(y\) stays between \(0\) and \(\Delta\). The signed exposure on any interval of constant electron spin is therefore at most \(\Delta\) in magnitude, including a partial interval at a first-click stop. If the electron flips \(M\) times, then

$$
|\phi_\Delta|\le2\pi |A_\parallel|\Delta(M+1).
$$

This is a per-trial bound. It uses neither an exponential waiting time nor independent spin intervals.

Now add a hypothesized complete irreversible projection in the memory \(Z\) basis with indicator \(J\) and probability \(q\). A memory \(\pi\) pulse swaps \(Z\) eigenstates. Averaging the two projected branches commutes with that swap. Under a phase-only model with the same initial memory coherence on every trial, the phase signal relative to the preparation is \(W_\Delta=\mathbb E[(1-J)e^{i\phi_\Delta}]\). Since \(1-\cos x\le x^2/2\),

$$
1-q-\frac{(2\pi A_\parallel\Delta)^2}{2}\,\mathbb E[(M+1)^2]
\le \Re W_\Delta \le 1-q .
$$

The inequality allows \(J\) and the electron's spin trajectory to be correlated. If a calibrated fixed illumination gives a uniform upper bound on the conditional flip intensity, and the duration is capped, the flip count is dominated by a Poisson count with mean \(\mu_{\max}\) equal to the intensity bound times the duration cap. Then \(\mathbb E[(M+1)^2]\le 1+3\mu_{\max}+\mu_{\max}^2\). Illustratively, \(\Delta=1\) µs and \(\mu_{\max}=1\) would bound the ordinary longitudinal disturbance by 5.88%, and halving \(\Delta\) reduces that ceiling to 1.47%. The published optical click probabilities do not determine \(\mu_{\max}\). These numbers are design scales for the proposed test.

If the single-memory pulses cannot be driven that fast, the C0 and C2 spins can encode the two alternatives as \(|01\rangle\) and \(|10\rangle\). An electron flip changes their relative frequency by \(24.4-20.6=3.8\) kHz in the longitudinal approximation. Simultaneous inversions on both spins swap the encoded alternatives, and the phase-noise bound uses 3.8 kHz in place of 24.4 kHz. This permits roughly 6.4 times greater pulse spacing at the same bound. A sharp \(Z\) choice on either physical spin would still erase the encoded phase because the two alternatives differ on both spins. As a calibration on the same pair, the \(|00\rangle,|11\rangle\) encoding sees the sum, 45.0 kHz. The two encodings test different responses to the same telegraph disturbance whenever the other error budgets can be matched.

## Measure the residual against the actual click

Repeat the zero-attempt experiment with the same prepared memory and the same optical exposure in every arm. Interleave the sign reversals with matched reference sequences and retain the first-click timestamp and no-click outcomes. For the primary comparison, use a fixed exposure independent of the recorded photon so a change in click timing cannot itself shorten the optical disturbance. Independently calibrate the electron spin flips during illumination, pulse errors and optical cross-talk. Check that sign inversions do not substantially alter the electron flip and click statistics. Transverse hyperfine terms and fast unresolved phase noise are outside the longitudinal bound and require their own controls. The refocused observable is the signed phase coherence in the calibrated rotating frame, not a length that could hide a phase reversal.

One can apply the same inequality within each observed click class using that class's conditional flip moment and identically prepared reference. In the limit of successful phase reversal, a model that projects the memory only at a registered click predicts a contrast loss in clicked trials and zero such loss on no-click trials. Ordinary unregistered electron flips can disturb both classes before refocusing. Interpreting a remaining deficit as a new process requires accounting for the independently calibrated residual noise and validating that the pulse interventions preserve the proposed projection rate. This experiment tests a sharp choice that would erase the *memory's* phase during the optical readout. A choice confined to the illuminated electron can coexist with a recoverable memory phase.

Run `python research/2026-12-outcome-selection/spectator_optical_echo_check.py` with NumPy 2. The verifier reads the author's pinned numeric archive, reproduces the quoted contrasts and verifies the interval bound with variable stopping times and correlated trial erasures.
