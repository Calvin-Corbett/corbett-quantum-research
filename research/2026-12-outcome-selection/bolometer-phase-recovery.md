# Can a recorded heat signal leave the qubit outcome open?

A nanobolometer has converted a superconducting qubit's readout pulse into electron heating and a recorded voltage that distinguishes the two prepared states. The archived voltage histograms put a **0.8747 point-estimate ceiling on the Bell overlap recoverable after the full binned record**, from its state information alone. The same kind of hardware could absorb a pulse and report real heat while carrying no information about the source basis state. A phase correction predicted below separates the unavoidable phase noise of that heat record from a proposed sharp choice at the absorber. [Gunyhó et al., Nature Electronics 7, 288–298 (2024)](https://doi.org/10.1038/s41928-024-01147-7) · [Archived traces and analysis](https://doi.org/10.5281/zenodo.10000511).

## A constraint from the actual voltage record

The experiment sends the qubit's dispersive readout pulse to a resistive nanowire. Heating changes the inductance of nearby superconductor–normal-metal junctions, shifting the resonance of a separate probe circuit. The probe's reflected signal is digitized as voltage and thresholded. The reported optimal window ends at 13.94 µs with a 10.56 µs average. The data were collected with a longer pulse and this window was chosen in post-processing. The time constant of the thermal response in this regime is about 9.4 µs. The reported 0.618 readout fidelity is the contrast \(q_e-q_g\), where \(q_j\) is the probability of calling the result excited given the ground or excited preparation. It corresponds to 80.9% classification success with balanced preparations. The 0.927 value in the paper removes preparation and relaxation effects using a fit. It is a different quantity from the measured contrast. [Experiment, Fig. 3 and Methods](https://doi.org/10.1038/s41928-024-01147-7).

I re-integrated each archived voltage trace at the reported optimum using its timing metadata, subtracted the baseline, projected on the reported quadrature, and reproduced all the entries of the two archived histograms. There are 1,000 shots per preparation. The 45 mV threshold yields 103 excited calls for the ground preparation and 721 for the excited preparation. The observed total variation from that binary record is 0.618 and the Bhattacharyya overlap is 0.7727753. For the full archived 5 mV histogram the point estimate of the overlap drops to 0.7493499. Additional bins can reduce the observed overlap and finite-sample noise can also lower the estimate. [Zenodo run 76, traces and calculated-fidelity NetCDF files](https://doi.org/10.5281/zenodo.10000511).

To turn a record distribution into a constraint on backaction, let \(p_0(y),p_1(y)\) be the probabilities of its record values for two orthogonal, logical input preparations. The same physical instrument must act on their superpositions. Let a protected reference start in a Bell state with the logical system. After any record-dependent, trace-preserving local recovery, call the output map for record \(y\) \(\mathcal C_y\). A Kraus representation with operators \(K_{y,k}\) gives
\[
 F_{\mathrm B}
 =\frac14\sum_{y,k}|\operatorname{tr} K_{y,k}|^2
 \ \le\ \frac{1+\mathcal B}{2},\qquad
 \mathcal B=\sum_y\sqrt{p_0(y)p_1(y)} .
\]
For each \(y\), the sequences of diagonal entries \((\langle j|K_{y,k}|j\rangle)_k\) have norms at most \(\sqrt{p_j(y)}\). The bound follows by the triangle inequality. The same argument holds for a density of records. It allows transitions out of the original basis during the instrument. The ideal diagonal operators \(\operatorname{diag}(\sqrt{p_0(y)},\sqrt{p_1(y)})\) attain the bound. A sharp input projection followed by classical generation of the very same record also realizes these calibrated probabilities and leaves the reference separable. The histogram can bound the best achievable recovery without establishing which mechanism occurred.

Numerically the point-estimate ceilings are 0.8864 for the binary threshold and 0.8747 for the full histogram. They apply to a channel whose logical inputs are the two nominal preparations, assuming the measured preparation and readout sequence supplies the same calibration probabilities for that channel. They are ceilings inferred from the record distributions. The experiment does not report a recovery of this Bell state. A conservative binary-only 95% upper limit is 0.9504 under independent sampling from stable distributions in each preparation. This uses the two-sided Dvoretzky–Kiefer–Wolfowitz bound with a union bound over \(80\times157\) windows and 101 quadrature angles from the published analysis. For each candidate the CDF bound already covers every threshold, and the common voltage baseline just shifts the threshold. This adjustment covers selection within the reported grid. It does not cover drift or a wider search. [Massart's sharp DKW bound](https://doi.org/10.1214/aop/1176990746) · [Archive analysis settings](https://doi.org/10.5281/zenodo.10000511).

## An equal-heating control with recoverable phase information

Use the same type of thermal absorber in a different, calibrated readout setting. Engineer a narrowband output pulse of frequency \(\nu\) that depends on the source only through its phase. The two logical paths release coherent states of amplitudes \(\sqrt N\exp(\pm i\theta/2)\) in the same temporal mode. This models a dispersive phase shift with matched envelopes and equal power. If a fraction \(\eta\) of this mode reaches the absorber and the remaining mode is inaccessible, the lost field reduces the source coherence by \(e^{-(1-\eta)G}\) in magnitude, where
\[
 G=N(1-\cos\theta).
\]
The absorbed occupation \(n\) is Poisson with mean \(\lambda=\eta N\) in both branches. A thermal record with conditional density \(p(y|n)\) diagonal in this incident-mode number produces the same classical voltage distribution for either source label. The absorbed mean energy is \(h\nu\lambda\). The \(n\)-photon component multiplies the off-diagonal source element by a phase \(e^{in\theta}\). This statement follows by expanding the coherent states in number states and holds for a number-diagonal record even if individual photons cannot be resolved. Ordinary heating and readout are allowed. The model needs a calibrated phase-insensitive receiver, no unaccounted reflected output, and branch-independent temporal modes. A bolometer experiment independently measured Poissonian shot-noise scaling for coherent microwave signals but did not resolve individual events at its stated bandwidth. [Keränen et al., microwave photon correlations with a thermal detector](https://arxiv.org/abs/2407.05147).

After discarding the record, the logical Ramsey visibility is \(e^{-G}\). After correcting the phase based on the voltage the optimal one is
\[
 V_{\mathrm{opt}}
 = e^{-(1-\eta)G}\int
 \left|\sum_{n\ge0}\operatorname{Pois}_{\lambda}(n)\,p(y|n)\,e^{in\theta}\right|dy.
\]
This follows by separately aligning each conditional off-diagonal element. The measured voltage, including any threshold crossing, can remain recorded.

For a calibrated Gaussian model \(Y=n+Z\), with \(Z\) independent and variance \(\sigma^2\) in photon-number units, apply a phase correction proportional to \(rY+(1-r)\lambda\). Subtract the known mean residual phase. The exact contrast is
\[
 V_r=\exp[-(1-\eta)G-\lambda(1-\cos[(1-r)\theta])-r^2\sigma^2\theta^2/2].
\]
For \(|\theta|\le\pi/2\), optimal linear gain \(r\in[0,1]\) satisfies
\[
 \lambda\sin[(1-r)\theta]=r\sigma^2\theta .
\]
The record drives phase correction while its distribution stays independent of the input population. In the bright-pulse limit with \(G,\eta\) fixed and \(\sigma^2=\xi^2\lambda\), use \(r=1/(1+\xi^2)\). The limiting contrast is
\[
 \exp\!\left[-G\left((1-\eta)+\frac{\eta\xi^2}{1+\xi^2}\right)\right].
\]
For \(\xi>0\) this is also the limit of the optimal nonlinear correction. The standardized Poisson variable converges to a unit normal, and the added Gaussian lets the conditional characteristic function weighted by the voltage density converge pointwise. The integrals converge by tightness and the uniform density bound from the additive Gaussian. Its conditional phase and modulus are those of a Gaussian posterior with variance fraction \(\xi^2/(1+\xi^2)\). If \(\xi=0\), the exact number result supplies the correction.

At illustrative values \(G=1,\eta=0.9,\xi=0.5\), the uncorrected contrast is 0.3679 and the limiting corrected contrast is 0.7558. An ideal protected-reference experiment would have \(F_{\mathrm B}=(1+V)/2\), or 0.8779 after correction. These are design values, with no claim that the published device achieved the required \(\sigma\) or \(\eta\) for this control. A compulsory sharp \(Z\)-selection at the first heat absorption predicts \(F_{\mathrm B}\le1/2\) on truly absorbing trials when followed only by local phase correction. The nonabsorption probability in this model is \(e^{-\eta N}\), so even including undetected zero-absorption runs gives \(F_{\mathrm B}\le(1+e^{-\eta N})/2\) for that hypothesis.

## What to measure

Interleave different absorbed energies at fixed \(G\), adjusting the phase separation \(\theta\) and measuring the actual absorption fraction \(\eta\), the photon-to-voltage calibration, and the noise distribution separately. Use the same pulse envelope and keep the calorimeter out of saturation. Verify on both logical preparations that the calorimeter record has the same distribution. Keep all voltage records and use a protected reference to test recovered entanglement with and without the phase correction. Run independently calibrated loss and qubit lifetime controls. By varying \(N\), this protocol changes how much heat is deposited with the same ordinary uncorrected dephasing and a separately calculated partial recovery. Recovery would exclude heat deposition alone as a compulsory sharp choice of the source basis. A loss of recovery could also be due to incomplete access to the phase record, modeled by the calibrated loss and estimator.

## Reproduction

Extract `data/bolometer-characterization-timetrace-76.nc` and `data/bolometer-characterization-timetrace-76-calculated-fidelity.nc` from the [Zenodo archive](https://doi.org/10.5281/zenodo.10000511) and run `python research/2026-12-outcome-selection/analyze_calorimeter_record.py path-to-data`. The check uses NumPy, SciPy and h5py. It validates both input checksums, reproduces the histograms from the raw traces, evaluates the bounds, and independently compares the finite calorimeter formula against number probabilities and Gaussian integration.
