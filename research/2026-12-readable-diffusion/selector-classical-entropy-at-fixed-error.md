# The sharp shared Shannon entropy at fixed reporting error

At PR #11's Gaussian covariance boundary, the leading shared Shannon entropy of a classical local simulator is
$$
\frac{(1-4\varepsilon)_+}{2}\,n\log n
$$
for $n$ reporting windows and a fixed total variation tolerance $\varepsilon>0$ on every setting pair. The four tolerances can be spent on different exceptional runs. On each such run a cheap Gaussian construction matches three of the pairs and assigns the remaining error to the fourth. A reverse bound shows that at least $1-4\varepsilon$ of the probability mass still requires the large shared register.

## Model and statement

Use the [classical local record model](selector-classical-register-gaussian-boundary.md#model-and-results) with one discrete shared label $\Lambda$ drawn before the settings, and independent private randomness at the two sites conditional on that label. The four targets are independent-window Gaussian pairs with marginal covariance $I_n$ and cross covariance $(-1)^{xy}I_n/\sqrt2$. Write $H_{\min}(n,\varepsilon)$ for the infimum of $H(\Lambda)$ in nats. No Gaussianity or moment assumption is imposed on the simulated transcripts. For every fixed $0<\varepsilon<1$,
$$
\lim_{n\to\infty}\frac{H_{\min}(n,\varepsilon)}{n\log n}
=\frac{(1-4\varepsilon)_+}{2}.
\tag{1}
$$
For $0<\varepsilon<1/4$ the minimum classical alphabet also satisfies
$$
\log M_{\min}=\frac n2\log n+O_\varepsilon(n).
\tag{2}
$$
For $\varepsilon\ge1/4$ a classical alphabet of size $\exp(O_\varepsilon(n))$ suffices. Thus the expected shared entropy and the worst-case shared register size differ at positive tolerances below $1/4$.

## A decoder from one set of typical reports

For any classical simulator draw all four hypothetical reports conditional on $\Lambda$, independently between the two sites. Define the concatenated Alice vector $A=(X_0,X_1)$ and the rotated Bob vector
$$
Z=((Y_0+Y_1)/\sqrt2,(Y_0-Y_1)/\sqrt2).
$$
In a same-run coupling to the target Gaussian for pair $(0,0)$, denote that exact pair by $G$. Use a maximal coupling of $G$ to the actual pair $(X_0,Y_0)$, so they disagree with probability at most $\varepsilon$. Check the typical length and signed-dot-product conditions of the [four-setting sum of squares](selector-classical-register-gaussian-boundary.md#compare-typical-data-at-all-four-settings), with tolerance $K\sqrt n$. On the coupling agreement event, pair $(0,0)$ passes these conditions except for the Gaussian tail probability. Each other pair fails with probability at most its own $\varepsilon$ plus its Gaussian tail probability. Consequently
$$
\mathbb P\bigl(G=(X_0,Y_0),\ \|A-Z\|^2\le R_n^2\bigr)
\ge1-4\varepsilon-24/K^2,\qquad
R_n^2=4(1+\sqrt2)K\sqrt n .
\tag{3}
$$
Pair $(0,0)$ uses its tolerance only once, in the coupling to $G$.

The register can decode the good part of (3) using a small list of centers for each label. Fix $\lambda$ and $\delta>0$. Call a vector $z$ heavy if the conditional law of $A$ gives its $R_n$-ball mass at least $\delta$. By conditional independence, the probability of $\|A-Z\|\le R_n$ with $Z$ light is at most $\delta$. Choose heavy centers separated by more than $2R_n$ until every heavy point is within $2R_n$ of one center. This process stops with at most $1/\delta$ centers because their $R_n$-balls are disjoint and each has mass at least $\delta$. The label alphabet is discrete, so the choices can be made separately for each $\lambda$.

For a heavy Bob vector let $J$ be the index of a nearby center, and add a default index for the other inputs. On the good event with heavy $Z$ the center is within $2R_n$ of $Z$ and within $3R_n$ of $A$. Its first Alice block and the inverse-rotated first Bob block estimate the pair $(X_0,Y_0)$ with squared error at most $13R_n^2$. Thus the decoder $\widehat G$ is a function of $(\Lambda,J)$, with $H(J\mid\Lambda)\le \log(1+\lceil1/\delta\rceil)$, and
$$
\mathbb P(\|G-\widehat G\|^2\le13R_n^2)
\ge p_n:=1-4\varepsilon-24/K^2-\delta .
\tag{4}
$$

The maximal Gaussian mass of a ball of squared radius $13R_n^2$ in $2n$ dimensions is at most $(C K/\sqrt n)^n$, by the Gaussian density and ball volume. Under the product law of $G$ and $\widehat G$ the success probability is at most this mass. Binary data processing of relative entropy gives
$$
H(\Lambda)+\log(1+\lceil1/\delta\rceil)
\ \ge\ I(G;\widehat G)
\ \ge\ p_n\left(\frac n2\log n-n\log(CK)\right)-\log2
$$
whenever the expression for the hit bound is below one and $p_n>0$. Take $K=\sqrt{\log n}$ and $\delta=1/\log n$ to obtain the lower bound in (1), with remainder $O_\varepsilon(n\log\log n)$ for $\varepsilon<1/4$. For a finite alphabet, the same success event belongs to the union of at most $M(1+\lceil1/\delta\rceil)$ balls, regardless of how the index is chosen. Taking $K,\delta$ fixed with $p_n>0$ gives the lower bound in (2).

## A mixture that spends each pair's error separately

There are four cheap component simulators, one for each omitted setting pair. For a fixed omitted pair, the three other pairs form a tree on the four hypothetical scalar outputs. Give the root a standard normal variable and generate a child's output as its parent's value multiplied by the signed target correlation on that edge, plus an independent centered normal of variance $1-r_*^2$. Its diagonal variances are one. The prescribed covariances hold on the three edges and the four-variable Gaussian covariance is positive definite. The omitted covariance is minus its target sign times $r_*^3$. Repeat independently over the $n$ windows.

For each such tree covariance $\Sigma$, split it as $\Sigma-hI+hI$ with fixed $h>0$ small enough. Use the first term as a shared latent Gaussian vector and the second as independent local noise. Each pair channel from this latent variable has conditional covariance $hI_{2n}$. The [single-codebook soft-covering bound](selector-classical-register-gaussian-boundary.md#one-finite-classical-codebook-works-for-all-settings) then supplies one finite classical codebook for all pairs. The information density has mean $O(n)$ and variance $O(n)$ since it is a sum of Gaussian quadratic forms with fixed parameters. Thus taking tolerance $\eta_n\to0$ as slowly as $1/\log n$ requires only $O(n)$ log alphabet for each cheap branch. This is a classical Gaussian instance of [channel resolvability](https://arxiv.org/abs/1208.4415). The use of nonuniform run-time flags is related to [variable-length resolvability](https://arxiv.org/abs/1701.08712).

Use the preceding full four-pair construction as the expensive component at accuracy $\eta_n$. Its log alphabet and entropy for a uniform index are $(n/2)\log n+o(n\log n)$ at this tolerance. Choose the shared flag for each cheap branch with probability $w_n=\min(1/4,\varepsilon-\eta_n)$, and use the expensive component with the remaining probability $1-4w_n$. Each pair has TV error at most $w_n+\eta_n\le\varepsilon$, because only its own omitted branch can spend the full error of one. The flag entropy is bounded independently of $n$. Weighting the component entropies proves the upper bound in (1). For $\varepsilon<1/4$, the earlier full-accuracy construction at fixed tolerance also gives the upper bound in (2).

At $\varepsilon=1/4$ a finite alphabet with log size $O(n)$ can use only the four cheap components. The omitted-pair Gaussian and its target have positive one-window density overlap $p_*>0$. Their $n$-window overlap is at least $p_*^n$. Simulate each tree law, including its omitted pair, to TV error at most $p_*^n/4$. The log alphabet remains $O(n)$ because the constant-noise Gaussian information densities have finite exponential moments near zero. A linear-in-$n$ threshold and exponential-size codebook in the soft-covering bound therefore give the required exponential accuracy. The equal mixture of the four components then costs at most $(1-p_*^n)/4+p_*^n/4=1/4$ in TV for every pair. The same construction meets any larger tolerance.

Standalone checks verified the heavy-center packing and discarded mass bound in 240 finite conditional distributions. They also verified the positive covariance matrices and the three preserved moments of all four Gaussian tree completions. These are checks of the register construction and reconstruction bound. The entropy law (1) follows from the analytic estimates above. It concerns a discrete classical shared register. A matching theorem for unrestricted quantum shared states would need a replacement for the conditional independence used in the packing argument.
