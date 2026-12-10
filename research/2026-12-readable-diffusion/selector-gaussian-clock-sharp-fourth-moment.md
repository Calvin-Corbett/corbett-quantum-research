# The sharp fourth-moment budget for continuum readout

Use the two equally likely uniform kick intervals centered at $0,1$ with half-width $a$, and write $r=\pi/2$. Let $\mathcal B_{4,\rm ex}(\Delta)$ be the infimum of $\limsup_{a\downarrow0}a\int p^4\,d\mu_a$ among exact readers whose first-order variance slope is at most $12r^3+\Delta$. The generator is centered. Then
$$
 \boxed{\displaystyle \mathcal B_{4,\rm ex}(\Delta)=\frac{36r^6}{\Delta}
 \quad(\Delta>0).}
 \tag{1}
$$
The earlier [fourth-moment bounds](selector-gaussian-clock-higher-moment-power.md#explicit-bounds-on-the-fourth-moment-constant) gave matching power laws with constants $36r^6$ and $48r^6$. The lower constant is attained as an infimum using an explicit nonuniform spectrum. [The fourth-moment rigidity proof](selector-gaussian-clock-fourth-moment-rigidity.md) shows that an optimal sequence must use this tail in the scaled limit, including when the original probe is asymmetric.

There is also an exact fourth-moment budget curve for critical variance $3r^2$. Write $A_4=\pi^4/60$, $D=3\pi^2+36$, $C=4/(15r^2)$, and let $F_*$ be the [unrestricted sharp quartic coefficient](selector-gaussian-clock-sharp-quartic-law.md). For $0<\Delta<A_4-F_*$,
$$
 \boxed{\displaystyle
 \mathcal B_{4,\rm crit}(\Delta)
 =\inf_{\substack{\gamma>0,\ d>0\\
 (12\gamma+d)^2/D+C(r^3-\gamma)^2\le F_*+\Delta}}
 \frac{36\gamma^2}{d}.}
 \tag{2}
$$
At $\Delta\ge A_4-F_*$ the fixed four-level probe gives a scaled budget of zero. As $\Delta\downarrow0$ the sharp critical prefactor is
$$
 \Delta\mathcal B_{4,\rm crit}(\Delta)\longrightarrow
 \frac{864\gamma_*^3}{D}=0.0792483896\ldots,\qquad
 \gamma_*=r^3\frac{\pi^2+12}{46\pi^2+12}.
$$
These costs concern the shift-only clock in [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11).

## The lower bound and its equality condition

Use the scaled tail energy measure $\Omega$ on $y=ap$ and phase $\zeta=e^{ip}$ from the [higher-moment argument](selector-gaussian-clock-higher-moment-power.md). Let $E$ be its mass, $W_2=\int y^2\,d\Omega$ its scaled fourth moment, and $\tau(dy)=\int\zeta\,d\Omega(y,\zeta)$. The signed transform is affine on $[-2,2]$ with $\widehat\tau(x)=A-6\gamma x$. Put $d=E-12\gamma$ and $\delta=d-(2/\pi)A$. For a probe with finite limiting scaled fourth moment, $\widehat\tau$ has a continuous second derivative.

Use the endpoint phases $Z_+=-\zeta e^{2iy}$ and $Z_-=\zeta e^{-2iy}$. Their nonnegative phase defects have integrals $d+A$ and $d-A$, respectively. The zero second derivatives and slopes at the endpoints imply
$$
 \int y^2\operatorname{Re} Z_\pm\,d\Omega=0,\qquad
 \left|\int y\operatorname{Im} Z_\pm\,d\Omega\right|=6|\gamma|.
$$
Cauchy–Schwarz with $|\operatorname{Im}Z|^2=(1-\operatorname{Re}Z)(1+\operatorname{Re}Z)$ gives
$$
 W_2\ge \frac{36\gamma^2}{d-|A|}
     \ge \frac{36\gamma^2}{\delta}.
 \tag{3}
$$
For exact readout, $\gamma=r^3$ and $\delta\le\Delta$, giving the lower bound in (1). At critical variance the first- and second-mode error witnesses give $F_*+\Delta\ge(12|\gamma|+\delta)^2/D+C(r^3-\gamma)^2$. The favorable sign is $\gamma\ge0$, and $\gamma=0$ is excluded below the four-level coefficient. This gives the lower bound in (2), with its variable $d$ representing the allowable defect.

For the construction, set $A=0$ and impose the pointwise equality phase
$$
 Z_+(y)=\frac{1-icy}{1+icy},\qquad c>0.
 \tag{4}
$$
Indeed $\operatorname{Im}Z_+/(1-\operatorname{Re}Z_+)=-1/(cy)$ wherever $y\ne0$. This makes the two Cauchy–Schwarz factors proportional. The issue is to realize (4) while retaining an exactly affine transform on the entire label-difference interval.

## A nonuniform spectrum with an exact transform gap

Let
$$
 R(z)=\frac{1+icz}{1-icz},\qquad \theta(y)=4[y+\arctan(cy)].
$$
For $n\in\mathbb Z$ let $y_n$ be the unique point with $\theta(y_n)=(2n+1)\pi$. Define the positive quadrature weights
$$
 q_n=\frac{2\pi}{\theta'(y_n)}
     =\frac{\pi}{2[1+c/(1+c^2y_n^2)]}.
$$
At these points set $\zeta_n=-R(y_n)^{-1}e^{-2iy_n}$. The quantization of $\theta$ makes $\zeta_n=i(-1)^n$ and hence the two phase classes are exactly the familiar $\pm i$. The nodes are changed from a uniform lattice to make the endpoint phase in (4) exact.

Here is the relevant quadrature identity. For the functions $f$ below,
$$
 \sum_nq_n f(y_n)=
 \sum_{k\in\mathbb Z}(-1)^k\int_{\mathbb R}f(y)e^{ik\theta(y)}\,dy .
 \tag{5}
$$
Change variable to $t=\theta(y)$ and use the ordinary shifted Poisson formula at the nodes $(2n+1)\pi$. The pulled-back integrand $f(y(t))y'(t)$ and its first two derivatives are integrable and decay at infinity, so its periodization and the Fourier series used in (5) converge absolutely. [NIST DLMF §1.8(iv), Poisson summation](https://dlmf.nist.gov/1.8.iv).

Take $f(y)=e^{-isy}(1+icy)^{-2}$ with $0<s<4$. In (5), $e^{ik\theta(y)}=e^{4iky}R(y)^{2k}$. For $k\le0$ the rational factor is analytic in the lower half-plane and the exponential has negative frequency $4k-s$. For $k\ge1$ rewrite the rational factor as
$$
 (1+icy)^{-2}R(y)^{2k}=(1-icy)^{-2}R(y)^{2k-2}.
$$
It is analytic in the upper half-plane and the frequency is positive. In each case closing the integral in that half-plane gives zero, by decay of order $|y|^{-2}$ of the rational factor on the arc. Thus
$$
 \sum_n\frac{q_ne^{-isy_n}}{(1+icy_n)^2}=0,\qquad 0\le s\le4
 \tag{6}
$$
with the endpoints by continuity. Using $f(y)=(1+c^2y^2)^{-1}$ in (5) similarly kills all nonzero harmonics. For example, the positive harmonics have rational factor $(1-icy)^{-2}R(y)^{2k-1}$. The zero harmonic is $\pi/c$, so
$$
 \sum_n \frac{q_n}{1+c^2 y_n^2}=\frac{\pi}{c}.
 \tag{7}
$$

Use a positive scaled energy mass $t_n$ at each signed $y_n$ and phase $\zeta_n$, with $m=6\gamma$ and
$$
 t_n=\frac{m}{\pi}\frac{q_n}{y_n^2(1+c^2y_n^2)} .
$$
Write $\widehat\tau(x)=\sum_n t_n \zeta_n e^{ixy_n}$. By (6), $\widehat\tau''(x)=0$ for $|x|\le2$. Conjugate reflection and the imaginary phases make $\widehat\tau$ real and odd. Equation (7) gives $W_2=\sum_n y_n^2t_n=m/c$. At the positive endpoint, (4) and $\widehat\tau''(2)=0$ give
$$
 2\sum_n \frac{y_n^2t_n}{1+c^2y_n^2}=W_2.
$$
Thus $\widehat\tau'(2)=\sum_n y_n t_n\operatorname{Im} Z_+(y_n)=-c W_2=-m$. The affine transform is exactly $-mx$, so $A=0$. Also $\sum_n (1-\operatorname{Re} Z_+)t_n=c^2 W_2=cm$, giving
$$
 E=2m+d,\qquad d=cm,\qquad W_2=\frac{m}{c}=\frac{36\gamma^2}{d}.
 \tag{8}
$$
The construction saturates (3) at any positive defect $d$, by taking $c=d/m$.

## From the scaled spectrum to clock probes

The scaled probability weights before multiplying by $a^3$ are $R_n^{\rm prob}=t_n/y_n^2$. They have finite fourth moment by (7). Their signed transform through the center phase, $\Xi(x)=\sum_n R_n^{\rm prob}\zeta_n e^{ixy_n}$, has $\Xi''=-\widehat\tau$ and is real and odd. Thus on $[-2,2]$ it is a linear function plus $\gamma x^3$. This is exactly the tail needed in the [detuned-core receiver](selector-gaussian-clock-sharp-quartic-law.md#a-receiver-that-attains-all-three-costs).

For critical variance put probability $a^3 R_n^{\rm prob}$ at each signed scaled generator location after rounding $y_n/a$ to a momentum with phase $\zeta_n$. Round opposite sites in reflected pairs. Use the detuned core and allocate variance $3r^2$ as in the earlier construction. The upper quartic coefficient is $(12\gamma+d)^2/D+C(r^3-\gamma)^2$: the first term uses the actual tail scaled variance $E=12\gamma+d$, and the cubic error term uses $\gamma$. Rounding causes a vanishing change to the limiting scaled fourth moment by dominated convergence. This proves the upper half of (2) for each feasible pair. The critical-error prefactor follows by putting $\gamma=\gamma_*$ and taking $d\sim D\Delta/(24\gamma_*)$ for the upper bound. For the lower bound the constraint in (2) forces $\gamma\to\gamma_*$ and $d\le[D/(24\gamma)+o(1)]\Delta$.

For exact readout use $\gamma=r^3$ and choose $d<\Delta$. Widen the ideal tail from half-width $2$ to $T>2$ by scaling $y$ to $2y/T$ and probability weights by $(T/2)^3$. Its cubic coefficient is unchanged, its scaled energy is multiplied by $T/2$, and its scaled fourth moment by $2/T$. Choose $T$ close enough to $2$ to keep the new energy below $12r^3+\Delta$. Multiply the weights by the nonnegative Fourier transform of a smooth compactly supported probability autocorrelation, with time support strictly smaller than $T-2$. This retains the cubic on an open buffer around $[-2,2]$, keeps the weights nonnegative, and can only reduce the moment costs. The smoothed weights now have finite moments of all orders.

Round the generator phases as above. Uniformly on a smaller buffer, this changes the ideal tail kernel and its first several scaled derivatives by $O(a^4)$, using the smooth weights and $|ap_n-y_n|\le\pi a$. Tune the core at $\pm r,\pm3r$ to cancel the ideal linear term. If the tail mass is $\epsilon$ and its ideal signed transform is $\ell x+\gamma x^3$, set the total weight at $\pm3r$ to $(1-\epsilon-a^2\ell/r)/4$ and the rest of the core weight at $\pm r$. The cubic term of that core cancels the leading ideal tail cubic since $\gamma=r^3$. The remaining cross characteristic function is $O(a^4)$ on the scaled buffer, with the same bound for a fixed number of derivatives. Apply the [periodic positive Fourier correction](selector-gaussian-clock-exact-readout-variance-slope.md#completing-the-cubic-cancellation-to-exact-zeros) to this residual. All rounded phases are $\pm i$, so the characteristic function has the same evenness and shift symmetry as in that proof. The removed Fourier coefficients are $O(a^5(1+a|n|)^{-K})$ for any fixed derivative order $K$ permitted by the smooth cutoff. Taking $K>5$ makes the correction's variance $O(a^2)$ and its scaled fourth moment $O(a)$. The corrected law is nonnegative and its characteristic function vanishes on the required interval exactly. The readout then follows by orthogonality of the two translated supports. [Helstrom, quantum detection theory](https://ntrs.nasa.gov/citations/19710027625).

Taking $d\uparrow\Delta$ and $T\downarrow2$ proves the upper bound in (1) as an infimum. The essential new point is the nonuniform spectrum satisfying the equality phase; the smoothing and positive correction only transfer it to physical exact readers.

As a check, summing 400,000 positive nodes with the normalization before multiplying by $m/\pi$ gave signed slopes within $6\times10^{-12}$ of $\pi$ for $c=1/4,1/10,3/100,1/100$. The linear transform on six interior and endpoint test values agreed to roughly $10^{-11}$ or better. The slow fourth-moment truncation error is consistent with the inverse-square series in (7).
