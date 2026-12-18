# How sharp can a position flash be without changing the gravity noise?

17 December 2026 · [Continuous pointer refinement](gravity-pointer-refinement.md) · [Finite-resolution mass flashes](finite-resolution-mass-flash.md) · [Protected-reference erasure](gravity-record-erasure-test.md)

A Gaussian-regularized Diósi–Penrose (DP) channel can accommodate a random position mark that localizes the wavefunction gradually. The same channel cannot contain a positive-rate flash that certifies a bounded region, if the remaining evolution must be an independent, translation-covariant Markovian dephasing process. A Gaussian mark is possible above a calculable minimum width. Marked localization and reversible phase kicks still give the same unread channel. Reading their records and attempting a reversal separates their predictions.

## Specify what happens at one event

Hold the center \(\mathbf x\) of a single Gaussian mass profile of total mass \(m\) and coordinate standard deviation \(\sigma\). The putative observable is its position. This is the translation-covariant one-body Newtonian model. In a closed apparatus, the density of the rest of the apparatus and any recoil also need to enter the DP rate. In particular, this calculation uses a different density from the earlier mirror geometry. Remove known phases and keep the position branches static. The DP rate is

\[
\Gamma_{\rm DP}(\mathbf d)=C\left[1-\frac{\sqrt\pi\,\sigma}{|\mathbf d|}
   \operatorname{erf}\!\left(\frac{|\mathbf d|}{2\sigma}\right)\right],
\qquad C=\frac{Gm^2}{\hbar\sqrt\pi\,\sigma},
\tag{1}
\]

