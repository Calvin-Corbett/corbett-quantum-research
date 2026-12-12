# Can finite-energy gravitational waves imitate a first-outcome law for a finite experiment?

11 December 2026 · [Free-wave hold-time bound](gravity-wave-noise.md) · [Clock and protected-reference echo](gravitational-clock-echo.md) · [Numerical checker](finite-wave-collapse-mimic-check.py)

Free gravitational waves of finite energy cannot sustain a constant dephasing rate forever in the closed quadrupole setup. They can reproduce the complete response of a memoryless Born-weighted jump law on any prescribed finite time window. I give a stationary spectrum that does so with the minimum possible energy, and another with decaying time correlations and the same finite-window effect. The jump model has an actual first branch event by postulate. The free-wave model accumulates a random relative phase. Measurements confined to the system, its protected reference and controls within the white-noise window cannot distinguish the two in this model. An independent spectral constraint or an observation outside the window can distinguish them.

## 1. Compare two physical processes with the same noise scale

Use the [balanced quadrupole source](balanced-mass-noise.md) in weak flat-spacetime gravity. The difference of the two conserved source profiles, including supporting matter, gives a trace-free quadrupole $\Delta Q f(t)$ in a closed protocol. The matrix $\Delta Q$ has squared Frobenius norm $Q^2$. Take a test field of incoming transverse-traceless waves, independent of the preparation and ordinary detector operations. Work in the long-wavelength approximation for the active frequencies. In a local inertial frame the tidal tensor convention is $E_{ij}=\ddot h_{ij}/2$ and the coupling is $-Q_{ij}E_{ij}/2$. Up to a sign the branch phase on a hold from $s$ to $t$ is $A(t)-A(s)$, where

$$
A(t)=\frac{\Delta Q:\dot h(t)}{4\hbar} .
$$

For a general closed envelope it is $-\int A(t)f'(t)\,dt$. Treat $A$ as a mean-zero stationary Gaussian process. If $K(\tau)=\mathbb E[A(t+\tau)A(t)]$ and $v=K(0)$, a single hold has fringe contrast $e^{-\chi(t-s)}$ with $\chi(\tau)=v-K(\tau)$. This concerns the incoming classical wave contribution, or the excess fluctuations of phase-insensitive Gaussian occupations of free-field modes. A common vacuum and deterministic-phase calibration can be included separately. [Hu and Yu, quadrupole–tidal interaction](https://arxiv.org/pdf/1605.02193#page=2) · [Oniga and Wang, radiative coupling](https://arxiv.org/abs/1701.04122).

The comparison law takes the first physical outcome to occur at a Poisson time with scalar rate $\Gamma$, using jumps $\sqrt{\Gamma}P_\pm$ onto the two branches. It yields the first-event probability $1-e^{-\Gamma T}$ by time $T$, and first-label probabilities $(1-e^{-\Gamma T})|a_\pm|^2$ for initial amplitudes $a_\pm$. On uninterrupted holds the missing-event average multiplies the off-diagonal element by $e^{-\Gamma T}$. For arbitrary intervening operations the comparison is to the Markov version that continues to apply projector jumps, including if controls later recreate coherence. For a modulated scalar coupling $f$ use the rate $\Gamma f^2$ and the same basis as the phase coupling. The Poisson law supplies an actual first history and a channel for its mark only if the latter is added by the model. The random phase in the incoming-wave model produces no branch mark and has a realization independent of the input.

## 2. The least energy for exact finite-window imitation

Fix a maximum run length $D$ and target rate $\Gamma$. Choose a zero-mean Gaussian $A$ with variance $v=\Gamma D/2$ and covariance

$$
K(\tau)=v\sum_{n\ge1,\ n\text{ odd}}\frac{8}{\pi^2 n^2}\cos\!\left(\frac{n\pi\tau}{D}\right). \tag{1}
$$

All weights are nonnegative and sum to one, so this is a stationary process. The Fourier series is the periodic triangle $v(1-2|\tau|/D)$ on $|\tau|\le D$, continued with period $2D$. It is realized at a fixed location by distributing homogeneous free plane waves independently over directions and polarizations at the stated frequencies. Isotropy makes the same temporal covariance apply to all projections of the trace-free tensor, scaled by their squared norms. The spectrum of $\dot h$ has finite total weight, and the spectrum of $h$ also has finite weight because all the harmonics have positive frequency. The ideal high harmonics make pointwise tidal variance divergent, so the exact field is interpreted through finite control and readout smearings. The finite-band versions below are classical smooth waves with bounded variance for the tidal field itself.

For any times $s,t$ in one interval of length $D$ the increment has variance $2\Gamma|t-s|$. For disjoint subintervals inside the window the two increments have zero covariance, because taking differences of $K=v-\Gamma|\tau|$ on ordered endpoints cancels. Gaussianity makes the increments independent. Thus the phase increments have exactly the white-noise law restricted to the observation window. In particular for any real smooth $f$ supported in an interval of length $D$,

$$
\chi[f]=\frac12\int dt\,du\,f'(t)f'(u)K(t-u)
        =\Gamma\int f(t)^2dt . \tag{2}
$$

