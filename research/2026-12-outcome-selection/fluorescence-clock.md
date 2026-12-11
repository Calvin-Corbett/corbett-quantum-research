# Does the first fluorescence click change a neighboring ion's phase?

The measured phase decay at 9 µm is largely present when the ion being read is removed. Leaked probe light explains that bulk effect. The public comparison normalizes each trace separately, so it is insensitive to a loss that has already saturated across the first contrast window. The experiment needed to test such a loss would use a fixed probe duration, a phase sweep, and a switch after the light has left the ions. That switch separates the rate of registered nanowire clicks from the rate of fluorescence at the source.

## Refit the real optical control

Motlakunta et al. illuminate the same spatial location with and without a second \(^{171}\mathrm{Yb}^+\) ion at the probe focus. The asset ion 9 µm away measures optical disturbance using Ramsey fringes. Case A has the process ion and can include its fluorescence. Case B has the empty focus and retains leakage from the same probe beam. We refit the data from the authors' Figure 2b CSV and independently extract the slopes of the published curves. [Paper and supplementary material](https://doi.org/10.1038/s41467-024-50864-2) [Archived source data](https://pmc-oa-opendata.s3.amazonaws.com/PMC11298003.1/41467_2024_50864_MOESM3_ESM.zip)

| Method | Process ion present | Focus empty | Difference |
| --- | ---: | ---: | ---: |
| Published exponential curves | 451.47 s\(^{-1}\) | 404.37 s\(^{-1}\) | 47.10 s\(^{-1}\) |
| Weighted refit through normalized anchor | 456.80 s\(^{-1}\) | 403.57 s\(^{-1}\) | 53.23 s\(^{-1}\) |
| Weighted refit with free amplitudes | 457.38 s\(^{-1}\) | 403.55 s\(^{-1}\) | 53.83 s\(^{-1}\) |

The published case-A calibration band has edge slopes from 367.01 to 569.14 s\(^{-1}\), spanning the empty-focus rate. The weighted fits use the released marginal errors descriptively. Without raw trials and the covariance of the shared denominators these fits give no reliable significance or upper confidence limit for the difference. Removing the process ion preserves about 90% of the fitted decay rate. The small difference includes beam-position drift and ordinary inter-ion scattering and supplies no detection of a new interaction. The same paper's short-exposure Figure 4b uses case B, and its Figure 4d process readout is modeled with 4% net detection efficiency. The short-exposure data therefore leave the role of actual nanowire clicks open.

## Locate the timing interval the data leave open

The first measured contrast window for each case is centered at 110 µs and has normalized contrast exactly one. Supplementary Note 2 describes 200 µs fringe windows with probe durations starting at 10 µs. The individual counts used to estimate the two-ion contrasts and the common absolute contrast before either exposure are absent from this figure's archive. Let \(G(T)\) multiply the absolute coherence in case A. If \(G\) has reached a constant \(s>0\) across the sampled windows, the recorded trace in this comparison contains \(s C_A(T)/(s C_A(T_0))=C_A(T)/C_A(T_0)\), for any \(s\). A fit with a free amplitude to the same normalized points cannot recover \(s\).

For illustration, suppose the first event has a constant hazard \(h\) and a probability \(q\) of erasing the asset's phase permanently, with no further effect after that first event. Then \(G(T)=1-q+q e^{-hT}\). The independently demonstrated nanowire readout of the same ion species has a bright-state count rate of 472(14) kHz. Using that rate as an illustrative clock and \(q=1/2\), the multiplier is already within 0.89% of its plateau at the shortest 10 µs exposure, even though the absolute plateau is half the starting contrast. This is a blind spot calculation, with the count rate taken from a separate instrument. It is neither a fitted extra loss nor an estimate of the actual absolute contrast in the two-ion apparatus. [Crain et al. readout and count rates](https://doi.org/10.1038/s42005-019-0195-8)

## Move the first registered click without changing fluorescence

