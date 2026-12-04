# Pinning the clicked packet during a continuum density measurement

A scalar potential switched on at a density count can hold the narrow clicked packet while local occupancy meters run. This allows any measurement duration $g_\epsilon\to0$, including durations much longer than both the free diffraction time $\epsilon^2$ and the free escape time $\epsilon$ from a fixed aperture. The measurement still converges to the same radius record and final conditional Coulomb state as the fast [density-meter guard](selector-point-reader-finite-density-meter.md). The apparatus now requires a trap matched to the probe shape and triggered at the count.

This advances the point-reader construction for [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). Pinning before a density measurement is an established idea in quantum gas microscopy, where ramp-induced distortion is a separate problem. The result here is an estimate on the joint record and interacting conditional state for a click-conditioned local trap. [Krönke, Pyzh, Weitenberg and Schmelcher](https://arxiv.org/abs/1806.08982).

## 1. A compact count mode with a local holding potential

Use the fixed $n$-boson sector on the unit three-torus, unit $\hbar$, mass $m_0$ and Coulomb pair Hamiltonian $H_n$. Write $E=\|(H_n+c_n)^{1/2}\psi\|^2$ for an incoming normalized state, with $H_n+c_n\ge I$ controlling the kinetic form. Choose the reflected, normalized probe shape
$$
f(z)=Z^{-1/2}\exp\big(-1/(1-|z|^2)\big)\mathbf 1_{\{|z|<1\}},
\qquad \varphi_{\epsilon,u}(x)=\epsilon^{-3/2}f((x-u)/\epsilon).
$$
Put $q=1-|z|^2$. Inside the ball,
$$
\frac{\Delta f}{f}=-\frac{6}{q^2}-\frac{8|z|^2}{q^3}+\frac{4|z|^2}{q^4}.
\tag{1}
$$
Take a smooth cutoff $\vartheta_\delta(q)$ equal to zero for $q\le\delta$ and one for $q\ge2\delta$. Define the bounded, real one-particle potential
$$
V_{\epsilon,u}(x)=\epsilon^{-2}
  \vartheta_\delta(1-|z|^2)\frac{\Delta f(z)}{2m_0 f(z)},\qquad z=(x-u)/\epsilon,
\tag{2}
$$
with zero extension where the cutoff is zero. It is smooth and supported inside $B_\epsilon(u)$. On the bulk of the packet (2) cancels the kinetic term. For $h_{\epsilon,u}=-\Delta/(2m_0)+V_{\epsilon,u}$, the residual on the omitted shell obeys
$$
\|h_{\epsilon,u}\varphi_{\epsilon,u}\|
\le C\epsilon^{-2}\delta^{-4}e^{-1/(2\delta)}.
\tag{3}
$$
Indeed $q^{-4}e^{-1/q}$ on $0<q\le2\delta$ is bounded by its value at $2\delta$ for small $\delta$. With $\delta=[16\log(1/\epsilon)]^{-1}$, the residual is $O(\epsilon^6\log^4(1/\epsilon))$ and the peak potential is $O(\epsilon^{-2}\log^4(1/\epsilon))$. Write $R_\epsilon=\|h_{\epsilon,u}\varphi_{\epsilon,u}\|$, independent of $u$. A carrier held for duration $g_\epsilon$ accumulates vector error at most $g_\epsilon R_\epsilon$. Its shape remains compatible with the scalar release pulse.

At the count location $u$, keep the dyadic meter bank of the [preceding construction](selector-point-reader-finite-density-meter.md#1-a-bank-of-local-density-meters), with weights $w_{j,u}$, cutoff $r_J=r_*$, and fresh compact smooth pointers. During the guard use the Hamiltonian
$$
H_n+\sum_{i=1}^n V_{\epsilon,u}(x_i)
+\frac{1}{g_\epsilon}\sum_{j=0}^J \bigl(d\Gamma(w_{j,u})-I\bigr)\otimes P_j .
\tag{4}
$$
The external potential and the meter coupling act symmetrically on all $n$ particles. Only the count scale must fit into every meter's inner plateau, $\epsilon<r_*$. The apparatus reads the meters at the end, then applies the radius-conditioned lens. All pulses conserve matter particle number.

## 2. Uniform estimate for a long guard

Fix $u$ and a spectator vector $\eta$ in $H^1$ with $n-1$ coordinates. The comparison input at a count is $a^\dagger(\varphi_{\epsilon,u})\eta$, tensored with the fresh pointer product. For analysis choose
$$
\rho=\max(4\epsilon,\sqrt{g_\epsilon}).
$$
Multiply $\eta$ by a smooth product cutoff that vanishes when any spectator is within $2\rho$ of $u$ and equals one when all are outside $3\rho$. Then mollify in each coordinate by a smooth compact kernel of radius at most $\rho/2$. Call the result $\widetilde\eta$. The localized Hardy inequality and the mollifier bounds give
$$
\|\widetilde\eta-\eta\|\le C\rho\|\eta\|_{H^1},\qquad
\|\widetilde\eta\|_{H^1}\le C\|\eta\|_{H^1},\qquad
\|\widetilde\eta\|_{H^2}\le C\rho^{-1}\|\eta\|_{H^1}.
\tag{5}
$$
The gradient cost of the cutoff is bounded using $\rho^{-1}$ times the norm on the affected coordinate's shell, which is $O(\rho\|\eta\|_{H^1})$. The spectators on the comparison trajectory therefore stay outside $B_{3\rho/2}(u)$. This cutoff and smoothing are used only to estimate the evolution.

In pointer momentum variables $\mathbf p$, write
$$
\Phi_{\mathbf p}'(X')=\sum_{j=0}^J p_j\sum_{i=1}^{n-1}w_{j,u}(x_i'),
\qquad F_\tau(\mathbf p)=a^\dagger(\varphi_{\epsilon,u})
      e^{-i(\tau/g_\epsilon)\Phi_{\mathbf p}'}\widetilde\eta,
\quad 0\le\tau\le g_\epsilon .
\tag{6}
$$
On each carrier summand the full meter potential in (4) equals the spectator potential $\Phi_{\mathbf p}'$ because the carrier contributes exactly one unit to every meter. Thus the pointer coupling cancels from the residual of (6). The trap acts on the carrier up to the residual (3), and it vanishes on all spectator supports. By separation, the carrier-spectator Coulomb multiplication is bounded by $C/\rho$ on the reference product.

For the spectator kinetic term, the transition shells are disjoint for each coordinate. On the support in (5) an active shell obeys $r_j\ge 3\rho/4$. Averaging over the fixed, independent pointer momentum densities gives, pointwise there,
$$
\mathbb E|\nabla_i\Phi_{\mathbf p}'|^2\le C\rho^{-2},\qquad
\mathbb E\big(|\nabla_i\Phi_{\mathbf p}'|^4+
             |\Delta_i\Phi_{\mathbf p}'|^2\big)
\le \frac{C}{\rho^2\operatorname{dist}(x_i',u)^2}.
\tag{7}
$$
The second bound uses $r_j^{-4}\le C\rho^{-2}\operatorname{dist}(x_i',u)^{-2}$ on an active shell. Differentiating the phase in (6) twice, apply (7) to the gradient term and use Hardy for the terms with no derivatives of $\widetilde\eta$. The spectator-spectator Coulomb term commutes with the phase and is bounded from $H^1$ into $L^2$. Consequently, uniformly for $0\le\theta\le1$,
$$
\left(\mathbb E\|H_{n-1}e^{-i\theta\Phi_{\mathbf p}'}\widetilde\eta\|^2\right)^{1/2}
\le C\rho^{-1}\|\eta\|_{H^1}.
\tag{8}
$$
All constants are independent of the number of shells, including when $\rho$ exceeds the final meter radius. The phase may have a large constant part, which costs no kinetic energy.

Apply Duhamel in each momentum fiber of (4) to the trajectory (6) and integrate the squared vector norms against the pointer momentum law. The root-mean-square error is bounded by $C g_\epsilon(R_\epsilon\|\eta\|+\rho^{-1}\|\eta\|_{H^1})$. At the start and end, (5) permits replacing $\widetilde\eta$ by $\eta$, using the bounded creation map on the fixed sector and the two unitary guard evolutions. The finite pinned guard therefore differs from the exact drift-free pointer translation on the original comparison state by at most
$$
C\big[(\epsilon+\sqrt{g_\epsilon})\|\eta\|_{H^1}+g_\epsilon R_\epsilon\|\eta\|\big].
\tag{9}
$$
Here $\rho+g_\epsilon/\rho\le C(\epsilon+\sqrt{g_\epsilon})$. The bound controls the joint pointer-and-matter vector before measurement, so any pointer readout and down-stream radius-conditioned operation are trace-norm contractions. An untouched reference is allowed throughout. The comparison cutoff introduces no selection of initial inputs or experimental failure flag.

## 3. The repeated point limit and the resource exchange

At a continuum comparison count use $\eta(t,u)=a(u)e^{-itH_n}\psi$. The finite-probe first-count estimate from the [fast guard](selector-point-reader-finite-density-meter.md#3-finite-meter-time-with-the-coulomb-dynamics-on) and Fubini in $u$ bound the integrated spectator $H^1$ norm by $C_T\sqrt E$. Apply (9) during the guard. The target pointer translation is exactly the one used in that construction. In particular, its first acceptance excludes spectators from the chosen radius. The conditional scalar lens takes the same compact shape $f$ at width $\epsilon$ to the chosen packet of width $r_j/4$. The average output form-energy bound at each limiting jump is unchanged.

For $d_\epsilon=\epsilon^{1+\gamma}$ and $r_*\asymp\epsilon^\beta$ with $0<\beta<\min(1,\gamma,(1+\gamma)/2)$, the complete record and final state on a fixed horizon obey the trace-norm estimate
$$
C_T\left[
(\epsilon+\sqrt{g_\epsilon}+\sqrt{d_\epsilon})\sqrt E
+\epsilon^{\gamma-\beta}+\epsilon^{2\beta}E
+|S_\epsilon-s|
\right].
\tag{10}
$$
The residual term $g_\epsilon R_\epsilon$ from (9) is absorbed into $\epsilon$. To iterate, use the fixed limiting rate $ns$, the averaged output form-energy bound and the contraction of all subsequent finite operations. The sum of prefix energies through horizon $T$ after $k$ counts is bounded by $E(CT)^k/k!$. Matching the finite and ideal clock during the guard and lens contributes a Coulomb drift of order $\sqrt{g_\epsilon+d_\epsilon}$ in the energy-constrained vector norm, and an excluded-count probability of order $g_\epsilon+d_\epsilon$. Final incomplete pulses are covered by the finite and limiting intensity bounds. Density extends convergence to every fixed normal input on the sector.

For example, at fixed probe strength take $g_\epsilon=\epsilon^{1/2}$, $d_\epsilon=\epsilon^2$ and $r_*\asymp\epsilon^{1/3}$. This gives $O_{E,T}(\epsilon^{1/4})$ convergence and reduces the pointer coupling prefactor to $\epsilon^{-1/2}$. With the same $d_\epsilon,r_*$ and arbitrary $g_\epsilon\to0$, the estimate is $O_{E,T}(\sqrt{g_\epsilon}+\epsilon^{2/3})$. The free latency bound in the [uncontrolled propagation calculation](selector-point-reader-feedback-latency.md) still applies to a wait before the trap acts. A sufficient budget for an untracked startup delay is $o(\epsilon^2)$ by that calculation. In (4) the trap is switched on at the count and turned off before the release. Replacing these steps by ramps that differ from the step profile on a total time $\lambda_\epsilon$ adds at most $C\lambda_\epsilon\epsilon^{-2}\log^4(1/\epsilon)$ by Duhamel. This model continues to assume ideal end-of-pulse pointer readout.

The improvement exchanges a short measurement window for immediate shape-matched localization. It supplies an explicit physical feedback premise for this continuum selector construction.

## 4. Independent checks

Using $m_0=1$, radial quadrature with a quintic cutoff on $\delta<q<2\delta$ gave dimensionless residual norms $0.534638$, $0.00778458$, $0.000232412$ and $0.00000151640$ at $\delta=0.070,0.042,0.032,0.024$. These are the norms in (3) before the $\epsilon^{-2}$ rescaling. Across 1,000 interior radii a fourth-order finite-difference evaluation of the radial Laplacian ratio agreed with (1) to within $1.5\times10^{-6}$ in absolute value.

As a dynamical control, the one-dimensional inverse potential at $\delta=0.024$ retained squared overlap with the starting bump above $0.9999999997$ at scaled times $8,32,64$ in two Crank–Nicolson discretizations. The finer grid had 2,047 interior points in $[-1.6,1.6]$ and step $1/32$. Its total norm-squared drift was below $1.5\times10^{-12}$. In the free-line comparison, quadrature of the exact propagator gave mass $0.0588811,0.0147332,0.00736690$ inside the original interval $[-1,1]$. These checks illustrate the holding mechanism. The full overlapping-particle estimate follows from (5)–(9).
