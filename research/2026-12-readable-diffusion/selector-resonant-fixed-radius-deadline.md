# Resonant transmission beats the ray deadline at fixed radius

At fixed radius the high-fidelity quantum readout deadline can be strictly earlier than the independent-ray deadline. A smooth barrier and a smooth well can transmit at different resonances in the two meter states. Their transmission phases differ by $\pi$. Keeping each phase constant across a narrow velocity band returns the original occupied packet. For the parameters below a prescribed straight sweep attains the geometric reach deadline, which remains necessary even with classical steering.

## Statement and parameters

Use the free spatial Schrödinger bath of mass $m$, the speed cap $b$, and a fixed detector radius $R$. The detector starts at zero. Its controls are position-diagonal, neutral and supported relative to vacuum within the moving tube. Begin with a stationary vacuum generator. In the dimensionless coordinate $z=(x-x_c(t))/R$, a detector-frame potential coefficient $V(z)$ contributes the physical generator $V(z)/R$. The peak bound is $\kappa/R$.

Choose a nominal dimensionless slab width $\ell_0$ with
$$
\frac{3}{\sqrt{5/2}}<\ell_0<2,\qquad
k_0=\frac{\pi\sqrt{5/2}}{\ell_0},\qquad
q_0=\frac{k_0}{mR},\qquad 0<q_0<b.
$$
There is a nonempty peak interval
$$
V_*=\frac{3\pi^2}{4mR\ell_0^2}<\kappa<\frac{\pi q_0}{4}.
\tag{1}
$$
For every peak strictly inside, take the occupied velocity band $I$ sufficiently narrow around $v_0=b-q_0$. Assume the fixed occupied seed has velocity support $I$ with positive weight arbitrarily close to its upper endpoint $v_+$. The sharp infimum of the physical log-age deadline for vanishing full readout error is
$$
T_{\rm geom}=\log\frac{b}{b-v_+}.
$$
This is strictly less than the ray deadline $T_*(2\kappa)$ of the same band. In fact $\kappa<\pi(b-v)/4$ throughout a sufficiently narrow band, so its ray threshold requires additional slowing. All physical controls below can be taken smooth, including the first two spatial derivative bounds of the neutral model. The balanced vacuum convention gives the same separation with half the peak coefficient in (1).

## Two resonances with opposite transmission phases

