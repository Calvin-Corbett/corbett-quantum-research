# How fast the peak can shrink in driven fixed-radius readout

For the [driven closed-channel selector](selector-driven-closed-channel-deadline.md), the peak can decrease with packet age. At fixed radius $R$, the prescribed resonant sweep still attains the geometric deadline as an infimum if $\kappa_L L^{1/3}\to\infty$. For any neutral detector with classical feedback, $\kappa_L=o(L^{-1/2})$ makes vacuum and occupation asymptotically indistinguishable by the mark. A [local-residence estimate](selector-weak-peak-straight-converse.md) gives the matching cube-root exponent for straight sweeps and trajectories with a limited number of changes of speed. The [moving-window estimate](selector-weak-peak-unrestricted-converse.md) gives the matching cube-root exponent also for unrestricted classical steering.

## Setup and quantitative bound

Use the free spatial Schrödinger bath, fixed $m,R,b$, a fixed smooth normalized velocity amplitude $a(v)$ supported in compact $I\subset(0,b)$, and a fixed deadline $\log\Gamma>\log[b/(b-\sup I)]$. Work with the same prescribed straight sweep and four-dimensional meter as in the driven construction. The occupied multiplier has peak at most $\kappa/R$, the vacuum interaction is zero, and the time-dependent phases are allowed. All constants below may depend on the fixed packet, radius, band and deadline. Write $\kappa=\kappa_L$ and assume $0<\kappa\le\kappa_0$.

There is a choice of well, coupling and detuning at each $\kappa$ with full half-diamond error bounded above by
$$
C\left[L^{-1}+ L^{-1/2}\kappa^{-3/2}
        +L^{-3/2}\kappa^{-7/2}+\kappa^{-1}e^{-c\kappa L}\right].
\tag{1}
$$
The cancellation in the velocity equation is important for the exponent. A separate estimate on the chirp mismatch and the mixed kinetic derivative would cost $L^{-1/2}\kappa^{-5/2}$.

## Weak binding and the tuned detunings

Choose the dimensionless attractive well $W=-c_w\kappa W_0$ for a fixed smooth nonnegative even bump $W_0$ of compact support in $[-1,1]$. Use coupling $\gamma=c_g\kappa$ with a fixed sufficiently small $c_g>0$. Both constants can be chosen to obey the physical peak constraint. The coupling shapes $f_e,f_o$ are fixed and have nonzero parity overlaps on the compact momentum set $J$.

