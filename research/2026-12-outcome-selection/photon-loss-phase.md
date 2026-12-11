# Does releasing one microwave photon choose the stored quantum bit?

A separate [optical experiment](photon-click-source-selection.md) already demonstrates phase correction with a real photon timestamp, and its published spin counts bound exact choices between two emitting ions.

The answer for the tested cold-cavity model is that a photon can leave while the two alternatives still share a phase. We reconstructed the odd-photon sector from Ni et al.'s measured Wigner grid after about 90 µs of decay, before any error-correction pulse. Its phase-sensitive matrix element between one and three photons has magnitude 0.0751. Under the loss and preparation budgets below, pre-existing coherence and loss histories outside the tested one-photon transfer could account for at most 0.0531. The excess probes a photon entering the environment, even though the experiment did not time-tag the escaped photon. [Experiment](https://doi.org/10.1038/s41586-023-05784-4), [Figure 2 source data](https://pmc-oa-opendata.s3.amazonaws.com/PMC10076216.1/41586_2023_5784_MOESM2_ESM.xlsx)

## Read out the phase in the odd-photon sector

The experiment stores a logical qubit in $|0_{\rm L}\rangle=(|0\rangle+|4\rangle)/\sqrt2$ and $|1_{\rm L}\rangle=|2\rangle$. The prepared state is close to their equal superposition. A single ordinary loss applies the annihilation operator, which maps the two logical basis states into $\sqrt2|3\rangle$ and $\sqrt2|1\rangle$. The released photon certifies that an excitation left. To distinguish whether the logical alternatives survived, ask for coherence between the two odd-number states. A definite choice of one error-space label on every relevant loss history would erase this term.

We use the three published $31\times31$ displaced-parity grids in Figure 2(c–e) at the stated displacement scale. The workbook uses dimensionless parity normalization, with the prepared value at zero displacement equal to 0.9582. Fit a positive trace-one density matrix to each grid using exact displaced-parity matrix elements and allow a constant calibration offset. As a separate extraction from the same data, a linear fit with eight Fock levels fits the relevant coherence without imposing positivity.

| Grid | Fitted magnitude of ρ₁₃, 16 levels | Linear magnitude, 8 levels | Fitted occupation above level four |
|:---|---:|---:|---:|
| Prepared | 0.02061 | 0.03082 | 0.0154 |
| After idle, no correction | 0.07508 | 0.07809 | 0.0436 |
| After idle and correction | 0.02005 | 0.02160 | 0.0376 |

