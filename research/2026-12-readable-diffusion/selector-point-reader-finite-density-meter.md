# A finite density-meter guard for a continuum point reader

A local density measurement can find a clear aperture for releasing a clicked particle in an overlapping Coulomb system. Each meter couples linearly to a smooth one-body density. The meters run simultaneously for a finite time with the Coulomb Hamiltonian on. The number of meters grows logarithmically with spatial resolution. An energy estimate controls their combined backaction and gives convergence of the full count record and final matter state.

This supplies a finite-duration implementation of the occupancy check in the [guarded scalar release](selector-point-reader-guarded-scalar-release.md) for [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). It uses the standard observable-times-pointer-momentum coupling. The limit below uses a pointer-induced spectator instrument, with its own backaction in the transition shells. [Busch and Lahti, The Standard Model of Quantum Measurement Theory](https://arxiv.org/abs/quant-ph/9603020).

## 1. A bank of local density meters

Work on the fixed $n$-boson sector on the three-torus with Coulomb Hamiltonian $H_n$. Choose $H_n+c_n\ge I$ to control the kinetic form, and write $E=\|(H_n+c_n)^{1/2}\psi\|^2$ for a normalized input. Use the same count probe as the guarded construction, with width $\epsilon$, normalized carrier $\varphi_{\epsilon,u}$ supported in $B_\epsilon(u)$ and squared strength $S_\epsilon\to s>0$.

After a count at $u$, set $r_j=2^{-j}r_0$ and choose smooth radial weights $0\le w_{j,u}\le1$ that equal one on $B_{r_j}(u)$ and vanish outside $B_{2r_j}(u)$. Use scaled copies of one fixed profile. Derivatives of each weight live in its transition shell, and those shells are disjoint up to boundaries. Keep $0\le j\le J$ with $r_J=r_*\asymp\epsilon^\beta$ and $0<\beta<1$. Let
$$
C_j=d\Gamma(w_{j,u})-I=\sum_{i=1}^n w_{j,u}(x_i)-1 .
$$
The constant offset removes the density contribution of a carrier inside $B_\epsilon(u)$. Give each pointer a fresh real normalized wavefunction $\zeta\in C_c^\infty((-a,a))$, $0<a<1/2$, and momentum $P_j=-i\partial_{y_j}$. For a duration $g_\epsilon$, evolve the matter and pointers under
$$
H_n\otimes I+\frac{1}{g_\epsilon}\sum_{j=0}^J C_j\otimes P_j .
\tag{1}
$$
The matter-dependent term is a linear coupling to the local one-body density. The offset acts only on the pointer. Read the pointer coordinates at the end and report the first level $j$ with $y_j<1/2$. If every level rejects, record failure. The density-count probe is suspended during the guard and the subsequent scalar pulse. Pointer free motion is omitted in (1). A known pointer Hamiltonian $P_j^2/(2m)$ commutes with (1) and gives the same instrument if the final readout is $Y_j-g_\epsilon P_j/m$.

With matter drift suppressed in the comparison, the pointers translate by $C_j(X)$. On a symmetrized product with one carrier $\varphi_{\epsilon,u}$, the value of $C_j$ on each summand is $m_j(X')=\sum_{i=1}^{n-1}w_{j,u}(x_i')$ for its spectator coordinates $X'$. If a spectator is inside $B_{r_j}(u)$, then $m_j\ge1$ and pointer $j$ certainly rejects. If the spectators are outside $B_{2r_j}(u)$, then $m_j=0$ and it certainly accepts. Thus acceptance at $j$ implies spectator exclusion from $B_{r_j}(u)$, and rejection at the previous level implies that at least one spectator is within $4r_j$.

On an accepted branch all finer meters have $m_k=0$ because $2r_k\le r_j$ for $k>j$. Their wavefunctions factor out as the original $\zeta$. Consequently the simultaneous bank gives exactly the drift-free instrument obtained by reading in order and stopping at the first acceptance. Write
$$
D_j=\{(y_0,\ldots,y_j): y_\ell\ge 1/2\text{ for }\ell<j,\ y_j<1/2\},
\qquad
M_{j,\mathbf y,u}(X')=\prod_{\ell=0}^j \zeta(y_\ell-m_\ell(X')) .
\tag{2}
$$
The instrument at record $j$ integrates the Kraus maps over $D_j$. At a spectator configuration off the coincidence set with $u$, every sufficiently fine meter accepts with certainty. Pointwise normalization of the Kraus weights follows by integrating the independent pointer densities and summing over first acceptance. For $n=1$, the first level accepts with certainty.

## 2. Mean energy of the accepted branches

