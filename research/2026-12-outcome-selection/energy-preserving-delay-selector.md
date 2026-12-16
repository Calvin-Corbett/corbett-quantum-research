# Can an energy-preserving detector choose a path without a spatial cutoff?

16 December 2026 · [Compact-record energy bound](compact-jump-energy-tail-bound.md) · [Finite exact declarations](causal-outcome-deadlines.md) · [Protected-reference erasure](gravity-record-erasure-test.md)

An exact path mark can be stored in discrete, equal-energy output channels even when the record photon has a finite spectral width. A matched reference delay makes one output dark for the rival path at every occupied frequency. Some photons give an inconclusive mark. In the ideal receiver, the conclusive marks have the Born proportions and frequency-by-frequency energy is conserved. A physical projection at the final ports is still an additional assumption. Reversing the same unread receiver gives a quantitative test of that assumption.

## Put the path information into a delay

Let the two stable source paths \(|j\rangle\) have the same energy in the held subspace. A probe photon at angular frequency \(\omega>0\) has two orthogonal rails \(R,S\) of that same energy \(\hbar\omega\). Prepare the normalized spectrum \(f(\omega)\) and the equal superposition of rails. The controlled interaction adds a delay \(\tau_j\) to rail \(S\), giving the probe state at a given frequency

\[
|e_j(\omega)\rangle=\frac{|R\rangle+e^{-i\omega\tau_j}|S\rangle}{\sqrt2} . \tag{1}
\]

The delays are prescribed parameters, with nonnegative physical arm delays achieved by adding a common delay where needed. This is a stationary frequency-preserving scattering model. With degenerate source paths it commutes with the sum of source and probe energies. A gravitational application would have to establish that a coherent force or propagation effect actually supplies the assumed differential delay. The following is a receiver for a calibrated delay. It does not derive the delay or the event law from gravity.

