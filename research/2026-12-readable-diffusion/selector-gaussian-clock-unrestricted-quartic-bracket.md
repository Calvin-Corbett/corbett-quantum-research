# A tighter bracket for the unrestricted quartic readout constant

For the two uniformly distributed kick intervals at critical generator variance $\kappa_c^2=3\pi^2/4$, the optimum over all probes and receivers satisfies
$$
 1.5472942194\ldots
 = \frac{\pi^4}{60}\frac{45\pi^2}{46\pi^2+12}
 \ \le\ \liminf_{a\downarrow0}\frac{e_*(a,\kappa_c)}{a^4}
 \ \le\ \limsup_{a\downarrow0}\frac{e_*(a,\kappa_c)}{a^4}
 \ \le\ \frac{\pi^4}{60}\frac{45}{46}
 =1.5881917016\ldots .
 \tag{1}
$$
The normalized half-width $a$ is measured in units of the distance between the two centers. The lower bound uses only the variance budget. The upper bound uses a positive spectral tail with the least possible second moment for its prescribed cubic sine transform. It improves the [previous growing-spectrum upper bound](selector-gaussian-clock-growing-spectrum-quartic.md) and needs only $O(a^{-1/3}\log(1/a))$ levels after truncation. The [detuned four-level core with the cubic tail](selector-gaussian-clock-sharp-quartic-law.md) attains the lower endpoint of (1), giving the exact unrestricted limit. This is the shift-only continuum clock of [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11).

## The signed tail is affine on the interval of label differences

Use $r=\pi/2$ and the pure cyclic orbit $\phi_z(p)=e^{-izp}$. It suffices to use symmetric centered generator laws $\mu_a$. Reflection of a law gives the complex-conjugate experiment with the same minimum error. A coherent direct sum of a pure probe and its reflection has the symmetrized law and can use the two original receivers on the two summands. This attains at most the same error at the same variance. A lower bound for symmetric laws therefore applies to all laws, including purifications of mixed probes.

