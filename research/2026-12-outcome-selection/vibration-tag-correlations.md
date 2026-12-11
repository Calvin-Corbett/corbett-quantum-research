# A measured mechanical disturbance accounts for most pooled qubit coincidences

The public Kono et al. counts contain 12,697,600 simultaneous qubit snapshots and 20,595 snapshots in which both qubits were excited. Independently sampling two qubits from the same 1 ms vibration-phase bin predicts 17,793 joint excitations. Ignoring phase predicts only 2,889. Thus 84.2% of the pooled excess above independence comes from the two excitation probabilities peaking at the same phases. There is still a within-bin excess of about 2,802. The result gives a control for a prospective detector-selection experiment. Correlated apparent jumps can arise from an independently observable physical disturbance even when the qubits' outcomes are conditionally independent given that disturbance. [Kono et al., Fig. 3 and Fig. 6](https://doi.org/10.1038/s41467-024-48230-3), [source archive](https://doi.org/10.5281/zenodo.11034817).

## Identify the independent marker before interpreting a coincidence

The two superconducting qubits were read out synchronously with an accelerometer on the dilution refrigerator. The authors aligned repeated scans to a roughly 714 ms pulse-tube cycle. The thresholded snapshots distinguish ground from excited or leaked out of the ground state. They are occupancies, which can persist over several reads. They do not mark the onset of an individual excitation. In a separate intervention with the pulse tube off, a controlled hammer shock similarly excited both qubits. The authors also monitored their off-resonant microwave measurement chain and found no significant synchronized change in its transmission or background noise. These controls implicate the mechanical disturbance in the effect. The microscopic mechanism carrying it to each qubit, including the roles of material defects and quasiparticles, remained open. [Kono et al., Figs. 3, 6 and 7 and discussion](https://arxiv.org/abs/2305.02591).

I used the source table for the phase-resolved excitation statistics, with 714 rows of counts ordered $00,01,10,11$. The totals are $12{,}335{,}124$, $171{,}433$, $170{,}448$, and $20{,}595$, respectively. The pooled plug-in mutual information is $0.00278066$ bits, consistent with the paper's reported $0.0028$. The computation below uses signed covariance of the observed outcomes, which separates the phase term additively. This is a reanalysis of the published thresholded count table. It does not rerun the detector classification or count independent mechanical impacts.

## What phase matching changes

For phase bin $b$, write $N_b$ for its number of snapshots, $x_b,y_b$ for the two single-qubit excitation counts including joint excitations, and $j_b$ for the joint count. Independently drawing two outcomes within that bin gives $x_b y_b/N_b$ expected joint counts. Pooling phase bins first would use $XY/N$, where $X,Y,N$ are the totals. The signed excess decomposes exactly as

$$
J-\frac{XY}{N}
=\left(\sum_b \frac{x_b y_b}{N_b}-\frac{XY}{N}\right)
+\sum_b\left(j_b-\frac{x_b y_b}{N_b}\right),\qquad J=\sum_b j_b.
$$

The first term comes from the correlated phase dependence of the marginal probabilities. The second is the total conditional covariance in units of joint counts. This identity is descriptive on the measured table without a stochastic independence assumption.

| Time-bin width | Joint counts expected with matched phase | Excess from pooling phases | Within-bin excess |
| ---: | ---: | ---: | ---: |
| 1 ms | 17,793.06 | 14,903.89 | 2,801.94 |
| 3 ms | 17,605.51 | 14,716.33 | 2,989.49 |
| 5 ms | 17,234.95 | 14,345.77 | 3,360.05 |
| 10 ms | 15,957.09 | 13,067.91 | 4,637.91 |
| 25 ms | 13,045.84 | 10,156.66 | 7,549.16 |
| 50 ms | 12,878.15 | 9,988.97 | 7,716.85 |

The 1 ms table leaves a residual covariance $C_{\rm res}=2.20667\times10^{-4}$ per snapshot. The observed residual can include fluctuations in severity across cycles, timing variation within a bin, or correlations in readout. The archive table used here does not retain the per-cycle data needed for autocorrelation-aware uncertainty on this residual. Treating 12.7 million snapshots as independent would understate uncertainty if the readouts persist through the same episode.

## A quantitative calibration for any unresolved ordinary common cause

Let $Z$ describe the finely resolved disturbance and detector conditions within phase bin $b$. Suppose that given $Z,b$, the two readouts have no additional covariance. With excitation probabilities $p_i(Z,b)$, the conditional covariance in $b$ then equals $\operatorname{Cov}(p_0,p_1\mid b)$. Put $V_i=\sum_b (N_b/N)\operatorname{Var}(p_i\mid b)$. Cauchy-Schwarz within each stratum and across strata gives

$$
|C_{\rm res}|\le \sqrt{V_0V_1}.
$$

Consequently a common latent variation that accounts for the full observed residual must give a geometric mean of the two unresolved root-mean-square probability variations of at least $\sqrt{C_{\rm res}}=0.01485$. This is approximately 1.49 percentage points. A prospective experiment can estimate those variations from a calibrated mechanical marker and a separately calibrated response of each qubit. A correlation analysis after conditioning then has a bound based on an actual physical transfer function.

For the restricted hypothesis that the only unresolved variable is time $t$ within each nominal bin of width $h$, suppose separately measured excitation responses are Lipschitz with constants $L_i$. The conditional variance of $p_i(t)$ is at most $L_i^2\operatorname{Var}(t)$, by the independent-copy variance identity. Therefore

$$
|C_{\rm res}|\le L_0L_1 \frac{h^2}{4}.
$$

Use $h^2/12$ in place of $h^2/4$ if the calibration verifies uniform times within each bin. With the published residual and $h=1\,\mathrm{ms}$, the geometric mean of the slopes would have to reach $29.71\,\mathrm{s}^{-1}$ or $51.46\,\mathrm{s}^{-1}$, respectively. These are slopes of probability, equivalent to about 2.97 or 5.15 percentage points per millisecond. The plotted millisecond averages alone cannot bound sub-millisecond slopes. This is a requirement on a future measurement, not a rejection of sub-bin timing as an explanation.

## Test the physical transfer before calling the remaining signal an event law

Record each controlled mechanical pulse and its arrival at the chip with synchronized, independently calibrated sensors. Vary mechanical coupling while holding qubit preparation, bias and readout fixed. Interleave prepared ground and excited controls to measure any shock-dependent change in classifier errors. Count the outcomes once per prepared trial, preserving the full cycle identifiers. Compare paired outcomes within the same pulse histories to pairs from different cycles matched on their mechanical markers. Uncertainty must account for repeated observations within each cycle and variation between cycles. The point-value bounds above determine how tightly the residual amplitude and timing response must be characterized.

For the outcome-selection question, the qubit should carry a protected reference phase through the corresponding interval and be tested for phase survival conditional on an independently tagged disturbance. An accelerometer can locate a shock. It does not by itself prove which local excitation absorbed the energy or whether that local absorption forced a definite quantum outcome. That distinction requires a calibrated measurement of the local carrier, such as a phonon or quasiparticle probe, and a phase test that shares the same physical event. This data provides an example of an upstream physical cause and quantifies a substantial source of false attribution from pooled click correlations.

## Reproduce

Run the verifier with Python, NumPy and Requests.


```text
python vibration-tag-correlations.py
```

It reads the named count table with HTTP ranges and verifies the ZIP member CRC. It also accepts a local copy of the Zenodo ZIP as its sole argument. The script verifies the decomposition and timing bound on 500 synthetic controls.
