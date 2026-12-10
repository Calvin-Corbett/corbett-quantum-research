# Shared memory for approximate Gaussian records near the covariance boundary

The [Gaussian shared-entropy bound](selector-gaussian-covariance-boundary.md) assumes exact local increment laws. A local repair makes it stable under total variation error without any moment assumption on the approximating detector. For Gaussian approximating detectors there is a stronger bound, which matches the squeezed-pair construction up to a constant per reporting window.

## Finite reports and a robust entropy bound

Fix $n$ reporting windows. At each of the four setting pairs the target transcript is $n$ independent centered Gaussian pairs with unit marginal variances and correlation $(-1)^{xy}r$, where $0\le r\le1/\sqrt2$. Use one normal bipartite state independent of the settings, with arbitrary local POVMs on the complete finite transcripts. Suppose each reported pair law has total variation distance at most $\varepsilon$ from its target. The report itself may have heavy tails, atoms or dependence between windows. Write $S_A,S_B$ for the two entropies of the shared state in nats.

For $Z\sim\chi_n^2$ and $0<\eta<1$ define
$$
m_n(\eta)=\frac1n\mathbb E[Z\,\mathbf1_{\{Z>q_{1-\eta}\}}],
$$
where $q_{1-\eta}$ is the $1-\eta$ quantile of $Z$. For $0<3\varepsilon<1$ put $r_{\rm eff}=(r-2m_n(3\varepsilon))_+$. Then on each side,
$$
\min(S_A,S_B)\ \ge\ \frac n2\log\frac1{1-2r_{\rm eff}^2}.
\tag{1}
$$
The estimate only uses the observed total variation errors. It needs no second-moment bound on the unprocessed reports.

## Repair the marginals locally

Each original local marginal is within $\varepsilon$ of the standard Gaussian vector law $\gamma_n$, by projection from the pair law. No signaling makes this marginal common across the other party's settings. Fix each local POVM output marginal $P$ in turn. Let $P\wedge\gamma_n$ be the common submeasure formed by the minimum of the two densities with respect to their sum. Given the observed vector, retain it with probability equal to the common submeasure's density relative to $P$. Otherwise draw from the remaining part of $\gamma_n$, normalized. This is a local maximal coupling kernel from $P$ to $\gamma_n$ and changes the vector with probability at most $\operatorname{TV}(P,\gamma_n)$. It also applies when the original report is atomic.

Use the two local kernels with independent private randomness on each pair. The resulting transcript is still produced by local POVMs on the same shared state. Its local marginals are exactly $\gamma_n$, so all $n$ coordinates at a site are independent standard Gaussians. Its joint distance from the original pair law is at most $2\varepsilon$ by the probability that at least one vector is changed. Hence its distance from the target is at most $3\varepsilon$. Repair is done to the whole vector, so this error has no factor of $n$.

## Recover the covariance score after repair