For the complete drift-free bank on the spectators, write $M_{\mathbf y,u}=\prod_{\ell=0}^J\zeta(y_\ell-m_\ell)$. Differentiation and integration in the pointer variables give the exact identity
$$
\int d\mathbf y\,\|\nabla(M_{\mathbf y,u}\eta)\|^2
=
\|\nabla\eta\|^2+
\|\zeta'\|^2\int |\eta|^2\sum_{\ell=0}^J |\nabla m_\ell|^2 .
\tag{3}
$$
The mixed terms vanish since $\int\zeta\zeta'=0$. For each spectator coordinate only one shell can contribute a derivative. On that shell, $r_\ell^{-2}\le 4\,\operatorname{dist}(x_i',u)^{-2}$. The localized three-dimensional Hardy estimate bounds the right side of (3) by $C\|\eta\|_{H^1}^2$, uniformly in $J$ and $u$. On each accepted domain the finer factors are independent of $X'$ on the support of the accepted amplitude, so (3) bounds the sum of spectator gradient energies for the shortened Kraus multipliers (2). One can pass to the infinite sum by increasing $J$.

Let $d_{\min}$ be the closest spectator distance to $u$, or $+\infty$ when there are no spectators. The accepted $j\ge1$ branches have $r_j\le d_{\min}\le4r_j$. The cost of creating the normalized smooth target packet $\chi_{j,u}$ supported in $B_{r_j/4}(u)$ is $O(1+r_j^{-2})$. On each accepted branch this is bounded by $C(1+d_{\min}^{-2})$, with the fixed $j=0$ cost included in $C$. Pointwise normalization and Hardy control the total packet-energy term. A failure through level $J$ is supported on $d_{\min}\le2r_*$, giving weight at most $C r_*^2\|\eta\|_{H^1}^2$.

The point-limit jump amplitudes, with hidden pointer readings integrated over $D_j$, are
$$
\mathcal J_{j,\mathbf y}(u)=\sqrt{s}\,a^\dagger(\chi_{j,u})M_{j,\mathbf y,u}a(u).
\tag{4}
$$
Creation into $\chi_{j,u}$ is isometric on the accepted spectator support. Normalization of (2) and $\int du\,\|a(u)\psi\|^2=n\|\psi\|^2$ give total jump rate $ns$. The spectator and packet energy bounds, followed by Fubini in $u$, also give
$$
\sum_j\int du\int_{D_j}d\mathbf y\,
\|(H_n+c_n)^{1/2}\mathcal J_{j,\mathbf y}(u)\psi\|^2
\le C E.
\tag{5}
$$
The Coulomb form is controlled by the kinetic form. The estimates hold with an attached reference Hilbert space.

## 3. Finite meter time with the Coulomb dynamics on

In pointer momentum variables the actual guard propagator is the direct integral of $e^{-i(g_\epsilon H_n+\Phi_{\mathbf p})}$, with $\Phi_{\mathbf p}(X)=\sum_{j=0}^J p_j C_j(X)$. Each fiber has a bounded real potential perturbation at fixed $\mathbf p$ and $J$. The drift-free propagator is $e^{-i\Phi_{\mathbf p}}$. The probability law for averaging squared vector norms in this representation is the product of $|\widehat\zeta(p_j)|^2\,dp_j$.

For any full matter configuration, a fixed coordinate contributes to derivatives of at most one cutoff. The shared moment law has finite second and fourth moments. For fixed $n$, it follows that, pointwise in $X$,
$$
\mathbb E|\nabla\Phi_{\mathbf p}|^2\le C r_*^{-2},
\qquad
\mathbb E\big(|\nabla\Phi_{\mathbf p}|^4+|\Delta\Phi_{\mathbf p}|^2\big)\le C r_*^{-4} .
\tag{6}
$$
For example, the square of the sum of second derivatives over coordinates is bounded by $n$ times the sum of the individual squares, even if several coordinates use the same pointer. These bounds are independent of the number of radii. Use the two kinetic derivatives on $e^{-i\theta\Phi_{\mathbf p}}F$ and the Coulomb Hardy bound on the commuting multiplication potential. For $F\in H^2$ and $0\le\theta\le1$ this gives
$$
\left(\mathbb E\|H_n e^{-i\theta\Phi_{\mathbf p}}F\|^2\right)^{1/2}
\le C\big(\|F\|_{H^2}+r_*^{-1}\|F\|_{H^1}+r_*^{-2}\|F\|\big).
\tag{7}
$$
Duhamel and Minkowski bound the root-mean-square error between the two propagators on $F$ by $g_\epsilon$ times (7).

