# Can ordinary loss imitate a path choice at the first emission?

17 December 2026 · [Finite-cadence first-emission test](tidal-emission-symmetry-echo.md) · [Protected-reference erasure](gravity-record-erasure-test.md)

An ordinary unitary interaction that writes a hidden path tag can exactly imitate an objective projection at the first emission. A count curve or an interference measurement on the collected output alone leaves this ambiguity. A single-excitation receiver can bound it under a stronger physical condition: the emitted excitation carries the entire inaccessible tag. Collection efficiency and two-copy interference then give a sharp lower bound on the ordinary reversal fidelity, even with an unknown missed mode.

## What a partial first-emission projection changes

Hold the two source paths \(s=\pm\) and prepare the source and an isolated reference in a Bell state. Let \(h\) be a recorded history, for example the vacuum syndrome showing that the first excitation has escaped by the end of a hold. Write \(p_h^s\) for its probability with path \(s\) held. Let \(|\psi_h^s\rangle\) be the normalized ordinary joint state of the retained detector \(D\) and the inaccessible outputs \(E\) on that history. The purification includes any ordinary reservoir or discarded flags. For \(p_h^+p_h^->0\), the source off-diagonal block on the unnormalized history is

\[
\frac{\sqrt{p_h^+p_h^-}}2
\operatorname{Tr}_E |\psi_h^+\rangle\langle\psi_h^-| .
\]

A candidate law additionally makes an exclusive source projection on a fraction \(\alpha_h\) of first-emission histories. This probability is the same for both paths at fixed \(h\). The event has the normalized Born weights on that history and its label can be read with a later source analyzer. The event premise multiplies the off-diagonal block by \(1-\alpha_h\), while the ordinary emission instrument determines \(p_h^s\). For a balanced receiver, a selection at first emission has the original Born weights.

The reversal may keep \(h\) and coherently control a unitary on \(D\) by the held source path. The best Bell fidelity scored over all trials is

\[
F_{\max}=\frac12\left[1+
\sum_h\sqrt{p_h^+p_h^-}\,(1-\alpha_h)
f(\sigma_h^+,\sigma_h^-)\right],
\qquad
\sigma_h^s=\operatorname{Tr}_D |\psi_h^s\rangle\langle\psi_h^s|,
\]

where \(f(\rho,\sigma)=\|\sqrt\rho\sqrt\sigma\|_1\) is the root fidelity. Indeed, the branch-dependent unitary on \(D\) maximizes the real part of the trace against the cross block. Its polar unitary achieves the cross block's trace norm, equal to \(f\) by purification overlap. A source phase can be chosen separately on each retained history. Histories impossible on one path contribute zero. This is the path-preserving reversal with arbitrary coherent control of \(D\), so a restricted physical reversal needs independent validation. The optimization applies established overlap and partial-erasure results to the recorded first-emission instrument. [Miatto et al.](https://arxiv.org/abs/1410.2313) · [Fuchs and van de Graaf](https://arxiv.org/abs/quant-ph/9712042).

## A unitary imitation with the same recorded data

On history \(h\), append a hidden memory with normalized states \(|g_h^s\rangle\) of overlap \(\langle g_h^-|g_h^+\rangle=1-\alpha_h\). For example, use \(|g_h^+\rangle=|0\rangle\) and \(|g_h^-\rangle=(1-\alpha_h)|0\rangle+\sqrt{1-(1-\alpha_h)^2}|1\rangle\). A path-controlled unitary produces them on a fresh two-level memory, which can have degenerate energy levels. Trace that memory. The accessible instrument has exactly the same diagonal and off-diagonal blocks as the candidate projection, for every input state and every recorded history. This includes any later measurements or controls using the accessible record and the protected reference. The count probabilities and all measurements of an emitted mode left untouched by this interaction are identical. Even an apparently perfect calibration of that emitted mode is compatible with an unobserved path tag of arbitrary strength.

If the extra memory can be coherently returned, a unitary can erase its tag. An objective projection would still leave the selected fraction separable across the isolated reference. This is the physical access needed to distinguish the two accounts. Ordinary tagging and the candidate's choice both occur on the first-emission history in this construction. Only the candidate supplies the source projection as a dynamical law.

## Calibrate the lost excitation with a separate preparation

