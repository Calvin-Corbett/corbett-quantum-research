# Does a superconducting phase slip make the detector outcome actual?

**Result.** A \(2\pi\) change in superconducting phase can produce a quantized voltage signal in a photon detector. The same kind of winding change also participates in coherent tunnelling in isolated circuits. A candidate law that actually localizes the circuit's winding has a separate signature: it drives equal upward and downward transitions between energy levels, including excitation from the ground without an applied drive. Published fluxonium relaxometry gives an indicative upper bound of about \(690\,\mathrm{s}^{-1}\) on one explicitly defined, highly resolving localization law in the effective two-level regime. A winding echo can directly test a proposed sharp event during a coherent transfer.

## 1. When a phase slip becomes a detector signal

[Jodoi et al.](https://doi.org/10.1103/n295-rfl8) recorded voltage pulses from an optically illuminated, current-biased Ti/Au superconducting film. Their measured pulse areas cluster near integer multiples of \(\Phi_0=h/(2e)\), as expected for vortex traversal. The leading component can be resolved separately from a slower resistive contribution in two-component pulses. At \(5\,\mu\mathrm A\), \(6\) mK and a mean incident pulse of ten photons, the reported 445 ns electrical decay is a readout time constant. It is distinct from the time of the underlying vortex motion. The source uses laser pulses. The quantized response by itself supplies no phase-coherence measurement before readout. [Experimental details and interpretation](https://arxiv.org/html/2607.13664v1).

The Josephson relation integrates to \(\int V\,dt=\Phi_0=2.06783\times10^{-15}\ {\rm V\,s}\) for one slip. At approximately fixed branch current the electrical work of a positive slip is \(I_b\Phi_0\). At \(5\,\mu\mathrm A\) this is about 0.0645 eV, or 7.94% of a 1526 nm photon's energy. This is a scale estimate for work supplied by the bias circuit. It is not a measurement of the full energy partition or an assumption that all of the work reaches the readout.

[Astafiev et al.](https://doi.org/10.1038/nature10930) observed coherent mixing of different flux-quantum states in a loop with a nanowire constriction. [De Graaf et al.](https://doi.org/10.1038/s41567-018-0097-9) demonstrated interference of phase-slip amplitudes in a device with multiple constrictions. Those are different operating regimes from an illuminated, biased detector. They distinguish a change of winding in a coherent Hamiltonian from a process that measures the new winding. A law that claims a sharp selection in the optical detector needs a physical condition that makes its phase slip different, such as the creation of a distinct excitation in a reservoir. The candidate below tests an extra localization step directly.

## 2. A localization law predicts symmetric energy transitions

Let \(|i\rangle\) be the circuit energy eigenstates. Define an event at rate \(\gamma\) with possible output labels \(r\) and positive, Hermitian measurement operators \(K_r\) that are functions of the winding coordinate, with \(\sum_r K_r^2=I\). A mark \(r\) has probability \(\operatorname{tr}(K_r^2\rho)\) at an event. The model posits that one mark becomes a physical outcome, with post-event state \(K_r\rho K_r/\operatorname{tr}(K_r^2\rho)\). Conditional on no event the state follows the ordinary Hamiltonian. For the unconditioned ensemble the extra generator is \(\gamma(\sum_r K_r\rho K_r-\rho)\).

A ground-state preparation followed by a very short hold directly tests this extra step. For a preparation in energy state \(i\), the initial rate of transition to any different state \(j\) from the extra generator is \(\gamma A_{ji}\), where
\[
A_{ji}=\sum_r|\langle j|K_r|i\rangle|^2=A_{ij}.
\tag{1}
\]
This initial-slope statement does not require secular averaging or a two-state approximation. Summing all population outside the ground gives slope \(\gamma(1-A_{gg})\). The positive upward rate can be checked before a bath returns an excitation to the ground. In contrast, an ordinary thermal bath in equilibrium has upward-to-downward rate ratio \(\exp(-h f_{01}/k_BT)\).

In a rate fit restricted to the two lowest levels, write \(s=\gamma A_{eg}\), with \(u,d\) the observed upward and downward rates. Both include the same \(s\). Nonnegativity of the other rates gives \(s\le\min(u,d)\). If the ordinary bath obeys the independent calibration \(r=u_{\rm bath}/d_{\rm bath}\), then
\[
s=\frac{u-rd}{1-r},\qquad
u=\frac{p_e^\infty}{T_1},\quad d=\frac{1-p_e^\infty}{T_1}.
\tag{2}
\]
In the expression for \(s\), assume \(r<1\) and that the only two contributions are the calibrated bath and this localization channel. The same measurement at several independently calibrated temperatures tests whether the inferred \(\gamma\) is consistent when the change in ordinary thermal rates is taken into account. Inferring a bath temperature from \(p_e^\infty\) in the same run gives no independent subtraction. The bound from nonnegative rates still applies in the two-level fit.

## 3. Two actual circuit calibrations

**Fluxonium with small transitions to higher levels.** At half a flux quantum, let \(x\) denote phase relative to the center of the double well. For the standard phase Hamiltonian \(H=-4E_C\partial_x^2+E_L x^2/2+E_J\cos x\), use the smooth sign readout
\[
K_\pm(x)=\sqrt{\frac{1\pm\tanh(x/\ell)}{2}}.
\]
It can mark the sign of persistent current with high accuracy on the localized combinations of the first two eigenstates. For the ground state, the mean energy added by one event is exactly
\[
\Delta E_g
=4E_C\int|\psi_g(x)|^2\sum_{\pm}|K_\pm'(x)|^2\,dx
=\frac{E_C}{\ell^2}\,\langle g|\operatorname{sech}^2(x/\ell)|g\rangle .
\tag{3}
\]
The potential commutes with the measurement operators. In the kinetic energy the initial gradient contribution is unchanged and the cross term cancels by \(\sum_r K_rK_r'=0\). A mathematically sharp half-line projection is a singular limit. When \(\psi_g(0)\ne0\), the energy per event grows as \(2E_C|\psi_g(0)|^2/\ell\) as \(\ell\) goes to zero. Finite resolution avoids imposing that singular projection on a physical circuit.

[Wang et al., device G](https://doi.org/10.1103/PhysRevApplied.23.044064), report \(T_1=1.168\) ms in Fig. 3(a), fitting separate ground and excited preparations with a common rate. They infer an effective population temperature \(18.7\) mK and quote \(f_{01}=197\) MHz. This corresponds to \(p_e^\infty=0.37623\) and two-level rates \(u=322.1\,\mathrm{s}^{-1}\) and \(d=534.1\,\mathrm{s}^{-1}\). The time-averaged \(T_1\) in Table I is a different number, 1.070 ms. Table I gives \((E_C,E_J,E_L)/h=(1.212,5.315,0.547)\) GHz. The bare circuit with those parameters gives a gap of 206.61 MHz. It therefore serves as a matrix-element estimate rather than an exact fit of the measured transition. Adjusting only \(E_J/h\) to 5.41656 GHz to match 197 MHz changes \(A_{eg}\) at \(\ell=0.5\) from 0.46896 to 0.47016. The rate conversion uses the measured 197 MHz.

| Resolution \(\ell\) (rad) | Correct sign on localized input | \(A_{eg}\) per event | Ground to levels above \(e\) | Ground energy added \(\Delta E_g/h\) |
| ---: | ---: | ---: | ---: | ---: |
| 0.125 | 99.43% | 0.4882 | 0.798% | 0.4151 GHz |
| 0.500 | 99.16% | 0.4690 | 0.329% | 0.1278 GHz |
| 1.000 | 97.74% | 0.3930 | 0.430% | 0.1064 GHz |
| 2.000 | 91.28% | 0.2333 | 0.716% | 0.0949 GHz |

For \(\ell=0.5\) the positive measured upward-rate budget gives \(\gamma\lesssim687\,\mathrm{s}^{-1}\) if the two-level rate fit describes the hold and other upward rates are nonnegative. Using \(T_1\) alone gives \(913\,\mathrm{s}^{-1}\). These are model-dependent point budgets, with no raw population counts or uncertainty interval inferred from the paper. The circuit calculation gives leakage probabilities of 0.33% from the ground and 1.72% from the first excited state per candidate event at that width. A precision measurement should resolve that leakage using initial slopes or an expanded rate model. For size comparison, a model setting \(\gamma\) equal to the 197 MHz tunnel splitting expressed as a rate would add \(9.24\times10^7\,\mathrm{s}^{-1}\) to the upward slope. A spectral splitting is an energy divided by \(h\). Equating it with a localization rate is an additional hypothesis.

**Constriction-based phase-slip qubit.** [Purmessur et al.](https://doi.org/10.1038/s41467-025-66348-w) give a fluxon Hamiltonian with diagonal inductive energy \(E_L(m-\Phi_{\rm ext}/\Phi_0)^2/2\), hopping \(-E_{s,1}/2\) over one winding, and hopping \(+E_{s,2}/2\) over two. Their Device A fit gives \((E_L,E_{s,1},E_{s,2})/h=(34.4,1.03,0.05)\) GHz. In this discrete description the exact candidate winding readout is \(K_m=|m\rangle\langle m|\); then (1) is the overlap \(\sum_m|\langle m|i\rangle|^2|\langle m|j\rangle|^2\).

| Flux bias \(\Phi_{\rm ext}/\Phi_0\) | Calculated \(f_{ge}\) | \(A_{ge}\) | \(A_{ef}\) |
| ---: | ---: | ---: | ---: |
| 0 | 17.2006 GHz | 0.000889 | 0.4990 |
| 0.40 | 3.5919 GHz | 0.04095 | 0.000020 |
| 0.48 | 1.2374 GHz | 0.34513 | 0.000118 |
| 0.50 | 1.0283 GHz | 0.49977 | 0.000225 |

At zero bias, the two excited states largely consist of opposite-current windings with a calculated separation of 80.71 MHz. A strong winding event would mix that doublet with almost 50% probability. Its ground-to-first-excited probability is only 0.089%. Moving to half flux increases the latter by a factor of 562, with the sensitivity now between the lowest states. A zero-flux \(g/e\) lifetime alone is therefore a poorly conditioned test of localization. Compare the two differently sensitive transitions, or compare the early ground-excitation slopes as flux approaches one half. Neither the 562-fold contrast nor an added heating rate at those positions was measured in this reanalysis. They are predictions for the model using the reported Hamiltonian. Reported operation and lifetimes in that paper center on the integer-flux point.

The [calculation](phase_slip_event_check.py) compares four phase-grid spacings and boundary sizes with a finer reference and checks both 17- and 25-winding truncations. The continuous heating identity was checked by direct gradient integration. For the winding model the energy change from the transition matrix agrees with removing just the off-diagonal Hamiltonian contribution. An independent numerical check used 160 seeded Hermitian readout instruments and rate pairs. It confirmed (1) and (2) to residuals \(1.3\times10^{-14}\) and \(5.2\times10^{-13}\), respectively. These checks validate the calculations under their assumptions.

## 4. Test a sharp event during one coherent transfer

Use the phase-slip circuit near the crossing of two windings. Prepare one definite winding and coherently tunnel for a time \(\pi/(2\Omega)\) under \(\hbar\Omega X/2\). The winding occupation weights are now equal. Apply a phase shift of \(\pi\) between the two winding states and perform the same tunnelling interval. A relative phase shift changes the sign of \(X\) under conjugation, so this undoes the original transfer for winding populations. A short calibrated detuning pulse can implement the phase shift. Read winding only after the echo. The two-level approximation, pulse calibration and leakage should be verified in the same circuit. This is a proposed test, distinct from the published measurements above.

Under an ideal echo the original winding returns with probability one. If a single complete winding projection acts at the midpoint, the return probability is \(1/2\). More generally let \(U(t)\) be the ideal evolution from the start up to a candidate trigger time, including the controls already applied. If a single projection on the winding basis occurs then, the remaining echo maps it to an original-winding return probability of \(\sum_m|\langle m|U(t)|0\rangle|^4\). In the two-level example this is \(1-\sin^2(\theta(t))/2\), where the accumulated rotation angle increases from 0 to \(\pi/2\) and decreases back to 0. This follows by multiplying the probability for the label on the forward leg by its probability of returning under the matched inverse.

For a model with one exponentially timed projection at rate \(\gamma\) and no further events after the first, starting the clock at the beginning of the echo gives a return loss
\[
1-P_{\rm return}=\frac{\Omega^2}{\gamma^2+4\Omega^2}\big(1-e^{-\pi\gamma/\Omega}\big).
\]
The result comes from averaging the time-dependent loss over the first-event density \(\gamma e^{-\gamma t}\). The echo can miss an arbitrarily fast one-shot event if it occurs before both windings are occupied. Turning on the proposed interaction only during a hold at equal occupation removes this ambiguity. The mixing Hamiltonian can be held near zero during the test hold if the proposed trigger survives that control, or the changing occupations can be included in the timing kernel. Direct matrix propagation and quadrature verified 240 times and rates with residual below \(4\times10^{-16}\).

A useful controlled comparison would prepare each energy eigenstate and measure upward and downward slopes, including any higher-state population, at two biases with very different \(A_{eg}\). Run the winding echo with the same localized disturbance enabled and disabled and with intentional winding dephasing as a control. This would test a physical trigger that claims to act as the slip forms. A normal-looking quantized pulse or decay curve can also result from ordinary dissipation. The transition symmetry, its flux dependence, and a loss of coherence under a controlled intervention together give a prediction a proposed mechanism must satisfy.
