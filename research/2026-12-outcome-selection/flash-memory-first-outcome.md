# Can a gravity-triggered choice remember what occupied the detector before the split?

11 December 2026 · [Independent calculation](flash-memory-clock-check.py) · [Prior mass-summed flash calculation](flash-background-choice.md)

In a published finite-memory collapse model, a proposed flash interacts with matter before its recorded time. The first exact detector result can depend on matter that was present before the detector branches formed. I calculated two preparations with identical interference after the split but different first-exact-result distributions. A path exchange gives a second comparison. It can suppress the branch information in the flash record while flashes continue. These are predictions of a model that postulates the flashes.

## 1. An exact short-time calculation with a prepared history

Piccione's model assigns a qubit to each Poisson-distributed candidate location $(x,c)$ in space and time. The qubit couples to the square root of the local smeared mass density over a time before its terminal measurement at $c$. A candidate measured in its excited state is a flash. Take a causal nonnegative memory kernel $f(s)$ with unit integral, and prescribed matter alternatives $j$ transported by coherent controls without mixing in the fixed logical-label frame. Let $\mu_j(x,t)$ be their nonnegative smeared mass densities. Prepare the auxiliary qubits in their ground state before interacting with the specified matter history. During any common preparation that precedes the split their rotations are branch-independent. This implements a definite class of short-time initial conditions, where matter state alone generally cannot determine the initial auxiliary state. [Piccione, Secs. II, IV.2 and VI](https://arxiv.org/html/2607.08955v1).

For a calibrated branch, the qubit at $(x,c)$ rotates about X through amplitude $\sqrt{\Upsilon}\,q_j(x,c)$, with

$$
q_j(x,c)=\int_{-\infty}^{c} f(c-u)\sqrt{\mu_j(x,u)}\,du .
$$

Conditional on the branch, different qubits are independently measured. The candidate Poisson process thinned by probability $\sin^2(\sqrt{\Upsilon}\,q_j)$ is exactly a Poisson flash process at finite candidate density. In the weak-coupling, large-density limit with product $\kappa$ fixed, its intensity is $\kappa q_j^2$. Superposition gives a Born-weighted mixture of these calibrated histories, by orthogonality of the tracked labels. This statistical form does not assign an initial actual label. The time support of $f$, the nonnegativity of the coupling and the prescribed branch histories are essential to the zero-intensity statements below.

A flash can make the other branch exactly impossible only where its full memory amplitude $q_{1-j}$ vanishes. In the static spatial model that tested the competing density at one time. Here it tests whether there was density at that location **throughout the relevant past window**. On bounded windows of finite integrated rate, shared positive intensities and the strictly positive no-flash likelihood leave both branch weights nonzero. Thus a true-branch first exact report has survival determined by integrating the intensity restricted to the other branch's zero set.

## 2. Same matter interference and different outcome clocks

For clarity consider two separated cells and suppress position within each cell by using matched fixed profiles of unit integral. Let the separated target of mass $m$ occupy the cell associated with its logical branch after time zero. Put $a=\kappa m$ and $F(t)=\int_0^t f(s)ds$. Compare two preparations, with all matter outside these cells kept branch-independent.

- **Empty before the split.** There was no earlier mass in either cell within the memory window. For each branch its occupied-cell flash rate builds as $aF(t)^2$. The other cell has zero intensity, so the first accepted flash from these cells gives its exact label. The survival is $\exp[-a\int_0^T F(t)^2dt]$.
- **Both cells occupied before the split.** Put a common mass $b>0$ in each cell in the past and remove it before the same split. The two rate amplitudes for the $+$ branch, in units of $\sqrt\kappa$, are $\sqrt b[1-F(t)]+\sqrt m F(t)$ and $\sqrt b[1-F(t)]$. Exchange them for branch $-$. For as long as $F(t)<1$, neither location can give an exact assignment, however many flashes are emitted. This assumes the prior occupancy extended over the chosen memory window. For a kernel with a positive tail and prior occupancy over any interval directly before zero, the second amplitude is positive at every finite time.

For a uniform memory kernel over $[0,\tau]$, the clean preparation gives cumulative exact hazard

$$
H(T)=
\begin{cases}
a T^3/(3\tau^2),&T\le\tau,\\
a(T-2\tau/3),&T\ge\tau.
\end{cases}
$$

The previously occupied preparation gives $H(T)=a(T-\tau)_+$. More generally a clean onset with finite positive $f(0^+)$ starts at cubic order, with leading hazard $af(0^+)^2 T^3/3$. The contrast between the two preparations persists even if a clean and a previously occupied run apply exactly the same operations to the target after time zero.

The matter-only comparison is exact in this model. For a candidate still coupled at observation time $T$, define its accumulated relative coupling

$$
\Delta q_T(x,c)=\int_{-\infty}^{\min(T,c)} f(c-u)
[\sqrt{\mu_+(x,u)}-\sqrt{\mu_-(x,u)}],du .
$$

At finite candidate density the overlap of the two pointer states at each candidate is $\cos(\sqrt\Upsilon\,\Delta q_T)$. Its Poisson average tends to the visibility multiplier

