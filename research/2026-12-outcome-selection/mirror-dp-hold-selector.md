# Can gravity choose a path while the masses sit still?

17 December 2026 · [Mirror radiation](mirror-graviton-first-event.md) · [Protected-reference erasure](gravity-record-erasure-test.md) · [Gravitational noise and single outcomes](gravity-noise-and-one-outcome.md)

A Diósi–Penrose (DP) mass-density law predicts loss of coherence during a static hold, even when the two paths emit the same leading gravitational wave during opening and closing. In this mirror geometry, doubling the counterweight spacing increases the leading path-dependent exterior field by a factor of four. With a \(1\,\mu\mathrm m\) Gaussian smoothing width, it changes the calculated loss rate by only \(0.023\%\). With a \(1\,\mathrm{mm}\) width, it increases the rate by a factor of nearly 16, at an absolute rate too small for this setup. The rate measures the difference between the full mass profiles at the assumed spatial resolution. Converting that rate into the time of one actual outcome requires a further physical law.

## Calculate the static rate with recoil included

Use the [three-body mirror source](mirror-graviton-first-event.md). In path \(s=\pm1\) the mass \(m\) is at \(sx\) and the two masses \(M/2\) are at \(\pm b-s(m/M)x\) on the same axis. Take \(x>0\) and \(x(1+m/M)<b\). The center of mass is fixed and both branches have the same quadrupole. Their first nonzero difference is the mass octupole,

\[
\Delta C_3=2\left[m(1-m^2/M^2)x^3-3mb^2x\right].
\]

The path-dependent potential on the positive axis at \(r\gg b,x\) has leading term \(-G\Delta C_3/r^4\). This is a static field during the hold. The outgoing, branch-dependent waves come from the ramps. Keeping their shapes and durations fixed bounds that radiative contribution uniformly in the wait between them. The two wave packets can interfere, so the outgoing overlap need not be strictly constant as the wait changes. [Mirror radiation calculation](mirror-graviton-first-event.md).

Take the three positions in each path as fixed, neglect other motions, and represent each body in the **collapse kernel** by a Gaussian of coordinate width \(\sigma\). This is an effective density assumption for this calculation. A real apparatus needs its physical mass profiles, including moving internal parts, convolved with the model's regulator. The DP convention here is

