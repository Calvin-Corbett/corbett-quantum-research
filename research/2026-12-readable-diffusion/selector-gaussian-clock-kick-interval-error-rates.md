# Error rates on either side of the continuum readout threshold

A clock can make exact binary decisions on two isolated kicks at a lower generator variance than on two intervals of kicks. For two equally likely uniform kick intervals of equal width, the change in the required variance also changes the best achievable error rate. Let $D$ be the distance between the interval centers, $a$ their half-width in units of $D$, and $\kappa=KD$ for a generator standard deviation budget $K$. With $\kappa_c=\sqrt{3}\pi/2$ fixed, the optimum over probes and receivers as $a\downarrow0$ is
$$
 \begin{array}{c|c}
 \text{Budget} & \text{Optimal error } e_*(a,\kappa)\\ \hline
 0\le\kappa<\pi/2 & e_*(a,\kappa)\longrightarrow (1-\sin\kappa)/2\\
 \pi/2\le\kappa<\kappa_c & \Theta(a^2)\\
 \kappa=\kappa_c & \Theta(a^4)\\
 \kappa>\kappa_c & 0\text{ for all sufficiently small }a
 \end{array}
$$
The lower bounds are uniform over probes and receivers chosen separately for each width. They require only a second moment, so they cover probes with unbounded generator and no higher moment. The quadratic and quartic rates are achieved by finite-level clocks. This follows the [exact variance threshold for kick intervals](selector-gaussian-clock-kick-gap-variance.md) in the shift-only continuum model from [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11).

## A lower bound for arbitrary receivers

Use dimensionless kick intervals $[-a,a]$ and $[1-a,1+a]$. Center the generator and write its normalized law as $\mu$ with $\int p^2\,d\mu\le\kappa^2$. The two orbits are translates of $\phi_z(p)=e^{-izp}$ in the cyclic space. For a mixed input, purification enlarges the allowed receiver and gives the same variance budget. Let $M_0+M_1=I$ be the receiver, let $e_j$ be its conditional error on the interval centered at $j$, and put $e=(e_0+e_1)/2$.

For a uniform $T$ on $[-1,1]$ and $j=0,1$, define vectors
$$
 v_j=\mathbb E[\phi_{j+aT}],\qquad
 w_j=\frac{3i}{a}\mathbb E[T\phi_{j+aT}].
$$
In the spectral representation these are $\phi_j(p)m(ap)$ and $\phi_j(p)p\,d(ap)$, where
$$
 m(y)=\operatorname{sinc} y,\qquad
 d(y)=3\mathbb E[T^2\operatorname{sinc}(yT)],\qquad
 \operatorname{sinc} y=\frac{\sin y}{y}.
$$
Both filters have magnitude at most one and value one at zero. Thus $\|v_j\|\le1$ and $\|w_j\|\le\kappa$. Cauchy–Schwarz applied to the label averages gives
$$
 \|M_{1-j}^{1/2}v_j\|\le\sqrt{e_j},\qquad
 \|M_{1-j}^{1/2}w_j\|\le\frac{\sqrt{3e_j}}{a}.
$$
Insert $M_0+M_1$ in each cross-label inner product and use these inequalities on the vector from the wrong label for that effect. This gives
$$
 \begin{aligned}
 |\langle v_1,v_0\rangle|&\le 2\sqrt e,\\
 |\langle v_1,w_0\rangle|&\le \sqrt{2e(3/a^2+\kappa^2)},\\
 |\langle w_1,w_0\rangle|&\le 2\sqrt{3}\,\kappa\sqrt e/a .
 \end{aligned}
 \tag{1}
$$

