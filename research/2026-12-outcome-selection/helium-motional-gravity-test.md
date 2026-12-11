# Can a shared acceleration fix the paths of two atoms in free fall?

**Result.** The measured helium correlations survive a pair of distinct mass trajectories up to recombination. The later experiment's reported correlations limit a permanent early path projection to about 11% at the central estimate under an explicit two-mode analyzer and sampling model. The geometry also gives a way to test whether a new loss of coherence comes from a recoverable acceleration phase or a permanent path record. The acceleration control and recovery have yet to be run on these pairs.

## What survived before the detector

The source produces a coherent pair of alternatives \(|p,p'\rangle\) and \(|q,q'\rangle\), where \(q=p-2\hbar k_0\) and \(q'=p'-2\hbar k_0\) in momentum units. The same displacement in velocity applies to both atoms. A Bragg mirror exchanges each atom's two arms, and a Bragg splitter closes the interferometer. The pulse spacing in the second experiment is \(\tau=350\,\mu\mathrm{s}\). In the short-pulse geometry the paths separate by up to 45.6 µm per atom, for a two-interval flight of 0.700 ms before the closing splitter. The atoms subsequently fall about 0.416 s to a microchannel plate and delay-line detector. That later flight separates and reads the output momenta after the analyzer. [Independent-phase helium experiment, Fig. 1 and Secs. I–II](https://arxiv.org/abs/2609.02009).

