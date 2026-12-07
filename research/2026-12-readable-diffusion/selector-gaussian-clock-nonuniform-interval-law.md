# The quartic readout law for nonuniform kick intervals

The exact readout threshold for a hidden unitary kick depends on its support. The leading error below that threshold also depends on how probability is distributed within the supports. The dependence in the critical variance window is explicit, even for unequal interval widths and unequal label probabilities.

Place the two label centers at $0,1$. For label $j=0,1$, the kick is $j+aT_j$ with prior $\pi_j>0$, where $\pi_0+\pi_1=1$. Assume the fixed law $\nu_j$ of $T_j$ is even and has support $[-b_j,b_j]$, with $b_j>0$. It may be singular. Write
$$
 \begin{gathered}
 r=\pi/2,\qquad \kappa_c^2=3r^2,\qquad L=b_0+b_1,\\
 m_j=\mathbb E T_j^2,\qquad s_j=\mathbb E T_j^4-m_j^2,\qquad
 \alpha_j=\pi_j m_j,\\
 A=\alpha_0+\alpha_1,\qquad H=\frac{\alpha_0\alpha_1}{A},\qquad
 D=\frac{\pi^2}{A}+\frac{3}{H},\qquad
 C=\frac{3(\pi_0s_0+\pi_1s_1)}{r^2}.
 \end{gathered}
$$
Here $\kappa(a)^2$ bounds the variance of the centered generator in units reciprocal to the center separation. If $\kappa(a)^2=3r^2+\lambda a+o(a)$, the unrestricted optimal error satisfies
$$
 \boxed{\displaystyle
 \lim_{a\downarrow0}\frac{e_*(a,\kappa(a))}{a^4}
 =\min_{\gamma\ge0}\left\{
 \frac{(6L\gamma-\lambda)_+^2}{D}
 +C(r^3-\gamma)^2\right\}.}
 \tag{1}
$$
This generalizes the [uniform-interval law](selector-gaussian-clock-sharp-quartic-law.md) in the shift-only clock from [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). At $\lambda=0$ the minimum is $Cr^6(6L)^2/[(6L)^2+CD]$. It first vanishes as a function of $\lambda$ at $6Lr^3$. This is also the linear variance increase for exact readout, since the cross-label differences fill $[1-La,1+La]$ and the [exact threshold proof](selector-gaussian-clock-exact-readout-variance-slope.md) applies with half-width $La/2$. The exact threshold is insensitive to the two priors and probability profiles.

[The continuum readout law for skewed kick profiles](selector-gaussian-clock-skewed-interval-law.md) extends this result to centered laws without reflection symmetry and to support intervals with unequal midpoint and mean separations.

[A finite kick grid with the same second and fourth moments](selector-gaussian-clock-finite-grid-readability.md) has a smaller quartic upper coefficient. Its cross-label differences are discrete, so the interval-support hypothesis matters.

## Concentration and the signed spectral tail

Use the cyclic orbit $\phi_z(p)=e^{-izp}$. It is enough to prove the lower bound for symmetric centered generator laws $\mu_a$: reflection complex-conjugates the experiment, and a coherent direct sum of the original and reflected probes can use their receivers on the two summands. This preserves the variance and yields a symmetric law with at most the same error. Purification allows arbitrary mixed probes as in the uniform case.

Use the label vectors $v_j=\phi_j M_j(ap)$ and $w_j=\phi_j p\,d_j(ap)$, with the real even filters
$$
 M_j(y)=\mathbb E\cos(yT_j),\qquad
 d_j(y)=\mathbb E[T_j^2\operatorname{sinc}(yT_j)]/m_j .
