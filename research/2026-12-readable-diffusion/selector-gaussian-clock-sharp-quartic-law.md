# The sharp quartic readout law across the critical variance

Let $a$ be the half-width of two equally likely uniform kick intervals in units where their centers are $0$ and $1$. Let $\kappa^2$ be the centered generator variance budget in the reciprocal units, and put $r=\pi/2$. At the critical budget $\kappa^2=3r^2$, the unrestricted optimum is
$$
 \lim_{a\downarrow0}\frac{e_*(a,\sqrt3\,r)}{a^4}
 =\frac{\pi^4}{60}\frac{45\pi^2}{46\pi^2+12}
 =1.5472942194438657\ldots .
 \tag{1}
$$
This closes the [unrestricted bracket](selector-gaussian-clock-unrestricted-quartic-bracket.md). The upper construction adjusts the four central levels by order $a$ and uses the least-variance cubic spectral tail from that bracket. Together they match the earlier universal lower bound. The construction and the lower bound also give the full law when the variance differs from $3r^2$ by order $a$:
$$
 \boxed{\displaystyle
 \lim_{a\downarrow0}\frac{e_*(a,\kappa(a))}{a^4}
 =\min_{\gamma\ge0}
 \left\{\frac{(12\gamma-\lambda)_+^2}{3\pi^2+36}
       +\frac{4(r^3-\gamma)^2}{15r^2}\right\},
 \quad \kappa(a)^2=3r^2+\lambda a+o(a).}
 \tag{2}
$$
Here $x_+=\max(x,0)$. The [exact-readout threshold](selector-gaussian-clock-exact-readout-variance-slope.md) reaches zero error at the same first-order variance increase for which the right side of (2) first vanishes. The model is the shift-only hidden kick in [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11).

[The bandwidth needed for a finite clock to approach the continuum limit](selector-gaussian-clock-log-bandwidth.md) proves a sharp growth condition on the allowable spectral radius and lowers the finite-level count needed to approach (1).

[The third absolute moment required by sharp continuum readout](selector-gaussian-clock-third-moment-cost.md) proves that the critical coefficient forces a specific spectral tail and a divergent third absolute generator moment.

[The quartic readout law for nonuniform kick intervals](selector-gaussian-clock-nonuniform-interval-law.md) extends (2) to even laws with interval support, unequal widths, and unequal priors. The leading coefficient uses the second and fourth moments.

## Tuning the central generator values

