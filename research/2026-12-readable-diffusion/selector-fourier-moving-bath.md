# Fourier selector readout while the bath keeps evolving

The [Fourier number pointer](selector-fourier-number-pointer.md) froze the bath during its conversion pulse. Here the bath can keep evolving under a smooth oscillator Hamiltonian and an interaction between its modes. The register still reads the number encoded before conversion. The guidance is a joint process with continuous bath motion and pointer jumps. Both the finite-jump bound and the exact terminal register survive the change.

## The evolving bath and delayed number readout

Take $m$ oscillator modes with position $x\in\mathbb R^m$, number operator $N$ and free Hamiltonian $H_f=\sum_j\omega_j N_j$ with $\omega_j>0$. Include a finite system–reference factor in the wavefunction coefficients. Start with the regularity used in the finite-mode phase proof: the input $\Psi_{\rm in}$ is in the domain of every power of $1+N$. This class permits arbitrarily high occupied numbers.

At the end of the phase pulse the angle state is $F_0(x,\theta)=\sum_{n\ge0}f_{n,0}(x)e^{-in\theta}$, with $f_{n,0}$ the phase-evolved number component of the input. During the conversion interval $0\le t\le T$ use
$$
H(t)=H_b(t)\otimes I+I\otimes\beta(t)G,\qquad
H_b(t)=H_f+V(t,x).
$$
Here $G$ is the earlier Fourier swap, $V$ is a smooth bounded self-adjoint matrix potential with bounded derivatives, and $\beta$ is positive inside the pulse with integral $\pi/2$. The bath potential may couple coordinates and change the occupation. Let $U_b(t,0)$ be its propagator, $b(t)=\int_0^t\beta$, $p(t)=\sin^2 b(t)$, and set
$$
f_n(t)=U_b(t,0)f_{n,0},\qquad
F_t(x,\theta)=\sum_n f_n(t,x)e^{-in\theta}.
$$
The Hamiltonians on the two factors commute, even though $H_b(t)$ at different times need not commute. The exact angle and integer components are $\cos b\,F_t$ and $-i\sin b\,f_n(t)$. The terminal record therefore implements the projective number instrument at the encoding cut followed by $U_b(T,0)$ on the bath. Once released, the register can be copied without altering any of the subsequent joint statistics. If $V$ changes number, the stored label still reports the encoded number at the earlier cut.

For regularity put $L=1+N$. Multiplication by $V$ is bounded in each oscillator graph norm $\|L^k\cdot\|$: expand derivatives by the product rule and use the oscillator ladder bounds for polynomially weighted derivatives. Free evolution is isometric in this norm, so Duhamel iteration gives $\sup_{t\le T}\|L^k U_b(t,0)u\|\le C_k\|L^k u\|$. Since $f_{n,0}$ is in the $n$ sector, high initial moments give $\sum_n(n+1)^k\|f_{n,0}\|<\infty$ for each $k$. These estimates and Sobolev embedding make the Fourier sum and its needed spatial and time derivatives locally uniform, even with infinitely many occupied number sectors. They also give the $L^2$ derivative and energy bounds used below.

## Simultaneous motion and jumps

Use the state $(x,z)$ where $z$ is an angle $\theta$ or integer $n$. Write $\phi_z=F_t(\cdot,\theta)$ or $f_n(t)$ respectively, $u_z=\|\phi_z\|^2$, and $w_z=1-p$ or $p$. The Born density is $\rho_z=w_z u_z$ with respect to Lebesgue position measure and normalized angle measure or counting measure. Between jumps, move $x$ by the ordinary Schrödinger velocity for its current component,
$$
(v_z)_j=\omega_j\frac{\operatorname{Im}\langle\phi_z,\partial_j\phi_z\rangle}{u_z}.
$$
The matrix potential contributes no position current because it is self-adjoint and local in $x$. At a pointer jump, $x$ stays fixed. Use the positive parts of the antisymmetric current
$$
J_t(x;n,\theta)=\dot p(t)\operatorname{Re}
      \langle f_n(t,x), e^{in\theta}F_t(x,\theta)\rangle
$$
divided by the source density $\rho_z$, with the same reference measures as above. Summing this current over $n$, or integrating it over $\theta$, gives $\dot p\,u_\theta$ or $\dot p\,u_n$ respectively. Together with the ordinary continuity equations of the components, this gives exactly the transport and gain–loss equation for $\rho_z$.

The process can be constructed locally by solving the position ODE, using the integrated exit rate along the path, and drawing the destination from its positive current. On an interior compact segment of positive source density the exit rate is bounded, by the local Fourier summability. At the start only the angle sector is occupied and its exit rate is locally integrable along the initial positive-density flow. The flux into a target node is zero. Possible failures of the minimal construction are escape of a continuous trajectory, reaching a node, or accumulation of jumps.

