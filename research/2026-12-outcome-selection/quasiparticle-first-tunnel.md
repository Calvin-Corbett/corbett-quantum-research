# Does the first quasiparticle tunnel choose where a detector fired?

**Result.** A superconducting detector can amplify a quasiparticle into a microwave signal that reveals a change in charge parity. The microscopic tunnel and the later escape of microwave radiation have different predictions for the onset of lost interference. Starting from even parity, an instantaneous site-selecting event at the first tunnel produces loss linear in the hold time. A finite rate of microwave record formation after the tunnel produces quadratic or slower onset. Two devices with different switching rates can also produce a linear loss, with an exact contribution fixed by the separately measured rates.

## What the working detector establishes

In the superconducting quasiparticle-amplifying transmon, a deposition can create quasiparticles and a single quasiparticle crossing the junction changes the charge parity. The detector uses a weak probe of the transmon transition frequency to follow the parity switches. The demonstration reports switching near 20 Hz in one background trace, changes with cryostat vibration and probe power, and coincident switching bursts and substrate-induced offset shifts. A parity switch can also originate in photon-assisted generation or in tunneling by an existing quasiparticle, so preparations and controls must identify the process being timed. The published data measure local parity and offset charge. They supply no joint phase measurement of a superposition between detector sites. [Magoon et al., Sections III–V](https://arxiv.org/html/2601.16261v1) · [Diamond et al. on switching mechanisms](https://doi.org/10.1103/PRXQuantum.3.040304)

The [previous two-link test](andreev-pair-selection.md) concerns coherent creation of a confined pair. Here the hypothesis being tested is a lost superposition of **which junction** when the first real single-quasiparticle tunnel takes place after creation. The next layer of amplification is the parity signal in the outgoing microwave field.

## A common record of activity and a separate record of the junction

Let a protected source–reference pair encode left versus right. Coherently send the precursor excitation to the corresponding one of two matched circuits. In a reduced model, both begin in the even readout state. The active transmon subsequently switches parity; the idle one remains even. A complete parity history \(h\) has the same probability on the two branches. An ideal switch can change the active parity while preserving the source–reference superposition. For example, a common outgoing mark implements a single jump \(\sqrt u\sum_{j=L,R}|j,o\rangle\langle j,e|\) for the even-to-odd step with rate \(u\). Two separate site-resolved marks implement jumps \(\sqrt u|j,o\rangle\langle j,e|\). They leave the same parity statistics and lose the site coherence on that switch. These are distinct microscopic instruments, both compatible with a single transmon's ordinary switching statistics.

Assume matched probe lines and coherent outgoing fields for each parity history. Interfere the two microwave lanes in a balanced hybrid, separately for the transmitted and reflected directions. Exchanging the sites leaves their sum field \(|\alpha_+(h)\rangle\) unchanged and sends the difference field \(|\beta(h)\rangle\) to \(|-\beta(h)\rangle\). The sum can signal activity. Counting the photon-number parity of a captured difference field gives a known phase \((-1)^N\) between sites that can be corrected without learning the site. The sign rule follows from the action of photon number parity on every temporal mode, so knowledge of the particular history \(h\) is unnecessary. Where other state changes share a coherent purification, the same swap rule holds for arbitrary outgoing photon statistics. Ordinary inaccessible degrees of freedom, including the quasiparticle or a phonon with a site tag, need their own reversal or overlap calibration. [Related emitted-pulse eraser](nanowire-output-record-eraser.md)

In a direction \(d\), write \(\Delta s_d\) for the complex scattering difference between even and odd, \(\dot n\) for the incident photon flux **per circuit**, and \(\eta_d\) for the collected fraction of that difference mode. Once the response has settled after a switch, the difference-mode amplitude has squared norm \(\dot n|\Delta s_d|^2 T_o/2\), where \(T_o\) is time spent odd. A vacuum loss channel tracing over coherent states \(\pm\sqrt{1-\eta_d}\,\beta_d\) therefore contributes \(e^{-kT_o}\) with

\[
k=\dot n\sum_d(1-\eta_d)|\Delta s_d|^2 .
\]

An uncollected sum field in the matched model is harmless to the site phase. Collecting only transmission leaves a reflected record. Even equal powers in the even and odd parity states can produce a record through their different complex phases.

## Timing signatures for a finite interval

Use rates \(u,v\) for even-to-odd and odd-to-even. Start even. Let \(\xi=1-p\) be the coherent fraction across each switch, where a hypothesized sharp site choice has independent probability \(p\) at each switch until the first success. Let \(k\) describe the ordinary radiation loss when the active parity is odd, in the settled-response model. The echo weight of a parity history is \(\xi^{N(h)}e^{-kT_o(h)}\). The even and odd contributions at time \(t\) are

\[
\binom{W_e(t)}{W_o(t)}=
\exp\left[t\begin{pmatrix}-u&\xi v\\\xi u&-v-k\end{pmatrix}\right]\binom10 .
\]

Each accepted parity sector can be checked with the protected reference following a site-blind parity read and coherent reset of the detector. The all-attempt normalized phase signal is \(C(t)=W_e+W_o\). The odd-conditioned signal \(C_o=W_o/P_o\) uses \(P_o=u[1-e^{-(u+v)t}]/(u+v)\). These give two short-time checks

\[
\begin{aligned}
1-C(t)&=up\,t+O(t^2),\\
1-C(t)\big|_{p=0}&=uk\,t^2/2+O(t^3),\\
C_o(t)&=(1-p)(1-kt/2)+O(t^2).
\end{aligned}
\]

The finite-duration odd signal is also explicit. With \(r^2=(v+k-u)^2/4+\xi^2 uv\), \(W_o=\xi u e^{-(u+v+k)t/2}\sinh(rt)/r\), using the continuous expression at \(r=0\). All odd histories have at least one switch, so \(C_o\le 1-p\) even with arbitrary additional history-dependent contrast loss. An independently verified positive odd result and surviving phase can thus upper-bound a universal per-switch choice without individual tunnel timestamps. The odd readout used for this inference has to be calibrated against hidden site filtering, as in the [one-photon acceptance calculation](single-photon-parity-acceptance.md).

An ordinary continuous dephasing rate \(k_e\) already present in even parity also gives linear loss in all attempts. Add it to the even diagonal of the generator as \(-k_e\). Then \(-C'(0)=k_e+up\), while the even-conditioned contrast has derivative \(-k_e\) because a return to even takes at least two switches. Their slope difference and the \(C_o(0^+)=1-p\) intercept can be used together. These checks start with a calibrated coherent preparation. If a hidden part of that preparation already has reduced coherence and preferentially supplies the first switch, its preparation loss must be budgeted in the flagged cohort.

### Finite response strengthens the time distinction

The settled-response approximation is inadequate for a hold shorter than the readout response time. If a single switch occurs at \(s\) and a linear response has pole \(\gamma+i\delta\), then the transient field difference grows as \(1-e^{-(\gamma+i\delta)(t-s)}\). The radiation that has already left by \(t\) contributes exponent

\[
k\int_0^{t-s}|1-e^{-(\gamma+i\delta)x}|^2\,dx
=k(\gamma^2+\delta^2)(t-s)^3/3+O((t-s)^4) .
\]

For initially even trials the first switch density is \(u+O(t)\). Averaging its contribution gives \(1-C(t)=uk(\gamma^2+\delta^2)t^4/12+O(t^5)\) for this **already-emitted portion** alone. Radiation emitted afterwards during ringdown also has to be collected or included. In the same one-pole model with a common ringdown of amplitude decay rate \(\gamma\), its squared amplitude adds exponent \(k|1-e^{-(\gamma+i\delta)(t-s)}|^2/(2\gamma)\). This gives leading loss \(uk(\gamma^2+\delta^2)t^3/(6\gamma)\) across attempts. Both effects have zero linear term in this model. The time scan should cover a window where the independently calibrated jump-rate model is valid. A microscopic unitary short-time transient can fall outside that window.

### Even the quiet path carries information when the rates differ

Let the calibrated even-to-odd rates be \(u_L,u_R\). For a short interval, a no-switch history contributes overlap \(1-(u_L+u_R)t/2+O(t^2)\). A single switch contributes \(\sqrt{u_Lu_R}\,\zeta t+O(t^2)\), where \(\zeta\) is the overlap of the ordinary records made at the switch, including any extra selection. With phase-corrected real overlap,

\[
-C'(0)=\frac{(\sqrt{u_L}-\sqrt{u_R})^2}{2}
+\sqrt{u_Lu_R}(1-\operatorname{Re}\zeta).
\]

The first term is entirely predictable from the two branch calibrations. For the odd-conditioned cohort the corresponding initial contrast is \(2\sqrt{u_Lu_R}\operatorname{Re}\zeta/(u_L+u_R)\). When a site tag is the only possible additional disturbance, a residual discontinuity across the first switch measures the loss of mark overlap. A prompt escaping quasiparticle or phonon record can give the same residual as an intrinsic selection event. Positive identification therefore requires an independent bound or a coherent recovery test for that mark.

## Scale of the ordinary microwave signal

Use Magoon et al.'s H1Q1 device parameters \(\gamma=3.670\times10^6~\mathrm{s}^{-1}\) and \(\Gamma_c=6.301\times10^6~\mathrm{s}^{-1}\). For an illustrative weak probe \(2\Gamma_n/\gamma=0.05\), tune the half splitting to \(\chi/(2\pi)=0.599\) MHz and probe at the midpoint. The published transmission model gives complex difference magnitude \(0.8378\) at incident flux \(\dot n=\Gamma_n/2=45{,}875~\mathrm{s}^{-1}\). In a symmetric waveguide the parity-dependent radiation goes to both directions. With only forward collection and the reported estimate of 5 dB loss to the amplifier, the receiver has about \(15.8\%\) of the total difference-mode intensity, even if it perfectly erases the accessible part. The coherent feedline estimate gives \(k=5.42\times10^4~\mathrm{s}^{-1}\) and \(e^{-kT_o}=0.338\) for a settled 20 μs odd dwell. This circuit-model benchmark combines published parameters with a chosen operating point and identical devices. The model includes coherent scattering into the feedline. Incoherent scattering, internal loss and optical or phonon preparation records require independent calibration. The 20 Hz background example would give only about four odd episodes per ten thousand 20 μs attempts when modeled with equal directional rates. [Magoon et al., Table 1, Eq. 6 and Section IV](https://arxiv.org/html/2601.16261v1)

Run the phase scan with a hold that is RF-dark, then with calibrated gain. At \(\chi=0\) the published circuit has vanishing first-order parity dispersion, giving a second control. Turn on the site-blind parity readout only after the hold and keep its backaction in the calibration. Re-measure \(u_L,u_R\) under each condition because the probe can change tunneling rates. A persistent loss at the switch when the microwave record is removed puts the search on the microscopic mark. Surviving phase in a verified odd cohort would rule out an obligatory site choice there. Current data support the response and rate calibrations, with the required coherent two-site preparation, reset, and joint readout still to be demonstrated.

The [checker](quasiparticle_first_tunnel_check.py) verifies the history formula, its limiting signatures, the unequal-rate correction, the transient integral, and the numerical readout example.
