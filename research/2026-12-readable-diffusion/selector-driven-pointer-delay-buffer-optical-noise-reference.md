# An optical noise reference can restore fast parity calibration

A [mixed Gaussian signal output](selector-driven-pointer-delay-buffer-gaussian-output-mixedness.md) forces exponential calibration waiting when only that output is available. Access to its optical noise reference can change the waiting order even if most of that reference is lost. In a two-mode squeezed model, the deciding condition for fixed losses is whether the receiver has a **pure Gaussian mode that carries some of the signal**. A lossy reference also admits a photon-count tag that restores polynomial waiting without mixing the two arms.

## A criterion for several accessible Gaussian outputs

Use the same diagonal pointer, count reports $K_n=J_n+H_{n-1}$, delayed clock rate $\alpha>0$ per bin, and fixed response cascade with $r$ stages, $k=2r+1$, and normalized response $Q_r$. Before adding optical noise the signal quadrature mean is $\sqrt U Q_r(t)$. Suppose the receiver sees finitely many white Gaussian optical ports. Given the genuine sign path their combined quadrature mean is $\sqrt U Q_r(t)\boldsymbol d$ with fixed real vector $\boldsymbol d$. The covariance is constant in time, independent of the sign path, and specified per normalized real temporal mode in vacuum units.