Use the [no-count and narrow-carrier comparison](selector-point-density-count-and-removal.md#1-the-first-count-of-the-density-monitor) to replace the first-count vector by $\sqrt{s}e^{-nst/2}a^\dagger(\varphi_{\epsilon,u})\eta(t,u)$, where $\eta(t,u)=a(u)e^{-itH_n}\psi$. This costs $O(\epsilon\sqrt E+|S_\epsilon-s|)$ in integrated $L^2(dt\,du)$ on a fixed time interval. Mollify the spectator coordinates at length $\epsilon$. Fubini bounds the integrated spectator $H^1$ norm by $C\sqrt E$, and the norm error of this mollification is $O(\epsilon\sqrt E)$. With the normalized carrier fixed, the resulting product after symmetrization satisfies integrated $H^k$ bounds $C\epsilon^{-k}\sqrt E$ for $k=0,1,2$. The factor at $k=2$ includes the carrier's second derivatives. Since $r_*\gg\epsilon$, (7) gives an additional guard error $C g_\epsilon\epsilon^{-2}\sqrt E$. This proves a sufficient meter-duration scaling $g_\epsilon=o(\epsilon^2)$. Attach a reference by tensoring each operation with the identity.

Taking outer products, applying the actual meter readout, and keeping only the first acceptance convert the norm estimate to joint trace norm for the matter and record. Contractivity allows subsequent finite operations to use this bound even when matter drift in the actual guard creates a small erroneous acceptance component.

## 4. Scalar release and the complete continuum instrument

After acceptance at $j$, run the local scalar lens from the [guarded scalar release](selector-point-reader-guarded-scalar-release.md#3-finite-probes-and-scalar-release-on-accepted-branches). The duration is $d_\epsilon=\epsilon^{1+\gamma}$, with $\gamma>0$ and $0<\beta<\min(1,\gamma,(1+\gamma)/2)$. In the drift-free comparison, each accepted spectator vector is outside the ball of radius $r_j$. The lens error on the carrier is $O(\epsilon^{\gamma-\beta})$, from the internal free time $O(d_\epsilon/(\epsilon r_j))$. Freezing the spectators costs $O(\sqrt{d_\epsilon})$ times their incoming Sobolev norm, including the carrier-spectator Coulomb terms. Equation (3) controls these norms over the accepted outcomes. The finite failure branch can stop the apparatus with any normalized continuation.

The resulting first-event comparison consists of the count location $u$, its occurrence time $t$, the selected radius index $j$, and the conditional state. On a fixed horizon its joint trace-norm error is bounded by
$$
C\left[
  (\epsilon+\sqrt{d_\epsilon}+g_\epsilon/\epsilon^2)\sqrt E
  +\epsilon^{\gamma-\beta}
  +\epsilon^{2\beta}E
  +|S_\epsilon-s|
\right] .
\tag{8}
$$
The $\epsilon^{2\beta}E$ term includes the finite failure branch and the discarded ideal tail. For matching the clocks one can first insert a Coulomb-only idle segment of length $g_\epsilon+d_\epsilon$ after each ideal jump. The conditional state change during that segment costs $O(\sqrt{g_\epsilon+d_\epsilon})$ times the output form norm by spectral calculus and (5). This cost is absorbed in (8).

The no-count evolution in the ideal instrument is $e^{-nst/2}e^{-itH_n}$. Its complete record is obtained by iterating (4). To compare with the finite experiment, use (8) on ideal prefixes and contractivity for finite suffixes. By (5) the integrated prefix energy after $k$ events is at most $E(CT)^k/k!$ up to horizon $T$. The probability of an ideal count in any of the inserted idle segments is $O_T(g_\epsilon+d_\epsilon)$ because the ideal rate is $ns$. A final unfinished pulse has vanishing probability by the same bounded-rate estimate, using the finite intensity bound $n^2 S_\epsilon$ on the finite side. These bounds sum to give (8), with a horizon-dependent constant, for the entire record and final state. Approximation by finite-energy states extends convergence to each fixed normal input on the sector.

For example, with fixed strength $S_\epsilon=s$, take $d_\epsilon=\epsilon^2$, $r_*\asymp\epsilon^{1/3}$ and $g_\epsilon=\epsilon^{8/3}$. The complete instrument error at fixed initial energy is $O_E(\epsilon^{2/3})$. The sufficient apparatus assumptions are fresh calibrated pointers, localized switchable density couplings, and a projective pointer readout followed by scalar feedback. The readout time in this model is zero and the pulse prefactor in (1) grows as $1/g_\epsilon$. On the initial pointer product state the root-mean-square integrated coupling is at most $n\|\zeta'\|\sqrt{J+1}$, since the real pointer has centered momentum. The matter number is conserved throughout. The measured radius is available to the controller and can be copied into the classical record.

## 5. Independent checks

For a normalized smooth bump supported in $(-1/4,1/4)$, numerical integration of the leading pointer acceptance probabilities for shifts $0,0.45,0.5,0.55,1$ gave $1,0.697958,0.5,0.302042,0$. The integrated mixed derivative term was below $2\times10^{-16}$ in absolute value. The numerical value of $\|\zeta'\|^2$ was $49.241746$.

For a uniform spectator on the unit torus, radial quadrature with a quintic transition profile and $r_0=0.1$ gave summed squared density gradients $4.07999,6.11999,7.13998,7.90498,8.14404$ at terminal levels $0,1,2,4,8$. The shell volume scales as $r_j^3$ while the squared derivative scales as $r_j^{-2}$. The general finite-energy bound uses (3) and Hardy.

A one-dimensional free kinetic split-step control with two shell transitions sampled by a narrow packet and fixed pointer momenta gave errors $0.004729,0.002846,0.001769,0.001100$ for $\epsilon=1/64,1/128,1/256,1/512$ at $g_\epsilon=0.025\epsilon^{8/3}$. Dividing by $g_\epsilon/\epsilon^2$ gave $3.027,2.892,2.853,2.816$. This control isolates the finite-time kinetic effect. Equations (6)–(7) supply the three-dimensional interacting estimate.
