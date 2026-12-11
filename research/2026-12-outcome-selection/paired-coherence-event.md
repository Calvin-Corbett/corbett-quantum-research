# Can pair coherence distinguish a single physical event from phase noise?

A [cavity experiment with an observed ancilla record](ancilla-trigger-coherence.md) tests the further possibility of restoring phase by using a physical excitation history.

Two single-spin fringes and two Bell-state fringes give a test that cancels any Gaussian phase covariance, regardless of how strongly the two spins share the noise. In a Gaussian model plus a shared sharp event, the test has a fixed positive sign. I refit the archived silicon spin experiment, and the difference has the **opposite sign** when the separate published single-spin calibrations are used. The authors already reported a mismatch between their single- and two-spin calibrations. This analysis shows that adding a shared sharp event of the proposed kind cannot reconcile them under a common noise model. A matched four-coherence run is needed for an experimental bound on its rate. [Boter et al., *Physical Review B* (2020)](https://doi.org/10.1103/PhysRevB.101.235133) · [Raw Ramsey shots and analysis](https://doi.org/10.5281/zenodo.3835990)

## A check on the physical noise process

Let \(L=-\log C\), with \(C\) the coherence magnitude relative to its own zero-delay value. The two single-spin coherences probe phase vectors \((1,0)\) and \((0,1)\). The Bell coherences \(00\leftrightarrow11\) and \(01\leftrightarrow10\) probe \((1,1)\) and \((1,-1)\). Write their four log losses as \(L_1,L_2,L_+,L_-\). If the two phases have a joint Gaussian distribution with any mean and covariance, each log loss is one half the corresponding quadratic form. The covariance cancels in

$$
\mathcal A=2(L_1+L_2)-L_+-L_-.
$$

Gaussian noise gives \(\mathcal A=0\), even for unequal rates and for time-correlated Gaussian noise after the same filter sequence. In addition, consider a Poisson process whose event reads the **total** occupation of both spins and deletes coherence between different occupations. With integrated hazard \(J\), it multiplies each of the two singles and the parallel Bell coherence by \(e^{-J}\). The antiparallel coherence shares one occupation and survives. The combined Gaussian and sharp-event model gives \(\mathcal A=3J\). A sharp event resolving the full two-spin configuration instead contributes \(2J\), since it also deletes the antiparallel coherence. These coefficients apply to an event that is independent of the Gaussian phase statistics and common to the settings.

The sign test extends to arbitrary common phase increments from independent Poisson kicks. For an event applying phases \(\phi_1,\phi_2\), the contribution to \(\mathcal A\) per unit event probability is exactly

$$
2(1-\cos\phi_1)(1-\cos\phi_2)\ge 0.
$$

This follows from the real part of the Poisson characteristic exponent. Kicks acting on just one spin give zero. A negative value can arise from other physics such as a non-Gaussian phase distribution without independent increments, or from different effective conditions in the four calibrations. It cannot be modeled as a nonnegative rate of these shared sharp events added to Gaussian noise. The identity does not place a sign restriction on general non-Gaussian processes. [Gaussian Bell-decay model and experimental calibration discussion](https://arxiv.org/abs/1906.02731)

## What the published spin data say

I recounted **4,080,000** binary joint readouts from 17 Ramsey traces in the published archive. I used the authors' timing rows and final readout-calibration points and fit the \(00\) fringes as independently weighted sinusoidal Gaussians. The corrected parallel and antiparallel mean coherence times were **0.38651 µs** and **0.51302 µs**, close to the paper's 0.387 and 0.513 µs. I used the published Gaussian single-spin times of 0.97 and 0.59 µs. The archive includes the Bell shots and the separately reported single-spin calibration parameters. It does not supply four interleaved shot records under a common preparation and readout sequence. [Raw data and authors' calibration script](https://zenodo.org/records/3835990)

| Inputs to the check | \(\mathcal A\) at 0.30 µs |
|:---|---:|
| Published central parameters | −0.23451 |
| Refit Bell fringes with readout correction | −0.23600 |
| Refit Bell fringes without readout correction | −0.13816 |
| Readout-corrected Bell traces in the archive's first group | −0.27522 |
| Readout-corrected Bell traces in the archive's second group | −0.19563 |

Resampling the Bell trace widths and the published single-spin fit errors gives a descriptive interval of −0.354 to −0.122 for the corrected inputs. It excludes drift between the Bell and single-spin calibrations, so it is not an experimental confidence interval on a physical rate. Within the Gaussian model, widening both single-spin noise amplitudes by 15.5% would close the gap, close to the offset discussed by the authors. Adding a positive sharp-event rate would increase that gap. The optimized Bell-control pulse sequence and separate single-spin calibration may sample different effective noise. Time envelopes and state preparation are also modeling assumptions here. The measured discrepancy cannot by itself be assigned to a physical event or used as a bound on gravity. [Single-spin calibration and Gaussian discrepancy](https://arxiv.org/pdf/1906.02731)

## Four coherences from one interleaved experiment

Prepare \(|+\rangle|+\rangle\), use the same wait and control pulses, and interleave the four joint analysis settings \(XX,YY,XY,YX\). The marginal outcomes supply both single-spin coherences. The same joint counts give \(\langle(X+iY)\otimes(X\pm iY)\rangle\) for the two pair coherences. Repeat including zero-delay settings and drift monitors. This gives all four terms with the same source preparation and distributes slow drift across basis settings. In this protocol, a measured upper error bar on \(\mathcal A\) directly bounds \(J\) by one third that error-bound value for the total-occupation event model, after accounting for calibrated readout and control errors. A common Gaussian phase and deliberately randomized shared kicks provide controls. The setup can be applied to a pair of spins that controls the same proposed [reversible mass displacement](mass-displacement-selection.md).

Even a positive matched result measures a shared non-Gaussian contribution. In two spins the total occupations are 0, 1 and 2. An unread exact occupation measurement has the same quantum channel as choosing uniformly among shared phase rotations of \(0,2\pi/3,4\pi/3\). For distinct occupations, the three roots of unity cancel the cross term exactly. Recovering the random phase from a retained register and reversing it would restore interference for the kick implementation. For a candidate law that actually and irreversibly writes an occupation, one must probe the putative record or obtain another prediction beyond those identical system channels. The higher-order test therefore addresses the dynamics that create the loss and identifies a separate requirement for a physical process that chooses one result.

Run `python research/2026-12-outcome-selection/paired_coherence_event_check.py SpatialNoiseCorrelations_Dataset_v3.zip` with NumPy and SciPy. The verifier checks the archive digest, refits the Bell traces, checks the kick inequality and verifies the equality of the unread occupation and randomized phase channels.
