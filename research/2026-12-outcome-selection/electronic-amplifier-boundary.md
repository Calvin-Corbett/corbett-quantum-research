# Where does electronic amplification stop carrying quantum entanglement?

A cold Josephson amplifier can retain a quantum record in its signal and companion idler fields. The following transistor amplifier presents a different candidate for the transition. Tholén et al. measured 2.62 K of input-referred added noise at 7.62 GHz for their cryogenic high-electron-mobility transistor (HEMT) readout stage, with about 40 dB of gain. In a phase-insensitive Gaussian channel this gives **7.16 input-referred noise quanta versus the entanglement-breaking threshold of 0.50005 quanta**. The resulting microwave output cannot retain entanglement with an isolated reference in that model. This is an operational boundary before the digitizer. It does not specify whether or when the source actually selects one eigenstate. [Figure 2 and receiver calibration](https://doi.org/10.1140/epjqt5)

## What the calibrated single-port noise implies

Use $x,p$ with $[x,p]=i$ and vacuum covariance $I/2$. A phase-insensitive port with power gain or transmission $\tau$ takes the covariance $V$ to $\tau V+yI$. Its added covariance $y$ is output referred. Complete positivity requires $y\ge|1-\tau|/2$. Its entanglement-breaking threshold is

$$
 y\ge\frac{1+\tau}{2}.
$$

At equality there is an exact description as heterodyne readout of the input followed by preparation of a coherent state with displacement scaled by $\sqrt\tau$. The heterodyne result has the input covariance plus $I/2$, and the prepared state supplies the remaining $I/2$. Larger $y$ adds an independent classical Gaussian displacement. Below the threshold one can test entanglement with just a finite two-mode squeezed state, keeping one mode as the reference. If the reference variance is $v>1/2$, partial transposition gives a covariance with two identical real two-by-two blocks. Subtracting $I/2$ from either block gives determinant $(v-1/2)[y-(1+\tau)/2]$, so the partial transpose is nonphysical below the threshold. [Gaussian entanglement-breaking criterion](https://arxiv.org/abs/0802.0235)

For a high-gain receiver the threshold input-referred noise $y/\tau$ approaches 0.5 quanta. The published noise temperature is an equivalent input noise energy divided by $k_B$, so the measured added noise is $k_B(2.62~{\rm K})/(h\times7.62~{\rm GHz})=7.1643$ quanta. It is about 14.3 times the 40 dB threshold. Even if the gain is taken only to be at least unity, its threshold is at most one input-referred quantum. Placing a quantum-limited preamplifier before this stage can improve the input-referred readout precision of the full chain. Once an intermediate stage is entanglement breaking, the final signal still cannot convey input–reference entanglement. The published calibration is a narrowband gain and noise measurement. The channel conclusion uses the phase-insensitive Gaussian model. [Receiver noise and gain](https://link.springer.com/article/10.1140/epjqt5)

The same Gaussian output channel admits a continuum of different possible records. For any angle $\theta$, let $V_r=\tfrac12 R_\theta\operatorname{diag}(e^{2r},e^{-2r})R_\theta^{\mathsf T}$, where $R_\theta$ rotates the quadratures. A covariant Gaussian measurement with seed covariance $V_r$ gives the input phase-space distribution convolved with that Gaussian in its outcome statistics. Prepare an output with the same covariance and scale the measured displacement by $\sqrt\tau$. Add independent displacement noise of covariance $yI-(1+\tau)V_r$. This reproduces the given channel exactly whenever the added covariance is positive. The 14.3-fold margin allows $|r|\le\tfrac12\log[2y/(1+\tau)]\simeq1.33$ at every angle, including decompositions with measurement noise concentrated on quite different quadratures. Thus even a fully calibrated Gaussian output channel can certify loss of input entanglement while leaving the actual internal measurement record undetermined.

## Can keeping the idler rescue the record?

Let the upstream two-mode amplifier have power gain $G$, with vacuum or thermal occupation $\bar n$ on the idler input. Its output fields are $a'=\sqrt G\,a+\sqrt{G-1}\,b^\dagger$ and $b'=\sqrt G\,b+\sqrt{G-1}\,a^\dagger$ for the chosen pump phase. After this amplifier take independent phase-insensitive channels $(\tau_s,y_s)$ and $(\tau_i,y_i)$ on signal and idler. Both output lines are available for joint recovery. Define

$$
d_s=y_s-\frac{1+\tau_s}{2},\qquad
c_i=y_i+\frac{1+\tau_i}{2}.
$$

The two-output channel is entanglement breaking exactly when

$$
d_s+\frac{\bar n\,\tau_s(G-1)c_i}{c_i+\bar n\,\tau_iG}\ \ge\ 0 . \tag{1}
$$

With a vacuum idler, the criterion is simply $d_s\ge0$, independent of upstream gain and idler collection. If the downstream signal amplifier alone crosses the entanglement-breaking threshold, access to a clean idler still cannot rescue the original quantum record. This also holds with a thermal idler, for which the second term in (1) is nonnegative. When only the combined signal channel breaks entanglement because the *initial idler* added noise, the distinction matters. For example with $G=5$, $\bar n=0.25$, $\tau_s=\tau_i=1$ and $y_i=0$, the signal alone is entanglement breaking even at $y_s=0$. Joint entanglement remains possible up to the joint boundary $y_s=5/9$. At $y_s=0.30$ and reference squeezing $r=0.4$, the Gaussian partial-transpose test gives positive minimum eigenvalue $0.00803$ for the signal alone and negative $-0.03100$ for the joint output. This is a model prediction for a controlled thermal-idler test.

### Derivation of the joint criterion

Write the Gaussian model as $V\mapsto XVX^{\mathsf T}+Y$ with $X$ the vertical stack of $\sqrt{\tau_sG}\,I$ and $\sqrt{\tau_i(G-1)}\,Z$, where $Z=\operatorname{diag}(1,-1)$. The idler input enters through $L$ with blocks $\sqrt{\tau_s(G-1)}\,Z$ and $\sqrt{\tau_iG}\,I$. Thus $Y=(\bar n+1/2)LL^{\mathsf T}+\operatorname{diag}(y_s I,y_iI)$. Let $J$ be the single-mode symplectic matrix and $\Omega=J\oplus J$ the one on the two outputs.

Feed one arm of a two-mode squeezed state into the channel. Partial transposition of the reference turns the cross block into $\sqrt{v^2-1/4}\,X^{\mathsf T}$. In the uncertainty inequality, taking the Schur complement of the reference block $vI+iJ/2$ gives $Y+i(\Omega+XJX^{\mathsf T})/2$ exactly, for any $v>1/2$. A one-mode against two-mode Gaussian state is separable if and only if that partial transpose is physical. Separability for this finite squeezed probe suffices for the full channel: the probe has nonzero Schmidt coefficients at every number. Bounded filters on its reference recover every finite-dimensional maximally entangled test state. The corresponding channels preserve separability for all inputs of finite number support, and their limits give the unrestricted result by continuity in trace norm. [Gaussian separability for one mode against many](https://arxiv.org/abs/quant-ph/0009118)

Diagonalize $iJ$. Since $Z$ swaps its two eigenspaces, the test matrix decomposes into two blocks, each coupling opposite eigenspaces on signal and idler. In the block with eigenvalue $-1$ on the signal, the diagonal entries are $d_s+\bar n\tau_s(G-1)$ and $c_i+\bar n\tau_iG$. The off-diagonal magnitude is $\bar n\sqrt{\tau_s\tau_iG(G-1)}$. The idler diagonal is strictly positive, so its Schur complement is the left side of (1). In the other block let $u=G$, $w=G-1$. Its diagonals are $\tau_s(u+\bar n w)+y_s+(1-\tau_s)/2$ and $\tau_i(w+\bar n u)+y_i-(1-\tau_i)/2$. The two extra diagonal terms are nonnegative by complete positivity. The determinant of the block without those terms is $\tau_s\tau_i\bar n(u-w)^2\ge0$, since the off-diagonal magnitude is $(1+\bar n)\sqrt{\tau_s\tau_i u w}$. This other block places no additional restriction.

An explicit vacuum-idler calculation explains the limit. If the amplified signal is heterodyned with complex result $z$, the conditional operation from the original input into the idler has Kraus density, with integration measure $d^2z/\pi$,

$$
 K_z=\frac{1}{\sqrt G}\left|\sqrt{1-1/G}\,z^*\right\rangle_i
 \left\langle z/\sqrt G\right|_{\rm input}.
$$

This follows by projecting the signal arm of the squeezed number-state amplitudes onto $\langle z|$. It is a rank-one operation. Once there is a complete heterodyne readout of the signal in this description, the idler conditional on that readout is a prepared coherent state. The joint output is then compatible with a classical phase-space result and local state preparation. The equivalence does not require a physical heterodyne meter inside the transistor.

## An experiment distinguishing local noise from a source-selection trigger

Use a finite squeezed probe with an isolated reference to check both outputs before and after adding independently calibrated noise to the signal line. The thermal-idler example provides a control with signal-only loss of entanglement and joint recovery, followed by joint loss at the predicted noise level. For a qubit pointer instead, send an identical emitted pulse toward a cold coherent capture or toward a noisy receiver, with the route chosen downstream and reverse isolation verified. Measure unconditioned Ramsey phase on the source in both routes and correlate the reference or source with the accessible field outputs in separate ensembles. A local receiver channel changes the joint correlations while preserving the reduced source state. A state-independent downstream trigger that additionally projects the isolated source in its energy basis with probability $p$ predicts a further factor $1-p$ on its unconditioned Ramsey coherence, provided the comparison uses the same source-phase evolution and keeps every trial. The rule being tested in this comparison is the extra projection, not merely a noisy output.

Second moments alone cannot certify a general non-Gaussian receiver as entanglement breaking. For example, take a quantum-limited amplifier that retains entanglement with a finite reference probe. With a small probability, add a very large zero-mean displacement, using both quadratures symmetrically. The output can stay arbitrarily close in trace norm to the entangled one for that probe while the added covariance is made arbitrarily large. The Gaussian classification therefore motivates a calibrated channel test of this physical stage. It leaves room for the emitted microwave record to become operationally classical through ordinary electronics before a separate law specifying one final source outcome would have to act.

Run `python electronic_amplifier_boundary_check.py` with NumPy and SciPy. It checks (1) against the full finite-reference covariance condition, tests the rank-one readout expression in number states, and recomputes the published noise comparison and controlled example.
