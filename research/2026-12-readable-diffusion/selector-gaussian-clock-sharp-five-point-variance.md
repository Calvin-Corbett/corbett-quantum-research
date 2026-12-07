# The sharp variance slope for exact readout of the five-point kick grid

For the [five-point offset grid](selector-gaussian-clock-finite-grid-readability.md) $T\in\{-1,-1/2,0,1/2,1\}$, every point has positive probability under both labels and the kicks are $j+aT$, $j=0,1$. Write $r=\pi/2$ and let $V_{\rm ex}^{\rm grid}(a)$ be the minimum generator variance for exact readout. Then
$$
 V_{\rm ex}^{\rm grid}(a)=3r^2+S_{\rm grid}a+o(a),\qquad
 S_{\rm grid}=37.59432293514124184\ldots .
 \tag{1}
$$
The lower bound covers arbitrary clock spectra and receivers. A sequence of ten-level clocks attains the slope. This improves the previous ten-level construction with slope $38.19534218\ldots$ and quantifies the distinction from the [filled-interval slope](selector-gaussian-clock-exact-readout-variance-slope.md) $46.50941502\ldots$. The exact coefficient is specified by three certified double contacts of a sine inequality below. The problem belongs to the shift-only hidden kick in [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11).

[The ten-level dimension bound](selector-gaussian-clock-five-point-minimal-levels.md) proves that an exact grid reader with at most nine levels requires variance at least $4\pi^2/a^2$.

## A lower bound that permits arbitrary spectral phases

