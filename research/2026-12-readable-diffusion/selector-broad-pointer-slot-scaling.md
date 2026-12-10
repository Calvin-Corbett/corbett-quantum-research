# Broad pointers and the coherence gain of a release slot

For the periodic two-guide detector, the leading gain over the slot-only timing coefficient has a definite broad-pointer scaling. If the release angle begins as $a x^p$ at a slot center, with $p>2$, both the coherent and classical coefficients approach one with a correction of order $(h/\sigma)^{2p/(2p-1)}$. The coherent correction is larger by the factor $2^{1/(2p-1)}$. For the quintic aperture this gives exponent $6/5$ and a factor $2^{1/5}\simeq1.1487$.

This extends the [periodic coefficient calculation](selector-periodic-release-slot-coherence-gain.md) for the continuum question in [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). The classical lower bound uses binary discrimination. The coherent construction uses a translation-covariant weighted square-root measurement and a matching positive upper envelope. [Helstrom](https://ntrs.nasa.gov/citations/19710027625), [Nakahira, Kato and Usuda](https://doi.org/10.1103/PhysRevA.91.012318).

## 1. The asymptotic statement

Use dimensionless release spacing one, with symmetric angle $\vartheta(1-x)=\pi/2-\vartheta(x)$. Assume the angle is monotone with bounded derivative, positive inside the cell, and $\vartheta(x)=a x^p+o(x^p)$ as $x\downarrow0$. The entire cell transfers into the two adjacent slots with amplitudes $\cos\vartheta(x),\sin\vartheta(x)$. Use the calibrated Gaussian pointer and the local slot centers from the previous calculation. The displacement in its coherent-state coordinates is $\lambda x$, where $\lambda=h/(2\sigma)$. Set
$$
 \ell=\lambda^{1/(2p-1)},\qquad \eta=\lambda\ell=\ell^{2p},
 \qquad u_{\rm cl}=(pa^2)^{-1/(2p-1)},\quad
 u_{\rm coh}=2^{1/(2p-1)}u_{\rm cl}.
$$
Let $f_{\rm cl},f_{\rm coh}$ denote the [bulk coefficients](selector-joint-slot-fine-clock-coefficient.md#3-a-finite-block-bracket-for-the-periodic-detector) for the dephased and coherent release receivers. Then
$$
 \begin{aligned}
 f_{\rm cl}&=1+(2-1/p)u_{\rm cl}\eta+o(\eta),\\
 f_{\rm coh}&=1+(2-1/p)u_{\rm coh}\eta+o(\eta).
 \end{aligned}                                               \tag{1}
$$
The fine-bin success is the corresponding coefficient times $\delta/h$ in the fine-grid limit. Equation (1) then describes the broad-pointer limit of that coefficient.

It suffices for (1) to keep the first two local Hermite modes. The translated Gaussian has coefficients $e^{-z^2/2}z^n/\sqrt{n!}$, with $|z|\le\lambda$ in the contributing slots. The omitted vector and its time derivative both have norm $O(\lambda^2)$ on a cell. Thus its positive variation envelope has trace per slot $O(\lambda^4)$. Combining that tail envelope with a bounded compressed upper envelope by the [two-part amplitude estimate](selector-periodic-release-slot-coherence-gain.md#3-correct-for-the-time-grid-and-pointer-truncation) adds at most $O(\lambda^2)=o(\eta)$ to the upper coefficient. The compressed lower measurements are valid on the full space.

## 2. Classical slots

The dephased coefficient is the trace of a single-slot envelope on $-1\le x\le1$ for the vectors $\cos\vartheta(|x|)\phi_x$. At $x=\pm\ell u$, binary discrimination on the two equally weighted hypotheses gives the lower coefficient
$$
 \cos^2\vartheta(\ell u)\bigl(1+\sqrt{1-e^{-4\lambda^2(\ell u)^2}}\bigr)
   =1+\eta(2u-a^2u^{2p})+o(\eta).
\tag{2}
$$
The maximum in $u$ is attained at $u_{\rm cl}$.

For the upper bound on the compressed receiver use the diagonal envelope with entries $1+\eta H$ and $\eta B$. For $x=\ell u$ the rank-one condition, expanded on compact $u$ sets, is
$$
 1+\eta(-H-a^2u^{2p}+u^2/B)+o(\eta)\le1.
$$
Set $B=u_{\rm cl}$ and $H=(1-1/p)u_{\rm cl}+\varepsilon$, with a fixed $\varepsilon>0$. The function $u^2/B-a^2u^{2p}$ is maximized at $u_{\rm cl}$ and its maximum equals $(1-1/p)u_{\rm cl}$. This bounds the near-center region strictly. For $|x|\ge M\ell$, the deficit of the first entry is at least $c|x|^{2p}$ because of the aperture profile. The second entry contributes at most $C\lambda^2 x^2/\eta$. Their ratio is at most $C M^{-(2p-2)}$. Choose a fixed large $M$ to bound the remaining region, then let $\varepsilon\downarrow0$. The trace $1+\eta(H+B)$ matches (2).

## 3. Coherent slots

Use the Fourier representation of the full slot lattice from the [periodic calculation](selector-periodic-release-slot-coherence-gain.md#2-bounds-on-the-infinite-periodic-array). Around one slot center, select the two times $x=\pm\ell u$. Let $v_\pm(\theta)$ be the compressed two-mode vectors in Fourier space and put $S(\theta)=(v_+v_+^\dagger+v_-v_-^\dagger)/2$. The two seeds $S^{-1/2}v_\pm/\sqrt2$ obey the pointwise frame inequality. Their translated measurement effects therefore have total at most identity. The success per unit cell is at least $(\int\operatorname{tr}\sqrt S\,d\theta/(2\pi))^2$ by Cauchy–Schwarz on their two weighted overlaps.

Write $b=a u^p$. At the two times the neighboring-slot amplitude is $\sqrt\eta\,b_\lambda$ with $b_\lambda\to b$. The first Hermite components in the central slot are $\pm\eta u+o(\eta)$. The neighbor's first-mode amplitude is $O(\lambda\sqrt\eta)=o(\eta)$, as $p>1$. Consequently
$$
 \operatorname{tr} S=1+2\sqrt\eta\,b_\lambda\cos\theta+o(\eta),
 \qquad \sqrt{\det S}=\eta u+o(\eta)
$$
uniformly in angle, absorbing the central amplitude $\cos\vartheta(\ell u)=1+O(\eta)$ into the coefficient $b_\lambda$. The determinant follows from the determinant of the two state columns, whose first-order terms of opposite sign have size $\eta u$. For a positive two-by-two matrix, $\operatorname{tr}\sqrt S=(\operatorname{tr}S+2\sqrt{\det S})^{1/2}$. The linear term in $\cos\theta$ has zero mean and the quadratic term has mean $-\eta b^2/4$. The measurement bound is thus
$$
 1+\eta(2u-a^2u^{2p}/2)+o(\eta),
                                                               \tag{3}
$$
maximized at $u_{\rm coh}$.

For the matching upper bound use the positive diagonal Fourier symbol
$$
 Y_{00}(\theta)=1+\sqrt\eta\,\Lambda\cos\theta+\eta H,\qquad
 Y_{11}(\theta)=\eta B,
 \qquad
 \Lambda=a u_{\rm coh}^{p},\quad B=u_{\rm coh}.
                                                               \tag{4}
$$
Its mean trace is $1+\eta(H+B)$. The rank-one dominance criterion is the integral of $v^\dagger Y^{-1}v$ at most one. At nearest-center distance $x=\ell u$, expansion of that integral gives
$$
 1+\eta\bigl[\Lambda^2/2-H-\Lambda a u^p+u^2/B\bigr]+o(\eta)
                                                               \tag{5}
$$
uniformly on bounded $u$ sets. In the ground component, the product of the two slot amplitudes multiplies the first harmonic of $Y_{00}^{-1}$. This produces the term $-\Lambda a u^p$. In the first Hermite component the central displacement gives $u^2/B$. The bracket in (5) is nonpositive with $H=(1-1/p)u_{\rm coh}$. Indeed the maximum of $u^2/B-\Lambda a u^p$ is at $u_{\rm coh}$ and $pa^2 u_{\rm coh}^{2p-1}=2$. Add a fixed positive $\varepsilon$ to $H$ to absorb the asymptotic remainder.

For $M\ell\le x\le1/2$, the product of the two slot amplitudes is at least $c x^p$. The ground contribution is at most $1-\Lambda c\sqrt\eta\,x^p+\eta(\Lambda^2/2-H)+o(\eta)$ uniformly. This follows by expanding the inverse of (4), with the Gaussian corrections to the ground norm of order $O(\lambda^2)$. The first-mode contribution is at most $C\lambda^2 x^2/\eta$, since the neighboring amplitude is $O(x^p)$. Its ratio to the negative term is bounded by $C M^{-(p-2)}$. The remaining constant satisfies $H-\Lambda^2/2\ge(1-2/p)u_{\rm coh}>0$. Thus the rank-one inequality holds throughout the cell for sufficiently small $\lambda$ after choosing $M$ large. Letting $\varepsilon\downarrow0$ gives the trace matching (3). This finishes (1).

The result uses a power-law onset of the release angle at each center. The quintic has $p=3$ and $a=5\pi$, giving the two correction coefficients $0.4446072578$ and $0.5107196256$ in units of $\eta=(h/(2\sigma))^{6/5}$. The [infinitely flat ramp calculation](selector-flat-ramp-broad-pointer-scaling.md) gives the corresponding logarithmic asymptotic when all endpoint derivatives vanish. Strict finite-width gains for nearby smooth ramps still follow from the earlier fixed-width continuity bound.

## 4. Independent checks

I evaluated the two-state classical lower bound and the Fourier measurement lower bound at their asymptotically selected times using the exact quintic and Gaussian amplitudes. I also checked the proposed diagonal upper symbols at finite widths by scalar maximization. The upper angular integrals in (4) use the constant and first Fourier coefficients of $1/(A+B_0\cos\theta)$, computed in closed form. Adding the omitted-mode trace allowance gives the following numerical brackets for the scaled correction $(f-1)/\eta$.

| $\sigma/h$ | Classical slots | Coherent slots |
| ---: | ---: | ---: |
| 4096 | $[0.45576,\,0.46221]$ | $[0.52530,\,0.53399]$ |
| 32768 | $[0.45209,\,0.45372]$ | $[0.52054,\,0.52314]$ |
| 262144 | $[0.44960,\,0.45009]$ | $[0.51729,\,0.51820]$ |

The numerical checks are of the specified certificates. They illustrate slow approach to the coefficients in (1) because the sampled time moves on the scale $\lambda^{1/5}$. The bounds and asymptotic equality above follow from the analytic dominance and measurement arguments.
