# When does delay uncertainty prevent a definite path record?

16 December 2026 · [Energy-preserving delay receiver](energy-preserving-delay-selector.md) · [Relative latch](relative-latch-anchor-selection.md) · [Protected-reference erasure](gravity-record-erasure-test.md)

A late port click in the stationary delay receiver can give an exact path only if the rival path is genuinely dark. Overlapping, unread variations in the delay remove this exclusive record even if the receiver can measure the entire photon. For one energy-preserving probe, a Gaussian differential delay also imposes a calculable error floor on every accepted announcement. A shared delay can be canceled in both rails, restoring the exact interference zero without changing the energy budget. The cancellation has to hold for the physical delays, including the geometry within each source path.

## Let a held path have an uncertain delay

Hold the original path \(j=0,1\) without transfer. Conditional on it, let \(T\) have distribution \(\nu_j\) in the signal rail relative to the reference rail. This may be a classical drift or the spectral distribution of a quantum geometry coordinate. For the quantum realization, use a controlled rail phase that is diagonal in that coordinate and discard the geometry register at the receiver. The retained single photon is in the state

\[
\rho_j=\int |\psi_T\rangle\langle\psi_T|\,\nu_j(dT),\qquad
|\psi_T\rangle=\int_0^\infty f(\omega)|\omega\rangle
     \frac{|R\rangle+e^{-i\omega T}|S\rangle}{\sqrt2}\,d\omega . \tag{1}
\]

Here \(f\) is the same normalized spectrum on both paths. The held label has degenerate energy in the model. The delay interaction preserves each optical energy sector. We ask whether an actual latch hit triggered by the photon alone can make one source path definite, as in the [matched-delay candidate](energy-preserving-delay-selector.md). The event law in that candidate declares the exclusive port actual and uses its norm-square probability. A port with ambiguous origin cannot serve as that exact label under the same path-preserving calibration.

Suppose \(\nu_0,\nu_1\) are mutually absolutely continuous, as they are for unequal-mean Gaussians of positive variance. For any positive photon effect \(E\), if \(\operatorname{Tr}(E\rho_1)=0\) then \(\|E^{1/2}\psi_T\|=0\) for \(\nu_1\)-almost every \(T\). The same is true for \(\nu_0\). Thus every effect impossible on one held path is also impossible on the other. This argument includes access to the photon spectrum and its temporal coherences, with arbitrary abstention. It also applies to a finite sequence of probes sharing the same held delay, if the receiver's entire input state given \(T\) depends on the original path only through \(T\). A later operation that reads the geometry or changes the relative delay supplies a different information channel. [Rudolph, Spekkens and Turner, mixed-state discrimination](https://arxiv.org/abs/quant-ph/0303071).

## Bound accepted errors for the energy-preserving receiver

Let \(\nu_j\) be Gaussian with means \(\mu_j\) and a common differential standard deviation \(\sigma>0\). Write \(\Delta=\mu_1-\mu_0\) and \(r=e^{-\omega^2\sigma^2/2}\). At each frequency, the rail states have the matrix form \(\rho_j(\omega)=(I+r\,\boldsymbol n_j\cdot\boldsymbol\sigma)/2\), where \(\boldsymbol\sigma\) is the vector of Pauli matrices and the two unit vectors lie in the equatorial plane with angle difference \(\omega\Delta\).

For a positive effect announcing path 0, the best likelihood ratio at that frequency is the largest generalized eigenvalue of \(\rho_0(\omega),\rho_1(\omega)\). This follows from minimizing the constant \(\Lambda\) in \(\rho_0\preceq\Lambda\rho_1\). A scaled effect in the maximizing eigenvector direction attains it for one announcement. The two generalized eigenvalues multiply to one and sum to \(2+4u^2\), where

\[
u(\omega)=\frac{|\sin(\omega\Delta/2)|}{\sqrt{e^{\omega^2\sigma^2}-1}} . \tag{2}
\]

The largest is \((\sqrt{1+u^2}+u)^2\). With equal prior path probabilities, the minimum probability that this accepted label is wrong at that frequency is

\[
e_{\min}(\omega)=\tfrac12\left(1-\frac{u(\omega)}{\sqrt{1+u(\omega)^2}}\right). \tag{3}
\]