$$
The first normalized polynomial $t/\sqrt{m_j}$ has output $\psi_j=a\sqrt{m_j}\,w_j/i$. The zeroth polynomial has output $v_j$. For a sequence with total error $e=O(a^4)$, each conditional error is also $O(a^4)$ since the priors are fixed and positive. Cauchy–Schwarz across label averages bounds the wrong-effect norms of $v_j,w_j$ by $O(a^2),O(a)$, respectively. Their cross overlaps have the same orders as in the [uniform lower bound](selector-gaussian-clock-kick-interval-error-rates.md#a-lower-bound-for-arbitrary-receivers).

In the pointwise witness from that bound, replace the three filters $m^2,d^2,md$ by $M_1M_0,d_1d_0,M_1d_0$. The filters have magnitude at most one, tend to one at zero, and each differs from one by at most a constant times $y^2$ near zero. The witness remains at least $-O(a^2)$ on the whole momentum axis and at least $c p^2$ outside a fixed sufficiently large interval, for some $c>0$. The first claim follows by comparison on a fixed compact with the unfiltered nonnegative witness. The second follows from its leading positive quadratic bound $(1-2/\pi)p^2-\pi|p|-O(1)$ on the tails. Its integral is $O(a)$ from above by the receiver overlaps and the variance budget. Thus the tail second moment beyond any fixed sufficiently large cutoff is $O(a)$. The same weak-limit argument gives the four-atom law $\mu_*$ with weights $(1,3,3,1)/8$ at $-3r,-r,r,3r$: the witness is strictly positive off these points, and the three limiting cross overlaps enforce $\int e^{ip}(1,p,p^2)\,d\mu_*=0$.

Write
$$
 D_1=\lim\operatorname{Im}\langle v_1,w_0\rangle/a,\qquad
 D_2=\lim\operatorname{Re}\langle w_1,w_0\rangle/a
$$
along a subsequence. The mixed overlap with $w_1,v_0$ has the same imaginary limit. Indeed the difference of its filters, $M_1d_0-d_1M_0$, is $O(a^2p^2)$ on compact sets, and is bounded by a constant times $a|p|$ outside. After multiplication by $|p|$, the tail estimate makes its integrated contribution $O(a^2)$. The two normalized first-mode norms tend to $\kappa_c$ for $w_j$, and $\|v_j\|\to1$.

For each sufficiently large fixed cutoff $R$, let $\tau_a$ be the pushforward of $p^2e^{ip}\,d\mu_a/a$ from $|p|>R$ to $y=ap$. Pass to a bounded weak limit $\tau$ against continuous functions vanishing at infinity. For any $g_j\in L^2(\nu_j)$ orthogonal to $1,t$, set $Q_j(y)=\mathbb E[g_j(T_j)e^{-iyT_j}]$. The two normalized high-mode outputs $a^{-3/2}\phi_j Q_j(ap)$ have bounded norms by the tail estimate and $Q_j(y)=O(y^2)$ near zero. Their wrong-effect norms are $O(\sqrt a)$, so
$$
 \int \frac{\overline{Q_1(y)}Q_0(y)}{y^2}\,d\tau(y)=0 .
 \tag{2}
$$

Full support on each interval is enough to use (2) without a density. For any smooth $f$ compactly supported in the interior of a label interval, approximate the signed measure $f''(t)\,dt$ by $g(t)\,d\nu_j(t)$ on successively finer partitions. In each cell use a constant density with signed mass equal to the integral of $f''$ over that cell. Each cell has positive $\nu_j$ mass. The approximants have zero total mass and first moment tending to zero. Correct the first moment by a vanishing multiple of the difference of two normalized restrictions on separated fixed subintervals. The resulting densities are in $L^2(\nu_j)$, the first two moments vanish exactly and their signed measures have uniformly bounded total variation. Their transforms are uniformly $O(\min\{y^2,1\})$. Thus (2) passes to the transforms of the two $f''$ tests. Integrating by parts and concentrating one test at an interior point shows, as in the [signed tail argument](selector-gaussian-clock-unrestricted-quartic-bracket.md#the-signed-tail-is-affine-on-the-interval-of-label-differences), that $\widehat\tau''=0$ on the open difference interval $(-L,L)$. The continuum condition enters precisely here.

Consequently $\widehat\tau(x)=A_0+B_0x$ on $[-L,L]$, with real $A_0,B_0$ by symmetry. The product $d_1d_0$ is the Fourier transform of a symmetric probability law on that interval, so its integral against $\tau$ is $A_0$. The tail variance divided by $a$ bounds $\|\tau\|_{\rm TV}$, which is at least $|A_0|+L|B_0|$ by evaluating the affine transform at the endpoints. Applying the witness and sending the fixed cutoff out as in the earlier proof therefore gives
$$
 \pi D_1-\frac{2}{\pi}D_2\ge L|B_0|-\lambda=6L|\gamma|-\lambda,
 \qquad \gamma=-B_0/6 .
 \tag{3}
$$
A change of fixed cutoff can only change the mass at $y=0$ in the scaled limit, leaving $B_0$ unchanged.

## Lower bound from three receiver errors

Since each $\nu_j$ is even, $v_j,w_j$ are orthogonal within a label by symmetry of $\mu_a$. The norms of their correct-effect images, after normalization, tend to one and those images become orthogonal. Project the wrong first-mode output onto the two correct vectors from the opposite label, as in the [unrestricted lower bound](selector-gaussian-clock-unrestricted-quartic-bracket.md#a-receiver-independent-budget-for-three-overlaps). The constant–first overlaps give first-mode cost at least $A D_1^2$ after division by $a^4$. For the first–first overlaps, let the two complex wrong amplitudes from $w_j$ split their cross overlap $aD_2+o(a)$. If the split values divided by $a$ are $d_0',d_1'$, their leading cost is $(\alpha_0|d_0'|^2+\alpha_1|d_1'|^2)/\kappa_c^2$ and $d_0'+\overline{d_1'}=D_2$. This is at least $H D_2^2/\kappa_c^2$. In this calculation the factor $m_j$ comes from the first normalized label output $a\sqrt{m_j}\,w_j/i$.

For the second normalized polynomial $(t^2-m_j)/\sqrt{s_j}$ write $z_j=\phi_j q_j(ap)$. Its real even filter obeys $q_j(y)=-\sqrt{s_j}\,y^2/2+O(y^4)$. The bounded-momentum part of $\langle w_{1-j},z_j/a^2\rangle$ tends to $\pm3i\sqrt{s_j}r^3$ from $\mu_*$. The tail part for $j=0$ is the integral of $d_1(y)q_0(y)/y$ against $\tau$. The integrand is the Fourier transform of a finite measure supported on $[-L,L]$, by writing the difference quotient of $e^{-iyt}$ as an integral over the segment from $0$ to $t$. It vanishes at zero and has derivative $-\sqrt{s_0}/2$. Using the affine transform (and conjugation for the other label) gives a full overlap of magnitude $3\sqrt{s_j}|r^3-\gamma|$ in the limit. The same receiver inequality applies because $\|z_j/a^2\|=O(a^{-1/2})$ and the wrong first-mode norm is $O(a)$. The second-mode cost is therefore at least $C(r^3-\gamma)^2$. This cost adds to the other two by orthogonality of the label polynomials and Parseval.

Minimizing $A D_1^2+H D_2^2/\kappa_c^2$ subject to (3) gives at least $(6L|\gamma|-\lambda)_+^2/D$. The better sign in the remaining term is $\gamma\ge0$. This proves the lower half of (1) for arbitrary probes with the stated variance budget.

## Attaining the weighted receiver cost

Scale the [cubic tail of minimum second moment](selector-gaussian-clock-unrestricted-quartic-bracket.md#the-least-expensive-cubic-tail) from difference half-width $2$ to $L$: send $y$ to $2y/L$ and multiply weights by $(L/2)^3$. The resulting tail has second moment $6L$ and sine transform $3L^2 x-x^3$ for $|x|\le L$. Round onto the phase lattice as before and use weight $\gamma a^3$. Choose the detuned core in the [sharp quartic construction](selector-gaussian-clock-sharp-quartic-law.md#tuning-the-central-generator-values) with variance $\min\{\kappa(a)^2,3r^2+6L\gamma a\}$. Its center overlap is zero. The resulting two core slopes $D_1,D_2$ can be any point on the line $\pi D_1-(2/\pi)D_2=(6L\gamma-\lambda)_+$ by varying the detuning $u$ in (4) of that construction. Choose the point minimizing the weighted quadratic. The cross-label kernel has the same leading cubic coefficient $-(r^3-\gamma)a^3$ as before, now throughout $|x|\le L$.

Project away the two constant lines as before, which gives their first-mode cost $A D_1^2$. The normalized residual first-mode vectors have real overlap $\epsilon_a=aD_2/\kappa_c^2+o(a)$, after choosing phases. Starting with the normalized vector for label $0$ and the orthogonalized vector for label $1$, rotate the orthonormal pair through angle $-\epsilon_a\alpha_1/A$. The two wrong amplitudes then split the small overlap in proportions $\alpha_1/A$ and $\alpha_0/A$. The weighted cost is $H D_2^2/\kappa_c^2$. Against the opposite quadratic output the same first-mode lines give cost $C(r^3-\gamma)^2$; after normalization of each first mode, its label moment $\sqrt{m_j}$ cancels. The other high-mode cross terms vanish in the ideal tail since its kernel is linear plus cubic and both label test functions kill degrees zero and one. The core rotation and rounding estimates of the uniform receiver use only bounded support and the two moments that vanish, so the residual error is $O(a^5)$. This attains (1). [Helstrom, optimal binary receiver with prior weights](https://ntrs.nasa.gov/citations/19710027625).

If the number of populated levels stays bounded, or $|ap|$ stays uniformly bounded, the signed tail has compact support along subsequences. Its affine Fourier transform then forces $B_0=0$ by the [entire-transform argument](selector-gaussian-clock-quartic-constant.md#how-the-tail-can-enter-the-overlap). At critical variance the sharp coefficient with any fixed level limit of at least four, or any fixed positive scaled radius, is $Cr^6$, attained by the four central levels with zero tail and zero detuning. The unrestricted construction can still use $O(a^{-1/3}\log(1/a))$ levels at each width by the same tail truncation.

## Examples and numerical check

For equal priors and common support $[-1,1]$, the critical coefficients below follow from (1). All three examples have the same exact-readout threshold.

| Density on $[-1,1]$ | $\mathbb E T^2$ | $\mathbb E T^4$ | Optimal quartic coefficient |
| --- | ---: | ---: | ---: |
| $3(1-t^2)/4$ | $1/5$ | $3/35$ | $0.80112230$ |
| $1/2$ | $1/3$ | $1/5$ | $1.54729422$ |
| $(1+3t^2)/4$ | $7/15$ | $11/35$ | $1.69780646$ |

The uniform coefficient can also be realized by a purely atomic label law with dense support. Give a small positive mass to an even dense atomic law on $[-1,1]$. Use the remaining mass at $0,\pm1/2,\pm1$, adjusting the three group weights to keep the total mass, second moment and fourth moment fixed. At zero dense mass the group weights are $6/45,32/45,7/45$. The moment matrix is invertible since the three squared radii are distinct, so all weights stay positive when the dense mass is small. Its coefficient and exact threshold agree with the uniform law.

For an independently diagonalized asymmetric example, take priors $0.3,0.7$, a uniform first interval of radius $1$ in the $T$ coordinate, and the third density in the table scaled to radius $3/4$ for the second. Equation (1) gives $0.8412904027$ at critical variance. At lattice-aligned widths $a=1/(Lm)$ for $m=33,65,129$, direct trace-norm diagonalization of the two weighted label Gram blocks gave $e/a^4$ of approximately $0.85186,0.84583,0.8434$. Two Gauss–Legendre resolutions gave the same approach toward the limiting coefficient. The proof uses the receiver and lower bounds above.