where \(\mathbf d\) is the difference of the held centers. The rate vanishes at \(\mathbf d=0\) by continuity. [DP master equation](https://doi.org/10.1016/0375-9601%2887%2990681-5) · [Regularized DP mass dynamics](https://doi.org/10.1103/PhysRevA.90.062105).

Postulate a Poisson clock of rate \(\kappa\) and an actual mark \(\mathbf y\) at each jump. With \(\int |f|^2=1\) and real \(f\), the jump operator density is

\[
L_{\mathbf y}=\sqrt{\kappa}\, f(\mathbf y-\hat{\mathbf x}).
\]

The integral of \(L_{\mathbf y}^\dagger L_{\mathbf y}\) is \(\kappa I\). The first waiting time is therefore exponential and independent of the input state. On a position state \(|\psi\rangle\), the conditional mark density is \(\int d\mathbf x\,|\psi(\mathbf x)|^2 |f(\mathbf y-\mathbf x)|^2\). At the event, the state is multiplied by \(f(\mathbf y-\mathbf x)\) and normalized. A readout that couples to the physical mark could record \(\mathbf y\). This postulate is the part that specifies a definite event. A compactly supported \(f\) would give exactly zero amplitude outside the translated support after one mark. The Gaussian example below gives a definite mark with residual amplitudes on competing paths. The use of Poissonian mass readouts predates this calculation. The question here is whether such jumps can be a component of a fixed DP channel. [GRW and translation-covariant decoherence](https://arxiv.org/abs/quant-ph/0701218) · [Piccione and Bassi, gravitational Poissonian spontaneous localization](https://doi.org/10.1088/1361-6382/ae1540).

## Match the full spectrum of the same unread channel

Use the dimensionless variable \(\mathbf t=\sigma\mathbf k\), where \(\hbar\mathbf k\) is a momentum transfer. For symmetric probability densities of \(\mathbf t\), the decoherence rate is the integral of \(1-\cos(\mathbf t\cdot\mathbf d/\sigma)\) against the rate density. The Fourier Coulomb kernel \(4\pi/k^2\) and the squared Gaussian form factor give the three-dimensional DP density and its axial marginal

\[
p^{(3)}_{\mathrm{DP}}(\mathbf t)=
   \frac{e^{-|\mathbf t|^2}}{2\pi^{3/2}|\mathbf t|^2},
\qquad
p^{(1)}_{\mathrm{DP}}(t)=\frac{E_1(t^2)}{2\sqrt\pi},
\qquad E_1(u)=\int_u^\infty e^{-v}\frac{dv}{v}.
\tag{2}
\]

Both densities integrate to one and the DP rate density is \(C p_{\mathrm{DP}}\). The one-dimensional reduction describes motion along a fixed axis. If only that motion and its axial position mark are to be reproduced, it is sufficient to match this marginal. A model for arbitrary translations in three dimensions has to match the full density.

With unitary Fourier convention for \(\hat f\), the flash damps a coherence by the autocorrelation of \(f\). Thus its normalized momentum density is \(p_f(\mathbf t)=\sigma^{-D}|\hat f(\mathbf t/\sigma)|^2\) in dimension \(D\), and its rate density is \(\kappa p_f\). If the flashes and a translation-covariant Markovian residual sum to (1), their spectra must satisfy

\[
\kappa p_f(\mathbf t)\le C p_{\mathrm{DP}}(\mathbf t)
\qquad\text{for almost every }\mathbf t .
\tag{3}
\]

For necessity, the residual dephasing function of \(\mathbf d\) must have a nonnegative Lévy measure. Uniqueness of the Lévy–Khintchine representation fixes its measure away from zero to the difference of the two displayed measures. Adding a Gaussian diffusion term cannot offset a negative part at nonzero \(\mathbf t\). Conversely the nonnegative difference in (3) implements exactly the residual by independent symmetric phase kicks. This is a global condition on all separations in the translation representation. Comparing two decay rates at one separation cannot establish it. [Vacchini, translation-covariant generators and Lévy processes](https://arxiv.org/abs/0903.0749).

### A flash with strictly bounded range is obstructed

For any \(\kappa>0\), (3) bounds \(|\hat f|\) by a Gaussian times the square root of the factors in (2). In either dimension the singularity near zero is integrable for \(|\hat f|\), and \(\hat f\) remains integrable after multiplication by \(e^{R|\mathbf k|}\) for every finite \(R\). The inverse Fourier integral thus extends \(f\) to an entire function, by absolute convergence on bounded sets of complex arguments. Such a nonzero \(f\) cannot vanish on an open set of real positions. A bounded-support position flash is excluded. This applies to localizing flashes that are present as independently averaged events. It leaves open Hamiltonian dynamics and other ways of producing records that change the assumed unread channel.

The same test does allow flash rates all the way to \(C\) for other shapes. Choosing \(\hat f(\mathbf k)=\sqrt{p_{\rm DP}(\sigma\mathbf k)\sigma^D}\) uses the full spectrum. In three dimensions its amplitude varies as \(1/|\mathbf k|\) at small wave vector. Its gradient has divergent squared integral there, so by Plancherel this full-rate profile has infinite position variance. The analytic tails and the rate both matter when comparing localization laws.

## Calculate the rate for Gaussian position marks

Let the mark error \(|f(\mathbf y-\mathbf x)|^2\) be Gaussian with coordinate standard deviation \(s=r\sigma\). Its normalized kick density is

\[
p^{(D)}_r(\mathbf t)=
\big(\sqrt{2/\pi}\,r\big)^D e^{-2r^2|\mathbf t|^2}.
\]

Let \(\delta=2r^2-1\). For \(r\le1/\sqrt2\), the ratio \(p_{\mathrm{DP}}/p_r\) tends to zero at large wave vector, giving no positive Gaussian flash rate. For \(r>1/\sqrt2\), minimize this ratio to obtain the exact limits

\[
\frac{\kappa^{(3)}_{\max}}{C}
=\frac{e\,\delta}{2^{5/2}r^3},
\qquad
\frac{\kappa^{(1)}_{\max}}{C}
=\frac{1}{2\sqrt2\,r}\inf_{u>0}e^{(1+\delta)u}E_1(u).
\tag{4}
\]

In three dimensions the minimizing \(u=|\mathbf t|^2\) is \(1/\delta\). The largest possible rate among Gaussian profiles is \(eC/(3\sqrt3)\simeq0.52313C\) at \(r=\sqrt{3/2}\). In one dimension \(u e^uE_1(u)=1/(2r^2)\) determines the unique minimizing \(u\). The derivative of this left-hand side is positive since it is the average of \(u/(u+v)\) against \(e^{-v}dv\). The best rate across Gaussian widths is \(0.67207C\) at \(r\simeq1.56669\). It follows from differentiating the minimized ratio, which gives \(u=1/(4r^2)\) at the maximum, and then \(e^uE_1(u)=2\). The rate tends to zero at the threshold and for very broad marks, so this unique extremum is a maximum. Just above the threshold, the one-dimensional rate is asymptotic to \(eC\delta/2\). To bound the error, write \(e^uE_1(u)=\int_0^\infty e^{-v}(u+v)^{-1}dv\) and use \(1/(u+1)\le e^uE_1(u)\le1/u\) before minimizing. [Numerical output](results/dp-flash-spectral-limit.txt).

For a superposition of finitely many stationary distinct positions, the diagonal jump law assigns a product of Gaussian mark likelihoods to each path, weighted by its initial Born weight. An infinite sequence of marks identifies a position almost surely by the sample mean and has the input Born proportions. A finite Gaussian history has positive likelihood for all paths. A nearest-center label can be a useful finite record, with nonzero error. For a balanced pair separated by \(d\), a single Gaussian mark's best wrong-side probability is \(\Phi(-d/(2s))\), with \(\Phi\) the unit normal cumulative distribution function.

## Compare the flash with reversible noise at the same averaged rate

Entangle the two source paths with an isolated reference. For the separation \(d\), the overlap of the square roots of the two mark densities is \(b=\exp[-d^2/(8s^2)]\). Hold the branches without feedback until \(H\), and suppose reference runs have perfect access to the residual phase tag and to every flash time and mark. After phase correction, a given record rescales the two Schmidt amplitudes by the corresponding Gaussian likelihood square roots. There is no deterministic recovery on the source that increases the resulting fidelity with the initial Bell state beyond \((1+2uv)/2\), with \(u,v\) the normalized, nonnegative Schmidt amplitudes. This follows from the trace norm of the partial transpose, which is nonincreasing under trace-preserving operations on the source. The overlap with the Bell projector is bounded by half that norm, and phase alignment attains the bound. Averaging all trials, separated by the number \(n\) of Poisson flashes, gives an average \((1+b^n)/2\) for each \(n\). Thus the corrected Bell fidelities are

\[
 F_{\rm flash}=\frac{1+e^{-\kappa H(1-b)}}{2},
\qquad F_{\rm phase}=1 .
\tag{5}
\]

The second case is the same entire DP spectrum implemented only as phase kicks with a complete phase record. Both give \((1+e^{-\Gamma_{\rm DP}(d)H})/2\) when the records are discarded. No trial is discarded in (5). With incomplete phase access, ordinary phase noise can give a smaller return, so calibrating that access is essential.

For illustration use \(m=10^{-14}\,\mathrm{kg}\), \(\sigma=1\,\mu\mathrm m\), the optimal three-dimensional Gaussian width \(s=\sqrt{3/2}\,\sigma\), and \(d=4\sigma\). The flash rate is \(18.68\,\mathrm{s^{-1}}\), with median first mark \(37.1\,\mathrm{ms}\) and \(5.12\%\) first-mark classification error for the two balanced paths. At \(H=1/\kappa=53.5\,\mathrm{ms}\), the common unread fidelity is \(0.672\). The model with an actual Gaussian flash allows \(0.739\) after the specified correction, and the phase-only model allows \(1\). These are different marked instruments at the same unread rate, calculated for the one-body density assumption.

To test this, calibrate the mark's spread on separately held paths, and compare the protected-reference return before and after erasing or correcting the ordinary field record. Use independent injected differential phase kicks, receiver-off measurements and matched opening and closing ramps to constrain imperfect reversal and path leakage. A force reading must be calibrated as a readout of the hypothesized flash before it can count as the mark itself. The [checker](dp_flash_spectral_limit_check.py) integrates the two kick spectra independently, checks the rate bounds and evaluates the Poisson-averaged return. No gravitational flash or mark receiver of this type has been measured for this setup. The result constrains which definite-event laws could coexist with a smooth DP channel, and gives a test conditional on physical access to the records.