\[
\Gamma=\frac{G}{2\hbar}\int d^3r\,d^3r'\,
\frac{\Delta\rho_\sigma(\mathbf r)\Delta\rho_\sigma(\mathbf r')}{|\mathbf r-\mathbf r'|}.
\tag{1}
\]

The off-diagonal path element decays by \(e^{-\Gamma H}\) over a hold of duration \(H\), after removing deterministic phase. This is the two-path restriction of the Newtonian white-noise mass-density master equation. [Diósi, gravitational master equation](https://wigner.hu/~diosi/prints/1987pla120p377.pdf) · [Tilloy and Diósi, spontaneous localization and a classical signal](https://arxiv.org/html/1509.08705v2).

For Gaussian clouds, their pair kernel is \(K_\sigma(d)=\operatorname{erf}(|d|/(2\sigma))/|d|\), with \(K_\sigma(0)=1/(\sqrt\pi\sigma)\). Insert the six signed branch centers in (1) to get a finite sum. When \(b\gg x,\sigma\), the terms from each body paired with itself across the two branches give

\[
\Gamma_{\rm self}=\frac G\hbar\sum_i m_i^2\left[K_\sigma(0)-K_\sigma(2|d_i|)\right],
\qquad
d_i=(x,-mx/M,-mx/M).
\]

The rest is the interaction between each pair of displaced body profiles. At center spacing \(D\gg |d_i|+|d_j|,\sigma\), the centered double difference of the inverse distance is \(-8d_i d_j/D^3\) to leading order. Multiplying by \(Gm_i m_j/\hbar\) for each unordered pair gives

\[
\Gamma-\Gamma_{\rm self}\sim \frac{31}{4}\frac{Gm^2x^2}{\hbar b^3}
\qquad (b\gg x,\sigma).
\tag{2}
\]

The two center–counterweight pairs each contribute \(+4Gm^2x^2/(\hbar b^3)\). The counterweight pair contributes \(-Gm^2x^2/(4\hbar b^3)\). Thus changing \(b\) leaves the self terms fixed and changes a small \(b^{-3}\) correction in this regime, while the octupole grows in magnitude nearly as \(b^2\).

For \(\sigma\gg b,x\), the Coulomb integral instead weights wave vectors so small that the monopole, dipole and quadrupole cancellations matter. With Fourier convention \(\widehat{\rho}(\mathbf k)=\int d^3r\,e^{i\mathbf k\cdot\mathbf r}\rho(\mathbf r)\), the leading difference is \(e^{-\sigma^2 k^2/2}(ik_z)^3\Delta C_3/6\). Inserting it in (1) with the Fourier Coulomb kernel \(4\pi/k^2\) yields

\[
\Gamma\sim\frac{5G(\Delta C_3)^2}{1344\sqrt\pi\,\hbar\sigma^7}.
\tag{3}
\]

Here the angular integral of \(\cos^6\theta\) gives \(4\pi/7\), and the radial integral of \(k^6e^{-\sigma^2 k^2}\) gives \(15\sqrt\pi/(16\sigma^7)\). Equation (3) therefore gives a factor close to 16 on doubling \(b\) at \(x\ll b\). This is the all-mode rate for a wide Gaussian regulator. The [earlier field-record result](gravity-field-record-resolution.md) instead varied the admitted bandwidth of a specified receiver.

For \(m=10^{-14}\,\mathrm{kg}\), \(M=10^{-12}\,\mathrm{kg}\) and \(x=1\,\mu\mathrm m\), the [checker](mirror_dp_hold_selector_check.py) integrates the full Fourier profile. It separately verifies the resolved cases by summing the real-space pairs.

| Effective width | Rate at \(b=50\,\mu\mathrm m\) | Rate at \(b=100\,\mu\mathrm m\) | Rate ratio |
| --- | ---: | ---: | ---: |
| \(1\,\mu\mathrm m\) | \(14.9951\,\mathrm{s^{-1}}\) | \(14.9917\,\mathrm{s^{-1}}\) | \(0.999771\) |
| \(1\,\mathrm{mm}\) | \(2.985\times10^{-14}\,\mathrm{s^{-1}}\) | \(4.760\times10^{-13}\,\mathrm{s^{-1}}\) | \(15.9489\) |

The octupole ratio is \(4.00040\). At the smaller width the half-visibility hold is \(46.2\,\mathrm{ms}\) in either geometry. These are predictions for the specified profiles and regulator. The half-visibility time does not establish that these masses can be prepared, held and recombined with the required coherence. [Numerical output](results/mirror-dp-hold-selector.txt).

## Identify what would make an event happen

Let \(P_s\) project onto path \(s\), \(Z=P_+-P_-\), and \(p_s=\operatorname{Tr}(P_s\rho)\) at the start of the hold. Three different processes can give the same averaged DP channel on these held paths, including its action on an entangled reference.

- **Exact projection at a random time.** Postulate physical events with jump operators \(\sqrt{\Gamma}\,P_s\). The sum of the hazards is \(\Gamma\), so the time of the first event has survival \(e^{-\Gamma H}\). Before that event the normalized state and its path weights are unchanged, up to known phase. At the event the relative hazards \(\Gamma p_s\) give the Born weights. The conditional state is now in a single path and a subsequent ideal path readout confirms it. To obtain a contemporaneous record one must specify a physical mark that carries \(s\). Equation (1) supplies the rate in this model but does not supply such a mark or require a projective jump. [Earlier sharp-clock and exact-declaration bounds](gravity-noise-and-one-outcome.md).
- **Continuous monitoring of mass density.** Take the diffusive path model with Hermitian measurement operator \(\sqrt{\Gamma/2}\,Z\). The normalized path weight \(p=p_+\) satisfies \(dp=2\sqrt{2\Gamma}\,p(1-p)\,dW\), where \(W\) is the innovation Brownian motion. This is a bounded martingale. Its log odds have finite drift \(4\Gamma(2p-1)\) and volatility \(\sqrt{8\Gamma}\), so an initially mixed path weight stays strictly inside \((0,1)\) at every finite time. It converges to 0 or 1 with the initial Born probabilities. An interior limit would keep \(p(1-p)\) bounded away from zero and force its quadratic variation to grow without bound, inconsistent with bounded martingale convergence in mean square. A physical signal \(dY=\sqrt{2\Gamma}(2p-1)\,dt+dW\) can support a finite-confidence latch if the apparatus can access it. At thresholds \(\epsilon,1-\epsilon\) the frequency of the upper latch is \((p_+-\epsilon)/(1-2\epsilon)\) for an initial \(p_+\) between the thresholds. The threshold, latching interaction and signal access are physical inputs for any finite record claim. [Existing finite-confidence record calculation](gravity-field-record-resolution.md).
- **Phase noise.** Give \(Z\) kicks at rate \(\Gamma/2\). Every trajectory preserves both path weights. The parity of the kicks multiplies the off-diagonal by \(\pm1\) and its expectation is \(e^{-\Gamma H}\). The generator \((\Gamma/2)(Z\rho Z-\rho)\) equals \(\Gamma(\sum_sP_s\rho P_s-\rho)\), the unread projector generator. The continuous monitoring has this same averaged generator. During the hold an experiment with access only to the source and its reference sees identical channels when the noise is Markovian and all records are discarded. With a phase tag in hand, the experimenter can correct the phase in every trial. A continuous random Hamiltonian phase with variance \(2\Gamma H\) gives the same unread law and the same reversibility if its phase is known.

The exact-time candidate therefore has a specified stochastic event and derives its outcome statistics from the two path hazards. The measured dephasing would leave all three processes open. The situation differs from a first outgoing graviton as the physical trigger because the DP candidate keeps accumulating hazard while the apparatus is static and no new waves are being emitted.

## Compare the hold dependence and attempt the reversal

Prepare the massive paths entangled with an isolated two-level reference. Keep the opening and closing ramps fixed and vary the static wait \(H\) at both counterweight spacings. Run the protected Bell return with the local force receiver off. Calibrate known coherent phases and ordinary loss over the same hold durations and geometries. In particular, run a matched, independently logged phase-drift control, monitor material motion and other environmental couplings, and vary collection or coupling to the exterior field separately from the hold. Use short-hold returns and the fixed-ramp radiation bound to constrain the ramp contribution. A common-phase control alone would leave ordinary differential phase noise unconstrained. The measured slope would test the extra mass-density rate only to the accuracy of these controls.

In the idealized two-path test, every process above gives a Bell return of \((1+e^{-\Gamma H})/2\) with the added noise unread. In a second run, coherently erase any ordinary path records that the control apparatus can access, or undo a fully resolved phase record in the phase-only candidate. With an ideal protected reference and full phase access, phase correction returns \(F=1\). Even perfect knowledge of the projection time and label cannot recover the original Bell pair after the sharp event using operations on the source alone. The source and reference are then separable, and their Bell fidelity is at most \(1/2\) on those trials. Counting all trials with no postselection gives the sharp-event upper bound \((1+e^{-\Gamma H})/2\), or \(0.75\) at the calculated half-visibility hold. A sensor for a static Newtonian force is a separate coupling and is not presumptively a readout of the stochastic phase or projection mark. [Ordinary static-force reversal](static-force-optimal-eraser.md) · [Near-field force readout limit](near-field-force-noise-limit.md).

The calculation gives a prospective dwell and spacing test of a specified model. A loss that persists after the records actually accessed by the experiment are erased could also come from uncontrolled ordinary degrees of freedom. Gran Sasso's radiation data excluded the natural parameter-free version tested there. They do not measure this mirror hold, demonstrate its projector process, or establish the illustrative widths used here. [Donadi et al., underground test](https://doi.org/10.1038/s41567-020-1008-4).
