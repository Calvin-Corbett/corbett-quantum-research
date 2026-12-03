# Compatible continuous records can require unbounded memory

## 1. A cut test for finite memory

The continuum question asks whether finitely many intervention times can be assembled into one realization. A distinct question is whether that realization can retain a uniformly finite memory. The usual quantum-comb memory cost distinguishes quantum memory from additional classical memory. See [Bisio et al., Memory cost of quantum protocols](https://arxiv.org/abs/1112.3853). Here both resources must be counted if they carry information across the cut.

Consider a record-only experiment with fixed external controls and no classical feedback from the first window to the second. Let $X,Y$ be functions of the output in the first and second windows, respectively. At their separating cut suppose the total persistent system is $D$ dimensional. The first stage supplies an unnormalized positive operator measure $\sigma(dx)$ on that memory and the second supplies a POVM $E(dy)$ on it. Thus their joint law is $\operatorname{tr}[\sigma(dx)E(dy)]$. A source of noise shared across stages, an externally stored prefix that is fed back, and preshared correlations with an apparatus used in the second stage must be included in the memory or excluded from the proposed realization. Fresh independent ancillas may be used freely.

For finite lists of bounded functions $f_j,g_k$, the matrix with entries $\mathbb E[f_j(X)g_k(Y)]$ factors through the $D^2$-dimensional operator space at the cut. Its rank is at most $D^2$. Finite classical memory with $m$ states alone gives rank at most $m$. This elementary factorization is the same principle underlying the rank bounds for finite-dimensional generators of classical output processes. [Identifiability and minimality bounds of quantum and post-quantum models of classical stochastic processes](https://arxiv.org/abs/2509.03004).

## 2. Exact obstruction for a readable continuous record

Let $Z$ be uniform on $[-\pi,\pi]$. Draw it once, independently of freely chosen external controls and of standard Brownian motion $W$. Emit the current $Y_t=Zt+W_t$. The continuous emitted path can be copied passively, while the drift $Z$ is a persistent unobserved variable. To include a quantum port, tensor the record model with an independently controlled finite-dimensional quantum system. For fixed controls this is a completely positive record instrument, obtained by multiplying the ordinary quantum map by the classical event probability. It has compatible reporting grids and a passive reader at the granularity of the emitted current. It does not assert that the reader reveals the unobserved drift.

Take two disjoint adjacent windows of length $\ell>0$ and let each window report its own increment divided by $\ell$, denoted $X_1$ and $X_2$. The second window reports changes relative to its own start, so its tester does not need the first window's observations as an input. Conditional on $Z$, they are independent normals with mean $Z$ and variance $1/\ell$. For indices $j,k=0,\ldots,r-1$, use $f_j(x)=e^{ijx}$ and $g_k(x)=e^{-ikx}$. The cut matrix is exactly

$$
C_{jk}=\mathbb E\!\left[e^{ijX_1}e^{-ikX_2}\right]
=\delta_{jk}\exp(-j^2/\ell).
$$

The diagonal follows from the Fourier coefficients of the uniform drift, with the positive Gaussian damping from both independent increments. Its rank is $r$ for every finite $r$. Hence no finite-dimensional persistent memory, quantum or classical, can realize this exact record law under the cut assumptions. No unbounded tester is used. If only finite readouts are admitted, approximate the bounded Fourier functions in mean by finite-valued functions of the two window increments. The resulting matrices converge entrywise, and for each fixed $r$ sufficiently accurate finite readouts retain the nonzero determinant. Thus the obstruction survives at arbitrarily fine finite resolutions, even though no single finite resolution certifies infinite memory by itself.

The control is to replace the latent drift by an equiprobable set of $m$ equally spaced values on the same angular interval. The first $m$ Fourier frequencies are then orthogonal on that set and give a rank-$m$ block, while the $m$-state classical implementation stores only the discrete drift. The effect arises from the support of the persistent variable and does not require the reader to disturb the record.

## 3. A finite comparison bound

Any proposed $D$-dimensional realization has a rank-deficient cut matrix when tested with $r=D^2+1$ of the above frequencies. The smallest singular value of the target matrix is $e^{-(r-1)^2/\ell}$. The spectral norm of its difference from any rank-deficient matrix is at least this smallest singular value, by testing a unit vector in the deficient matrix's kernel. If the real-valued two-window record laws are within total variation $\varepsilon$, each complex test matrix entry differs by at most $2\varepsilon$ because its test function has modulus one. The spectral norm of their difference is then at most $2r\varepsilon$. Consequently this experiment has the obstruction

$$
\varepsilon\ge \frac{e^{-(r-1)^2/\ell}}{2r},\qquad r=D^2+1.
$$

The bound concerns this fixed rank test and is not an optimal memory–accuracy law. It identifies a missing uniformity premise in any reconstruction of a fixed finite auxiliary memory from compatible finite-grid records. The process itself has a continuum realization with an unbounded classical memory, and the example does not obstruct conditioned dilation when such memory is admitted.
