# A smaller-radius ray comparison from time spent in the detector

In the [finite Schrödinger detector](selector-finite-radius-feedback.md), uniform ray comparison was proved for $L^{3/4}\ll R_L\ll L$ even with arbitrary classical steering. A complementary bound reaches $L^{1/2}\ll R_L\ll L$ when the detector spends a controlled amount of time near most velocities. It covers arbitrary prescribed paths, including waits and returns, and record-conditioned paths drawn from a small family of trajectories. It also gives a direct bound for large feedback trees whose paths meet each ray for $O(R_L)$ time.

## Comparison bound

Use the same model, packet age $L$, radius $R=R_L$ and common final time $t_f=(\Gamma-1)L$, with fixed $\Gamma$. Assume the position-diagonal generators have uniform spatial derivative bounds
$$
\|\partial_xD_{1,h}\|\le C_1/R^2,\qquad
\|\partial_x^2D_{1,h}\|\le C_2/R^3.
$$
The apparatus is neutral and its record operations act independently of bath position. Histories may be padded without coupling. For every velocity let
$$
B_L(v)=\frac1R\max_h\int_0^{t_f}
 {\bf1}_{\{|(L+t)v-x_h(t)|\le3R\}}\,dt.
$$
This is the largest contact time with the widened tube among the terminal paths, divided by the radius. In particular, many paths can meet the same ray at different laboratory times without requiring a larger bound if each individual path spends limited time there.

Let $a(v)=\sqrt m\,\widehat w(mv)$ be the normalized velocity wavefunction. If $a\in H^2$, the difference between the microscopic and ray full half-diamond errors is bounded by
$$
C\left[
   L^{-1}
   +\|a\|_\infty \big|\{v:B_L(v)>K\}\big|^{1/2}
   +(1+K)^2\frac{L}{R^2}
   \right]\qquad(K\ge1).
\tag{1}
$$
Here $|\cdot|$ denotes Lebesgue measure, and $C$ can depend on the seed, $m$, $\Gamma$ and the uniform derivative constants. The estimate is independent of the depth and size of the feedback tree. In particular, convergence holds for fixed $L^2$ seeds if $R/L\to0$ and there are $K_L\ge1$ with both $K_L^2 L/R^2\to0$ and $|\{B_L>K_L\}|\to0$. The latter statement follows by approximating the fixed seed on both sides in norm.

## Derivatives controlled by contact on each history

