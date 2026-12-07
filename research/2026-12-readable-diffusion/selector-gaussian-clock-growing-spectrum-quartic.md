# A growing spectrum beats the four-level quartic constant

At the critical generator variance for two equally likely uniform kick intervals, an explicit clock with a growing spectrum gives
$$
 \limsup_{a\downarrow0}\frac{e_*(a,\kappa_c)}{a^4}
 \le \frac{80}{81}\frac{\pi^4}{60}
 =1.6034418277\ldots .
$$
Here $a$ is the interval half-width divided by the center separation and $\kappa_c^2=3\pi^2/4$ in the corresponding units. The bound is strictly below the [sharp fixed-level coefficient](selector-gaussian-clock-quartic-constant.md) $\pi^4/60=1.6234848506\ldots$. The construction puts probability of order $a^3$ at generator values of order $1/a$ and keeps the variance exactly at $\kappa_c^2$. A [sharper unrestricted bracket](selector-gaussian-clock-unrestricted-quartic-bracket.md) improves both sides to $1.54729\ldots$ and $1.58819\ldots$. The unrestricted optimum remains open. This concerns the shift-only continuum clock in [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11).

## A nonnegative spectral tail with a cubic sine transform

Write $r=\pi/2$ and let the kick centers be $0$ and $1$. Use a distribution of weights $w$ on one phase class $p\in r+2\pi\mathbb Z$. The physical generator law puts half of each weight at $p$ and half at $-p$, so it is centered. Use the nonnegative density
$$
 R(y)=\frac{256}{\pi}\operatorname{sinc}^4(2y)\,[1+\sin(2y)] .
$$
With the convention $\widehat R(x)=\int R(y)e^{ixy}\,dy$, one has
$$
 \widehat R(x)=M-8x^2+|x|^3+i(20x-x^3),\qquad
 M=\frac{256}{3},\qquad |x|\le2.
 \tag{1}
$$
To compute it, $\operatorname{sinc}^4(2y)$ is the characteristic function of the sum of four independent uniforms on $[-2,2]$. For $0\le x\le4$, reflecting the sum about its maximum reduces its density to the slice of a simplex with total coordinate sum $8-x$. Subtract the four slices in which one coordinate exceeds $4$. The resulting density is $[(8-x)^3-4(4-x)^3]/(6\cdot4^4)$. Multiplying by $2\pi$ and the prefactor $256/\pi$ gives $M-8x^2+x^3$ for the even part. The factor $\sin(2y)$ takes half the difference of this even transform at $2-x$ and $2+x$ in the imaginary part. This gives (1). The even transform has support in $[-8,8]$, and the full transform has support in $[-10,10]$. In particular the tail second moment is $V=-\widehat R''(0)=16$.

Fix $\gamma>0$. Add tail weights to the phase class at all $p_n=r+2\pi n$ by
$$
 w_n^{\rm tail}=\gamma a^3(2\pi a)R(ap_n).
$$
For $a<1/12$, the shifted-lattice Poisson sum gives $\sum_n w_n^{\rm tail}e^{iap_n x}=\gamma a^3\widehat R(x)$ for $|x|\le2$. The alias spacing is $1/a$, so the nonzero shifts miss the Fourier support. Differentiating at zero is justified by the finite second moment of the sampled weights. Their total mass is $\epsilon=\gamma M a^3$ and their contribution to the generator variance is $\gamma V a$. Set the two central weights at $-3r$ and $r$ to
$$
 b=\frac14-\frac{\gamma V a}{8r^2}+\frac{\epsilon}{8},
 \qquad c=1-b-\epsilon .
