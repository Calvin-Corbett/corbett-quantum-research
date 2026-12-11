# Can finite-resolution mass flashes finish a quantum outcome?

**Result.** A Gaussian mass flash can make the source outcome very likely, but no finite history makes it exact. This holds with bounded adaptive Hamiltonian control, in both the Poisson model and its continuous diffusion limit. If the monitor records the detector's position before it converts phase to position, even an unlimited later readout has a calculable error floor. The same monitor is useful after the conversion and destructive before it.

## 1. Finite resolution removes exact decision events

The [ideal flash calculation](tunnelling-mass-flash-readout.md) used a jump that projects to one of two detector mass configurations. Now take those configurations to have centers \(\pm d_i/2\), with Gaussian calibrated mark densities \(g_{i,\pm}(z)\) of common width \(\sigma_i>0\). The event operator is
\[
 J_i(z)=\sqrt{\Gamma_i}\,
        {\rm diag}\big(\sqrt{g_{i,+}(z)},\,\sqrt{g_{i,-}(z)}\big).
\tag{1}
\]
A finite detector array has finite rates and a state-independent total intensity \(\sum_i\Gamma_i\). Each observed-time evolution between flashes is unitary up to scalar survival because \(\int J_i^\dagger J_i dz=\Gamma_i I\). All Gaussian marks have positive likelihood at finite \(z\). Every finite-history Kraus operator therefore has full rank, even if the Hamiltonian is chosen using the earlier record and does not commute with position. The norm-square likelihood under any nonzero source alternative is strictly positive for the same histories. Coarse-graining preserves this equivalence. A stopped record at any almost surely finite time cannot give an exact source declaration unless some additional sharp instrument is supplied. This concerns the likelihood of an operational declaration. It does not assume that a collapse interpretation must use a zero-amplitude rule for ontology. Gaussian spontaneous localization and the issue of nonzero tails predate this calculation. [Wallace on Gaussian GRW tails](https://arxiv.org/abs/1407.4746). [Tilloy and Diósi on mass monitoring and gravity](https://doi.org/10.1103/PhysRevD.93.024026).

Write \(\delta_i=d_i/(2\sigma_i)\). The two single-mark densities have root overlap \(b_i=\exp(-\delta_i^2/2)\). In the weak-flash limit \(\Gamma_i\to\infty,\ \delta_i\to0,\ \Gamma_i\delta_i^2/2\to h_i\), each monitored position sign leads to a calibrated Brownian record \(dY_i=\sqrt{2h_i}\,x_i\,dt+dW_i\) with standard independent noise. This follows by rescaling the sum of independent Gaussian marks by \(1/(\sigma_i\sqrt{\Gamma_i})\); fluctuations in the drift from the Poisson clocks disappear as \(\delta_i\to0\). For adaptive quantum dynamics, the diffusive monitor has a linear unnormalized propagator
\[
 dK=A K\,dt+\sum_i L_i K\,dY_i,\qquad
 L_i=\sqrt{h_i/2}\,Z_i,\qquad
 A=-iH_t/\hbar-\tfrac12\sum_i L_i^\dagger L_i,
\]
under the common Brownian reference law. With bounded adapted coefficients, the left inverse solves \(dQ=Q(-A+\sum_i L_i^2)dt-\sum_i QL_i\,dY_i\), \(Q_0=I\). Itô multiplication gives \(Q_tK_t=I\) on any finite horizon, and hence for any almost surely finite stopping time by localization. Both hypotheses remain equivalent on the observed history. This gives the finite-time conclusion directly for the diffusion model, without interchanging a singular detector limit and a stopping rule.

## 2. Early mass information sets a later error floor

Store the source alternative \(j\) in \(\lvert\chi_j\rangle=(\lvert0^N\rangle+(-1)^j\lvert1^N\rangle)/\sqrt2\). Hold the detector in the configuration basis for \(T_e\). Let \(a(e),b(e)\) be the probabilities or densities of the complete early history \(e\), including silent channels, under calibration preparations \(\lvert0^N\rangle,\lvert1^N\rangle\). Both source alternatives give the same early record density \((a+b)/2\). Given \(e\), their normalized detector states are
\[
 \lvert\phi_j(e)\rangle=\frac{\sqrt a\lvert0^N\rangle+(-1)^j\sqrt b\lvert1^N\rangle}
                            {\sqrt{a+b}} .
\tag{2}
\]
Equal prior probabilities remain equal. The maximum subsequent discrimination contrast, given every early mark and arbitrary quantum control of the detector, is the pure-state trace distance
\[
 C(e)=\sqrt{1-|\langle\phi_0(e)|\phi_1(e)\rangle|^2}
      =\frac{2\sqrt{ab}}{a+b}.
\tag{3}
\]
A quarter-turn in every cell followed by a sharp position parity readout attains (3) simultaneously for all \(e\). The early environment is treated as a genuinely measured or inaccessible record. If the physical early interaction is coherent and the experimenter controls its purification, undoing it can evade this floor. Direct measurement of the source is also outside the detector-only bound.

Averaging (3) gives the total best contrast \(B_e=\int\sqrt{ab}\). Poisson counting and independent marks give
\[
 B_e=e^{-T_e\sum_i h_i^{\rm P}},\qquad h_i^{\rm P}=\Gamma_i(1-e^{-\delta_i^2/2}).
\tag{4}
\]
For each channel and mark count \(k\) the overlap is \(b_i^k\), and the Poisson generating function gives its average. In the diffusion replace \(h_i^{\rm P}\) by \(h_i\). The equal-prior decision error can never fall below \((1-B_e)/2\) without access to the early quantum record, even with infinite later readout time. If an additional sharp filter is allowed to abstain, the optimal total conclusive probability is \(\int\min(a,b)\). This follows from the equal-prior unambiguous pure-state bound \(1-|\langle\phi_0|\phi_1\rangle|\) and is attained by balancing their two amplitudes before the sharp parity readout. The finite Gaussian flashes alone cannot implement that exact filter. In the diffusion case the optimal conclusive probability with the extra sharp instrument is \(2\Phi(-\sqrt{2T_e\sum_i h_i})\) by the Gaussian calibration shift.

## 3. Exact deadline law for a late noisy mass readout

Apply an ideal coherent quarter-turn in each cell after the early hold, and then read the fixed mass configurations for \(T_\ell\). The sharp conversion is a controlled limit. During a real finite-time pulse, the monitor may act noncommutatively, and the quantitative hold formula need not describe that interval. The finite-time equivalence in section 1 still applies. The late history \(r_i\) of each cell has densities \(f_{i,+},f_{i,-}\) under its two fixed position calibrations. Use \(m_i=(f_{i,+}+f_{i,-})/2\) and \(u_i=(f_{i,+}-f_{i,-})/(f_{i,+}+f_{i,-})\). The conditional density is
\[
 p_j(\boldsymbol r\mid e)=\prod_i m_i(r_i)
             [1+(-1)^j C(e)\prod_i u_i(r_i)],
\tag{5}
\]
up to a known sign convention for the phase pulse. This follows by expanding the post-rotation probabilities in position. The source-dependent term is the product of the local configuration signs. Absolute integration in (5) factors, so the optimal equal-prior error through the two readout windows is
\[
 P_{\rm err}(T_e,T_\ell)=\frac12\left[1-B_e\prod_i(1-2e_i(T_\ell))\right],
 \qquad
 e_i(T_\ell)=\operatorname E_{K\sim{\rm Poi}(\Gamma_i T_\ell)}
                          \Phi(-\delta_i\sqrt K).
\tag{6}
\]
Here \(\Phi\) is the standard Gaussian CDF. To obtain the local error, condition on \(K\), sum the \(K\) signed marks and threshold at zero. On \(K=0\) use \(e_i=1/2\). Late observations with no early loss become arbitrarily reliable, with no finite declaration of certainty. With early loss, they eventually reveal the **converted detector parity**, whose distribution given \(e,j\) can differ from the original source alternative.

At fixed \(\delta_i>0\), the late error has exponential rate \(h_i^{\rm P}\). More precisely, with \(\lambda=\Gamma_i T_\ell\) and \(q=e^{-\delta_i^2/2}\),
\[
 e_i(T_\ell)\sim
      \frac{\exp[-\lambda(1-q)]}{\delta_i\sqrt{2\pi\lambda q}} .
\tag{7}
\]
To see this, exponentially tilt the Poisson mean to \(\lambda q\). The remaining expectation is of \(e^{\delta_i^2 K/2}\Phi(-\delta_i\sqrt K)\), which is asymptotic to \(1/(\delta_i\sqrt{2\pi K})\) by the normal tail expansion. Poisson concentration bounds the contributions outside any fixed relative neighborhood of its new mean exponentially and gives (7). For finitely many independent cells, the slowest positive \(h_i^{\rm P}\) controls the approach to the early error floor. In the diffusion limit \(e_i(T_\ell)=\Phi(-\sqrt{2h_i T_\ell})\). The weak-timing and long-time expressions refer to their respective regimes.

As an example, take four cells with the same \(h\). Early exposure \(hT_e=0.01\) already puts the source error at least at \(1.9605\%\), regardless of late readout. A \(1\%\) target requires \(hT_e\le0.0050507\) even with an ideal late readout. With the early monitor absent, \(hT_\ell=4\) attains \(0.9290\%\) in this ideal diffusion model. These dimensionless exposures are not estimates of a gravitational rate.

## 4. What to compare in a physical test

An experiment should compare a calibrated mass-monitor hold before and after phase conversion, at fixed mass displacement and detector clock conditions. The same fluctuation can increase late information and decrease early coherence. The mean detector dynamics alone are ambiguous. The average jump channel acts as a mixture of \(I\) and \(Z_i\) with weights \((1+b_i)/2\) and \((1-b_i)/2\); random phases at the same rate reproduce (4) as an unconditioned dephasing factor while their own marks carry no position information. If those phases are ordinary classical noise, an independent monitor of the phase can in principle undo them. If the early record has already measured the mass configuration, the intrinsic error floor (3)–(4) applies to the detector, even after conditioning on every classical mark. Calibrate visibility with a protected source reference and record any independently readable force or localization signal. The two responses can test a specified gravitational instrument. A residual visibility loss without such calibration also admits ordinary inaccessible detector records.

Run [the numerical check](finite_resolution_mass_flash_check.py) with Python, NumPy, and SciPy. It verifies 336 cases for conditional state discrimination, the parity likelihood, the Poisson exponential tilt, and the Brownian limit.
