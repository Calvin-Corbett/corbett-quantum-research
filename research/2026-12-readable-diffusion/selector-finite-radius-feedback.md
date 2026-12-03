# The continuum feedback threshold for a finite-radius Schrödinger detector

For a free spatial Schrödinger bath, the [neutral-meter deadline](selector-feedback-neutral-deadline.md) survives at finite detector radius in a large-age limit. The ray comparison is uniform over finite feedback trees whose size may grow with the packet age. In this radius regime the converse allows grazing, waiting and reversals, since it uses the actual finite-width contact and its integrated time budget.

## Microscopic model and result

The occupied sector is $L^2(\mathbb R,dx)$ with free Hamiltonian $H_0=-\partial_x^2/(2m)$ and the other sector is vacuum. At time zero the occupied codeword is $e^{-iLH_0}w$, where $L$ is the packet age and $w$ is a fixed normalized seed. Its velocity wavefunction is $a(v)=\sqrt m\,\widehat w(mv)$ for the unitary Fourier transform. Assume $|a|^2=f$ is supported on a compact interval or finite union of intervals $I\subset(0,b)$, with $f>0$ almost everywhere on $I$. The target delivers the vacuum or occupation mark and returns the corresponding freely evolved codeword, with arbitrary input references included in the error test.

Fix $\Gamma>1$. Each history has the same maximum observation time $(\Gamma-1)L$. Each detector path starts at the origin and has physical speed at most $b$. It may be chosen by intermediate records from a neutral meter in a finite classical tree. Record operations act only on that meter, independently of bath position. Conditional on a history $h$, the interaction is a bounded Hermitian multiplier $D_{1,h}(t,x)$ on occupation and is $D_{0,h}(t)$ on vacuum. Both have norm at most $\kappa/R_L$, and $D_{1,h}=D_{0,h}$ outside distance $R_L$ from the detector center. Assume a spatial Lipschitz bound $C/R_L^2$ on $D_{1,h}$ with one finite constant $C$ for the protocol family. These bounds apply to every history. The paths and the tree can change with $L$.

Suppose $R_L/L\to0$ and $L^{3/2}/R_L^2\to0$. For example, $R_L=L^\alpha$ works for $3/4<\alpha<1$. In the balanced case put $g=4\kappa$, and when $D_{0,h}=0$ put $g=2\kappa$. For $g>0$ the sharp infimum of the log-age deadline for vanishing full half-diamond error is
$$
T_*(g)=\int_0^{\sup I}\max\left\{\frac1{b-v},\frac{\pi}{2g}\mathbf 1_I(v)\right\}dv.
$$
The converse holds at every fixed $\log\Gamma<T_*(g)$. The existing smooth prescribed construction achieves vanishing error for $\log\Gamma>T_*(g)$, with the same radius assumptions. The result concerns classical feedback and a position-diagonal neutral interaction in a free spatial bath.

## Uniform comparison in velocity coordinates

Write $\tau=L+t$. On the occupied sector use the unitary change of coordinates and quadratic phase $J_\tau$ given by
$$
(J_\tau y)(x)=(i\tau)^{-1/2}e^{imx^2/(2\tau)}y(x/\tau).
$$
Differentiating the phase and scale gives, in these coordinates, the exact equation
$$
i\partial_t y=-\frac{1}{2m\tau^2}\partial_v^2 y + D_{1,h}(t,\tau v)y .
$$
The free kernel gives $J_\tau^*e^{-i\tau H_0}w=\sqrt m\,\widehat{e^{imx^2/(2\tau)}w}(mv)$. This tends to $a$ in norm uniformly for $\tau\ge L$. If $Xw\in L^2$ the difference is bounded by $C_m L^{-1/2}\|Xw\|$, by the inequality $|e^{i\theta}-1|\le 2\sqrt{|\theta|}$.

