# Can ordinary gravity align a randomly timed detector flash?

11 December 2026 · [Exact clock and active alignment](flash-clock-exact-choice.md) · [Numerical checker](tidal-flash-alignment-check.py)

An active interaction that holds the measured quadrature fixed can make every flash identify a branch in the transported-position model. A static or driven Newtonian tide acting through the motion alone cannot do this while the total force has nonzero curvature. The result is exact for one-dimensional quadratic dynamics with arbitrary time-dependent curvature and force. For the published 1 MHz trapped-ion oscillator, an optimized hypothetical laboratory source at ordinary density falls short of canceling the spring by nearly 18 orders of magnitude. A zero-curvature interval is a separate physical case and gives a control experiment for the model.

## 1. The rotating measurement direction is set by the total spring

Use a controlled one-dimensional Hamiltonian $H(t)=P^2/(2m)+m k(t)X^2/2-m b(t)X$, where $k$ is the curvature of potential per unit mass and $b$ is a uniform acceleration. Both are continuous on the time interval studied. Newtonian gravity contributes $\partial_x^2\Phi$ to $k$ in the quadratic approximation. Write $z=(X,P/m)^T$. The forward phase-space map from age $s$ to terminal time $t$ is affine, with linear part $M_s=M(t,t-s)$ satisfying $\det M_s=1$. The equation of motion has linear generator and endpoint derivative

$$
A(u)=\begin{pmatrix}0&1\\-k(u)&0\end{pmatrix},\qquad
\frac{dM_s}{ds}=M_s A(t-s).
$$

The affine term becomes a scalar $c_s$ in the terminal ballistic extrapolation $Q_s=r_s z+c_s I$, where $r_s=(1,s)M_s^{-1}$. This follows by substituting the inverse affine trajectory into the earlier position plus $s$ times the earlier velocity. The same map holds exactly for the quantum operators because a quadratic Hamiltonian gives affine Heisenberg evolution. Differentiating the row makes the dependence on the force explicit:

$$
r'_s=(s k(t-s),0)M_s^{-1},\qquad
\det\!\begin{pmatrix}r_s\\r'_s\end{pmatrix}=-s^2 k(t-s). \tag{1}
$$

The force $b$ shifts the spatial mark and drops out of (1). For a fixed reference frequency $\omega_*>0$, let the quadrature angle $\theta_s$ be the angle of $\tilde r_s=(r_{s,1},\omega_* r_{s,2})$. The pair $X,P/(m\omega_*)$ then gives matching position units. The angle obeys

$$
\theta'_s=-\frac{\omega_* s^2 k(t-s)}{\|\tilde r_s\|^2} . \tag{2}
$$

A fixed measured direction throughout an open interval of positive ages therefore requires zero total curvature during the corresponding earlier times. Conversely, zero curvature on an interval makes the entire row $r_s$ constant there, including its gain. The constant direction can still be rotated relative to position at the terminal time if nonzero curvature acts later. Canceling the net angle after a spring cycle leaves the angle changing within the cycle. A detector sampling different ages can resolve that difference even when the initial and final angles match.

## 2. What changing or noisy gravity can do in this model

