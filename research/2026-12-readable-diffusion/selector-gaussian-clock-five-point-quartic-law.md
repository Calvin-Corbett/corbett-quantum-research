# The sharp quartic error law for the five-point kick grid

For equiprobable labels $j=0,1$ with kicks $j+aT$, use the [five-point law](selector-gaussian-clock-finite-grid-readability.md) on $T=-1,-1/2,0,1/2,1$ with probabilities $(7,32,12,32,7)/90$. Let $r=\pi/2$ and write $V_*=S_{\rm grid}/r^3=9.699796805084232\ldots$, where $S_{\rm grid}$ is the [sharp exact-readout variance slope](selector-gaussian-clock-sharp-five-point-variance.md). For a generator variance cap $\kappa(a)^2=3r^2+\lambda a+o(a)$,
$$
 \boxed{\displaystyle
 \lim_{a\downarrow0}\frac{e_*(a,\kappa(a))}{a^4}
 =
 \min_{\gamma\ge0}\left\{
 \frac{(V_*\gamma-\lambda)_+^2}{3\pi^2+36}
 +\frac{4(r^3-\gamma)^2}{15r^2}
 \right\}.}
 \tag{1}
$$
The positive part is $x_+=\max(x,0)$. At the critical variance $\lambda=0$ the optimal coefficient is $1.509706797650595\ldots$, attained by a ten-level clock. The unrestricted filled-interval coefficient with the same second and fourth moments is $1.547294219443866\ldots$. The variable $\lambda$ increases the variance budget to first order in width, and (1) vanishes at $\lambda\ge V_*r^3$, the threshold from the exact-grid calculation. The proof concerns the shift-only model of [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11).

[Ten generator levels are necessary at the sharp bounds](selector-gaussian-clock-five-point-minimal-levels.md) proves the minimal level count for the critical coefficient, including asymmetric probes.

## The high label modes force a cubic on nine differences

As in the [filled-interval lower bound](selector-gaussian-clock-unrestricted-quartic-bracket.md), use a symmetric centered generator law $\mu_a$ and the pure cyclic orbit $\phi_j(p)=e^{-ijp}$. Symmetrizing is allowed by the coherent direct sum with the reflected experiment, and purification covers mixed probes. In a sequence with $e=O(a^4)$, the filtered witness gives a uniform $O(a)$ bound on the second moment of the tail $|p|>R$ for fixed sufficiently large $R$. The proof only uses the moment filters of the offset law and their boundedness and quadratic Taylor estimates. It applies to this grid as well. On compact momentum sets the witness concentrates the probe at the same four-level law $\mu_*$ of weights $(1,3,3,1)/8$ at $-3r,-r,r,3r$.

Let $\tau_a$ be the pushforward of $p^2 e^{ip}\,d\mu_a(p)/a$ from $|p|>R$ to $y=ap$. Along a subsequence it has a weak limit $\tau$ against continuous functions vanishing at infinity. Write $h=1/2$ for the grid spacing and define
$$
 K(x)=\int
 \frac{e^{ixy}-1-i(x/h)\sin(hy)}{y^2}\,d\tau(y).
 \tag{2}
$$
The integrand extends continuously at $y=0$ and vanishes at infinity. Symmetry makes $K$ real, and $K(0)=0$ with $K(h)=K(-h)$.

For any label function $g$ orthogonal to $1,t$, define $Q_g(y)=\mathbb E[g(T)e^{-iyT}]$. The normalized high-mode vector $a^{-3/2}\phi_j Q_g(ap)$ has bounded norm by the tail estimate and $Q_g(y)=O(y^2)$ near zero. Its wrong-effect norm is $O(\sqrt a)$, because the conditional error is $O(a^4)$. Therefore for any two such functions $g,k$,
$$
 \int \overline{Q_g(y)}Q_k(y)\,\frac{d\tau(y)}{y^2}=0 .
 \tag{3}
