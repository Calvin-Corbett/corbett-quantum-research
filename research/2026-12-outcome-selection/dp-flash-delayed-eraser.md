# Can the same gravity record be read as a flash or erased?

17 December 2026 · [Compatible flash spectra](dp-flash-spectral-limit.md) · [Optimal rate and precision](dp-flash-rate-precision.md) · [Protected-reference erasure](gravity-record-erasure-test.md)

One physical register can give a fuzzy position report or a reversible momentum kick in a coherent realization of the same Diósi–Penrose (DP) channel. A late read of that register distinguishes the coherent interaction from a flash that already wrote an inaccessible position record. This comparison needs no second device that logs the random force independently. It does require coherent access to the outgoing register, which has yet to be established for the gravitational candidate.

## Give one event an explicit physical interaction

Use the translation-covariant one-body DP channel for a Gaussian mass of width \(\sigma\). The total event rate in this realization is \(C=Gm^2/(\hbar\sqrt\pi\,\sigma)\), with \(G\) Newton's constant. Here a clock event means an interaction with a fresh register, irrespective of whether a later measurement is made on it. Put \(\mathbf t=\sigma\mathbf k\), where \(\hbar\mathbf k\) is the momentum transfer. Prepare the register with momentum wavefunction

\[
\widehat f(\mathbf t)=\sqrt{p(\mathbf t)},\qquad
p(\mathbf t)=\frac{e^{-|\mathbf t|^2}}{2\pi^{3/2}|\mathbf t|^2}.
\tag{1}
\]

Work in dimensionless register coordinates \(\mathbf u\) conjugate to \(\mathbf t\). The interaction on a held path \(\mathbf x\) translates the register by \(\mathbf x/\sigma\). Equivalently it multiplies the register's momentum amplitude by \(e^{-i\mathbf t\cdot\mathbf x/\sigma}\). This is a unitary conditional translation, and the total clock rate is the same for both paths. Put independent Poisson times of rate \(C\) on these interactions. The clock and the fresh register are model inputs, while the spectrum (1) is fixed by matching the specified DP generator. This is a single-body realization. A closed apparatus needs the actual recoil and mass distributions in its rate calculation. [Vacchini, momentum transfers and localization master equations](https://arxiv.org/abs/quant-ph/0701218) · [Previous spectral calculation](dp-flash-spectral-limit.md).

For two held paths separated by \(d>0\), write \(D=d/\sigma\). One unread event multiplies the source coherence by

