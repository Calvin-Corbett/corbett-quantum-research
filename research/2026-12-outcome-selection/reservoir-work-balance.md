# Can ordinary reservoir dynamics mimic a detector selection clock?

A stable charge can change the potential seen by nearby fermions after the first electron has already moved. Those fermions can carry away phase information even when the charge stays fixed. In a newly reported cold-atom realization, changing the impurity–reservoir interaction changes the late echo decay rate by **a factor of 4.2** across the plotted settings. I used the measured rates to constrain a simple setting-independent selector and derived a bounded work-spectrum test for the extra broadening that this selector would predict. The cold-atom data measure the reservoir dynamics, while the forward–reverse work test is proposed. [Rautenberg et al., December 2026 preprint, Fig. 5](https://arxiv.org/abs/2612.11478).

## What the measured reservoir decay means

Rautenberg et al. couple one state of a cesium impurity to a lithium Fermi gas while the other state acts as a weakly interacting reference. Their late spin echo loses phase with no need for a detector latch. A functional-determinant calculation at finite temperature describes the response in their apparatus. It predicts that thermal dephasing obscures a clean Anderson-orthogonality power law. The underlying mechanism is the gas evolving differently in response to the two impurity states. It provides a concrete example of how a physical phase decay can arise during a hold. [Preprint, sections II–III](https://arxiv.org/abs/2612.11478).

I read the six experimental centers and their vertical error bar endpoints directly from the vector inset in Fig. 5. The ordinate is logarithmic. The dimensionless rate is $\Gamma\tau_F=\hbar\Gamma/E_F$. These centers come from the authors' echo fits at late times. Point estimates and plotted endpoints do not include uncertainty in the equilibrium model or a joint covariance among settings.

| Interaction $1/(k_Fa)$ | $\Gamma\tau_F$ | Plotted interval |
|---:|---:|---:|
| −1.0848 | 0.03933 | 0.03844–0.04023 |
| −0.6234 | 0.07102 | 0.06855–0.07348 |
| −0.2004 | 0.12467 | 0.11783–0.13151 |
| +0.0050 | 0.16494 | 0.12528–0.20460 |
| +0.1980 | 0.10328 | 0.06627–0.14030 |
| +0.3888 | 0.06428 | 0.05873–0.06984 |

Assume a proposed extra selection is Poisson, consumes all recoverable phase on the chosen runs, and multiplies every measured echo by the same $\exp(-\gamma t)$. If the ordinary late-time rate is nonnegative in each of these settings, then $\gamma\tau_F$ is at most the smallest total rate. Its central ceiling is 0.03933. With the upper plotted endpoint for that setting it is 0.04023. The result only addresses a common additive rate in these late holds. A process whose rate follows the microscopic coupling, or acts mainly during the initial pulse, can evade that particular comparison. These gas data cannot calibrate a silicon latch's reservoir.

## Work balance gives a different observable

For a sudden change from a Hamiltonian $H_A$ to $H_B$, prepare equilibrium for the initial Hamiltonian in each direction. The forward characteristic function can be read by Ramsey interferometry as $\operatorname{Tr}(\rho_A e^{iH_A t/\hbar}e^{-iH_Bt/\hbar})$. For the ordinary process, let $P(x)$ be the forward work density at $x=W-\Delta F$, and $Q(x)$ the reflected reverse work density at the same centered work. Microscopic reversibility gives $P(x)=e^{\beta x}Q(x)$, with $\beta=1/(k_B T)$. This is the quantum fluctuation relation underlying the proposed comparison. Separate energy-resolved measurements can also check whether the Ramsey Fourier spectrum agrees with the physical work histograms. [Dorner et al., qubit work interferometry](https://doi.org/10.1103/PhysRevLett.110.230601).

Under the specified independent exact-selection clock, recovered coherence in both timed Ramsey signals acquires the factor $e^{-\gamma |t|}$. Their Fourier spectra $P_\gamma,Q_\gamma$ are convolutions with the same symmetric Cauchy density $K_s(x)=s/[\pi(x^2+s^2)]$, with energy width $s=\hbar\gamma$. The convolution is also produced by ordinary exponential decay in the measurement chain. The work test needs independent controls for such broadening. For example Gaussian energy readout error with variance $\sigma^2$ gives the known corrected balance

$$
P_\sigma(x)=e^{\beta x+\beta^2\sigma^2/2}Q_\sigma(x+\beta\sigma^2).
$$

Completing the square in the convolution proves the shift. This control uses known readout variance and should be verified with both quench directions. [Watanabe, Venkatesh and Talkner, Gaussian work-error correction](https://doi.org/10.1103/PhysRevE.89.052116).

An uncalibrated ordinary bath or apparatus could also broaden the spectra. The distinct prediction here is the amount by which a common Cauchy factor must break the original work balance in a **finite, measured energy range** for an independently bounded ideal work band. It does not require estimating an exponential moment in an unmeasured tail.

## Finite-window prediction for a constant selection rate

Assume the ordinary work spectra each have at least $1-\epsilon$ of their weight in $[-B,B]$. This is a separate calibration requirement, through a finite spectrum or tail measurements before testing the candidate. Choose a positive-work interval $[a,b]$ with $b>a>B$. Define the bounded statistic

$$
D_{[a,b]}=\int_a^b\left[\sigma(\beta x)Q_\gamma(x)-\sigma(-\beta x)P_\gamma(x)\right]dx,
\qquad \sigma(z)=(1+e^{-z})^{-1}.
$$

With the ordinary equilibrium spectra in place of the broadened spectra, $D_{[a,b]}=0$ by work balance. For any $x>B$ and any in-band work $y$, the Cauchy value lies between $K_s(x+B)$ and $K_s(x-B)$. Work outside the band can add at most $\epsilon K_s(0)$ to either density. The logistic weights are monotone in opposite directions, so a shape-independent lower bound for the broadened case is

$$
D_{[a,b]}\ \ge\
(1-\epsilon)\left[
\sigma(\beta a)\int_a^b K_s(x+B)dx
-\sigma(-\beta a)\int_a^b K_s(x-B)dx
\right]
-\epsilon\,\sigma(-\beta a)(b-a)K_s(0).
$$

This bound is useful where its right-hand side is positive. It holds for any in-band work profiles and arbitrary out-of-band shapes satisfying the stated mass bound. In the illustrative units $B=E_F$, $T/T_F=0.2$, $s=0.04E_F$, and $[a,b]=[1.4,3]E_F$, it gives $D_{[a,b]}\ge0.002097$ for $\epsilon=0$, and $D_{[a,b]}\ge0.002083$ for $\epsilon=0.001$. These are synthetic design values. The figure's measured gas-decay rate sets the scale of the illustration. No finite band or reverse work spectrum has been established for that gas experiment.

## Control in a charge detector

Hold the dot charge fixed while changing its capacitive coupling to an engineered, independently calibrated few-mode electronic environment. Prepare the bath in equilibrium separately for the two directions. Use a protected reference to obtain the complex Ramsey signal and interleave independent energy measurements. Include a delayed pulse with the detector coupling idle to bound Ramsey readout tails, and calibrate thermal preparation, finite trace duration, and any conventional Lorentzian width. Choose the work band and the test interval before comparing the spectra. The bounded statistic can use raw per-shot weights if independent work is measured in single shots.

A timed phase loss with no accompanying change in the independently measured work would show up as a discrepancy between the Ramsey spectrum and the energy measurement. A discrepancy also present in the direct energy data calls for checks on equilibrium preparation, reversal of the drive and energy exchanged with the apparatus. The Cauchy-tail calculation tests the specific constant-rate, independent selector and separates its proposed signature from an ordinary equilibrium reference. It leaves mechanisms that alter the work relation in other ways open.

## Reproduce

Run `python reservoir-work-balance.py 2612.11478.pdf` with NumPy 2, SciPy and PyMuPDF, using the December 7 arXiv PDF. The verifier checks the finite-band inequality with and without leakage and the Gaussian shift on 128 synthetic work pairs.
