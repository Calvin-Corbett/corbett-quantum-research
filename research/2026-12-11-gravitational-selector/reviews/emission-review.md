# Independent review record — 11 December 2026

Three agents worked separately on literature/data, conserving emission theory and adversarial mathematical/statistical review. The primary agent built and ran a separate implementation. These are independent passes within an AI-assisted session, not external physicist peer review.

## Literature and source audit

The reviewer verified the two December 9 Nature Physics papers, obtained their actual source files, inspected their plotting and supplementary code without executing it, and recorded retrieval hashes. The previous data-access limitation is resolved. The uploaded chain is a source-state posterior, not an original event list.

The literature review identified close prior work before the new calculation: single-photon recoil (PRL 134, 096901), the coherent CL state construction (arXiv:2605.23335v2) and electron–photon quantum erasure (PRA 111, 012610). The repo does not claim any of these as new.

## Independent conserving calculation

[emission_kinematics_independent.py](../scripts/emission_kinematics_independent.py) checks 36 parameter cases by comparing a scaled double-precision root against the original conservation equation in 80-digit arithmetic. Largest relative momentum and recoil-energy discrepancies are 6.66e-16 and 1.78e-15. Every photon obeys its physical dispersion.

The reviewer specifically rejected conflating conservation of the asymptotic free energy with conservation of the interaction energy during emission. The code verifies the distinction. A finite-momentum-width target also needs Doppler-dependent amplitudes; a fixed-momentum shell and an arbitrary Gaussian recoil overlap cannot be declared one exact model.

## Independent channel and data checks

[emission_adversarial_independent.py](../scripts/emission_adversarial_independent.py) uses eigensystem inverse square roots, independently of the main script's Cholesky whitening. Its executed checks include:

- 5,000 complete-positivity cases for the three-sector coherence matrix.
- 2,000 explicit event-only echo calculations.
- 1,000 sharp block-positivity boundaries.
- 1,000 independent constrained optimizations for unequal path rates.
- 10,000 product-Kraus Bell-parity checks of the preceding note.
- The actual mean density matrix, positivity inversion and systematic-sensitivity controls.

All mathematical checks passed. The input reader's original MATLAB-key error was caught and corrected: the source variable is 'rho'. The JSON route was unaffected, and the corrected MATLAB route was then executed.

The actual mean matrix gives uniform cmax=0.0423056253 and unequal fixed-rate Cmax=0.0467821787. The blocks have condition numbers about 5.05 and 9.00, so numerical ill-conditioning is not the explanation of the result. Nevertheless, the functional is near a positivity boundary and is sensitive to state errors.

## Independent basis and chain audit

A separate pass formed the means of all six full source chains after burn-in. A photon-only SO(3) rotation maps the primary-chain mean to the displayed mean with maximum Pauli-component residual 4.69e-8 and electron-marginal residual 2.73e-8. Rotation determinant is +1. The physical electron-path basis was preserved.

A separate symmetric-whitening calculation used every 1,000th sample of each chain after burn-in, 5,400 matrices. Its approximate upper-tail statistics agree with the full-chain calculation at the precision warranted by subsampling. Its numerical output is retained in [block_positivity_independent.json](../results/independent/block_positivity_independent.json). The main report uses all 5.4 million samples.

The new functional has classical split R-hat 1.04754 in the full traces. The primary chain's 95th percentile changes from 2.34% to 12.78% between successive blocks. This is a concrete reason not to report the aggregate 9.96% quantile as a robust 95% exclusion. The original paper's diagnostics for negativity do not automatically validate this different functional.

## Calibration counterexample and scope

Undoing a homogeneous coherence factor 0.73 on the whole mean state yields minimum eigenvalue -0.03846886. This is a consistency problem with that particular interpretation of the scalar calibration, not a refutation of the experiment's entanglement.

An independent conventional control was verified: source phase classes with weights 0.865 and 0.135 have unconditioned contrast 0.73, while relative acceptance 0.1384635828 for the minus class gives conditional contrast 0.9576943747. This demonstrates that mode-correlated preparation and filtering can cause the difference. No fit of that explanation to the actual apparatus was made.

The reviewer also checked the distinction between generic selection bias and a fixed dephasing channel that commutes with the acceptance map. Only the latter can automatically preserve the same parameter through conditioning. The experiment's full acceptance chain has not been independently reconstructed here.

## Review decision

Archive the result as a reproducible candidate audit and conditional data analysis. Do not describe it as a derived physical selector, proof of objective collapse, a robust new experimental exclusion, an accusation of experimental failure, or a new mathematical theorem. The no-outcome null construction and the physical/state/statistical limitations belong alongside the numerical result.
