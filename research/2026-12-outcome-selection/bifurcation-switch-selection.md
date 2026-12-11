# Does the amplifier choose a path before it switches?

**Result.** A detector's switching statistics can distinguish an ordinary conditional measurement from a classical amplifier with one fixed rate driven by the initial mean signal. Switching statistics alone cannot distinguish a coherent conditional measurement from an already chosen hidden path. A phase rotation inserted between two unswitched readout pulses gives a separate quantitative test of that distinction. The maximum hidden exact-declaration fraction follows directly from the measured phase excursion and the two eigenstate calibrations.

## 1. Calibrate the two paths independently of any choice model

Use a binary qubit label \(\lvert0\rangle,\lvert1\rangle\). One readout pulse either switches or stays in the ready oscillator state, as in a Josephson bifurcation amplifier. Denote the result of no detected switch by \(N\). Prepare each eigenstate separately and measure \(s_j=\Pr(N\mid j)\). The detector is reset to the same initial state before each pulse, apart from the qubit. Keep the duration the same and test that the ready-state dynamics and readout are repeatable. The quantum-nondemolition (QND) assumption is that the no-switch operation sends each eigenstate projector \(P_j\) to \(s_jP_j\), up to calibrated errors. Every Kraus operator is then diagonal because the positive contributions on an eigenstate must lie in its one-dimensional subspace. Noise in the readout, including quantum or thermal activation over a barrier, is allowed in \(s_j\).

On preparation \(\sqrt{1-p}\lvert0\rangle+e^{i\theta}\sqrt p\lvert1\rangle\), the Born rule applied to the calibrated effect \(E_N=\operatorname{diag}(s_0,s_1)\) gives \(S=(1-p)s_0+ps_1\). The conditional label-1 population after \(N\) is \(p_N=ps_1/S\). If the same pulse is applied again with no intervening control, the joint silent probability is
\[
 P_I=(1-p)s_0^2+ps_1^2,\qquad
 P_I-S^2=p(1-p)(s_0-s_1)^2 .
\tag{1}
\]
An apparatus model that uses only the initial mean \(p\) to set one fixed no-switch probability \(q(p)\) for both reset pulses gives \(q(p)\) and \(q(p)^2\). It cannot match both measured probabilities when \(0<p<1\) and \(s_0\ne s_1\). If it may adjust \(q\) to approximate the two probabilities, it incurs a discrepancy of at least \((P_I-S^2)/3\) in one, by \(|q^2-S^2|\le2|q-S|\). The sharp smallest maximum error is \(q_*-S\), where \(q_*=[\sqrt{1+4(S+P_I)}-1]/2\), obtained by equating the errors for \(q\in[S,\sqrt{P_I}]\).

For a particular thermal activation hypothesis, suppose the barrier is interpolated linearly in \(p\), the temperature is common, and the eigenstate rates differ by a constant factor across the pulse. Then the integrated hazard is \((-\log s_0)^{1-p}(-\log s_1)^p\). It generally gives a different survival even for a single pulse. This is a test of the specified mean-barrier model rather than a derivation of actual Josephson activation rates. A model that instead updates the conditional population \(p_N\), or assumes a persistent latent label sampled with Born weights at the start, can reproduce (1). The switch counts alone give no way to choose between that latent-label explanation and coherent quantum filtering.

## 2. Use the second pulse to measure the surviving phase

Start in \(\lvert+\rangle=(\lvert0\rangle+\lvert1\rangle)/\sqrt 2\). After a first \(N\), write the unnormalized no-switch output as
\[
 \sigma_N=\tfrac12\begin{pmatrix}s_0&c\\c^*&s_1\end{pmatrix},
 \qquad |c|\le\sqrt{s_0s_1}.
\]
The complex \(c\) accounts for all inaccessible leakage and the calibrated phase from the first pulse. Measure joint two-silence probabilities with three settings between identical reset readouts. With \(I\) insert no rotation. With \(X\) swap the two basis states. In the third setting, apply a phase \(\phi\) and then a basis rotation mapping the chosen equatorial component into \(Z\). The ideal fixed-basis effect of the second pulse gives
\[
 \begin{aligned}
 P_I&=(s_0^2+s_1^2)/2, \qquad P_X=s_0s_1,\qquad
 \Delta_{\rm swap}=P_I-P_X=(s_0-s_1)^2/2,\\
 P_\phi&=S^2+\tfrac12(s_0-s_1)\operatorname{Re}(ce^{i\phi}),
       \qquad S=(s_0+s_1)/2 .
 \end{aligned}
\tag{2}
\]
Use the joint event \(N,N\) with all trial totals, not the probability within an accepted subset with potentially different counts. Scan \(\phi\) or use four quadrature phases to fit the sinusoid. Its peak-to-peak excursion \(A\) must obey
\[
 A=|s_0-s_1||c|,\qquad A^2\le 2P_X\Delta_{\rm swap}.
\tag{3}
\]
This consistency test uses directly observed switched and unswitched histories. Ideal coherent filtering saturates it. An early exact path projection on every first \(N\) gives \(A=0\) despite the same \(P_I\) and \(P_X\). Ordinary unread dephasing can also give zero, so only a recovered phase sets the positive constraint. The rotation and the choice of \(\phi\) occur after the interval in which the hypothesized path selection would have happened. Check that the first operation preserves the basis and does not carry a local drive that could regenerate an equatorial state after a hypothetical mark.

