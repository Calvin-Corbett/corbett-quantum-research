# Can a detector's lost phase return after the original system is discarded?

**Result.** A published superconducting experiment shows that entanglement with a reference can nearly disappear from a measured qubit and later return. Re-extracting the measured trace gives concurrence 0.042 at the first minimum and 0.604 at the following revival. A process that already made the reference separable from every subsequent recovery system on all runs is incompatible with that revival under the protected-reference assumptions below. A midpoint replacement of the measured qubit would supply a stronger test of where coherence was stored. Two physical noise controls for that test can have the same dephasing curve and the same timestamp record while making different predictions for recovered entanglement. [Gaikwad et al., Fig. 3](https://doi.org/10.1103/PhysRevLett.132.200401)

## What the data measure

Gaikwad et al. prepare an entangled pair, label its members $Q$ and $R$, and couple only $Q$ to an environmental qubit $E$. A tunable parametric interaction exchanges a single excitation between $Q$ and $E$. Tomography is on $RQ$ after different interaction times. The authors also vary dephasing of $E$ using a pseudo-thermal field in its readout resonator. The digitizer in this note reads both plotted concurrence traces at 51 times from [arXiv v2, Fig. 3(c)](https://arxiv.org/pdf/2401.13735v2). The two-qubit concurrence $C$ is zero for a separable state and reaches one for a Bell state. The numbers below are digitized published points and have no reconstructed shot-level uncertainty.

| Exchange pulse duration | $RQ$ concurrence with exchange | $RQ$ concurrence with exchange off |
| ---: | ---: | ---: |
| 0.0 μs | 0.870 | 0.882 |
| 1.2 μs | 0.042 | 0.845 |
| 2.0 μs | 0.604 | 0.783 |
| 4.4 μs | 0.441 | 0.667 |
| 5.6 μs | 0.014 | 0.623 |

A descriptive damped exchange fit $A\,e^{-t/\tau}|\cos[\pi(t-t_0)/T]|$ gives $T=2.22$ μs and RMS residual 0.031. The sample near 1.2 μs is a useful starting point for calibrating a full transfer into $E$. A physical swap calibration would use prepared local excitations and population and phase scans. The paper's experiment uses uninterrupted exchange. It did not insert the midpoint reset or timestamp controls proposed below.

Suppose a candidate irreversible selection event acts before the revival and leaves the protected reference separable from **every** system later available to the recovery operation, on a fraction $f$ of runs. Operations outside $R$ cannot regenerate that entanglement on those runs, even with classical feed-forward. By convexity and normalization of two-qubit concurrence, the final concurrence is at most $1-f$ for an unpostselected ensemble. The digitized 0.604 revival corresponds to a point bound $f\le0.396$ on such complete cuts in that experiment, conditional on reference protection and the stipulated event. This does not bound a local measurement that leaves the protected information coherent in $E$. At a complete swap the measured $Q$ can already be in its ground state while $RE$ is entangled. The distinction is which physical degrees of freedom still hold the protected coherence. [Wootters, concurrence and its convex roof](https://doi.org/10.1103/PhysRevLett.80.2245)

## Replace the measured system and ask the environment to return the state

Start with $RQ$ in a Bell state and $E$ in its ground state. Let an exchange pulse of angle $\theta_w$ write from $Q$ into $E$. Switch off the exchange. Replace $Q$ with a fresh ground state, independently of $R$ and the earlier record. Route the discarded system away from later controls. After a hold $h$, invert the exchange for an angle $\theta_r$, and measure the output $RQ$. Keep every run. As controls, run the same sequence with the write pulse disabled and with $E$ replaced as well.

In the single-excitation model the write sends the $Q$ excitation to $E$ with amplitude $-i\sin\theta_w$. Discarding $Q$ makes the reduced map into $E$ an amplitude-damping channel, up to that phase. Let $\ell=e^{-h/T_{1,E}}$ denote ordinary excitation survival during the hold and $d$ the modulus of the remaining hold phase coherence after the allowed correction. Inverse exchange gives an overall population-transfer probability $\eta=\ell\sin^2\theta_w\sin^2\theta_r$. After calibrating the known return phase, the recovered concurrence and overlap with the target Bell state are

$$
 C_{\rm return}=d\sqrt{\eta},\qquad
 F_{\rm Bell}=\frac{1+\eta+2d\sqrt\eta}{4}.
$$

These formulas assume a cold environment preparation, number-conserving write and read, ideal replacement, and an ideal input Bell pair. Extra thermal excitations, leakage and reference noise need separate calibrations. At complete transfer, the model explains the disappearance of $RQ$ entanglement by relocation of the protected input into $E$. The replacement is the causal break that distinguishes a memory carrying quantum coherence from a field remembering which phase to undo on a system that was never discarded. [Milz, Pollock and Modi, causal breaks](https://doi.org/10.1103/PhysRevA.98.012108)

In an imperfect apparatus let $\delta$ bound half the diamond norm distance of the actual replacement from ideal replacement, including any uncontrolled reuse of the discarded system. With this sole calibrated imperfection the Bell fidelity of a fully classical memory is at most $1/2+\delta$. A useful version when some data are heralded is the unnormalized witness $W=p_{\rm acc}(F_{\rm Bell|acc}-1/2)$. A separable event contributes at most zero, a fully coherent run at most $1/2$, and rejection contributes zero. The witness operator has spectral range one, so the reset defect can raise it by at most $\delta$. Thus a cut fraction is bounded by $f\le 1-2\max(0,W-\delta)$ in the stated model. The reset calibration concerns the correlation channel, including the discarded output. Preparing a state that looks cold in an averaged population measurement alone would not certify the needed isolation.

## Match the noise curve and the recorded times

During the storage hold, draw the same independent Poisson clock of rate $\Gamma$ for two interleaved procedures. At each flag publish an independent sign $s=\pm1$. The time and sign register therefore has the same law in both procedures. A gated microwave controller can apply the phase kicks, and a separately calibrated number meter supplies the projection comparator.

1. In the phase procedure apply $U_s=e^{-is\pi Z_E/4}$. If the sign is ignored, the average of the two phase kicks erases the off-diagonal entry at that flag. Retaining the list allows its product to be inverted at the end of the hold.
2. In the projection procedure make an exact number measurement of $E$ at each flag and withhold its number result from the return controller. Publish the same independent sign. Even if the number result were also available as a classical bit, it would not restore the lost reference entanglement on a projected run. A reversible implementation of the meter with later coherent access to its quantum output would be a different recovery resource.

Ignoring the sign and number data, both produce the same dephasing factor $e^{-\Gamma h}$, the probability of no flags. They have the same population transmission and the same public timestamp record. On the phase arm the recorded corrections give $d=1$. For the sharp projection arm only runs with no flags preserve coherence, giving $d=e^{-\Gamma h}$ under the same phase-feedback policy.

As a calibrated scale example, choose $\Gamma=2.4/{\rm \mu s}$ and $h=\log(2)/\Gamma=0.289$ μs. Using the reported environmental qubit lifetime $T_{1,E}=28$ μs as an illustrative hold-loss parameter gives $\eta=0.9897$ for ideal full swaps. The two procedures then have predicted return concurrence 0.995 and 0.497, and Bell fidelities 0.995 and 0.746, respectively, in the ideal-input model. Real preparation, retrieval and reference errors would have to be measured on independent runs. The sign-corrected witness tests whether the source of dephasing stored a reversible phase or enacted a number decision. The intervention is applicable to a proposed gravity-like phase disturbance only if its putative noise is separately recorded with known phase calibration. [Gaikwad et al., calibrated environmental dephasing and device table](https://doi.org/10.1103/PhysRevLett.132.200401)

The [checker](quantum_memory_break_check.py) parses the published curves, checks the flag channels, and verifies the swap–replace–hold–retrieve formulas versus 250 seeded simulations of the full three-qubit density matrix. It needs Python, PyMuPDF, NumPy and SciPy and checks the paper's PDF hash. The earlier [first-photon absorption echo](jpm-absorption-echo.md) used a prepared detector and inverse exchange. The additional step here is a physical break in the original system's ability to carry the input, paired with a measured entanglement revival and an identical-timestamp phase-vs-projection control.