The same bound holds for the other label by symmetry. Combining frequency sectors with any positive frequency-diagonal acceptance can never improve the best sector's conditional confidence. In fact \(|\sin y|\le |y|\) and \(e^x-1\ge x\) give \(u\le|\Delta|/(2\sigma)\) at every frequency. Therefore a single probe and any such energy-diagonal receiver obey

\[
e_{\min}\ge\tfrac12\left(1-\frac{|\Delta|}{\sqrt{\Delta^2+4\sigma^2}}\right) . \tag{4}
\]

Arbitrarily rare acceptance and higher optical frequency do not make this number vanish. The sector-specific bound can be stronger, and an apparatus restricted to the original passive null tests may be less capable than this optimum. Equation (4) is for one probe and frequency-diagonal effects. A coherent external energy reference can permit effective measurements that mix frequency sectors, even when total energy is conserved. The impossibility of a strictly exact label in (1) still applies. [Croke et al., maximum-confidence measurement](https://arxiv.org/abs/quant-ph/0604026).

## Supply a physical reference that cancels the uncertainty

The exact port can be restored if the reference and signal rails have the same uncertain delay for each geometry setting. Write their delays as \(s(z)\) and \(s(z)+\mu_j\). Then at fixed energy the common factor \(e^{-i\omega s(z)}\) multiplies both rails. The remaining rail vector depends only on \(j\), and the rival-matching null is exact across the spectrum. The port label can again be stored in equal-energy orthogonal channels. This cancellation is a condition on the interaction and the reference rail, not a further event. If an exclusive port becomes actual, the norm-square rule of the calibrated receiver gives the Born proportions. Neither passive common-delay cancellation nor the geometry's energy conservation makes that actual selection by itself.

For Gaussian rail uncertainties \(\sigma_R,\sigma_S\) with correlation \(\rho\), the relevant residual is \(\sigma^2=\sigma_R^2+\sigma_S^2-2\rho\sigma_R\sigma_S\). Near-perfect common-mode rejection gives a small error under (3). An exactly dark rival in this model requires zero differential noise. For a proposed gravity delay, the two rails would have to share the geometry fluctuations while keeping distinct branch-dependent mean responses. Measure both quantities independently. The usual gravitational propagation delay motivates the carrier hypothesis. It does not supply the branch-dependent geometry control or an objective latch. [Shapiro, gravitational propagation delay](https://doi.org/10.1103/PhysRevLett.13.789).

## Compare the port statistics and the protected return

In the original two-null receiver with references matched to the mean delays, the true and false port probabilities at each frequency are \(q_t=[1-r\cos(\omega\Delta)]/4\) and \(q_f=(1-r)/4\) on either definite path. Integrate over the calibrated spectrum for the full receiver. For a narrow-band example with \(\omega\Delta=\pi\) and \(\omega\sigma=0.5\), the true port has probability **47.06%**, the false port **2.94%**, and an accepted port label is wrong on **5.88%** of those trials. The error equals the best single-frequency confidence limit at this setting. If the delay is fully common to both rails, the false port vanishes even at that same absolute timing noise.

Use the same source and isolated reference in a companion reversal. Keep the detector and the ordinary geometry-dependence coherently accessible and undo their joint write before opening any port. The ideal coherent return has unit signed contrast, using the ready-probe weighting in the [delay test](energy-preserving-delay-selector.md). This requires a known inverse that restores both held branches and decodes any branch-specific geometry preparation into a common ready apparatus state. If an objective three-way port projection already happened, the corresponding contrast is \(2q_tq_f+(1-q_t-q_f)^2\) for the symmetric calibration. Each term comes from multiplying the two held-path probabilities for the same recorded port after inverse evolution and projection onto the ready probe and apparatus state. In the example this is **0.27765**. The objective port projection with \(q_f>0\) is only a partial localization of the original path. A candidate that asserts a sharp original-path event at that point would need an extra process or record.

Interleave equal common delays, calibrated differential jitter, deliberately lost records and matched force-off controls. If the geometry affected the carriers and is inaccessible to the reversal, its ordinary coherence loss can lower the recovered contrast. It must be bounded independently before inferring a physical choice. The bounds here are derived for the frozen geometry model. The proposed gravity experiment and an irreversible selection at the port remain unverified. [Protected-reference erasure](gravity-record-erasure-test.md).

The [checker](differential_delay_noise_selection_check.py) verifies the generalized eigenvalues and energy-diagonal bound, the common-delay null, the dark port statistics, and the return-weighted contrast.