Purify the record operations. On a common laboratory clock, place the active histories in orthogonal sectors. Between record times the potential is the block diagonal multiplier $D(t,v)$ with active blocks $D_{1,h}(t,\tau v)$. Its spatial Lipschitz constant in $v$ is at most $\lambda(t)=C\tau/R_L^2$, independent of the number of histories. At each record time the common apparatus isometry acts on those sectors and leaves the coordinate $v$ alone. Terminal histories may wait with the interaction switched off.

The ray comparison drops the kinetic term in the transformed equation, uses the same record isometries and begins with $a$ times the initial meter state. Let $y_{\rm r}$ be this comparison state, with its record sectors retained. For $a\in H^1$ the differentiated ray equation gives
$$
\|\partial_v y_{\rm r}(t)\|_2
 \le \|\partial_v a\|_2+\int_0^t\lambda(s)\,ds
 \le \|\partial_v a\|_2+C_\Gamma L^2/R_L^2 .
$$
This follows by variation of constants with common isometries, which preserve the derivative norm at a split. The norm of the forcing term from differentiating $D$ is bounded by $\lambda(s)\|y_{\rm r}(s)\|_2=\lambda(s)$.

Let $S_\delta$ convolve in $v$ with a smooth compactly supported probability kernel of width $\delta$. Use $S_\delta y_{\rm r}$ as a candidate for the exact transformed evolution. This candidate has the operator residual from $[S_\delta,D]y_{\rm r}$ and the kinetic term applied to $S_\delta y_{\rm r}$. The first has norm at most $C\delta\lambda(t)$. The second has norm at most $C_m(\delta\tau^2)^{-1}\|\partial_v y_{\rm r}(t)\|_2$, since one derivative can act on the convolution kernel. The mollification error at either endpoint is at most $C\delta\|\partial_v y_{\rm r}\|_2$ there. At every record split $S_\delta$ commutes with the apparatus isometry. Duhamel's estimate therefore sums the residual in laboratory time without a factor for the number of branches or splits.

Using $\delta=L^{-1/2}$ gives, for $Xw\in L^2$, a bound on the comparison of dilations on the input code of order
$$
C_{m,\Gamma}\left[L^{-1/2}\|Xw\|+\frac{L^{3/2}}{R_L^2}\right],
$$
where the constant also depends on the common Lipschitz bound. Vacuum dynamics agree exactly. The free codeword in the ideal channel differs from $J_\tau a$ by at most $C_m L^{-1/2}\|Xw\|$. Expanding the difference of the two dilated density matrices and tracing out the apparatus bounds the half-diamond error by the dilation difference, also for a reference. Thus the physical full error and the ray full error have a difference tending to zero uniformly over the trees. For any fixed $w\in L^2$, approximate by seeds with $Xw\in L^2$ in this comparison. Isometry and ideal-channel continuity bound the additional norm error by a constant times the seed approximation error, uniformly in $L$. This gives the same uniform convergence without a rate for general fixed seeds.

## Finite-width contact keeps the time budget

Define the contact density for an entire padded history by
$$
\ell_{h,L}(v)=\frac1{2R_L}\int_0^{(\Gamma-1)L}
 \mathbf 1_{\{|(L+t)v-x_h(t)|\le R_L\}}\,dt,
\qquad
Z_h=\sup_t\frac{x_h(t)}{L+t}.
$$
The actual integrated norm of the difference between the ray and vacuum generators, on any time segment, is bounded by $g$ times this contact restricted to that segment. Direct integration over velocity gives
$$
\int_{\mathbb R}\ell_{h,L}(v)\,dv
=\int_0^{(\Gamma-1)L}\frac{dt}{L+t}=\log\Gamma .
$$
Write $\rho_L=R_L/L$. A ray $v>Z_h+\rho_L$ has no contact along the history. For $\rho_L<v<Z_h-\rho_L$ the relative position $x_h(t)-(L+t)v$ starts below $-R_L$ and eventually exceeds $R_L$. Its upward speed is at most $b-v$. On a continuous crossing of the tube the time inside is at least $2R_L/(b-v)$. Thus $\ell_{h,L}(v)\ge 1/(b-v)$ on that interior range. Neither statement requires a lower bound on the crossing speed.