At the nominal displacement scale, positive fits with 8, 12, and 16 levels give 0.0751–0.0770 before correction. A ±5% displacement scale sensitivity check with 12 levels gives 0.0545–0.1046. The large spread means that a calibrated scale is important to the comparison. At the +5% end the comparison against the background ceiling is marginal. These reconstructions are point estimates without shot-level uncertainty. The direct test is the grid before correction. The feedback pulse is absent from that acquisition. [Figure 2 and parity calibration](https://pmc.ncbi.nlm.nih.gov/articles/PMC10076216/)

## Bound phase from histories apart from the one-photon transfer

Use the cold single-loss channel with number survival $\eta=e^{-T/T_1}$. The published bare photon lifetime $T_1=578$ µs gives $\eta=0.8558$ over 90 µs. Allow diagonal Hamiltonian phases at any time during the wait. If $k$ photons are lost, the only input coherence reaching $\rho_{13}$ is $\rho_{1+k,3+k}$ and its magnitude is multiplied by

$$
w_k(\eta)=\eta^2(1-\eta)^k\sqrt{\binom{1+k}{k}\binom{3+k}{k}} .
$$

For $k=1$, the contribution comes from $\rho_{24}$ and carries the coherence between the two logical alternatives through a real loss. A rank-one exact choice of $|1\rangle$ or $|3\rangle$ on those histories removes it. Neither number-preserving evolution nor the remaining loss-free part of the same history can restore it. For $k=0$ there may already be $\rho_{13}$ in the preparation. For $k\ge2$, positivity gives $|\rho_{1+k,3+k}|\le\sqrt{p_{1+k}p_{3+k}}$, and the sum of those square roots is at most $\sqrt{P_{n\ge5}}$ by Cauchy–Schwarz. The loss weights decrease for $k\ge2$ throughout the survival interval below. Thus a model that always removes the logical phase on the contributing one-loss histories gives

$$
|\rho_{13}^{\rm out}|\le \eta^2|\rho_{13}^{\rm in}|
+\eta^2(1-\eta)^2\sqrt{30}\,\sqrt{P_{n\ge5}^{\rm in}} .
$$

Using the illustrative budgets $|\rho_{13}^{\rm in}|\le0.04$, $P_{n\ge5}^{\rm in}\le0.05$, and $\eta\in[0.84,0.88]$ gives the 0.05310 ceiling. The preparation budgets allow more contamination than any of the positive fits, and the tail bound permits arbitrary higher Fock populations and phases within the stated weight. Independent preparation and displacement calibrations are needed for a statistical exclusion. For context, the ideal cold one-loss amplitude at the fitted preparation value $|\rho_{24}|\simeq0.340$ is about 0.102 in the phase-matched case. The experiment used a number-dependent Stark shift to suppress phase variation from the random time of a photon loss. [Photon lifetime and phase compensation](https://arxiv.org/html/2211.09319)

An independently bounded small upward rate can be handled by counting possible heating histories. If $\kappa_\uparrow T\le0.003$ and the mean occupation throughout is at most 2.5, the chance of at least one upward jump is at most $0.003(1+2.5)$, using the integrated jump intensity. Those histories can contribute at most half that probability to $|\rho_{13}|$. On histories without upward jumps the survival factors from the extra channel only reduce the bound. This gives 0.05835 for the illustrative heating budget at the nominal displacement scale, with the survival interval referring to the downward rate. The experiment's grid alone does not certify these bath budgets.

## Test whether the emitted photon carried the branch phase or destroyed it

Tune the number-dependent energies so the two one-photon emission transitions have frequency difference $\Delta=(E_4-E_2-E_3+E_1)/\hbar$. A loss at time $u$ contributes a relative phase $e^{i\Delta u}$ up to an overall deterministic phase. Conditional on contributing to the one-loss coherence, the amplitude weight for $u$ is proportional to $e^{-\kappa u}$, where $\kappa=1/T_1$. Integrating the exact one-loss transfer gives the ratio to the phase-matched magnitude,

$$
|\Phi(\Delta)|=
\left|\frac{\kappa(1-e^{-(\kappa-i\Delta)T})}
{(\kappa-i\Delta)(1-e^{-\kappa T})}\right| .
$$

The underlying one-loss populations are unchanged by a change in $\Delta$ that leaves the loss rate fixed. With $T=90$ µs, tuning the frequency difference to $|\Delta|/(2\pi)=1/T\simeq11.11$ kHz reduces this coherence contribution to 2.48% of its phase-matched value. The paper's error-transparent Stark-shift condition corresponds to $\Delta=0$. [Implemented Stark-shift condition](https://arxiv.org/html/2211.09319)

For a direct record test, collect the outgoing field and detect a photon in an independently calibrated time basis that does not resolve the two frequencies. On the same output trial measure logical phase with a protected reference or alternate opposite-phase input preparations. A time bin of width $\delta t$ and a phase correction centered on that bin retain at least $\cos(|\Delta|\delta t/2)$ of its time-limited coherence for $|\Delta|\delta t\le\pi$. This follows by projecting every phase in the bin onto its midpoint phase direction. For the proposed detuning above, 1 µs bins retain at least 0.999 in this timing model. Calibrate losses and missed photons on number-state inputs. Ordinary frequency-based distinguishability can disappear in this time readout with phase correction. An exact irreversible logical choice at emission contributes zero even with the correction. That comparison tests the photon-release trigger directly on trials with a recorded emission.

Run `python photon_loss_phase_check.py 41586_2023_5784_MOESM2_ESM.xlsx` with NumPy, SciPy, openpyxl, and h5py. The latter is used by the shared parity reconstruction module. The verifier checks the archived digest, reanalyzes the workbook, and checks the loss ceiling and the phase-control formula.