Prepare the process ion bright for a scattering calibration and the asset ion in a phase superposition. Sweep the final microwave phase at each **fixed** probe duration, including zero and sub-microsecond durations. Interleave the bright, dark, and empty-focus controls and retain absolute contrast on the same calibrated scale. Vary net collection efficiency \(\eta\) with a randomized downstream optical switch leading to the same nanowire or a terminated line. Keep the excitation, near-ion optical field, and timing fixed. Disable any feedback that turns the beam off on a click. Read out the asset independently and retain the nanowire timestamps on every trial. In the nanowire, a photon can produce local resistance, which diverts the bias current and writes an electrical pulse. The switch changes how often that physical amplification happens in the chosen wire. [Nanowire readout mechanism](https://doi.org/10.1088/0953-2048/25/6/063001)

In a Poisson approximation for the bright calibration, let \(\mu=RT\) be the mean number of emitted photons, with the observed count independently thinned to mean \(\eta\mu\). Let \(C_{\mathrm{opt}}(T)\) be the asset contrast from ordinary calibrated interactions, independent of the downstream setting when averaging all trials. Under a putative one-time phase-erasing event of strength \(q\), independent of the surviving baseline contrast, the unconditional predictions are

$$
\begin{aligned}
C_{\rm emission}(T,\eta)&=C_{\mathrm{opt}}(T)\left[1-q(1-e^{-\mu})\right],\\
C_{\rm click}(T,\eta)&=C_{\mathrm{opt}}(T)\left[1-q(1-e^{-\eta\mu})\right].
\end{aligned}
$$

The first registered click can be tested without inferring the unknown number of emitted photons. Define \(D_L,D_H\) as the observed probabilities of at least one true click at low and high collection settings. After dark-count calibration, the first-click model predicts the ratio \(r=C_H/C_L=(1-qD_H)/(1-qD_L)\), so \(q=(1-r)/(D_H-rD_L)\). This ratio holds for any emission count law when the first-click model's erasure probability acts independently of baseline coherence. As an example, \(\mu=10\), \(\eta_L=0.01\), \(\eta_H=0.04\), and \(q=0.10\) give \(r=0.976323\) for the first-click model and \(r=1\) for a first-emission mechanism. An erasure tied to *every* click instead gives a ratio \(\exp[-q\mu(\eta_H-\eta_L)]\) in the Poisson approximation. Use unconditioned phase data for the primary comparison. A no-click trial can contain real unregistered emissions, and conditioning on the detector output can change the selected ensemble.

In the Poisson model the expected absolute difference of the two contrasts is \(q C_{\mathrm{opt}}(T)(e^{-\eta_L RT}-e^{-\eta_H RT})\). If the baseline is \(C_{\mathrm{opt}}(T)=C_0 e^{-\gamma T}\), differentiating gives the most sensitive pulse duration for this absolute difference,

$$
RT_*=\frac{\log[(\eta_H+\gamma/R)/(\eta_L+\gamma/R)]}{\eta_H-\eta_L}.
$$

For 1% and 4% and negligible baseline decay during the pulse this is 46.21 mean emitted photons, where \(D_H-D_L=0.47247\). Both very short exposures and exposures long enough to saturate clicks at both settings have little leverage. This scan criterion uses the first-event model and absolute visibility at a fixed noise level.

The downstream switch cannot change the unconditioned upstream state in standard quantum mechanics when its effects are confined to the departing optical modes and there is no feedback. For any joint state \(\rho_{SF}\) of the spectator \(S\) and field \(F\) and any trace-preserving map \(\Phi_\eta\) on \(F\), \(\operatorname{Tr}_F[(I\otimes\Phi_\eta)\rho_{SF}]=\operatorname{Tr}_F\rho_{SF}\). An attenuation-dependent residual would require a physical influence on the asset, after controlling for reflected light, electrical pickup and feedback. A null tests the proposed spillover from the click. A selector that acts only on the measured ion and preserves all joint predictions can pass it. Emission-tied excess would likewise need independent calibration of direct photon reabsorption and other couplings before it could be identified as a new process. Detuning the asset from the optical transition provides a control on that ordinary reabsorption.

These two experiments establish how fluorescence carries a readable ion result and how a nanowire makes a pulse. They leave the origin of one realized outcome open. To make a proposed continuous selector testable at either stage, specify what physical variable it acts on and which joint or unconditional probabilities change, or give a model for concrete records that reproduces those probabilities. A count-rate fit or a fitted contrast decay alone cannot identify that coupling.

Run `python research/2026-12-outcome-selection/fluorescence_clock_check.py` with NumPy and SciPy. The verifier checks the source archive hash, refits the released points and curves, and checks the timing and count-thinning calculations. It accepts the Source Data ZIP as an optional argument.
