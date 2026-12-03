# Late readout with an arbitrarily long observation window

In the free lattice walk and on the free spatial line, waiting longer does not improve the ballistic limiting readout error when the detector stays in a fixed region during each run and its total action is subexponential in the packet's age. The part of the packet traveling outward faster than the detector's radius divided by the packet age admits an exponentially protected approximation. This extends the [short-window marked-instrument limit](selector-ballistic-instrument.md#the-ballistic-limit-and-the-fourth-power-radius-law) to arbitrarily long observation windows in both free models.

## The limit

Let a normalized one-particle state $w$ evolve freely for time $L=t_0$ before the detector arrives, so the two input codewords at arrival are vacuum and $u_L=e^{-iH_0L}w$. The detector occupies $S_R=[-R,R]$ during the entire observation window. It has the [excitation-preserving local apparatus and control model](selector-late-continuum-readout.md) with total residual action at most $A_L$ and any finite duration $T_L>0$. The desired marked operation returns vacuum or the freely evolved occupied branch at delivery, with the same arbitrary reference as the input.

Use $E(k)=2g\cos k$ on the lattice or $E(k)=k^2/(2m)$ on the spatial line, and let $v_g(k)=E'(k)$. All probability statements below use the normalized momentum law of $w$. If $R/L\to v\ge0$, write
$$
q_v=\Pr_w\{|v_g(k)|>v\}.
$$
Assume $A_L>\pi$ and $\log(1+A_L)=o(L)$. There is no upper growth condition on $T_L$. Then the infimum equal-prior label error tends to $q_v/2$. The infimum half-diamond error of the full marked instrument tends to $\mathcal F(q_v)$, where $\mathcal F$ is the [exact static optimization](selector-ballistic-instrument.md#the-exact-static-optimization). In particular the arriving site-zero excitation on the lattice keeps the arcsine radius law at any observation duration. For a Gaussian on the line, $q_v$ is the corresponding Gaussian momentum tail at threshold $mv$.

## A mode with exponentially small later overlap with the detector

Fix $v_*>v$ and a positive velocity margin $d_v$. For all sufficiently large $L$, the detector fits in $[-v_*L,v_*L]$. Select compact momentum windows $I_+$ and $I_-$ on which $v_g(k)\ge v_*+2d_v$ or $v_g(k)\le-v_*-2d_v$, respectively. They may be finite unions of intervals. Set $f=\widehat w\,\mathbf1_{I_+\cup I_-}$, and convolve $f$ with the normalized Gaussian of variance $1/L$ in momentum, using its periodic version on the lattice. Call the smoothed result $f_L$. It tends to $f$ in momentum $L^2$. For windows of positive weight, define the normalized bath mode
$$
o_L=e^{-iH_0L}\frac{\mathcal{F}^{-1}_{k\to x}f_L}{\|f_L\|}.
$$
Here $\mathcal{F}^{-1}_{k\to x}$ denotes the inverse Fourier transform. Its overlap with the occupied codeword satisfies
$$
|\langle o_L,u_L\rangle|^2\longrightarrow
 \Pr_w\{k\in I_+\cup I_-\}.
$$
For each such choice of windows we show
$$
\sup_{t\ge0}\|P_{S_R}e^{-iH_0t}o_L\|
 \le C\sqrt{1+R}\,e^{-\kappa L}
$$
with constants $C,\kappa>0$ independent of $t,T_L$ and $L$ for large $L$.

### Infinite lattice

For a positive window, the smoothed mode is a superposition of periodic Gaussian components with centers $k_0\in I_+$. Write
$$
G_L(k)=\sqrt{\frac L{2\pi}}\sum_{n\in\mathbb Z}
  e^{-L(k+2\pi n)^2/2},\qquad
J(x,\tau;k_0)=\int_{-\pi}^\pi
  G_L(k-k_0)e^{ikx-i\tau E(k)}\,\frac{dk}{2\pi},
$$
where $\tau=L+t\ge L$. The kernel is entire and periodic. For an integer $|x|\le R$, shift the contour to $k-ih$ with $h=aL/\tau$ for a fixed sufficiently small $a>0$. The vertical sides cancel by periodicity. The magnitudes of the Gaussian and propagation factors are bounded by
$$
|G_L(k-ih-k_0)|\le e^{Lh^2/2}G_L(k-k_0),\qquad
|e^{i(k-ih)x-i\tau E(k-ih)}|
 =e^{hx-\tau v_g(k)\sinh h}.
$$
On the set where $v_g(k)\ge v_*+d_v$, the second factor is at most $e^{-a d_v L}$. As $h\le a$, the Gaussian correction is absorbed by choosing $a\le d_v$. On the complement the centers in $I_+$ are a positive torus distance $d_k$ away, uniformly in $k_0$. The Gaussian mass on this complement is bounded by a constant times $e^{-L d_k^2/4}$. With $a\le1$, the propagation exponent there is bounded by $aL(v_*+2|g|\sinh1)$, and the additional Gaussian exponent is at most $a^2 L/2$. Choose $a$ small enough for the mass decay to dominate both. This proves $|J(x,\tau;k_0)|\le C e^{-\kappa L}$ for $\tau\ge L$. The negative window uses the opposite shift. Integrating against the windowed $\widehat w$, which is integrable on these compact windows, and summing squared site amplitudes proves the claimed norm bound.

The shift shrinks as $\tau$ grows, so the estimate controls a detector allowed to wait arbitrarily long. The relevant directional condition concerns the chosen component of the packet, including velocities within the walk's ordinary propagation range. For the lattice velocity distribution see [Konno](https://arxiv.org/abs/quant-ph/0408140) and [Gottlieb](https://arxiv.org/abs/quant-ph/0409042).

### Free spatial line

Each smoothed component comes from $G_L(k-k_0)=\sqrt{L/(2\pi)}e^{-L(k-k_0)^2/2}$. Its inverse Fourier transform after time $\tau$ is a Gaussian packet centered at $(k_0/m)\tau$. Direct Gaussian integration gives the magnitude
$$
\frac{1}{\sqrt{2\pi}}\left(1+\frac{\tau^2}{m^2L^2}\right)^{-1/4}
 \exp\left[-\frac{L(x-(k_0/m)\tau)^2}{2(L^2+\tau^2/m^2)}\right].
$$
On either signed window and for $|x|\le v_*L$, $\tau\ge L$, the distance from the center is at least $d_v\tau$. The exponent is therefore at most $-\kappa L$ for fixed $\kappa>0$. Integrating over the centers and then taking the norm over $[-R,R]$ proves the same bound. For the free Gaussian evolution used here see [Robinett, Doncheski and Bassett](https://arxiv.org/abs/quant-ph/0502097).

## Comparing the live detector to an operation leaving this mode alone

In the interaction picture the local residual generator is $D_I(t)=U_0(t)^*D(t)U_0(t)$. Let $P_o$ project onto $o_L$ with neutral apparatus, and let it vanish on vacuum and on the sector with the excitation stored in the apparatus. Replace $D_I(t)$ by $(I-P_o)D_I(t)(I-P_o)$. The norm difference of the two generators is at most $2\|D_I(t)P_o\|$. By locality of $D(t)$ this is at most
$$
2\|D(t)\|\|P_{S_R}e^{-iH_0t}o_L\|.
$$
Integrating gives a unitary operator-norm comparison error at most $2 A_L C\sqrt{1+R}e^{-\kappa L}$. The same estimate controls half the diamond distance of the marked maps after apparatus readout, including references. It vanishes for subexponential action, uniformly in observation length.

The comparison generator acts as zero when the excitation is in $o_L$. On the complement it defines a local operation in the abstract split into the untouched mode $o_L$ and all remaining bath modes plus the apparatus. The input occupied state decomposes into its $o_L$ component and a normalized orthogonal component. Thus the comparison is exactly of the form entering the static bounds with exterior weight $q_L=|\langle o_L,u_L\rangle|^2$. The label lower bound is $q_L/2$ and the full marked lower bound is $\mathcal F(q_L)$. Taking the large-age limit and then exhausting the velocities with $|v_g|>v$ gives the claimed lower bounds. The velocity distribution has no atoms at these thresholds for the stated dispersions and normalizable $w$, and $\mathcal F$ is continuous.

This argument also gives an action consequence. To obtain a fixed improvement below either limiting error at a radius with nonzero inaccessible weight, pick fixed outgoing windows whose static bound still exceeds that target. The comparison then requires at least order $e^{\kappa L}/\sqrt{1+R}$ total control action, with $\kappa>0$ determined by those windows. Larger wait times alone do not supply that action.

## Matching upper bounds at arrival

On the lattice, use the [controlled local phase pulse](selector-ballistic-instrument.md#achieving-the-static-comparison-while-the-bath-moves) on the normalized packet restriction to $[-R+1,R-1]$. It implements the desired static operation followed by free propagation to the end of the window. The restricted weight tends to $\Pr_w\{|v_g|\le v\}$ by the lattice weak limit. A positive pulse duration can be chosen inside any $T_L>0$, with total action less than $A_L$ when $A_L>\pi$.

On the spatial line up to a vanishing norm error choose a normalized smooth mode $a_L$ compactly supported in $(-R,R)$ from the restricted packet. Its squared overlap with $u_L$ tends to $\Pr_w\{|k|/m\le v\}$. For this spatial weak limit the Heisenberg relation $X(L)/L=X/L+P/m$ gives convergence of characteristic functions by the Weyl relation, first on Schwartz functions and then for all $L^2$ states. The local controlled phase now uses the projector $|a_L\rangle\langle a_L|$. Since $a_L$ is smooth and compactly supported, both $H_0|a_L\rangle\langle a_L|$ and its adjoint extend to bounded operators supported within the detector region. The conjugated free Hamiltonian thus differs by bounded local terms of norm at most $4\|H_0a_L\|$. The pulse action is at most $\pi+4\tau\|H_0a_L\|$ for duration $\tau$, and $\tau$ can be chosen to fit the window and the available action. This upper bound assumes arbitrary bounded controls supported in the interval, including such finite-rank spatial controls, and imposes no independent peak-strength cap. At limiting radius zero a symmetric random mark supplies the corresponding upper bound. These constructions give the upper limits for both costs.

Standalone Fourier calculations sampled the protected lattice mode up to twelve packet ages and checked the real-line Gaussian kernel against quadrature at 18 parameter choices. The maximum continuum discrepancy was below $9\times10^{-12}$. The analytic estimates give the uniform-in-time assertion, including windows beyond the sampled durations. Interacting or reflecting backgrounds, moving detector regions and separate peak caps remain outside this free, fixed-region result.

The [driven-bath extension](selector-driven-scattering-readout.md) treats a persistent localized interaction during the readout. It also gives the modified velocity tail for a packet prepared by scattering from a single lattice impurity.

The [moving-detector construction](selector-moving-detector-readout.md) gives matching classical and full-instrument limits for a prescribed moving region. Its coherent meter accesses the velocity interval swept by the trajectory.