For exact readout the conditional states have orthogonal supports, or equivalently the generator characteristic function vanishes at every cross-label difference. The grid requires zeros at $1+a k/2$ for integers $-4\le k\le4$. Symmetrize the centered generator law by averaging it with its reflection. This keeps the variance and all zeros. Let $\nu$ be the law of its magnitude $p\ge0$, so $\chi(t)=\int\cos(tp)\,d\nu(p)$. [Helstrom, quantum detection theory and orthogonal signals](https://ntrs.nasa.gov/citations/19710027625).

As a subsidiary experiment consider kicks at $j\pm a/4$. Their differences $1,1\pm a/2$ are all in the grid's zero set, so they too can be read exactly. The zeroth- and first-order label filters in the [pointwise variance witness](selector-gaussian-clock-kick-interval-error-rates.md#a-lower-bound-for-arbitrary-receivers) for these two equally weighted offsets are $m(y)=\cos(y/4)$ and $d(y)=\operatorname{sinc}(y/4)$. The witness is
$$
 F_a(p)=p^2-3r^2+
 \left[\frac{5\pi}{2}m(ap)^2-\frac{2}{\pi}p^2d(ap)^2\right]\cos p
 +\pi p\,m(ap)d(ap)\sin p .
$$
The three filtered overlap terms integrate to zero because the two synthetic labels have orthogonal output spans. Thus $\int F_a\,d\nu=V-3r^2$, where $V=\int p^2\,d\nu$ is the original centered generator variance. On each compact set $F_a$ differs by $O(a^2)$ from the unfiltered witness. The latter is nonnegative and has zeros at $r,3r$ on the positive axis. On large $p$, $F_a(p)\ge cp^2$ for a fixed $c>0$ since $2/\pi<1$. In particular $F_a\ge-O(a^2)$ uniformly.

The previous finite construction gives near-minimizing sequences with variance $3r^2+O(a)$. For such an exact sequence,
$$
 \int_{p>R}p^2\,d\nu=O(a)
$$
for all fixed sufficiently large $R$, uniformly in $R$. The compact witness forces every weak limit to be supported at $r,3r$. The vanishing mixed filtered overlap gives $\int p\sin p\,d\nu_*=0$, so the limiting weights are $3/4,1/4$. Hence the limiting cubic sine moment on any sufficiently large compact set is $-6r^3$.

For $k=2,3,4$ set $x_k=k/2$, $x_1=1/2$ and define
$$
 \begin{aligned}
 d_k&=x_k^3-kx_1^3,\\
 h_k(y)&=\frac{\sin(x_k y)-k\sin(x_1y)}{y^2},\\
 g_k(y)&=\frac{\cos(x_k y)-1-k^2[\cos(x_1y)-1]}{y^2},\\
 j(y)&=\operatorname{sinc}^2(y/4).
 \end{aligned}
$$
The kernels $h_k,g_k$ have continuous value zero at $y=0$. The odd difference of the two exact zeros at $1\pm ax_k$, minus $k$ times that for $x_1$, gives
$$
 \lim_{a\downarrow0}\int_{p>R}\sin p\,h_k(ap)\frac{p^2}{a}\,d\nu=-r^3d_k .
 \tag{2}
$$
Indeed after division by $a^3$, the compact contribution is $-d_k/6$ times the limiting cubic sine moment. The even combination of the corresponding zeros minus their center value, with factor $k^2$ for the $x_1$ equation, similarly gives
$$
 \lim_{a\downarrow0}\int_{p>R}\cos p\,g_k(ap)\frac{p^2}{a}\,d\nu=0.
 \tag{3}
$$
Here the compact remainder is $O(a)$ after division, since its Taylor term of order two cancels.

Let $U(y)=\sum_{k=2}^4u_k h_k(y)$ and $Q(y)=(2/\pi)j(y)+\sum_{k=2}^4v_k g_k(y)$. If $U^2+Q^2\le1$ on the real axis, the unit vector $(\sin p,\cos p)$ gives the pointwise inequality
$$
 1-\frac{2}{\pi}j(ap)\cos p
 \ \ge\ U(ap)\sin p+\sum_{k=2}^4v_k g_k(ap)\cos p .
$$
On $p>R$, the left side times $p^2$ is $F_a(p)+O(1+p)$. Its remainder contributes $O(1/R)$ to $\int F_a\,d\nu/a$ by the uniform tail estimate. The compact contribution is bounded below by $-O(a)$. Equations (2) and (3) and then $R\to\infty$ give
$$
 \liminf_{a\downarrow0}\frac{V_{\rm ex}^{\rm grid}(a)-3r^2}{a}
 \ \ge\ -r^3\sum_{k=2}^4u_k d_k .
 \tag{4}
$$
The cosine terms in this certificate are essential to its scope: the inequality is valid for every phase of a generator value.

## The exact contacts and their certificate

Take positive $y_1<y_2<y_3$ and solve
$$
 U(y_i)=s_i,\qquad U'(y_i)=0,\qquad (s_1,s_2,s_3)=(1,-1,1)
 \tag{5}
$$
for the three $u_k$ and the three $y_i$. The solution used here has
$$
 \begin{aligned}
 (y_1,y_2,y_3)&=(0.9725583642767\ldots,\ 2.9422822006614\ldots,\ 5.0290667289883\ldots),\\
 (u_2,u_3,u_4)&=(-9.2824183192464\ldots,\ 12.2577542989959\ldots,\ -5.2681661283516\ldots).
 \end{aligned}
$$
Choose the three $v_k$ by $Q(y_i)=0$. The [interval verifier](verify-five-point-variance.py) proves a root of (5) in its specified box using a contraction. It verifies a preconditioned root map takes that box into itself and has derivative norm less than one. It then solves for $v$ by interval determinants. At the contacts the norm squared is exactly one with derivative zero. It verifies strict concavity on three collars and strict inequality on the complementary cells. The global second-derivative estimate for linear interpolation follows by differentiating the Taylor-remainder integral representations. For example,
$$
 \frac{\sin(xy)-xy}{y^2}=-x^2\int_0^1(1-t)\sin(xyt)\,dt .
$$
The analogous cosine formula gives the bounds for $g_k$ and $j$. All the kernel numerators are $4\pi$-periodic. Folding $y$ into $[-2\pi,2\pi]$ preserves the numerator values and can only decrease the squared denominator of each kernel. It therefore suffices to verify the norm inequality on $[0,2\pi]$, using parity. The run verified three collars and 775 complementary cells. It encloses the right side of (4) in
$$
 [37.59432293514124184056,\ 37.59432293514124184144].
$$
To reproduce the check, run the following with Python and mpmath installed.

~~~sh
python verify-five-point-variance.py
~~~

## A finite clock attaining the lower bound

Use three signed scaled generator values $z_i=s_i y_i$ for the phase class $p\in r+2\pi\mathbb Z$. The positive tail weights $w_i$ solve
$$
 \sum_i w_i\big[\sin(x_k z_i)-k\sin(x_1 z_i)\big]=-d_k,\qquad k=2,3,4 .
 \tag{6}
$$
The verifier checks the matrix is invertible and encloses all weights strictly above zero. They are approximately $8.4884510415,\ 0.1230740072,\ 0.0239358109$. With $\ell=2\sum_iw_i\sin(x_1z_i)+1/4$, (6) gives $\sum_iw_i\sin(x_kz_i)=\ell x_k-x_k^3$ for all four positive nodes. Each signed contact has $U(z_i)=1$, so
$$
 \sum_i w_i z_i^2=\sum_iw_i z_i^2 U(z_i)=-\sum_{k=2}^4u_kd_k .
$$
Thus the tail variance exactly matches the dual objective before multiplying by $r^3$.

Use these three nodes and weights in the [finite-grid interpolation construction](selector-gaussian-clock-finite-grid-readability.md#exact-readout-with-ten-levels). Round $z_i/a$ onto the chosen generator phase class, use tail weight $r^3a^3 w_i$ to leading order, and correct the weights and the linear coefficient by the four exact interpolation equations. The limiting four-by-four system is invertible by (6) after eliminating the linear coefficient using the first equation. The rounded system is an $O(a)$ perturbation, so the three corrected weights stay positive and change by $O(a)$. Together with the two central levels per phase class this gives a ten-level exact clock with variance $3r^2+r^3 a\sum_i w_i z_i^2+O(a^2)$. Equation (4) and this construction prove (1).

The same interpolating tail can replace the earlier one in the [critical-variance receiver](selector-gaussian-clock-finite-grid-readability.md#error-at-the-original-critical-variance). It lowers the available quartic upper coefficient to $1.5097067977\ldots$ at variance $3r^2$. The [sharp five-point quartic law](selector-gaussian-clock-five-point-quartic-law.md) proves this coefficient is optimal and gives its dependence on order-$a$ variance changes.