Williamson reduction gives independent thermal covariance blocks $\nu_j I_2$, $\nu_j\ge1$. A phase rotation of each port aligns its transformed signal with the real quadrature and gives mean $g_j\sqrt U Q_r(t)$ there. Assume at least one transformed signal gain is nonzero. The transformation is the same on every temporal mode and respects time support as a field-algebra transformation. A joint operation on finitely many chosen temporal modes is enough for the photon receiver below; the output algebra comparison applies to arbitrary causal normal receivers. [Simon, Mukunda and Dutta, symplectic covariance normal forms](https://doi.org/10.1103/PhysRevA.49.1567).

If some $g_j\ne0$ has $\nu_j=1$, the [vacuum receiver](selector-driven-pointer-delay-buffer-quantum-receiver.md) on that port gives $W(\varepsilon)=O(\varepsilon^{-k})$. Conversely the full output is obtained from the virtual coherent ports with the same means by independent Gaussian displacement noise and the inverse Gaussian transform. The virtual coherent signals can be combined into one with strength $U\sum_jg_j^2$. It follows from the all-receiver vacuum bound that $W(\varepsilon)=\Omega(\varepsilon^{-k})$. The simulation is local in time: on each thermal port add independent classical displacement of covariance $(\nu_j-1)I_2$ to the coherent port. This gives the factorized Gaussian characteristic functional on every finite set of temporal modes. The same Weyl representation as in the [scalar Gaussian comparison](selector-driven-pointer-delay-buffer-gaussian-output-mixedness.md#a-gaussian-record-that-can-simulate-any-receiver) implements the independent white displacements on the full causal algebra. This domination also carries over the impossibility of any finite conclusive zero-error decision with the always-on hidden clock.

If every signal-bearing port is mixed, discard pure ports with zero signal. Write
$$
 v_j=\nu_j-\nu_j^{-1},\qquad
 v_{\rm eff}=\left(\sum_{g_j\ne0}g_j^2/v_j\right)^{-1},\qquad
 h_{\rm eff}=\left(\sum_{g_j\ne0}g_j^2/\nu_j\right)^{-1}.
$$
The product of classical Gaussian simulations of the thermal ports gives records with means $g_j\sqrt U Q_r$ and independent noise variances $v_j$. Whitening and rotating these records gives the scalar record of mean $\sqrt U Q_r$ and noise variance $v_{\rm eff}$, plus independent signal-free noise. Homodyne on the same ports gives the analogous record of variance $h_{\rm eff}$. Hence, with $C_r$ the [unit-noise homodyne coefficient at strength $U$](selector-driven-pointer-delay-buffer-gaussian-output-mixedness.md#output-model-and-result),
$$
 C_r v_{\rm eff}
 \le \liminf_{\varepsilon\downarrow0}\varepsilon^k\log W(\varepsilon)
 \le \limsup_{\varepsilon\downarrow0}\varepsilon^k\log W(\varepsilon)
 \le C_r h_{\rm eff}.
 \tag{1}
$$
For fixed signal and noise parameters, the pure signal-bearing block gives the polynomial regime, and fixed mixedness in all signal-bearing blocks gives the exponential regime. The conclusion requires finite port count and the stated white Gaussian covariance.

## Two-mode squeezed noise with independent vacuum losses

Prepare a two-mode squeezed vacuum in each real temporal mode. Displace the signal arm $A$ by the pointer mean, leaving the reference arm $B$ undisplaced, then pass each arm through a pure-loss channel with power transmission $\eta_A,\eta_B$. Write $\gamma=2\bar n+1>1$ for the initial marginal variance, $\mu=\gamma-1$, and $Z=\operatorname{diag}(1,-1)$. Replacing the lost fractions by independent vacuum fields gives output covariance
$$
 V=\begin{pmatrix}aI_2&cZ\\cZ&bI_2\end{pmatrix},\quad
 a=1+\mu\eta_A,\quad b=1+\mu\eta_B,\quad
 c=\sqrt{\eta_A\eta_B(\gamma^2-1)} .
$$
The displacement in $A$ is reduced by $\sqrt{\eta_A}$. The use of a displaced half of a two-mode squeezed field follows the usual optical Gaussian encoding. Here the displacement carries the continuum pointer trajectory. [Braunstein and Kimble, continuous-variable encoding with two-mode squeezed light](https://arxiv.org/abs/quant-ph/9910010).

A two-mode inverse squeeze with parameter $u$ specified by $\tanh(2u)=2c/(a+b)$ makes the blocks independent. Let $D=\sqrt{(a+b)^2-4c^2}$. The variances and real signal gains in the two resulting ports are
$$
 \nu_A=\frac{D+a-b}{2},\qquad \nu_B=\frac{D-a+b}{2},\qquad
 g_A=\sqrt{\eta_A}\cosh u,\quad g_B=-\sqrt{\eta_A}\sinh u.
 \tag{2}
$$
Indeed the cross covariance after the transformation is $c\cosh(2u)-(a+b)\sinh(2u)/2=0$. The difference of the diagonal variances is unchanged. Put $\eta_{\rm lo}=\min(\eta_A,\eta_B)$ and $\eta_{\rm hi}=\max(\eta_A,\eta_B)$. A useful identity is
$$
 \nu_{\min}-1=
 \frac{4\mu\,\eta_{\rm lo}(1-\eta_{\rm hi})}{D+2+|a-b|}.
 \tag{3}
$$
It follows by subtracting $(2+|a-b|)^2$ from $D^2$, then rationalizing $\nu_{\min}-1$.

For $0<\eta_A,\eta_B<1$ both variances are strictly above one, so (1) forces exponential waiting even with an arbitrary joint receiver. If one arm is lossless and the other has positive transmission, (2) gives a pure port with nonzero encoded signal and polynomial waiting. In particular with $\eta_A=1$ and reference transmission $\eta_B=\eta>0$, the pure port is $B$ after the inverse squeeze, with gain
$$
 g_B^2=\frac{\eta\bar n}{1+(1-\eta)\bar n}.
$
The original thermal signal marginal has not changed, and access to the reference has made a different part of the displacement readable. At $\eta=0$ the pure block carries no signal and the original single-port exponential law is recovered. With both arms lossless, both blocks are pure and their combined signal strength is $U\gamma$.

There is also a loss scale for a nearly ideal arm. Fix the other transmission in $(0,1)$ and let $d=1-\eta_{\rm hi}\downarrow0$. The more mixed port keeps a positive noise floor, while the nearly pure port of (3) has nonzero gain. Substitution in (2) and (3) gives
$$
 v_{\rm eff}\sim
 \begin{cases}
 4d,& \text{signal arm approaching unit transmission},\\
 4(\gamma-1)d/(\gamma+1),&\text{reference arm approaching unit transmission}.
 \end{cases}
 \tag{4}
$$
For example, if the signal arm approaches unit transmission, the nearly pure port has $g_B^2\to\eta_{\rm lo}\mu/[2+\mu(1-\eta_{\rm lo})]$ and $\nu_{\min}-1\sim 2d\,g_B^2$. Since $v_j\sim2(\nu_j-1)$ at $\nu_j=1$, the factor four follows. The other case uses $g_A^2\to\eta_{\rm lo}(2+\mu)/[2+\mu(1-\eta_{\rm lo})]$. The [uniform late-flip lower bound](selector-driven-pointer-delay-buffer-gaussian-output-mixedness.md#mixedness-that-decreases-with-target-error) can thus be applied with the variance (4). The [several-photon receiver](selector-driven-pointer-delay-buffer-multiphoton-mixedness.md) on the nearly pure port gives polynomial waiting when $d=O(\varepsilon^{k+\delta})$ for fixed $\delta>0$. Conversely $d\ge c\varepsilon^{k-\delta}$ gives superpolynomial waiting for all receivers. Loss proportional to $\varepsilon^k$ lies in the critical regime.

## The reference can be measured locally

Take $\eta_A=1$ and fix $0<\eta_B=\eta<1$. A fixed modewise Gaussian measurement of $B$ with Gaussian POVM seed covariance $\Gamma$ leaves $A$ with conditional covariance
$$
 V_{\rm cond}=aI_2-c^2 Z(bI_2+\Gamma)^{-1}Z.
$$
Its known displacement due to the reference outcome can be removed. The outcomes on $B$ themselves carry no pointer signal. [Giedke and Cirac, conditional Gaussian operations](https://arxiv.org/abs/quant-ph/0204085). [Mišta and Fiurášek, Gaussian measurement covariance](https://arxiv.org/abs/0805.3088).

The smallest determinant is attained by the heterodyne seed $\Gamma=I_2$. To see this, a seed of determinant larger than one can be scaled down in positive matrix order to a pure seed. Write the eigenvalues of a pure seed as $t,1/t$, and put $E=ab-c^2$. The conditional determinant is
$$
 \frac{E^2+aE(t+t^{-1})+a^2}{b^2+b(t+t^{-1})+1}.
$$
Its derivative in $t+t^{-1}$ has the sign of $(ab-E)(bE-a)$, which is positive here since $bE-a=\eta(1-\eta)\mu^2$. The minimum therefore occurs at $t=1$. Even then, the two conditional covariance eigenvalues equal
$$
 a-\frac{c^2}{b+1}=1+\frac{2(1-\eta)\mu}{2+\eta\mu}>1.
$$
Consequently this class of Gaussian reference tags leaves a fixed mixed signal field. An arbitrary subsequent causal receiver on the signal with such a tag still faces exponential waiting.

A photon-number tag can instead attain polynomial waiting with the same lossy reference. Select the same real temporal mode on both arms, using the [positive occupation weight with exact transient removal](selector-driven-pointer-delay-buffer-multiphoton-mixedness.md#a-temporal-mode-with-bounded-amplitude-on-every-flip-path). The signal displacement in this mode is $\beta$, bounded in magnitude by $a_s\asymp s^{k/2}$ for all histories in a window of duration $s$, with $\beta=\pm a_s$ on a constant sign. The undisplaced mode pair starts with photon numbers $(n,n)$ of probability $(1-t)t^n$, where $t=(\gamma-1)/(\gamma+1)$. After reference loss, a count of one means at least one photon was present in the signal before displacement. [Achilles, Silberhorn and Walmsley, heralded photon statistics from two-mode squeezing](https://arxiv.org/abs/quant-ph/0606170).

Choose a fair sign $d_0$ and displace the signal by $-d_0 a_s$ locally. Test the delivered reference for exactly one photon and the signal for vacuum. With remaining amplitude $\Delta=\beta-d_0 a_s$, the coincidence probability is exactly
$$
 \begin{aligned}
 \Pr(B=1,A=0)
 &=\sum_{n\ge1}(1-t)t^n\,n\eta(1-\eta)^{n-1}
        e^{-|\Delta|^2}\frac{|\Delta|^{2n}}{n!}\\
 &=(1-t)t\eta\,|\Delta|^2
          e^{-[1-t(1-\eta)]|\Delta|^2}.
 \end{aligned}
 \tag{5}
$$
The number tag is classical once measured, and the two optical arms need no joint operation. If the sign in the window is constant and equals $d_0$, (5) vanishes exactly. On the opposite constant sign it is asymptotic to $4(1-t)t\eta a_s^2$. A coincidence therefore reports $-d_0$. On any flip path the coincidence probability is $O(\eta a_s^2)$ since $|\Delta|\le2a_s$. With the usual alternate-bin $K_n=0$ gate and independently trained sign reference, accepted error is $O(\alpha s)$ plus training error. Choosing $s$ proportional to $\varepsilon$ gives $O(\eta^{-1}\varepsilon^{-k})$ waiting for the ideal photon measurements and fixed positive $\eta$. The lossless signal arm matters to the exact null in this test, since losing a signal photon could also create vacuum. The result restores polynomial waiting in the original delayed clock and remains subject to the finite-time zero-error obstruction from late hidden flips.

## Independent checks

Direct numerical symplectic diagonalization agreed with (2) and the symplectic eigenvalues of $i\Omega V$. For $\gamma=3$ some resulting variances and signal power gains are shown below.

| $(\eta_A,\eta_B)$ | $(\nu_A,\nu_B)$ | $(g_A^2,g_B^2)$ |
|---|---|---|
| $(1,0.2)$ | $(2.600000,1.000000)$ | $(1.111111,0.111111)$ |
| $(0.2,1)$ | $(1.000000,2.600000)$ | $(0.222222,0.022222)$ |
| $(0.7,0.6)$ | $(1.489244,1.289244)$ | $(0.929452,0.229452)$ |
| $(0.99,0.99)$ | $(1.019608,1.019608)$ | $(1.941733,0.951733)$ |

With the other transmission held at $0.2$ and $d=10^{-4}$, numerical $v_{\rm eff}/d$ was $3.999800$ for the nearly ideal signal and $2.000075$ for the nearly ideal reference, approaching the limits four and two. A numerical scan over squeezed Gaussian measurement seeds agreed with the heterodyne minimum. Direct sums over the lossy reference number distribution agreed with the closed expression in (5) to relative error below $10^{-12}$ across the checked parameters.
