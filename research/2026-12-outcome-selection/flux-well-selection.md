# Would noise that chooses a flux qubit's current heat it?

A fluxmon can carry two opposing persistent currents. A proposed noise process that sharply chooses one of those currents must also excite the circuit at zero tilt, because each current state is an equal superposition of the two energy levels there. From published zero-tilt data at 5 GHz, the total uphill rate bounds an independent Poisson process of exact well choices to about $2.49\times10^4\,\mathrm{s}^{-1}$ at that setting. The same study's high-barrier tunneling data give a separate and much weaker bound at a different operating point. The estimates refer to a hypothesized jump selecting the flux wells of this circuit. [Quintana et al., Figs. 1, 2 and 4](https://doi.org/10.1103/PhysRevLett.118.057702)

## An uphill transition is an independent consequence

Use the localized well basis with $Z=|L\rangle\langle L|-|R\rangle\langle R|$ and Hamiltonian $H=-(\Delta X+\epsilon Z)/2$. At rate $\lambda$ suppose a well is selected with the Born probabilities and a system found in one well retains that state immediately after selection. Averaging the two outcomes gives the additional generator

$$
\mathcal L_{\rm select}(\rho)
=\frac{\lambda}{2}(Z\rho Z-\rho).
$$

It removes well coherence at rate $\lambda$. In the energy basis the squared off-diagonal element of $Z$ is $\Delta^2/(\Delta^2+\epsilon^2)$. The term therefore adds the same initial population transition rate in each direction,

$$
\Gamma_{\uparrow}^{\rm select}=\Gamma_{\downarrow}^{\rm select}
=\frac{\lambda}{2}\frac{\Delta^2}{\Delta^2+\epsilon^2}.
$$

