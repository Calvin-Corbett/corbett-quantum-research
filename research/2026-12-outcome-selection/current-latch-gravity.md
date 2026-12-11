# Can gravity choose the direction recorded by a magnetic latch?

A [follow-up displacement calculation](mass-displacement-selection.md) bounds how much standard gravity-related dephasing a finite-energy mass movement could produce on the readout timescale.

A magnetic readout can distinguish clockwise and counterclockwise current even in a model where both alternatives have exactly the same mass distribution. For that pair, a gravitational monitor that reads only instantaneous mass density has zero information about the sign. Giving each moving piece of a uniform current a separate collapse rate adds a physical assumption: the noise must respond to those labels even where the total densities cancel. There are two distinct ways gravity could still see motion. A time-resolved probe could detect changes in density correlations, or a relativistic probe could measure the mass current itself. Neither effect supplies a rule for one actual result by itself. [Flux-qubit readout experiment](https://doi.org/10.1038/ncomms13253) · [Earlier Penrose-inspired proposal for blocks of supercurrent](https://arxiv.org/abs/0706.3976)

## What an instantaneous mass record reads

Take a closed ring with uniform stationary mass density in both current states. Equal and opposite flow leaves the scalar density unchanged while reversing the mass current. The kinetic-energy density is also even under reversal in this idealization. Real flux circuits can break the symmetry through bias fields, nearby moving material, or the electromagnetic energy distribution. Those contributions would have to be measured for a real sensor.

For a Newtonian Diósi–Penrose kernel with linear smoothing, the contribution of a difference in classical mass profiles \(\delta\rho\) to the dephasing rate is proportional to its quadratic norm, \(\langle\delta\rho,K\delta\rho\rangle\). Writing the ring as pieces gives

$$
\bigg\|\sum_i\delta\rho_i\bigg\|_K^2=\sum_i\|\delta\rho_i\|_K^2+\sum_{i\ne j}\langle\delta\rho_i,K\delta\rho_j\rangle=0.
$$

Every tile can have moved between the two branches while the sum of the two tiled densities stays the same. The cross terms exactly cancel the positive sum of individual tile terms. The verifier demonstrates this with 16 translated blocks and a regularized positive Fourier kernel. Retaining only the positive terms would correspond to assigning independent records to the blocks. To apply a piecewise proposal as a physical collapse law, specify what distinguishes those blocks and couples that information to the noise. [Diósi–Penrose dynamics and mass smearing](https://doi.org/10.1038/s41567-020-1008-4) · [Supercurrent block proposal](https://doi.org/10.1080/14786430801941824)

There is a quantum version that uses the full instantaneous distribution, including fluctuations. On a homogeneous ring let the two many-body states differ by opposite boosts \(U_{\pm k}=\exp(\pm ik\sum_i\theta_i)\). Their squared position-space wavefunctions are identical. Every measurement operator diagonal in the positions has the same outcome probabilities. More generally, an instrument whose Kraus operators are position-diagonal, with only diagonal dynamics between its operations, has the same law of complete records under both boosts. Each Kraus product commutes with both boosts and the initial state has the same position density in the two branches. This includes frozen density monitoring with adaptive choice of a diagonal measurement. Such monitoring can still disturb the state and reduce later observed coherence. Its record has no information with which to pick the current sign during that stage.

## What changes once the detector can follow motion

For a Galilean-invariant fluid on a ring, write \(M_q=m\sum_i e^{-iq x_i}\) for the mass-density Fourier mode at signed wave number \(q\). After a boost of speed \(v\), the Hamiltonian transforms to \(H+vP+Nm v^2/2\) with \([H,P]=0\) and \([P,M_q]=-\hbar q M_q\). Thus the ordered two-time correlator becomes

$$
C_v(q,t)=\langle M_q(t)M_{-q}(0)\rangle_v=e^{-iqvt}C_0(q,t).
$$

Its frequency spectrum, using the Fourier convention \(\int e^{i\omega t}C(t)dt\), shifts by \(qv\). A probe that can resolve the direction of a density wave and its frequency can in principle distinguish the signs. For a single particle transitioning between momentum states this shift follows directly from the energy difference. The verifier checks that limiting calculation in an explicit momentum basis. This is a model of motion sensing, not a prediction for the gain of gravity acting on a real superconducting condensate. A spatial density snapshot supplies neither the separation in time nor the directional reference.

## Size of the ordinary gravitational signal from the carrier current

Knee et al. used a flux qubit with a persistent current of 170 nA, a Josephson bifurcation amplifier for readout, and an 18 ns interval between control pulses. Use that current and interval for scale. Model its carrier current as a thin circular loop of illustrative radius \(R=1\,\mu\mathrm m\). The branch contrast in electron mass current is \(\Delta J_m=2(m_e/e) I=1.9331\times10^{-18}\,\mathrm{kg/s}\). This uses a bare-carrier mass-to-charge ratio and excludes the lattice, field momentum, shielding and supports. It is an example for the loop contribution, not a bound on every fluctuating mass in the apparatus. [Measured flux-qubit parameters](https://pmc.ncbi.nlm.nih.gov/articles/PMC5097155/)

In stationary linearized general relativity, the off-diagonal metric is sourced by mass current. Taking its curl for the thin loop gives an axial gyroscope precession contrast

$$
|\Delta\Omega(z)|=\frac{4\pi G}{c^2}\frac{\Delta J_m R^2}{(R^2+z^2)^{3/2}}.
$$

The far field agrees with the ordinary axial Lense–Thirring rate \(2G\Delta L/(c^2 z^3)\), where \(\Delta L=2\pi R^2\Delta J_m\). At \(z=R\), the contrast is **\(6.38\times10^{-39}\,\mathrm{rad/s}\)**, or **\(1.15\times10^{-46}\) radians** over 18 ns. An ideal spin-1/2 gyroscope polarized across that rotation axis would gain \(\tfrac12|\sin(\Delta\Omega\,t/2)|\) in branch-guessing probability above chance for equal priors. This scale pertains to ordinary relativistic precession and does not determine the strength of a hypothetical new collapse interaction. [Gyroscope precession in weak gravity](https://ntrs.nasa.gov/api/citations/19890018085/downloads/19890018085.pdf)

An isolated apparatus must account for the compensating angular momentum. Add a concentric return rotor at radius \(2R\) with mass-current contrast \(-\Delta J_m/4\). The total angular-momentum contrast is then zero and the axial far-field term scales as \(z^{-5}\). The model retains 4.30% of the uncompensated axial precession at \(z=10R\). Independent numerical integration verifies the single-loop precession and the asymptotic cancellation. This rotor illustrates why treating the current as the complete source can misidentify what gravity could actually record.

## A matched readout test

Prepare opposite circulating-current branches at the symmetry point and verify their phase with an echo before powering the amplifier. Compare two otherwise matched interactions. One uses a magnetic pickup that records the current sign directly. The other coherently links that sign to a neutral displacement, holds it for a variable delay, and then reverses it before the same phase readout. Keep the pickup and delay controls in both runs. Calibrate standard dephasing and leakage associated with the displacement, and include a control that drives the same actuator on both branches. A scalar-density selection rule has a source contrast only during the branch-dependent displacement. A rule that selects the current sign while the density is still symmetric needs a different physical coupling. The existing flux-qubit experiment supplies the readout and timing scale. This matched displacement and reversal is a proposed test. [Magnetic latch dynamics](magnetic-latch-history.md) · [Testing a mass-dependent gravity record](gravity-record-erasure-test.md)

Run `python research/2026-12-outcome-selection/current_latch_gravity_check.py` with NumPy. It checks the block cancellation, 1,102 ordered density correlations and the loop precession calculation.