$$
V(T)=\exp\left[-\frac{\kappa}{2}\int d^3x\,dc\,(\Delta q_T(x,c))^2\right]. \tag{1}
$$

This includes qubits terminating after $T$ that have already interacted. In both preparations the pre-split histories have zero branch difference and their post-split differences are the same. Equation (1) therefore gives identical interference at every time, including the first memory window with different exact-label rates. A path-independent rotation of any future candidate also preserves its X probabilities, and subsequent Hamiltonians acting through that same X leave those probabilities conserved. The common earlier rotations can change the future flash statistics without changing the unread matter dynamics. This does not replace the model's general unknown correlations with a universal resetting rule.

## 3. Physical path exchange can preserve flashes and erase their label information

Let the two logical alternatives swap which of the separated cells each occupies, with sign schedule $s(t)=\pm1$. Ignore the ramps for this two-cell calculation. In the steady part of the control, define $r(c)=\int_0^\infty f(v)s(c-v)dv$. The flash rates for branch $+$ in the two cells are

$$
a[(1+r)/2]^2,\qquad a[(1-r)/2]^2 .
$$

They exchange under branch $-$. The total rate is $a(1+r^2)/2$, independent of the branch. The two conditional flash records have root likelihood overlap with logarithmic decay rate $ar^2$, obtained from half the squared difference of their rate square roots. If $|r|<1$ every flash is compatible with both labels. For uniform memory and a periodic exchange with period exactly $\tau$, $r=0$ after the first period. In that part of the experiment flashes still occur at rate $a/2$, but their entire location record there has zero predictive information about the alternative. For exponential memory of time constant $\tau$ and equal dwell $h$, the period average of $r^2$ is

$$
\overline{r^2}=1-\frac{2\tau}{h}\tanh\left(\frac{h}{2\tau}\right).
$$

This follows by evolving $\tau\dot r=s-r$ between swaps, where the magnitude at a switch is $\tanh(h/(2\tau))$. At $h=\tau/4$, the average flash rate is about 0.50259 of the stationary rate, and the average rate of loss of root overlap is about 0.00518 of the stationary value. A location flash is therefore a candidate physical event even when it gives very little evidence about the outcome.

For a finite rectangular-kernel experiment with no branch contrast outside $N$ complete exchange periods, the squared response integral is $\tau/12$ in the startup and $\tau/12$ in the final boundary term, independent of $N$. At the end of the last period half of the coherence exponent comes from qubits whose terminal times are still in the future. They cannot have produced a completed report yet. For a stationary hold of the same duration, the corresponding integral is $N\tau-\tau/3$. The Markovian law sees the same instantaneous contrast for the two schedules, and gives linear growth with duration in both. In this finite-memory model, matter-only interference still cannot identify individual flashes without an additional physical readout of the marks.

## 4. Comparison with a measured spatial exchange sequence

Steffen et al. used coherent spin-dependent transport of cesium in a lattice with 433 nm spacing, using 18 µs shifts and 12 µs reversal pulses. Their double-diamond sequence crosses the arms and refocuses a static, spin-independent force. I read the Fig. 2C markers from the vector PDF. At 24 shifts the plotted contrasts are about 0.3882 for a single diamond and 0.4736 for a double diamond. At equal maximum arm separation the corresponding comparison is a single diamond with 12 shifts, about 0.6741, and the double diamond with 24. These are two different comparisons. The published data contain imperfect transport and refocusing of ordinary noise, and the phase and contrast fits are not tests of the flash model. [Steffen et al., Fig. 2 and Methods](https://doi.org/10.1073/pnas.1204285109) · [Published PDF](https://quantum-technologies.iap.uni-bonn.de/assets/pdf/SDT/sai-2012.pdf).

An illustrative calculation uses two 12-shift lobes with the published pulse durations, linear translations during each shift, fixed positions during the pulses, and Gaussian mass smearing of 100 nm. Compare the same sign of displacement in both lobes with the sign reversed in the second lobe, keeping the same distance and duration. This is a proposed matched comparison. The exponent is $a$ times an effective exposure computed by integrating the autocorrelation kernel of $f$ against the spatial overlap of the branch differences. For centered paths $\pm x(t)$, the target-normalized overlap of two root-density differences, divided by two, is

$$
e^{-[x(t)-x(u)]^2/(8r_C^2)}-e^{-[x(t)+x(u)]^2/(8r_C^2)}.
$$

The Markovian exposure is 625.708 µs for either schedule. With a rectangular memory of 684 µs, the same-sign exposure is 153.107 µs and the exchanged exposure is 42.342 µs, about 28% of the first. The chosen memory is the illustrative total duration, not a measured parameter. The data show that spatial exchange controls are physically available. Constraining the model would require matched visibility calibration and a mass or hold duration at which the exponent is observable. Identifying a gravitational flash would also require a model and calibration of how completed marks source a measurable force. The finite-memory paper gives the matter and flash law and motivates that coupling, without supplying a demonstrated force readout.

Run `python flash-memory-clock-check.py sai-2012.pdf` with the linked PDF and NumPy, SciPy and PyMuPDF. The checker verifies the finite-qubit overlap, short-time hazard and both memory schedules, reads the published markers, and repeats the shaped-trajectory integral at two numerical resolutions.