Take a sequence with error $e=O(a^4)$, as suffices when bounding the unrestricted lower limit. Use the constant label vector $v_j=\phi_j m(ap)$, the first derivative vector $w_j=\phi_j p\,d(ap)$ and the quadratic label vector $z_j=\phi_j q(ap)$ from the preceding [uniform lower bound](selector-gaussian-clock-kick-interval-error-rates.md#a-lower-bound-for-arbitrary-receivers) and [finite-level constant](selector-gaussian-clock-quartic-constant.md#the-quadratic-label-mode-detects-the-unavoidable-error). In particular, with $U$ uniform on $[-1,1]$ and $\ell_2(t)=\sqrt{5}(3t^2-1)/2$,
$$
 m(y)=\operatorname{sinc} y,\quad
 d(y)=3\mathbb E[U^2\operatorname{sinc}(yU)],\quad
 q(y)=\mathbb E[\ell_2(U)e^{-iyU}].
$$
The previous concentration argument gives weak convergence to the four-atom law $\mu_*$ of weights $(1,3,3,1)/8$ at $p=-3r,-r,r,3r$, and
$$
 \int_{|p|>R}p^2\,d\mu_a=O(a)
 \tag{2}
$$
uniformly for fixed sufficiently large $R$. After passing to subsequences, define the real limits
$$
 D_1=\lim\operatorname{Im}\langle v_1,w_0\rangle/a,\qquad
 D_2=\lim\operatorname{Re}\langle w_1,w_0\rangle/a .
$$
The earlier receiver bounds make both quotients bounded. For symmetric laws the two cross overlaps are purely imaginary and real, respectively.

At a fixed large cutoff $R$, push $p^2e^{ip}\,d\mu_a(p)/a$ from $|p|>R$ to $y=ap$. Call the resulting bounded complex measures $\tau_a$. Along a further subsequence they converge against continuous functions vanishing at infinity to a finite measure $\tau$. Symmetry gives $\tau(-dy)=\overline{\tau(dy)}$. For any square-integrable label functions $g,k$ orthogonal to $1,t$, put $Q_g(y)=\mathbb E[g(U)e^{-iyU}]$. Equation (5) of the [finite-level bound](selector-gaussian-clock-quartic-constant.md#how-the-tail-can-enter-the-overlap) yields
$$
 \int \frac{\overline{Q_g(y)} Q_k(y)}{y^2}\,d\tau(y)=0 .
 \tag{3}
$$
Apply this to $g=f''$, $k=b''$ for smooth test functions supported in $(-1,1)$. Integration by parts converts (3) to $\int \overline{Q_f}Q_b\, y^2\,d\tau=0$. Let one test function approach a point mass at $s\in(-1,1)$. Dominated convergence holds because $y^2Q_f(y)$ is bounded. By varying $f$ and $s$ this gives the distributional equation $\widehat\tau''=0$ on $(-2,2)$ under the Fourier convention $\widehat\tau(x)=\int e^{ixy}\,d\tau(y)$. Indeed the translated test functions cover that interval locally, and a partition of unity gives the full statement. Continuity of the Fourier transform then gives real $A,B$ with
$$
 \widehat\tau(x)=A+Bx\qquad (-2\le x\le 2).
 \tag{4}
$$
Any mass that different fixed cutoffs exchange in the limit is at $y=0$. It can change $A$ but leaves $B$ unchanged.

## A receiver-independent budget for three overlaps

The witness $F_a(p)$ of the [uniform lower bound](selector-gaussian-clock-kick-interval-error-rates.md#a-lower-bound-for-arbitrary-receivers) has $F_a\ge -O(a^2)$ globally and $\int F_a\,d\mu_a/a\le \pi D_1-(2/\pi)D_2+o(1)$ if the limits are used on the right. The variance deficit is nonpositive and the zeroth-mode overlap is $O(a^2)$. On the tail,
$$
 F_a(p)=p^2\left[1-\frac{2}{\pi}d(ap)^2\cos p\right]+O(1+|p|).
$$
After integration and division by $a$ the last term contributes at most $O(1/R)$, by (2). The remaining tail term has limiting value $S-(2/\pi)A$ along a subsequence on which $S=\lim\int_{|p|>R}p^2\,d\mu_a/a$ exists. To see this, $d^2$ is the Fourier transform of a symmetric probability law on $[-2,2]$ by the sinc averaging formula, and $d^2$ is continuous and vanishes at infinity. Equation (4) then gives $\int d^2\,d\tau=A$. Also $S\ge\|\tau\|_{\rm TV}\ge |A|+2|B|$ by evaluating (4) at its two endpoints. Since $2/\pi<1$, sending $R$ to infinity gives
$$
 \pi D_1-\frac{2}{\pi}D_2\ \ge\ 2|B|=12|\gamma|,\qquad \gamma=-B/6 .
 \tag{5}
$$

The overlap $\langle w_1,z_0/a^2\rangle$ has limit $2i(r^3-\gamma)/\sqrt5$. On $|p|\le R$ the limit is $2ir^3/\sqrt5$ by the four-atom law. On the tail it is the integral of $d(y)q(y)/y$ against $\tau$. This function is the Fourier transform of a finite complex measure on $[-2,2]$. For $q(y)/y$ use the zero mean of $\ell_2$ and the difference quotient of $e^{-iyU}$, represented by an integral on the segment between $0$ and $U$. The factor $d(y)$ has support in $[-1,1]$ on the transform side. The product vanishes at zero and has derivative $-1/(3\sqrt5)$ there. Applying (4) therefore gives the tail contribution $iB/(3\sqrt5)$. The opposite-label overlap is the complex conjugate.

Let $M_j$ be the receiver effect for label $j$ and $e_j$ the conditional error. The wrong-effect norms of $v_j,w_j$ are $O(a^2)$ and $O(a)$, respectively. Let $j'=1-j$. Within one label, $v_j$ and $w_j$ are orthogonal by symmetry, with norms tending to $1$ and $\kappa_c$. The correct-effect images of these normalized vectors are still asymptotically orthonormal. Applying the two-vector Bessel bound to $M_{j'}^{1/2}w_j$ gives
$$
 \|M_{j'}^{1/2}w_j\|^2
 \ \ge\ (1-o(1))\left[
 \frac{|\langle v_{j'},M_{j'}w_j\rangle|^2}{\|v_{j'}\|^2}
 +\frac{|\langle w_{j'},M_{j'}w_j\rangle|^2}{\|w_{j'}\|^2}\right].
$$
The first numerator divided by $a^2$ tends to $D_1^2$, since the omitted effect in that overlap contributes $O(a^2)$ to the amplitude. In the second terms, the two complex amplitudes divided by $a$, with one conjugated, sum to $\langle w_1,w_0\rangle/a$. Their averaged squared magnitudes are at least $D_2^2/4$ in the limit. The first normalized label polynomial has output $a w_j/(i\sqrt3)$. Its contribution to the averaged error, divided by $a^4$, is therefore at least $D_1^2/3+D_2^2/(36r^2)$ in the limit.

The quadratic label mode supplies an additional contribution. Inserting the two effects into $\langle w_{j'},z_j/a^2\rangle$ bounds its magnitude by $\kappa_c \|M_{j'}^{1/2}z_j/a^2\|+o(1)$. The remainder is $o(1)$ because $\|z_j/a^2\|=O(a^{-1/2})$ from (2), while the wrong norm of $w_{j'}$ is $O(a)$. The quadratic mode contribution is at least $4(r^3-\gamma)^2/(15r^2)$. The first and quadratic label polynomials give distinct summands of each conditional error by Parseval, so the contributions add. [Helstrom, quantum detection theory](https://ntrs.nasa.gov/citations/19710027625).

The quadratic inequality (5) implies
$$
 \frac{D_1^2}{3}+\frac{D_2^2}{36r^2}
 \ \ge\ \frac{144\gamma^2}{3\pi^2+36}.
$$
Minimizing this bound plus $4(r^3-\gamma)^2/(15r^2)$ over real $\gamma$ gives the lower endpoint of (1). The argument applies on a subsequence realizing any finite lower limit. The norm and moment bounds are uniform even when the probe and receiver change with $a$.

## The least expensive cubic tail

Suppose a nonnegative tail measure $R$ in the variable $y=ap$ has sine transform $L x-x^3$ for $|x|\le2$ and finite second moment $V=\int y^2\,dR(y)$. Differentiating twice gives $\int y^2\sin(xy)\,dR(y)=6x$. Taking $x=2$ shows $V\ge12$.

For equality let
$$
 y_n=(-1)^n(2n+1)\pi/4,\qquad
 R_n=\frac{1536}{\pi^4(2n+1)^4},\qquad n=0,1,\ldots.
$$
Then $y_n^2 R_n=96/[\pi^2(2n+1)^2]$. The sine transform of these variance weights is the periodic triangular function that equals $6x$ on $[-2,2]$. Its Fourier coefficients follow by integrating the sine coefficient of the two linear segments on $[0,4]$, giving $96(-1)^n/[\pi^2(2n+1)^2]$ at frequency $(2n+1)\pi/4$ and zero at the even frequencies. In particular, each $\sin(2y_n)=1$ and the variance is $12$. Since $\cos(2y_n)=0$, the real transform of the variance weights on $[-2,2]$ is $12-6|x|$ by shifting their sine transform by $2$ on $[-2,0]$ and reflecting. Integrating twice gives
$$
 \widehat R(x)=16-6x^2+|x|^3+i(12x-x^3),\qquad |x|\le2 .
 \tag{6}
$$
The integration constants follow from $\operatorname{Re}\widehat R(2)=0$ and $\operatorname{Im}\widehat R'(2)=0$, both direct from the atom locations. This proves sharpness of the tail variance bound with a positive measure. [NIST DLMF §1.8, Fourier series](https://dlmf.nist.gov/1.8).

Use the [phase-lattice clock and two-line receiver](selector-gaussian-clock-growing-spectrum-quartic.md#reducing-the-clock-receiver-to-even-and-odd-label-modes) with tail weights $\gamma a^3 R_n$. Replace $y_n$ by the nearest point of $a(r+2\pi\mathbb Z)$ to preserve the two phase classes, using distinct modes for coincident generator values. The rounding is bounded by $\pi a$, so the second moment in $y$ is $V_a=12+O(a)$. Keep the variance exactly critical by choosing the two core weights $b=1/4-\gamma a V_a/(8r^2)+\epsilon/8$ at $-3r$ and $c=1-b-\epsilon$ at $r$, where $\epsilon=16\gamma a^3$. The actual centered generator law again puts half the weights on this phase class and half on its reflection.

The receiver estimate retains its leading terms with this rounding. In the two line errors, the change in the tail sine kernel is $O(a^4)$ uniformly and $V_a\to12$. Outside the two lines, the unrounded high even and high odd tail images are orthogonal by the cubic in (6). Rounding changes each associated label map in Hilbert–Schmidt norm by $O(a^{5/2})$, since the phase change is $O(a)$ and the tail norm is $O(a^{3/2})$. This adds only $O(a^5)$ error in the same orthogonal tail read. The former bound with $V=12$ is thus
$$
 \limsup_{a\downarrow0}e(a)/a^4
 \le \frac{144\gamma^2}{12r^2}+\frac{4(r^3-\gamma)^2}{15r^2}.
$$
Its minimum at $\gamma=r^3/46$ is $(45/46)\pi^4/60$. To truncate the detector, keep the first $N$ tail atoms and their reflections. The omitted probability is $O(a^3/N^3)$, so $N=\lceil a^{-1/3}\log(1/a)\rceil$ makes it $o(a^4)$. The compressed receiver then retains the coefficient by the wrong-amplitude bound of the earlier construction. The removed momenta have greater squared magnitude than all the core momenta and the retained tail for sufficiently small $a$, so symmetric truncation cannot raise the variance.

For an independent check, $a=1/(2m)$ with $m=1\bmod4$ gives exact lattice alignment. The complex transform (6) agreed with a direct sum of the atom weights to within $3\times10^{-12}$ at $x=0.27,1,1.9,2$. Direct diagonalization of the weighted label Gram matrix gave $e/a^4$ about $1.60871,\ 1.59778,\ 1.59280$ for $m=33,65,129$. Two Gauss–Legendre resolutions agreed to the shown precision. The analytic bounds in (1) are independent of these finite-width calculations.