Fix a relative speed $q>0$ and put $k=mRq$. In the detector frame consider
$$
-w''(z)+2mR V(z)w(z)=k^2w(z).
$$
For a square slab with coefficient $V$ and dimensionless width $\ell$, centered at zero, use incidence from the right. Outside the slab on the right write $w=e^{-ikz}+r e^{ikz}$, and on the left write $w=t e^{-ikz}$. With $k'=(k^2-2mRV)^{1/2}>0$, the transfer matrix through the slab is the constant-medium rotation with angle $k'\ell$. In particular,
$$
\frac rt=-i\frac{k^2-k'^2}{2kk'}\sin(k'\ell),\qquad
k'\ell=n\pi\quad\Longrightarrow\quad
r=0,\quad t=(-1)^n e^{-ik\ell}.
\tag{2}
$$
These are the usual square-slab transmission resonances. See [Rozman, Reineker and Tehver](https://doi.org/10.1103/PhysRevA.49.3310) for the transfer method.

At $k=k_0$, choose the first resonance for meter arm one and the second resonance for meter arm two, at the same width $\ell_0$. Their slab coefficients are respectively $+V_*$ and $-V_*$. Write $t_1^*=-e^{-ik_0\ell_0}$ and $t_2^*=e^{-ik_0\ell_0}$. They have unit magnitude and opposite signs. A meter initially in the equal superposition of the two arms ends orthogonal to its vacuum state. Both coefficients fit the peak strictly by (1).

## Keeping the resonances smooth and flat across velocity

Replace the square shape by an even smooth cutoff $\chi_\delta(y)$ supported in $[-1/2,1/2]$, bounded by one and tending in $L^1$ to the indicator of that interval. A slab is now $V\chi_\delta(z/\ell)$. Integrating the transfer equation in $y=z/\ell$ over this fixed interval gives scattering data that are smooth in $(V,\ell,k)$. The transfer matrix and its first parameter derivatives converge locally uniformly to the square-slab values as $\delta\downarrow0$. This follows by variation of constants on the fixed interval, because the coefficient matrix and its parameter derivatives converge in $L^1$ there.

For a real even profile, unitarity and symmetry give $r/t$ purely imaginary near each resonance, where $t\ne0$. In each arm enforce the two real equations
$$
\operatorname{Im}(r/t)=0,\qquad
\arg(t/t_n^*)=0,\quad n=1,2,
$$
with a continuous branch of the argument near zero. Their Jacobian in $(V,\ell)$ is invertible at the square resonance. The first derivative in the height direction at fixed width is nonzero by (2), since $V_*\ne0$ and $\partial_V k'=-mR/k'$. Along the first equation's resonance curve the transmission phase is $n\pi-k\ell$, with width derivative $-k\ne0$ at fixed $k$. The implicit function theorem with the smooth-profile perturbation thus gives, for a fixed sufficiently small positive $\delta$, smooth widths $\ell_n(k)<2$ and coefficients $V_n(k)$ on a neighborhood of $k_0$, with $|V_n(k)|<\kappa$. The two transmission coefficients are exactly $t_1^*,t_2^*$ on that neighborhood. The smooth functions need only be used on a smaller compact interval there.

Tuning both individual phases matters. A phase common to the two arms that depends on velocity would rotate the returned occupied packet. Fixing the phases separately supplies the same transparent meter rotation and bath phase for every ray. In the balanced convention take vacuum bias $\mp\kappa/2R$ on the two arms, opposite the signs of $V_1,V_2$. Their relative coefficients have these signs throughout the small band. The occupied and vacuum generator norms then fit $\kappa/(2R)$. The known vacuum rotation is included in the mark basis.

## The prescribed detector realizes the whole instrument

Follow $x_c(t)=bt$. Set $s=t/L$, $S=1+s$, $\epsilon=R/L$, and in velocity coordinates take $q=b-v$, $z=(Sv-bs)/\epsilon$. Use the two smooth resonant potentials as diagonal position multipliers, evaluated at $v=x/(L+t)$. Smoothly switch them to zero outside a neighborhood of the occupied velocities, with no change on the occupied band. The potential coefficients are bounded by $\kappa$ and supported in $|z|<1$. Their physical generator and first two spatial derivatives satisfy the required bounds. The same construction applies to the relative potential in the balanced case.

Let $w_n(k,z)$ be the stationary scattering solution for the tuned arm, and $F_n(q,z)=e^{ikz}w_n(k,z)$. It is one ahead of the tube and $t_n^*$ behind it. Inside it satisfies
$$
\frac1{2mR}\partial_z^2F_n-iq\partial_zF_n-V_n(k)\chi_\delta(z/\ell_n(k))F_n=0 .
$$
In the [quadratic-phase velocity coordinates](selector-finite-radius-feedback.md#uniform-comparison-in-velocity-coordinates), use the comparison packet $a(v)F_n(q,z)$ in arm $n$. The equation above cancels the entire fast-coordinate residual as in the [transparent moving front](selector-transparent-moving-front.md#propagation-error-for-the-wavepacket). Here $q=b-v$ has no slow time dependence. The remaining mixed velocity derivative term has coefficient $1/(mRS)$ and is supported on a strip of velocity width $2R/(LS)$. The slow second velocity derivative has coefficient $1/(2mLS^2)$ and bounded norm for a smooth fixed seed. The integrated residual is $O((LR)^{-1/2}+L^{-1})$. The endpoint chirp correction is $O(L^{-1})$ for that seed. For any fixed time strictly beyond geometric reach, all occupied rays have completed the crossing for large $L$, and the endpoint phases are the prescribed constants. The resulting isometry gives vanishing full marked error, including with references. Smooth approximation extends convergence to general fixed seeds of the given support.

## The geometric deadline is necessary

If $\log\Gamma<T_{\rm geom}$, choose a compact velocity window strictly between $b(1-\Gamma^{-1})$ and $v_+$ with positive seed weight. Take a normalized smooth mode $o$ in this window having nonzero overlap with the seed. Along every allowed feedback history the rightmost point of the tube is at most $bt+R$. On the tube, the phase derivative in the free Fourier integral for $e^{-i(L+t)H_0}o$ is bounded away from zero on scale $L$, uniformly for $0\le t\le(\Gamma-1)L$. Repeated integration by parts gives $O(L^{-N})$ tube norm for every fixed $N$, since $R$ is fixed.

In the free interaction picture compress the relative generator onto the complement of $o$ in every history. The difference in generator norm is at most twice its coupling to $o$, so it is $O(L^{-N})$ uniformly. Record operations are common bath-independent isometries. Duhamel on the common clock gives a vanishing difference even for growing classical trees. In the compressed process the component along $o$ has exactly the vacuum record statistics and stays orthogonal to the remainder. It therefore contributes at least $|\langle o,w\rangle|^2$ times the vacuum mark-zero probability to the occupied mark-zero probability. Vanishing error would make the latter probability tend to zero and the former tend to one. This contradiction proves the geometric lower bound. It is the fixed-radius version of the [missed-velocity argument](selector-moving-detector-readout.md#velocities-missed-throughout-the-trajectory).

The strict ray gap is therefore a microscopic effect at fixed radius, with a geometric optimum already achieved by a prescribed path. At the corresponding full-width paired resonances, the [stationary scattering peak bound](selector-stationary-scattering-peak.md) proves an exact local minimum even for matrix-valued meter couplings. It is compatible with the [ray deadline theorem](selector-returned-packet-deadline.md) for radii growing faster than $\sqrt L$.

## Numerical check

For $m=b=1$, $R=5$ and $\ell_0=1.98$, the central velocity is about $0.4982531$. The resonant peak coefficient at the center is about $0.3776249$, the ray peak there is about $0.3940711$, and the example uses $\kappa=0.3858480$. A standalone transfer calculation with a smooth taper checked both arms at 17 sampled speeds near the center. The largest coefficient magnitude was $0.3798862$, the largest dimensionless width was $1.9879250$, and the reflection magnitudes and transmission errors were below $6.0\times10^{-13}$ and $4.0\times10^{-11}$. For the illustrative band of half-width $0.001$ the geometric log deadline is about $0.6916545$ and the ray log deadline is about $0.6917395$. The proof of a narrow open band with exact smooth profiles uses the nonsingular resonance equations above.
