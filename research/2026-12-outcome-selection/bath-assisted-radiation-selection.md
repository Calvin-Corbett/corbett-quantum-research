# Does a trapped excitation choose an outcome when it gives energy to a bath?

**Result.** A passive bath provides a concrete microscopic release mechanism. An escaped photon of lower frequency can be accompanied by a quantum that carries the missing energy into the bath. The ideal release spectrum has a red–blue asymmetry fixed by the bath temperature, while a sharp atom-occupation jump adds a symmetric component. Two matched frequency measurements can bound that component without knowing the bath's coupling strength. A separate interference experiment can ask whether the energy split itself left an irreversible outcome.

## 1. Release the bound excitation through an energy-conserving transition

Use the [atom–waveguide bound state](bound-radiation-selection.md) with bound frequency \(\omega_0\), hopping frequency \(J\), atomic occupation operator \(P=|a\rangle\langle a|\), and atomic probability \(Z\). Its atomic spectral density \(\rho_a(E)\) on \((-2J,2J)\) is even in the scattering detuning \(E\) from \(\omega_0\). Let \(W(x)=Z\rho_a(x)\) for \(0<x<2J\). Use \(\hbar=1\) in the rate formulas.

Couple \(P\) weakly to a separate stationary bath with interaction \(\lambda P\otimes B\), where \(B\) is Hermitian and its mean is absorbed into the calibrated emitter frequency. Define
\[
 S_B(\nu)=\int_{\mathbb R}dt\,e^{i\nu t}\langle B(t)B(0)\rangle.
\]
The positive-frequency part is the bath's capacity to absorb energy. In a spectral decomposition the bath contribution contains \(2\pi|\langle m|B|n\rangle|^2\delta(\nu-(E_m-E_n))\), weighted by its starting populations. A transition from the bound state to a scattering mode of detuning \(E\) has squared system matrix element \(W(|E|)\) per unit detuning. Energy conservation forces the bath change to \(-E\). In the weak-coupling, long-hold golden-rule limit, the differential rates for red and blue photons at detunings \(-x,+x\) are
\[
 R_r^{\rm bath}(x)=W(x)\lambda^2 S_B(x),\qquad
 R_b^{\rm bath}(x)=W(x)\lambda^2 S_B(-x).
\]
There are no positive-rate blue transitions in the zero-temperature stationary limit for this bath. With a monitorable bosonic bath initially in vacuum and a coupling linear in its mode operators, a red photon at \(\omega_0-x\) is accompanied in the one-transition sector by one bath quantum at \(x\). The frequencies sum to the original excitation frequency. The interaction conserves the combined energy on shell. It changes the energy of the emitter and waveguide alone, as required by the bound-state obstruction. The transition populates a dressed scattering state and can supply an energy mark at an external detector. An assumption that the bath has already made one such mark irreversible is additional. Quantum noise spectroscopy uses this positive–negative frequency asymmetry. Circuit experiments have resolved transitions driven through an operator that would act as dephasing in the bare basis. [Clerk et al., quantum noise and measurement](https://doi.org/10.1103/RevModPhys.82.1155). [Slichter et al., dressed dephasing](https://doi.org/10.1103/PhysRevLett.109.153601).

## 2. Use the blue side to constrain a sharp local jump

Consider the local physical jump \(L=\sqrt{\gamma}P\) from the [bound-state calculation](bound-radiation-selection.md). To first order it adds \(W(x)\gamma\) to **each** side. For an equilibrium bath at inverse temperature \(\beta\), exchanging the starting and final eigenstates of the bath gives \(S_B(-x)=qS_B(x)\) with \(q=e^{-\beta x}\). With explicit constants the exponent is \(-\hbar x/(k_BT_{\rm bath})\). Write \(r=R_r/W\) and \(b=R_b/W\), using efficiency-corrected rates. In a matched frequency pair with \(q<1\),
\[
 \boxed{\gamma=\frac{b-qr}{1-q}.}
\]
The unknown positive bath spectrum cancels. As \(q\) tends to one, experimental error is amplified. The cold limit is \(b=\gamma\). At \(g/J=1/2\) in the bound-state example, \(Z=2/3\) and the integral of \(W\) over the whole positive band is \(1/9\), so the ideal total rate of excess blue photons is \(\gamma/9\).

For a mixture of independent equilibrium baths at temperatures no greater than \(T_{\max}\), write \(q_{\max}=e^{-\hbar x/(k_BT_{\max})}\). Allow any nonnegative bath spectral strengths. The total normalized thermal sides \(u,v\) satisfy \(0\le v\le q_{\max}u\). Consequently the sharp feasible interval for a symmetric rate when \(r\ge b\ge0\) is
\[
 \max\left(0,\frac{b-q_{\max}r}{1-q_{\max}}\right)\le\gamma\le b .
\]
The interval is tight under those assumptions. For \(\gamma<b\) with \(r>\gamma\), a bath with ratio \((b-\gamma)/(r-\gamma)\) and calibrated red strength \(r-\gamma\) explains the remainder. The zero ratio corresponds to vacuum. The endpoints follow by continuity if that remainder vanishes. For a finite matched frequency bin with positive lower edge \(x_{\min}\), divide the two integrated rates by the common integral of \(W\) and use the \(q_{\max}\) evaluated at \(x_{\min}\). The resulting inequalities remain valid. Exact cancellation for a known temperature requires frequency-resolved weighting by \(q(x)\), with matched and calibrated transfer functions. An excess symmetric rate can also come from ordinary classical drive or technical phase noise, including the exact generator equivalence in the preceding note. A positive residual diagnoses a source outside the specified equilibrium baths.

## 3. Calibrate leakage caused by switching

Prepare the bound state and the bath independently, and allow a weak calibrated interaction pulse \(w_T(t)=w(t/T)\) on \(0<t<T\). The real envelope \(w\) has compact support and integrable \(m\)-th derivative. At second order in the bath coupling, the vacuum bath contribution to a blue probability density is
\[
 p_b^{\rm sw}(x)
 =\lambda^2 W(x)\int_0^\infty \frac{d\nu}{2\pi}
 S_B(\nu)\left|\widehat w_T(x+\nu)\right|^2 .
\]
The sum \(x+\nu\) appears because both the photon and bath have gained energy compared with their input energies. The control can supply that energy. The Fourier transform of the envelope obeys \(|\widehat w_T(y)|\le T^{1-m}\|w^{(m)}\|_1/|y|^m\), by integrating by parts after scaling time. For \(x>0\),
\[
 p_b^{\rm sw}(x)\le
 \lambda^2 W(x)T^{2-2m}\|w^{(m)}\|_1^2
 \int_0^\infty\frac{S_B(\nu)}{2\pi(x+\nu)^{2m}}\,d\nu ,
\]
provided the integral is finite. This is a perturbative bound for the controlled dark baseline, with no claim of an exact zero blue rate for an abruptly switched interaction. Use frequency bins that stay away from zero and vary the hold with proportionally smoothed ramps. For example, \(m=2\) gives a \(T^{-2}\) upper envelope for this spurious blue probability, while a persistent weak sharp-event law gives a blue probability proportional to \(T\). The scaling comparison is valid while the total release probability remains small and independently measured background drifts are accounted for. Related limits on detailed balance with finite-duration detection are known. [Fewster, Juárez-Aubry and Louko, finite-time thermal response](https://arxiv.org/abs/1605.01316).

## 4. Test whether the exchange made a definite energy split

The red–blue rates test the mechanism that changes the energy. They give no measurement of coherence between different compensating splits of the same total energy. To test that, use a controlled bosonic bath port and coherently retain two separated red photon bands with their matched bath bands. For a practical two-mode test, use two narrow passbands in each output and select matched pairs by a coherent parity check or use a source and filtering that restrict the support to matched pairs. Measuring which band passed before the coherence test would remove the signal. Use calibrated mode selection to identify one normalized mode per band. Any uncollected frequency or other tag can reduce the observed coherence and does not enter as a positive control.

Two retained alternatives are \(|1\rangle=|r_1\rangle|b_1\rangle\) and \(|2\rangle=|r_2\rangle|b_2\rangle\), with the same total pair frequency in the narrow-band energy-matched limit. The coherent transition permits superposition across the two pairs. A sharp physical event that has already picked its branch sends their joint state to a mixture of definite bands. In the accepted matched subspace, let the measured populations be \(p,1-p\) and coherence \(c=\langle1|\rho|2\rangle\). Coherent bin mixing on both ports after the hold, scanning the sum of the two analyzer phases, extracts \(2|c|\) as the correlation fringe amplitude. Mix each pair of bands with internally calibrated relative phases, which needs coherent control at their frequency separation. Postselection must precede this phase choice or be setting independent. The proposed early event must act on the two retained alternatives, and the later path to the analyzers must preserve each band until those controlled mixing operations.

If fraction \(f\) of the accepted data is from an earlier irreversible selection, that subensemble contributes zero to \(c\). The remaining trace \(1-f\) can contribute at most \((1-f)/2\). Thus \(f\le1-2|c|\). When the accepted populations are unequal, the sharp stronger bound uses \(m=\min(p,1-p)\). If \(m<|c|\) then \(f\le1-m-|c|^2/m\). Indeed the positive unselected block of diagonals \(a,d\) must obey \(ad\ge|c|^2\), with \(a,d\) bounded by the data populations. Its smallest possible trace is \(2|c|\) when both can be set to \(|c|\), and \(m+|c|^2/m\) when the smaller allowed diagonal is below \(|c|\). A diagonal selected remainder reaches the bound in either case. These are limits among the retained pairs. An irreversible mark confined to lost trials would require separate efficiency accounting.

The passive bath thus supplies a specific energy-carrying process that can start a detector record. An observation of both outgoing frequencies establishes that energy was transferred. An interference measurement on the same two ports can separately test the proposed loss of coherence at that transfer. Neither measurement has been run for this model. The calculation leaves open a single-outcome law that preserves the joint coherence until the final record is made.

Run `python bath_assisted_radiation_check.py` to verify the rate bounds, finite-pulse control and bin-coherence calculation.
