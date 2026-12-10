# The optimal speed schedule for neutral quantum tagging

For smooth position-diagonal coupling to a neutral meter, the smallest feasible peak at a prescribed deadline is obtained by capping the detector's speed relative to each occupied ray. Below that relative speed cap, travel as fast as the physical speed limit allows. This gives an explicit peak-versus-deadline law. Repeated passes and trajectory reversals cannot improve it among fixed prescribed paths in this control class.

Use the lattice or spatial-line bath and the [position-diagonal neutral control model](selector-traveling-potential-threshold.md), with packet age $L$, radius $R_L=L^\alpha$ for $1/2<\alpha<1$, physical speed limit $b$, and peak $\kappa/R_L$. Let $I$ be the occupied velocity support, a regular interval or a finite union of regular intervals in $(0,b)$, with positive density almost everywhere there. Put $v_+=\sup I$. The detector starts at the origin, follows a prescribed scaled path $x_c(t)=L c(t/L)$ with $|c'|\le b$, and finishes at normalized age $\Gamma=1+t_{\rm end}/L$. Allow fixed piecewise $C^1$ paths, including returns. Local neutral controls and their finite apparatus records may depend on earlier outcomes at this fixed trajectory.

In the balanced convention define $U=8\kappa/\pi$. In the zero-vacuum-generator convention use $U=4\kappa/\pi$. The infimum of the required normalized deadline satisfies
$$
\log\Gamma_{\min}(\kappa)
 = \int_0^{v_+}
       \max\left\{\frac{1}{b-v},\frac{\mathbf1_I(v)}{U}\right\}\,dv .
$$
Any strict deadline slack over this value suffices for vanishing full quantum readout error. The lower bound is necessary even for vanishing label error. At a fixed deadline above the fastest travel time, the minimum peak coefficient is obtained by solving this monotone relation for $U$.

[Error just below the neutral deadline](selector-neutral-deadline-error.md) gives the leading constants for both label risk and full marked error when exact readout is out of reach.

## Contact time is a local cost in velocity

