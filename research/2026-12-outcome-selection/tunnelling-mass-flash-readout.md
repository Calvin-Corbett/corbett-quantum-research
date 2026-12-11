# Can tunnelling make a gravitational mass flash read quantum phase?

**Result.** A position-localizing event can read part of an encoded quantum phase if detector tunnelling first converts that phase into a position difference. With constant tunnelling and uncoordinated clocks, the events generically leave both source outcomes possible even after all first flashes are known. A bounded rotation that stops at a quarter turn supplies an explicit schedule with a calculable fraction of exact source outcomes. An ordinary random-phase process can have the same average dynamics and the same event times while producing no source information.

## 1. Let the detector move while the proposed mass monitor is on

Use the phase-encoded detector of the [correlation readout experiment](correlation-detector-selection.md), with source alternatives paired to \(|\chi_j\rangle=(|0^N\rangle+(-1)^j|1^N\rangle)/\sqrt{2}\). The two configurations of each cell have distinct mass profiles. In each cell, let coherent tunnelling produce \(U_i(t)=\exp[-i\theta_i(t)Y_i/2]\), where \(\dot\theta_i\) is the calibrated tunnelling frequency along a chosen phase axis. Equivalently, choose the preparation phase relative to the tunnelling matrix element so that its rotation couples the measured configuration axis to the phase of interest. A real tunnelling element with a different preparation phase need not do this.

