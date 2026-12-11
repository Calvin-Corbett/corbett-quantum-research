# Can quantum field fluctuations supply the missing detector correlations?

**Result.** A field can supply Bell correlations to two initially independent probes through two noncommuting local interactions at each probe. A classical Gaussian drive with the identical fluctuation covariance cannot do this. In the two-pulse model, a sharp outcome after the first interaction cuts the later Bell score, even though the first outcome frequencies alone are identical. Ordinary weak radiative gravity is far too small to supply the effect at the scale of the repo's example. This calculation isolates a physical source of joint correlations and a test of early selection. The step that makes a single final result actual remains open.

## Two local interactions with a shared field

At each station prepare a qubit in \(|0\rangle\) and couple it to a local bosonic mode. The first pulse is \(\exp(-ig Xq)\), followed after a hold by \(\exp(-i\ell Yp)\). Use \([q,p]=i\), and take the mode operators at different stations to commute. The same pulse sequences run before both stations choose their local Bell readouts. This is a mode model of operations restricted to two separated regions. A spacelike experiment requires the real pulse supports and subsequent measurements to satisfy the light-cone margins independently. Controlled displacements of this type have been realized in cavity–qubit systems. Entanglement transfer from a continuous-variable state and the single-interaction obstruction have separate precedents. [Eickbusch et al., conditional displacement](https://arxiv.org/abs/2111.06414) · [Son et al., entanglement transfer](https://arxiv.org/abs/quant-ph/0110151) · [Simidzija, Jonsson and Martín-Martínez, single-interaction obstruction](https://arxiv.org/abs/1803.11214)

For a local history with first and second Pauli labels \(a,b=\pm1\), the field operator is \(K_{ab}=e^{-ib\ell p}e^{-iagq}\). Set \(\Delta a=a-a'\), \(\Delta b=b-b'\), and \(\kappa=g\ell\). The overlap kernel follows from
\[
K_{a'b'}^\dagger K_{ab}=
e^{i\kappa(a+a')\Delta b/2}\,
e^{-i(g\Delta a\,q+\ell\Delta b\,p)} .
\]
The reduced detector state sums these kernels on the two stations against the probe vectors \(P_Y^bP_X^a|0\rangle\). For zero-mean Gaussian modes with symmetrized covariance \(V\), the expectation of the last exponent is \(\exp(-d^TVd/2)\), where \(d\) lists the weighted differences of the four labels. Replacing \(q_A,p_A,q_B,p_B\) with a classical Gaussian vector of covariance \(V\) preserves this factor exactly and removes the first phase. On each sample the classical model performs a product of local unitaries, so the result is a mixture of product states. The quantum phase in this calculation comes from the local field commutator. It is present even though the **cross-station** commutators vanish.

## What an actual early projection would change

After the first pulses, let a candidate first-event process sharply project \(X\) at each probe with independent probability \(s\) during the hold. This leaves the first \(X\) frequencies \(1/2,1/2\). In the history sum it multiplies entries with different first labels on a station by \(k=1-s\). Measuring \(X\) on a separate calibration trial after the first pulse cannot distinguish \(s=0\) from \(s=1\). The second pulse uses the surviving coherences to convert shared field correlations into a Bell signal.

Take an exchange-symmetric covariance with no \(q\)–\(p\) cross covariances. Write \(Q=\langle q_A^2\rangle\), \(C_q=\langle q_A q_B\rangle\) and likewise \(P,C_p\). Define
\[
\begin{aligned}
u&=e^{-2g^2 Q},&
u_\pm&=e^{-4g^2(Q\pm C_q)},&
v_\pm&=e^{-4\ell^2(P\pm C_p)},\\
J&=\sin(2\kappa),&
F&=\frac{J^2}{2}+kJu+\frac{k^2}{4}(u_-+u_+).
\end{aligned}
\]
Summing the history kernel gives the diagonal spin-correlation tensor
\[
T_{xx}=F(v_--v_+),\qquad
T_{yy}=\frac{k^2}{2}(u_--u_+),\qquad
T_{zz}=F(v_-+v_+).
\]
Putting \(J=0\) gives the classical Gaussian control. The maximum CHSH score for qubit projective measurements is twice the square root of the sum of the two largest squared entries of this diagonal tensor. [Horodecki et al., CHSH criterion](https://doi.org/10.1016/0375-9601(95)00214-N)

A full sharp intermediate projection at even one station makes the final probe state separable in this architecture. Conditional on the first recorded local label, the field has received a displacement and that probe is in a known \(X\) eigenstate. Its sole remaining pulse depends on the spectral value of one local field quadrature. Tracing that local mode leaves a mixture of product states between that probe and everything outside its station. This argument holds for arbitrary preparation of the two field modes. It applies to a sharp projection of \(X\) and to any mechanism with the same operative dephasing. It cannot detect a hidden early label that preserves the intervening coherence.

## Predicted scores and a controlled test

For the two-mode squeezed vacuum of parameter \(r\) transmitted with the same pure-loss efficiency \(\eta\) at each station,
\[
Q=P=\frac{1-\eta+\eta\cosh(2r)}2,\qquad
C_q=-C_p=\frac{\eta\sinh(2r)}2.
\]
Set \(g=\ell=\sqrt{\pi}/2\) so \(\kappa=\pi/4\). The lossless coherent score crosses 2 at \(r=1.78381\), corresponding to 15.49 dB in the squeezed joint quadrature. At \(\eta=0.99\) the crossing moves to \(r=1.99753\). Even the infinite-squeezing limit of these fixed pulses requires \(\eta>0.97178\). This is the mode transmission requirement for this particular sequence. Readout losses are a further experimental variable. No outcome-dependent acceptance or heralding after the settings is built into the score.

| Ideal mode transmission | Coherent pulses | Same classical covariance | Sharp projection on half the holds at each probe | Full sharp projection at both probes |
| --- | ---: | ---: | ---: | ---: |
| \(r=1\) | 1.72471 | 0.87205 | 1.31849 | 1.14338 |
| \(r=2\) | 2.04167 | 1.08023 | 1.54100 | 1.37411 |
| \(r=3\) | 2.11034 | 1.11283 | 1.58412 | 1.40872 |

In the ideal strong squeezing limit, the coherent score is \(3/\sqrt2\). The two-axis score with the sharp event model becomes \(2\sqrt2[1/2+(1-s)^2/4]\). It exceeds 2 only if the probability of a sharp projection at each probe is below 8.98%. At \(r=2\), the corresponding fraction is 3.17%. These statements assume the independently acting projection model and the calibrated coherent dynamics. With a constant proposed hazard during the hold, \(k=e^{-\Gamma T_{\rm hold}}\), and the hold scan provides a rate test. Calibrate the covariance before the kicks, interleave a deliberately dephased \(X\) control and a single-pulse control, and account for ordinary loss or dephasing during the hold. With a maximally mixed input probe, the isolated two-pulse calibration gives \(\langle Z\rangle=e^{-2\ell^2P}\sin(2\kappa)\). A random classical drive leaves that input mixed. The calibration uses only a single probe and can also be run on vacuum, since the free-field commutator is independent of its state. Ordinary decoherence during the hold can mimic the projection. The coupling sequence can be tested with engineered field modes before any gravitational implementation.

## A bound on ordinary radiative gravity in this role

In linearized quantum gravity a localized quadrupole can couple to smeared tidal curvature. If each pulse acts as a free radiative displacement, write the two conditional mode displacements as \(\pm\alpha_1\) and \(\pm\alpha_2\). Their commutator phase obeys
\[
|\kappa|=2|\operatorname{Im}\langle\alpha_1,\alpha_2\rangle|
\le \frac12\sqrt{N_{\Delta,1}N_{\Delta,2}},\qquad
N_{\Delta,j}=4\|\alpha_j\|^2 .
\]
Each \(N_{\Delta,j}\) counts the quanta in the **difference** of the two prepared branch waveforms for that pulse. The bound uses Cauchy–Schwarz in the free one-particle space. It even grants ideal alignment of the two displacements. It does not require the fields to begin in their vacuum. It constrains the ordinary radiative displacement mechanism, with no assumption about a new nonradiative noise law. Spacelike gravitational entanglement harvesting in other detector models has been studied using linearized quantum gravity. [Perche, Ragula and Martín-Martínez](https://doi.org/10.1103/PhysRevD.108.085025)

The [finite-duration radiation analysis](finite-time-soft-radiation-record.md) gives \(N_\Delta\le TE_\Delta/(2\pi\hbar)\) for a complete, zero-memory pulse of duration \(T\). The example with a mass-quadrupole difference of \(10^{-15}\,\mathrm{kg\,m^2}\) over \(1\,\mu\mathrm s\) gives \(E_\Delta=2.12\times10^{-49}\,\mathrm J\). Granting that budget to each pulse gives \(|\kappa|\le1.60\times10^{-22}\). In the symmetric two-pulse model the difference from the classical tensor is confined to the \(xx,zz\) entries and has Frobenius norm at most \(2(|J|+J^2/2)\). Since a change in the optimum CHSH score is bounded by twice this norm, the excess over the local bound is at most \(8|\kappa|+8\kappa^2\), or about \(1.28\times10^{-21}\) in that example. Thus a bath with arbitrarily strong shared Gaussian correlations cannot overcome the weakness of the prescribed radiative coupling in this architecture. The test leaves a detector clock driven by ordinary noise, and quantum correlations already shared by the incoming matter, as distinct possibilities. The missing single-outcome law must do more than supply those correlations.

**Reproduction.** Run `python coherent_field_detector_check.py` with NumPy and SciPy. The closed formula agrees with 480 Weyl-history controls including matched classical covariance, loss, pulse sign reversal, and full or partial early projection. An independent truncated-oscillator calculation checked 36 complete two-qubit density matrices. The largest entry difference was \(6.7\times10^{-15}\) in those controls. A separate single-probe history calculation checked 216 cases of the commutator calibration. No laboratory measurements were made.
