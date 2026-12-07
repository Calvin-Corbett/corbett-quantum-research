# A sharper sign receiver for a hidden Gaussian kick

For a broad centered Gaussian displacement label, the best quantum receiver has sign error asymptotic to $0.25844492$ divided by the displacement width in units of the pointer noise. Homodyne has the larger coefficient $1/\pi\simeq0.31830989$. The advantage is achievable by a binary receiver that differs from the homodyne sign test on finitely many modes near the decision boundary. Bounds from below and above converge to the same optimal coefficient.

This refines the [hidden-kick readability bound](selector-gaussian-clock-hidden-kick-readability.md) for the continuum question in [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). Binary discrimination uses the established trace-norm formula. The optimality of homodyne within Gaussian receivers follows from the known constant-momentum Gaussian mixture result. [Helstrom](https://ntrs.nasa.gov/api/citations/19690016211/downloads/19690016211.pdf), [Roberson et al.](https://doi.org/10.1103/PhysRevA.103.022423).

## Normalization and the limiting error

A displaced pure Gaussian clock with a common covariance can be brought to a real translated position wavepacket by a fixed Gaussian unitary and a scale change. After scaling, use
$$
 \psi_z(x)=(2\pi)^{-1/4}e^{-(x-z)^2/4},\qquad z\sim N(0,s^2).
$$
The variable $z$ is the hidden displacement in units of position noise, and $s=\sqrt{\zeta}$ in the [previous sign bound](selector-gaussian-clock-hidden-kick-readability.md#error-bound-for-the-actual-sign). The receiver guesses the sign of $z$. Let $E$ be its positive-sign effect, $0\le E\le I$, and set
$$
 \ell_E(z)=
 \begin{cases}
  1-\langle\psi_z,E\psi_z\rangle,&z>0,\\
  \langle\psi_z,E\psi_z\rangle,&z<0 .
 \end{cases}
$$
The high-signal coefficient exists and is the optimum of a flat-weight loss:
$$
 \lim_{s\to\infty}s P_{\rm err}^{\rm opt}(s)
     ={\cal C}:=\frac{1}{\sqrt{2\pi}}
        \inf_{0\le E\le I}\int_{\mathbb R}\ell_E(z)\,dz.
 \tag{1}
$$
The rescaled risk is the integral with the additional factor $\exp[-z^2/(2s^2)]$, divided by $\sqrt{2\pi}$. It increases with $s$ for each receiver. The optimal risk also increases and is bounded by the flat loss of the position-sign receiver. To identify the limit, take a weak-* accumulation point of almost minimizing effects. Each risk with a fixed finite $s$ is a trace-class pairing, hence continuous under this convergence. Monotonicity bounds the risk of the limiting effect at every finite $s$ by the limiting optimum. Taking $s$ to infinity by monotone convergence establishes the reverse inequality in (1).

The state family has a common momentum distribution independent of $z$ and no position–momentum covariance. The constant-momentum result of Roberson et al. thus gives homodyne as the optimal Gaussian receiver, including Gaussian feed-forward. Its sign risk is $\pi^{-1}\arctan(1/s)$ and its coefficient is $1/\pi$.

## Lower bounds from finite label intervals

For $L>0$, let
$$
 D_L=\int_{-L}^L \operatorname{sgn}(z)\,|\psi_z\rangle\langle\psi_z|\,dz .
$$
Restricting the loss integral gives an exact increasing sequence of lower bounds:
$$
 {\cal C}\ge\frac{L-\|D_L\|_1/2}{\sqrt{2\pi}}.
 \tag{2}
$$
Since $\operatorname{tr}D_L=0$, the optimal effect for the restricted integral is the positive spectral projection of $D_L$. The bounds tend to $\mathcal C$ as $L\to\infty$ by the same compactness argument as in (1).

For computation, choose the oscillator basis in which $\psi_0$ is the vacuum. The real coherent amplitude of $\psi_z$ is $z/2$. The number-basis entries vanish for even $m+n$ and for odd $m+n$ equal
$$
 (D_L)_{mn}=\frac{2\gamma((m+n+1)/2,L^2/4)}{\sqrt{m!n!}},
$$
where $\gamma$ is the lower incomplete gamma function. If $P_N$ projects onto levels $0$ through $N-1$, the trace norm truncation is bounded by
$$
 \|D_L-P_ND_LP_N\|_1\le4L\sqrt{\tau_N(L)},\qquad
 \tau_N(L)=\Pr\big\{\operatorname{Poisson}(L^2/4)\ge N\big\}.
 \tag{3}
$$
For each $z$ use the rank-one triangle inequality on the difference between the original and projected pure state, then integrate. The Poisson tail is largest at the ends of the label interval. When $N>L^2/4$, the first Poisson term in the tail divided by $1-L^2/[4(N+1)]$ is an elementary upper bound on $\tau_N(L)$.

An analytic bound independent of diagonalization is
$$
 {\cal C}\ \ge\ \frac{1}{\sqrt{2\pi}}\int_0^\infty
               \big[1-\sqrt{1-e^{-z^2}}\big]\,dz
        =0.2507520783\ldots .
$$
It is the previous comparison receiver that knows the magnitude of the kick, using the exact overlap. The finite interval bound (2) is sharper.

## Upper bounds from finitely many receiver modes

For the flat prior the signed state kernel is
$$
 K(x,y)=\int_{\mathbb R}\operatorname{sgn}(z)\psi_z(x)\psi_z(y)\,dz
       = e^{-(x-y)^2/8}\operatorname{erf}\!\left(\frac{x+y}{2\sqrt2}\right).
$$
This defines a bounded operator by comparison with Gaussian convolution. Write $B_0=\operatorname{sgn}(X)$ for the binary homodyne decision observable. For a finite-rank projection $P$ on localized modes that splits into positive- and negative-position supports, keep $B_0$ on its complement and use the sign of the matrix $PKP$ on its range. This gives the upper bound
$$
 {\cal C}\le \frac1\pi -
       \frac{\|PKP\|_1-\operatorname{tr}(B_0 PKP)}{2\sqrt{2\pi}} .
 \tag{4}
$$
Indeed, with decision observable $2E-I$, the flat risk change from $B_0$ is minus one half the pairing of the change with $K$. On the active finite span its optimum is the trace norm. The localized replacement is an ideal projective receiver.

In particular choose one normalized mode supported on $[1/2,2]$ and one on $[-1/2,0]$, positive constants on their respective intervals. Their $2$ by $2$ block has diagonal entries $a>0>d$ and off-diagonal entry $b>0$. The sign follows from the displayed kernel, since the cross block has positive position midpoint except on a null set. The gain in (4) is $\sqrt{(a-d)^2+4b^2}-(a-d)>0$. Thus a change on just two modes proves a strict limiting advantage over homodyne. The example gives an upper coefficient about $0.301577$.

The infimum of (4) over localized finite spans equals the coefficient in (1). To see this, start with any effect $E$ with finite flat risk. Choose a smooth real position cutoff $w_R$ equal to one on $[-R,R]$, zero outside $[-2R,2R]$, with $0\le w_R\le1$ and $\|w_R'\|_2^2=O(1/R)$. Let $E_0$ be the homodyne positive-sign effect. The effect
$$
 E_R=w_R E w_R + (1-w_R^2)E_0
$$
is valid because $w_R$ commutes with $E_0$. The mean squared error of replacing $w_R\psi_z$ by $w_R(z)\psi_z$, integrated over $z$, is at most
$$
 \int |u|^2|\psi_0(u)|^2\,du\ \|w_R'\|_2^2=O(1/R).
$$
This follows from the $L^2$ translation bound for the cutoff. Applying Cauchy–Schwarz to the error amplitudes shows that the $w_R E w_R$ part of the integrated error has upper limit at most the original flat risk. The other part tends to zero, by domination with the integrable homodyne loss and pointwise convergence. Thus one may replace the receiver by one differing from homodyne only in a finite position window.

Inside that window approximate by increasing finite-dimensional subspaces, split at zero and dense on both pieces. Keep the homodyne decision on the orthogonal complement. The finite-dimensional receiver risks converge to the window-restricted receiver risk. Indeed the difference from homodyne is supported inside the window, and the integrand is dominated by a constant times the probability of $\psi_z$ lying in the window. This probability integrated over $z$ is exactly its length. Optimizing on each finite span can only lower its risk. This proves convergence of the upper scheme.

## Generator variance bound for arbitrary probes

A separate bound applies to any normal initial clock and reference state, even outside the Gaussian family. Let the unobserved kick be the unitary $e^{-izG}$, acting on the clock, with centered Gaussian label of standard deviation $s_z$. Every decoder based on subsequent clock operations induces a measurement on the kicked state and accessible reference. For two labels $z,-z$, purify the input to upper bound the available discrimination. For a fixed normal input the two purifications approach one another in norm as $z\to0$ by strong continuity. The comparison receiver told $|z|$ therefore still has positive average sign error. Exact sign recovery fails on this experiment even for a normal probe without a finite generator variance.

If the input has $\operatorname{Var}G\le K^2$ with $K>0$, the projective distance of the purifications is at most $2Kz$ for $z\ge0$ by their generator speed. Up to $z=\pi/(4K)$ their squared overlap is at least $\cos^2(2Kz)$. The binary comparison gives
$$
 P_{\rm err}^{\rm opt}\ge
 \int_0^{\pi/(4K)}\frac{e^{-z^2/(2s_z^2)}}{\sqrt{2\pi}\,s_z}
                              \big[1-\sin(2Kz)\big]\,dz.
 \tag{5}
$$
In particular the asymptotic lower coefficient in $K s_z P_{\rm err}^{\rm opt}$ is at least $(\pi/4-1/2)/\sqrt{2\pi}\simeq0.1138574$. For the canonical translation generator, a minimum-uncertainty Gaussian probe with position noise $1/(2K)$ and the receiver above gives upper coefficient $\mathcal C/2$ in those units. Thus the generator-variance requirement gives the correct inverse-resource order even allowing non-Gaussian probe states and entangled reference systems. The [energy-matched probe comparison](selector-gaussian-clock-energy-matched-sign-probe.md) shows that a non-Gaussian input with a suitable receiver improves the Gaussian coefficient itself. This bound uses the projective speed identity of [Anandan and Aharonov](https://doi.org/10.1103/PhysRevLett.65.1697).

## Numerical bracket

For (2), oscillator cutoffs of $N=90,180,320$ at $L=6,12,20$ gave lower values $0.258367848,0.258444688,0.258444916$. The trace-norm tail allowance in (3), divided by $2\sqrt{2\pi}$, was below $5\times10^{-28}$ at each of those cutoffs. For (4), normalized Legendre modes of degree at most three on cells of width $1/4$ in position windows of half-length $6,12,16$ gave upper values $0.258536933,0.258445186,0.258444926$. The largest window uses 512 modes.

For the upper matrix, ten-point Gauss quadrature per variable is exact on the product of the degree-three basis function with a Taylor polynomial of degree 16 in that variable. For complex displacement of modulus at most one from any real midpoint in either variable, the exponential factor in $K$ is at most $e^{1/8}$ in modulus. The error function has modulus at most $1+2|v|e^{v^2}/\sqrt\pi$ there, with $|v|\le1/(2\sqrt2)$ its imaginary argument. Hence $|K|<2$ on that circle and the one-variable Taylor remainder on a half-cell is at most $2(1/8)^{17}/(1-1/8)$. Cauchy–Schwarz for the normalized basis and exact quadrature of its square bound the double-integral entry error by four times the cell width times this remainder. At 512 modes the induced trace-norm allowance is below $2\times10^{-11}$. The computed matrix diagonalizations had Frobenius residuals below $8\times10^{-14}$ for these tests. With conservative rounding the resulting numerical bracket is approximately $[0.25844491,0.25844494]$, about an $18.8\%$ reduction in the coefficient compared with homodyne.
