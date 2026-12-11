# When does a magnetic detector register a spin?

A [related current-latch analysis](current-latch-gravity.md) asks whether the two magnetic signs can be distinguished by gravity when their instantaneous mass distributions agree.

A metastable magnet gives a concrete process for writing a macroscopic result. A tested spin biases the energy of thermal flips, the magnet leaves its ready state, and its magnetization settles into a long-lived positive or negative record. The model below gives two different timescales. The sequence of individual flips can carry substantial information before the magnet registers either result. The same calibrated switching behavior is also consistent with different amounts of quantum phase surviving, depending on what the bath stores. [Curie–Weiss measurement model](https://arxiv.org/abs/1107.2138)

## A finite magnet with a physical ready state and a sharp readout

Use the quartic Curie–Weiss magnet and condition on the preserved input spin label $s=\pm1$. For $N$ magnetic spins, $k$ of them up, put $m_k=2k/N-1$ and

$$ E_s(k)=-N J m_k^4/4-Ns h m_k . $$

In a heat-bath model a single spin flips with the logistic rate for its energy change. In units of the per-spin attempt rate, the aggregate upward and downward rates are

$$
 w_s(k,k+1)=\frac{N-k}{1+\exp[(E_s(k+1)-E_s(k))/T]},\qquad
 w_s(k,k-1)=\frac{k}{1+\exp[(E_s(k-1)-E_s(k))/T]} .
$$

These obey detailed balance with weights $\binom Nk\exp[-E_s(k)/T]$. Here $T$ is in energy units. The numerical example uses the published free-energy example $T=0.2J$ as a scale, starts from the ready value $m=0$, and applies a spin-dependent field $h=0.04J$. The spin-flip rates and the threshold $|m|\ge0.70$ specify this example. They are not inferred rates or a measured threshold from a physical device. The ready minimum disappears on the favored side when $h$ exceeds the maximum of $T\operatorname{atanh}m-Jm^3$ before the first barrier. The formula gives $h_c=0.035693J$ at $m=0.268003$, consistent with the source's free-energy calculation. [Free energy and first-order transition, Fig. 3.4](https://arxiv.org/pdf/1107.2138)

Track the first threshold crossing by making the threshold states absorbing in the calculation. This counts first passages. The physical magnet can still fluctuate later. To check whether it can hold a label after the input field is removed, separately compute the zero-field mean time from full positive magnetization to zero. If $k_0=N/2$ and $\pi_k$ is the equilibrium weight, the birth–death backward equation gives

$$
\mathbb E_N T_{k_0}=\sum_{k=k_0+1}^{N}
 \frac{\sum_{j=k}^{N}\pi_j}{\pi_k w(k,k-1)} .
$$

Its base-ten logarithm in attempt-time units is 17.72 for $N=64$ and 68.62 for $N=256$. These long mean lifetimes result from the ideal all-to-all free-energy barrier. They give a stability check inside the model, rather than a guarantee about every history starting at the readout boundary or an estimate for a real magnet.

## How the switch produces calibrated outcome frequencies

At time $t$ let $a(t)$ and $b(t)$ be the probabilities of reaching the correct and wrong thresholds on a known eigenstate input, and $u(t)=1-a(t)-b(t)$ the probability of no crossing. Reflection symmetry exchanges the positive and negative reports between the two input labels. A coupling that preserves the spin label and a readout of the magnet alone give diagonal effects on the input spin. If the input positive-label population is $p$, then

$$
\Pr(+)=p a+(1-p)b,\qquad \Pr(-)=p b+(1-p)a,\qquad \Pr(\emptyset)=u.
$$

This follows by applying the controlled dynamics to each input block and tracing the spin in the final magnet readout. Conditional on a click the positive probability is $p+(1-2p)b/(a+b)$, which approaches the desired Born probability as the latch discriminates the input. This derivation uses the quantum probability rule for the final readout and explains how the physical switch can implement that measurement. At any finite $N$ and finite time in this heat-bath model, either direction and silence have nonzero weight, because all interior spin-flip transitions in both directions have positive rates.

For $N=256$, $p=0.70$ and time 20, the branch-controlled detector gives positive, negative, and silent probabilities of 0.67512, 0.28934, and 0.03555. On the clicked trials the positive fraction is approximately 0.70. A different model, driving the same magnet by a fixed mean field $(2p-1)h=0.016J$, is below the switching threshold of the ready minimum. It instead gives a total click probability of only 0.00833 by that time. This is a testable distinction between branch-conditioned switching and a latch that responds to the initial mean alone. The numerical probabilities are predictions of the two stipulated rate models.

## Thermal flips can leave information before the threshold is reached

For a complete history $\omega$ of flip times and magnetizations up to time $t$, or until the first latch crossing, let $P_\pm(\omega)$ be its two calibrated probability densities. Their classical overlap is

$$ H(t)=\int d\omega\,\sqrt{P_+(\omega)P_-(\omega)} . $$

If different flip histories are recorded in orthogonal bath states, the amplitude for each shared history in the qubit off-diagonal block is at most the geometric mean of its two weights. Thus $H(t)$ bounds the phase recoverable from the source and magnet alone after discarding that bath record, relative to the initial phase. This uses no assumption of an additional exact spin projection. A shared jump operator for each transition with conditional amplitudes $\sqrt{w_\pm}$ attains the bound when deterministic history phases are aligned.

There is an exact finite-state evolution for $H$. Let $c_k(t)$ sum the geometric-mean amplitudes of all histories arriving at $k$. A jump from $k$ to $j$ supplies $\sqrt{w_+(k,j)w_-(k,j)}$. Waiting at $k$ gives diagonal rate $-(\lambda_+(k)+\lambda_-(k))/2$, with $\lambda_s=\sum_jw_s(k,j)$. The positive evolution is a common jump process with an additional killing rate

$$
K(k)=\frac12\sum_j\bigl(\sqrt{w_+(k,j)}-\sqrt{w_-(k,j)}\bigr)^2 .
$$

Summing $c_k$ gives $H$. Using only the final positive, negative or silent report instead gives the larger overlap $H_{\rm coarse}=u+2\sqrt{ab}$, by Cauchy–Schwarz on the sets of histories that share a report.

| Spins | Attempt-time units | No threshold crossing | Full history overlap | Final report overlap |
|---:|---:|---:|---:|---:|
| 64 | 0.5 | 0.9999999 | 0.7302 | 0.9999999 |
| 256 | 0.5 | >0.9999999 | 0.2840 | >0.9999999 |
| 1,024 | 0.5 | >0.9999999 | 0.00650 | >0.9999999 |
| 256 | 10 | 0.3197 | $8.0\times10^{-11}$ | 0.3197 |

At $t=c/N$, with fixed $c$, this separation has an exact limit. The number of flips in that window is dominated by a Poisson count of mean $c$, because the total rate never exceeds $N$. A finite fraction of $N$ flips is required for a latch. For the geometric-mean process the same domination holds, and $m$ remains near zero with probability tending to one. At $m=0$ the dimensionless killing rate divided by $N$ tends to $\tfrac12[1-\operatorname{sech}(h/T)]$. Therefore $H(c/N)\to\exp[-c(1-\operatorname{sech}(h/T))/2]$, while the coarse record remains silent with probability tending to one. For $c=120$ the limiting overlap is 0.30718. Bath information and macroscopic registration can thus separate parametrically.

## Test which part of the bath created the record

The calibrated flip rates alone determine the branch histories. They leave open whether an emitted bath mode distinguishes the two spin labels even for the **same** flip. If the two corresponding bath states overlap by $\zeta$, the off-diagonal jump term acquires that factor and the ordinary switching probabilities stay fixed. For $\zeta=0$ the first flip removes all coherence on histories containing a flip. For $\zeta=1$ and compensated phases the surviving weight is $H$. If the bath states for two alternatives of an emitted event are exponential single-quantum wave packets with intensity decay rate $\kappa$ and carrier-frequency separation $\delta\omega$, their overlap has magnitude $\kappa/\sqrt{\kappa^2+\delta\omega^2}$. In this energy model the two conditional energies for the same spin flip differ by $4h$, so $\delta\omega=4h/\hbar$ when the emitted quantum carries the full energy difference. A particular bath requires separate calibration of its frequency response and other outgoing modes.

Use a controllable bistable spin register coupled to a probe and calibrate the two flip and first-passage distributions on known labels. Interrupt the drive before typical threshold crossing. Compare source or protected-reference phase with and without coherent access to the emitted modes. A bath whose two spectra differ can remove phase at the same switching rates as one whose spectra overlap. Calibrate those spectra or erase their difference coherently before looking for extra loss. The full thermal history predicts loss of phase when it escapes, and barrier crossing predicts a persistent magnetization report. Whether nature also makes one unique outcome during these processes requires an additional physical law with a prediction distinct from the controlled dynamics and the ordinary bath record.

Run `python magnetic_latch_check.py` with NumPy and SciPy. It solves the finite birth–death and overlap generators, checks the early scaling, computes the retention mean, and compares the branch-conditioned and mean-field switch.

The [single-photon loss analysis](photon-loss-phase.md) applies the bath-record question to a measured cavity and derives a timing-resolved test at fixed energy loss.