The pointwise inequality in the [exact threshold proof](selector-gaussian-clock-kick-gap-variance.md#a-lower-bound-from-the-near-end-of-the-interval) is
$$
 p^2-\kappa_c^2+
 \left(\frac{5\pi}{2}-\frac{2p^2}{\pi}\right)\cos p+\pi p\sin p\ \ge 0 .
$$
Replace the two cosine terms and the sine term by the filtered overlaps in (1), using the pointwise function
$$
 F_a(p)=p^2-\kappa_c^2+
 \left(\frac{5\pi}{2}m(ap)^2-\frac{2p^2}{\pi}d(ap)^2\right)\cos p
 +\pi p\,m(ap)d(ap)\sin p .
$$
There is an all-momentum lower bound $F_a\ge-Ba^2$. For $|p|\ge R=4\pi$, boundedness of the filters gives the lower bound $(1-2/\pi)p^2-\pi|p|-\kappa_c^2-5\pi/2$, which is positive and increasing in $|p|$ there. For $|p|\le R$, use $0\le1-m(y)\le y^2/6$ and $0\le1-d(y)\le y^2/10$. The latter follows from the sinc bound and $\mathbb E T^4=1/5$. The changes in the three filtered factors $m^2,d^2,md$ are then bounded by $y^2/3,y^2/5,4y^2/15$, respectively. One may take
$$
 B=R^2\left(\frac{5\pi}{6}+\frac{2R^2}{5\pi}+\frac{4\pi R}{15}\right).
$$
The real parts of the $v,v$ and $w,w$ overlaps and the imaginary part of the $v,w$ overlap are precisely the three filtered trigonometric integrals. Integrate $F_a$ and apply (1) to obtain
$$
 \boxed{\displaystyle
 e\ \ge\
 a^2\left[
 \frac{(\kappa_c^2-\kappa^2-Ba^2)_+}
 {5\pi a+4\sqrt{3}\,\kappa/\pi+\pi\sqrt{6+2\kappa^2a^2}}
 \right]^2.}
 \tag{2}
$$
Here $x_+=\max(x,0)$. The high-momentum bound is important when optimizing over probe laws. It makes (2) uniform without a higher-moment assumption on how the probe changes with $a$.

At the critical budget $\kappa=\kappa_c$, restrict the two distributions to $[0,a]$ and $[1-a,1]$. Each interval retains half of its probability, so the original error is at least half the restricted error for the same receiver. Their centers are separated by $1-a$, so they have normalized budget $\kappa'=(1-a)\kappa_c$ and normalized half-width $a'=a/[2(1-a)]$. Apply (2) with these parameters. The variance deficit is $\kappa_c^2(2a-a^2)$, whereas the filter allowance $B(a')^2$ is of order $a^2$. In particular,
$$
 \liminf_{a\downarrow0}\frac{e_*(a,\kappa_c)}{a^4}
 \ \ge\ \frac{9\pi^4}{32(6+\pi\sqrt6)^2}>0 .
 \tag{3}
$$

## Finite-level receivers and the exact regime

The two-level law with equal mass at $\pm\pi/2$ makes the central states orthogonal. Measuring in that basis gives exactly $(1-\operatorname{sinc}(\pi a))/2=\pi^2a^2/12+O(a^4)$ as the average error, since for a displacement offset $u$ the error is $\sin^2(\pi u/2)$. This and (2) prove the quadratic regime.

At $\kappa_c$, use the four-level law of a sum of three independent signs taking values $\pm\pi/2$. Its weights are $(1,3,3,1)/8$ on $p_j=(2j-3)\pi/2$ for $j=0,1,2,3$. The equal-prior Helstrom test uses the sign of the difference of the two average density matrices. In the momentum basis the matrix for the interval at $0$ has entries $\sqrt{\mu_j\mu_k}\operatorname{sinc}[a(p_j-p_k)]$. Translation of its center to $1$ multiplies each entry by $(-1)^{j-k}$. Grouping even and odd indices gives an off-diagonal block for the difference, equal up to an overall sign to
$$
 B_a=\frac14\begin{pmatrix}\sqrt{3}\,s & t\\ 3s & \sqrt{3}\,s\end{pmatrix},
 \qquad s=\operatorname{sinc}(\pi a),\quad t=\operatorname{sinc}(3\pi a).
$$
The trace norm of the full difference is $2\|B_a\|_1$. The sum of the two singular values of $B_a$ is $\sqrt{\operatorname{tr}(B_a^*B_a)+2|\det B_a|}$. With $s\ge t$ and $s>0$ near zero, the four-level error is therefore
$$
 e_{\rm four}(a)=\frac12\left(1-\frac{\sqrt{21s^2-6st+t^2}}4\right)
 =\frac{\pi^4}{60}a^4+O(a^6).
 \tag{4}
$$
Together with (3), this proves the quartic rate. The [sharp quartic constant for finite-level clocks](selector-gaussian-clock-quartic-constant.md) establishes that (4) is optimal with a fixed level count or a bounded scaled spectral radius. The [unrestricted quartic bracket](selector-gaussian-clock-unrestricted-quartic-bracket.md) strengthens (3) and gives a smaller upper coefficient using a growing spectrum. An independent numerical diagonalization of the full four-level difference gave $e_{\rm four}(a)/a^4=1.66680568,\ 1.62627357,\ 1.62365947$ at $a=1/16,\ 1/64,\ 1/256$, respectively, consistent with $\pi^4/60=1.62348485\ldots$. [Helstrom, quantum detection and estimation theory](https://ntrs.nasa.gov/api/citations/19690016211/downloads/19690016211.pdf?attachment=true).

For $\kappa<\pi/2$, the projective speed bound gives $|\langle\phi_0,\phi_1\rangle|\ge\cos\kappa$, attained by equal mass at $\pm\kappa$. The pure-state Helstrom formula yields the limiting error $(1-\sin\kappa)/2$. This limit is uniform in the width-dependent choice of probe because replacing the conditional mixture by its central state changes the error of every test by at most $\kappa a/2$. Indeed the trace distance between the translated and central pure states is bounded by their vector distance $\kappa |u|$. [Anandan and Aharonov, geometry of quantum evolution](https://doi.org/10.1103/PhysRevLett.65.1697), [Helstrom](https://ntrs.nasa.gov/api/citations/19690016211/downloads/19690016211.pdf?attachment=true).

For $\kappa>\kappa_c$, the cross-label differences fill $[1-2a,1+2a]$. The [exact construction for a shrinking interval](selector-gaussian-clock-kick-gap-variance.md#a-probe-approaching-the-bound-for-a-shrinking-interval), applied at gap $1-2a$ and relative width $4a/(1-2a)$, fits under the fixed budget once $a$ is small enough. Thus error vanishes exactly in that regime. For nonzero width the construction uses an infinite spectrum, as required by the analyticity obstruction for a finite-level generator.