Compare a repaired pair $(X,Y)$ to the target $(X',Y')$ by a maximal coupling of their joint transcript laws. They can differ on a set of probability at most $\eta=3\varepsilon$. On that set use $|X\cdot Y|\le(\|X\|^2+\|Y\|^2)/2$ and the same bound for the target. Each of the four squared lengths has the $\chi_n^2$ distribution, so its expectation restricted to a set of probability $\eta$ is at most $n m_n(\eta)$. Thus each coordinate-averaged cross moment differs from its target by at most $2m_n(\eta)$. The averaged raw covariance score is at least $4r-8m_n(\eta)$. The entropy argument for [exact Gaussian marginals](selector-gaussian-covariance-boundary.md#an-entropy-bound-for-many-exact-gaussian-windows) uses just this averaged score after clipping and so gives (1).

For an explicit estimate, integrating the upper quantile bound from the [Laurent–Massart chi-square tail](https://doi.org/10.1214/aos/1015957395) gives, with $u=1+\log(1/\eta)$,
$$
m_n(\eta)\le \eta\left[1+2\sqrt{u/n}+2u/n\right].
$$
For large $n$ the vector norm averages the Gaussian tails. For a single window this still gives a bound of order $\eta\log(1/\eta)$. At the endpoint $r=1/\sqrt2$ it implies diverging shared entropy as the reporting accuracy improves. For example, with one window and one local oscillator per party, the fixed-energy obstruction becomes a necessary mean excitation of order at least $[\varepsilon\log(1/\varepsilon)]^{-1/2}$, using the bosonic entropy bound in the preceding work.

## A Gaussian construction at finite accuracy

Take the [single squeezed pair per window](selector-gaussian-covariance-boundary.md#a-one-pair-realization-below-the-boundary) with correlation $r'<r$ and repeat it independently. The relative entropy from one target pair to one squeezed pair is
$$
D(G_r\|G_{r'})=
 \frac{r'(r'-r)}{1-r'^2}+
 \frac12\log\frac{1-r'^2}{1-r^2}.
$$
It is the same for both correlation signs. As a function of $r$ at fixed $r'$, the first derivative vanishes at $r=r'$, and the second derivative is $(1+r^2)/(1-r^2)^2\le6$ on this parameter range. Thus the product pair has relative entropy at most $3n(r-r')^2$. By Pinsker's inequality choose $r-r'=\varepsilon\sqrt{2/(3n)}$ to fit the desired total variation budget near the boundary.

At $r=1/\sqrt2$ this takes shared entropy at most
$$
\frac n2\log\frac{\sqrt n}{\varepsilon}+O(n)
\tag{2}
$$
on each side. The general lower bound (1) and this upper bound agree to leading order $n\log(1/\varepsilon)/2$ whenever $\log n=o(\log(1/\varepsilon))$. For one window the mean excitation upper bound is $O(\varepsilon^{-1/2})$, matching the exponent in the general lower bound up to the logarithmic factor.

## A matching bound for Gaussian pair laws

Assume now that the approximating pair laws themselves are Gaussian, allowing arbitrary means and correlations between reporting windows. For a given setting pair, write $\Sigma$ for its $2n$-dimensional covariance and $\Sigma_0$ for the target covariance. For sufficiently small universal $\varepsilon$, the [Gaussian total variation theorem of Devroye, Mehrabian and Reddad](https://arxiv.org/abs/1810.08693) yields
$$
\|\Sigma_0^{-1/2}\Sigma\Sigma_0^{-1/2}-I\|_{\rm F}\le C\varepsilon.
$$
To use the equal-mean theorem when means differ, take the difference of two independent copies of each joint observation. The difference laws are centered and have covariances $2\Sigma$ and $2\Sigma_0$. Their distance is at most $2\varepsilon$ by the product coupling bound and data processing. The target covariance condition number is bounded uniformly on the entire range $0\le r\le1/\sqrt2$. Thus the unscaled covariance difference also has Frobenius norm at most $C\varepsilon$.

Center and whiten each site's Gaussian transcript using its own mean and marginal covariance. This is a local operation independent of the remote setting. The marginal covariances are within $C\varepsilon$ of the identity in Frobenius norm, so their inverse square roots are equally close. If the original cross block is $K_{xy}$, the whitened cross block is $A_x^{-1/2}K_{xy}B_y^{-1/2}$. Its difference from $(-1)^{xy}rI$ is still at most $C\varepsilon$ in Frobenius norm, by multiplication bounds and the preceding marginal estimates. After dividing the trace by $n$, the resulting error in the averaged cross covariance is at most $C\varepsilon/\sqrt n$.

The whitened marginals are exact independent unit Gaussian vectors. The entropy bound therefore applies with effective correlation $(r-C\varepsilon/\sqrt n)_+$. At the endpoint it gives the lower version of (2),
$$
\min(S_A,S_B)\ge \frac n2\log\frac{\sqrt n}{\varepsilon}-O(n).
$$
The order in (2) is thus sharp for Gaussian pair laws, even if the approximating detector has correlated or nonstationary windows. At fixed accuracy the [classical register analysis](selector-classical-register-gaussian-boundary.md) proves the sharp leading alphabet size for arbitrary classical local reports. It also gives a stronger lower bound if one quantum site's measurements are jointly measurable. The gap for unrestricted quantum records remains open.

Standalone calculations checked the chi-square envelope at 700 tail probabilities and dimensions. Gaussian likelihood calculations for $n$ between one and 4,096 confirmed that the squeezed construction stays within the pairwise error budget. The entropy bounds use the analytic comparison above.