Write $-\mu$ for the unique even bound energy of $-\partial_z^2+W$ and $\beta$ for its normalized positive half-line amplitude. Uniformly as $\kappa\downarrow0$,
$$
\mu\asymp\kappa^2,\qquad \beta(z)\asymp\sqrt\kappa\quad(0\le z\le1).
\tag{2}
$$
The binding scale is the standard one-dimensional weak-well law. See [Simon](https://www.sciencedirect.com/science/article/pii/0003491676900385). For the two-sided scale estimate alone, an exponential half-line trial function of inverse width proportional to $\kappa$ gives energy at most $-c\kappa^2$. Conversely the bound on the pointwise density by $2\|\psi\|_2\|\psi'\|_2$ bounds the well expectation below by $-C\kappa\|\psi'\|_2$ for a normalized state. Inside the well the Neumann solution changes by a relative $O(\kappa)$ over length one by its integral equation. Outside, its tail is $\beta(1)e^{-\sqrt\mu(z-1)}$, so normalization gives the second estimate in (2). The complementary closed-channel gap after shifting by $\mu$ is at least $\mu$.

In parity sector $p$ let $A_p(k)=C^*G_p(k)C$ in the notation of the [closed-channel reduction](selector-driven-closed-channel-deadline.md#setting-both-parity-phases-to-the-same-value). It is supported on $0\le z,z'\le1$. Its first two $k$ derivatives have uniformly bounded operator norms there. Denote the single normalized closed bound vector in that sector by $b_p$, and the projection away from it by $Q_p$. For $j\le2$,
$$
\|\partial_k^j A_p(k)b_p\|=O(\sqrt\kappa),\qquad
|\langle b_p,\partial_k^j A_p(k)b_p\rangle|=O(\kappa).
$$
These are local estimates from (2), since the operator kernels are supported inside the tube.

On $Q_p$, the shifted closed operator with detunings $d_e,d_o$ and perturbation $-\gamma^2 A_p(k)$ has inverse $R_p$ of norm $O(\kappa^{-2})$ for $|d_j|=O(\kappa^3)$. Indeed $\gamma^2=c_g^2\kappa^2$ is a sufficiently small fraction of the unperturbed gap. The equation for the tuned closed vector $b_p+w_p$, with $w_p$ orthogonal to $b_p$, is
$$
w_p=\gamma^2R_p Q_p A_p(k)b_p,\qquad
d_p=\gamma^2\langle b_p,A_p(k)b_p\rangle+
      \gamma^4\langle Q_pA_p(k)b_p,R_p Q_p A_p(k)b_p\rangle.
\tag{3}
$$
The right-hand sides of the detuning equations are $O(\kappa^3)$. Their derivatives in the detunings are $O(\kappa)$, by inserting a second $R_p$ in the second term. Thus the two equations are a contraction on a ball of radius $C\kappa^3$. Differentiating in $k$, or rescaling the unknown detunings by $\kappa^3$ before using the implicit function theorem, gives
$$
|\partial_k^j d_p|=O(\kappa^3),\qquad
\|\partial_k^j w_p\|=O(\sqrt\kappa)\quad (j=0,1,2).
\tag{4}
$$
For example, at fixed detuning each $k$ derivative on the resolvent inserts a factor $\gamma^2 Q_p(\partial_k A_p)Q_p$ between two inverses, so the resolvent and its first two $k$ derivatives are $O(\kappa^{-2})$. With the rescaled detunings, their derivatives also obey this bound. The constant in the estimate for $w_p$ is $O(c_g^2)$ for the chosen well.

## Uniform bounds on the exact transmission profile

Before normalizing the incidence, the open coefficient in each parity is a nonzero multiple of
$$
\gamma\langle r_p,f_p\beta\rangle+O(\gamma c_g^2\sqrt\kappa).
$$
The leading overlap is bounded below in magnitude by $c\sqrt\kappa$ uniformly over $J$, by the support choice for $f_p$. It follows that the open coefficient has magnitude comparable to $\gamma\sqrt\kappa$, with first two momentum derivatives of order at most $\gamma\sqrt\kappa$. The closed wave on the tube has magnitude $O(\sqrt\kappa)$ before normalization. Its first two momentum derivatives obey that bound as well, by (4) and the closed differential equation on the compact tube. For instance the second spatial derivative is bounded in $L^2([0,1])$ using the local bounds on the closed and open components, and the one-dimensional $H^2$ estimate gives the pointwise bounds.

Let $\Psi(k,z)$ be the combined right-incident scattering solution normalized to open incidence one. On the tube the open part and its fixed-order derivatives used below are $O(1)$, and the closed component is $O(1/\kappa)$ with up to two $k$ derivatives and one $z$ derivative. Outside the tube in channel $j$ the closed component is an edge amplitude times $e^{-\alpha_j(k)(|z|-1)}$, where
$$
\alpha_j=\sqrt{\mu+d_j}\asymp\kappa,\qquad
\partial_k\alpha_j,\ \partial_k^2\alpha_j=O(\kappa^2).
$$
The edge amplitudes and their first two momentum derivatives are $O(1/\kappa)$. If $B(k,z)$ denotes the closed part of $\Psi$ without its velocity-carrier phase, this gives the bounds, uniform in $k$,
$$
\begin{split}
\|B\|_{2}+\|B_k\|_{2}+\|B_{kz}\|_{2}
   +\|z B_z\|_{2}&\le C\kappa^{-3/2},\\
\||z|B\|_{2}&\le C\kappa^{-5/2},\\
\|z^2B\|_{2}+\|zB_k\|_2+\|B_{kk}\|_2&\le C\kappa^{-7/2}.
\end{split}
\tag{5}
$$
The norms are in $z$. The same estimates hold using pointwise majorants uniform over $k$. For the weighted slope outside the tube, $B_z$ has an extra factor $\alpha_j=O(\kappa)$, which removes one inverse power of $\kappa$.

## Cancellation in the chirped velocity equation

Use $s=t/L$, $S=1+s$, $\epsilon=R/L$, $z=(Sv-bs)/\epsilon$, and $k=mR(b-v)$ as before. Use the drive with center momentum $k_c=mRb/S$. In the velocity representation the comparison state is $a(v)e^{ikz}\Psi(k,z)$. Terms with two fast derivatives cancel against the stationary scattering equation. For the closed component write $U=a e^{ikz}B$. The remaining scaled residual there consists of
$$
\frac{1}{mRS}\partial_v\partial_zU+
\frac{1}{2mLS^2}\partial_v^2U
-\frac{L}{2mR^2}\bigl(\Delta(k_c)-\Delta(k)\bigr)U ,
$$
where the derivatives in $v$ keep $z$ fixed. The slow $s$ derivative at fixed $v,z$ is zero. The first term contains $(kz/S)U$, from the $k$ derivative of the carrier multiplying $ikB$ in $\partial_zU$. The offset is $\Delta_j(k)=k^2+\mu+d_j(k)$. Extend $d_j$ smoothly with the bounds (4). Since $k_c-k=mR\epsilon z/S$,
$$
\frac{L}{2mR^2}\bigl(\Delta_j(k_c)-\Delta_j(k)\bigr)
 =\frac{kz}{S}+O\bigl(z^2/L+\kappa^3|z|\bigr).
$$
The two $kz/S$ terms cancel. What remains from the mixed derivative involves $B,B_z,B_k,B_{kz}$ and $zB_z$, with fixed bounded coefficients from $a$. The terms still containing $z^2$ come with $L^{-1}$.

At each $s$, integrating in $v$ gives a factor of order $L^{-1/2}$ in norm for the localized parts by the change of variables to $z$. The estimates (5) now give residual $O(L^{-1/2}\kappa^{-3/2}+L^{-3/2}\kappa^{-7/2})$, uniformly over the fixed scaled interval. The open component adds $O(L^{-1/2}+L^{-1})$. The freely evolved packet contributes chirp error $O(L^{-1})$. The closed components at the initial and final times have norm $O(\kappa^{-1}e^{-c\kappa L})$, because the straight sweep starts and ends a fixed velocity margin outside the band. Duhamel and the exact vacuum evolution give (1), including arbitrary input references. In particular all terms vanish if $\kappa_L L^{1/3}\to\infty$. Smooth approximation gives the same sufficient limit for each fixed $L^2$ seed on the band, without the displayed rate.

## A necessary scale for any feedback tree

For the lower bound keep the vacuum evolution and run a comparison which applies that same apparatus evolution on occupation, turning off the position-dependent difference. The occupied packet in this comparison stays exactly free, tensored with the vacuum apparatus state on each history. On any detector tube of fixed radius its squared spatial norm is at most $C R/L$, by the free dispersive bound for the smooth seed. Branch probability weights sum to one. The norm of the controlled generator difference on this comparison state, summed in the orthogonal record space, is therefore at most $C(\kappa/R)\sqrt{R/L}$ at every time. This holds for both the balanced and stationary vacuum conventions and makes no use of the path geometry.

Duhamel on the common laboratory clock, with identical record operations, bounds the final vector discrepancy by $C\kappa\sqrt{L/R}$. In the comparison the apparatus label laws are identical on occupation and vacuum. Thus the actual false-positive and miss probabilities satisfy $\alpha+\beta\ge1-C\kappa\sqrt{L/R}$. The full half-diamond error is at least half that sum. In particular for fixed $R$ and $\kappa=o(L^{-1/2})$ the asymptotic worst-case label error is at least $1/2$. Fixed nonsmooth seeds have the same impossibility in that regime by smooth approximation.

The analytic upper and lower estimates address different sides of the peak scale. A standalone coupled-channel shooting check at five decreasing well strengths confirmed the quadratic binding scale, cubic detunings and inverse-linear closed edge amplitudes. The ten scattering cases, across two momenta, had transmission-phase and reflection errors below $1.2\times10^{-9}$. The age-dependent error bound follows from the propagation estimate above.