$$
Both are positive for sufficiently small $a$. Then $9r^2b+r^2c+\gamma V a=3r^2$ exactly. Central and tail weights can use separate orthogonal modes at coincident generator values. [NIST DLMF §1.8(iv), Poisson summation](https://dlmf.nist.gov/1.8.iv).

## Reducing the clock receiver to even and odd label modes

The two phase classes have $e^{ip}=i$ and $e^{ip}=-i$. In their basis the difference of the two conditional density matrices has zero diagonal blocks. Its off-diagonal block is, up to sign,
$$
 B_{ij}=\sqrt{w_iw_j}\operatorname{sinc}[a(p_i+p_j)] .
$$
This follows by averaging the uniform displacement within a label interval and comparing the phases of its two centers. The Helstrom error is $(1-\|B\|_1)/2$. [Helstrom, quantum detection theory](https://ntrs.nasa.gov/citations/19710027625).

Use the label space $L^2([-1,1],dt/2)$ and write $Tf(p)=\sqrt{w(p)}\int e^{-iapt}f(t)\,dt/2$. If $\mathsf R$ reflects $t$, then $B=T\mathsf R T^*$. For the even and odd label projections $P_{\rm e},P_{\rm o}$, the operators $TP_{\rm e}T^*$ and $TP_{\rm o}T^*$ have trace sum one and difference $B$. Thus any receiver distinguishing these subnormalized even and odd outputs supplies an upper bound on the clock's error.

Let $\ell_0=1$, $\ell_1(t)=\sqrt3\,t$ and $\ell_2(t)=\sqrt5(3t^2-1)/2$. Write $v_0=T\ell_0$, $v_1=T\ell_1$. Let $E$ denote the restriction of $T$ to the even label space orthogonal to $\ell_0$, and $O$ its restriction to the odd space orthogonal to $\ell_1$. For even-to-odd inner products only the sine part of the kernel of $T^*T$ contributes. For difference $x=t-s$, that sine part is
$$
 L(a)x+C(a)x^3+O(a^5),\qquad
 L(a)=\frac{\gamma V}{2r}a^2+O(a^3),\qquad
 C(a)=(r^3-\gamma)a^3+O(a^4).
 \tag{2}
$$
Indeed the first moment of the two central modes is $r(c-3b)=\gamma V a/(2r)+O(a^3)$ and their third moment is $-6r^3+O(a)$. Their Taylor remainder is uniform for $|x|\le2$. The tail sine is exactly $\gamma a^3(20x-x^3)$ there.

Take an even outcome on the line of $u_0=v_0/\|v_0\|$, and an odd outcome on the line of $u_1=(I-|u_0\rangle\langle u_0|)v_1/\|(I-|u_0\rangle\langle u_0|)v_1\|$. The two lines are orthogonal. Here $\|v_0\|\to1$ and $\|v_1\|/a\to r$, since the core has limiting second moment $3r^2$ and the tail has norm $O(a^{3/2})$. The overlap of $v_1$ with $u_0$ is $-i L(a)/\sqrt3+O(a^3)$ up to the factor $1/\|v_0\|$. The whole overlap of the odd remainder $O$ with $u_0$ is $O(a^3)$ in norm. The wrong even decision on the $u_0$ line therefore costs
$$
 \frac{\gamma^2 V^2}{12r^2}a^4+o(a^4).
 \tag{3}
$$

In the even remainder, the only degree that couples to $\ell_1$ through the cubic is $\ell_2$. Its overlap with $v_1$ is $-2i\,C(a)/\sqrt{15}$, using $\int t^2\ell_2(t)\,dt/2=2/(3\sqrt5)$ and $\int s\ell_1(s)\,ds/2=1/\sqrt3$. All remaining overlaps are $O(a^5)$ in aggregate norm by the uniform kernel remainder. Subtracting the $u_0$ component of $v_1$ changes these overlaps by at most $O(a^2)\|E\|_{\rm HS}=O(a^{7/2})$. Indeed $\|E\|_{\rm HS}=O(a^{3/2})$ from the tail mass and the $O(a^2)$ even core remainder. Dividing by the norm of the orthogonalized $v_1$ gives the wrong odd decision on the $u_1$ line, with cost
$$
 \frac{4(r^3-\gamma)^2}{15r^2}a^4+o(a^4).
 \tag{4}
$$

The orthogonal complement of the two lines can be read at cost $O(a^5)$. On the tail alone, the images of $E$ and $O$ are orthogonal. Its exact odd kernel is linear plus cubic, and every term that survives the parity test has degree zero on the even label or degree one on the odd label. The corresponding moments vanish on at least one of the two remainder spaces. To use this orthogonality after removing the two lines, decompose the output into its two central modes and the tail. The span of $u_0,u_1$ is a graph over the central modes with graph norm $O(\sqrt a)$. Their tail norms are $O(a^{3/2})$ and $O(\sqrt a)$, respectively, and their central projections approach an orthonormal basis. The unitary rotation taking the graph to the central subspace has a tail-to-tail block $I+O(a)$ and a central-to-tail block $O(\sqrt a)$, as follows from the graph factors $(I+ZZ^*)^{-1/2}$ and $Z(I+Z^*Z)^{-1/2}$ for graph operator $Z$. The central parts of $E,O$ have Hilbert–Schmidt norms $O(a^2),O(a^3)$, respectively, by Taylor expansion and their label moments. Their tail parts have Hilbert–Schmidt norm $O(a^{3/2})$. Hence the rotated remainder outputs in the tail differ from the original tail images by $O(a^{5/2})$ in Hilbert–Schmidt norm. Measuring the two orthogonal original images gives error bounded by the squared differences, of order $a^5$.

## Optimizing the bound and checking the detector

Adding (3) and (4), this receiver gives
$$
 \limsup_{a\downarrow0}e(a)/a^4
 \le
 \frac{\gamma^2 V^2}{12r^2}+\frac{4(r^3-\gamma)^2}{15r^2}.
$$
With $V=16$, the minimum is at $\gamma=r^3/81$ and equals $(80/81)\pi^4/60$. The tail removes part of the cubic overlap between the quadratic and linear label modes. The variance adjustment adds a linear overlap with the constant mode, which costs quadratically in the tail strength.

A direct trace-norm calculation using the label Gram kernel gave ratios $e/a^4$ of about $1.61998,\ 1.61091,\ 1.60697$ at $a=1/64,\ 1/128,\ 1/256$. The calculation inserted the exact kernel (1) into 32- and 64-node Gauss–Legendre matrices and diagonalized $G^{1/2}\mathsf R G^{1/2}$ for the weighted Gram matrix $G$. These finite-width values are an independent check. The limiting upper bound uses the receiver estimate above.

For a finite-dimensional realization at each $a$, retain the symmetric range $|ap|\le a^{-1/3}\log(1/a)$. Since $R(y)=O(|y|^{-4})$, the discarded population $\delta$ is $O(a^4/\log^3(1/a))$. Compress the clock measurement to the retained space. For the normalized truncated orbit, the wrong-outcome amplitude in the averaged norm is at most $(\sqrt e+\sqrt\delta)/\sqrt{1-\delta}$ by the triangle inequality. Thus the same coefficient is achievable with $O(a^{-4/3}\log(1/a))$ populated levels, while the symmetric truncation cannot raise the variance. The construction can also use canonical momentum. Reserve a variance $o(a)$ by reducing $b$ and increasing $c$, and convolve the resulting law with a narrow centered Gaussian of that variance. The convolved orbit is isometric to the cyclic span of the product orbit, so the receiver can ignore the Gaussian factor. The change to $b$ leaves (2) and the limiting coefficient intact.
