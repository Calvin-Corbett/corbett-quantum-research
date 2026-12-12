# Can a flash follow an accelerating quantum mass and still choose an exact result?

11 December 2026 · [Moving-source obstruction](flash-gravity-transport.md) · [Independent checker](operator-transport-flash-check.py)

There is a linear way to let a proposed collapse flash follow motion without first assigning the mass a classical velocity. Use the quantum momentum operator to transport each past position estimate to the flash time. Free motion then reduces exactly to the current position. In a harmonic trap the transported estimates become different position–momentum quadratures. If a flash reports only position after averaging over a continuous range of ages, no finite record can distinguish two input histories with certainty. This holds even with a compact spatial kernel. The same flash can still carry partial evidence about momentum when two packets cross at the same position.

## 1. A mass-preserving instrument with a clock and no chosen trajectory

Let $X,P$ be the canonical position and momentum of a mass $m$, and $U(t,t-s)$ the specified coherent propagator through a delay $s$ ending at $t$. In terminal coordinates use the observable

$$
Q_s(t)=U(t,t-s)(X+sP/m)U(t,t-s)^\dagger . \tag{1}
$$

This is the ballistic extrapolation of the earlier phase-space observable expressed on the present Hilbert space. The external control and its Hamiltonian specify the propagator. The construction does not condition it on an unobserved classical path or a pure-state expectation. Under a Galilean coordinate boost the earlier position shifts by $-v(t-s)$ and the momentum by $-mv$, so the extrapolated position shifts by $-vt$. With the external controls transformed along with the coordinate frame, a spatial mark constructed from $x-Q_s(t)$ transforms at the flash time. For $H=P^2/(2m)$, free propagation gives $Q_s=X$ for every $s$. Under a uniform prescribed acceleration $b$, it gives $Q_s=X-bs^2/2$.

Take a bounded continuous spatial kernel $g\ge0$ of unit integral, with $g$ positive on some interval. Let $f$ be a probability density over nonnegative ages. Put $A_{s,x}=\sqrt{m\,g(x-Q_s)}$. The following terminal instrument draws $s$ from $f$ at each mark time and implements the location measurement with operator $A_{s,x}$, conditioned on that age. Its infinitesimal Kraus density is $\sqrt{\kappa\,dt\,f(s)}A_{s,x}$. Its total effect is $\kappa m\,dt\,I$, since $\int A_{s,x}^2dx=mI$ by the spectral theorem. Thus one can use an independent Poisson clock of rate $\kappa m$, transport the system unitarily between marks and normalize the conditional state at each mark. If the age is undelivered, integrate over $s$ at fixed $x$. The position effect density, before multiplying by $\kappa\,dt$, is

$$
E_x=\int f(s) A_{s,x}^2 ds . \tag{2}
$$