Write $\tau=L+t$. The quadratic-phase transform of the occupied state gives the [exact velocity equation](selector-finite-radius-feedback.md#uniform-comparison-in-velocity-coordinates)
$$
i\partial_t y=-\frac1{2m\tau^2}\partial_v^2y+D_{1,h}(t,\tau v)y.
$$
Let $F_t(v)$ be the meter isometry obtained by dropping the kinetic term while retaining all records. For a fixed velocity $v_0$ suppose every history spends at most $KR$ time within $2R$ of its spatial ray. Move each history to the interaction frame of the vacuum generator on that history. The new generator is the conjugated difference $D_{1,h}(t,\tau v)-D_{0,h}(t)$. The transformed record splits are still common isometries independent of $v$.

For $|v-v_0|<R/(\Gamma L)$, the relative generator acts only during times within $2R$ of the reference ray. Use that contact time as a common clock on the feedback tree, following the [clock comparison on record histories](selector-feedback-one-pass-action.md#compare-feedback-trees-on-an-action-clock). Each branch inherits its clock from the parent. Intervals with zero contact can be collapsed in the vacuum frame, retaining the order of record operations along each ancestry chain. Incomparable branches occupy orthogonal sectors. Place their active blocks in a direct sum at each clock value and pad stopped blocks with zero generator to $KR$. This construction preserves the record isometry for the protocol up to any fixed laboratory time $t$. The clock itself is defined from $v_0$, so it is held fixed when differentiating in the neighborhood.

The direct-sum generator on this clock has velocity derivative norms bounded by $M_1=C_1\Gamma L/R^2$ and $M_2=C_2\Gamma^2 L^2/R^3$. Differentiating the bounded-operator evolution once gives an isometry derivative at clock value $s$ of norm at most $s M_1$. Differentiating twice gives forcing terms bounded by $M_2+2M_1^2s$, hence a second derivative bound $sM_2+s^2M_1^2$. Record isometries preserve these derivative bounds. Returning to the laboratory frame at $t$ also preserves them since the vacuum frame is independent of velocity. At $v_0$ this gives
$$
\|\partial_vF_t(v_0)\|\le C K L/R,\qquad
\|\partial_v^2F_t(v_0)\|\le C(K+K^2)(L/R)^2.
\tag{2}
$$
The contact bound along each history is enough for (2). A bound on the laboratory time during which some branch is in contact could be much larger.

## Removing velocities with unusually long contact

Take the set $G=\{v:B_L(v)\le K\}$. Convolve its indicator with a nonnegative smooth probability kernel supported on $|v|\le\delta=R/(4\Gamma L)$, giving $q(v)\in[0,1]$. On the support of $q$ and its derivatives some velocity in the essential good set is within distance $2\delta$. Thus a spatial ray within the $2R$ tube at a retained velocity is inside the $3R$ tube at that nearby good velocity, on every history. The local estimate (2) consequently holds everywhere needed to differentiate $q(v)F_t(v)$. The cutoff obeys $\|\partial_v^j q\|_\infty\le C_j (L/R)^j$ for $j=1,2$. Since convolution preserves the integral of the removed indicator,
$$
\|(1-q)a\|_2^2\le\|a\|_\infty^2\int(1-q)\,dv
=\|a\|_\infty^2|\{v:B_L(v)>K\}|.
$$

Use $q(v)F_t(v)a(v)$ as a comparison state for the microscopic velocity equation. It satisfies the ray equation and has the same record isometries as the microscopic state. The only propagation residual is the kinetic term. The product rule, (2) and the cutoff derivative bounds give
$$
\|\partial_v^2(q F_t a)\|_2
 \le C\left(\|a''\|_2+
   (1+K)\frac L R\|a'\|_2+
   (1+K)^2\frac{L^2}{R^2}\|a\|_2\right).
$$
Integrating the kinetic residual against $1/(2m\tau^2)$ supplies a factor of order $L^{-1}$. The discarded amplitude costs at most $\|(1-q)a\|_2$ at each endpoint. The free packet and ideal output differ from the Fourier velocity profile in these coordinates by $O(L^{-1}\|X^2w\|_2)$, by the initial and final free chirp formula. Vacuum agrees exactly. The dilation comparison, including a reference and the final mark, gives (1).

## Path families and the deadline

If the residence bound $B_L(v)\le K_0$ holds for every velocity at fixed $K_0$, the removed set is empty. The comparison is then $O(L/R^2)$ for an $H^2$ seed at sublinear radius. For example, each path can have a uniformly bounded number of monotone log-age ray segments with speed bounded away from zero on those segments. The number of feedback records can grow without affecting the bound.

An alternative uses a cover of the possible trajectories. Suppose there are $M_L$ representative position paths such that each terminal path lies within distance $R$ of one representative at all times. The $3R$ contact tube of a terminal path lies in the corresponding representative's $4R$ tube. Bounding the maximum time by the sum over representatives and integrating in velocity gives $\int_{\mathbb R}B_L(v)\,dv\le 8M_L\log\Gamma$. Consequently the removed width is at most $8M_L\log\Gamma/K$. Choosing $K$ of order $(M_LR^4/L^2)^{1/5}$ when $M_L^2L/R^2\to0$ makes the right hand side of (1) at most
$$
C\left[L^{-1}+\left(\frac{M_L^2L}{R^2}\right)^{1/5}\right].
$$
A prescribed path is its own representative with $M_L=1$, irrespective of its crossings, pauses or reversals. Randomization chosen before readout can also use the single-path comparison on each component, uniformly, by convexity of the channel distance. The cover bound concerns choices made from the live record, where the path can be correlated with the input.

For either family, the [finite-width contact estimates and angular bound](selector-finite-radius-feedback.md#finite-width-contact-keeps-the-time-budget) then give the same deadline as the ray model,
$$
T_*(g)=\int_0^{\sup I}
 \max\left\{\frac1{b-v},\frac{\pi}{2g}\mathbf1_I(v)\right\}\,dv .
$$
The monotone calibrated potential supplies the other direction with strict time slack. Thus radii growing faster than $L^{1/2}$ suffice to transfer the threshold for prescribed paths and for the stated feedback families. At these smaller radii, unrestricted steering admits a [failure of uniform channel comparison](selector-adaptive-hold-phase.md). The [returned-wavepacket test](selector-returned-packet-deadline.md) still transfers the threshold for vanishing full readout error.

Standalone checks verified the contact mask on 36 families of five moving paths. They checked the retained contact bound and conservation of removed width under smoothing. Finite differences on 320 complex record trees also satisfied both derivative bounds in the contact-clock argument. The convergence rates and threshold follow from the analytic estimates.