$$
Every consecutive triple of label nodes admits a test $g$ whose signed masses there are $(1,-2,1)$ and zero elsewhere. It has zero mass and first moment. Such a test is possible at each triple since every node has positive probability. Applying (3) to pairs of these tests gives the fourth forward difference of $K$ on each of the five consecutive five-node blocks of the difference grid $-4h,\ldots,4h$. The subtractions in (2) have zero contribution to (3). A sequence of nine real values with these five fourth differences zero is uniquely determined by its first four values and agrees with a polynomial of degree at most three. The two constraints at zero and at $\pm h$ give the form
$$
 K(x)=\beta x^2+\gamma(x^3-h^2x),\qquad x=kh,\quad -4\le k\le4.
 \tag{4}
$$
The proof uses (4) only at the nine differences. Changing the fixed tail cutoff along further subsequences can add a mass at $y=0$ to $\tau$, which changes the quadratic term in (2) and leaves $\gamma$ fixed.

## The certified grid inequality charges for the cubic term

For the [exact-grid certificate](selector-gaussian-clock-sharp-five-point-variance.md#a-lower-bound-that-permits-arbitrary-spectral-phases), write
$$
 \begin{aligned}
 H_k(y)&=\frac{\sin(khy)-k\sin(hy)}{y^2},\\
 G_k(y)&=\frac{\cos(khy)-1-k^2[\cos(hy)-1]}{y^2},\\
 J(y)&=\operatorname{sinc}^2(y/4),\qquad d_k=(kh)^3-kh^3 ,
 \end{aligned}
$$
for $k=2,3,4$. By (4), $\int G_k\,d\tau=0$ and $\operatorname{Im}\int H_k\,d\tau=-\gamma d_k$. Let $E$ be a subsequential limit of the scaled tail second moment $\int_{|p|>R}p^2\,d\mu_a/a$. The certificate $U^2+Q^2\le1$ of the exact-grid proof, with $U=\sum u_kH_k$ and $Q=(2/\pi)J+\sum v_kG_k$, gives
$$
 E-(2/\pi)\int J\,d\tau\ \ge\ V_*|\gamma| .
 \tag{5}
$$
This follows by taking the inner product of $(U,Q)$ with the unit phase vector $(\sin p,\cos p)$ before integration. Either sign of $U$ is feasible, and $-\sum u_k d_k=V_*$.

For the actual grid label law let $m(y)=\mathbb E\cos(yT)$ and $d(y)=\mathbb E[T^2\operatorname{sinc}(yT)]/\mathbb E T^2$. Denote the constant and first derivative vectors by $v_j=\phi_j m(ap)$ and $w_j=\phi_j p\,d(ap)$. Their filtered variance witness uses $d^2$ in place of $J$ on the tail. In fact $\int d^2\,d\tau=\int J\,d\tau$. To see it, let $\ell_1(t)=\sqrt3\,t$ and $Q_1(y)=\mathbb E[\ell_1(T)e^{-iyT}]=-iyd(y)/\sqrt3$. Then
$$
 \frac13\int d^2\,d\tau
 =\mathbb E[\ell_1(T)\ell_1(T')K(T-T')]=-\frac23\beta,
$$
with an independent copy $T'$. The cubic terms drop out by exchange symmetry. Also $K(h)=-h^2\int J\,d\tau/2=\beta h^2$ directly from (2). This proves the replacement.

Use the bounded limits $D_1=\lim\operatorname{Im}\langle v_1,w_0\rangle/a$ and $D_2=\lim\operatorname{Re}\langle w_1,w_0\rangle/a$. Integrating the actual filtered witness, its full integral divided by $a$ is at most $\lambda+\pi D_1-(2/\pi)D_2+o(1)$. Its core contribution is bounded below by $-O(a)$ and its tail is $E-(2/\pi)\int d^2\,d\tau+O(1/R)$ in the limit. By (5) and $R\to\infty$,
$$
 \pi D_1-(2/\pi)D_2\ \ge\ V_*|\gamma|-\lambda .
 \tag{6}
$$

## Matching the receiver costs

The constant–first and first–first overlaps give separate first-mode costs at least $D_1^2/3+D_2^2/(36r^2)$, by projecting the wrong first-mode output onto the two orthogonal correct modes of the opposite label and splitting the first–first overlap between the two effects. This is the same Bessel and Parseval estimate as in the [unrestricted filled-interval bound](selector-gaussian-clock-unrestricted-quartic-bracket.md#a-receiver-independent-budget-for-three-overlaps), using $\mathbb E T^2=1/3$.

For the quadratic vector $z_j=\phi_j Q_2(ap)$ let $\ell_2(t)=(t^2-1/3)/\sqrt{4/45}$ and $Q_2(y)=\mathbb E[\ell_2(T)e^{-iyT}]$. The compact part of $\langle w_1,z_0/a^2\rangle$ converges to $3ir^3\sqrt{4/45}$. On the tail, (2) gives
$$
 \int \frac{\overline{Q_1(y)}Q_2(y)}{y^2}\,d\tau
 =\mathbb E[\ell_1(T)\ell_2(T')K(T-T')]
 =3\gamma\sqrt{\frac{1}{3}\frac{4}{45}} .
$$
Only the term $3TT'^2$ of the cubic contributes. Since $\overline{Q_1}=iyd(y)/\sqrt3$, the tail adds $-3i\gamma\sqrt{4/45}$ to the quadratic overlap. The conjugate overlap has the same magnitude. Dividing squared overlap by the limiting squared norm $3r^2$ of the opposite first derivative vector gives the separate quadratic-mode cost $4(r^3-\gamma)^2/(15r^2)$. The contribution from the wrong part of that first derivative vector vanishes because its norm is $O(a)$ and $\|z_j/a^2\|=O(a^{-1/2})$. Minimizing the first-mode costs under (6) yields $(V_*|\gamma|-\lambda)_+^2/(3\pi^2+36)$. The quadratic cost favors $\gamma\ge0$. This proves the lower half of (1).

For the upper half use the three scaled tail atoms of the sharp exact-grid construction with weight $\gamma a^3$, round them onto the phase lattice, and reflect the generator law. Tune the four central levels and weights to use variance $\min\{\kappa(a)^2,3r^2+V_*\gamma a\}$. The [detuned-core receiver](selector-gaussian-clock-sharp-quartic-law.md#tuning-the-central-generator-values) then applies with $V_*$ in place of the interval tail cost $12$. In the ideal tail its cubic kernel is exact on all the grid differences, so the high output ranges are orthogonal. Rounding and rotation away from the four low-mode lines change the high parts by $O(a^{5/2})$ in Hilbert–Schmidt norm, costing $O(a^5)$ in probability. The two pairs of low lines attain the stated first-mode and quadratic-mode costs. The first-order variance relation is $\pi D_1-(2/\pi)D_2=(V_*\gamma-\lambda)_+$, and varying the common core detuning fills this line. Its optimizing choice attains the quadratic minimum, proving (1). There are at most four core and six tail levels.

If the largest populated $|ap|$ tends to zero, every $\tau$ is supported at zero. Then (2) is quadratic and $\gamma=0$. The lower bound reduces to $\pi^4/60$. The fixed-count improvement on the grid uses momenta of order $1/a$.

## Independent numerical checks

I diagonalized the full ten-level difference of conditional density matrices at each budget, using the rounded tail and solving the exact core variance and center-overlap equations. At $a=2^{-10}$ the normalized errors for $\lambda=-6,0,15,38$ were $2.17405,\ 1.51089,\ 0.54842,\ 0.00134$, respectively. Equation (1) gives their limiting values $2.17219,\ 1.50971,\ 0.54531,\ 0$. Coarser widths were consistent with those limits. The exact bound relies on the spectral inequality and the receiver construction above, with the diagonalization serving as an independent check. [Helstrom, binary discrimination by the signed density operator](https://ntrs.nasa.gov/citations/19710027625).
