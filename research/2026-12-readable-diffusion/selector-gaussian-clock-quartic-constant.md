# The sharp quartic constant for finite-level clocks

At the critical variance for reading two narrow uniform kick intervals, a four-level clock has error $(\pi^4/60)a^4+O(a^6)$, where $a$ is the interval half-width divided by the distance between centers. This is the sharp constant among clocks with a fixed bound of at least four populated generator levels. The eigenvalues and the receiver may change with $a$, and the eigenvalues may grow without bound. The same constant is optimal under any fixed positive bound on the scaled spectral support $|ap|$, even if there is no bound on the number of levels. Here $p$ is the centered generator in units reciprocal to the center separation.

An improvement would require both the number of levels and the scaled spectral radius to diverge. It would also require population of order $a^3$ at some momenta of order $1/a$. A [growing-spectrum construction](selector-gaussian-clock-growing-spectrum-quartic.md) satisfies these conditions and achieves an upper bound of $(80/81)\pi^4/60$ under the same variance. The unrestricted optimum remains open. The bounds concern the shift-only clock from [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11) and refine the [quartic error rate and four-level construction](selector-gaussian-clock-kick-interval-error-rates.md#finite-level-receivers-and-the-exact-regime). The receiver in that construction uses the binary trace-norm rule. [Helstrom, quantum detection theory](https://ntrs.nasa.gov/api/citations/19710027625/downloads/19710027625.pdf?attachment=true).

## Concentration at four momenta

Normalize the interval centers to $0$ and $1$ and write $r=\pi/2$, $\kappa_c=\sqrt3\,r$. A centered generator law $\mu_a$ obeys $\int p^2\,d\mu_a(p)\le\kappa_c^2$. Work with the pure cyclic orbit $\phi_z(p)=e^{-izp}$, granting access to a purifying reference if needed for a lower bound. The generator law, populated values, and spectral radius are preserved by purification. Let $M_0,M_1$ be the two effects of the receiver, $e_j$ its conditional errors, and $e=(e_0+e_1)/2$. In proving a lower bound on $e/a^4$, it suffices to consider sequences with $e=O(a^4)$.

Use the vectors $v_j,w_j$ and the function $F_a(p)$ from the [uniform lower bound](selector-gaussian-clock-kick-interval-error-rates.md#a-lower-bound-for-arbitrary-receivers). The zeroth-mode overlap is $O(a^2)$ and the mixed and first-mode overlaps are $O(a)$ by Eq. (1) of that note. Integrating $F_a$ expresses it as the sum of those filtered overlaps and the variance deficit, so $\int F_a\,d\mu_a\le O(a)$. The pointwise bound $F_a\ge-Ba^2$ holds everywhere. Also, for some fixed $R>3r$, $F_a(p)\ge c p^2$ for $|p|>R$ with $c>0$ independent of $a$. This follows from the same quadratic lower bound on the momentum tails. Therefore
$$
 \int_{|p|>R}p^2\,d\mu_a=O(a).
 \tag{1}
$$

On each compact set $F_a$ converges uniformly to the nonnegative unfiltered witness, whose only zeros are $\pm r,\pm3r$. A weak limit of $\mu_a$ must be supported on these four points, since $\int(F_a+Ba^2)\,d\mu_a=O(a)$. By (1), the complete complex overlaps from Eq. (1) of the preceding note pass to the limit, giving
$$
 \int e^{ip}\,d\mu_*=\int pe^{ip}\,d\mu_*=\int p^2e^{ip}\,d\mu_*=0 .
$$
The first and third identities require equal weights within each pair $\pm r$ and $\pm3r$. The second identity fixes their total weights to $3/4$ and $1/4$. Thus every subsequential limit is the four-level law $\mu_*$ with weights $(1,3,3,1)/8$ in increasing momentum order.

This weak-limit argument already works under the weaker hypothesis $e=o(a^2)$. In that case all three overlap bounds tend to zero, so $\int F_a\,d\mu_a\le o(1)$ and the tail second moment is $o(1)$. The compact concentration and overlap limits give the same $\mu_*$. A sequence of laws supported on at most three points cannot have this four-atom weak limit. Hence the best error for a two- or three-level clock at the critical variance is $\Theta(a^2)$, with the upper rate given by the two-level receiver in the preceding note. Four levels are necessary for any rate better than quadratic.

## The quadratic label mode detects the unavoidable error

Write $T$ for a uniform variable on $[-1,1]$, use the normalized quadratic $g_2(t)=\sqrt5(3t^2-1)/2$, and define
$$
 q(y)=\mathbb E[g_2(T)e^{-iyT}],\qquad
 z_j=\mathbb E[g_2(T)\phi_{j+aT}]=\phi_j q(ap).
$$
The filter is real even with $q(y)=-y^2/(3\sqrt5)+O(y^4)$ and $|q(y)|\le C\min(y^2,1)$. The first-mode vector is $w_j=\phi_j p\,d(ap)$, where $|d|\le1$ and $d(0)=1$. The norm $\|w_j\|$ is at most $\kappa_c$. Projecting the label averages on the wrong effect gives $\|M_{1-j}^{1/2}z_j\|\le\sqrt{e_j}$ and $\|M_{1-j}^{1/2}w_j\|\le\sqrt{3e_j}/a=O(a)$. By (1) and the bound on $q$, $\|z_j/a^2\|=O(a^{-1/2})$. In fact its squared norm on $|p|\le R$ is bounded, while on the tail $|q(ap)|^2/a^4\le C^2p^2/a^2$.

Insert the two effects in $\langle w_{1-j},z_j/a^2\rangle$. The term in which $w_{1-j}$ lies in its wrong effect is $O(a^{1/2})$. The term in which $z_j$ lies in its wrong effect is bounded by $\kappa_c\sqrt{e_j/a^4}$. Consequently,
$$
 |\langle w_{1-j},z_j/a^2\rangle|
 \le\kappa_c\sqrt{e_j/a^4}+o(1).
 \tag{2}
$$
For $j=0$, the part of this overlap with $|p|\le R$ converges to $-\int p^3e^{ip}\,d\mu_*(p)/(3\sqrt5)=2ir^3/\sqrt5$. The other overlap is its complex conjugate. If the tail term vanishes, (2) gives
$$
 \liminf_{a\downarrow0} e/a^4
 \ge \frac{4r^6}{5\kappa_c^2}=\frac{\pi^4}{60}.
 \tag{3}
$$
The four-level receiver attains (3).

## How the tail can enter the overlap

Let $\tau_a$ be the complex measure in $y=ap$ obtained from $p^2e^{ip}\,d\mu_a(p)/a$ on $|p|>R$. Its total variation is bounded by (1). Pass along a subsequence to a weak limit against continuous functions vanishing at infinity. For $j=0$ the tail term of the overlap in (2) is exactly
$$
 \int h(y)\,d\tau_a(y),\qquad h(y)=\frac{d(y)q(y)}{y}.
 \tag{4}
$$
The kernel is continuous with value zero at $y=0$ and decays at infinity. Its integral only depends in the limit on the signed tail remaining at finite nonzero $y$.

For any square-integrable label function $g$ orthogonal to both $1$ and $t$, set $Q_g(y)=\mathbb E[g(T)e^{-iyT}]$. The normalized vectors
$$
 Y_{j,g}=a^{-3/2}\mathbb E[g(T)\phi_{j+aT}]
$$
have bounded norms. On $|p|\le R$ their squared norms are $O(a)$ since $Q_g(y)=O(y^2)$ near zero. On the tail use (1) and boundedness of $|Q_g(y)|^2/y^2$. Their wrong-effect norms are at most $a^{-3/2}\|g\|_2\sqrt{e_j}=O(\sqrt a)$. Hence $\langle Y_{1,g},Y_{0,k}\rangle\to0$ for every pair of these functions. Translating to the signed tail limit $\tau$ gives
$$
 \int \frac{\overline{Q_g(y)}Q_k(y)}{y^2}\,d\tau(y)=0 .
 \tag{5}
$$
The kernels in (5) vanish at zero and infinity, so the weak convergence applies even when some generator values escape to faster scales.

If $\tau$ has compact support, (5) forces it to be supported at $0$. To see this, take $g=f''$ and $k=b''$ for smooth $f,b$ supported inside $(-1,1)$. They satisfy the two moment conditions on label functions, and integration by parts gives $Q_{f''}=-y^2Q_f$. Equation (5) now says
$$
 \int \overline{Q_f(y)}Q_b(y)\,y^2\,d\tau(y)=0 .
$$
Take smooth approximate point masses centered at arbitrary $t,s\in(-1,1)$. The Fourier transform of the finite measure $y^2\,d\tau(y)$ vanishes at $t-s$ and hence on $(-2,2)$. Compact support makes this transform entire by differentiating its power series under the integral. The identity theorem makes it identically zero. Uniqueness here also follows by taking all its derivatives at zero and using polynomial approximation on the compact support. Thus $y^2\,d\tau=0$, and (4) has zero limit. [Paley and Wiener, Fourier Transforms in the Complex Domain](https://doi.org/10.1090/coll/019).

A uniform bound on $|ap|$ makes every such $\tau$ compactly supported. A uniform bound on the number of generator values makes every such $\tau$ finitely supported, even if some of those values go to infinite $|ap|$. In the latter case, take a further subsequence on which the scaled locations and the bounded complex weights of these finitely many atoms converge, allowing locations to escape to infinity. Escaping atoms contribute nothing to (4) and (5). In either case this applies to a subsequence realizing any finite lower limit of $e/a^4$, proving (3) for the full restricted optimum.

For an improving subsequence with $e/a^4$ below $\pi^4/60$ by a fixed amount, (2)–(4) imply a nonzero limiting tail contribution. Bounded total variation and the vanishing of $h$ at zero and infinity force nonnegligible tail weight on an annulus $\alpha\le |ap|\le\beta$ for some $0<\alpha<\beta<\infty$. Thus the variance integral on that annulus is bounded above and below by positive constants times $a$, and its population is bounded above and below by positive constants times $a^3$. The compact-support argument also rules out a bounded level count or a bounded scaled radius along any subsequence that maintains the improvement.

## Independent numerical check

The mode coefficient in (3) is $1.623484850566707\ldots$. A six-level probe can have a smaller ratio at a nonzero width while satisfying (3) in the limit. As a check, retain the four central momenta and add a pair at $\pm h$, with $h/r$ the largest positive integer congruent to $1$ modulo $4$ below $0.8/(ar)$. Give the pair total mass $\epsilon=100a^4$, set the total mass at $\pm3r$ to $b=1/4-\epsilon(h^2-r^2)/(8r^2)$, and give the remaining mass to $\pm r$. The mean is zero and the variance is exactly $\kappa_c^2$. The two central-phase classes split the signed density matrix into opposite blocks. Using the momenta $p_i\in\{-3r,r,h\}$ from one class, the nonzero block has entries $\sqrt{\omega_i\omega_j}\operatorname{sinc}[a(p_i+p_j)]$ with $\omega=(b,1-b-\epsilon,\epsilon)$. Its trace norm gives the Helstrom error. Independent 65-digit diagonalization gave $e/a^4$ of $1.59847032,\ 1.62649499,\ 1.63738936,\ 1.63876927$ at $a=2^{-6},2^{-9},2^{-12},2^{-15}$, respectively. These values illustrate the distinction between an asymptotic coefficient and the error at finite width.