## Applying the angular bound

For the ray comparison denote its full error by $\Delta_{\rm r}$. Apply the [stopped-tree angular inequality](selector-feedback-neutral-deadline.md#angular-contact-with-a-stopped-record-tree) using contact $g\ell_{h,L}(v)$. Its proof uses a segmentwise generator bound, which this density supplies directly. The same occupied return test gives a common history law $\bar P=(P_0+P_{\rm occ})/2$ and its mean contact $r_L(v)$. For any $K>0$, with $c=\pi/2$ and $a_K=c/[g(1+c/K)]$, the resulting lower bound is
$$
r_L(v)\ge a_K-a_K B_v-\frac K{2g}d_v\quad(v\in I),\qquad
\int B_v\,d\mu\le2\sqrt{\Delta_{\rm r}},\quad
\int d_v\,d\mu\le\sqrt{2\Delta_{\rm r}},
$$
where $B_v$ is the mark-probability overlap and $d_v$ is the total-variation difference of the ray and occupied history laws.

Fix $0<z<\sup I$. Histories with $Z_h<z$ miss all velocities above $z+\rho_L$. Repeating the vacuum and occupied history estimate with $p_{z,L}=\mu(I\cap(z+\rho_L,\infty))$ bounds the probability of these histories under $\bar P$ by
$$
\epsilon_{z,L}=\Delta_{\rm r}+
   \frac{\Delta_{\rm r}}{p_{z,L}}
   +\frac{\sqrt{2\Delta_{\rm r}}}{2p_{z,L}} .
$$
On $\rho_L<v<z-\rho_L$ the mean geometric exposure is therefore at least $(1-\epsilon_{z,L})/(b-v)$. These estimates have no dependence on the time spent grazing a ray.

To see the sharp threshold without assuming a positive lower bound for $f$, fix $\eta>0$ and use the angular estimate on $I_\eta=\{v\in I:f(v)\ge\eta\}$. Its integrated error terms in Lebesgue measure are at most $(2a_K\sqrt{\Delta_{\rm r}}+(K/2g)\sqrt{2\Delta_{\rm r}})/\eta$. On the rest use the geometric estimate. If the physical error tends to zero, then $\Delta_{\rm r}\to0$ by the comparison, and the geometric probability error tends to zero at fixed $z$ because $p_{z,L}$ stays positive. Integrating the maximum of the two exposure bounds and using $\int r_L\le\log\Gamma$ gives
$$
\log\Gamma\ge\int_0^z\max\left\{\frac1{b-v},a_K\mathbf 1_{I_\eta}(v)\right\}dv
$$
in the large-age limit. Send $\eta\downarrow0$, $K\to\infty$ and $z\uparrow\sup I$ to obtain $T_*(g)$. The [monotone calibrated potential](selector-neutral-sweep-optimization.md#a-monotone-schedule-and-exact-ray-calibration) satisfies the microscopic Lipschitz condition for a suitable fixed $C$ with strict time slack and attains the upper side.

A standalone split-step check used three intermediate qubit measurements and conditional detector motion. The dilation difference between the kinetic and ray evolutions was about $0.2344$ at age 128 and $0.00378$ at age 8,192, with the same scaled path rules and $R_L=L^{0.84}$. Doubling the time resolution changed these numbers by at most $3.7\times10^{-8}$. A separate check of 36 piecewise linear paths with turns verified the finite-width integral and crossing bounds to numerical grid accuracy. These are checks of the comparison, with the threshold and uniformity established by the analytic argument.

The transport estimate gives a sufficient radius regime. The converse for smaller radii, lattice dispersion and controls with coherent excitation storage remains open here.
