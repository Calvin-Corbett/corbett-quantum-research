# The classical register size at the approximate Gaussian boundary

At fixed small total variation error, a finite shared classical register needs $(n/2)\log n+O_\varepsilon(n)$ nats of capacity to simulate $n$ reporting windows at PR #11's Gaussian covariance boundary. This applies to arbitrary non-Gaussian local report laws using conditionally independent private randomness. A different lower bound applies to shared quantum states when one site's two settings are jointly measurable. For unrestricted quantum measurements the [general approximate entropy bound](selector-approximate-gaussian-memory.md) remains the available converse.

## Model and results

Set $r_*=1/\sqrt2$. The target for each pair $(x,y)$ of settings is $n$ independent centered unit-variance Gaussian pairs with correlation $(-1)^{xy}r_*$. Assume the four observed pair laws are each within $\varepsilon$ of their targets in total variation. This is a finite-window problem with the same local device and shared preparation at all four settings.

In the classical model the sites share a discrete label $\Lambda$ in advance. Given that label they use independent private randomness to generate their local reports, with the local rule chosen by the local setting. Let $M$ be the size of the shared alphabet. For fixed $0<\varepsilon<1/9$, the minimum alphabet size satisfies
$$
\log M=\frac n2\log n+O_\varepsilon(n).
$$
No moment bound on the approximate reports is needed. The lower bound also gives a Shannon entropy cost for a nonuniform register, with a factor for the allowed fraction of exceptional runs.

For a shared quantum state, suppose Bob's two complete report POVMs come from one parent POVM with two vector outputs. Then his finite local dimension must satisfy $\log d_B\ge(n/4)\log n-O_\varepsilon(n)$ for fixed sufficiently small error. There is a corresponding von Neumann entropy bound. This compatibility hypothesis concerns the settings at one site and leaves Alice's two measurements arbitrary.

## Compare typical data at all four settings

Whenever a common joint probability space for $(X_0,X_1,Y_0,Y_1)$ is available, consider the following good event. Each squared length is at most $n+K\sqrt n$, and each of the four signed dot products $(-1)^{xy}X_x\cdot Y_y$ is at least $r_*n-K\sqrt n$. Here $K>0$ is a fixed tolerance. For the target pair law the squared lengths have variance $2n$ and the signed dot product has variance $(1+r_*^2)n$. Chebyshev and a union bound give probability at most $6/K^2$ of failure for the three conditions tested on a given pair. Under the approximate laws, the four-pair good event therefore fails with probability at most $4\varepsilon+24/K^2$. This argument puts the error in the probability of failing a collective test.

On the good event the exact sum-of-squares identity is
$$
\begin{aligned}
D
&=\left\|X_0-\frac{Y_0+Y_1}{\sqrt2}\right\|^2
 +\left\|X_1-\frac{Y_0-Y_1}{\sqrt2}\right\|^2\\
&=\|X_0\|^2+\|X_1\|^2+\|Y_0\|^2+\|Y_1\|^2
       -\sqrt2\sum_{x,y}(-1)^{xy}X_x\cdot Y_y\\
&\le 4(1+\sqrt2)K\sqrt n .
\end{aligned}
\tag{1}
$$
The same $D$ is obtained with $X$ and $Y$ interchanged. The extensive terms cancel at $r_*$, so the residual squared distance is on the scale $\sqrt n$, even at fixed total variation tolerance. This step uses the joint comparison and does not require an expectation of the approximate raw dot products.

## The sharp classical register size

For a classical shared label, construct all four hypothetical outputs by drawing from each site's conditional laws given $\Lambda$. The draw at each site is independent of the other site conditional on $\Lambda$. From the same label draw fresh independent copies of both sites' full hypothetical outputs, denoted by primes. Use the decoder
$$
\widehat X_0=(Y_0'+Y_1')/\sqrt2,\qquad
\widehat Y_0=(X_0'+X_1')/\sqrt2 .
$$
The new tuple using the unprimed Alice and primed Bob has the same pair marginals as before. The tuple with the primed Alice and unprimed Bob also has them. Apply (1) to each tuple and use the union bound. The squared error in estimating the actual pair $(X_0,Y_0)$ is at most $D_*=8(1+\sqrt2)K\sqrt n$ with probability at least $1-8\varepsilon-48/K^2$.

Couple the actual pair to an exact target Gaussian pair $G\in\mathbb R^{2n}$, with mismatch probability at most $\varepsilon$. Choose the coupling kernel from the actual pair with independent extra randomness. Given $\Lambda$, the resulting $G$ is still independent of the fresh decoder output $\widehat G=(\widehat X_0,\widehat Y_0)$. Thus
$$
\mathbb P(\|G-\widehat G\|^2\le D_*)\ge
p=1-9\varepsilon-48/K^2 .
$$
Choose $K$ large enough that $p>0$.

For the full-rank target, the Gaussian density bound and the volume of a $2n$-dimensional ball give
$$
\sup_g\mathbb P(\|G-g\|^2\le D_*)\le
\left(\frac{C D_*}{n}\right)^n.
\tag{2}
$$
Indeed the target covariance determinant is $(1-r_*^2)^n$, and the ball of squared radius $D_*$ has volume $\pi^n D_*^n/n!$. If $\Lambda$ has at most $M$ values, drop the factors $\mathbb P(\Lambda=\ell\mid G)$ from the success probability and sum the decoder's hit measure over all $\ell$. Conditional independence then bounds the success probability by $M$ times (2). This gives $\log M\ge(n/2)\log n-O_\varepsilon(n)$.