At any positive age with $k(t-s)\ne0$, (2) makes the angle locally bi-Lipschitz. At fixed mark $x$, the scale and translation of the family of quadrature windows vary continuously, so a sufficiently small age neighborhood has a nonempty common open position interval. The positive-measure argument from [the exact-clock proof](flash-clock-exact-choice.md) applies on that neighborhood. A positive-measure set with zero likelihood would force a nonzero state to stay out of that interval at every oscillator rotation, which is impossible by oscillator spectral uniqueness. A countable cover gives positive mark density at almost every age with nonzero curvature for every nonzero input. This uses a semibounded *reference* oscillator to parameterize the measured quadratures and also holds when the physical spring is temporarily inverted. [Hegerfeldt, Theorem in Section 2](https://www.theorie.physik.uni-goettingen.de/~hegerf/causality.pdf).

Take a state-independent clock of rate $\lambda$, independent draws from density $f_t(s)$, a bounded continuous nonnegative spatial smearing with positive weight on an interval, and prescribed drives shared by both preparations. Define the zero-curvature age mass at time $t$ as $p_0(t)=\int_{\{s>0:k(t-s)=0\}}f_t(s)\,ds$. The exact clock and location record cannot give a conclusive label on finite histories using only ages with nonzero curvature. On such histories both input states survive every mark with positive likelihood, and arrival times alone carry the same Poisson law. Under prescribed deterministic drives the probability of a conclusive declaration by time $T$ is therefore at most

$$
1-\exp\!\left(-\lambda\int_0^T p_0(t)\,dt\right). \tag{3}
$$

This is the probability of at least one mark in a zero-curvature age set, by Poisson thinning. Such a mark need not be conclusive. An isolated zero of a continuous drive contributes no age mass. A smooth oscillating tide with only isolated zeros consequently gives no exact event by this route. The conclusion also applies to an external, state-independent random curvature with continuous realizations and no point mass at zero at each relevant instant. For almost every field realization, Fubini gives zero sampled age mass at zero curvature. Even observing the full field realization leaves the competing records equivalent. This covers a classical curvature noise driving the trajectory. A noise coupled directly to a quantum readout or selected by the source state requires a different analysis.

There is a physical control that saturates the one-mark condition in principle. Make a nonzero interval exactly curvature-free, use only ages in that interval, and calibrate two packets with disjoint support in the fixed quadrature whose separation exceeds the compact smearing and the range of deterministic shifts. Then the location reveals the input with certainty at the mark. The random clock and interaction responsible for the mark are still postulates of the model. This construction shows what a force acting through the trajectory must accomplish and lets an electrically controlled coast serve as a comparison for gravity.

## 3. A tight source bound and two laboratory scales

For a quasistatic Newtonian mass distribution with density $0\le\rho\le\rho_{\max}$ in a spherical shell $a\le r\le b$ about the detector, the strongest attainable magnitude of tidal curvature in a chosen direction $n$ is

$$
\left|\partial_n^2\Phi\right|\le
\frac{8\pi}{3\sqrt3}G\rho_{\max}\log(b/a). \tag{4}
$$

To see this, the kernel for the curvature is $(1-3\cos^2\vartheta)G/r^3$. It integrates to zero over each sphere. The largest negative curvature fills the two polar regions $|\cos\vartheta|>1/\sqrt3$ to the density cap and leaves the rest empty. The opposite arrangement gives the positive extremum. The integral of the selected angular magnitude is $8\pi/(3\sqrt3)$, and each radial decade contributes the same amount. The bound holds at each instant for any slowly rearranged source with the same density cap and shell. In three-dimensional vacuum the trace of the gravity contribution is zero, so such a source cannot cancel the whole Hessian of a stable three-dimensional trap. Equation (4) also bounds cancellation along a single selected axis. [Poisson equation and the tidal tensor](https://assets.cambridge.org/97811089/28250/excerpt/9781108928250_excerpt.pdf#page=6).

Westphal et al. measured gravitational coupling from a 92.1 mg gold sphere, moving it between center separations of 2.5 and 5.8 mm. A spherical source at these distances has axial $|k_g|=2GM/r^3$, giving $7.87\times10^{-7}$ to $6.30\times10^{-8}\,\mathrm{s}^{-2}$. These are local curvature values calculated from the published geometry. The experiment measured the force on a torsional balance. The larger gradient is $1.99\times10^{-20}$ of the axial spring curvature of the 1 MHz ion demonstrated by Johnson et al. It is about $0.155\%$ of the curvature of an *ideal translational mode* at Westphal's 3.59 mHz resonance frequency. The latter comparison states a scale and does not model the curved motion and other masses of their actual balance. [Westphal et al., Fig. 1 and Methods](https://arxiv.org/abs/2009.09546) · [Johnson et al., Fig. 1 and Methods](https://arxiv.org/abs/1612.05854).

For an assumed density cap of $2.0\times10^4\,\mathrm{kg/m^3}$ and shell from 1 mm to 1 m, even the optimal distribution gives only $4.46\times10^{-5}\,\mathrm{s}^{-2}$. The 1 MHz spring has $3.95\times10^{13}\,\mathrm{s}^{-2}$. The optimized source is therefore about $1.13\times10^{-18}$ of what would be needed to stop the rotation in that trap. The shell and its density cap are a comparison and were not built in either cited experiment.

## 4. Which measurement would separate the two processes?

Use equal-width packets crossing at the same position with opposite velocities $\pm v_0$. If $k$ is nearly constant and $|k|s^2\ll1$, their means in the centered mark have opposite shifts $\pm v_0 r_{s,2}$, where $r_{s,2}=-ks^3/3+O(k^2s^5)$. For Gaussian spatial readout and centered Gaussian packets with common location variance $v(s)$, record the signed statistic obtained by multiplying the prepared label by the sign of $x-c_s$. Its conditional mean is $\operatorname{erf}(v_0r_{s,2}/\sqrt{2v(s)})$. It should reverse when the residual spring is reversed, approach zero cubically with small sampled ages, and vanish at the crossing under curvature-free motion. A uniform acceleration control changes $c_s$ and can be calibrated separately. A separate pair of spatially separated packets tests conclusive marks in the same coasting window. The momentum crossing and spatially separated preparation test different features of the proposed readout.

For a test of a direct gravitational trigger, compare two source configurations after the external controls are adjusted to match the total $k(t)$ and $b(t)$ across the memory interval at the detector. At fixed preparation, smearing and clock rate, the force-through-motion model predicts the same full mark law in both configurations. A gravity readout acting separately from the trajectory could change the rate, report or coherence. Use a protected reference qubit and coherent recombination, as in [the exact-clock test](flash-clock-exact-choice.md), to bound how often a trigger had already eliminated the other branch. The force comparison calibrates the conventional trajectory effect. The gravity source experiments cited here do not supply a physical collapse record.

Run `python tidal-flash-alignment-check.py 1612.05854.pdf 2009.09546.pdf` with NumPy, SciPy and PyMuPDF. The checker integrates the forward motion under a time-dependent, sign-changing spring, tests the coasting and cubic limits, reads the quoted source and trap parameters from the PDFs, and integrates the optimized shell bound.
