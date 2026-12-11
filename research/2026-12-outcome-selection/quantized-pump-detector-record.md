# Can the pump make a microwave detector outcome final?

**Result.** A pump that supplies energy to a microwave detector can keep a perfectly readable record of which counter converted the signal. In a lossless model with one pump photon initially in each counter, the conversion can leave one photon in each of two distinct output bands. One is emitted by the counter that fired. The other is the pump photon left in the counter that stayed quiet. A joint readout of those two photons can recover a Bell pair in the counters even though a path readout of either photon would reveal the detector label. This gives a test of sharp selection at conversion with the pump energy included.

## How a pump records the outcome

The [two-counter experiment](microwave-waste-record-eraser.md) uses the unwanted outgoing photon as an eraser. Lescanne et al. demonstrated the underlying conversion with a continuous drive. Their resonance identifies the energy supplied by the drive as the difference between the energy produced in a latch excitation and waste photon and that supplied by the signal photon. Here the pump is a quantum mode and the conversion is an isolated resonant pulse on stored modes. This is a proposed variant of the demonstrated resonance. The continuous-drive experiment does not establish the conversion efficiency of the added single-quantum pump or the two-counter readout. [Lescanne et al., Eq. 1 and Appendix C](https://doi.org/10.1103/PhysRevX.10.021038)

In arm \(j\in\{A,B\}\), \(b_j\) annihilates a signal excitation, \(d_j\) annihilates a pump excitation, \(w_j^\dagger\) creates a waste excitation, and \(\sigma_j^+\) excites the latch. Take the dressed mode frequencies such that \(\omega_b+\omega_p=\omega_q+\omega_w\). The resonant interaction is
\[
H_{I,j}=\hbar g\,d_j b_j\sigma_j^+w_j^\dagger+\mathrm{h.c.}
\]
It commutes with the free dressed energy. From one stored signal photon, a ground-state latch, vacuum waste and \(n>0\) pump photons, the interaction couples exactly two states with matrix element \(\hbar g\sqrt n\). With pulse area \(\theta=gT\), the conversion amplitude is \(-i s_n\), where \(s_n=\sin(\theta\sqrt n)\) and \(s_0=0\). Conditioned on conversion, the pump operator apart from the common phase is
\[
C_j=\sum_{n\ge 1}s_n|n-1\rangle_j\langle n|.
\]
Absorbing a pump photon and emitting a waste photon belong to the same energy-conserving transition. A stronger pump can increase the rate without determining which latch switched.

Use one incoming photon in a balanced superposition. Let \(\rho_p\) be the joint initial pump state and \(\eta_j=\operatorname{tr}(\rho_p C_j^\dagger C_j)\) the probability of conversion for an input wholly in arm \(j\). After coherent erasure of the waste path, suppose the pump is left unread. The visibility in the two-dimensional latch sector and the best phase-aligned Bell fidelity are
\[
V_p=\frac{2|\operatorname{tr}(\rho_p C_B^\dagger C_A)|}{\eta_A+\eta_B},
\qquad F_{\mathrm B}=\tfrac12(1+V_p).
\]
The two rates measure the norms of the converted pump states. The interference measures their overlap. Calibration of the rates gives no measurement of that overlap.

## Same click rates with different pump records

For pure pumps with exactly \(N\) total photons, write the initial amplitudes as \(c_n\) in \(|n,N-n\rangle\). After conversion, the vector components in \(|m,N-1-m\rangle\) are
\[
A_m=c_{m+1}s_{m+1},\qquad B_m=c_m s_{N-m},\qquad 0\le m<N.
\]
If the initial number split is dephased, the joint pump energy distribution and both single-arm pump states stay the same. The click rates stay equal to the values before dephasing. The overlap in the visibility formula vanishes because the two lowered number states from each initial number split are orthogonal. A calibrated random relative phase that is discarded implements this mathematical control.

One ordinary preparation is to split a fixed-number microwave state on a balanced hybrid. The amplitudes at zero relative phase are \(2^{-N/2}\sqrt{\binom Nn}\). In the limit \(\theta\sqrt N\ll 1\), both annihilation operators leave the same residual pump state up to phase. At the nominal square pulse \(\theta=\pi/\sqrt{2N}\), the conversion is strong and has
\[
\eta_A=\eta_B=1-\frac{\pi^2}{16N}+o(N^{-1}),\qquad
V_p=1-\frac1{2N}+o(N^{-1}).
\]
For the expansion, let \(M\) be binomial with parameters \(N-1,1/2\) and set \(x=2(M+1)/N\), \(y=2(N-M)/N\). The amplitudes are the square roots of the binomial weights times \(f(x)\) or \(f(y)\), with \(f(x)=\sin(\frac\pi2\sqrt x)/\sqrt x\). The efficiency is \(\mathbb E f(x)^2\) and the visibility loss is \(\mathbb E(f(x)-f(y))^2/(2\eta_A)\). The leading terms follow from \(f'(1)=-1/2\) and the binomial variance. Microwave hybrid operations with single photons have been demonstrated. [Lang et al.](https://doi.org/10.1038/nphys2612)

Exact overlap is possible at finite \(N\) by preparing the pump amplitudes to satisfy
\[
c_{m+1}s_{m+1}=e^{i\varphi}c_ms_{N-m}.
\]
For \(0<\theta\sqrt{N}<\pi\), the nonzero ratios determine a unique normalized solution for fixed \(\varphi\), up to an overall phase. The two successful conversions then leave the same normalized pump state and have equal efficiency. Tailoring photon-number amplitudes to remove controller entanglement has precedent in quantized control. Here the condition matches two different photon-subtraction paths, in a degenerate total-energy sector. [Goldberg and Steinberg](https://doi.org/10.1103/PRXQuantum.1.020306)

For example, the reproduction gives \(\eta_A=\eta_B=0.990630\) at \(N=1024\) with \(\theta\sqrt{N/2}=\pi/2-(\pi/(16N))^{1/3}\). The matched pump gives \(V_p=1\) at this efficiency. Its number-dephased control gives \(V_p=0\) at exactly the same efficiency.

More generally set \(\alpha=\theta\sqrt{N/2}=\pi/2-cN^{-1/3}\) for fixed \(c>0\). The weight ratio is \(p_n/p_{n-1}=(s_{N-n+1}/s_n)^2\). Expanding its logarithm around the midpoint and summing shows that \(z=(n-N/2)/N^{2/3}\) has limiting density proportional to \(e^{-\pi c z^2}\). In the ratio, both sine arguments have a mean of at most \(\alpha\sqrt{1+1/N}\). The sine difference identity then gives Gaussian decay in \(z\) uniformly for large \(N\), sufficient for convergence of the second moment. The rescaled conversion error converges to \(\mathbb E(c-\pi z/2)^2=c^2+\pi/(8c)\). Taking \(c=(\pi/16)^{1/3}\) minimizes this coefficient within this pulse family. The efficiencies approach one while the conditional overlap stays exactly one.

A finite square pulse cannot give unit conversion in both arms and a nonzero overlap when the pump is left unread. Unit efficiency restricts the occupied pump numbers in each arm to \(|s_n|=1\). A nonzero overlap requires coherence between adjacent initial splits \(n,n+1\), so two adjacent strictly positive pump numbers must satisfy that equality. It would require \((n+1)/n\) to be the square of a ratio of odd integers. The consecutive integers are coprime, so both would have to be squares, which is impossible for positive consecutive integers. The restriction also applies to mixed pumps by positivity, since a nonzero off-diagonal entry needs both associated diagonals to be positive. Jointly reading the surviving pump opens another route that reaches unit conversion in the ideal model.

## A two-photon eraser with one pump photon in each arm

Prepare the pumps in \(|1,1\rangle\) and use \(\theta=\pi/2\). In the ideal resonant model every incoming photon converts, with joint output
\[
\frac{|e_Ag_B\rangle|W_A\rangle|P_B\rangle+
e^{i\beta}|g_Ae_B\rangle|W_B\rangle|P_A\rangle}{\sqrt 2}.
\]
Here \(W_j\) denotes the single waste photon in arm \(j\), \(P_j\) the surviving pump photon in arm \(j\), and \(\beta\) the relative phase of the two conversion paths. The pumps start in a product state. Each remaining photon individually carries a perfect record of the latch label. The record in the pump survives the waste eraser and gives \(F_{\mathrm B}=1/2\) if the pump is left unread.

Release the waste photons into a balanced hybrid at the waste frequency and the remaining pump photons into another hybrid at the pump frequency. Match the two temporal modes within each band. A waste port with sign \(u\) and a pump port with sign \(v\), each in \(\{+1,-1\}\), herald the latch state
\[
\frac{|e_Ag_B\rangle+uv\,e^{i\beta}|g_Ae_B\rangle}{\sqrt2}.
\]
Each port pair has probability \(1/4\). Both bands are read before the latch analysis settings are chosen. Use every true pair of herald counts and correct the known \(uv\) sign in the latch phase data. On separate trials, measure the pump arms directly to test the predicted anticorrelation of surviving pump and excited latch. Mode mismatch, loss, extra input excitations and false heralds need their own calibration. Controlled microwave single-photon states and hybrid measurements are demonstrated ingredients. The additional hardware requirement here is a controlled single-pump-photon conversion in each counter with coherent release from both bands. [Wang et al.](https://arxiv.org/abs/1011.2862) [Lang et al.](https://doi.org/10.1038/nphys2612)

If each conversion already selects one latch by an actual projection, the post-conversion state is a mixture of product latch states correlated with the two outputs. Measurements on the photons can update the weights of that mixture. They cannot entangle the two latches. A conditional Bell fidelity above \(1/2\) would therefore exclude compulsory projection at this transition, given the calibrated preparation and readout. A mixture with a fraction \(f\) of such sharp selections among the accepted trials obeys \(F_{\mathrm B}\le 1-f/2\). A phase-dependent herald can test coherence across the conversion. The experiment leaves open any proposed selection at a later stage.

For a further control, take a number-dephased initial split with weights \(p_n\). In the residual pump space, measure the Fourier basis \(N^{-1/2}\sum_{m=0}^{N-1}e^{2\pi irm/N}|m,N-1-m\rangle\). The two residual pump paths from any given occupied split differ by one in \(m\). The conditional phase correction is thus common to all splits at fixed outcome \(r\). For positive conversion amplitudes the recovered visibility is
\[
V_{\mathrm{joint}}=
\frac{2\sum_n p_n s_n s_{N-n}}{\sum_n p_n(s_n^2+s_{N-n}^2)}.
\]
At \(N=2,\ p_1=1\), this basis is the ordinary two-port pump hybrid and the visibility is one. The [reproduction](quantized_pump_record_check.py) checks the resonant blocks, finite-pump amplitudes and phase heralds across 256 seeded settings and checks the four port pairs explicitly.