All probabilities are affine in the input state. A location-dependent gravitational feedback unitary appended after each mark preserves the rates. The sum of the instantaneous expected flash-source masses then equals $m$, and for free motion the mean source is the current smeared position density. This is a nonrelativistic terminal instrument with an explicit stochastic event premise. It does not construct the same apparatus as a set of position-fixed auxiliary qubits interacting throughout the preceding interval. [Piccione, finite-duration coupling at collapse points](https://arxiv.org/html/2607.08955v1).

If amplitudes at different ages are instead summed coherently as $L_x=\int f(s)A_{s,x}ds$, a different total effect results. For arbitrary noncommuting ages,

$$
mI-\int L_x^\dagger L_x dx=
\int dx\int f(s)(A_{s,x}-L_x)^\dagger(A_{s,x}-L_x)ds\succeq0 .
$$

The identity follows by expanding the square. One can assign the missing positive effect to an event without a location to restore the total event rate. Doing so does not restore the mean source from the located events. The two constructions differ in the physical treatment of the memory age. In the free case all ages give the same operator and the defect vanishes.

## 2. What a harmonic trap does to exact choice

For $H=P^2/(2m)+m\omega^2X^2/2$, write $u=\omega s$. Direct symplectic evolution in (1) gives

$$
Q_s=A(u)X+B(u)\frac P{m\omega},\quad
A(u)=\cos u+u\sin u,\quad B(u)=u\cos u-\sin u.
$$

In fact $A+iB=(1+iu)e^{-iu}$, so the quadrature has scale $R(u)=\sqrt{1+u^2}$ and rotation $\theta(u)=\arctan u-u$. The rotation varies strictly over any positive-age interval. Its sign and magnitude are fixed by the trap dynamics.

Suppose $f$ is positive almost everywhere on some open interval of ages. Then every location effect $E_x$ in (2) has zero kernel on the full harmonic-oscillator Hilbert space. To prove this, suppose $\langle\psi,E_x\psi\rangle=0$. The age integrand is nonnegative, so almost every age in that interval has zero quadrature weight wherever $g(x-Q_s)>0$. Choose a sufficiently small age interval so the rescaled open spatial windows share a smaller nonempty interval $I$. Since $Q_s/R(u)$ is position rotated by harmonic evolution, the position projection $P_I e^{-iH\theta(u)/(\hbar\omega)}\psi$ vanishes there. Its continuity in $u$ extends the statement to an open interval of rotation angles. With $H$ bounded below, any matrix element tested by a vector supported in $I$ extends analytically to the lower half time plane and continuously to the boundary. Vanishing on an open real interval gives vanishing at every real time by reflection and uniqueness. Fourier analysis over a complete oscillator period now gives $P_I$ applied to each occupied oscillator eigenfunction times its coefficient. Each Hermite eigenfunction is nonzero on any open interval, so all the coefficients vanish. This is the application of the energy-positivity argument that matters here. [Hegerfeldt, analytic continuation for positive-energy dynamics](https://arxiv.org/abs/quant-ph/9806036).

For the coherent-age mark, a vector in the kernel of $L_x$ similarly gives zero expectation of the positive age average, so the same argument applies. For a finite sequence of location-only marks, every mark has positive density on every nonzero prior quantum state. After conditioning and further unitary motion both initial calibration alternatives retain nonzero likelihood. With the scalar Poisson clock every bounded time interval has finitely many events. The two histories therefore cannot be perfectly distinguished in a finite run by that record alone. This is a statement about the allowed input histories and the reported positions. It is compatible with accumulating nearly certain evidence. The free case with compact smearing and genuinely disjoint supported inputs can instead have exact location reports. The free or zero-memory limit consequently changes the zero-error question even if practical error probabilities vary continuously.

Keeping the sampled age available would give a different record. A single known quadrature can have dark regions for states supported outside the spatial window in that basis. The proof above requires that the receiver average over a continuous range of unknown ages at a reported position. It does not say that a noncommuting control can never produce an exact detector result by other physical means.

## 3. A quantitative prediction at a packet crossing

Prepare two equal-prior calibration packets in the harmonic ground-state width, displaced so that at the observation time their position centers coincide at zero and their momenta are opposite. Let $d$ be either packet's maximum center excursion from zero and $\sigma_0=\sqrt{\hbar/(2m\omega)}$ its position RMS width. In a trapped-ion cat these can be calibrated by the internal spin label. Under the position-only variant of (2) with Gaussian spatial smearing of RMS $r$, the location of one mark at age $s$ has mean $\pm d B(u)$ and variance $r^2+\sigma_0^2(1+u^2)$. For a uniform age distribution on $[0,\tau]$ with $\omega\tau\le\pi$, $B(u)$ has the same sign throughout the memory window. Thus the sign of the recorded position is the best equal-prior discriminator even if the age is hidden, and its classification bias is

$$
t(\tau)=\frac1\tau\int_0^\tau
 \operatorname{erf}\!\left[\frac{d|B(\omega s)|}{\sqrt{2[r^2+\sigma_0^2(1+\omega^2s^2)]}}\right]ds.
$$

The optimum correct fraction conditional on a mark is $(1+t)/2$. The pure position flash at zero memory gives exactly 50% at the crossing. At short memory the bias initially grows as $\sqrt{2/\pi}\,d(\omega\tau)^3/[12\sqrt{r^2+\sigma_0^2}]$. The predicted cubic term comes from the past acceleration of the two packets and vanishes for inertial motion under (1).

Johnson et al. demonstrated trapped ytterbium motion with a nominal axial frequency of 1 MHz and a maximum packet separation of 209 nm, observing a contrast of $0.19(2)$ at that separation. Using those published parameters for independent Gaussian calibration packets and an illustrative 100 nm spatial smearing gives the following model predictions. The memory time and flash smearing are analysis choices. The experiment used optical control and did not record these proposed collapse events. [Johnson et al., Fig. 3 and Methods](https://doi.org/10.1038/s41467-017-00682-6) · [PDF used for the parameter readback](https://arxiv.org/pdf/1612.05854).

| Assumed memory | Best one-mark correct fraction at the crossing |
|---:|---:|
| 0.05 µs | 50.107% |
| 0.10 µs | 50.837% |
| 0.25 µs | 60.569% |
| 0.50 µs | 78.887% |

The physical comparison is between a marker at a crossing with reversed momenta and one whose outcome depends only on the coincident position profile. The readout must be coupled and calibrated identically under the two velocity preparations and must keep missed marks in the trial counts. The table concerns predictions conditional on a mark and supplies no observed mark rate. A physical law would still need to identify the carrier of the age, explain why one history is realized and account for the interaction or force that makes it measurable.

Run `python operator-transport-flash-check.py 1612.05854.pdf` with the linked PDF and NumPy, SciPy and PyMuPDF. The script compares the harmonic and free formulas to matrix exponentials, checks the positive mass defect in a truncated oscillator, reads the published trap parameters, verifies the short-time coefficient, and checks the one-mark bias against independently integrated Gaussian mixtures.