For a nonuniform discrete register, one can instead use $H(\Lambda)\ge I(G;\widehat G)$. The product of the two marginals has hit probability at most (2), so binary data processing of relative entropy gives $I(G;\widehat G)\ge p\log(1/\sup_g\mathbb P(\|G-g\|^2\le D_*))-\log2$. Taking $K$ to grow slowly, for example $K=\sqrt{\log n}$, gives
$$
\liminf_{n\to\infty}\frac{H(\Lambda)}{n\log n}\ge\frac{1-9\varepsilon}{2}.
$$
The alphabet and entropy bounds measure different aspects of the same shared register. A nonuniform register can spend less entropy on exceptional runs. A [sharper one-sample decoder and a four-branch construction](selector-classical-entropy-at-fixed-error.md) determine the exact leading Shannon entropy at fixed error.

## One finite classical codebook works for all settings

For the upper bound first reduce the target correlation to $r'=c/\sqrt2$ with $1-c=h=\varepsilon/\sqrt{3n}$. The product Gaussian TV estimate from [the finite-accuracy construction](selector-approximate-gaussian-memory.md#a-gaussian-construction-at-finite-accuracy) costs at most $\varepsilon/2$. To produce the reduced table, start with a latent $W=(W_0,W_1)$ consisting of two independent standard $n$-dimensional Gaussians. Alice uses $\sqrt c\,W_x$ and Bob uses $\sqrt{c/2}(W_0+(-1)^yW_1)$. Each adds independent standard Gaussian noise scaled by $\sqrt h$. Conditional on $W$ each pair is Gaussian with covariance $h I_{2n}$, and the unconditional pair covariance is the reduced target $\Sigma_{xy}$.

Replace this latent Gaussian by a fixed finite codebook. Draw $M$ latent vectors independently according to its law, then use a uniform shared index at run time. For any one pair channel $Q(\cdot\mid W)$ with unconditional law $P$, the expected distance between the codebook mixture and $P$ is at most
$$
\mathbb P\left(\log\frac{dQ(\cdot\mid W)}{dP}(U)>a\right)
 +\frac12\sqrt{\frac{e^a}{M}},
\tag{3}
$$
where $(W,U)$ follows the latent source and channel. To see this, split each likelihood at $e^a$. The omitted mean likelihood mass is the first term. The variance of the retained empirical mean, integrated against $P$, is at most $e^a/M$, because the squared retained likelihood is at most $e^a$ times the likelihood. This is a direct finite-dimensional form of the [soft-covering argument](https://arxiv.org/abs/1208.4415).

The Gaussian log likelihood in (3) has mean
$$
I=\frac n2\log\frac{1-r'^2}{h^2}.
$$
Its centered part is half the difference of two squared Gaussian norms, the whitened output norm and the conditional noise norm. Each has variance $4n$, so the log-likelihood variance is at most $4n$ by Cauchy–Schwarz, uniformly in $h$. Take $a=I+O(\sqrt{n/\varepsilon})$ large enough to make the tail at most $\varepsilon/16$, and choose $M$ so that the second term is also at most $\varepsilon/16$. The expected sum of the four distances is then at most $\varepsilon/2$. Some common codebook therefore has distance at most $\varepsilon/2$ on every pair. With the initial Gaussian perturbation, all four reports meet the tolerance. For fixed $\varepsilon$,
$$
\log M\le I+O\bigl(\sqrt{n/\varepsilon}+\log(1/\varepsilon)\bigr)
      =\frac n2\log n+O_\varepsilon(n).
$$
The codebook is part of the fixed local measurement rules. Only its shared index is sampled at run time.

## A jointly measurable quantum side

If Bob has a parent POVM for $(Y_0,Y_1)$, use that POVM to produce both reports. Conditional on its outcome, couple the two possible Alice reports by drawing from her two conditional laws. This is a probability coupling for the proof, without requiring Alice to implement both settings. It preserves all four pair laws, so (1) holds with the same failure bound. Therefore Bob's actual parent outcome gives the estimate $\widehat X_0=(Y_0+Y_1)/\sqrt2$ with squared error at most $D_*/2$ except on probability $4\varepsilon+24/K^2$. Couple Alice's $X_0$ marginal to an exact standard Gaussian $G_A$ by local randomized postprocessing. The extra failure probability is at most $\varepsilon$. The resulting joint law of $(G_A,\widehat X_0)$ is a classical-quantum ensemble on Bob followed by a POVM.

In an $n$-dimensional Gaussian, the squared-radius $D_*/2$ small-ball probability is at most $(C D_*/n)^{n/2}$. With finite Bob dimension $d_B$, each conditioned density is bounded by the identity, so the estimate's success probability is at most $d_B$ times this Gaussian small-ball probability. Equivalently, drop the density from the trace against Bob's estimator POVM and integrate its trace measure, of total mass $d_B$. Thus $\log d_B\ge(n/4)\log n-O_\varepsilon(n)$ for fixed small positive error. The [Holevo bound](https://www.mathnet.ru/eng/ppi903) and binary relative entropy also give
$$
\liminf_{n\to\infty}\frac{S_B}{n\log n}\ge\frac{1-5\varepsilon}{4}
$$
by letting $K$ grow slowly. This is a further converse under one-sided measurement compatibility. The use of one parent POVM is the step that still needs a replacement for unrestricted quantum reports.

Standalone checks verified (1) on 1,000 trial vectors and compared random Gaussian codebooks for one and two windows. With one window the four sampling estimates of TV to the reduced Gaussian law were about $0.15$–$0.18$ at 64 shared values and $0.016$–$0.020$ at 4,096 values. The sharp large-window alphabet size follows from (2) and (3).