Use $s=t/L$ and the detector ray $\xi(s)=c(s)/(1+s)$. At a regular ray $v$, the crossings $\xi(s_i)=v$ are transversal. The moving region of radius $R_L$ is in contact with that ray for time
$$
2R_L\,\ell(v)+o(R_L),\qquad
\ell(v)=\sum_i\frac{1}{|c'(s_i)-v|}.
$$
The denominator is the magnitude of the relative velocity. In log age $z=\log(1+s)$, it is also the speed $|d\xi/dz|$ at the crossing.

The [ray transport estimate](selector-traveling-potential-threshold.md#a-direct-ray-transport-estimate) applies on compact neighborhoods of regular values for a fixed piecewise $C^1$ path. There the number of crossings is bounded and their slopes stay away from zero, so the spatial derivatives of the ray meter evolution still have bounds $O(R_L^{-1})$ and $O(R_L^{-2})$. To use the estimate on such a neighborhood, multiply the transport candidate by a smooth cutoff of $x/(L+t)$ supported there. The cutoff is constant along the ray transport and keeps the residual within the transverse region. On an initial seed with velocity support strictly inside the neighborhood it changes the free packet by a vanishing norm, by the same free position and velocity comparison. Critical values and endpoint rays have measure zero for these paths. For a $C^1$ piece this follows from the one-dimensional measure bound for the image of its zero-derivative set. Removing arbitrarily small seed weight and exhausting the regular regions extends the comparison in norm to the occupied packet. The construction uses one fixed trajectory and all purified record operations remain common at its crossings.

In the balanced convention the ray and vacuum generator difference is bounded by $2\kappa/R_L$ during contact. In the zero-vacuum convention it is bounded by $\kappa/R_L$. The ray meter's angle from the vacuum meter is bounded by the integral of this norm, including when the controls use classical feedback. If it is separated from $\pi/2$ on a set of positive occupied weight, that set cannot be labeled reliably, by the [meter overlap test](selector-traveling-potential-threshold.md#a-sharp-peak-coefficient-for-direct-position-diagonal-controls). Thus vanishing label error requires $\ell(v)\ge1/U$ almost everywhere on $I$. This counts all return passes of the prescribed path.

Any path from the origin that covers the occupied band has an upward crossing of almost every ray from $0$ to $v_+$. At an upward crossing $c'(s_i)-v\le b-v$. Hence $\ell(v)\ge1/(b-v)$ there, in addition to the meter constraint. Changing variables on all monotone pieces in log age gives $\int\ell(v)\,dv\le\log\Gamma$. Time spent at constant rays can only increase the available total time relative to that integral. Integrating the larger of the two lower densities proves the deadline bound.

## A monotone schedule and exact ray calibration

On the forward sweep choose
$$
\frac{d\xi}{dz}=
\begin{cases}
\min\{b-\xi,U\},& \xi\in I,\\
b-\xi,& \xi\notin I .
\end{cases}
$$
Its physical speed is $v+d\xi/dz\le b$ at ray $v$. The path realizes the required log-age density with one crossing per ray. At a strict deadline margin one can use a slightly smaller $U$, extend the slowed intervals slightly beyond the occupied support, and reach the final band edge with time to spare. This gives a positive peak margin and complete tube encounters.

A spatially calibrated potential supplies the correct rotation even while the detector speed changes. Let $\chi$ be a smooth cutoff supported in $[-1,1]$, with $0\le\chi\le1$ and integral $I_\chi$ close to two. During the slowed part use the relative scalar generator
$$
\Lambda(t,x)
 =\frac{\pi}{2R_L I_\chi}
  \left(\dot x_c(t)-\frac{x}{L+t}\right)
  \chi\!\left(\frac{x-x_c(t)}{R_L}\right)
$$
on a fixed neutral Pauli generator. The coupling is enabled on a neighborhood of each occupied band and all its tube encounters. On an occupied ray $x=(L+t)v$, the difference in parentheses is $-R_L$ times the derivative of the tube coordinate. Its integral across a complete encounter gives exactly $\pi/2$. With the peak margin the relative generator is nonnegative on the tube and at most $\pi(U+O(R_L/L))/(2R_L I_\chi)$, using the slightly smaller scheduled cap in place of $U$.

In the balanced convention take the neutral vacuum bias to be minus half the maximum of $\Lambda(t,x)$ over position, on the same Pauli generator. Add $\Lambda$ on the occupied sector. Both laboratory generator norms are then at most half the relative maximum. In the zero-vacuum convention apply the relative generator directly on occupation. The chosen strict margin and broad smooth cutoff fit the respective peak bounds. Uniform ray rotation leaves the packet intact and makes the two meter states orthogonal, which gives the full marked instrument, including input references. The spatial comparison error of this construction tends to zero with the transport estimate.

## The formula on one interval

For $I=[a,c]$, the relation is
$$
\log\Gamma_{\min}=\log\frac{b}{b-a}
+\begin{cases}
(c-a)/U,& U\le b-c,\\
(b-U-a)/U+\log\!\bigl(U/(b-c)\bigr),& b-c<U<b-a,\\
\log\!\bigl((b-a)/(b-c)\bigr),& U\ge b-a .
\end{cases}
$$
The final case is the ordinary fastest traversal and recovers the [straight-sweep peak threshold](selector-traveling-potential-threshold.md#a-sharp-peak-coefficient-for-direct-position-diagonal-controls) at its deadline. With long observation time, the balanced peak scales as $\pi(c-a)/(8\log\Gamma)$. For disjoint occupied bands the gaps contribute only their fastest travel time.

For example at $b=1$ and $\Gamma=6$, uniform tagging of $[0.2,0.75]$ has infimum balanced peak coefficient about $0.14353$. If the occupied support is $[0.2,0.3]\cup[0.55,0.75]$, the coefficient falls to about $0.10474$. These are physical peak coefficients $R_L\max_t\|D(t)\|$.

Standalone checks compared 120 evaluations of the one-interval deadline with direct integration and checked the calibrated angle on 32 complete encounters of a variable-speed path. Trajectory feedback and excitation storage remain outside this optimality result.