Use one finite hold with one initially loaded excitation and no replenishment during the hold. In the emission sector, assume all inaccessible, path-sensitive degrees of freedom are represented by one excitation in the output space \(C\oplus U\). Here \(C\) is the collected output and \(U\) comprises missed modes. Other outputs may be retained for reversal or independently verified to factor off in a common state. This assumption excludes the independent hidden memory above. A count of the available energy alone cannot certify it.

On definite-path calibration runs, measure collection efficiencies \(\eta_s\) conditional on emission, using a separate number syndrome to count missing outputs. Interfere one collected copy from each path on a balanced beam splitter or perform a swap test on the collected modes. For normalized collected states \(\rho_C^s\) with one excitation, the ideal Hong–Ou–Mandel visibility is \(V=\operatorname{Tr}(\rho_C^+\rho_C^-)\). It is the squared mode overlap for pure wavepackets. Mixed states satisfy \(f(\rho_C^+,\rho_C^-)\ge\sqrt{V}\), by the inequality between trace and Hilbert–Schmidt norms. The wavepacket experiment needs calibrated single-excitation purity, mode conversion, and coincidence background. Hong–Ou–Mandel interference and the effect of extra quanta on its visibility are established in optical experiments. [Hong, Ou and Mandel](https://doi.org/10.1103/PhysRevLett.59.2044) · [Ollivier et al.](https://arxiv.org/abs/2005.01743).

To turn that calibration into a bound, choose a path-controlled return that aligns the collected parts of the two purifications and achieves their root fidelity. Collected and missed states occupy orthogonal output subspaces, so the remaining overlap contribution has magnitude at most \(\sqrt{(1-\eta_+)(1-\eta_-)}\), by Cauchy–Schwarz. The optimal ordinary overlap of the entire output obeys

\[
f(\sigma^+,\sigma^-) \ge
\ell =
\left[\sqrt{\eta_+\eta_-V}
-\sqrt{(1-\eta_+)(1-\eta_-)}\right]_+ .
\]

An unknown missed wave can attain the bound. Use pure collected states of overlap \(\sqrt V\) and choose pure missed states with overlap in the opposite direction, up to unit magnitude. If cancellation is possible, a two-dimensional missed space can tune the overlap to zero. With equal efficiency \(\eta\) on both paths a positive guarantee requires \(\eta>1/(1+\sqrt V)\). Even ideal collected visibility requires efficiency above one half. If the implemented controlled unitary differs from the chosen one by at most \(\epsilon\) in operator norm, its contrast bound decreases by at most \(\epsilon\). With a factorized pure emitted wave the controlled gate only has to align the retained detector states. For entangled detector and output states, the chosen gate must align the collected purifications. Verify this gate independently.

## Work out the discrimination margin

For the balanced first-emission receiver let \(q\) be the emission fraction and suppose the ordinary no-emission history reverses perfectly. The all-trial ordinary fidelity is at least \(1-q(1-\ell)/2\). A path projection at every first emission instead gives at most \(1-q/2\). The lower and upper predictions are separated by \(q\ell/2\). With calibrated ordinary imperfections and a measured phase-corrected contrast \(c=2F_{\rm emission}-1\) for the same gate, the pure-projection mixture gives \(c=(1-\alpha)f_{\rm gate}\). If \(0<\ell\le f_{\rm gate}\le1\), the compatible fraction obeys

\[
\max(0,1-c/\ell) \le \alpha\le 1-c .
\]

This interval is conditional on the instrument model and validated controls. A value \(c>1\) or a negative calibrated contrast is outside the ideal premises.

For the repo's one-cycle example \(q=0.535659\). Illustrative calibrations \(\eta_+=\eta_-=0.95\) and \(V=0.96\) imply \(\ell=0.880806\). The ordinary model then predicts at least **96.81%** all-trial fidelity with the validated gate. A path projection at every first emission allows at most **73.22%**. Inject a known mode mismatch and a controlled path tag to verify the calibration and the positive control. Score all trials, including losses. A fidelity deficit alone still leaves any ordinary path-dependent coupling omitted from the calibration, including the hidden memory example. This benchmark is an experiment proposal using declared efficiencies and the prior simulated count. It has no gravity data.

The [checker](first_emission_leakage_calibration_check.py) tests the path-controlled reversal, the exact local imitation, and the tight efficiency bound using explicit states. [Saved check output](results/first-emission-leakage-calibration.txt).