At zero tilt this population equation is closed under the selection term. The energy transferred per unit time from this term when starting in the ground state is $(\lambda/2)\Delta$. The fluxmon experiment fits an exponential with relaxation time $T_1$ and late excited population $p_\infty$. For the two-rate population equation, $\Gamma_\uparrow=p_\infty/T_1$. If the candidate term is added to independent nonnegative background rates, this implies $\lambda\le2p_\infty/T_1$ at zero tilt, even if the background is out of equilibrium. Asymmetry measured by a quantum noise spectrometer already distinguishes uphill and downhill rates. The use here is to bound a specific sharp well-selection jump. [Fluxmon rates and pulse calibration](https://doi.org/10.1103/PhysRevLett.118.057702) · [Quantum noise spectroscopy](https://doi.org/10.1103/RevModPhys.82.1155)

The published PDF yields 287 lifetime markers and 287 late-population markers. The table pairs selected markers at the same gap frequency.

| Gap frequency | Lifetime in µs | Late excited population | Upper rate in s⁻¹ |
|:---|---:|---:|---:|
| 2 GHz | 0.58249 | 0.062391 | 214,221 |
| 4 GHz | 1.16468 | 0.033314 | 57,206 |
| 5 GHz | 1.38703 | 0.017267 | 24,897 |
| 6 GHz | 1.34683 | 0.009246 | 13,729 |

At the 5-GHz point a Poisson selector operating continuously at the same rate could select within 1 µs in at most 2.46% of runs. Reaching a 95% chance would take at least 120 µs. Shifting the 5-GHz population up by 0.01 and the lifetime down by 0.10 µs raises the upper rate to $4.24\times10^4\,\mathrm{s}^{-1}$. The shifts are a sensitivity check. The plot does not supply per-point uncertainty or a confidence interval for the transition rate. Changing the tunnel barrier changes the circuit states. The rates at 5 or 6 GHz only transfer to the latched configuration if the microscopic law predicts the same effective projection operator and strength under that change. [Fig. 2a,b and the swap protocol](https://doi.org/10.1103/PhysRevLett.118.057702)

## Bound the same process at the high barrier

During weak incoherent tunneling, to leading order in the tunnel matrix element, the transfer rate as a function of tilt is the Fourier transform of a two-time well-coherence kernel. A Poisson selection at constant rate $\lambda$ kills a well off-diagonal whenever it occurs, so it multiplies that kernel by $e^{-\lambda|t|}$ if the selection is independent of the ordinary bath. This assumes stationary longitudinal bath dynamics during the hold, and the same tunnel matrix element across the tested tilt interval. In the flux tilt variable $x=\epsilon/(2I_p)$ the rate profile becomes $R=L_g*R_0$, where $L_g(y)=g/[\pi(y^2+g^2)]$, $g=\hbar\lambda/(2I_p)$ and $R_0$ is a nonnegative ordinary tunneling line. This applies to general asymmetric $R_0$. [Quintana et al., Eq. 3 and Fig. 4](https://doi.org/10.1103/PhysRevLett.118.057702)

At the center $x$ and two symmetric wing points spaced by $d$, every Lorentzian contribution obeys

$$
\frac{L_g(y-d)+L_g(y+d)}{2}\ge
\frac{g^2}{g^2+d^2}L_g(y).
$$

Putting $a=y^2$, $b=g^2$ and $c=d^2$ and clearing positive denominators gives $ac(a+c+5b)\ge0$. Integrating over $R_0$ and setting $r=[R(x-d)+R(x+d)]/[2R(x)]<1$ gives the sharp three-point bound

$$
g\le d\sqrt{\frac{r}{1-r}}.
$$

A single undisturbed line at $x$ saturates the bound. A nonnegative constant background obeys the same inequality. For a small midpoint mismatch $\delta$ in the digitized points, use the lower bound $r\ge e^{-\delta/g}g^2/(g^2+d^2)$, from $|\partial_x\log R|\le1/g$. This avoids interpolation.

The checker reads 71 vector markers for each tunneling direction. It uses centers above 80% of each sampled peak and wing distances at least $100\,\mu\Phi_0$. The tightest bounds over those triples are $70.84\,\mu\Phi_0$ and $65.09\,\mu\Phi_0$. Moving every chosen center rate down and each wing rate up by $0.05\,\mathrm{ms}^{-1}$ gives $84.16\,\mu\Phi_0$ and $77.37\,\mu\Phi_0$. These are bounds on the displayed profiles with an illustrative error allowance. At $I_p=0.5\,\mu\mathrm A$ the central values correspond to $\lambda\lesssim1.4\times10^9\,\mathrm{s}^{-1}$ and $1.3\times10^9\,\mathrm{s}^{-1}$. The conversion scales with the independently calibrated $I_p$ at the tunneling hold. These high-barrier data leave room for microsecond selection. They show why a bound taken with the barrier lowered cannot settle a mechanism that increases strongly as the latch forms. [Fluxmon current scale and high-barrier spectrum](https://doi.org/10.1103/PhysRevLett.118.057702)

## Separate forcing, noise and an irreversible choice

The population constraint can be repeated at a fixed gap energy while sweeping $\Delta/\sqrt{\Delta^2+\epsilon^2}$. A well-selection term adds symmetric rates with the squared transverse matrix element. An equilibrium bath at an independently calibrated temperature has $\Gamma_\uparrow/\Gamma_\downarrow=e^{-E/(k_BT)}$ at gap energy $E$. When that bath and the hypothesized symmetric process are the two components, the difference $\Gamma_\uparrow-e^{-E/(k_BT)}\Gamma_\downarrow$ isolates the symmetric contribution multiplied by $1-e^{-E/(k_BT)}$. A finite-band colored noise source can evade a bound away from its active frequencies. An additional near-latch check of the well line or direct Ramsey decay is needed in that case.

Random $Z$ phase flips at rate $\lambda/2$ reproduce the entire averaged generator, including the same uphill data and linewidth. Each such flip is reversible and leaves the well probabilities fixed. To probe actual selection, hold the well labels correlated with an isolated reference and recover phase against a calibrated noise record or an erasure of the coupled output. An exact selection destroys that reference coherence even on runs where the applied phase is reconstructed. The population and tunneling calculations give independent requirements on a proposed well selector's strength near the latch. The reference experiment addresses whether the noise made a decision. [Earlier bound on gravity-related sharp clicks](gravity-noise-and-one-outcome.md) · [Reference recovery after a loss flag](recorded-loss-coherence.md)

Run `python flux_well_selection_check.py Quintana2016.pdf` with NumPy, SciPy and PyMuPDF. It checks the PDF digest, extracts the vector markers, checks 82 exact projection rates and verifies the three-point inequality on 256 positive mixtures. [Author-hosted published PDF](https://web.physics.ucsb.edu/~martinisgroup/papers/Quintana2016.pdf)
