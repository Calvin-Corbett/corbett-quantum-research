# What does a photon click decide about its source?

A [separate microwave analysis](microwave-emission-time.md) asks whether emission already has a sharp output time and tests that premise using archived voltage quadratures.

A detector can register exactly where and when a photon arrived while the two possible sources remain entangled. Ruskuc et al. combined light from two separated ytterbium ions on a beam splitter. The optical frequencies differed by about 31 MHz. A detection timestamp tracked the phase between the source alternatives. The researchers used it to correct that phase on the ions in real time and measured entanglement after the correction. A definite choice of emitting ion at absorption or at the detector click would leave the ions separable if the subsequent controls act locally. The count witness below bounds the fraction of accepted events that could have undergone such a choice. [Ruskuc et al., *Nature* (2025), Fig. 2 and Extended Data Fig. 8](https://doi.org/10.1038/s41586-024-08537-z)

## The click combines two emission amplitudes

Let $L_A$ and $L_B$ lower the optical excitation of the respective ion, with complex optical amplitudes at the receiver $f_A(t)$ and $f_B(t)$. For a balanced beam splitter and a receiver that erases the source label, the ideal conditional jump for output $s=\pm1$ at time $t$ is

$$
K_s(t)=\frac{f_A(t)L_A+s f_B(t)L_B}{\sqrt{2}}.
$$

The two terms leave different local spin states, approximately $|10\rangle$ and $|01\rangle$ in the accepted single-emission sector. The product $s f_A(t)f_B(t)^*$ carries the relative phase. The timestamp changes that phase through the detuning. Applying a local phase correction can align the phases from separate runs. In an incoherent source-jump model there are two Kraus terms for the same reported click, $f_A L_A/\sqrt{2}$ and $s f_B L_B/\sqrt{2}$, summed at the probability level. Such a jump applied to independently prepared emitters cannot create remote ion entanglement. A timestamp-conditioned local operation and classical coordination preserve separability. This remains true with local pulse errors, filtering, and classical correlations. For the two-photon run a compulsory source choice at the first herald likewise cannot give the measured entanglement if both herald operations factor by source on those trials and the operations between them are local. The two-round bound applies to source-selecting histories satisfying this condition, including histories that fix the full emission sequence. A later, genuinely coherent joint herald falls outside that premise.

An extra physical record that distinguishes the alternatives modifies the cross term by the overlap of its conditional states. For ideal equal source likelihoods, marker states $|m_A\rangle$ and $|m_B\rangle$ give $2|\rho_{01,10}|=|\langle m_B|m_A\rangle|$ after that record is ignored. A precise click time is a record of the *common* output. It can be fixed even when the source marker states coincide. The distinction applies to a candidate gravitational or environmental record too. To select the emitting ion by this mechanism, the new interaction has to distinguish the two source histories in an unread degree of freedom.

## How much selection do the counts allow?

Use the fixed Bell target $|\Psi^+\rangle=(|01\rangle+|10\rangle)/\sqrt2$. Its fidelity is a linear function of three correlations,

$$
F=\frac{1+\langle XX\rangle+\langle YY\rangle-\langle ZZ\rangle}{4}.
$$

Every separable state has at most $F=1/2$, since the largest squared Schmidt coefficient of the target is $1/2$. If a fraction $q$ of accepted trials became separable through exact source selection and stayed separable until readout, $F\le q/2+1-q$. Therefore $q\le 2(1-F)$. This bound only uses $F$. The mixture of the target state with a definite source state $|01\rangle$ saturates it for every $q$. Interpreting this fraction as an unconditional rate would require an additional model for which events get accepted.

The source tables give the four outcome counts for each basis and a calibrated $4\times4$ confusion matrix $M$ whose columns are normalized here to remove rounding. I compute the parity weights by solving $M^T w=(1,-1,-1,1)^T$. This evaluates the linear witness directly, without fitting a density matrix or optimizing the measured phase. Each table uses the same source herald and corrections for the three basis settings. The one-sided bounds use Hoeffding's inequality on the weighted parity outcomes assuming independent trials and a common accepted ensemble. For counts $N_{XX},N_{YY},N_{ZZ}$ the 95% margin is $[\max(w)-\min(w)]\sqrt{(\log 20)\sum_b 1/N_b\,/2}/4$. It treats the readout calibration as fixed and excludes calibration uncertainty and drift. Each row has its own 95% counting bound. [Supplementary Information P.1 and P.2, including raw counts and readout matrices](https://arxiv.org/html/2402.16224v2#Sx3.SS16)

| Accepted sample | Counts for the three settings | Linear fidelity before readout correction | Linear fidelity after readout correction | Maximum separable fraction at the point estimate | Counting-only 95% upper bound |
|:---|---:|---:|---:|---:|---:|
| One click, 500 ns after excitation | 11,775 | 0.65965 | 0.72315 | 55.4% | 59.4% |
| Two clicks, 600 ns relative-time window | 892 | 0.72061 | 0.81124 | 37.8% | 52.9% |

The one-click sample is additionally conditioned on the qubit-manifold readout. The paper's two-click herald is designed to exclude auxiliary-level occupation at the heralding stage. Its source-selection bound remains conditional on the two-click acceptance and on the stated ability of the selected histories to remain separable. The measurements rule out a compulsory choice of source at every click under the factorized-source model. They leave open which physical dynamics, if any beyond ordinary quantum evolution, make the receiver's own port and timestamp unique. [Experiment and state-selection details](https://arxiv.org/html/2402.16224v2)

## A control that changes phase recovery without changing any clicks

Keep the optical setup, the herald window, and the dynamical rephasing sequence fixed. Use the true timestamp for the existing sequence. Before the final local phase-compensation step only, add independently generated zero-mean timing error $\epsilon$ of known width to its input. The recorded detector output, trial acceptance, and ion populations are fixed by this intervention. The additional rotation multiplies the corrected off-diagonal term by $\mathbb{E}[e^{i\Delta\epsilon}]$, where $\Delta$ is the angular frequency used in the final phase correction. For Gaussian error with RMS $\sigma_t$, this factor is $\exp(-\Delta^2\sigma_t^2/2)$. At a 31 MHz correction frequency, 5 ns of injected RMS error retains 62.2% of that same phase signal and 10 ns retains 15.0%. A programmed phase offset can serve as a control for the rotation sign. The predicted ratios do not depend on the original timestamp distribution. These are proposed controls for the published apparatus. Photon-by-photon timestamps were not used for this reanalysis.

For the [cavity photon-loss test](photon-loss-phase.md), the same method could act on the relative phase of the two cavity loss alternatives instead of the two emitting ions. The optics experiment establishes that a real timestamp can supply the correction while leaving the source alternative coherent. The microwave result probes a separate implementation where the photon was inferred from the error sector. The remaining question for both experiments is what, if anything, makes a common detector output single while the amplitudes feeding that output still interfere.

## Reproduction

Run `python research/2026-12-outcome-selection/photon_click_source_selection_check.py` with NumPy. It evaluates the two linear witnesses, the counting bounds, the sharpness example, and the predicted jitter response from the published count tables and the listed pulse parameters.
