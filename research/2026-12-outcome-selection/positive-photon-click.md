# Can a photon click happen before a sharp spin outcome?

Akerman et al. measured a scattered photon from a trapped strontium ion. They recorded which photomultiplier fired and the spin precession phase at the click. The resulting RF correction recovered the ion's spin with a reported 85% process fidelity in the rotated linear polarization basis. That data constrains early models in which a positive optical count requires an already selected, sharp value of the spin. A polarization sweep can test the same model while keeping the optical count and detector hardware fixed. [Akerman et al., Phys. Rev. Lett. 109, 103601 (2012), Fig. 2 and text after Fig. 3](https://doi.org/10.1103/PhysRevLett.109.103601). [Article text and figures](https://arxiv.org/pdf/1111.1622).

## What the actual photon click tested

The qubit is the ground-state Zeeman doublet of a single \({}^{88}\mathrm{Sr}^{+}\) ion. A linearly polarized excitation scatters a photon on the \(S_{1/2}\to P_{1/2}\) transition. A polarizing beam splitter sends the collected photon to one of two photomultipliers. Their electronic output identifies the port and triggers a phase measurement relative to the 3.5 MHz spin precession. Those signals choose the RF correction. The ion undergoes separate spin tomography afterward. The paper reports 83% overlap with the identity process for correction in the horizontal/vertical basis and 85% correction fidelity for the two linear polarizations rotated by \(45^\circ\). The greater-than-84% atom–photon state overlap reported near Fig. 3 is a different quantity. The quoted overall photon-detection efficiency is \(2.5\times10^{-3}\). [Akerman et al., Fig. 1–3](https://arxiv.org/pdf/1111.1622).

## Bound on sharp selection before spin recovery

Let \(\mathcal C\) be the accepted, potentially trace-decreasing spin map that includes a positive count in either eligible port and the local spin correction. Let \(J\) be its normalized Choi state, obtained by acting on one half of a Bell pair and dividing by the positive-count probability on that input. Write \(F=\langle\Phi|J|\Phi\rangle\).

Consider a proposed early event that projects the ion's spin onto a one-dimensional state, with an arbitrary basis even if it varies by time or trial. A rank-one projector on the spin leaves the spin in a product with everything else in that branch, even if the escaping light still carries information about the original state. Subsequent optical detection, classical transmission of its port and time, and spin-local RF control preserve separability across ion versus reference on that branch. This argument needs local spin evolution and classical feedback after the proposed projection. Coherent recoupling to a quantum memory that carries the input could restore entanglement and falls outside this hypothesis.

If \(f\) is the total weight of such events in \(J\), every separable term has Bell overlap at most \(1/2\), by Cauchy–Schwarz on pure products and convexity. The rest has overlap at most one. Thus
\[
 F\le 1-\frac f2,\qquad f\le 2(1-F).
\]
Identity plus complete dephasing along any one spin axis saturates the bound. The denominator is accepted positive trials under a maximally mixed spin input, equivalently the reference-pair experiment. It includes all the accepted count branches used in the process reconstruction.

The reported overlaps of 0.83 and 0.85 give point-estimate ceilings of 34% and 30%, respectively, when the reported conditional process overlaps represent the normalized accepted Choi overlap. This identification holds with input-independent acceptance, as in the ideal two-port instrument below, or with process tomography weighted by per-input acceptance. The paper's quoted fidelity alone supplies neither a certification of the latter weighting nor a statistical confidence interval. A repeat should log all trials and reconstruct the unnormalized positive instrument, or directly use a protected reference. The low collection efficiency leaves unobserved emissions outside this estimate. False heralds, imperfect prep and tomography, and multiple scattering enter the experimental uncertainty and must be calibrated to infer a fraction among genuine single photons.

## Fixed-count polarization sweep

Use the ideal single-emission collection mode in Akerman et al., Eq. 2. For scattering phase \(t\), its isometry in the horizontal/vertical polarization basis has the form
\[
 V_t|\psi\rangle
   =\frac{|V\rangle|\psi\rangle+i|H\rangle N_t|\psi\rangle}{\sqrt2},
 \qquad
 N_t=\cos(\omega_0 t)X+\sin(\omega_0 t)Y.
\]
The phase convention here agrees with Eq. 2. The local oscillator defines the axes. Glickman et al. previously established that linear polarization records a reversible rotation and circular polarization resolves the light's helicity and thereby the spin along the corresponding axis. [Glickman et al., Science 339, 1187–1191 (2013)](https://doi.org/10.1126/science.1229650). [Derivation of the electric dipole coupling](https://arxiv.org/pdf/1206.3847).

Keep the same collection, beam splitter, detectors and timing electronics. Analyze two symmetric polarization states
\[
 |u_s\rangle=\frac{|V\rangle+s\,e^{i\phi}|H\rangle}{\sqrt2},
 \quad s=\pm1,\qquad 0\le\phi\le\pi/2.
\]
The port applies the spin operator and has the effect
\[
 K_s(t)=\frac{I+s\,i e^{-i\phi}N_t}{2},
 \qquad
 E_s(t)=K_s^\dagger K_s=\frac{I+s\sin\phi\,N_t}{2}.
\]
The total effect is \(I\) at every phase and time. For a maximally mixed spin each port therefore retains half the counts throughout the sweep, even in time bins. For either eigenstate of \(N_t\), the difference between correct and incorrect spin labels is \(\sin\phi\). Linear polarizations at \(\phi=0\) reveal the spin rotation and carry zero information about its incoming value. At \(\phi=\pi/2\), each circular port carries the value of \(N_t\).

The feedforward unitary can stay the same throughout this sweep. For both ports, the polar unitary of \(K_s\) is \(U_s(t)=\exp(s i\pi N_t/4)\) up to the common phase \(e^{-i\phi/2}\). Invert that rotation and the remaining spin operators are the positive square roots of \(E_s\) up to global phase. This maximizes the trace modulus separately for each port, since \(|\operatorname{tr}(WK_s)|\le\operatorname{tr}\sqrt{E_s}\) over all unitaries \(W\). The resulting corrected map preserves the \(N_t\) eigenbasis and multiplies transverse coherence by \(\cos\phi\) at fixed \(t\). Its entanglement fidelity is
\[
 F_\mathrm{ideal}(\phi)=\frac{1+\cos\phi}{2}.
\]
Both ports count a photon in both endpoint settings. The amount of spin information left in the port record varies continuously, despite the same count probabilities for the reference input.

## Timing jitter and a specific early-selection model

Let the correction use \(U_s(\hat t)^\dagger\) and write \(\delta=\omega_0(\hat t-t)\). Put \(C_1=\mathbb E[\cos\delta]\) and \(C_2=\mathbb E[\cos^2\delta]\) for accepted counts. These moments can be measured independently with calibrated optical and RF timing. From \(\operatorname{tr}[N_{\hat t}N_t]=2\cos\delta\),
\[
 \operatorname{tr}[U_s(\hat t)^\dagger K_s(t)]
   =\frac{1+e^{-i\phi}\cos\delta}{\sqrt2}.
\]
For a competing model that first sharply selects \(N_t\) on a constant fraction \(f\) of trials, the early selection without access to its outcome applies \(\rho\mapsto(\rho+N_t\rho N_t)/2\). The companion trace with \(K_s(t)N_t\) is \(s i(e^{-i\phi}-\cos\delta)/\sqrt2\). Averaging the corresponding squared traces and summing over the two ports gives the prediction for this fixed feedback:
\[
 \boxed{F(\phi)=\frac{1+C_2}{4}
              +\frac{(1-f)C_1}{2}\cos\phi.}
\]
Here the timing error has the same distribution in both kinds of trial and for each analyzer setting. The earlier separability bound permits arbitrary sharp bases. This sweep formula specializes to the early selection of \(N_t\).

For centered Gaussian timing error with standard deviation \(\sigma_t\), \(C_1=e^{-\omega_0^2\sigma_t^2/2}\) and \(C_2=(1+e^{-2\omega_0^2\sigma_t^2})/2\). At the experimental precession frequency, an illustrative 10 ns RMS timing error gives \(F(0)\simeq0.9765\) and \(F(\pi/2)\simeq0.4885\) for \(f=0\). These are model predictions. For measured \(C_1>0\), the model gives \(f=1-2[F(0)-F(\pi/2)]/C_1\). Extra coherence loss can imitate \(f>0\), so this fit requires control calibrations and cannot by itself identify a collapse process.

A repeat can choose the polarization phase after emission using an optical delay, then log both ports, times and no-click trials and reconstruct accepted Bell overlaps using a separate ion as the protected reference. Interleave linear, intermediate and circular settings. Compare the count rates per port and time bin, and calibrate timing, optical losses, false counts, RF control and reference readout. An intentional timing dither can verify the predicted change from \(C_1,C_2\) independently of the polarization settings. This tests whether varying the spin information sent to the detector explains the measured recovery without a prior sharp spin selection. The dipole interaction and analyzer explain which spin information a recorded click makes accessible. A law assigning the unique detector port in an individual run remains open.

## Reproduction

Run `python research/2026-12-outcome-selection/verify_positive_photon_click.py`. The checker composes the full \(2\times2\) operators and compares them with the closed forms, independently integrates Gaussian timing shifts, and checks the reported-fidelity conversion. It uses the standard library and needs no experimental files.