As a candidate for an intrinsic monitor, give each cell two localizing jump operators
\[
 J_{i,s}=\sqrt{\Gamma_i}\frac{I+s Z_i}{2},\qquad s=\pm1.
\tag{1}
\]
This is an ideal two-configuration limit of a position flash with disjoint effective profiles and identical total rate in the two states. Independence of cell clocks, exact projective localization, negligible direct coupling to the source bit, and no interaction between the cells during readout are physical assumptions. A spontaneous mass monitor is a proposal in the literature, and inhibition of coherent transitions by strong readout has been measured in other platforms. Neither establishes (1) as a gravitational process. [Tilloy and Diósi on spontaneous mass monitoring](https://doi.org/10.1103/PhysRevD.93.024026). [Slichter et al. on measured Zeno inhibition](https://arxiv.org/abs/1512.04006).

The sum of the two rate operators is \(\Gamma_i I\), so the first clock time has density \(\Gamma_i e^{-\Gamma_i t_i}\) independent of the source. The mark at \(t_i\) has effect on the initial cell
\[
 E_i(s_i\mid t_i)=\frac{I+s_i[Z_i\cos\theta_i(t_i)-X_i\sin\theta_i(t_i)]}{2}.
\tag{2}
\]
If the cell has not clicked by the deadline, its effect is proportional to \(I\). Once a flash occurs, the cell is in a known, rank-one post-flash state. Later histories at that site carry no extra initial information given its first mark and time, since its subsequent dynamics are independent of the other cells. Thus the first-flash histories are sufficient for discrimination from the entire flash record in this model.

## 2. Calculate exactly how much of the phase the flashes learn

For given first times at all sites, put \(a_i=(1+s_i\cos\theta_i)/2\), \(b_i=(1-s_i\cos\theta_i)/2\), and \(c_i=-s_i\sin\theta_i/2\). The mark density conditional on \(j\), omitting common clock factors, is
\[
 \frac{\prod_i a_i+\prod_i b_i}{2}+(-1)^j\prod_i c_i .
\tag{3}
\]
If one site is unobserved, the off-diagonal product vanishes. For full histories, the sign of the likelihood difference is the sign of the off-diagonal product. Summing its absolute value over the marks and integrating the independent times gives
\[
 {\rm TV}(D)=\prod_i A_i(D),\qquad
 A_i(D)=\int_0^D\Gamma_i e^{-\Gamma_i t}|\sin\theta_i(t)|\,dt .
\tag{4}
\]
With equal priors the best ordinary guess from the whole history succeeds with probability \((1+{\rm TV})/2\). A single mark while \(\theta_i=0\) knows the cell's mass configuration but contributes nothing about the source phase. For constant positive \(\Omega_i\), \(\theta_i(t)=\Omega_i t\), the infinite-window factor is
\[
 A_i(\infty)=\frac{\Gamma_i\Omega_i}{\Gamma_i^2+\Omega_i^2}
          \coth\!\left(\frac{\pi\Gamma_i}{2\Omega_i}\right).
\tag{5}
\]
The geometric sum over half periods gives (5). For \(\Gamma_i\gg\Omega_i\) each factor is about \(\Omega_i/\Gamma_i\). For four cells with \(\Gamma_i=10\Omega_i\), the full-history total variation is \(9.61\times10^{-5}\). Raising the rate makes more mass events happen before the detector has converted the phase, reducing the information available from those events.

An exact declaration requires one of the two probabilities in (3) to vanish. Since \(c_i^2=a_ib_i\), this requires \(\prod_i a_i=\prod_i b_i\), up to zero-probability records that occur under neither source. For steady nonzero tunnelling, that equality occurs on a set of measure zero under independent continuous first times. For example, conditional on all but one time with nonzero factors, it fixes the remaining cosine. The ordinary guessing advantage is positive, but a perfectly reliable declaration never occurs in the uncensored constant-drive model, even at infinite time. The rank-one writes have already exhausted the phase information in that realization.

## 3. A drive schedule that produces exact source outcomes

With a fixed rotation axis, \(\theta_i(0)=0\), and \(|\dot\theta_i|\le\Omega_i\), the largest possible \(|\sin\theta_i(t)|\) at every time is \(\sin[\min(\Omega_i t,\pi/2)]\). It is realized by rotating at full speed to \(t_{g,i}=\pi/(2\Omega_i)\) and holding at \(\pi/2\). Thus this schedule is optimal for ordinary guessing in (4) among the specified open-loop local drives, at every deadline. Its single-cell factor is
\[
 A_i^{\rm opt}(D)=\int_0^{\min(D,t_{g,i})} \Gamma_i e^{-\Gamma_i t}
                    \sin(\Omega_i t)\,dt
                 +\max(0,e^{-\Gamma_i t_{g,i}}-e^{-\Gamma_i D}).
\tag{6}
\]
All independent first flashes after the completed turns have \(|c_i|=1/2\) and \(a_i=b_i=1/2\), so their product mark is the exact source label after applying the known sign convention. For this particular open-loop schedule the only other exact histories have measure zero, by the same argument conditioning on one early time. The probability of an exact selection by \(D\) is therefore
\[
 C(D)=\prod_i \max(0,e^{-\Gamma_i t_{g,i}}-e^{-\Gamma_i D}).
\tag{7}
\]
Conclusive times are independent of the source. On conclusive trials the product has the Born proportions for any input weights, because the two source branches have disjoint mark supports and identical acceptance probabilities. If the jumps are physically realized objective events, this is a finite, precisely specified process selecting one source outcome on these trials. The origin and physical reality of the jumps remain assumptions.

Adaptive readout has a separate opportunity. Hold one cell outside the flash readout during the first \(N-1\) records in a laboratory control. The last cell then contains the two candidate states proportional to \(\sqrt A|0\rangle\pm e^{i\phi}\sqrt B|1\rangle\), with \(A=\prod_{i<N}a_i\), \(B=\prod_{i<N}b_i\), and a known phase from the previous marks. The previous marks leave the priors equal. A diagonal filter with transmission \(\min(A,B)/A,\min(A,B)/B\) on its two configurations, followed by a suitable phase readout, makes an exact declaration with probability \(2\min(A,B)/(A+B)\) when \(A+B>0\). This is optimal for unambiguous discrimination at equal priors. The failure effect has the entire overlap between the original normalized states, so its mean probability is at least that overlap, by Cauchy–Schwarz. The filter attains the bound. For two cells with a first mark at angle \(\theta\), the success probability is \(1-|\cos\theta|\), which behaves as \(\theta^2/2\) near zero. This control requires holding one cell coherent until its feedback is available. An uncontrolled universal mass monitor has not been shown to provide that hold.

## 4. Separate physical localization from random gravitational phases

Contrast (1) with the two event operators \(\sqrt{\Gamma_i/2}\,I\) and \(\sqrt{\Gamma_i/2}\,Z_i\). Their total event rate is again \(\Gamma_i\). Both constructions, with the same coherent drive, give the unconditional evolution term \(\Gamma_i(Z_i\rho Z_i-\rho)/2\). Thus any unmonitored oscillation measurement, including Zeno suppression, agrees in the two Markov models. In the random-phase model the two marks are equiprobable independent of the detector state, at every event. They identify a correctable unitary trajectory and give zero evidence about the source. If all such marks are available, an inverse of that unitary trajectory can recover the initial coherent encoding. Under (1), the conclusive histories in (7) actually eliminate one branch, and even earlier histories can leave a partially irreversible mass record.

A test needs access to a candidate physical mark, for example a calibrated auxiliary force record, or to an entanglement recovery that coherently controls the ordinary bath while leaving an intrinsic event unaffected. Compare constant rotation, rotate-and-hold, and the held control with no phase conversion, keeping the mass profiles and event-rate calibration fixed. Test (4) on both predeclared source preparations, and test recovery using the source entangled with an isolated reference. A null signal can constrain a model only with independently calibrated force sensitivity or an independent bound on uncontrolled leakage. The calculation identifies what kind of gravitational noise would be needed and the timing dependence it must produce. It supplies no evidence that free detector matter implements the postulated jump.

Run [the numerical check](tunnelling_mass_flash_check.py) with Python, NumPy, and SciPy. It verifies 464 cases covering the mark probabilities, conditional recovery, driven conversion, and matched dephasing.