Take a symmetric generator law. Use the [positive cubic tail](selector-gaussian-clock-unrestricted-quartic-bracket.md#the-least-expensive-cubic-tail) $R_n$ at locations $y_n$ in the variable $y=ap$, and replace $y_n$ by the nearest point of $a(r+2\pi\mathbb Z)$. Denote the resulting generator values by $p_n$. At each $p_n$ and its reflection put half the weight $\gamma a^3 R_n$. For fixed $\gamma$, the total mass is $\epsilon=16\gamma a^3$ and the variance contribution is $\gamma a V_a$ with $V_a=12+O(a)$. The two reflected phase classes have $e^{ip}=i,-i$ at their tail values. Use distinct orthogonal mode copies at any coinciding generator values.

For a fixed detuning parameter $u$, place the core mass $c$ equally at $\pm x$ with $x=r+ua$, and the core mass $b$ equally at $\pm y$ with $y$ near $3r$. Set $b+c=1-\epsilon$. Use the budget
$$
 W_a=\min\{\kappa(a)^2,\ 3r^2+12\gamma a\}
     =3r^2+s a+o(a),\qquad s=\min\{\lambda,12\gamma\}.
$$
Solve
$$
 b=\frac{W_a-\gamma a V_a-(1-\epsilon)x^2}{y^2-x^2},
 \qquad b\cos y+c\cos x=0.
 \tag{3}
$$
At $a=0$, the solution is $b=1/4$, $c=3/4$, $y=3r$. The derivative in $y$ of the second equation after the substitution is $1/4$ there. The implicit-function theorem gives a local solution with both masses positive. It applies with $x$, $W_a-\gamma aV_a$, and $\epsilon$ as parameters, including for each choice of rounded lattice. The generator variance is $W_a$ and the center states are orthogonal. The latter holds because the tail has zero cosine at separation one. Expanding (3) gives
$$
 y=3r+3ua+O(a^2),\qquad
 b=\frac14+\frac{s-12\gamma-6ru}{8r^2}a+o(a).
$$

For the central law write $C_1(a)=\int_{\rm core}p\sin p\,d\mu_a$ and $C_2(a)=\int_{\rm core}p^2\cos p\,d\mu_a$. Then
$$
 D_1=\lim C_1(a)/a=\frac{12\gamma-s}{2r}+3u,\qquad
 D_2=\lim C_2(a)/a=6r^2 u .
 \tag{4}
$$
Taylor expansion gives the cross-label orbit kernel at a label difference $1+a z$, $|z|\le2$:
$$
 \chi_a(1+az)
 =-\big[a C_1(a)+12\gamma a^3\big]z
  -\frac12a^2 C_2(a)z^2
  -(r^3-\gamma)a^3 z^3+O(a^4).
 \tag{5}
$$
Here $\chi_a(t)=\int\cos(pt)\,d\mu_a(p)$. The unrounded tail contributes $-\gamma a^3(12z-z^3)$ and rounding changes it by $O(a^4)$ uniformly. The core third sine moment is $-6r^3+O(a)$, giving the other cubic term.

## A receiver that attains all three costs

For each label $j=0,1$, let $T_j$ map a function $f$ of a uniform $t\in[-1,1]$ to $\mathbb E[f(t)\phi_{j+at}]$, with $\phi_z(p)=e^{-izp}$ in the spectral representation. The output density is $T_jT_j^*$. Write $\ell_0=1$, $\ell_1(t)=\sqrt3\,t$ and $\ell_2(t)=\sqrt5(3t^2-1)/2$. Let $v_j=T_j\ell_0$, $\psi_j=T_j\ell_1$ and $H_j=T_j|_{\{1,t\}^\perp}$. The columns of these maps contribute separate squared norms to the decision error. Symmetry of the law makes $v_j$ and $\psi_j$ orthogonal for each $j$, with $\|v_j\|\to1$ and $\|\psi_j\|/a\to r$. The high-mode maps $H_j$ have Hilbert–Schmidt norm $O(a^{3/2})$, from a central Taylor remainder of order $a^2$ and tail mass of order $a^3$.

First take the span of $v_0,v_1$ and assign two orthogonal lines, one to each label, using symmetric orthogonalization of their normalized vectors. If the columns of $X$ are the two normalized vectors, the orthogonal columns are $X(X^*X)^{-1/2}$. Their inner-product matrix against the original columns is $(X^*X)^{1/2}$. Here the two constant modes have overlap $O(a^3)$ by (5), so the wrong constant-mode error is $O(a^6)$. The opposite first mode has overlap magnitude $|D_1|a^2/\sqrt3+o(a^2)$ with a constant line, using $\mathbb E[t\ell_1(t)]=1/\sqrt3$. The opposite high modes have overlap $O(a^3)$ in aggregate norm, since the constant and linear parts of (5) vanish against their label functions. The first two lines therefore cost $(D_1^2/3)a^4+o(a^4)$. [Löwdin, symmetric orthogonalization of overlapping states](https://doi.org/10.1063/1.1747632).

Next project $\psi_0,\psi_1$ away from those constant lines and normalize them, then apply the same symmetric orthogonalization. Removing the constant lines changes either first vector by $O(a^2)$. Their normalized cross overlap is $aD_2/(3r^2)+o(a)$ up to a sign, from the quadratic term of (5). Indeed the unnormalized first–first overlap has magnitude $a^3|D_2|/3+o(a^3)$, using the mixed term of $(t-s)^2$. The off-diagonal entry of the square root of the normalized Gram matrix is half of the overlap to leading order. Thus the wrong first-mode contribution on these new lines is $(D_2^2/(36r^2))a^4+o(a^4)$.

On the same pair of lines the opposite high modes have one leading overlap, from $\ell_2$ and the cubic in (5). Its unnormalized magnitude is $2|r^3-\gamma|a^3/\sqrt{15}+o(a^3)$, using $\mathbb E[t^2\ell_2(t)]=2/(3\sqrt5)$. The other high-mode overlaps are $O(a^4)$ in aggregate before normalization. Removing the constant lines changes the overlaps by at most $O(a^2)\|H_j\|_{\rm HS}$, and orthogonalizing the normalized first vectors changes the normalized overlaps by $O(a)\|H_j\|_{\rm HS}$. These are both $o(a^2)$ after accounting for the normalization in the first estimate. Dividing the leading overlap by $ar+o(a)$ gives the additional error $4(r^3-\gamma)^2a^4/(15r^2)+o(a^4)$.

The subspace orthogonal to all four lines can be read at cost $O(a^5)$. For the ideal tail keep the center phases of the rounded lattice and use the unrounded $y_n$ for the displacements within each interval. In this ideal tail the cross Gram kernel is a polynomial of degree three in the label difference. It vanishes between the two high-mode spaces because both are orthogonal to $1,t$. Their ideal output ranges are therefore orthogonal. The four low lines form a graph over the four-dimensional core with graph norm $O(\sqrt a)$. Their core projections approach a basis because the four normalized low modes converge there to an orthonormal basis. Their tail components are $O(a^{3/2})$ for normalized constant modes and $O(\sqrt a)$ for normalized first modes. Under the unitary taking their span to the core, the tail-to-tail block is $I+O(a)$ and the core-to-tail block is $O(\sqrt a)$ by the graph rotation formula. Applied to $H_j$, whose core and tail norms are $O(a^2)$ and $O(a^{3/2})$, this makes an $O(a^{5/2})$ change in the tail in Hilbert–Schmidt norm. Rounding $y_n$ makes another $O(a^{5/2})$ change because the within-interval phases change by $O(a)$ on a tail of mass $O(a^3)$. Projecting onto the two orthogonal ideal high-mode ranges gives wrong probabilities bounded by the squares of these changes.

The finite-line and tail read thus attains
$$
 \limsup_{a\downarrow0}e/a^4
 \le \frac{D_1^2}{3}+\frac{D_2^2}{36r^2}
    +\frac{4(r^3-\gamma)^2}{15r^2}.
 \tag{6}
$$
For $L=12\gamma-s=(12\gamma-\lambda)_+$, minimize the first two terms in (6) over $u$ in (4). The minimizer is $u=-L/[2r(3+r^2)]$ and the minimum is $L^2/(3\pi^2+36)$. This is the upper half of (2).

## Lower bound and checks

The proof of the [unrestricted lower bound](selector-gaussian-clock-unrestricted-quartic-bracket.md#a-receiver-independent-budget-for-three-overlaps) also applies when the variance cap is $3r^2+\lambda a+o(a)$. The concentration and signed tail arguments are unchanged because the added variance is $O(a)$. Integrating the witness now adds at most $\lambda+o(1)$ after division by $a$. Thus its constraint becomes $\pi D_1-(2/\pi)D_2\ge12|\gamma|-\lambda$. The three additive receiver costs from that proof still give the right side of (6) as a lower bound. Minimizing over $D_1,D_2$ yields a cost at least $(12|\gamma|-\lambda)_+^2/(3\pi^2+36)$, with the second-mode cost unchanged. It suffices to take $\gamma\ge0$, since that sign gives the smaller second-mode cost. This proves (2). At $\lambda=0$, the optimum is at $\gamma=r^3(\pi^2+12)/(46\pi^2+12)$, giving (1).

An independent finite-width check used aligned widths $a=1/(2m)$ with $m=1\bmod4$. It solved (3), formed the two-label Gram kernel using the exact tail transform, and diagonalized $G^{1/2}\operatorname{diag}(I,-I)G^{1/2}$ on two Gauss–Legendre node sets. At critical variance the resulting $e/a^4$ was approximately $1.56138$, $1.55336$, and $1.55006$ for $m=33,65,129$, respectively. Two resolutions agreed to the precision shown. The limiting result uses the analytic receiver and the universal lower bound. [Helstrom, quantum detection theory](https://ntrs.nasa.gov/citations/19710027625).

The tail can again be truncated to the first $O(a^{-1/3}\log(1/a))$ atoms and their reflections. Its discarded mass is $o(a^4)$ and the removed tail atoms have larger $p^2$ than the retained modes. Symmetric truncation lowers the variance and the wrong-amplitude estimate from the preceding construction preserves the coefficient in (2). Reserving $o(a)$ variance for an independent narrow Gaussian factor gives the same upper law for canonical momentum, since the convolved probe can use the original receiver in its product cyclic representation.
