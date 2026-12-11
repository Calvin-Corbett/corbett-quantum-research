# Does creating quasiparticles decide where a superconducting detector fired?

**Result.** Creating a confined Andreev pair can leave a quantum superposition between the paired ground state and the two-quasiparticle state. Published echo data constrain one proposed rate of irreversible pair-number projection. A separate superconducting device with two weak links gives a way to test the stronger hypothesis that the process chooses **which link** contains the excitation. I checked its couplings against the public spectroscopy and derived a photon-count test that separates definite site selection from a detuning or ordinary relaxation out of the tested states at short times.

## The physical stage

Some superconducting detectors turn an energy deposition into quasiparticles by breaking Cooper pairs. Subsequent events, such as quasiparticle tunneling between electrodes, can amplify the signal through repeated parity switches. A confined Andreev excitation is a controlled test of the earlier creation stage. Its even-parity ground state \(|g\rangle\) has zero quasiparticles in the bound level and the even-parity state \(|e\rangle\) has two. An Andreev pair experiment addresses this transition coherently. It tests confined pair excitations. In an operating particle detector with continuum excitations, scattering and escape into other modes can take place before readout and require their own tests. [Janvier et al.](https://arxiv.org/pdf/1509.03961) · [Quasiparticle-amplifying detector](https://arxiv.org/abs/2601.16261)

A compulsory sharp projection onto \(|g\rangle\) or \(|e\rangle\) at the end of every preparation pulse would erase the phase between those states. The Ramsey fringes after a half rotation and subsequent delay exclude that model for this confined system. More quantitatively, suppose independent Poisson events at a constant rate \(\lambda\) apply the unread projective measurement \(\{|g\rangle\langle g|,|e\rangle\langle e|\}\) during a free hold. An ideal Hahn echo refocuses deterministic detuning. It leaves the \(e^{-\lambda t}\) survival of the off-diagonal element unchanged because the refocusing pulse interchanges the two projectors. Janvier et al. obtained a \(1/e\) Hahn-echo time of 565 ns for the contact in their main figure. If additional noise independently reduces the normalized envelope, the central scale gives \(\lambda \lesssim 1/(565~\mathrm{ns}) = 1.77\times10^6~\mathrm{s}^{-1}\). This bound assumes the stated additive stationary law and is a bound on pair-number selection during the echo, with no confidence interval inferred from the reported characteristic time. [Janvier et al., Figure 4](https://arxiv.org/pdf/1509.03961#page=14)

There is separate evidence that a quasiparticle can tunnel through a Josephson junction through interfering electron-like and hole-like amplitudes. That experiment probes the form of the tunneling transition. The test below instead asks whether a spatial alternative has been chosen after the quasiparticles are present inside the device. [Pop et al.](https://doi.org/10.1038/nature13017)

## A readout of the phase between two locations

Take two matched-energy Andreev pair qubits and one common microwave mode. In the one-excitation sector let \(|L\rangle\) indicate two quasiparticles in the left weak link with the right one in its ground state, \(|R\rangle\) the reverse, and \(|C\rangle\) one cavity photon with both links unexcited. No probe capable of identifying the link operates during the hold. The resonant analysis pulse has Hamiltonian

\[
H/\hbar = |C\rangle(g_L\langle L|+g_R\langle R|) + \mathrm{h.c.},
\quad g=\sqrt{g_L^2+g_R^2},\quad a=g_L/g,\quad b=g_R/g.
\]

Choose phases so both couplings are positive. The bright state \(|B\rangle=a|L\rangle+b|R\rangle\) transfers to the cavity in time \(\pi/(2g)\). The dark state \(|D\rangle=b|L\rangle-a|R\rangle\) gives no photon for this pulse. Prepare the dark state by a cavity-to-bright transfer followed by a calibrated rotation on the link states, or by independently preparing the two site amplitudes. Then turn off or detune the exchange strongly enough that it cannot restore a lost relative phase during the hold. A diagonal phase scan of one link immediately before the analysis pulse samples two quadratures. With no cavity photon initially present, an efficiency \(\eta\), and calibrated phase-independent background \(d\), the measured return is

\[
P(\phi)=d+\eta\big[a^2 p_L+b^2p_R+2ab\,\operatorname{Re}(e^{i\phi}c)\big],\qquad
c=\langle L|\rho|R\rangle .
\]

The sign of \(\phi\) fixes a convention for the phase gate. Here \(p_L,p_R,c\) are entries of the **subnormalized** one-pair block over all attempts defined before the setting. Subtracting opposite phase settings cancels the two population terms and the background. For a real pulse, calibrate the four input states \(|L\rangle,|R\rangle,(|L\rangle+|R\rangle)/\sqrt2,(|L\rangle+i|R\rangle)/\sqrt2\) to obtain the actual effect in this subspace. Include odd occupation, an initial cavity photon, and all other ways of faking the phase contrast in a separately tested budget. A complementary site-resolved readout on blocked-analysis trials calibrates \(p_L,p_R\). The photon meter after the transfer needs to preserve the phase-insensitive acceptance of the calibrated experiment. A spectroscopic peak alone supplies no such count calibration.

For an all-attempt bound, suppose a prior sharp site selection contributes only diagonal weight to the surviving site block. Write \(w=p_L+p_R\) and \(m=\min(p_L,p_R)\). The unselected contribution must be positive with the same off-diagonal entry \(c\), so its diagonal entries \(x,y\) obey \(0\le x\le p_L,\ 0\le y\le p_R,\ xy\ge |c|^2\). Its mass is at least

\[
u_{\min} =
\begin{cases}
2|c| & m\ge |c|,\\[2pt]
m+|c|^2/m & 0<m<|c|.
\end{cases}
\]

When \(c=0\), the minimum is zero. The minimum follows by taking \(x=y=|c|\) if possible. Otherwise the smaller available diagonal entry is saturated and the determinant is zero. Thus the selected mass still in the site block is at most \(w-u_{\min}\). Even if all trials outside the block were selected, the all-attempt fraction is at most \(1-u_{\min}\). This requires validated separation of the site block in the measured effects. In the ideal lossless dark preparation the unequal couplings do not weaken the bound: \(u_{\min}=1\). The interval during which the site remains eligible for this bound begins after any control that could regenerate phase between \(|L\rangle\) and \(|R\rangle\).

## Distinguish a finite rate from reversible detuning and relaxation

For ideal dark preparation, a site projection turns the superposition into \(b^2|L\rangle\langle L|+a^2|R\rangle\langle R|\). The bright-state weight jumps from zero to \(2a^2b^2\). Now suppose the site selection happens during the hold with hazard \(\lambda\) on the unresolved trials. Also allow a site detuning \(\delta\) in angular frequency and independent decay out of the site block at rates \(\kappa_L,\kappa_R\). With no subsequent return from the lost states, the predicted bright-state weight before final readout is

\[
B(t)=a^2b^2\left[e^{-\kappa_L t}+e^{-\kappa_R t}
-2e^{-[\lambda+(\kappa_L+\kappa_R)/2]t}\cos(\delta t)\right],
\qquad B'(0)=2a^2b^2\lambda.
\]

The same gain occurs for unequal losses. When \(\lambda=0\), ordinary decay enters the bright-state population only at second order or later. A detuning also contributes first at second order. This result extends to any bounded coherent Hamiltonian and jumps taking population outside the one-pair block in the initial-slope test. For an initially dark pure state, the coherent commutator has zero expectation in the orthogonal \(|B\rangle\), and the first derivative from any jump \(J\) is \(|\langle B|J|D\rangle|^2\). Thus a calibrated linear excess probes processes transporting amplitude from dark to bright **within** the site sector. In-sector jumps must be independently characterized. A finite-variance quasi-static random detuning is another quadratic control.

## Check whether the loss of phase has a physical noise explanation

White differential phase noise is an exact alternative explanation for the site signal alone. A random relative phase with independent Gaussian increments of variance \(2\lambda\,dt\) makes \(c(t)/c(0)=e^{-\lambda t}\) after averaging and preserves the same site populations. The two local click operators \(\sqrt{\lambda}|L\rangle\langle L|\) and \(\sqrt{\lambda}|R\rangle\langle R|\) give the same generator as \(\sqrt{\lambda/2}(|L\rangle\langle L|-|R\rangle\langle R|)\) **within the one-pair block**.

Include the both-ground state \(|G\rangle\) and measure its Ramsey coherence with each of the two pair states. The two local clicks predict additional decay rates \((r_{LG},r_{RG},r_{LR})=(\lambda/2,\lambda/2,\lambda)\). A single noise source that drives the site phases equally and oppositely predicts \((\lambda/4,\lambda/4,\lambda)\) at the same site-to-site rate. To see this, subtract separately measured relaxation and let \(K_{ij}\,dt\) be the covariance of the site phase increments relative to ground. Then

\[
r_{LG}=K_{LL}/2,\qquad r_{RG}=K_{RR}/2,\qquad
K_{LR}=r_{LG}+r_{RG}-r_{LR}.
\]

Positive semidefiniteness gives \(\lvert K_{LR}\rvert\le2\sqrt{r_{LG}r_{RG}}\). This makes the proposed single differential noise source experimentally distinct from independent local site clicks even when the site-to-site signal agrees. Independent white fluctuations of the phases at the two links with \(K=\lambda I\) still reproduce the entire unread local-click generator, including the both-ground coherences. Those rates therefore cannot identify a selecting process in isolation.

The test for a specific proposed mechanism needs an independently measured coupling or a same-trial record. For example, one can measure these three rates before and after enabling a controlled gain stage, together with the phase noise produced by that stage. If the site phase survives after a positive amplification signal that cannot distinguish the two links, that signal cannot require a compulsory choice of link. An irrecoverable excess should be tested against an independently predicted gain and time dependence before assigning it to any selection law.

## Check against the available hardware and data

Cheung et al. coupled two Andreev pair qubits separated by 6 mm. Their independent qubit–cavity spectra give \(g_L/(2\pi)=141\) MHz and \(g_R/(2\pi)=104\) MHz. Refit of the public differential-quadrature line cuts independently gives 141.592 and 103.881 MHz using two positive Lorentzians with a common width and a linear baseline. The left cut is at 1.8105 V in run 727 and the right cut is at 2.5225 V in run 677. Each cut has 108 points. The common-width fits give 41.6 and 36.6 MHz FWHM, respectively. These are fit widths of dressed lines, with an additional odd-parity resonance in the right cut. The source data contain spectroscopy rather than a prepared dark state's individual time-domain photon counts. [Cheung et al.](https://doi.org/10.1038/s41567-024-02630-w) · [Versioned numerical archive](https://doi.org/10.5281/zenodo.13256138)

The published couplings give an ideal resonant transfer interval of 1.427 ns and a bright probability of 0.4564 after complete site projection of the ideal dark state. These are pre-readout circuit-model benchmarks. The demonstrated common mode was intentionally weakly coupled to its output. A time-domain implementation needs calibrated preparation, a fast detuned hold, site-safe phase control and a way to count the common-mode excitation or map it onto a calibrated readout ancilla. The [checker](andreev_pair_selection_check.py) verifies the return law with unequal losses, the opposite-phase contrast, the initial slope, and the spectroscopy refits.
