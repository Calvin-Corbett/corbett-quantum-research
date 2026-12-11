# Can a gravity probe keep both force histories coherent?

Place the probe between two mirror-related locations of a source mass. Prepare the source in an equal superposition of the two locations and the probe in an even motional state. After a controlled interaction, recombine the source and read its bright or dark port. Read the probe's motional parity on the same trial. In the ideal coherent model, every dark result has odd probe parity, even when the two pulls are extremely weak. A record that had already reduced the source to one occupied arm before the force was transferred predicts the calibrated one-arm parity instead. There is an exact loss and statistics budget for seeing the difference.

The gravitational geometry starts from the same controlled-force interaction used for the postselected mean-momentum proposals of [Saldanha, Marletto and Vedral, Phys. Rev. A 114, 062201](https://doi.org/10.1103/df22-8kb6) and [Bose and Vaidman](https://arxiv.org/abs/2602.22715). Here the source locations are on opposite sides of the probe. The observable is probe parity conditioned on a source port. Odd parity heralded by a quantum control has precedent with optical probes, including the atom–light experiment of [Hacker et al.](https://doi.org/10.1038/s41566-018-0339-5). The test here asks whether the *gravitational force transfer* carries the coherence, and how much earlier sharp path selection it permits.

## Mirror-force test

Let \(R\) be spatial inversion on the sensed probe mode, so it flips the signs of both its position and its momentum. The symmetric trap, readout basis and interaction sequences are chosen so that the two conditional probe Hamiltonians satisfy \(H_-(t)=RH_+(t)R\). If the prepared probe \(|e\rangle\) is even, the two output states are \(|u\rangle=U_+|e\rangle\) and \(R|u\rangle\). This symmetry uses the full potential and commutes through time ordering. It can be broken in practice by asymmetric controls, force recoil that leaves extra source records, or coupling to other probe modes.

Write \(s=\langle u|R|u\rangle\). With the force on, the held-arm controls measure the same \(s\) on both arms. Choose the source analyzer phase to compensate any deterministic arm phase. Let \(\nu\) be the real surviving normalized path coherence, so the balanced joint state has diagonal branch weights \(1/2\) and its cross term has coefficient \(\nu/2\). The dark port \(D\) projects the source onto its antisymmetric superposition. Multiplying out that projection gives

\[
P_D=\frac{1-\nu s}{2},\qquad
A=\mathbb E[\mathbf 1_D R]=\frac{s-\nu}{2}.
\]

At \(\nu=1\) the unnormalized dark probe is \((I-R)|u\rangle/2\), which is exactly odd whenever it is nonzero. The coherent dynamics can therefore leave an odd probe even with a fully recorded dark port at the end. In the two-arm model the probe was acted on by both force amplitudes before the port was read. Each completed sharp source-path selection before force transfer deletes the cross term on that trial. It gives \(+s\) mean parity for its dark-port subset, assuming a balanced analyzer, branch response as in the held-arm control and no subsequent preparation of an arm superposition. If such events occur in a fraction \(q\), the unselected subdensity matrix has trace \(1-q\) and off-diagonal magnitude at most \((1-q)/2\) by positivity. Hence

\[
q\le 1-\nu=1-s+2A.
\]

The simultaneous port and parity product is a direct cross-check. For the port sign \(S=+1\) at bright and \(-1\) at dark, \(\langle SR\rangle=\nu\), while \(\langle S\rangle=\nu s\). The contrast alone conflates intrinsic coherence loss with the two coherent probe states becoming distinguishable. The joint statistic separates the factors in this model.

There is a broader null for a linear-force experiment. An initially independent Gaussian probe acted on by any classical, possibly time-dependent force history with a Hamiltonian at most quadratic in its mode variables stays Gaussian conditional on that history. Gaussian channels also preserve nonnegative Wigner functions. If port acceptance depends on the history and does not additionally condition on a quantum probe operation or the parity readout, the dark probe is a positive mixture of such states. Every displaced-parity expectation is proportional to the Wigner function at the corresponding phase-space point, so \(A\ge0\) even if the force fluctuates, changes signs, or depends on a classical source record. This null does not extend to arbitrary nonquadratic classical driving. For a nonlinear force the two held-arm calibrations test the specific already-chosen-arm model. Other classical force histories require their own probe calibrations or bounds. An independently excluded non-gravitational coupling is also needed to attribute the witness to gravity.

## Readout loss and false dark ports

In the linear impulse limit with a pure Gaussian probe, let the two signed impulses be \(\pm\delta\) and set \(d=2\delta/\sigma_p\), where \(\sigma_p\) is the initial rms momentum. The two displaced probes are coherent states in the oscillator mode defined by this minimum-uncertainty Gaussian, and \(s=e^{-d^2/8}\). If the probe transfers into the parity readout through a pure-loss channel of power transmissivity \(\eta\), the lost output keeps the complementary displacement. Its overlap is \(s^{1-\eta}\), and the two attenuated one-arm probe states each have parity \(s^\eta\). The dark probability is unchanged by this loss after the force coupling, and

\[
A_\eta=\frac{s^\eta-\nu s^{1-\eta}}{2},\qquad
A_\eta<0\quad\Longleftrightarrow\quad \nu>s^{2\eta-1}.
\]

More than half the probe intensity must reach the parity analyzer even in the absence of source decoherence. With the same assumptions the calibrated bound is \(q\le1-(s^\eta-2A_\eta)/s^{1-\eta}\). In the weak-force limit the allowable combined loss of source coherence and analyzer visibility is approximately \((2\eta-1)d^2/8\). With independent source-port label errors of probability \(\epsilon\), replace \(\nu\) in these port formulas by \((1-2\epsilon)\nu\). This illustrates why the zero-force false-dark measurement must use the same phase locks, timing and source readout as the gravitational trial. General probe readout errors need calibration on even and odd states.

As an optical benchmark, Hacker et al. report a loss-uncorrected Wigner minimum of \(-0.016(4)\) for their odd optical state at input amplitude 1.4. In their quadrature convention \(R=\pi W(0,0)\), or a parity of about \(-0.050(13)\). Their effective loss of \(46(1)\%\), fitted to their visibility curve, gives \(A_\eta/P_D=-0.045\) in the one-parameter loss model with \(\nu=1\) and \(s=e^{-2(1.4)^2}\). The reported minimum and the estimate have the same scale. The optical loss is a fit from the same experiment, which also identifies phase and spin-readout errors. This comparison checks the sign and scale in an optical realization of the probe algebra. [Hacker et al., Figs. 2–3 and Methods](https://arxiv.org/html/1812.09604v2#S4).

## Scale at the proposed nanoparticle masses

Use the revised source and probe masses and timescale in [Saldanha et al., Sec. III, version 3](https://arxiv.org/html/2602.12266v3#S3), but put the two source locations at \(\pm2\,\mu\mathrm m\). For \(M=10^{-14}\,\mathrm{kg}\), \(m=10^{-20}\,\mathrm{kg}\), \(T=1.2\,\mathrm s\), and \(\sigma_p=\hbar/(0.5\,\mu\mathrm m)\), the linear Newtonian impulse gives \(d=1.90\times10^{-5}\) and an ideal dark fraction \((1-s)/2=2.25\times10^{-11}\). A spherical diamond source would have radius \(0.879\,\mu\mathrm m\) using [3515 kg/m³](https://srdata.nist.gov/CeramicDataPortal/Scd/Z00392), so the center distance is outside the source. As a check on force curvature, imposing the exterior Coulomb-form gravitational phase on a symmetric probe cut off at \(4.2\) position standard deviations (outside both sources) gives \(2.49\times10^{-11}\) in the frozen-wave-packet approximation. This integral avoids a point-source singularity. The estimate neglects finite probe size, contact tails, source recoil, packet motion during the hold, trap noise and non-gravitational interactions. Parity purity from exact mirror symmetry does not require a linear impulse or frozen wave packet.

With perfect collection the required source visibility is above \(1-4.51\times10^{-11}\). Even with fully odd heralds, 22 independent dark trials with no even result yield a one-sided binomial probability \(2^{-22}\) under the nonnegative-parity null. The ideal mean source preparations just to collect those heralds is about \(9.8\times10^{11}\). This is an ideal throughput and background benchmark for this geometry, not a prediction for a realized apparatus. Counting extra probe modes as independent trials would require a new joint source-and-probe calculation.

The same geometry is in a different regime from the single-rubidium fringe. For a rigid uniform diamond sphere, the source-only Diósi–Penrose dephasing rate in the [same normalization used in the free-fall check](free-fall-gravity-selection-budget.md) is

\[
\Gamma_{\rm DP}=\frac{GM^2}{\hbar}\left(\frac{6}{5R_s}-\frac{1}{D_s}\right)
\simeq 70.6\,\mathrm{s^{-1}},
\]

where \(R_s=0.879\,\mu\mathrm m\), \(D_s=4\,\mu\mathrm m\), and the smearing radius is assumed small compared with \(R_s\). The self-integral is twice the magnitude of the usual sphere binding energy divided by \(G\), while the separated cross-integral follows from the shell theorem. On the specified hold the source-coherence factor would be \(e^{-\Gamma_{\rm DP}T}\simeq1.7\times10^{-37}\). This is a source-only estimate with a rigid continuum, not a full two-body stochastic calculation or a claim about arbitrary smearing lengths. In a model where the source-only generator supplies the loss of coherence during the interaction, the odd witness is absent. An independently randomized source phase can give that same reduced coherence and hence the same two measurements. A source contrast loss alone cannot identify which dynamics produced it.

The calibration sequence would interleave held-source arms, source recombination with the interaction off, and a symmetric non-gravitational force of known magnitude on the same probe and parity receiver. A phase scan and both source ports are needed to account for false-dark events, while a probe-only background control establishes its parity before force transfer. A negative calibrated numerator would exclude a completed sharp path that provides the ordinary fixed-arm force before this interaction. It would leave the physical selection process at or after readout open.

**Verification.** Run `python gravity_mirror_probe_parity_check.py` with Python and SciPy. It checks the parity probabilities by summing oscillator levels through an explicit photon-loss channel, compares the optical benchmark and computes the gravitational impulse, exterior phase integral and source-only rate.