If the second analyzer has a nonideal effect \(E'\), calibrate it after the fixed basis rotation with the same reset procedure. For a phase gate \(Z_\phi\) before that rotation, the phase excursion is exactly \(4|\sigma_{N,01}||E'_{10}|\). This permits a separate correction of analyzer sensitivity rather than assuming the first pulse caused all of the phase loss. With nonidentical or imperfect operations, use the calibrated analyzer formula instead of the identical-pulse consistency check. A bounded instrument error can also be propagated by the triangle inequality on each two-pulse probability. Marked trials that can subsequently regain an equatorial component are outside the interpretation of a basis-preserving no-switch instrument, and can be checked by inserting intentional basis dephasing in control runs.

## 3. Bound a hidden event before the reported switch

Suppose the silent instrument is the sum of a no-mark instrument and one with a permanent, exact path mark that can be read by the hypothesized process, whether or not the lab can see it. Let \(m_j\) be the joint weight of \(N\) and that exact mark on input \(j\). An exact orthogonal mark has zero off-diagonal contribution after its record is ignored. Positivity of the remaining diagonal-Kraus Gram matrix then requires
\[
 |c|^2\le (s_0-m_0)(s_1-m_1).
\tag{4}
\]
Conversely the residual matrix may be realized as such a completely positive map whenever it is positive, and the two sharp mark channels then add the missing diagonals. For a balanced input the largest joint probability \(m\) of an unreported exact mark is therefore
\[
 m\le S-
 \begin{cases}
 |c|, & |c|\le s_{\min},\\[2pt]
 \tfrac12(s_{\min}+|c|^2/s_{\min}), & |c|>s_{\min},
 \end{cases}
 \qquad s_{\min}=\min(s_0,s_1).
\tag{5}
\]
For \(s_{\min}=0\) positivity forces \(c=0\) and the first branch of the formula applies. To see sharpness, minimize the average residual diagonal \((x_0+x_1)/2\) with \(x_0x_1\ge|c|^2\) and \(x_j\le s_j\). Set both to \(|c|\) if the caps permit it. Otherwise saturate the smaller cap and set the other to \(|c|^2/s_{\min}\). Divide (5) by \(S>0\) to bound the hidden fraction conditioned on no switch. If the phase reaches its ideal ceiling then \(m=0\), even when acquiring the first \(N\) substantially changes the estimated populations.

## 4. Choose a measurable switching strength

For ideal identical pulses, \(A_{\rm id}=|s_0-s_1|\sqrt{s_0s_1}\). Over all diagonal no-switch probabilities the maximum is \(2/(3\sqrt3)=0.3849\), at \(s_{\max}=1,\ s_{\min}=1/3\). A stronger switch is not always a better test of the timing of selection because few coherent histories remain silent. For constant calibrated switching rates \(\lambda_1>\lambda_0\), write \(s_j=e^{-\lambda_j t}\). The optimal pulse length is
\[
 t_*=\frac{\log[(\lambda_0+3\lambda_1)/(3\lambda_0+\lambda_1)]}{\lambda_1-\lambda_0}.
\tag{6}
\]
It follows by maximizing the difference of the two exponentials in \(A_{\rm id}\). Use a duration scan rather than (6) when the readout ramp makes the instantaneous rates nonconstant.

Mallet et al. operated a transmon with a sample-and-hold Josephson bifurcation amplifier. For their two-readout setting they reported approximately \(83\%\) maximum switching contrast, with a 40 ns sample and an optimized 120 ns gap between pulses to clear the resonator. That contrast would predict a \(0.3444\) joint-probability difference between \(I\) and \(X\) in the ideal reset and QND model, and a minimum \(0.0574\) mismatch for the fixed mean-response model in (1). These are predictions for new controls based on one published calibration, not values measured in that paper. As a separate illustration, their shelved readout gives total preparation/readout errors of \(2\%\) and \(6.5\%\) on the two eigenstate inputs. Treating those endpoints as effective no-switch probabilities \(0.98,0.065\) gives ideal phase excursion \(0.2309\), and a midpoint survival error \(0.2681\) for the specific Arrhenius interpolation. The larger published contrast used a different pulse and a shelving step. Relaxation and readout leakage from either setting must be calibrated before using (5). [Mallet et al., Fig. 2 and Readout Pulses](https://arxiv.org/abs/1005.5615)

Katz et al. already showed conditional reversal of a weak tunneling measurement in a superconducting phase qubit using two no-tunnel outcomes and a swap. That verifies the physical possibility of the coherent no-switch update in a related detector. The proposed phase-scan comparison uses the latching detector as its own analyzer and quantifies a hidden exact mark separately from the survivor populations. It addresses selection *before* a switch. A conclusive rule for the actual switch still requires an account of the detector and its output degrees of freedom, beyond their Born-calibrated count probabilities. [Katz et al.](https://doi.org/10.1103/PhysRevLett.101.200401)

Run [the check](bifurcation_switch_selection_check.py) with Python, NumPy, and SciPy. It reproduces 238 history, instrument, and optimization cases.

The [magnetic detector model](magnetic-latch-history.md) separates a first macroscopic switch from earlier information in the microscopic bath and solves both dynamics for a single specified latch.
