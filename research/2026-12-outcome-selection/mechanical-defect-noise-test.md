# An individual defect carries mechanical phase noise that can be tested at matched energy loss

Bozkurt et al. stored a microwave qubit's phase in a mechanical oscillator and retrieved it to the qubit. The published oscillator-A data give $63.70\,\mu\mathrm{s}$ of Ramsey coherence, $560.80\,\mu\mathrm{s}$ after a Hahn echo, and $1.024\,\mathrm{ms}$ after two refocusing pulses. The same device has an independently measured defect resonance that is tunable with bias. A test on opposite sides of that resonance can separate two physical ways the defect changes the oscillator phase while keeping its participation in energy loss the same. [Bozkurt et al., Fig. 5](https://doi.org/10.1038/s41567-025-02975-w), [source archive](https://doi.org/10.5281/zenodo.15069397).

## What the material and phase measurements establish

A separate intervention by Chen et al. opened a microwave-frequency acoustic bandgap around defects in superconducting circuits. They reported fitted median excited-state lifetimes of $4.1\,\mu\mathrm{s}$ and $414\,\mu\mathrm{s}$ for two measured defect families, with the longer-lived family concentrated within the bandgap. For one shielded defect, the energy lifetime was $1100\pm200\,\mu\mathrm{s}$ while its Ramsey dephasing time was $0.91\pm0.05\,\mu\mathrm{s}$. Direct microwaves drove the defect before a swap to the transmon for population readout. These observations link the engineered phonon spectrum to defect energy loss and show that phase can decay on a very different time scale. This is a separate device from the mechanical-memory experiment. [Chen et al., Figs. 3–4](https://doi.org/10.1126/sciadv.ado6240), [arXiv copy](https://arxiv.org/abs/2310.03929).

For the mechanical memory, I refitted the source arrays with a damped sinusoid for Ramsey and weighted exponential fits for the refocused traces. Free-offset fits test sensitivity to the baseline. The single-excitation preparation is in the mechanical mode during the delay. The refocusing protocol makes short excursions back to the qubit for control and returns the state to the mechanical mode. The paper reports $T_1=25\pm2\,\mathrm{ms}$ for oscillator A. The table gives fit estimates, with no new experimental confidence intervals. [Bozkurt et al., Figs. 4–5 and Appendix J](https://arxiv.org/abs/2412.08006).

| Protocol | Published trace points | Fit coherence time | With an additional free offset |
| --- | ---: | ---: | ---: |
| Ramsey | 205 | $63.70\,\mu\mathrm{s}$ | Ramsey fit already includes an offset |
| Hahn echo | 36 | $560.80\,\mu\mathrm{s}$ | $538.93\,\mu\mathrm{s}$ |
| Carr–Purcell, two pulses | 33 | $1024.28\,\mu\mathrm{s}$ | $1095.51\,\mu\mathrm{s}$ |

Refocusing lengthens the fitted coherence time by a factor of 16.1. Under a non-amplifying, multiplicative model and an exponential CP2 envelope, the fitted rate left after subtracting $1/(2T_1)$ is $956\,\mathrm{s}^{-1}$. This is a central budget for every additional independent phonon-number projection during the mechanical dwell combined with ordinary unrefocused loss. It is neither a detection of such a projection nor a confidence bound. A real calibration needs the separate analysis of the time spent in the qubit and the mechanical mode.

A useful consistency check does not require specifying a frequency-noise spectrum. For stationary Gaussian accumulated phase and matched control baselines, call the phases in two consecutive half-intervals $X,Y$. They have equal variances. Ramsey accumulates $X+Y$ while echo accumulates $X-Y$. Let $V$ mean normalized positive coherence magnitude. Then

$$
V_R(t)V_E(t)=V_R(t/2)^4
$$

follows by adding the two Gaussian exponents. A common independent exponential loss, including $T_1$ coherence loss, cancels from this identity. At $t=160\,\mu\mathrm{s}$, the refitted exponential Ramsey envelope would imply $V_E=0.081$ under that Gaussian stationary model. The actual echo fit gives $0.752$. This compare uses normalized fits with the stated controls. It is a quantitative consistency failure of that description in the fitted range, consistent with the paper's independently motivated non-Gaussian fluctuator model. It cannot be repaired just by adding a common exponential selection clock. [Bozkurt et al., Appendix J, Figs. S13–S15](https://arxiv.org/abs/2412.08006).

## Change the coupling-noise sign at fixed defect participation

Fit details matter near the crossing. I used the frequency of the local dark ridge on the mechanical branch in the source spectroscopy map. Fixing the reported TLS slope to $0.30\,\mathrm{GHz/V}$, symmetric exclusions of the closest 5, 7 and 9 mV give fitted couplings of $0.552$, $0.546$ and $0.537\,\mathrm{MHz}$. The ridge RMS error is about $0.015\,\mathrm{MHz}$. The dark branch away from resonance constrains a ratio involving the slope and squared coupling. It does not independently resolve both parameters well. The fit therefore corroborates the reported coupling scale of about $0.5\,\mathrm{MHz}$ given the reported slope. [Bozkurt et al., Fig. 5b](https://arxiv.org/abs/2412.08006).

In the one-excitation Hamiltonian let $g$ be the coupling and $\Delta=\omega_m-\omega_d$ the oscillator-minus-defect detuning, with both expressed in angular frequency. The mechanical-like dressed mode has offset from its bare frequency

$$
s(\Delta,g)=\frac{-\Delta+\operatorname{sgn}(\Delta)\sqrt{\Delta^2+4g^2}}2
$$

away from the degeneracy. Its derivative with respect to defect frequency is

$$
P_d=\frac{\partial s}{\partial\omega_d}
=\frac12\left(1-\frac{|\Delta|}{\sqrt{\Delta^2+4g^2}}\right).
$$

This is precisely the participation of the defect in the dressed mode, and it is even in detuning. In the resolved-mode, weak-damping limit the ordinary energy loss is $(1-P_d)\Gamma_m+P_d\Gamma_d$, with $\Gamma_m,\Gamma_d$ calibrated for the two bare modes. The coupling derivative is

$$
\frac{\partial s}{\partial g}
=\frac{2g\,\operatorname{sgn}(\Delta)}{\sqrt{\Delta^2+4g^2}},
$$

odd in detuning. The sensitivity to bare mechanical frequency is $1-P_d$, which is also even. For $g/(2\pi)=0.5\,\mathrm{MHz}$ and $|\Delta|/(2\pi)=5\,\mathrm{MHz}$, the defect weight is 0.00971 on either branch, while a change in $g$ shifts the two frequencies in opposite directions. The stated voltage slope suggests biases about $\pm16.7\,\mathrm{mV}$ from the crossing. This example uses the measured device scale. It does not assert that fast gated sweeps are available on the published voltage line.

Use this symmetry to interleave four sequences at matched dwell time. Let $X=(1-P_d)\delta\omega_m+P_d\delta\omega_d$ denote the even frequency shift and $Y=[2g/\sqrt{\Delta^2+4g^2}]\delta g$ the sign-changing shift, after the deterministic frequency offsets have been removed.

| Sequence | First half / second half detuning | Midpoint phase refocus | Quasistatic phase per unit time |
| --- | --- | --- | --- |
| Ramsey | $+\Delta / +\Delta$ | No | $X+Y$ |
| Bias reversal | $+\Delta / -\Delta$ | No | $X$ |
| Bias reversal with echo | $+\Delta / -\Delta$ | Yes | $Y$ |
| Echo | $+\Delta / +\Delta$ | Yes | $0$ |

For quasi-static Gaussian $X,Y$ and matched exponential loss rate $h$, each normalized log loss is $L_j=h t+t^2\operatorname{Var}(Z_j)/2$, with $Z_j$ the final column. Thus $L_{\rm bias}-L_E=t^2\operatorname{Var}(X)/2$, $L_{\rm bias+echo}-L_E=t^2\operatorname{Var}(Y)/2$, and

$$
L_R-L_{\rm bias}-L_{\rm bias+echo}+L_E=t^2\operatorname{Cov}(X,Y).
$$

The parity of the response and the static sign cancellation hold at first order for arbitrary quasistatic noise. Interpreting the log losses as variances over a finite interval additionally uses the Gaussian or short-phase expansion. Given the non-Gaussian evidence in this device, check the latter with short windows and measure the complex phase statistics across longer windows. An independent defect sensor is needed to separate bare defect jitter from bare mechanical jitter within $X$.

A switch of detuning crosses resonance. Calibrate transfer during the switch or temporarily park the excitation while retuning. A linear Landau–Zener passage at the example coupling across a $10\,\mathrm{MHz}$ interval needs a sweep of roughly $10\,\mathrm{ns}$ or faster for below $1\%$ transfer between the bare modes in the infinite-sweep approximation. The actual finite sweeps and any parking control should be characterized with number-state inputs. The controls must keep energy loss, readout timing, and analysis visibility matched across the four sequences. Reversible phase accumulation is canceled selectively, while a sharp prior phonon-number projection cannot be undone by the phase inversion under calibrated number-conserving storage and phase-preserving retrieval. The test identifies how a particular ordinary defect can obscure phase. Establishing a process that chooses the final readout value requires evidence at that later stage. [Landau–Zener transition probability](https://arxiv.org/abs/0911.1917).

## Reproduce

Pass the cited Zenodo source ZIP to the verifier.


```text
python mechanical-defect-noise-test.py data.zip
```

The script uses NumPy and SciPy. It verifies the susceptibility and noise-separation equations on 500 synthetic parameter sets.
