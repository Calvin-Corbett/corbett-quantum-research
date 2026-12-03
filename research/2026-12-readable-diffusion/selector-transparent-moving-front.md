# A transparent moving detector at fixed radius

A prescribed detector can achieve vanishing full quantum readout error in a free spatial Schrödinger bath at a fixed, sufficiently large radius. At any deadline strictly above the existing ray threshold, a correction to the traveling potential gives perfect transmission at each local crossing, with the chosen meter phase. This cancels the largest dispersive term during the crossing. The bath returns the original occupied packet and the meter carries the occupation mark.

## Model and result

Use the [smooth neutral detector](selector-finite-radius-feedback.md#microscopic-model-and-result) on the Schrödinger line, with mass $m$, speed cap $b$, peak coefficient $\kappa>0$, and a prescribed trajectory. The occupied velocity profile $a(v)=\sqrt m\,\widehat w(mv)$ is supported in a compact interval or finite union $I\subset(0,b)$. The quantum target marks vacuum or occupation and returns the freely evolved codeword, including the action on reference inputs. Write $g=4\kappa$ for balanced control and $g=2\kappa$ for a stationary vacuum generator. Fix a deadline with
$$
T=\log\Gamma>T_*(g)=\int_0^{\sup I}
       \max\left\{\frac1{b-v},\frac{\pi}{2g}\mathbf1_I(v)\right\}dv.
$$

For this strict slack there is a finite $R_0$ such that any radius family $R_L\ge R_0$ with $R_L/L\to0$ admits a smooth neutral potential achieving vanishing full half-diamond error. For a smooth seed supported in the velocity band the error is $O(L^{-1}+(LR_L)^{-1/2})$. In particular $R_L=R_0$ is allowed. The construction gives an upper bound on the physical deadline. The unrestricted lower bound is established in [the returned-packet analysis](selector-returned-packet-deadline.md) when $R_L/\sqrt L\to\infty$.

## Matching the local transmission phase

Put $R=R_L$, $s=t/L$, $\tau=L+t$, $S=1+s$, and $\epsilon=R/L$. Let the detector center be $Lc(s)$. Define the tube coordinate and relative speed
$$
z=\frac{Sv-c(s)}{\epsilon},\qquad q=c'(s)-v .
$$
A monotone schedule has $c'(s)-c(s)/S>0$ over the crossing region. Within the tube $|z|\le1$, $q$ is bounded away from zero for large $L$.

Use a smooth nonnegative cutoff $\chi$ supported in $[-1,1]$, bounded by one and with $I_\chi=\int\chi$ close to two. In the two eigenspaces of a neutral meter Pauli matrix $Y$ let $\sigma=\pm1$ and define
$$
\lambda=\frac{\pi}{2I_\chi},\qquad
\phi_\sigma(z)=-\sigma\lambda\int_z^1\chi(u)\,du,\qquad
p_\sigma(z)=\phi_\sigma'(z)=\sigma\lambda\chi(z).
$$
The desired crossing wave in the vacuum interaction frame is
$$
F_\sigma(q,z)=A_\sigma(q,z)e^{i\phi_\sigma(z)},\qquad
A_\sigma(q,z)=\left(1-\frac{p_\sigma(z)}{mRq}\right)^{-1/2}.
$$
For sufficiently large $R$ the denominator is strictly positive over the tube. Ahead of the crossing $F_\sigma=1$. Behind it $F_\sigma=e^{-i\sigma\pi/2}$.

Define a real local potential coefficient
$$
V_\sigma(q,z)=q p_\sigma(z)
 +\frac{1}{2mR}\left(\frac{\partial_z^2 A_\sigma(q,z)}{A_\sigma(q,z)}
                    -p_\sigma(z)^2\right).
\tag{1}
$$
It vanishes outside the tube. The imaginary part of the crossing equation is the flux identity
$$
\partial_z\!\left[A_\sigma^2(mRq-p_\sigma)\right]=0 .
$$
Together with (1) it gives the exact identity
$$
\frac{1}{2mR}\partial_z^2F_\sigma-iq\partial_zF_\sigma
       -V_\sigma F_\sigma=0 .
\tag{2}
$$
Equivalently $e^{-imRqz}F_\sigma$ is a stationary scattering solution in the detector frame with prescribed incident momentum $-mRq$ in the dimensionless coordinate. Its reflected amplitude vanishes and its transmission phase is $-\sigma\pi/2$. The constant-current construction is an instance of reconstructing a potential from specified wave amplitude and phase. For related current-to-potential constructions see [Farzanehpour and Tokatly](https://doi.org/10.1103/PhysRevA.93.052515).

## Peak, trajectory and spatial regularity

Use the [monotone ray schedule](selector-neutral-sweep-optimization.md#a-monotone-schedule-and-exact-ray-calibration) with strict margins. More explicitly, choose $\kappa'<\kappa$ close enough to $\kappa$ that there is still time slack, and put $g'=4\kappa'$ or $2\kappa'$ as appropriate. In log age choose the center-ray speed close to $\min\{b-\xi,2g'/\pi\}$ on a slightly enlarged occupied band, and close to $b-\xi$ elsewhere. Smooth it below the physical speed bound. The strict slack permits a positive reduction of the angular speed cap, smooth transitions, and complete crossings of a neighborhood of $I$. The schedule is fixed in scaled time and has positive relative speed over its active band. Choose a smooth switching envelope $\beta(s)\in[0,1]$ equal to one at all those encounters and supported where the reduced angular cap applies.

In physical coordinates use the diagonal relative multiplier with entries $\beta(s)V_\sigma(c'(s)-x/\tau,(x-Lc(s))/R)/R$. The argument $q$ may be extended to a smooth positive function away from the tube. The extension leaves the potential unchanged on the active tube. The leading coefficient $q p_\sigma$ gives the previous calibrated traveling potential. The rest of (1) is uniformly $O(R^{-1})$ there. With $I_\chi$ sufficiently close to two and $R/L$ sufficiently small, the leading coefficient has absolute value at most $2\kappa'$ for balanced control and at most $\kappa'$ for a stationary vacuum generator.

In the balanced case use vacuum generator $-\beta(s)\kappa'Y/R$ and add the relative multiplier to it on occupation. The leading part of the occupied generator lies between the two peak limits because $q p_\sigma$ has sign $\sigma$. The correction costs $O(R^{-2})$ in the physical generator, so $R_0$ can be chosen to fit the remaining peak margin. In the stationary case the relative multiplier is the occupied generator directly. The potential and its first two spatial derivatives have the uniform bounds $O(R^{-1})$, $O(R^{-2})$ and $O(R^{-3})$. Outside the tube the generator is the vacuum generator. All meter terms are diagonal in $Y$, so the known vacuum rotation can be absorbed into the final mark basis.

## Propagation error for the wavepacket

Apply the [quadratic-phase transform](selector-finite-radius-feedback.md#uniform-comparison-in-velocity-coordinates) and work in the vacuum interaction frame. In scaled time the exact occupied generator in each arm is
$$
-\frac{1}{2m L S^2}\partial_v^2+\frac{\beta(s)}{\epsilon}V_\sigma(q,z).
$$
For a smooth profile $a$ use the comparison wave $U_\sigma(s,v,z)=a(v) F_\sigma(q,z)$ evaluated on $z=(Sv-c(s))/\epsilon$. Here and below slow derivatives with respect to $s,v$ keep $z$ fixed. The total derivatives act as $\partial_s-(q/\epsilon)\partial_z$ and $\partial_v+(S/\epsilon)\partial_z$. The terms with coefficient $1/\epsilon$ cancel by (2) throughout the part of the tube meeting the support of $a$, where $\beta=1$. The remaining Schrödinger residual is
$$
i\partial_s U_\sigma+
 \frac{1}{m R S}\partial_v\partial_z U_\sigma+
 \frac{1}{2m L S^2}\partial_v^2 U_\sigma.
$$
The slow time derivative comes from $q$ in $A_\sigma$ and is pointwise $O(R^{-1})$ on the tube. The mixed derivative is uniformly bounded and supported on that same velocity strip. At fixed $s$ its width is $2\epsilon/S$. The slow second velocity derivative has bounded $L^2$ norm over the occupied band. Consequently the integrated $L^2$ residual over the fixed scaled duration is
$$
O\left(\frac{\sqrt{\epsilon}}{R}+\frac1L\right)
 =O\left((LR)^{-1/2}+L^{-1}\right).
$$
At the endpoints $F_\sigma$ is constant across the occupied band. The prepared and target free packets differ from $a$ in the transformed coordinates by $O(L^{-1}\|X^2w\|_2)$. Duhamel therefore gives the stated occupied isometry error. On vacuum the meter evolution is exact. Choosing its initial state with equal weight in the two $Y$ eigenspaces makes the outgoing rotation $e^{-i\pi Y/2}$ orthogonal to the vacuum meter state. Measuring that common basis gives the full marked instrument. The isometry bound also controls arbitrary input references. Density of smooth profiles in the occupied band extends vanishing error to a general fixed $L^2$ seed with that velocity support, without a rate.

This construction covers the square-root radius, shrinking radii relative to that scale, and a fixed sufficiently large physical radius in the same model. In a narrower fixed-radius regime, [two transmission resonances](selector-resonant-fixed-radius-deadline.md) attain the geometric reach deadline, which is strictly earlier than the ray deadline. With time modulation, [a sweep using two closed-channel resonances](selector-driven-closed-channel-deadline.md) attains the geometric deadline for any fixed positive radius and peak. The optimum for general growing radii below the square-root scale remains open.

Standalone checks integrated (2) from the incident boundary for 108 combinations of mass, crossing speed, radius and meter arm. The maximum discrepancy in transmitted amplitude or outgoing derivative was $5.68\times 10^{-10}$. A separate split-step sweep at fixed radius $R=8$ gave an occupied isometry discrepancy of $0.4424$ at age 128 and $0.02642$ at age 2,048, with a time-refinement difference of $1.76\times10^{-6}$ at the latter age. The corresponding uncorrected pulse was at $0.4926$ at age 2,048.