\[
\gamma(D)=\langle f_{\mathbf x'}|f_{\mathbf x}\rangle
=\frac{\sqrt\pi}{D}\operatorname{erf}(D/2).
\tag{2}
\]

The Poisson average is \(\exp[-CH(1-\gamma)]\), giving exactly the DP decay after hold \(H\). Keep the register coherent until after it leaves the source.

- Reading the register position \(\mathbf u\) applies the localizing operator \(f(\mathbf u-\hat{\mathbf x}/\sigma)\). Given a clock event, the density of a position mark on a superposition of held paths is the Born mixture of the translated \(|f|^2\). The conditional amplitudes update by multiplication. This becomes an actual position event at the initial clock time only if the model postulates that the mark was already written then.
- Reading the register momentum applies the phase unitary \(e^{-i\mathbf t\cdot\hat{\mathbf x}/\sigma}\) with probability density \(p(\mathbf t)\) independent of the input path. Apply the inverse unitary to the source to recover every coherent trajectory, including its entanglement with a protected reference. This environment-assisted recovery is a standard consequence of measuring a random-unitary dilation in its momentum basis. Here the momentum and position alternatives are reads of the same matched register. [Gregoratti and Werner, environment-assisted correction](https://arxiv.org/abs/quant-ph/0209025).

## Calibrate how much path information the mark carries

Let \(u=|\mathbf u|\) and \(\mathrm{Daw}(v)=e^{-v^2}\int_0^v e^{s^2}\,ds\). The three-dimensional inverse Fourier transform of (1) gives

\[
 f(u)=\frac{\sqrt2}{\pi^{5/4}u}\,\mathrm{Daw}(u/\sqrt2).
\tag{3}
\]

Indeed the radial sine integral is \(\int_0^\infty e^{-t^2/2}\sin(tu)\,dt=\sqrt2\,\mathrm{Daw}(u/\sqrt2)\). The ratio \(\mathrm{Daw}(u/\sqrt2)/u\) is a positive mixture of Gaussians in \(u\) by substituting \(s=vu/\sqrt2\) in the Dawson integral. Thus \(f\) is positive and decreases radially. The best balanced single-mark guess is the nearer held center, with probability of error

\[
\epsilon(D)=\frac12\int_{D/2}^\infty 4\pi u^2 f(u)^2
\left(1-\frac{D}{2u}\right)\,du
\ \sim\ \frac{2}{\pi^{3/2}D}\quad(D\to\infty).
\tag{4}
\]

The radial integral weights the portion of a sphere beyond the midplane of the two held positions. The inverse-distance error comes from \(f(u)\sim\pi^{-5/4}/u^2\), which also gives infinite RMS position error. At \(D=4\) the first mark guesses the path incorrectly \(10.11\%\) of the time. A finite mark sequence has positive likelihood for both paths. On stable distinct paths an infinite sequence identifies the path almost surely because the translated probability distributions differ. The branch probabilities of that eventual identification are the Born weights. In this profile convergence can use empirical frequencies of bounded position bins, without needing a finite variance. [Dawson integral](https://dlmf.nist.gov/7.2.E5).

## Test whether the position mark was already written

Start the source and an isolated reference in a balanced Bell state. On trials with exactly one registered interaction, choose the momentum read after the field register leaves the source. Full coherent access gives fidelity \(1\) after the phase correction.

Compare a postulate that an actual classical position mark is made at the clock event and remains outside the eraser's control. The source conditioned on that mark has normalized Schmidt amplitudes \(a,b\) proportional to the two values of \(f\) in the position read. Supplying even the hidden mark to the recovery cannot raise the Bell fidelity above \((1+2ab)/2\). The bound follows because deterministic local recovery cannot increase the trace norm of the partial transpose, and the Bell projector's partial transpose has operator norm \(1/2\). A quantum marker prepared from the classical mark alone cannot improve this bound. Average over marks, using positivity of \(f\), to obtain

\[
F_{\rm prior\ mark}^{(1)}
\le\frac{1+\int f(\mathbf u-\mathbf x/\sigma)
                     f(\mathbf u-\mathbf x'/\sigma)d^3u}{2}
=\frac{1+\gamma(D)}2 .
\tag{5}
\]

At \(D=4\) this ceiling is \(0.7205\), even when the actual position label can be read and used. A stronger candidate in which the same clock projects onto one entire path has ceiling \(1/2\) on a one-event trial. A conventional monitor that already copied the position into an uncontrolled classical record gives the same obstruction as the fuzzy prior-mark candidate. The comparison tests timing of a persistent position update. It does not identify the cause of a prior record when an uncontrolled copy can account for it.

## Allow missing records and a finite momentum resolution

For a branch pair along the measurement axis, use the marginal \(p_1(t)=E_1(t^2)/(2\sqrt\pi)\) from the earlier spectral calculation. If captured momentum is binned into intervals \(I_j\), the recovered one-event coherence after an optimal phase per bin is

\[
A_\Delta(D)=\sum_j\left|\int_{I_j}p_1(t)e^{iDt}\,dt\right|.
\tag{6}
\]

This follows by maximizing the real part of the accumulated conditional phase in each bin. It is also the optimal deterministic source recovery for the specified readout. Each conditioned two-path state is a maximally correlated density operator on the source and reference, and its partial-transpose trace norm is one plus twice the surviving off-diagonal magnitude. If every bin has width at most \(\Delta\) and \(D\Delta\le\pi\), a bin-midpoint correction guarantees \(A_\Delta\ge\cos(D\Delta/2)\). Only the phase modulo \(2\pi\) is needed, so a receiver that bins that phase directly could also be used.

If an independent fraction \(\eta\) of these registers is captured, the coherent model has a one-event factor \(\gamma+\eta(A_\Delta-\gamma)\). The lost registers still contribute \(\gamma\). Now suppose an independent fraction \(\lambda\) of these interactions makes an irreversible position mark, with the ordinary marker degrees of freedom still available at the calibrated capture efficiency for the other events. For the specified momentum measurement, granting the recovery the prior-mark status and the mark values can only improve it. Applying the per-event fidelity bounds to the independent conditioned histories then gives

\[
F(H)\le
\frac{1+\exp\{-CH[1-\gamma-(1-\lambda)\eta(A_\Delta-\gamma)]\}}{2}.
\tag{7}
\]

The experiment counts every trial in (7). The coherent case attains equality by phase correction. At a nonzero prior-mark fraction this is an upper bound, even if the actual receiver cannot tell which events wrote an irreversible mark. Equivalently an observed return can bound the early-mark fraction from above if the calibration and independence assumptions hold. At \(D=4\), \(CH=1\), \(\eta=0.8\) and dimensionless momentum-bin width \(0.2\), \(A_\Delta=0.97369\). Coherent recovery predicts \(0.9378\). An early mark on \(25\%\) of events permits at most \(0.8936\), and a mark on every event permits at most \(0.7859\). All these cases have the same unread return \(0.7859\). [Numerical output](results/dp-flash-delayed-eraser.txt).

Use prepared positions to calibrate the position histogram and path independence of the clock and capture. Choose between position and momentum on the same outgoing modes, with the same trigger gate. Compare receiver-off data and equal opening and closing ramps, and inject independently recorded differential phase shifts to calibrate imperfect correction. Vary \(\eta\) or the momentum bin width while holding the source evolution fixed. This changes the coherent prediction in a known way. Independently constrain uncontrolled records in the trapping and amplification apparatus. The checker validates the position overlap by integrating (3), computes the binned momentum correction and sums the Poisson histories. The interaction is an explicit coherent realization of the DP channel, so an engineered analog is possible in principle. Neither that realization nor the definite-mark postulate supplies evidence that gravity has such an accessible register.