The second equality follows by integrating by parts on the triangle. It covers path swaps and echoes, including protocols that keep both outcomes and failures. On each interval between arbitrary system operations a Gaussian phase increment of variance $2\Gamma\,dt$ gives the same dephasing map as the unobserved projector-jump process. Independence gives the same sequential statistics for any finite sequence of system and reference operations in that window, even if settings depend on earlier system outcomes. Deterministic controls that change the coupling basis can be treated in the infinitesimal version with the same double-commutator generator and the corresponding time-dependent projectors. This equality excludes measurements of the waveform or the claimed jump record, information obtained before the observation window, and comparisons that include separate field degrees of freedom. It is an explicit radiative implementation of the usual ambiguity of open-system trajectories on a finite observation window. [Wiseman and Diósi, open-system trajectory ambiguity](https://arxiv.org/abs/quant-ph/0012016).

For isotropic radiation, the covariance tensor of $\dot h$ is proportional to the identity on the five-dimensional symmetric trace-free space. Thus $v=Q^2\mathbb E[\dot h:\dot h]/(80\hbar^2)$. The ordinary wave energy density in SI units is $u=c^2\mathbb E[\dot h:\dot h]/(32\pi G)$. Since every stationary process of this class obeys $|K(D)|\le v$, producing $\chi(D)=\Gamma D$ requires

$$
u\ge u_{\min}=\frac{5\hbar^2c^2}{4\pi G Q^2}\,\Gamma D . \tag{3}
$$

Equation (1) saturates the bound for the ideal point-quadrupole response through $K(D)=-v$. Equality requires $A(t+D)=-A(t)$ in mean square, so it also forces complete phase recurrence at $2D$. A Gaussian free-wave model with strictly decaying correlations cannot attain the minimum exactly. This sharp time-domain constraint differs from requiring an approximately white spectrum across every frequency in a chosen band. It follows from the measured hold endpoint alone. [LIGO technical note, free-wave energy density](https://dcc.ligo.org/public/0027/T060270/000/T060270-00.pdf#page=2).

## 3. Finite bandwidth and decaying time correlations

Keep the first $N$ odd harmonics of (1) with their original weights. The omitted weight is at most $2/(\pi^2 N)$, by comparison of the odd reciprocal-square tail with the midpoint integral of $1/(2x+1)^2$. A single-hold exponent differs from the exact one by at most $2\Gamma D/(\pi^2 N)$ uniformly over the window. For a shaped pulse the error is at most $v\,\operatorname{TV}(f)^2/(\pi^2N)$, where $\operatorname{TV}(f)=\int|f'|$. These bounds apply even at the sharp window endpoint. Broadening the spectral lines within compact intervals away from zero can further give a continuous spectrum. For example a uniform angular-frequency width $[-\delta,\delta]$ around each original line multiplies $K(\tau)$ by $\sin(\delta\tau)/(\delta\tau)$ and changes the normalized covariance by at most $(\delta D)^2/6$ within the window. A laboratory test must keep the retained frequencies within its quadrupole and response bandwidths.

An exact alternative that loses long-time correlations uses a two-sided Wiener process $W$ and its stationary increment $X(t)=\sqrt\Gamma[W(t)-W(t-D)]$. Put $A(t)=[X(t)-X(t-L)]/\sqrt2$ with $L=3D$. Then $K(\tau)=\Gamma[D-|\tau|]_+$ for $|\tau|\le D$ and it is zero for $|\tau|>L+D$. The full covariance is a triangle minus half of each copy shifted by $\pm L$, so its spectrum is nonnegative by construction. The filtering difference removes the zero-frequency strain problem: $A$ is the derivative of the stationary process $2^{-1/2}\int_{t-L}^t X(u)du$. This background uses twice the minimum energy, again gives (2) in the window, and eventually leaves $\chi$ at $\Gamma D$. This explicit model shows that finite-window agreement does not require a perfectly periodic cosmic source. Like the exact minimum-energy spectrum, its unlimited high frequencies are an idealization that should be compared with a finite-band approximation for a specific apparatus.

## 4. Independent energy and phase controls

For the earlier [balanced-module calculation](gravity-wave-noise.md), $Q^2=2.67\times10^{-46}\,\mathrm{kg^2\,m^4}$. Imitating $100\,\mathrm{s^{-1}}$ for just 10 ms requires at least $2.23\times10^4\,\mathrm{J/m^3}$ in incoming isotropic free waves. As a separate observational scale, the LVK analysis through April 2025 gives a 95% credible upper limit $\Omega_{\rm GW}\le2.8\times10^{-9}$ for its flat template and log-uniform prior. The 20–56.2 Hz interval supplies 99% of that search's sensitivity. Applying the flat-template amplitude across just that interval with an illustrative $H_0=67.4\,\mathrm{km\,s^{-1}Mpc^{-1}}$ gives $2.22\times10^{-18}\,\mathrm{J/m^3}$, or a single-hold exponent of at most $9.94\times10^{-23}$ from that component in the balanced example. This is a conditional scale comparison. The flat-template upper limit does not directly constrain a discrete comb or out-of-band power. [LVK O1–O4c1 stochastic search, Tables 3 and 4](https://arxiv.org/abs/2608.23477).

For a proposed collapse test, measure or bound the incoming strain spectrum over the frequencies to which the controlled quadrupole responds. Use (3) to exclude a free-wave history at the fitted rate and duration where independent energy bounds permit it. For an engineered comparison, inject calibrated phase increments with (1) or its filtered version, retain the protected reference, and extend the same scan beyond $D$. The ideal minimum-energy model has recovered fringe at $2D$. The mixing version saturates beyond $L+D$. An irreversible Poisson choice with no new coherence preparation would keep suppressing the protected-reference signal in both extensions. Ordinary nonradiative forces can also dephase the system and should be calibrated by a separate force or phase readout. A direct record of a claimed jump would be another way to break the equivalence. None of the wave-background measurements supplies an observed branch event.

Run `python finite-wave-collapse-mimic-check.py 2608.23477v1.pdf` with NumPy, SciPy and PyMuPDF. The checker verifies the multitime increment covariances, echo and shaped-pulse exponents, finite-band bounds and the two energy scales. It reads the LVK template input and frequency interval from the linked paper.