## Domination and the readout endpoint

Consider the no-jump transport along a characteristic in a fixed sector, with survival factor $\exp(-\int r_z)$ for its exit rate $r_z$, and stop it at the boundary of the positive-density domain. The gain–loss equation integrated along backward characteristics gives the following inequality of measures. The Born density at time $t$ dominates the contribution of transporting the initial density without jumps plus the integral of transporting the Born incoming jump flux from each earlier time without further jumps. Indeed, along each surviving characteristic the spatial Jacobian and survival weight give the ordinary integrating-factor formula. If the backward characteristic reaches the boundary before the initial time, drop the nonnegative boundary term and retain the gain on its remaining segment. For an initially empty integer sector one can start the integrating factor at an interior time and decrease it to zero. The lost initial mass there is bounded by its Born mass $p(t)$ and tends to zero.

Iterating the positive gain term proves that the law of the local process surviving with any finite number of jumps is dominated by the Born density. This bounds the expected total jump count of the minimal process before any exit by
$$
\int_0^T\int_{\mathbb R^m}\sum_n\int_{\mathbb T}|J_t(x;n,\theta)|\,\frac{d\theta}{2\pi}\,dx\,dt
\ \le\ \|\Psi_{\rm in}\|\sum_n\|f_{n,0}\|_{L^2}.
$$
For the inequality use Cauchy–Schwarz in $x,\theta$, Parseval, and $\int_0^T\dot p=1$. The bath evolution preserves every $L^2$ norm in this estimate. In particular the jump count is almost surely finite even when the outgoing angle rate diverges as $p$ tends to one.

The same domination controls the expected length of the continuous pieces by the integral of $\sum_z w_z |u_z v_z|$, where a sum over $z$ includes its angle integral. It also controls the total variation of $\log u_z$ **along the continuous pieces** by the integral of
$$
\sum_z w_z\left(|\partial_t u_z|+|(u_z v_z)\cdot\nabla\log u_z|\right).
$$
These integrals are finite by the oscillator graph bounds and Parseval. For instance the time term is bounded using $2\|\phi_z\|\|H_b\phi_z\|$, and the log-gradient term by $2\sum_j\omega_j\|\partial_j\phi_z\|^2$. The clock weight is deliberately absent from the logarithm. Its known zeros at the pulse endpoints are distinct from nodes of the component wavefunction.

With only finitely many jumps, a path approaching any putative finite exit has a final continuous segment. That segment starts at positive component density almost surely. The length bound gives a finite position limit and the log bound gives a nonzero limiting component density. At an interior time the local flow and the rates then continue, ruling out a finite exit before the readout endpoint. Normalization makes the Born domination equality. At $T$ the limiting sector must be integer, since the angle-sector Born probability tends to zero and the paths have a final sector. Its position has a limit by the length bound. Taking terminal limits gives the joint configuration law $\|U_b(T,0)f_{n,0}(x)\|^2\,dx$ in sector $n$, with the corresponding conditional wavefunction. This proves the guided readout while the bath moves.

## An interaction that changes the number during readout

For two modes take $V(t,x)=\lambda f(t)\cos(kx_1)\cos(kx_2)$, with $f$ a smooth nonnegative pulse during conversion and $k\ne0$. This potential couples both modes. In dimensionless position the oscillator matrix element is
$$
\langle 2,2|\cos(kx_1)\cos(kx_2)|0,0\rangle
=\frac{k^4}{8}e^{-k^2/2}.
$$
The first-order amplitude from vacuum to $|2,2\rangle$ under the bath evolution is proportional to this matrix element times $\lambda\int f(t)e^{i(E_{22}-E_{00})t}\,dt$. A sufficiently short nonnegative pulse makes the integral nonzero. Thus the bath can end with nonzero occupation when the number that was encoded is zero. The meter still reads zero with certainty. This makes explicit which time the delayed record refers to, even in the presence of an interaction.

The result retains the finite-mode regularity assumptions of the phase proof and permits arbitrarily high particle number. It covers smooth bounded interactions during the readout stage, with the bath free Hamiltonian active throughout. It uses the engineered Fourier meter and the number-controlled phase encoder from the companion note. A prescribed interacting field during the encoding pulse remains a separate problem.

The drift-plus-jump construction follows the process-additivity framework of [Dürr et al.](https://arxiv.org/abs/quant-ph/0407116). The two nonexplosion estimates combine the current argument of [Teufel and Tumulka](https://arxiv.org/abs/math-ph/0406030) with Born domination for Bell jumps as in [Georgii and Tumulka](https://arxiv.org/abs/math/0312294). Here the bound is applied to moving bath positions and a meter whose occupied sector changes completely during a finite pulse. No priority claim is made.