A frequency-independent polarization effect cannot declare either delay exactly on a whole occupied frequency interval if the rival delay is nonzero and rotates through different phases. The corresponding rival rail vectors span both rails. To get an exact event, supply a passive comparison delay that matches the rival across the band. Optical unambiguous state discrimination and dark ports have been demonstrated. The derivation here concerns stationary, finite-band delay coding and tests the completed stage where a choice could become actual. [Clarke et al.](https://arxiv.org/abs/quant-ph/0007063) · [Unambiguous path discrimination](https://doi.org/10.1103/PhysRevA.98.022110).

## Two passive null tests suffice

Split the incoming photon amplitude equally into two tests. In test \(j\), delay the reference rail by \(\tau_{1-j}\) and combine it with the signal rail on a balanced beam splitter. The dark output of test \(j\) has transfer amplitude on input path \(k\)

\[
d_{j|k}(\omega)=\frac{e^{-i\omega\tau_k}-e^{-i\omega\tau_{1-j}}}{2\sqrt2} . \tag{2}
\]

In particular \(d_{j|1-j}=0\) for every \(\omega\), regardless of \(f\). Only a count in a dark port is conclusive. The other outputs remain available and inconclusive. With \(\Delta\tau=\tau_1-\tau_0\), the probability of the correct dark mark is the same on each held path,

\[
q=\frac12\int |f(\omega)|^2\sin^2(\omega\Delta\tau/2)\,d\omega . \tag{3}
\]

The same equal-rate statement holds in any common collection window in an ideal time-domain model with identical detector kernels. The two true-port waveforms are negatives of each other, obtained by inverse Fourier transform of the same spectral difference in (2). The rival waveform is zero at every time. This does not require a sharp time support of the incoming photon. The energy-conserving statement below concerns the port mark summed over its timing, and does not presume that an independent ideal timestamp costs no reference resource.

For a source state with path weights \(p_j\), the conclusive probabilities are \(q p_j\). Thus the conditional label follows the Born probabilities. With a fixed schedule of independent probes and the source paths held, the first conclusive attempt has geometric survival \((1-q)^n\) after \(n\) attempts, and if \(q>0\) a label is eventually obtained almost surely. This follows because the total success effect is \(qI\) and the source populations are preserved by the unread failure map after normalization. A candidate objective law makes the exclusive port firing actual when the output is captured in its latch. That law uses the norm-square port probabilities. It remains an assumption about the capture. The passive delay comparisons alone are coherent.

If the readout is allowed any frequency-dependent, energy-diagonal rail operation, the highest equal-prior exact probability at fixed frequency is \(1-|\cos(\omega\Delta\tau/2)|\). To see the upper bound, the conclusive outputs have zero cross overlap, so the two failure vectors must carry the input overlap \(\langle e_0,e_1\rangle\). Their mean squared norms are at least its modulus. Taking equal failure norms and matching that overlap gives an isometry achieving the bound within each energy sector. Integrating over \(|f|^2\) gives the unconstrained energy-diagonal optimum. This bound does not claim a particular causal passive network implements it at arbitrary dispersion. The two null tests provide an explicit simple receiver below that ceiling. [Ivanovic–Dieks–Peres measurement in Clarke et al.](https://arxiv.org/abs/quant-ph/0007063).

## Equal-energy port records avoid compact localization

All delays and beam splitters in (2) act separately within each frequency sector. Each port label can reside in an orthogonal detector excitation of the same energy \(\hbar\omega\) at that frequency. A capture isometry can transfer the photon to that excitation plus a degenerate record label. Under this ideal spectrum match, projectors for the two dark-port records and the inconclusive space commute with total energy. An unread selection among these three spaces then preserves its complete distribution. Taking \(|f|^2\) supported in a finite band causes no difficulty. There is no compact-position output condition like the one in the [relative click bound](compact-jump-energy-tail-bound.md). The exact zero is an interference zero in an internal channel, enforced across the occupied energy sectors.

A practical deviation is delay mismatch. If a comparison delay misses the rival by \(e\), the wrong-path probability in that dark port is

\[
q_{\rm false}=\frac12\int |f(\omega)|^2\sin^2(\omega e/2)\,d\omega
\ \le\ \frac{e^2}{8}\int \omega^2|f(\omega)|^2d\omega . \tag{4}
\]

For a uniform spectral intensity on \([0.8,1.2]\omega_0\) and \(\omega_0\Delta\tau=\pi\), (3) gives **48.39%** conclusive probability per probe. A mismatch of **1%** of the differential delay gives about **0.01250%** false marks on the rival path in that port. The frequency-diagonal optimal ceiling is **84.42%** for this same input spectrum. These are calculated probabilities for the assumed delays, including every probe.

## Reverse the unread ports and keep every trial

Entangle the source path with a protected reference and route the probe through the same receiver. In one arm read the completed ports to check (2)–(4). In the reversal arm apply the inverse of the write and receiver without opening the ports. Measure a return to the ready probe mode and the Bell overlap of source and reference. Define the all-trial signed contrast as \(2P(\text{ready and Bell plus})-P(\text{ready})\). A fully coherent ideal receiver gives one.

If the completed receiver undergoes objective projection into the two exclusive ports and the one combined inconclusive space, its conclusive terms have zero cross coherence. On the inconclusive term, undoing the receiver gives ready-mode amplitude \(1-q\) on each held path, since that amplitude is the expectation of the inconclusive projector in the corresponding output state. The contrast is therefore \((1-q)^2\). In the worked example it is **0.2664**, with all rejected ready returns counted. This is a prediction for the specified three-way objective instrument and the ideal inverse. The bare port statistics alone agree with the coherent receiver.

Use an independently measured spectral response, signed mismatch controls, deliberate output loss and matched force-off runs. For the gravity version, independently calibrate the force-induced delay and ordinary optical or mechanical phase drift. A real absorption stage would also need an independently justified stable, equal-energy record and a comparison that retains the prospective marker for reversal. The earlier photon experiments demonstrate unambiguous optical readout. They did not test this objective projection or its gravitational origin. The proposed gravity experiment remains unrun. [Protected-reference erasure](gravity-record-erasure-test.md).

The [checker](energy_preserving_delay_selector_check.py) verifies the dark-port zeros across frequency, the benchmark and spectral optimum, and the return-weighted coherence under projected and coherent port dynamics.
