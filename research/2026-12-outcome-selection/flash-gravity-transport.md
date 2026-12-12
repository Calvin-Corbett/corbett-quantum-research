# Can a gravity flash keep track of moving mass?

11 December 2026 · [Finite-memory flash timing](flash-memory-first-outcome.md) · [Independent calculation](flash-gravity-transport-check.py)

The previous calculation gave the first-outcome law of a finite-memory flash model for prescribed detector histories. This note asks whether those same flashes can source ordinary gravity. If each flash sends the same Newtonian impulse as in the existing instantaneous model, and remembers matter at a fixed spatial coordinate, a uniformly moving body loses effective gravitational mass and leaves a wake. Both effects are present even when the body has a single definite trajectory. I worked out the signal for a published moving-gold-source experiment and tested a candidate repair that follows the body's motion.

## 1. A moving source loses mass in the direct feedback extension

For one prescribed history $\mu(x,t)$, the finite-memory model has terminal flash intensity $\kappa q(x,t)^2$, where

$$
q(x,t)=\int_0^\infty f(s)\sqrt{\mu(x,t-s)}\,ds,\qquad \int_0^\infty f(s)ds=1,\quad f\ge0.
$$

In the instantaneous gravitational variant a flash with intensity $\kappa\mu(x,t)$ sources an impulse of mass-time $1/\kappa$, reproducing a mean Newtonian field sourced by $\mu$. Apply the same feedback rule to the finite-memory flashes. Its mean source is $\mu_{\mathrm{eff}}=q^2$. The time-memory paper describes a localization model and motivates a gravitational extension. This calculation tests the direct fixed-impulse extension, rather than attributing a completed gravitational theory to that paper. [Piccione, Eq. 33](https://arxiv.org/html/2607.08955v1) · [Piccione and Bassi, mean gravity and single-flash feedback](https://arxiv.org/html/2502.04996v3#S2.SS2).

Jensen's inequality gives $q(x,t)^2\le\int f(s)\mu(x,t-s)ds$. For constant mass $M$, integrating over $x$ gives $M_{\rm eff}\le M$, with equality only if the sampled root-density profiles agree almost everywhere. For a rigid body moving with constant velocity $v$, the exact fraction is

$$
\frac{M_{\mathrm{eff}}}{M}=\int_0^\infty\!ds\int_0^\infty\!ds'\;f(s)f(s')
\,c(v(s-s')),
\quad c(d)=\frac{\langle\sqrt{\mu_0},\sqrt{\mu_0}(\cdot-d)\rangle}{M} . \tag{1}
$$

For a nonzero integrable density, a finite translation by $d\ne0$ cannot leave it equal to itself almost everywhere. Its square-root overlap is therefore strictly below one for such a displacement. A nontrivial time kernel gives a strictly reduced mass for $v\ne0$. For a Gaussian source of width $r$, $c(d)=\exp(-|d|^2/8r^2)$. The fractional loss is $v^2\operatorname{Var}_f(s)/(4r^2)$ at leading order where the memory displacement is small compared with $r$. For a uniform time kernel of duration $\tau$, writing $u=|v|\tau/(\sqrt8 r)$ gives

$$
\frac{M_{\rm eff}}{M}=\frac{\sqrt\pi\,\operatorname{erf}(u)}u-\frac{1-e^{-u^2}}{u^2}.
$$

For a uniform sphere of radius $R$ with spatial smearing negligible at the surface, the overlap equals the relative volume of intersection of two balls. It is $1-3z/4+z^3/16$ at $z=|d|/R\le2$ and zero beyond. If $L=|v|\tau/R$, Eq. (1) with a uniform time kernel gives $1-L/4+L^3/160$ for $L\le2$, and $3/(2L)-4/(5L^2)$ for $L\ge2$. These expressions describe the far-field monopole. The near field can also depend on the position and shape of the wake.

The high-speed example is particularly restrictive. During the memory window a spatial point stays inside a sphere for at most $2R/|v|$, so the effective density is at most $\rho[2R/(|v|\tau)]^2$ when $|v|\tau>2R$. Its support lies in a cylinder of radius $R$. The magnitude of the acceleration at any receiver is bounded by integrating the absolute inverse-square kernel over the full infinite cylinder at that maximum density. The axial integral is $\pi/b$ at transverse offset $b$ and the translated disk integral of $1/b$ is maximal on the cylinder axis, with value $2\pi R$. Thus the acceleration bound relative to the ordinary surface gravity of the sphere is $(3\pi/2)[2R/(|v|\tau)]^2$. With $R=1$ mm, $\tau=684$ µs and an illustrative frame speed of 369.82 km/s, the fraction of effective mass is about $5.93\times10^{-6}$ and the all-position acceleration bound is $2.95\times10^{-10}$ of ordinary surface gravity. The velocity comes from the CMB dipole scale. This tests the choice of that frame for this specific feedback model, and does not assume the CMB frame has such a role in nature. [Planck 2018, solar dipole and barycentric velocity](https://www.aanda.org/articles/aa/pdf/2020/09/aa33880-18.pdf).

## 2. What the laboratory torsion balance would see

Westphal et al. modulated the separation between two approximately 1 mm gold spheres. For the run shown in Fig. 2, the motion was about 1.6 mm in amplitude around a mean separation of 4.2 mm, at 12.7 mHz. They measured the drive-to-position lag separately at $509\pm3$ ms and compare the deconvolved force against the source position. The figure's force residual was formed before the spectral power calculation, so an unaccounted force lag contributes to it. I extracted the embedded plot, calibrated its logarithmic force axis from its right-hand ticks and read a raster residual-to-signal height ratio of about 0.20 at the fundamental and 0.63 at the second harmonic. Those heights are a literature benchmark. The synchronized force and position traces are needed for a fitted constraint. [Westphal et al., experiment and Methods](https://doi.org/10.1038/s41586-021-03250-7) · [Preprint PDF with figure](https://arxiv.org/pdf/2009.09546).

I numerically averaged the exact axial Newtonian field of the intersection of source spheres at two past positions using the normalized uniform time kernel. For sharp uniform density the square root of the profile is proportional to its indicator function. Its squared time average is therefore a weighted sum of constant-density lenses. The contribution from each lens can be calculated by integrating coaxial disks. The field averaged over the receiving sphere equals the field at its center as long as the source material stays outside that sphere. This is an isolated radial, uniform-sphere approximation to one run and does not model the counterweight, rod motion or instrument calibration errors.

For a box of duration $\tau$ and sinusoidal drive at angular frequency $\omega$, the mean-force waveform is even around a time shift of $\tau/2$. The map $t\mapsto\tau-t$, $s\mapsto\tau-s$, $s'\mapsto\tau-s'$ leaves every lens invariant up to integration variables. Each harmonic thus has phase shift $-n\omega\tau/2$ up to the sign of its real centered coefficient. This timing prediction does not require linearizing the gravitational force in the drive amplitude. The amplitude changes separately because the lens shrinks and samples a range of distances.

| Box memory | Fundamental amplitude / Newtonian | Fundamental phase lag | Fundamental complex residual / Newtonian |
|---:|---:|---:|---:|
| 684 µs | 0.999990 | 0.00156° | 0.000029 |
| 0.5 s | 0.992773 | 1.143° | 0.02115 |
| 1 s | 0.985420 | 2.286° | 0.04220 |
| 5 s | 0.922741 | 11.430° | 0.20632 |

In the lab-relative frame, a memory of 684 µs would be far below the published sensitivity on this estimate. Around 4.9 s the projected fundamental residual reaches the plotted residual scale. This is a figure comparison, without a confidence interval or a subtraction of systematic effects that could contribute to the same complex signal. A timing test would keep the source's actual position and the force readout on a shared clock and change the drive frequency. If the memory instead acts at fixed positions in the CMB frame, the same 684 µs example produces far too little acceleration from the gold source at any orientation to account for the reported modulation. This latter conclusion assumes the source's bulk displacement is approximately uniform over the memory interval and the lab drive displacement within that interval is negligible relative to the radius. [Measured gravity signal](https://doi.org/10.1038/s41586-021-03250-7).

## 3. What a viable transport rule has to supply

A translation-invariant convolution of the root density with a nonnegative normalizable space-time kernel cannot be Galilean covariant with memory. Under a boost of velocity $w$, a lag $s$ shifts the spatial argument by $ws$. Covariance for every input density profile would require each spatial lag slice to be invariant under translations by $ws$ for every $w$. For $s>0$ that means a spatially constant kernel, which cannot be normalized over space. A finite-memory law therefore needs a transformed velocity or material reference, a different dynamical field, or an explicitly preferred frame and its associated tests.

For a prescribed trajectory $X(t)$, evaluate the past profile at $x-X(t)+X(t-s)$. This transports each remembered density to the present position before applying the memory average. A rigid source then gives $q(x,t)=\sqrt{\mu_0(x-X(t))}$ and keeps its Newtonian mass. The construction uses the entire trajectory, so for a quantum superposition a law must specify what is transported when the alternatives move differently.

A tempting repair is to use the mean velocity of each pure input state. It is not affine in the density operator. Consider two orthogonal, prescribed rigid alternatives with velocities $+v$ and $-v$, and compare the equal mixture of these alternatives with the equal mixture of their two opposite-phase superpositions. These are the same density operator. In the first ensemble the mean velocity follows each component and restores its full integrated intensity. In the second ensemble the mean velocity is zero for each pure state, so the two motion components retain the mass deficit in Eq. (1). In the commuting two-branch calculation the integrated probabilities thus differ even though the density operators match. A gravity or collapse prescription with this effect would have to account for ensemble preparation and no-signalling. A common classical trajectory specified independently of the quantum input does not have this problem, and a diagonal branch-controlled transport operator is linear on a fixed commuting menu. A general operator transport law through interacting, changing alternatives still has to be supplied.

Another possible change is to average $\mu$ over time before taking its square root. That preserves the integrated mass but still gives a wake and depends on the coordinates in which the average is taken. It also describes a different flash measurement instrument. For this reason, matching the stationary Newtonian force alone does not select a microscopic law for first detector outcomes.

Run `python flash-gravity-transport-check.py 2009.09546.pdf` using the linked preprint, NumPy, SciPy, Pillow and PyMuPDF. It compares the analytic overlaps with independent quadrature, reads the figure residuals, recovers the Newtonian limit, and checks the axial force integral and both phase lags at independent integration orders.
