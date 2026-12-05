# Weak time-modulated readout at the fixed-radius geometric deadline

At any fixed positive radius, a smooth time-modulated neutral detector can reach the geometric readout deadline at any fixed positive peak. The drive couples the packet to two confined auxiliary meter states. Tuning one resonance in each spatial parity makes the two parity phases equal, so the occupied packet transmits with phase $-1$ and with zero reflection. A second meter arm transmits with phase $+1$ and records the occupation coherently.

## Model and result

Use the free Schrödinger line of mass $m$, detector speed cap $b$, fixed radius $R>0$, and an occupied seed with velocity profile $a(v)=\sqrt m\,\widehat w(mv)$ supported on a compact band or finite union $I\subset(0,b)$. Take $v_+$ to be its essential upper velocity. The neutral position-diagonal multiplier on occupation is supported within the tube, has peak norm at most $\kappa/R$, and has the smooth spatial bounds of the [finite-radius model](selector-finite-radius-feedback.md#microscopic-model-and-result). Its time modulation is allowed. The vacuum generator is zero.

For every $\kappa>0$, the sharp infimum of the log-age deadline for vanishing full marked half-diamond error is
$$
T_{\rm geom}=\log\frac{b}{b-v_+}.
$$
The construction uses a prescribed straight path and a four-dimensional meter. Its final mark and returned packet are correct on the full two-dimensional input code, including references. The geometric lower bound already proved for the [fixed-radius detector](selector-resonant-fixed-radius-deadline.md#the-geometric-deadline-is-necessary) permits record-conditioned steering. The theorem holds for fixed peak as $L\to\infty$. Its convergence estimates depend on the resonance widths and therefore on the chosen peak. A diagonal choice of sufficiently late packet ages for successively smaller fixed peaks also gives a sequence of peak coefficients tending to zero, without a decay rate.

## A pair of arbitrarily weak closed-channel resonances

In the dimensionless transverse coordinate $z=(x-bt)/R$, write the scattering energy as $k^2$ where $k=mR(b-v)>0$. Let $J$ be a compact positive momentum interval containing the occupied momenta. Use an inert open meter state, an active open state, and two auxiliary states $e,o$. The active three-state scattering equation at fixed $k$ is
$$
-\Psi''+
\left[
\begin{pmatrix}
0&\gamma f_e(z)&\gamma f_o(z)\\
\gamma f_e(z)&W(z)&0\\
\gamma f_o(z)&0&W(z)
\end{pmatrix}
+\operatorname{diag}(0,\Delta_e,\Delta_o)
\right]\Psi=k^2\Psi .
\tag{1}
$$
Here $W\le0$ is a nonzero smooth even well supported inside $[-1,1]$. Its strength may be arbitrarily small. Take $f_e$ real, even and smooth, and $f_o$ real, odd and smooth, supported in the same tube. The constant offsets $\Delta_j$ are above $k^2$, so only the active state propagates outside the tube. They will arise from the physical modulation rather than from the peak-limited multiplier. The closed-channel elimination below is the usual projection mechanism for a Feshbach resonance. See [Feshbach's original formulation](https://www.sciencedirect.com/science/article/pii/0003491658900071) and [the lattice example of resonant Feshbach scattering](https://arxiv.org/abs/0705.3754).

On the positive half-line $B=-\partial_z^2+W$ with Neumann boundary has a unique negative eigenvalue $E_b$. With Dirichlet boundary it has no negative spectrum for a sufficiently weak well. For the latter assertion, use $|u(z)|^2\le z\|u'\|_2^2$ and $\int_0^1 z|W(z)|\,dz<1$. The Neumann form has a negative trial value from a broad nearly constant trial function, since the potential integral dominates its kinetic cost. The Dirichlet form is a codimension-one restriction of the Neumann form, so there is at most one negative eigenvalue. Let $\beta$ be the positive normalized Neumann bound state.

Equation (1) commutes with the combined parity operation which reflects $z$ and changes the sign of the $o$ component. In the even sector the open and $e$ states have Neumann boundary at zero and the $o$ state has Dirichlet boundary. In the odd sector the open and $e$ states have Dirichlet boundary and the $o$ state has Neumann boundary. Each sector has exactly one closed-channel bound state at zero shifted energy when
$$
\Delta_j=k^2-E_b+d_j,\qquad d_j=0,\quad j=e,o .
$$
The rest of its closed spectrum is separated from zero by $|E_b|$. In particular there is just one nearby detuning to tune in each sector.

## Setting both parity phases to the same value

On $0\le z\le1$ impose the regular free boundary at zero on the open component. At one, match its boundary data to a multiple of $h_p(z)$, with $h_e(z)=\sin(kz)$ in the even sector and $h_o(z)=\cos(kz)$ in the odd sector. These are in quadrature with the corresponding regular free waves $r_e(z)=\cos(kz)$ and $r_o(z)=\sin(kz)$. The finite-interval Green operator $G_p(k)$ for $-\partial_z^2-k^2$ with these two boundary conditions is real and smooth in $k$. Its kernel is $-r_p(\min(z,z'))h_p(\max(z,z'))/\mathcal W(r_p,h_p)$, with Wronskian $\pm k$. In particular the boundary condition at one can be imposed by a Wronskian even at a zero of $h_p(1)$.

For closed amplitudes $c_e,c_o$ write $C c=f_ec_e+f_oc_o$ restricted to $[0,1]$. Eliminating the open component gives $u=-\gamma G_p(k) Cc$. Put $B_p$ for the direct sum of the two closed operators with the boundary conditions of sector $p$. The remaining equation is
$$
\bigl[B_p-E_b+\operatorname{diag}(d_e,d_o)
      -\gamma^2 C^*G_p(k)C\bigr]c=0 .
\tag{2}
$$
Split off the single normalized closed bound state in this sector. Its orthogonal complement is invertible for sufficiently small detunings and $\gamma$, by the fixed gap $|E_b|$. Eliminating that complement gives a real scalar condition $F_p(d_e,d_o,k,\gamma)=0$ with
$$
F_e(d_e,d_o,k,0)=d_e,\qquad F_o(d_e,d_o,k,0)=d_o.
$$
The two-condition Jacobian in $(d_e,d_o)$ is the identity at $\gamma=0$. The implicit function theorem gives smooth simultaneous detunings $d_e(k),d_o(k)=O(\gamma^2)$, with $\Delta_j-k^2>0$ for small fixed $\gamma$. Compactness of $J$ and local uniqueness give the same smooth branch throughout $J$.

These solutions have nonzero open coefficient. With the closed bound state normalized to one in (2), the other closed amplitudes change by $O(\gamma^2)$ in norm. The coefficient of the outgoing real standing wave $h_p$ on the right therefore has leading term proportional to
$$
\gamma\int_0^1 r_p(z) f_p(z)\beta(z)\,dz .
$$
Choose the positive-side support of $f_p$ sufficiently close to zero, away from zero itself, so that $r_p$ is strictly positive there for all $k\in J$. Take $f_p$ nonnegative and nonzero on that side. Its parity extension then gives a nonvanishing leading term uniformly on $J$.

The regular even standing wave has changed from cosine to sine. The regular odd wave has changed from sine to cosine. Both changes multiply the corresponding free parity scattering eigenvalue by $-1$. With the outgoing directions ordered so that free propagation is the identity, the active channel thus has transmission $-1$ and reflection zero. Its auxiliary amplitudes are evanescent on both sides. This conclusion uses both tuned resonances. Tuning only one of the two parity phases would leave a reflected wave.

## Realizing the offsets by a prescribed time modulation

Let $M_\gamma(z)$ be the compact matrix in (1), with a zero row and column for the inert state. Choose the well and then $\gamma$ small enough that $\sup_z\|M_\gamma(z)\|\le2mR\kappa$. This is possible for any $\kappa>0$. Keep these choices fixed as the packet age grows. Follow $x_c(t)=bt$, and write $s=t/L$, $S=1+s$, $k_c(s)=mRb/S$. This is the relative momentum of the free ray through the detector center at that time.

Extend the two tuned offsets smoothly outside $J$ and define the diagonal meter unitary $G(t)$ to be the identity on the open states, with entries
$$
G_j(t)=\exp\left(i\int_0^t \frac{\Delta_j(k_c(u/L))}{2mR^2}\,du\right)
\quad(j=e,o).
$$
Use the physical occupied-sector multiplier
$$
D_1(t,x)=\frac{1}{2mR^2}G(t)M_\gamma((x-bt)/R)G(t)^\dagger .
\tag{3}
$$
Its norm is at most $\kappa/R$ and its spatial derivatives have the prescribed scaling. The diagonal phases in $G$ do not add any term to the physical interaction norm. Passing to the rotating frame produces the desired offsets $\Delta_j(k_c(s))/(2mR^2)$. The vacuum state and both open meter states are fixed by this change of frame.

## Returning the full packet

In the [quadratic-phase velocity transform](selector-finite-radius-feedback.md#uniform-comparison-in-velocity-coordinates), put $\epsilon=R/L$ and $z=(Sv-bs)/\epsilon$. For a smooth velocity amplitude use as a comparison state $a(v)F(k,z)$ in the active meter arm, where $k=mR(b-v)$ and $F(k,z)=e^{ikz}\Psi(k,z)$ is the right-incident solution of (1) with the tuned offsets at $k$. The open component of $F$ is one ahead of the tube and $-1$ behind it. The other components and their derivatives decay exponentially outside the tube, uniformly in $k\in J$, up to polynomial factors in $|z|$ for momentum derivatives. This follows from the fixed positive closed thresholds, smooth tuning and normalization by the nonzero open coefficient.

The terms with fast $z$ derivatives in the scaled velocity equation cancel by the stationary scattering equation. There is a mismatch from using $k_c(s)$ rather than $k$ in the auxiliary offsets. It acts only on the closed components. The exact identity $k-k_c(s)=-mR\epsilon z/S$ makes the mismatch bounded by $C\epsilon |z|$ before multiplying by the scaled Hamiltonian coefficient $L/(2mR^2)$. Consequently its $L^2(dv)$ residual is $O(L^{-1/2})$ for fixed $R$, from exponential localization and the velocity width of order $R/L$. The mixed slow-velocity and transverse derivative gives the same order. The slow second velocity derivative contributes $O(L^{-1})$. The inert arm evolves freely. The endpoint chirp errors for smooth seeds are $O(L^{-1})$, and the evanescent tails at the endpoints of a complete sweep are exponentially small. These estimates and Duhamel give vanishing isometry error. Density extends the limit to fixed $L^2$ seeds with the same velocity support.

Prepare the meter in an equal superposition of the inert and active open states. After complete crossings the occupied packet has the opposite relative sign, while a vacuum input leaves the meter in its initial state. Reading these orthogonal superpositions realizes the full marked instrument. Every fixed $\log\Gamma>T_{\rm geom}$ permits complete encounters at large age. The geometric lower bound then proves the infimum.

This construction explains the role of stationarity in the [local peak bound](selector-stationary-scattering-peak.md). Time-dependent phases allow closed channels at a detuning set by the incoming energy, even when the physical multiplier norm is arbitrarily small. The [shrinking-peak estimates](selector-driven-shrinking-peak.md) quantify the regime of vanishing coupling, with $\kappa_L L^{1/3}\to\infty$ sufficient and $\kappa_L=o(L^{-1/2})$ impossible. The effect of restrictions on the required drive frequencies remains open.

Standalone shooting checks tuned both parity conditions at three momenta and three well and coupling strengths. The smallest well and coupling coefficients tested were $0.020$ and $0.004$ in (1). After imposing decay in both closed channels, the maximum error in the open transmission amplitude $-1$ or reflection amplitude zero was $2.96\times10^{-9}$.
