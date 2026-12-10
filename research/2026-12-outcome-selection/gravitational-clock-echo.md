# Can a gravitational clock record trigger an outcome?

[Calvin's gravity question I80](https://github.com/Calvin-Corbett/corbett-quantum-research/blob/06e382385059ecff9c633b7d45173dc65c11660a/research/2026-12-gravity-ideas/CALVIN_IDEAS.md#i80--if-gravity-is-everywhere-every-quantum-thing-is-being-measured) identifies an internal clock as a possible path record. [I12](../2026-09-catalog/CALVIN_IDEAS.md#i12--reverse-delay-cancel-or-amplify-noise-to-expose-components) proposes reversing a coupling to expose components of the noise. Combining them gives a test of a gravitational trigger. Prepare a clock that can carry path information, then exchange the two paths so that the clock carries the same elapsed time on either branch. Full interference recovery would bound the probability of any irreversible path selection during the round. Residual loss in this experiment is shared by an objective path jump and ordinary white phase noise.

## 1. Use two clock preparations with the same mean energy

Take a path interferometer with two prescribed trajectories in a weak static field. Relative proper time is

$$
\Delta\tau \simeq c^{-2}\int_0^T
\left[\Phi(x_0)-\Phi(x_1)-\tfrac12(v_0^2-v_1^2)\right]\,dt .
$$

An internal Hamiltonian $H_{\rm int}$ evolves the clock along each trajectory. If the clock starts in $\rho_{\rm int}$ and is ignored at recombination, the complex path coherence relative to its input value, apart from a calibrated path phase, is

$$
C=\operatorname{tr}\big(\rho_{\rm int}e^{-i H_{\rm int}\Delta\tau/\hbar}\big).
$$

This is the known clock-interferometry visibility. The specified physical trajectories determine the elapsed times. The lab frame is a convenient way to calculate them. [Zych et al., 2011](https://doi.org/10.1038/ncomms1498). [Pikovski et al., 2015](https://doi.org/10.1038/nphys3366). [Pikovski et al., 2017, reference frames and proper time](https://doi.org/10.1088/1367-2630/aa5d92).

Use an ideal three-level clock with energies $E_0-\Delta$, $E_0$, and $E_0+\Delta$. Alternate two preparations in the same geometry:

- Center energy eigenstate $\lvert E_0\rangle$. The visibility $\lvert C\rvert$ equals 1 in the ideal clock model.
- Balanced clock $(\lvert E_0-\Delta\rangle+\lvert E_0+\Delta\rangle)/\sqrt{2}$. The visibility is $\lvert\cos\theta\rvert$, where $\theta=\Delta\Delta\tau/\hbar$.

The preparations have identical mean internal energy, and therefore identical mean contributions to the mass through $E/c^2$. At $\theta=\pi/2$ the balanced clock states associated with the two paths are orthogonal. A clock measurement could distinguish the paths if performed at that time. During the echo leave the clock unread and exchange the paths halfway through the run. If each arm experiences the same total proper time, including exchange and recombination, the joint clock and path state factorizes again. Both preparations then yield unit visibility. For illustration, a full clock splitting $2\Delta/h=4.3\times 10^{14}$ Hz and a stationary height difference of 1 m under $g=9.81$ m/s² give the first no-swap zero at about 10.65 s. These are illustrative parameters for the ideal control, with the clock, trajectories, and their coherence requirements to be established for any apparatus.

## 2. Put an actual gravitational jump in the model

Consider a binary path jump triggered by a stationary rate $\Gamma$ that depends on the geometry. For a concrete gravitational benchmark, use $\Gamma=\kappa G\|\mu_0-\mu_1\|_C^2/\hbar$, where $\|\delta\mu\|_C^2=\iint \delta\mu(r)\delta\mu(s)/|r-s|\,d^3r\,d^3s$, the mass profiles are smooth, and the constant $\kappa$ fixes the rate convention. The clock-independent rate is the first approximation. The rate dependence follows the regularized Diósi–Penrose form for dephasing. The following jump rule is an additional model premise. [Diósi, 1987](https://doi.org/10.1016/0375-9601%2887%2990681-5). [Penrose, 1996](https://doi.org/10.1007/BF02105068).

For an initial path state $a\lvert0\rangle+b\lvert1\rangle$, posit the first actual event at the first tick of a Poisson process with rate $\Gamma$. Use projectors onto the two instantaneous path packets and take the jump operators to be $J_i=\sqrt{\Gamma}P_i$. A jump of label $i$ projects the joint state onto that packet and its clock state. A classical register that receives this jump label would provide a readout. Such a register requires a physical coupling in a complete theory. Between jumps the specified transport acts coherently. Ideal path exchange swaps the physical packets, so label the winner by its initial arm throughout transport. Since $J_0^\dagger J_0+J_1^\dagger J_1=\Gamma I$, the normalized no-event evolution follows the same transport, the survival probability is $e^{-\Gamma T}$, and the probability of an event by $T$ with initial-arm label $i$ is $(1-e^{-\Gamma T})|a_i|^2$. The event postulate selects one path per jump history, with Born weights conditional on an event in this clock-independent model. The gravitational rate supplies a waiting time. The projectors, law for the mark, and reality of a single jump history are supplied assumptions.

The mass difference changes sign under exchange and its Coulomb norm is unchanged. The jump term therefore attenuates the path coherence by $e^{-\Gamma T}$ in either sequence, in the ideal static holds with equal integrated rate. Once an event has selected one path, subsequent swaps transport that path. They produce no two-path interference. For uniform clock-independent prior visibility $V_0$ and independent phase noise with visibility $V_\xi$, the predicted echo visibility is $V_0 V_\xi e^{-\Gamma T}$. A calibrated lower bound $R_{\min}$ on $V_{\rm echo}/(V_0 V_\xi)$ gives a bound $1-R_{\min}$ on the event probability in this model, subject to the calibration and rate assumptions.

### Test a trigger tied to how much the clock knows

Run a second echo with each hold lasting the first no-swap zero time, about 10.65 s per half in the illustration. The clock states are orthogonal immediately before the exchange, and coincide at the end. On separate runs terminate the sequence at the midpoint and measure the two conditional clock states. The ideal pure-clock trace distance during an uninterrupted hold or echo is $D(t)=|\sin\theta(t)|$, where $\theta(t)$ ramps from zero to $\pi/2$ in the first half and back to zero in the second half. A law that makes a permanent path choice the instant $D=1$ predicts zero late path interference on this sequence. Measuring only a shorter echo that never reaches $D=1$ would leave that law untested.

A finite-rate variant uses $\Gamma_d$ while $D(t)\ge d$, with $0<d<1$, and zero otherwise. Here $D(t)$ is calculated from the transported no-event clock states. This model takes the dependence of the trigger on clock distinguishability as an additional premise. The time above threshold in the ideal equal holds is

$
L_d=T\left(1-\frac{2}{\pi}\arcsin d\right).
$

Its survival factor is $e^{-\Gamma_d L_d}$. A calibrated recovery bound $R_{\min}>0$ therefore gives $\Gamma_d\le-\log R_{\min}/L_d$. All known path transport or leakage should be included in establishing that bound. Experimental uncertainty in $D(t)$ can be propagated by using a lower bound on the time above threshold.

### Control for the clock's own mass contribution

As an illustrative extension, let the clock-energy shift change only the overall mass multiplying the fixed spatial profiles, with no energy transitions. A block-diagonal jump model with rates $\Gamma_i$ in the energy sectors has an averaged path coherence in each energy block attenuated by its own rate. If $M$ is the total mass at the center level and $\varepsilon=\Delta/(Mc^2)$, rates for the side levels are $\Gamma_\pm=\Gamma_0(1\pm\varepsilon)^2$. Write $x=\Gamma_0T$. With ordinary phase noise factored out, the balanced-clock coherence is then

$$
C_{\rm bal}
=\tfrac12\left[e^{-x(1+\varepsilon)^2-i\theta}
              +e^{-x(1-\varepsilon)^2+i\theta}\right].
$$

At a perfect echo its visibility relative to the center-level visibility is

$$
e^{-x\varepsilon^2}\cosh(2x\varepsilon)
=1+(2x^2-x)\varepsilon^2+O(\varepsilon^4)
$$

at fixed $x$. Thus the mean-energy-matched control cancels the first-order change of the rate, while a clock can still change the no-swap visibility by order unity. This estimate assumes the same spatial shape in the three energy levels. Changes of shape, recoil, and external fields from clock control pulses would need their own calculation.

## 3. Test finite-memory noise with the same exchange

Let $\xi(t)$ be ordinary stationary zero-mean Gaussian differential phase noise, in angular-frequency units. Let $y(t)$ be the sign of the phase coupling in the initial-arm frame. An exchange reverses that sign. For exponential covariance $\sigma_\xi^2 e^{-|t-s|/\tau_c}$, Gaussian averaging gives

$$
-\log V_\xi =\frac12\int_0^T\!dt\int_0^T\!ds\,y(t)y(s)\sigma_\xi^2 e^{-|t-s|/\tau_c}.
$$

For the no-swap run, $y=1$. For one centered swap, $y=1$ on the first half and $y=-1$ on the second. The two exponents are

$$
\begin{aligned}
\chi_{\rm no\,swap}
 &=\sigma_\xi^2\tau_c\,[T-\tau_c(1-e^{-T/\tau_c})],\\
\chi_{\rm echo}
 &=\sigma_\xi^2\tau_c\,[T-3\tau_c+4\tau_c e^{-T/(2\tau_c)}-\tau_c e^{-T/\tau_c}].
\end{aligned}
$$

The second result is twice the same-half contribution minus the integral over opposite halves, using the symmetry of the square of integration. The ratio is $T/(6\tau_c)+O((T/\tau_c)^2)$ for $T\ll\tau_c$. Measuring both sequences as a function of hold time tests a finite-memory noise model. Faster balanced exchanges extend the test. For a finite spectral measure, the two opposite signs in each short pair force its Fourier filter toward zero at every fixed frequency, and its magnitude is bounded by $T$. Dominated convergence then makes the Gaussian dephasing vanish in the ideal rapid-exchange limit. [Fourier transform noise spectroscopy, including Ramsey and echo filters](https://doi.org/10.1038/s41534-024-00841-w).

If $C_\xi(t-s)=2\Gamma\delta(t-s)$ instead, then $\chi=\Gamma T$ in both runs since $y(t)^2=1$. This noise gives the same averaged path and clock state as the clock-independent Poisson jump after the same sequence. In each interval the phases or jumps preserve the same diagonal blocks and attenuate the same off-diagonal blocks. The controls above rotate the clock conditionally and permute the path blocks. Hence varying the input weights, holding times, or ideal swaps in this protocol preserves the equivalence without access to an additional record or a noise control.

## 4. What the experiment would decide

| Observation | Inference within the proposed controls |
|---|---|
| The balanced clock loses visibility without swapping and recovers it after swapping, with the center-energy run stable | This is the predicted reversible gravitational clock record. With an independently confirmed distinguishable midpoint record, the calibrated recovery tests a trigger based directly on that record. |
| Both preparations show extra no-swap loss that decreases with shorter exchange spacing | The loss has an echo-sensitive component. Its dependence on timing can test a finite correlation time. |
| Both retain calibrated loss with a clock echo and an independently bounded slow noise contribution | The residual can be used to constrain the rate of the jump benchmark. Ordinary fast phase noise remains a competing explanation. |

The experiment checks the claim that gravitational clock information itself makes a branch actual. If coherently removing a fully distinguishable clock record restores interference, any rule that made a permanent choice as soon as that record became distinguishable would fail in that regime. A separate [record-erasure experiment](gravity-record-erasure-test.md) addresses objective classicalization of a gravity probe when the probe can itself be controlled coherently. This clock protocol avoids assuming that control and tests a different proposed source of the outcome.

The exponential-noise exponents were checked against independent integration over the two hold intervals, with maximum absolute discrepancy $6.2\times10^{-16}$ across four hold times. The clock phase and mass correction were checked with explicit three-level evolution blocks, and the above-threshold dwell was checked against a piecewise numerical time integral. The binary jump and phase-noise channels were compared for several input weights and rates. These are calculations under the stated assumptions.
