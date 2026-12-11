# Can moving a detector mass make it choose an outcome in nanoseconds?

A [follow-up on silicon spin data](paired-coherence-event.md) constructs a covariance-independent check of a shared sharp event and applies it to archived two-spin decays.

For a rigid spherical mass translated in a two-branch echo, standard white-noise Diósi–Penrose (DP) dynamics gives an upper bound that depends on the kinetic-energy budget and time. The mass cancels out at fixed density. Over an 18 ns echo, a silica-density sphere driven with an illustrative energy budget of one 4 GHz excitation per branch can lose at most **\(3.01\times10^{-20}\)** of its contrast through this mechanism. An order-one loss would require at least **88 µJ of mechanical kinetic energy per branch** under the same assumptions. This calculation follows the proposed movable mass attached to a [magnetic readout](current-latch-gravity.md). The single-quantum budget is an example, since a powered amplifier can draw energy from its bias supply. [Flux-qubit timescale and frequency](https://doi.org/10.1038/ncomms13253) · [Standard white-noise DP dynamics](https://doi.org/10.1103/2jm3-4976)

## A mass that moves faster is also harder to move

For two rigid copies of a mass profile \(\rho\) separated by \(d\), use the DP energy \(E_D=(G/2)\iint\delta\rho(\mathbf x)\delta\rho(\mathbf y)/|\mathbf x-\mathbf y|\,d^3x\,d^3y\), and a coherence exponent \(D=\int E_D(t)dt/\hbar\). The profile can be Gaussian smoothed. In Fourier space the two translations contribute \(2(1-\cos(\mathbf k\cdot\mathbf d))\). Bounding this by \((\mathbf k\cdot\mathbf d)^2\), averaging over directions for a radial mass and applying Parseval gives

$$
E_D(d)\le\frac{2\pi G}{3}d^2\int\rho_{\rm smooth}^2(\mathbf x)d^3x
\le\frac{2\pi G}{3}d^2\rho_0 M,
$$

where \(\rho_0\) is the maximum unsmoothed density. The last inequality holds because normalized positive smoothing preserves \(M\) and cannot increase the upper density bound. For a uniform unsmoothed sphere the small-displacement coefficient is exactly \(GM^2/(2R^3)\).

If branch motion is prescribed and its translational kinetic energy never exceeds \(E\) in either branch, the relative speed is at most \(2\sqrt{2E/M}\). For paths that both start and end coincident after time \(T\), \(d(t)\le2\sqrt{2E/M}\min(t,T-t)\). Consequently

$$
D_{\rm echo}\le\frac{4\pi G\rho_0 E}{9\hbar}T^3.
$$

For a latch that only starts coincident and can leave its mass displaced, replace \(\min(t,T-t)\) by \(t\). The exponent bound is four times larger. The input numbers are \(T=18\) ns, \(E=h\times4\,\mathrm{GHz}\), and density \(2,200\,\mathrm{kg/m^3}\). In that open case the upper exponent is \(1.20\times10^{-19}\) and the energy required for exponent one is at least **22 µJ per branch**. The rate assumption is standard Markovian mass-density DP applied to the moving sphere alone. The bound does not include branch-dependent motion of a support, a current-sensitive modification of gravity, nor a change in the mechanism that powers a real detector. It is a necessary energy budget, even before accounting for the forces and bandwidth needed to achieve the fastest possible trajectory.

If a proposed sharp event deletes the branch phase and subsequent calibrated dynamics only reverse the two individual paths, the ensemble phase is at most \(1-q\) when a fraction \(q\) has undergone such an event. Within the modeled DP contribution, this means \(q\le1-e^{-D}\). This uses the constant maximum coherence of a balanced two-branch sample and excludes a post-event process capable of preparing a new superposition. The bound does not identify an actual realization of a stochastic event law.

## Compare with a real return of separated matter waves

In a full-loop Stern–Gerlach experiment, rubidium matter waves separated and were then recombined. At 350 µs coast delays, the run without the last two return pulses had fallen to 16% of its original contrast. The authors saw no visible decay over that range with the return pulses. Using the final published Figure 5 parameters \(a=367\,\mathrm{m/s^2}\), a 5.4 µs gradient pulse, and two 350 µs coasts, a symmetric four-pulse reconstruction gives a 721.6 µs duration and a 0.704 µm maximum separation. The authors optimized actual return pulses, so this is a nominal path reconstruction. The time-saturated DP ceiling below is insensitive to the pulse shape. [Margalit et al., Figure 5 and Methods](https://doi.org/10.1126/sciadv.abg2879)

For one translated Gaussian-smeared point mass the standard rate is

$$
\Gamma_1(d)=\frac{Gm^2}{\hbar}\left[\frac{1}{\sqrt{\pi}\sigma}-\frac{\operatorname{erf}(d/(2\sigma))}{d}\right].
$$

At the 95% lower limit \(\sigma=0.45\) nm from XENONnT, the rubidium-87 path gives an integrated one-atom exponent of **\(1.18\times10^{-20}\)**. Replacing the rate by its saturated maximum for the entire nominal run gives **\(1.19\times10^{-20}\)**. This is a physical scale calculation. The observed contrast recovery verifies reversibility in the apparatus and is far from resolving this DP contribution. [Experimental smearing limit](https://doi.org/10.1103/2jm3-4976) · [Rubidium-87 mass](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ele=Rb)

The experiment used about 10,000 atoms and measured spin population after recombination. Its fringe is a one-body observable. To see why this matters, write the smeared density as \(\mathrm d\Gamma(\mu)\), where \(\mathrm d\Gamma\) sums a one-body operator over particles. For two operators \(\mu,\nu\) in the noise kernel and a one-body observable \(o\),

$$
[\mathrm d\Gamma(\mu),[\mathrm d\Gamma(\nu),\mathrm d\Gamma(o)]]
=\mathrm d\Gamma([\mu,[\nu,o]]).
$$

The DP term therefore acts directly on the mean spin as a one-particle generator even when the noise is common across atoms. During the interferometer the observable includes spin and motion. The nominal trajectory estimate also assumes independent prescribed paths and ignores population dynamics from atom–atom interactions, which can affect the evolution outside this DP term. A coherent branch difference involving all atoms could have an amplified rate. The measured first moment cannot be treated as that collective coherence by inserting the full cloud mass into \(\Gamma_1\).

## A measurement that distinguishes one collective event from accumulated noise

In a two-mode approximation, record the second and higher spin coherences as well as the ordinary fringe. A scan of the spin readout phase can extract \(\langle J_+^2\rangle\) from the second harmonic of the second spin-count moment after calibrated rotations. A common Markovian Gaussian phase multiplies \(\langle J_+^k\rangle\) by \(e^{-k^2\Lambda}\). Independent equal dephasing of the atoms gives \(e^{-k\Lambda}\). A single common Poisson event that sharply reads the occupation number gives \(e^{-\Lambda}\) for every \(k>0\), because each such event deletes all off-diagonal occupation terms. The three models have identical first-order decay. Their second-order exponents are respectively **4**, **2**, and **1** times that decay. These are specific limiting models. A finite spatial correlation length interpolates between common and independent Gaussian noise, and other jump instruments can have different order dependence. The published first-order fringe alone gives the same prediction for all three at matched rates. The proposed test compares a common record with ordinary phase loss while using the same mass motion and pulse controls.

Run `python research/2026-12-outcome-selection/mass_displacement_selection_check.py` with NumPy and SciPy. It verifies closure and the DP trajectory integral, checks the kinetic bound against exact unsmoothed sphere energies over 64 radii, and tests the bosonic commutator and higher harmonics.