The public archive for the earlier common-phase experiment gives 11 pairs of phase and correlation values for the paired modes and 11 for uncorrelated modes. A descriptive unweighted fit \(E(\Phi)=c_0+c_1\cos\Phi+c_2\sin\Phi\) gives amplitudes 0.87883 and 0.08537 respectively. The paper uses a different fit and reports \(0.86(3)\) for the paired modes. The six deposited values of its restricted Bell witness have a maximum of 1.7519019 at 3.0623041 rad. This is a shared-phase experiment. [Published Fig. 3](https://www.nature.com/articles/s41467-026-69070-3), [Zenodo figure tables](https://zenodo.org/records/17939482).

The independent-phase experiment gives four correlations in Table I. In table order the signed sum is \(0.385-(-0.818)+0.601+0.714=2.518\), and the quadrature combination of the four printed standard errors is 0.173. The data are coincidences from selected momentum bins. The estimated single-atom detector efficiency is \(20(2)\%\). [Independent-phase helium experiment, Table I and Supplement D](https://arxiv.org/abs/2609.02009).

## How much could have already been decided?

Model a complete early choice as an irreversible projection onto one of the two correlated momentum alternatives. Each tagged pair then has a density matrix diagonal in those alternatives. The subsequent mirror is a mode exchange and the phase controls are diagonal in the arm labels. Take each closing splitter as a trusted two-mode 50:50 analyzer with phase-dependent observable \(X\cos\phi+Y\sin\phi\), where \(X,Y\) are Pauli matrices on the two arms. Every tagged pair then contributes zero to each equatorial two-particle correlator. A complete record held out of reach has the same consequence for this measurement. The argument concerns a sharp trajectory record before the splitter, including any intermediate projection that subsequent arm propagation cannot reverse.

If the same mixture of pair states is sampled in the four accepted settings and fraction \(f\) is tagged, then

\[
|S|\le (1-f) S_*,\qquad
S_* = 2\sqrt{1+|\sin(\phi_{A2}-\phi_{A1})\sin(\phi_{B2}-\phi_{B1})|}.
\]

Here \(S_*\) is the norm of the fixed-setting CHSH operator. Squaring that operator gives \(4I\) plus or minus the tensor product of the local commutators, whose eigenvalues are \(\pm 2i\sin\Delta\phi_j\). It is about \(2\sqrt{2}\) for the printed angles. The observed central value gives \(f\le0.10975\). Using a score one reported standard error lower gives 0.17090 and illustrates the statistical sensitivity. Neither number is an unconditional confidence bound. This inference allows Hamiltonian or environmental phase shifts of the coherent pairs and asks specifically whether complete early choices erased the two-path coherence.

For imperfect analyzers let \(\epsilon_A,\epsilon_B\) be upper bounds on the absolute diagonal entries of the local outcome observables in the arm basis, measured by feeding each path alone. Each tagged correlator has magnitude at most \(\epsilon_A\epsilon_B\). With a calibrated untagged CHSH cap \(S_{\mathrm{cal}}\) for the actual observables in the two-mode model and \(S_{\mathrm{cal}}>4\epsilon_A\epsilon_B\), the bound becomes

\[
f\le\frac{S_{\mathrm{cal}}-|S|}{S_{\mathrm{cal}}-4\epsilon_A\epsilon_B}.
\]

Using \(2\sqrt{2}\) for \(S_{\mathrm{cal}}\) is conservative for fixed quantum dichotomic observables on a common postselection-independent ensemble. With setting-dependent accepted mixtures, the aggregate 11% calculation need not apply. The diagonal-leakage bound still gives \(f_{xy}\le(1-|E_{xy}|)/(1-\epsilon_A\epsilon_B)\) for each setting whose accepted, normalized outcomes obey the calibrated analyzer model. Extending either result to all emitted pairs requires an acceptance calibration for each path and setting, including the probability of accepting a truly tagged pair. Timing of a hidden assignment that preserves coherence is outside this test.

## Separate a shared force from a path record

Compare the observed **aligned** pair with an **opposed** preparation \(|p,q'\rangle+|q,p'\rangle\). A coherent, early exchange of the two modes of atom B maps one to the other. The opposed preparation has identical total pair momentum in its two alternatives. The existing independent-control pulses identify candidate addressing for such an exchange. It would require a dedicated preparation pulse, matched timing and independent checks for losses, cross talk, and new momentum classes. The shared-phase archive's uncorrelated control is a different sample. For an exchange with finite delay or duration, use measured trajectories rather than assuming exact cancellation.

In the ideal short-pulse layout define \(k_{\rm eff}=2k_0=\sqrt2\,2\pi/\lambda\) with \(\lambda=1083.19\,\mathrm{nm}\). The signed acceleration \(a_j(t)\) for atom \(j\) is along the Bragg axis relative to the optical reference. Its additional phase can be written, up to overall sign convention,

\[
\theta_j=\int_0^{2\tau}w(t)a_j(t)\,dt,\qquad
w(t)=k_{\rm eff}\min(t,2\tau-t).
\]

In a uniform linear potential the action difference is acceleration times mass times the area under the arm separation, divided by \(\hbar\). The separation rises at \(\hbar k_{\rm eff}/m\) up to the mirror and falls at the same rate until closure. This gives the triangular weight. Its frequency transform is \(k_{\rm eff}[(e^{i\omega\tau}-1)/(i\omega)]^2\); the constant-acceleration response of one atom is \(k_{\rm eff}\tau^2\). Finite Bragg pulses and spatial variations require the actual response of the two arms. A static field and optical reference motion both produce phase shifts of this form. [Atom interferometer sensitivity function](https://arxiv.org/abs/physics/0510197).

The aligned pair acquires phase \(\theta_A+\theta_B\) and the opposed pair acquires \(\theta_A-\theta_B\), with the analyzer phases calibrated for each preparation. For a common constant acceleration the responses are 2.00982 rad per m/s² and zero respectively. If the two shot phases are jointly Gaussian with variances \(u_A,u_B\) and covariance \(c\), the normalized contrasts \(D_\pm=V_\pm/V^0_\pm\), each relative to its own quiet baseline, obey

\[
D_\pm=\exp[-(u_A+u_B\pm2c)/2],\qquad
c=\tfrac12\log(D_-/D_+).
\]

A shared, quasi-static Gaussian acceleration of 0.10 m/s² rms would reduce aligned contrast to 0.9800 times baseline and leave opposed contrast unchanged. For independent phase noise with matched local variances across the preparations the two fractional losses are equal. An alignment-dependent loss measures a shared phase component within the model. Uniform relative acceleration may come from apparatus vibration as well as gravity. A calibrated optical phase injection can check this prediction. A separate modulated source mass with vibration controls would be necessary to attribute a residual phase response to a local gravity change. This proof uses the same sum and difference of phases as the companion balanced-mass analysis, with the roles of the two preparations fixed by the actual helium trajectories. [Balanced mechanical modules](balanced-mass-noise.md), [Acceleration noise across two rubidium interferometer lobes](free-fall-gravity-selection-budget.md).

To test for a permanent record, run the aligned and opposed preparations with a logged, deliberately varied phase. Use the log to restore the relative phase by a calibrated diagonal operation before the closing splitter, or an equivalent adjustment of its phase. Randomly interleave compensated, uncompensated, and quiet shots. The calibration uses an early two-path monitor as a separate positive control, recording the arm while keeping both output routes available. With stationary acceptance and analyzer response, logged phase noise alone gives the original interference after compensation. If a complete early arm record was made, that part of the ensemble stays diagonal under every phase correction. Its fringe vanishes even with a perfect log and can be bounded using the restored contrast. Residual loss could also be caused by unlogged noise, mode loss, or splitter errors. Independently measuring those effects is necessary before attributing any deficit to permanent path selection. All bins and failed detections should be retained for the acceptance audit.

This separates two physical processes. Acceleration can change the phase that controls which output port is likely, and the microchannel plate converts an arriving metastable atom's energy into a lasting electrical record. The observed correlations reject a compulsory permanent choice of the free-flight trajectory before the output analyzer in the calibrated two-mode description. They leave the dynamics that turn a superposition of candidate records into a single realized record open. A proposed gravity selector needs a branch-dependent irreversible coupling beyond a shared linear acceleration phase, and an outcome law that specifies the realized record as well as the averaged loss of interference.

The [checker](helium_motional_gravity_check.py) verifies the three public data hashes, replays the printed measurements, checks the analyzer operator and phase recovery on 1,000 seeded state/phase examples, and tests the transfer function and contrast covariance formula. Run it with Python, NumPy, and the three original figure files in one directory.
