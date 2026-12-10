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

## 4. Finite-horizon approximation

Fix a duration $T>0$. The scaled endpoint is $Y_T/\sqrt T=\sqrt T Z+N$, with $N$ standard normal and independent of $Z$. The bridge $(Y_t-(t/T)Y_T)_{0\le t\le T}$ is independent of both the endpoint and the drift. Thus the waveform law is recovered from the endpoint law by adding a common independent bridge. Total variation between any two such waveform laws equals total variation between their endpoint laws, by contraction in each direction.

For fixed $T$, Theorem 1 of [Ma, Wu, and Yang, *On the best approximation by finite Gaussian mixtures*](https://arxiv.org/abs/2404.08913) applies to the mixing law on $[-\pi\sqrt T,\pi\sqrt T]$. It gives a discrete mixing law on that interval with $O_T(\log(1/\varepsilon)/\log\log(1/\varepsilon))$ atoms for sufficiently small $\varepsilon$, achieving endpoint TV at most $\varepsilon$. Dividing those atoms by $\sqrt T$ gives a finite classical drift register of that size, and the same TV error over the full observed path. If the conditional quantum output is given by a common measurable state kernel of the path, then the same bound holds in trace distance for the joint classical–quantum output, by applying that kernel to both path laws. This step presumes the controller has no direct access to the latent drift beyond the path.

## 5. Long-horizon error with fixed memory

Let total duration be $2\ell$. Divide the support of $Z$ into $r$ equiprobable bins, extending the outer bins to infinity, and assign each normalized window increment to a bin. Under the target, couple both labels to the bin containing $Z$. Both normalized increments tend to $Z$ in probability as $\ell$ increases. Since $Z$ has zero mass on the finitely many bin boundaries, the binned target is within $\delta_{r,\ell}$ in TV of the uniform diagonal law, with $\delta_{r,\ell}\to0$ for fixed $r$.

For any model with persistent Hilbert space dimension $D$ across the cut, write the probability that both labels equal $i$ as $q_i=\operatorname{tr}(\sigma_i E_i)$, where $\sigma_i$ is the subnormalized cut state for the first label and $E_i$ is the second-window effect. As in the rank test, all persistent memory is counted, including any stored labels or feedback across the cut. With $p_i=\operatorname{tr}\sigma_i$, positivity gives $q_i\le p_i\operatorname{tr}E_i$. Since $\sum_i p_i=1$ and $\sum_i E_i=I_D$, the overlap of the binned model with the uniform diagonal law obeys
$$
\sum_i\min(1/r,q_i)
\le \frac1{\sqrt r}\sum_i\sqrt{p_i\operatorname{tr}E_i}
\le \sqrt{D/r}.
$$
TV is one minus overlap for these finite laws. Contraction under binning and the triangle inequality give a waveform TV lower bound of $1-\sqrt{D/r}-\delta_{r,\ell}$. For each fixed $D$, first choose $r$ arbitrarily large and then take $\ell\to\infty$. The best achievable waveform TV error tends to one, even if the realization is optimized separately at each horizon. A selector requiring uniformly accurate records over unbounded horizons therefore needs memory that can grow with the horizon or a premise excluding records with persistent continuous drift.

## 6. Memory growth at a fixed error tolerance

Fix $0<\varepsilon<1$ and write $T=2\ell$. In the two-window coupling, condition on the normalized increment error $n$. The drift values for which adding $n$ crosses a particular internal bin boundary form an interval of length at most $|n|$. Since $Z$ has density $1/(2\pi)$ on its support and is independent of $n$, a union bound over both windows gives
$$
\delta_{r,\ell}\le C\frac{r-1}{\sqrt{\ell}},
\qquad C=\frac{\sqrt{2/\pi}}{\pi},
$$
using $\mathbb{E}|n|=\sqrt{2/(\pi\ell)}$ in each window. Set $a=1-\varepsilon$ and choose $r=1+\lfloor a\sqrt{\ell}/(2C)\rfloor$. If the waveform error is at most $\varepsilon$, Section 5 gives $\sqrt{D/r}\ge a/2$. In particular,
$$
D\ge \frac{a^2r}{4}\ge \frac{a^3}{8C}\sqrt{\ell}.
$$

For the upper bound, store the nearest midpoint $Z_m$ of $m$ equal drift intervals. The register is uniform and $\mathbb{E}|Z-Z_m|=\pi/(2m)$. The two endpoint laws use the same normal variance, so their TV is at most the expected TV between the coupled unit-variance Gaussians with means $\sqrt T Z$ and $\sqrt T Z_m$. The TV for two such Gaussians separated by $h$ is $2\Phi(|h|/2)-1\le |h|/\sqrt{2\pi}$, by integrating the standard normal density. Together with the common bridge this gives whole-path TV at most
$$
\frac{\pi\sqrt T}{2m\sqrt{2\pi}}.
$$
A classical $m$-state register can be realized as an $m$-dimensional diagonal quantum register. Thus for this record and each fixed $\varepsilon\in(0,1)$, the minimum total cut dimension grows as $\Theta_\varepsilon(\sqrt T)$. In bits or qubits of capacity, this is $\tfrac12\log_2 T+O_\varepsilon(1)$ in the time units of the model. This duration scaling holds even when the quantum realization is chosen separately for each horizon. The constants here do not establish a sharp joint dependence on duration and error.

## 7. Joint duration and accuracy bounds

Write $M=\pi\sqrt T$ for the radius of the scaled endpoint's mixing support and $L=\log(1/\varepsilon)$. The intermediate regime in Theorem 3 of [Ma, Wu, and Yang](https://arxiv.org/html/2404.08913v2#S3.SS1) gives a stronger upper bound than midpoint quantization when $T$ is large and the requested tolerance is small. Their local moment matching construction bounds $\chi^2$ by $\exp(-c m^2/M^2)$ for $3\sqrt\kappa M\le m\le\kappa M^2$, with universal constants $\kappa,c>0$. By Cauchy–Schwarz, TV is at most $\tfrac12\sqrt{\chi^2}$. Taking $m=\lceil K M\sqrt{1+L}\rceil$ with a sufficiently large universal $K$ achieves waveform TV at most $\varepsilon$ whenever $1+L\le c_0 M^2$ for a sufficiently small universal $c_0>0$ and $M$ sufficiently large. This gives a classical register of dimension $O(\sqrt{T(1+L)})$ in that regime, since the common bridge preserves the endpoint TV bound. The large-$m$ regime of the same theorem can be used when $L$ is larger.

The rank test also gives an accuracy-dependent quantum converse at each fixed $\ell>0$. Take $r=1+\lfloor\sqrt{\ell L/2}\rfloor$. If $D^2<r$, the argument in Section 3 gives waveform TV at least $e^{-(r-1)^2/\ell}/(2r)\ge \sqrt{\varepsilon}/(2r)$. This exceeds $\varepsilon$ whenever $2r\sqrt{\varepsilon}<1$, which holds for all sufficiently small $\varepsilon$ at fixed $\ell$. Thus $D\ge \sqrt r=\Omega_\ell(L^{1/4})$ as $\varepsilon\to0$. Combining this with Section 4 yields an explicit gap at fixed duration between the quantum lower bound $\Omega_T(L^{1/4})$ and the classical upper bound $O_T(L/\log L)$. The Gaussian-mixture approximation theorem applies on the construction side. The converse here allows general quantum memories and only uses the two-window cut.

## 8. A stronger fixed-duration converse

The Fourier frequencies in Section 3 can be kept below one, removing the frequency-dependent growth of the Gaussian damping exponent. Use $f_j(x)=e^{ijx/r}$ and $g_k(x)=e^{-ikx/r}$ for $0\le j,k<r$, with $r\ge2$. The new cut matrix is $AGA$ with $A_{jj}=\exp[-(j/r)^2/(2\ell)]$ and $G_{jk}=\mathbb{E}e^{i(j-k)Z/r}$. Its smallest eigenvalue is at least $e^{-1/\ell}\lambda_{\min}(G)$.

To bound the Gram eigenvalue, let $P(w)$ be any polynomial of degree at most $r-1$ with coefficient vector of Euclidean norm one. Write $B^2=\mathbb{E}|P(e^{iZ/r})|^2$. Divide $[-\pi,\pi]$ into $r$ equal intervals and choose a point $z_s$ from the middle half of each interval with $|P(e^{iz_s/r})|\le\sqrt{2r}\,B$. Such a point exists since the middle half has probability $1/(2r)$. For $w_s=e^{iz_s/r}$, distinct points have angular separation at least $\pi/r^2$ and at most $\pi$, so their chord distance is at least $2/r^2$. The sum of absolute coefficients of each Lagrange basis polynomial
$$
\prod_{t\ne s}\frac{w-w_t}{w_s-w_t}
$$
is at most $r^{2(r-1)}$, by multiplying the bounds $1+|w_t|=2$ for its numerator factors. Interpolating and bounding coefficient Euclidean norm by coefficient absolute sum gives
$$
1\le r\sqrt{2r}\,B\,r^{2(r-1)}.
$$
Taking the infimum of $B^2$ yields $\lambda_{\min}(G)\ge \tfrac12 r^{-(4r-1)}$ (conjugating the coefficient vector leaves the set of trial vectors unchanged).

If $D^2<r$, the rank-deficient comparison from Section 3 now gives waveform TV at least $e^{-1/\ell}/(4r^{4r})$. For fixed $\ell>0$ and sufficiently large $L=\log(1/\varepsilon)$, choose $r=\lfloor L/(8\log L)\rfloor$. Then $\ell^{-1}+\log 4+4r\log r<L$, so that this lower bound exceeds $\varepsilon$. Consequently
$$
D=\Omega_\ell\!\left(\sqrt{L/\log L}\right).
$$
For a purely classical register the cut rank is bounded by its number of states, so this same test requires $\Omega_\ell(L/\log L)$ states. This matches the classical construction in Section 4 in order at fixed duration. For quantum memory there is a square-root gap in dimension between the lower bound and the available classical construction.

## 9. Joint classical scaling in two accuracy regimes

Let $m$ count classical states across the cut, $T=2\ell$, and $L=\log(1/\varepsilon)$. For sufficiently large $T$, the diagonal Fourier test of Section 3 with $r=\lfloor\sqrt{\ell L/2}\rfloor$ rules out $m<r$ whenever $\log(2r)<L/2$. In particular this holds for $C_1\log(e+T)\le L\le c_1 T$, with a sufficiently large $C_1$ and sufficiently small $c_1>0$. The intermediate-regime construction of Section 7 gives the matching upper bound, so the minimum classical state count is $\Theta(\sqrt{TL})$ throughout this range.

To handle tighter tolerances, use the interpolation argument of Section 8 at grid frequency spacing $h=\tfrac12\min(1,\sqrt{\ell/r})$. Select the same nodes $z_s$ from the middle halves of the equally spaced intervals. Since $|z_s-z_t|\ge\pi|s-t|/r$ and $h|z_s-z_t|\le\pi$, the chord distance between $e^{ihz_s}$ and $e^{ihz_t}$ is at least $2h|s-t|/r$. Number the nodes from $0$ to $r-1$. The coefficient absolute sum of each interpolation polynomial is then bounded by
$$
\frac{(r/h)^{r-1}}{s!(r-1-s)!}
\le (4e/h)^{r-1}.
$$
The inequality uses $\binom{r-1}{s}\le 2^{r-1}$ and $(r-1)!\ge((r-1)/e)^{r-1}$. Thus the undamped Gram minimum eigenvalue is at least $[2r^3(4e/h)^{2(r-1)}]^{-1}$. Gaussian damping reduces this by at most the factor $e^{-(r-1)^2 h^2/\ell}$, whose exponent in magnitude is at most $r/4$. Including the $2r$ comparison factor from Section 3, there is a universal constant $C_2>0$ such that a model of cut rank less than $r$ has TV error at least
$$
\exp[-C_2 r\log(e+r/\ell)].
$$
For $L\ge c_1T$, choose $r=\lfloor c_2L/\log(e+L/T)\rfloor$ with a sufficiently small universal $c_2>0$. The exponent in magnitude is strictly less than $L$, so a classical model must have at least $r$ states. The large-$m$ branch of Theorem 3 cited in Section 7 gives the matching upper bound. Indeed, with $M^2=\pi^2 T$, taking $m=\lceil K L/\log(e+L/T)\rceil$ with sufficiently large fixed $K$ gives both $m\ge\kappa M^2$ and $m\log(m/M^2)\ge2L$. For the latter, writing $x=L/T$ shows that $\log[(K/\pi^2)x/\log(e+x)]$ is asymptotic to $\log(e+x)$ as $x\to\infty$, and increasing $K$ gives a uniform positive lower ratio for $x\ge c_1$. Hence in this range the minimum classical state count is $\Theta(L/\log(e+L/T))$.

For quantum memory the same rank tests bound $D^2$, and the duration lower bound in Section 6 still applies independently. Section 10 removes the logarithmic threshold in the classical lower bound.

## 10. Closing the classical crossover

A single test can collect the missing dimensions together. For an $r$-frequency cut matrix $C$ from the target, let $\widetilde C$ be the matrix from a candidate law of cut rank at most $q<r$. Let $P$ be the orthogonal projection onto the right kernel of $\widetilde C$. Write $v(x)=(e^{i\omega_j x})_{j=0}^{r-1}$. Since each integrand in the cut matrix is $v(x)v(y)^*$ and $\|v(x)\|_2=\sqrt r$, the scalar test $v(y)^*Pv(x)$ has absolute value at most $r$. Therefore a waveform error at most $\varepsilon$ gives
$$
(r-q)\lambda_{\min}(C)\le
\operatorname{tr}(PC)
=\operatorname{tr}[P(C-\widetilde C)]
\le 2r\varepsilon.
$$
Here positivity of $C$ holds for the drift model and $\widetilde C P=0$. The test acts on the observed pair in the final statistical comparison. It supplies no feedback across the cut.

Use integer frequencies as in Section 2. For $r=\lfloor\sqrt{\ell L/2}\rfloor$ and $q\le r/2$, the bound implies $\varepsilon\ge e^{-L/2}/4$. This contradicts $\varepsilon=e^{-L}$ whenever $L>2\log4$. For sufficiently large $T$, we therefore obtain $m=\Omega(\sqrt{TL})$ for a classical register and $D=\Omega((TL)^{1/4})$ for total quantum memory, uniformly for $L\ge\log 32$. In the intermediate regime the classical lower bound matches Section 7 without the logarithmic threshold used in Section 9.

Combining the two regimes gives the minimum classical state count for sufficiently large $T$ and all $0<\varepsilon\le1/32$, with constants uniform in $T$ and $\varepsilon$:
$$
m_{\min}(T,\varepsilon)=
\begin{cases}
\Theta(\sqrt{TL}),& \log 32\le L\le c_1T,\\
\Theta(L/\log(e+L/T)),& L\ge c_1T.
\end{cases}
$$
For any fixed tolerance above $1/32$ and below one, Section 6 gives $\Theta_\varepsilon(\sqrt T)$. A joint asymptotic where the allowed error tends to one is outside these statements. The sharper test still reads quantum memory through its operator-space dimension, so the quantum dimension gap remains.

## 11. What a readable pointer changes

Suppose the memory at the cut has an orthogonal pointer with projections $P_b$ of ranks $d_b$, and consider a nonselective copy of that pointer into an orthogonal register. When the copy is discarded, the memory channel is $\Delta(A)=\sum_b P_b A P_b$. A record law is *invariant under the copy at the cut* if inserting this channel before the second window preserves the full joint law of the two windows. This is an operational premise on the persistent memory. The ability to copy the current that has already been emitted does not imply it.

If the law is invariant, replace its cut state measure by $\Delta(\sigma(dx))$ and its future POVM by $\Delta(E(dy))$. The law is unchanged, because $\Delta$ is idempotent and self-adjoint for the trace pairing. The cut matrix now factors through the direct sum of operator spaces on the pointer sectors, of dimension $\sum_b d_b^2$. Thus the rank tests in Sections 8–10 apply with $q=\sum_b d_b^2$. In particular, if $D=\sum_b d_b$ and $d_{\max}=\max_b d_b$, then $q\le d_{\max}D$. The classical lower-bound orders therefore hold for total dimension $D$ whenever the largest coherent sector has bounded dimension, with the lower bound divided by at most $d_{\max}$.

In the rank-one case the full two-window law has an exact classical factorization with at most $D$ states. The joint measure of the first window and state $b$ is $\operatorname{tr}(P_b\sigma(dx))$. The conditional second-window law given $b$ is $\operatorname{tr}(P_bE(dy))$, normalized since $\operatorname{tr}P_b=1$. A diagonal drift register from Section 4 realizes this premise and supplies the matching upper bounds. This exact cut reduction concerns the two windows in the experiment, and a reduction at a single cut alone does not construct a simulator consistent across every possible cut.

There is a robust form. Let a candidate waveform law be within $\varepsilon$ of the drift target, and suppose inserting the copy and discarding it changes that candidate's full two-window law by TV at most $\eta$. The dephased candidate is within $\varepsilon+\eta$ of the target by the triangle inequality. Its cut rank still satisfies the sector bound, so the same lower bounds apply at tolerance $\varepsilon+\eta$. In particular, a candidate with rank-one sectors must pay classical memory costs at that enlarged tolerance. Any dimension advantage over those costs requires either coherent sectors of growing size or a copy disturbance large enough to invalidate the comparison at the original tolerance. This identifies a premise under which the classical answer carries over to the quantum selector, while leaving the unrestricted quantum question open.

## 12. Repeated pointer copies on a refining grid

Invariance under each single copy in the unmodified experiment need not survive repeated copies. Take a qubit prepared along the positive $x$ axis, evolve it by the identity, and measure $Z$ at the end. At the first cut use the pointer axis $b=(x+y)/\sqrt2$, and at the second use $a=(y+z)/\sqrt2$. A discarded pointer copy projects the Bloch vector onto its axis. The original vector $x$ has zero $z$ component, as do its individual projections onto $b$ and $a$. Consequently either insertion alone preserves the terminal measurement law. Inserting both in order gives the final Bloch vector $(a\cdot b)(b\cdot x)a$, with $z$ component $1/4$. The terminal positive-outcome probability changes from $1/2$ to $5/8$. All earlier emitted records can be deterministic, so this is also a joint-record counterexample.

A sufficient finite-grid premise is stability of the record law under inserting a copy at each cut **in the presence of copies already inserted at earlier cuts**. If the TV change at the $j$th insertion is at most $\eta_j$, telescoping bounds the distance between the original and fully copied records by $\sum_j\eta_j$. For rank-one pointers the fully copied experiment has a classical trajectory representation on that grid. Given the preceding pointer value, the instrument for the next interval assigns probabilities to its emitted record and next pointer value by applying the interval instrument to the corresponding rank-one state and taking the diagonal in the next pointer basis. These probabilities sum to one. This construction counts all persistent memory, as in Section 1, and allows fixed or externally supplied controls through the interval instruments.

For a continuum limit, consider nested dyadic reporting grids on $[0,T]$. A per-insertion bound $\eta_j\le K h^{1+\alpha}$ on a mesh of spacing $h$, with $\alpha>0$ and $K$ uniform over cuts and grids, gives total TV error at most $KT h^\alpha$. Hence the fully copied grid simulations converge on every fixed coarser reporting grid to the original law. If each fully copied simulation additionally defines a law on the same continuous path space, and the TV estimate holds on the full path, the estimate gives convergence there in TV as well. Grid marginal convergence alone yields neither that stronger TV statement nor a single grid-independent classical trajectory model. A continuum representation through the pointer still requires compatible intermediate dynamics or a separate extension argument. The qubit example shows why stability measured one copy at a time against only the untouched experiment cannot supply this premise.

## 13. A compatible continuous-time pointer instrument

A finite pointer can have nontrivial continuous-time dynamics and still satisfy the repeated-copy premise. Let $S_t$ be a finite-state continuous-time Markov chain with a fixed rate matrix $Q$ and maximal exit rate $\Lambda<\infty$. With a Brownian motion independent of the chain, emit
$$
Y_t=\int_0^t b(S_u)\,du+W_t,\qquad |b(i)|\le B .
$$
For an interval of length $t$, define $K_t(i,j;A)$ as the probability, starting from $S_0=i$, of $S_t=j$ and of the emitted increment path belonging to $A\subset C_0([0,t])$. The following maps on the pointer Hilbert space form a path instrument:
$$
\mathcal I_t(A)(\rho)=
\sum_{i,j}K_t(i,j;A)\,|j\rangle\langle i|\rho|i\rangle\langle j|.
$$
The positive coefficients give a Kraus representation for each event. Countable additivity follows from the path measures, and summing over final states and all paths gives trace preservation. To concatenate paths, leave the first segment unchanged and add its endpoint to the second increment segment. The chain's Markov property and independent future Brownian increments give, for consecutive cylinder events $A,B$,
$$
K_{s+t}(i,k; A\star B)
=\sum_j K_s(i,j;A)K_t(j,k;B).
$$
Here $A\star B$ is the event that the first segment is in $A$ and the rebased second segment is in $B$. Thus the corresponding instruments compose, with the same law for every time subdivision. Inserting or discarding a copy of the pointer at any cut leaves this law invariant. For the zero-length interval the identity on the diagonal pointer algebra gives the unit. This is an exact continuum realization for a particular finite-memory class.

One can also construct a grid simulator using the exact sampled transition matrices $e^{hQ}$ and a drift held constant at the most recently sampled state. Couple it to the continuous model using the same $S$. Conditional on $S$, the two waveform laws have deterministic piecewise constant drifts. On the common refinement of the chain jump times and the grid, the normalized increments have independent unit Gaussian noises, and the conditional bridges agree. The TV between the waveform laws conditioned on $S$ is therefore at most half the $L^2$ distance between the two drift functions, using the equal-covariance Gaussian TV bound. If the maximal grid spacing is $h$, the two drift functions can differ only on grid cells containing a jump. With $N_T$ jumps by time $T$, the total length of these cells is at most $hN_T$. Therefore the unconditional waveform TV is at most
$$
B\sqrt{h}\,\mathbb E\sqrt{N_T}
\le B\sqrt{h\Lambda T}.
$$
The same bound holds if the observed outputs include the pointer values on the grid, since those values coincide in the coupling. This verifies full-path approximation by one underlying compatible model. A fixed continuous static drift as in Section 2 falls outside this finite-state class, and the rank obstruction continues to apply there.

## 14. A compactness criterion for one continuum pointer

Consider one fixed external control schedule and nested dyadic grids $G_n$ of a fixed interval $[0,T]$. Suppose each grid has a causal classical realization with a common finite upper bound $m$ on pointer states. Precisely, at each cut the past pointer and record history and the future pointer and rebased record history are conditionally independent given the pointer at that cut. Rebasing subtracts the record value at the cut from the future record. Assume the observed laws on each fixed coarse grid converge, as the fine grid is refined, to the sampled marginals of a specified continuous-path law. The grid realizations themselves can vary with the mesh. Finally assume a uniform regularity estimate on the hidden dynamics:
$$
\Pr_n(S_s\ne S_t)\ \le\ \Lambda |t-s|,\qquad s,t\in G_n.
$$

There is then one continuous-record realization with at most $m$ pointer labels and almost surely finitely many pointer changes on $[0,T]$. To see this, label each grid's states in the same finite alphabet, padding with unused labels. On each fixed coarse grid the joint laws of labels and observations are tight because the observation marginals converge and the label space is finite. Weak compactness followed by diagonal extraction gives a single subsequence with compatible joint limits on all coarse grids. Apply the countable Kolmogorov extension theorem to their union $G$. Both compactness and the extension step use Polish finite-dimensional spaces. [Prokhorov and Kolmogorov extension theorems](https://arxiv.org/abs/1911.12979).

The finite-state cut property passes to this limit. For any label $i$, bounded continuous cylinder tests $f$ of the past, $g$ of the rebased future, and $I=\mathbf 1_{\{S_t=i\}}$, each fine-grid law satisfies
$$
\mathbb E[f g I]\,\mathbb E[I]=\mathbb E[f I]\,\mathbb E[g I].
$$
All terms converge since the labelled coordinate is discrete and rebasing is continuous on finite record coordinates. Bounded cylinder tests then determine the measures on the countable histories, giving the cut property at every $t\in G$. The observed marginal on $G$ is the restriction of the specified continuous-path law, so it has an almost surely unique continuous extension.

The pointer estimate also passes to $G$. On $G_n$, the number of adjacent label changes is nondecreasing under grid refinement and has expectation at most $\Lambda T$. Its limit is therefore finite almost surely. A finite-alphabet function on a dense ordered set with a bounded number of changes across finite partitions admits right and left limits at all interior times. Define the pointer on $[0,T)$ by its right limits and retain its given label at $T$. At each dyadic time $t<T$, the regularity estimate forces agreement with the right limit almost surely: along $t_k\downarrow t$, the indicators of disagreement converge almost surely and have expectations bounded by $\Lambda(t_k-t)$. Countability gives simultaneous agreement on $G$. The resulting pointer is right-continuous with left limits and has an expected number of changes at most $\Lambda T$.

For a cut off the grid, take dyadic cuts decreasing to that time. Finite past and future cylinder tests at real times can be approximated by tests at dyadic times from the right, choosing the approximating times on the appropriate side of each approximating cut. Continuity of the record and right continuity of the pointer give convergence of all four expectations in the cut identity by bounded convergence. At the right endpoint use the original dyadic cut. This proves the same conditional independence for the continuous-time histories. The argument supplies a realization for the fixed schedule and makes no selection of transition kernels simultaneously across alternative interventions. In particular, it adds an explicit uniform pointer regularity premise to the grid approximation criterion of Section 12.

## 15. One controlled instrument across reporting grids

A common set of interval kernels is a stronger and more directly testable premise than fitting a separate pointer model for each schedule. Fix a finite intervention menu and dyadic times. A word $u$ on $[s,t]$ specifies which menu entry is held on each of finitely many dyadic subintervals. For every sufficiently fine grid, suppose the simulator has the same finite label alphabet for all words and a kernel $K^u_{n,s,t}(i,dw,j)$ from each prepared input pointer label $i$ to the emitted increment path $w$ and output label $j$. Interpret grid paths by linear interpolation. Require the kernels to be local to the interval and its word, and to compose on aligned cuts by summing over the intervening pointer and concatenating the two increment paths. In particular, an interval prefix kernel is independent of how its control word is later extended. Assume tightness on continuous path space for each fixed $(s,t,u,i)$, including prepared labels that might be unvisited under a particular initial experiment.

There are countably many such tests. Weak compactness and diagonal extraction select a single subsequence and a common limiting family $K^u_{s,t}(i,dw,j)$. The limiting kernels are positive and normalized on path times label. For a split with words $u,v$, each term of the finite sum over the intervening label is the pushforward of the product of two finite measures by continuous path concatenation $w\star w'$, which offsets the second segment by the first endpoint. Restriction to a label is continuous in the discrete topology, and products of weakly convergent finite measures converge weakly. Passing the finite sum to the limit therefore preserves the composition identity for every dyadic cut and word. The resulting path kernels define a single controlled classical instrument, and the Kraus formula of Section 13 embeds it into a diagonal quantum instrument. If external record laws already converge for each word, the extracted instrument reproduces those limits with the corresponding convergent common initial pointer distribution.

These same interval kernels also define one causal law for any finite sequence of dyadic intervention decisions, with the choice at each decision a measurable function of earlier records and external randomness. Apply the selected kernel after each decision. This is an existence claim about the shared limiting instrument. Weak convergence of grid instruments by itself does not imply convergence when discontinuous decisions depend on the observed path, so an independently specified adaptive target requires additional verification.

A finite-state chain supplies a check beyond dyadic switching. Let action $a$ use generator $Q_a$ and drift $b_a$, with a common exit-rate bound $\Lambda$ and common drift bound $B$. For deterministic piecewise constant schedules $u,v$ define $\delta$ as the length of the time set on which they differ. Start with the same pointer law and couple the chains by a common rate-$\Lambda$ clock, using the transition matrix $I+Q_a/\Lambda$ and shared random draws at each tick (use no ticks when $\Lambda=0$). With probability at least $1-\Lambda\delta$ the clock avoids the disagreement set, and the chains then coincide. Conditional on that common clock and the draws on this event, the drift functions differ only on the disagreement set and have $L^2$ distance at most $2B\sqrt{\delta}$. The Gaussian comparison in Section 13 bounds the conditional record TV by $B\sqrt{\delta}$. Summing over the clock and draws bounds the TV of the joint pointer and record law by $\Lambda\delta+B\sqrt{\delta}$. This gives unique full-path limits from dyadic approximations to every finite real-time switching word for this model. The general compactness premise establishes a controlled continuum record on intervals with dyadic decisions. Continuity in the intervention schedule is a separate premise for extending arbitrary limiting kernels to real-time decisions.

## 16. A common limit with coherent quantum memory

The controlled compactness argument also applies directly to completely positive path instruments. Keep the dyadic intervals and finite intervention menu of Section 15. Assume one fixed $D$-dimensional memory with specified input and output identifications at the cuts, shared by every schedule and every refining grid. For each $(s,t,u)$, assume there is an instrument $\mathcal I^u_{n,s,t}(dw)$ on this memory. Assume exact interval composition on aligned cuts, using ordered composition of the maps and concatenation of the records. At a cut with intervention, use a single convention for which interval contains the intervention so that it is applied once. Assume the path laws with input $I/D$ are tight for each fixed interval and word. This hypothesis concerns the interval as an instrument on all prepared inputs; tightness only along a distinguished experimental state need not control other inputs.

For a path event $A$, use the normalized Choi matrix measure
$$
J_n(A)=(\mathcal I_n(A)\otimes{\rm id})(|\Omega\rangle\langle\Omega|),
\qquad
|\Omega\rangle=D^{-1/2}\sum_{i=1}^D |i\rangle|i\rangle .
$$
It is positive on every event. Its scalar trace measure is exactly the path law on $I/D$, and its total partial trace over the output is $I/D$. For any fixed vector $v$, the finite positive measure $v^*J_n(\cdot)v$ is dominated by $\|v\|^2\operatorname{tr}J_n(\cdot)$. Tightness of the trace therefore provides simultaneous weak limits of the matrix coefficients along a subsequence, by extracting for a finite collection of polarization vectors. The limit is a positive matrix measure: integration against any nonnegative bounded continuous function gives a positive matrix, which implies positivity on Borel events by regularity. Total mass and partial trace are preserved. Inverting the Choi formula gives a countably additive completely positive path instrument with trace-preserving total map. If a different known full-rank input $\rho_*$ is used in the tightness test, then $I/D\le [D\lambda_{\min}(\rho_*)]^{-1}\rho_*$ gives the same sufficient domination.

Extract across the countable family of dyadic intervals and control words on a single subsequence. To check composition, express the maps in any fixed operator basis. Each coefficient of the composed map on the pair of paths is a finite sum of products of scalar coefficient measures. The scalar coefficients are fixed linear combinations of the positive polarization measures above. Their products consequently converge weakly by expanding the finite sums into products of finite positive measures. Continuous path concatenation preserves weak convergence, and identifies the limit of the composed map with the prescribed larger-interval limit. This proves exact composition of the limiting instruments on every dyadic split, including their actions on coherences and on inputs entangled with an untouched reference.

The premise is a common finite-memory realization on each fine grid, together with tight path laws of the interval instruments. External no-signalling or consistency of only the observed laws does not supply such a realization; the constant continuous drift in Section 2 fails the uniform finite-memory requirement. This result also does not imply convergence in instrument TV, convergence for discontinuous adaptive tests, or extension to arbitrary real intervention times. It separates existence of one coherent continuum record instrument with dyadic interventions from those stronger requirements.

## 17. Extending the coherent instrument to real intervention times

Use the fixed-memory coherent family from Section 16. For a constant action $a$ on a dyadic interval $[s,t]$, push its normalized Choi measure forward by rescaling the record to $C_0([0,1])$, sending a record $w$ on $[0,t-s]$ to $x\mapsto w((t-s)x)$. Compare the resulting matrix measures in the maximum of the bounded-Lipschitz distances of their real and imaginary coefficient measures, in a fixed operator basis. The scalar distance is the supremum over tests with supremum norm and Lipschitz constant at most one. At $s=t$ use the Choi measure of the identity channel supported on the zero path.

A sufficient regularity condition is uniform continuity of these rescaled matrix measures in $(s,t)$ on the dyadic triangle $0\le s\le t\le T$, including the diagonal, together with uniform tightness of their trace laws. One can instead impose the bounds uniformly on the fine-grid instruments of Section 16. Every sequence of dyadic endpoint pairs tending to a real pair now has a weakly convergent subsequence by trace tightness and polarization. The distance modulus makes every subsequential limit the same and independent of the endpoint sequence. Positivity and the total partial-trace condition are preserved exactly as in Section 16. Thus there is a unique weakly continuous extension of the constant-action instrument to the closed triangle.

For a split $s<u<t$, approximate the three times by dyadics. In rescaled coordinates path concatenation places the join at $\theta=(u-s)/(t-s)$. The map sending $(f,g,\theta)$ to the path that equals $f(x/\theta)$ for $x\le\theta$ and $f(1)+g((x-\theta)/(1-\theta))$ for $x\ge\theta$ is continuous in the supremum norm when $0<\theta<1$, by uniform continuity of the two paths. Passing the composition identity to the limit uses the products of coefficient measures from Section 16. If a split equals an endpoint, the zero-path identity instrument gives the composition rule directly. Compose the resulting constant-action maps at the finitely many switches of a real-time word. Refining an interval without changing the action preserves the instrument by the splitting identity. Hence a single coherent path instrument works for all finite deterministic words with real switching times, and its kernels can also be used for finite adaptive choices at prescribed real decision times.

Tightness and dyadic consistency alone do not force this weakly continuous extension. For example, emit the zero path and on a qubit apply a fixed nonidentity unitary channel once whenever a dyadic interval crosses a chosen irrational time $t_*$. Use the identity channel on all other intervals. Dyadic composition holds, and the path laws are identical and tight. For a fixed dyadic start before $t_*$, the Choi measures for intervals ending increasingly below $t_*$ and decreasingly above it have distinct limits. A real-time extension could still encode the unitary as a specified jump. The dyadic data do not yield an approximation-independent value at the crossing without a continuity condition or a convention for the impulse. Random intervention times and convergence of arbitrary adaptive grid tests are separate questions.

## 18. Coherent memory at a record-dependent stopping time

Fix a deterministic control schedule and a coherent path instrument as in Section 17. Let $\Phi_{s,t}$ be the unconditional memory channel from $s$ to $t$ for this schedule. Assume the additional short-interval estimate
$$
\|\Phi_{s,t}-{\rm id}\|_\diamond\le K(t-s)
$$
for a constant $K$ and common memory identifications. A bounded time-dependent generator of the total channel gives this estimate by integrating the evolution equation and using that channels have diamond norm one. The estimate is on the unconditional channel; conditional states for individual records may change at a larger rate.

Let $\tau\in[0,T]$ be a stopping time for the canonical record filtration. Use dyadic partitions of $[0,T]$ and let $\tau_n$ be the first partition point at or after $\tau$. Each $\tau_n$ is a discrete stopping rule using the full observed path through the relevant partition point. The finite-stage instrument for that rule outputs the stop time, the path stopped and held constant thereafter, and the quantum memory at the stop. Write $J_n$ for its normalized Choi matrix measure on $[0,T]\times C_0([0,T])$. The trace marginal is the law of the stopped pair under a single common full-record law for input $I/D$, by trace preservation of all continuations. The stopped pairs converge almost surely by continuity of the record, so the trace measures are tight and the matrix measures have weakly convergent subsequences.

To show uniqueness, compare $n<m$ on the finer partition. First test both outputs against the same bounded continuous scalar function of the record stopped at $\tau_m$ and of $\tau_m$. That weight is already known when the comparison starts. At a finer-grid cut $t_k$, the branch event $\{\tau_m\le t_k<\tau_n\}$ is measurable using only the path through $t_k$. For those continuing branches, the expected increment of the weighted quantum state is obtained by applying $\Phi_{t_k,t_{k+1}}-{\rm id}$ to their respective unnormalized memory–reference states. Summing the diamond-norm bound over branches and over cuts, its trace norm is at most
$$
\|f\|_\infty K\,\mathbb E_{I/D}(\tau_n-\tau_m)
\le \|f\|_\infty KT2^{-n}.
$$
Changing the later output's test weight from the earlier stopped pair to the later stopped pair costs at most the expected absolute difference of the two scalar weights under the common continuous record law. This goes to zero as both mesh sizes go to zero. Thus the Choi measures converge weakly to one positive, normalized Choi measure. It defines a completely positive instrument for the stopped record and the memory delivered at $\tau$, including an untouched reference.

This estimate uses the actual continuation flag at each fine cut. Comparing only unconditional channels over the two candidate stop times would leave a gap, since those times depend on the intervening record. The result constructs one coherent stopping instrument for a fixed predictable experiment before the stop. Agreement with grid procedures that approximate the stopping rule from sparsely sampled records, and repeated switching or restart at the resulting random times, require further arguments.

## 19. A causal restart at the stopping time

Under Section 18, let $a$ be a finite-valued action selected measurably from the record through $\tau$. On observing $a$, apply a fixed trace-preserving completely positive map $\mathcal R_a$ to memory and then run the constant-action path instrument of Section 17 from the stop until $T$. In the grid experiments, delay the application of $\mathcal R_a$ and the restart until $\tau_n$, while using the same rule evaluated on the record through the actual $\tau$. This is causal, because the mark $a$ is measurable by $\tau_n$. The assumption is access to the prefix through $\tau$, as in Section 18.

To construct the limit, add $a$ as a discrete mark of the stopped Choi measure in Section 18. Tightness is unchanged. In its telescoping estimate, one may multiply the test by any bounded function of the mark, since it is already determined at the earlier of the two delayed stops. As the mark is held fixed on each common path, the same proof gives a weak limit $J^\tau$ for the marked stopped record and memory. No pathwise continuity of the map choosing $a$ is needed for this marked limit.

Use this marked instrument to integrate the restart kernel with the stopped output state and concatenate the stopped prefix with the continuation. The memory operations in this integration are completely positive and preserve total trace. To verify weak convergence to that restart, express the stopped matrix measure and the continuation instrument in operator coordinates. A bounded continuous test on the final path and the marked stopped prefix, integrated against a continuation coefficient measure, is a bounded continuous function of the stopped coordinates $(t,w,a)$ on the set of paths held constant after $t$. For $t<T$, this follows from weak continuity of the rescaled continuation measure in $t$, continuity of concatenation, and tightness of convergent path measures. At $t=T$, the continuation measure tends to the identity Choi matrix supported on the zero path. In this limit the concatenation differs from the prefix by at most the supremum norm of the continuation segment, which tends to zero in probability for the positive trace measures. The same limit holds coefficientwise by trace domination. The fixed map $\mathcal R_a$ preserves the continuity of this test because the finite set of marks is discrete. Integrating the resulting tests against the convergent marked measures proves weak convergence of the restarted record and final quantum memory, including a reference.

As a consistency check, if the action before the stop is constant, the restart uses that same action, and $\mathcal R_a={\rm id}$, every delayed restart reproduces the untouched full path instrument after the stop information is discarded. This follows by splitting at each possible grid cut and summing indicator branches. The limiting construction therefore reproduces the untouched instrument as well. This establishes one random switch with a finite choice of restart actions. It does not assert that a grid observer with access only to point samples can infer the same action, or that an arbitrary sequence of random interventions has a limit.

## 20. When sparse samples recover the stopping instrument

Use the continuous record and channel bound from Section 18, and let the stop be the first time $Y_t\ge b$, with default $T$ if there is no crossing. Suppose that under the record law for input $I/D$, almost surely on $\{\tau<T\}$ every right neighborhood of $\tau$ contains a time with $Y_t>b$. This is a strict-crossing condition on the observed path near its first contact with the threshold. On the dyadic grid let $\sigma_n$ be the first sampled time with $Y_t\ge b$, again with default $T$. Then $\sigma_n\ge\tau_n\ge\tau$. For each path satisfying the condition and each $\delta>0$ with $\tau+\delta\le T$, continuity provides an open interval of times with $Y_t>b$ before $\tau+\delta$. Every sufficiently fine grid samples that interval. Therefore $\sigma_n\to\tau$ almost surely, including the case $\tau=T$.

Compare the stopped instruments for $\sigma_n$ and $\tau_n$ on the same grid using the test weight frozen at the earlier rounded stop $\tau_n$. The full-record filtration can be used in the proof even though the delayed detector only uses samples. The event $\{\tau_n\le t_k<\sigma_n\}$ is known at $t_k$. The discrete channel telescoping in Section 18 bounds the norm of the difference against that frozen weight by $\|f\|_\infty K\,\mathbb E_{I/D}(\sigma_n-\tau_n)$, which tends to zero. The test weights evaluated on the two stopped prefixes also approach each other by path continuity and bounded convergence. This proves convergence of the Choi matrix measures to the same stopped instrument, so it also preserves an untouched reference. The argument does not require a dimension-dependent estimate on the conditional states.

If a finite restart action is a function of the time and the stopped prefix that is continuous at the limiting stopped pair almost surely under $I/D$, the grid may compute the action from the piecewise linear interpolation of its samples through $\sigma_n$, held constant thereafter. That interpolation converges uniformly to the continuum stopped prefix by uniform continuity of each path and convergence of the stops. The resulting action labels agree with the continuum labels with probability tending to one. The trace-norm error in replacing a label carries at most twice the probability that the labels differ, by positivity of the corresponding Choi measures. The restart result in Section 19 therefore gives the same weak final path and quantum-state limit for this sampled decision rule.

A deterministic tangency shows the role of strict crossing. Take $Y_t=-(t-t_*)^2+t_*^2$ on $[0,1]$ with irrational $t_*\in(0,1)$, threshold $b=t_*^2$, and identity memory evolution. The full record reaches the threshold at $t_*$, yet every dyadic sample is strictly below it and the sampled stop is always $1$. An immediate nonidentity memory channel at a detected crossing then distinguishes the two final instruments. This example has continuous paths and satisfies the short-channel estimate before the stop with $K=0$. Thus those premises alone do not establish sparse-sample convergence.

## 21. Recovering tangential contacts with a vanishing threshold allowance

Write $\omega_Y(h)=\sup_{|s-t|\le h}|Y_s-Y_t|$. Let $\eta_n\downarrow0$ be a deterministic threshold allowance for a grid of maximum spacing $h_n$, and suppose $\omega_Y(h_n)\le\eta_n$ eventually almost surely under the full-record law for $I/D$. Let $\sigma_n$ be the first sampled time with $Y_t\ge b-\eta_n$, defaulting to $T$. The target $\tau$ is still the first continuous contact with the original level $b$, defaulting to $T$.

On any path with the stated modulus bound, the first grid time at or after a contact before $T$ has value at least $b-\eta_n$, so $\limsup_n\sigma_n\le \tau$. If $\tau=T$ the same inequality is automatic. For every fixed $r<\tau$, the maximum on $[0,r]$ is strictly below $b$. As $\eta_n\to0$, no sample in $[0,r]$ can trigger for all sufficiently large $n$. Thus $\liminf_n\sigma_n\ge\tau$. In particular the detector converges even on isolated tangencies. A quantitative determination of how early it may trigger requires additional control of how the path approaches the level from below.

In this comparison $\sigma_n$ can be earlier or later than the upper dyadic rounding $\tau_n$. Use their minimum and maximum as two stopping times on the same grid. At their minimum it is already known which rule stopped first, with zero difference when they tie. Freeze a bounded continuous weight at the earlier stop, and give the weighted channel differences the corresponding sign on each branch. The telescoping argument from Section 18 bounds their trace norm by $\|f\|_\infty K\,\mathbb E_{I/D}|\sigma_n-\tau_n|$. The expected difference between evaluating $f$ at the early and late prefixes tends to zero, since both prefixes converge to the same stopped path. This gives the same weak limit of the coherent stopped instruments, including when the allowance detector reaches its decision before the true contact. The criterion is sufficient even if the modulus inequality holds only with probability tending to one: the same pathwise lower bound and the high-probability upper bound give convergence in probability. Bounded test errors then still vanish in expectation.

For the record $Y_t=\int_0^t b_u\,du+W_t$ with $|b_u|\le B$ and standard Brownian noise, there is an explicit allowance on the dyadic grid with $h_n=T2^{-n}$. Let $M_n$ be the largest supremum of the absolute Brownian increment from the left endpoint of any grid cell to times within that cell. The Brownian reflection estimate and a union bound give
$$
\Pr(M_n>x)\le 4\cdot 2^n \exp[-x^2/(2h_n)].
$$
For times separated by at most $h_n$, a split at the intervening grid boundary gives $\omega_W(h_n)\le3M_n$. Taking $x_n=\sqrt{6h_n\log(2^n)}$ for $n\ge1$ makes the displayed tail bound summable. Hence $\eta_n=Bh_n+3x_n$ is an eventually valid vanishing allowance, with an initial finite adjustment if monotonicity is desired. The bound holds without independence between the bounded drift and the Brownian motion, since the drift contributes at most $Bh_n$ pathwise. For the deterministic parabolic tangency in Section 20, a Lipschitz bound instead gives an allowance proportional to the mesh. An exact-level sampled rule misses that contact, whereas the allowance rule recovers it in the continuum limit.

## 22. Repeated random interventions and a nonaccumulation condition

The one-stop construction can be used as a kernel at each successive restart. Specify a policy by Borel rules that, given the complete past record and its intervention history, assign a stopping time to the next record segment and select a mark from a finite menu at that stop. Each mark specifies the new action and a trace-preserving completely positive memory map. Use the real-time interval family of Section 17 and assume the short-channel bound of Section 18 holds uniformly over actions. A terminal decision is distinct from applying another switch at $T$.

For a fixed start time and past history, Sections 18–19 define the next stopped, marked path instrument. It can be chosen measurably in the start and history. Indeed, include the start time as an initial partition point and round future stops up to the agreed dyadic partition. The finite-stage kernels are Borel in the start and history, by weak continuity of the interval family and measurability of the policy on concatenated prefixes. Their weak limits are Borel kernels as well: integrals of bounded continuous scalar tests against each Choi coefficient are pointwise limits of Borel functions, and a countable determining family on the Polish output space establishes kernel measurability. Consequently the stopped instruments can be recursively composed for any fixed finite number of switches. This argument constructs the repeated continuum instrument; it does not require one discontinuous policy evaluated on an approximate prefix to choose the same next action as on the exact prefix.

To allow an unbounded number of potential switches, let policy truncation $N$ follow the policy through the $N$th switch, if any, and then keep the last action to time $T$. Record the full waveform and final memory, and optionally record the finite intervention history in a common space of sequences. Let $p_N$ be the probability that switch $N$ occurs by $T$ under the normalized Choi input. This probability is the same for every truncation of order at least $N$, since the stopped prefixes up to that switch are identical. For truncations $M\ge N$, split their Choi measures by whether switch $N$ occurs. On the event it does not occur the two instruments agree. On the other event each positive submeasure has trace mass $p_N$. In total variation measured with the matrix trace norm, the difference is at most $2p_N$.

If $p_N\to0$, the truncations are Cauchy in matrix-measure total variation and converge to one normalized completely positive path instrument. The same limit controls every input with an untouched reference. In finite dimension, the record-and-memory trace-norm distance on such inputs is at most $D$ times the normalized Choi matrix-measure norm: represent a pure input as $(I\otimes A)|\Omega\rangle$, with $\|A\|^2\le D$, then extend to mixed states by convexity. Thus the truncation error on any input and reference is at most $2Dp_N$ in trace norm. A strictly positive minimum time between consecutive switches is a simple sufficient condition on a finite horizon. A uniform bound on the expected number of switches in all truncations also suffices, by Markov's inequality. If switch times can accumulate and $p_N$ stays positive, the argument gives no continuation at the accumulation time. Such a policy needs a separate rule or a separate convergence argument.

## 23. Which locality premise survives the continuum construction

The compactness theorem for a common quantum path instrument is temporal. It does not by itself impose the spatial factorization in [PR #11's Brownian Bell example](README.md). In fact, that example meets the temporal conditions with $D=1$ if both settings are supplied to a single joint instrument. For each time window and setting pair, take the completely positive map for a path event to be multiplication by the correlated Brownian increment probability. Independent increments give interval composition, the rescaled path laws are tight and weakly continuous in the interval lengths, and the unconditional memory channel is the identity. Each emitted path can be copied as a classical record, and its marginal is independent of the other setting. Nevertheless the joint law violates the Bell bound in the range given in the README. Neither a short-channel bound nor frozen classical outputs can turn this joint instrument into a spatially local realization.

A two-site variant of Section 16 gives a sufficient premise that retains spatial locality. On each grid suppose the realized joint instrument starts from a setting-independent $\rho_n$ on $\mathbb C^{D_A}\otimes\mathbb C^{D_B}$, with the two memory dimensions fixed independently of the grid. All subsequent maps are products of local instruments, with each site's instrument chosen from its own control schedule and local record. In particular, the maps share no additional correlated noise unless its persistent carrier is accounted for in the initial state and the two memories. Assume exact interval composition and per-site trace-law tightness as in Section 16.

Jointly extract a subsequence for the two countable local instrument families and for the initial states. Finite-dimensional compactness gives trace-norm convergence of $\rho_n$ along it. For fixed local schedules the joint matrix measure is the tensor product of the two local instrument measures applied to $\rho_n$. In operator coordinates this expression is a finite sum of products of local scalar coefficient measures with coefficients from $\rho_n$. The coefficient-product argument from Section 16 therefore gives the same factorization in the limit. Local composition is retained separately on each site. If the time-regularity premise of Section 17 holds on both sides, extend the local kernels separately to real prescribed intervention times and use the same limiting shared state. The resulting two-site path law has a shared-state local realization for all the covered schedules. Every binary endpoint read then has the corresponding local quantum POVMs and obeys the Bell bound, including at thresholds where direct weak-limit arguments for the binary readout would need to check atoms.

The extra spatial premise is consequently a *common local factorization with a setting-independent shared state*, in addition to the temporal premises used to pass to continuous time. The $D=1$ joint example shows exactly where the temporal theorem alone falls short. This does not derive the local factorization from the repository's selector axioms or from a bath being Markovian in a joint description.

## 24. Local Brownian records can require unbounded shared memory

The shared Brownian streams in the locality construction of the [README](README.md) are an unbounded shared classical resource. One cannot replace those streams by a fixed finite-dimensional shared quantum state while retaining exact record laws, even for a single setting pair and even in the parameter range where the law is local.

Fix one setting pair with nonzero correlation coefficient $\rho$ and any interval of length $h>0$. Let $X,Y$ be its normalized increments, so the target is a centered unit-variance bivariate Gaussian. A shared-state local realization on dimensions $D_A,D_B$ with independent private apparatus produces the two increments by local POVMs. For bounded local functions $f_j,g_k$, the matrix $\mathbb E[f_j(X)g_k(Y)]$ factors through the operator space on either local shared subsystem, and consequently has rank at most $\min(D_A^2,D_B^2)$. This follows by expanding the local POVM moments in an operator basis and pairing through the common state. Private ancillas and local histories can be absorbed into those local POVMs. Any additional shared source must be included in the bound for it to apply.

Choose $f_j(x)=e^{ijx}$ and $g_k(y)=e^{iky}$ for $0\le j,k<r$. The target cross matrix is
$$
C_{jk}=\exp[-(j^2+k^2)/2]\exp(-\rho jk).
$$
The nonzero diagonal Gaussian factors do not change rank. The remaining matrix is a Vandermonde matrix on the nodes $e^{-\rho j}$, which are distinct for $\rho\ne0$. Its rank is $r$ for every $r$, ruling out all bounded shared dimensions. At any fixed $r$ the bounded tests may be approximated by finite-valued local tests while preserving the nonzero determinant. If $\lambda_r$ is the smallest singular value of the displayed matrix, then TV error $\varepsilon$ for the two increments implies $\varepsilon\ge\lambda_r/(2r)$ whenever the model's allowed rank is below $r$, by the comparison in Section 3. The normalization removes $h$ from this witness. In the control $\rho=0$, independence admits a product realization with one-dimensional local memories.

This is a resource constraint separate from the Bell constraint. For $0<r_{\rm Brownian}\le1/\sqrt2$, where $r_{\rm Brownian}$ denotes the correlation magnitude used in the README, the target is local with unrestricted shared randomness and still fails the bounded shared-dimension premise of Section 23. Any claimed local realization that covers time-varying settings must reproduce the single fixed-setting increment tested here, so changing the schedule cannot bypass the obstruction. Recovering a more general continuum locality theorem that admits a fresh shared noise supply would require a separate premise on how that supply is prepared and accessed.

## 25. Finite shared memory fails at fixed waveform accuracy

Fix one setting pair with $0<|\rho|<1$. Divide a fixed positive duration into $n$ equal windows and read all normalized increments at both sites. The target law $P_n$ is the $n$-fold product of the bivariate normal with correlation $\rho$. A spatially local candidate with shared quantum dimensions $D_A,D_B$ gives a law $Q_n$ for the same readout. This section counts every correlated resource available across the sites in the shared state.

One probability domination property is stronger here than the fixed-rank test. Conditional on Alice's readout $x$, Bob has a density operator on his shared subsystem and his entire private local protocol is one POVM. Every density operator on that subsystem is bounded above by $D_B$ times the maximally mixed state. Hence
$$
Q_n(dx,dy)\le D_B\, Q_{n,A}(dx)\,R_{n,B}(dy),
$$
where $R_{n,B}$ is Bob's readout law on the maximally mixed input. This follows directly by pairing the unnormalized steered states with Bob's POVM, so it also applies to continuous readouts. A symmetric bound uses $D_A$.

Let $I_\rho=-\tfrac12\log(1-\rho^2)>0$. The logarithm of the likelihood ratio of $P_n$ against its product of marginals $P_{n,A}P_{n,B}$ is a sum of independent one-window log likelihoods. Direct integration of the Gaussian density gives mean $I_\rho$ per window: the two expected quadratic terms in the log ratio cancel because each normalized coordinate has variance one and their covariance is $\rho$. The law of large numbers implies that for any $0<\gamma<I_\rho$ the event
$$
H_n=\left\{\frac{dP_n}{d(P_{n,A}P_{n,B})}\ge e^{n(I_\rho-\gamma)}\right\}
$$
has $P_n$ probability tending to one.

The candidate marginals in the domination bound can be arbitrary. Fix $0<\delta<1/2$. Exclude a null support of the singular part of $Q_{n,A}$ relative to $P_{n,A}$, and exclude points where its absolutely continuous density exceeds $1/\delta$. The latter set has $P_{n,A}$ probability at most $\delta$, since the density integrates to at most one. Do the same for $R_{n,B}$ relative to $P_{n,B}$. On the intersection $E_n$ of the retained rectangle with $H_n$, the target probability is at least $1-2\delta-o(1)$, whereas the domination inequality and the likelihood ratio give
$$
Q_n(E_n)\le D_B\delta^{-2}e^{-n(I_\rho-\gamma)}.
$$
The event may depend on the candidate, as permitted in total variation. The $o(1)$ comes only from the target likelihood event and is uniform over candidates. For any fixed $\varepsilon<1$, choosing $2\delta<1-\varepsilon$ shows that TV error at most $\varepsilon$ requires $D_B\ge c_{\varepsilon,\delta} e^{n(I_\rho-\gamma)}$ for all sufficiently large $n$, and the same holds for $D_A$. Thus each local log dimension divided by $n$ has lower limit at least $I_\rho$ for a family sustaining fixed error as resolution increases.

In particular, for a fixed finite shared state the distance from the full waveform law is one. The same conclusion holds for the infimum over all models with either local shared dimension bounded by one fixed constant: fix $\delta$, take $n$ arbitrarily large, and then let $\delta$ tend to zero. Each normalized increment is obtainable by local observation of two path values, so TV can only drop under the readout. This does not prevent approximation at a fixed finite reporting resolution with dimension depending on that resolution. The result also holds in the Bell-local parameter range from the README, and therefore concerns the supply of shared correlations rather than a Bell violation.

## 26. A finite-resolution construction using coherent shared memory

For the fixed-setting experiment in Section 25, there is a quantum construction with finite shared dimension at any fixed reporting resolution and asymptotic log dimension linear in the number of windows. Let $q=|\rho|\in(0,1)$ and choose squeezing parameter $s>0$ with $\tanh(2s)=q$. Homodyne measurements of the position quadrature on a two-mode squeezed vacuum have centered Gaussian covariance proportional to
$$
\begin{pmatrix}\cosh(2s)&\sinh(2s)\\\sinh(2s)&\cosh(2s)\end{pmatrix}.
$$
Rescale the local quadratures to unit variance and flip one sign if $\rho<0$. This gives exactly the target pair for one normalized window. Use one pair of modes per window before compression. The two-mode covariance is the usual oscillator construction. [Adesso, *Generic entanglement and standard form for $N$-mode pure Gaussian states*](https://arxiv.org/abs/quant-ph/0701074).

The squared Schmidt coefficients of one pair are $p_k=(1-\lambda)\lambda^k$ for $k\ge0$, where $\lambda=\tanh^2s$. Write
$$
\mu=\sinh^2s=\tfrac12\left((1-\rho^2)^{-1/2}-1\right),
\qquad
g(\mu)=(1+\mu)\log(1+\mu)-\mu\log\mu .
$$
Then $g(\mu)$ is the entropy of the geometric law $p_k$. In the $n$-pair Schmidt expansion, retain only strings $k^n$ with $-\log p^{\otimes n}(k^n)\le n(g(\mu)+\gamma)$ for a fixed $\gamma>0$. The law of large numbers gives retained mass tending to one. Each retained string has weight at least $e^{-n(g(\mu)+\gamma)}$, so there are at most $e^{n(g(\mu)+\gamma)}$ of them. Normalize the truncated pure state. Its squared overlap with the original product state is exactly the retained mass, so its trace distance tends to zero. Compress both Schmidt supports into finite local memories and restrict the homodyne POVMs to these supports. Their joint normalized increment law tends in TV to the target by contraction under measurement. The local measurement sequence may also be implemented by local embedding followed by homodyne readout in each window, with no communication between sites.

It follows that, for this fixed setting pair, asymptotic log dimension per window is at least $I_\rho$ by Section 25 and at most $g(\mu)$ by the squeezed-state construction. Both constants are in nats. This establishes exponential order at any fixed positive accuracy tolerance below one, while leaving the exact quantum rate open. The state and restricted POVMs here realize a single fixed correlation. They do not give a setting-independent finite-memory construction that implements every pair of PR #11's alternative settings on demand.

## 27. A single finite resource for every local setting on a reporting grid

Let $r$ be the Brownian correlation magnitude from the README and suppose $0<r<1/\sqrt2$. In each window prepare two independent two-mode squeezed pairs, each with normalized position correlation $c=\sqrt2 r$. Write $(U_1,V_1)$ and $(U_2,V_2)$ for their local normalized homodyne outputs. For setting $0$ or $1$, Alice emits respectively $U_1$ or $U_2$. Bob emits $(V_1+V_2)/\sqrt2$ or $(V_1-V_2)/\sqrt2$. Each selected pair is Gaussian with unit marginal variances and the four correlations $(r,r,r,-r)$. The state is prepared before the settings. Independent blocks give the required increment kernels under any feedback rule choosing the next settings from the respective local pasts on that grid.

For $n$ reporting windows, compress the shared state across its $2n$ squeezed pairs using the Schmidt truncation of Section 26 with parameter $c$ in place of $\rho$. For each $\gamma>0$ the compressed state has local dimension at most
$$
\exp\!\left[2n\bigl(g(\mu_c)+\gamma\bigr)\right],
\qquad
\mu_c=\tfrac12((1-c^2)^{-1/2}-1),
$$
and trace distance to the embedded ideal state tending to zero. Every adaptive readout procedure on the grid is a measurement channel on this initial state and private local randomness. Hence the same error bound holds uniformly over the choice of such feedback policy. Equivalently, the requisite same-site quadratures commute, so one may regard the full table of Gaussian quadrature outcomes as measured first and revealed through the policy one window at a time. This simultaneous construction and Section 25 give exponential upper and lower bounds in $n$ for a fixed $r$ strictly inside the positive local range.

At the endpoint $r=1/\sqrt2$, the preceding construction would require $c=1$. Instead use $c_n=1-1/n$ for $n\ge2$. The ideal selected correlations are then $\pm c_n/\sqrt2$. They lie in a compact subinterval of $(-1,1)$ together with their targets $\pm1/\sqrt2$, and the KL divergence between the two unit-marginal Gaussian pairs is $O((1-c_n)^2)$, by Taylor expansion of the nonsingular Gaussian KL formula at equal covariances. For a fixed adaptive policy, condition on a common past transcript when evaluating this divergence. Both models choose the same next settings for this transcript, and the bound is independent of which pair was chosen. The KL chain rule thus gives $O(n(1-c_n)^2)$ uniformly over policies; TV tends to zero by Pinsker's inequality. External policy randomness can be conditioned on and then averaged.

The same Schmidt cutoff applies at the varying $c_n$. For the geometric law with parameter $\lambda_n$ from Section 26, the variance of a single self-information value is $\lambda_n(\log\lambda_n)^2/(1-\lambda_n)^2$, bounded uniformly for $0<\lambda_n<1$. Chebyshev's inequality implies retained mass tending to one for a cutoff at $2n(g(\mu_{c_n})+\gamma)$ with any fixed $\gamma>0$. Since $g(\mu_{c_n})=\tfrac12\log n+O(1)$, this gives a local dimension upper bound $\exp(n\log n+O(n))$ at the endpoint. This endpoint rate is an upper bound, and its optimal order is not determined here.

These are reporting-grid simulations. Inserting private interpolation or additional output samples need not reproduce the correlated Brownian bridges in the target. The full-waveform obstruction of Section 25 still applies to every fixed finite shared dimension when $r>0$.

## 28. Predictable local settings and a waveform topology distinction

The local shared-noise construction below the Bell threshold has a direct continuous-time form. Let $0<r\le1/\sqrt2$ and give the sites access to the setting-independent streams used in the README. For predictable local setting processes $x_t,y_t\in\{0,1\}$, use
$$
\begin{aligned}
dA_t&=\mathbf1_{\{x_t=0\}}\,dW_{1,t}+\mathbf1_{\{x_t=1\}}\,dW_{2,t},\\
dB_t&=r\,dW_{1,t}+r(-1)^{y_t}\,dW_{2,t}
+\sqrt{1-2r^2}\left(\mathbf1_{\{y_t=0\}}\,dV_{0,t}
+\mathbf1_{\{y_t=1\}}\,dV_{1,t}\right).
\end{aligned}
$$
Here predictability is relative to a filtration in which the source streams remain Brownian, and each setting can be computed with that site's available information. The construction requires no access to the remote control. The quadratic variations are $[A]_t=[B]_t=t$, and bilinearity of the stochastic-integral bracket gives
$$
[A,B]_t=r\int_0^t(-1)^{x_u y_u}\,du .
$$
The marginal martingales are standard Brownian motions in the common filtration by the Brownian martingale characterization. For joint laws under feedback, the stochastic equations define the controlled process once a predictable pair of local controls is realized. Feedback rules specified implicitly as functions of their own outputs still need a causal existence argument. A finite sequence of local threshold switches with a positive holding time is one case obtained directly by constructing the process successively between switch times.

On the same source streams, compare two prescribed predictable control pairs $(x,y)$ and $(x',y')$. For Alice, the squared norm of the difference in the noise coefficient is $2$ when the settings disagree and zero otherwise. For Bob it is $(2r)^2+2(1-2r^2)=2$ on disagreement. The Itô isometry and the $L^2$ maximal inequality give
$$
\mathbb E\sup_{t\le T}|A_t-A'_t|^2
\le 8\,\mathbb E\int_0^T\mathbf1_{\{x_u\ne x'_u\}}\,du
$$
and the analogous inequality for Bob. Consequently any approximation of the controls with a vanishing expected disagreement time gives uniform path convergence in probability under this coupling, and weak convergence of the path laws. The same result applies when approximate controls are realized by feedback and their disagreement time has been shown to vanish. Convergence of arbitrary discontinuous feedback decisions does not follow from the path estimate alone.

Full waveform TV need not converge even for deterministic controls. Fix Bob's setting at $1$ and let Alice switch from $0$ to $1$ at $\theta\in(0,T)$, then compare a distinct switch time $\theta'$. The terminal quadratic covariations are the two deterministic values $r(2\theta-T)$ and $r(2\theta'-T)$. Each is measurable from the pair of waveforms using the same dyadic covariation sums. For these piecewise deterministic controls the increments on deterministic grid cells are jointly Gaussian and independent across cells. The sum of increment products has the correct expected covariation and variance $O(2^{-k})$ at dyadic level $k$. Chebyshev and summability give almost sure convergence under both laws. The disjoint covariation events therefore have probabilities one and zero, so waveform TV equals one for every distinct $\theta,\theta'$. Dyadic time rounding thus has strong path convergence under the shared coupling while its waveform laws remain mutually singular. This difference matters for the continuum selector whenever controls change diffusion covariance; the drift-only TV estimates earlier in the note do not extend to such switches.

## 29. A sharp timing scale for sampled Brownian records

Fix Bob's setting at one and let Alice switch once from zero to one at $\theta$. Compare a simulator that switches at $\theta'$ using a uniform reporting grid of cell width $h$. The simulator and target are sampled on the same grid, regardless of where the switches occur. Let $\delta=|\theta-\theta'|$, and for cell $j$ let $\ell_j$ be its overlap length with the interval between the switch times. In either model the normalized cell increments are independent centered Gaussian pairs with unit marginal variances. Their correlations in cell $j$ differ in absolute value by $2r\ell_j/h$, because the instantaneous covariance rates differ by $2r$ on the overlap and agree elsewhere.

Write $P_h,Q_h$ for the two sampled laws. The KL divergence for one Gaussian pair with correlations $a,b\in[-r,r]$ is at most $C_r(a-b)^2$, since it is smooth there and vanishes to second order at $a=b$. This uses $r<1$, including the entire local range. Add over the cells, use Pinsker's inequality and $\sum_j\ell_j^2\le\delta^2$, and obtain a constant $C'_r$ such that
$$
\operatorname{TV}(P_h,Q_h)\le \min\{1,C'_r\delta/h\}.
$$

For a lower bound use only the pair of signs in a single cell. As in the README, the sign-agreement probability at correlation $a$ is $1/2+\arcsin(a)/\pi$. The derivative of $\arcsin$ is at least one on $(-1,1)$, so the change in that event's probability is at least $2r\ell_j/(\pi h)$. There is a cell with $\ell_j\ge \tfrac12\min(\delta,h)$: if the interval contains a full cell this is immediate, and otherwise it intersects at most two cells. Thus
$$
\frac r\pi\min\{1,\delta/h\}
\le \operatorname{TV}(P_h,Q_h)
\le \min\{1,C'_r\delta/h\}.
$$
For every fixed $r>0$, sampled TV tends to zero exactly when the timing error is $o(h)$. An error of order a nonzero fraction of the report width can therefore remain visible even though both mesh and timing error go to zero.

If $\delta/h\to\infty$, the TV tends to one. The disagreement interval then contains a diverging number of entire cells. On these cells, the signs agree with probabilities $1/2+\arcsin(r)/\pi$ in one model and $1/2-\arcsin(r)/\pi$ in the other, or the reverse. Averaging the independent agreement indicators and testing against $1/2$ distinguishes the models with both errors tending to zero by Chebyshev's inequality. The result identifies the joint reporting and control-resolution requirement for this example. Section 28's exact-waveform singularity remains even in the regime where sampled TV vanishes.

## 30. What a reporting grid can identify about a whole control schedule

For two deterministic schedules, write $a_j,b_j\in[-r,r]$ for the signed covariance rates averaged over reporting cell $j$ under the two schedules. For example, in one schedule the rate being averaged is $r(-1)^{x_t y_t}$. Cell widths may vary. After normalizing increments by the square root of the cell width, the sampled laws $P,Q$ are products of centered bivariate normals with unit variances and respective correlations $(a_j)$ and $(b_j)$. Define
$$
S=\sum_j(a_j-b_j)^2.
$$
There are constants $0<c_r\le C_r<\infty$, uniform over schedules and grids for fixed $r<1$, such that
$$
1-e^{-c_r S}\ \le\ \operatorname{TV}(P,Q)\
\le\ \sqrt{1-e^{-2C_r S}}.
$$

To obtain the estimates, rotate each Gaussian pair to its sum and difference coordinates. Each coordinate is a centered normal with variance $1+a_j$ or $1-a_j$ in the first model and $1+b_j$ or $1-b_j$ in the second. For centered scalar Gaussians of variances $v,w$, integration of the square root of the two densities gives affinity $\left(2\sqrt{vw}/(v+w)\right)^{1/2}$. Its negative logarithm is $\tfrac14\log(1+(v-w)^2/(4vw))$. Here $v,w\in[1-r,1+r]$, so the negative logarithm summed over both coordinates is bounded above and below by constant multiples of $(a_j-b_j)^2$. Independence across cells makes the affinities multiply. For any two densities with affinity $F$, the integrated minimum is at most $F$, and Cauchy–Schwarz applied to the difference of square roots gives $\operatorname{TV}\le\sqrt{1-F^2}$. This gives the displayed bounds.

Thus along a sequence of refined grids, TV goes to zero exactly when $S$ goes to zero, and TV goes to one exactly when $S$ diverges. Signed differences can cancel *within* one cell before the square is taken. For instance, fix Bob's setting at one and, in each cell, let Alice use zero for the first half and one for the second. Compare the reversed half-cell order. Both give every cell average zero, so the sampled law agrees exactly for any grid width. The full waveform laws instead have opposite deterministic covariations at the midpoint of the first cell, which separates them by TV one. This follows by the same quadratic-covariation test as Section 28, applied only up to that midpoint.

This gives an operational reporting condition for deterministic covariance-changing controls. Agreement of all currently sampled records means agreement of these cell averages. Exact identification of within-cell control order still requires finer observations, a restriction on schedules, or an observable beyond the reporting grid. Adaptive policies generally do not give a product Gaussian law after averaging over a cell, so the criterion is not asserted for that case.

## 31. An adaptive reporting criterion

Consider policies that commit the controls for an entire reporting cell using only information available at its start. The committed schedule may still vary within that cell in a prescribed way. Compare two such policies for the Brownian model. Given a common history $H_{j-1}$ of the sampled records, the next normalized pair under the respective policies has a centered unit-variance Gaussian density $p_j(\cdot\mid H_{j-1})$ or $q_j(\cdot\mid H_{j-1})$, with correlations $a_j(H_{j-1})$ and $b_j(H_{j-1})$ in $[-r,r]$. Here each local policy uses only its own part of the history, and the paired density is calculated with both. A common external random seed may be conditioned on, or included as an observed coordinate in the comparison. The following criterion is for policies with these conditional Gaussian kernels.

For each history, define the one-cell affinity $F_j(H)=\int\sqrt{p_j(z\mid H)q_j(z\mid H)}\,dz$ and the reference transition density
$$
m_j(z\mid H)=\frac{\sqrt{p_j(z\mid H)q_j(z\mid H)}}{F_j(H)} .
$$
It is well defined because $r<1$ makes both covariance matrices nonsingular. Let $M$ be the sequential law obtained from these reference transitions, and put $S=\sum_j(a_j(H_{j-1})-b_j(H_{j-1}))^2$ on its histories. If $P,Q$ are the two sampled transcript laws, their affinity satisfies the exact identity
$$
F(P,Q)=\mathbb E_M\prod_j F_j(H_{j-1}).
$$
Indeed, write the two transcript densities as products of their conditional densities, take the square root of their product, and factor out the normalization at each stage. By the one-cell calculation of Section 30, this yields
$$
\mathbb E_M e^{-C_r S}\le F(P,Q)\le \mathbb E_M e^{-c_r S}.
$$
Consequently for a sequence of grids or policies, sampled TV tends to zero exactly when $S$ tends to zero in probability under the corresponding reference laws $M$. Likewise TV tends to one exactly when $S$ diverges in probability under those laws. These equivalences follow from the affinity bounds for TV and the bounded positive functions $e^{-cS}$; for example, convergence of their expectations to one forces the probability of any fixed positive mismatch to vanish.

A divergence of the maximum mismatch over possible histories is insufficient. For example, keep both policies identical in the first cell and let both follow one common schedule thereafter on histories where Alice's first increment is negative. On histories where it is positive, let the two policies choose opposite fixed correlation signs in every later cell, with Bob's setting held fixed at one. As the number of later cells diverges, the sign test of Section 29 separates the latter branch with probability tending to one. The initial sign is part of the observed record and has probability one-half under both policies. The full sampled TV therefore tends to one-half, although the squared mismatch grows linearly on the positive branch. This example uses only a local decision by Alice.

The result extends the reporting criterion to cellwise feedback and gives a precise probability law under which accumulated covariance disagreement must be assessed. It does not cover feedback reacting to fresh observations *within* a reporting cell, where the conditional kernel may cease to be Gaussian.

## 32. Local feedback within a cell defeats a covariance-only test

Consider one cell $[0,h]$ with midpoint $s=h/2$, and use the local Brownian realization of Section 28 with $0<r\le1/\sqrt2$. Alice holds her setting at one. Bob holds his setting at zero until $s$, so the covariance rate is $r$ up to that time. Bob then reads only his own prefix and chooses the setting for the second half so that the covariance rate is $e\,r\,\operatorname{sign}(B_s)$, where $e\in\{+1,-1\}$ identifies two policies. Both are causal local policies. The value when $B_s=0$ is irrelevant because that event has probability zero.

Both policies give standard Brownian marginals and the same endpoint covariance $rs$, since the expected signed covariance rate in the second half is zero. Even the terminal quadratic covariation has the same distribution: it is $rs+er(h-s)\operatorname{sign}(B_s)$, with a fair sign. But the two sampled endpoint laws differ. Let $U=A_h-A_s$ and $V=B_h-B_s$. Conditional on the prefix, $U,V$ are centered bivariate normal with variance $h-s$ and cross covariance $er(h-s)\operatorname{sign}(B_s)$. Expansion gives
$$
\mathbb E[A_h B_h^2\mid \mathcal F_s]
=A_s(B_s^2+h-s)+2er(h-s)|B_s|.
$$
The first term has zero expectation by the centered Gaussian law before the midpoint. The normalized endpoint statistic therefore satisfies
$$
\mathbb E\!\left[(A_h/\sqrt h)(B_h/\sqrt h)^2\right]
=e\,r/\sqrt{\pi}.
$$
Hence neither sampled pair is jointly Gaussian, and the sign of the mixed third moment distinguishes the two policies even though the means, variances, covariance, and marginal distribution of the terminal covariation agree.

The difference can be witnessed with a bounded statistic. The normalized product $Z=(A_h/\sqrt h)(B_h/\sqrt h)^2$ has $\mathbb E[Z^2]\le\sqrt{315}$ by Cauchy–Schwarz and the respective standard normal fourth and eighth moments. Replacing $Z$ by its clipping to $[-L,L]$ changes either expectation by at most $\sqrt{315}/L$. Thus a fixed finite $L$ gives a strictly positive gap uniformly in $h$, and a corresponding positive TV lower bound by dividing that gap by $2L$. Repeating the policy on independent windows using each window's own midpoint increment gives independent clipped witnesses. Their empirical average distinguishes the two sampled laws with both errors tending to zero as the number of windows grows, even while each window shrinks.

The distinction arises from the dependence of the covariance rate on Bob's local record inside the cell. A reporting criterion for this feedback class must use conditional output laws or further information about the coupling of the covariance rate with the observed process. Replacing each cell by a Gaussian with its mean covariance loses that information.

## 33. Exact comparison with one feedback record retained

A conditional comparison remains possible for the one-sided feedback in Section 32 if the feedback record is retained at its actual resolution. Fix Alice's setting at one and let Bob's policy be a predictable functional of Bob's own Brownian path $B$, with no dependence on Alice's record. Assume the local feedback realization exists, as it does for the finite within-cell decisions in Section 32. Write $c_t(B)=r(-1)^{y_t(B)}$ for its instantaneous cross-covariance rate. The two continuous martingales $A,B$ have unit variance rates, and $[A,B]_t=\int_0^t c_u(B)\,du$. Define
$$
Z_t=(1-r^2)^{-1/2}\left(A_t-\int_0^t c_u(B)\,dB_u\right).
$$
Its bracket is $t$ and its cross bracket with $B$ vanishes. By the vector Brownian martingale characterization, $(B,Z)$ is a pair of independent standard Brownian motions. Since the coefficient is a predictable functional of $B$ alone, the stochastic integral is measurable with respect to that path. Conditional on $B$, Alice's normalized increments on cells $I_j$ of widths $h_j$ are therefore independent Gaussian variables of common variance $1-r^2$, with means
$$
m_j(B)=h_j^{-1/2}\int_{I_j} c_t(B)\,dB_t .
$$
An external common seed can be included in the retained data by conditioning on the seed and requiring the same Brownian law for each seed.

Compare two such policies with coefficients $c_t(B),c'_t(B)$, using their common Wiener law for the retained Bob path. Write
$$
S_B=\sum_j h_j^{-1}\left(\int_{I_j}(c_t(B)-c'_t(B))\,dB_t\right)^2 .
$$
The conditional Gaussian means differ by a vector of squared length $S_B$. Equal-covariance Gaussian comparison, by projecting onto the difference of the means, gives exactly
$$
\operatorname{TV}(P,Q)
=\mathbb E_B\!\left[2\Phi\!\left(\frac{\sqrt{S_B}}{2\sqrt{1-r^2}}\right)-1\right]
$$
for the joint readout consisting of Bob's full path and Alice's sampled increments. The equality integrates the conditional TV because both laws have the same first marginal. In particular, TV tends to zero exactly when $S_B$ tends to zero in probability, and to one exactly when $S_B$ diverges in probability. Itô isometry gives the readily checked sufficient estimate
$$
\mathbb E S_B=\sum_j h_j^{-1}\mathbb E\int_{I_j}(c_t(B)-c'_t(B))^2\,dt .
$$
For a uniform grid of width $h$ this is $4r^2/h$ times the expected total disagreement time of the two settings.

If Bob's record is also reduced to endpoint samples, marginalization gives the same expression only as an upper bound. The conditional Gaussian means must then be mixed over Bob's unreported paths, and the two mixtures may agree more closely. This is why a covariance average is not an adequate general replacement for the retained feedback record. The statement does not cover feedback depending on both records, or distinguish one-sided policies for which both reduced records happen to have the same law.

## 34. Exact endpoint laws with the midpoint hidden

For the two midpoint policies of Section 32, set $X=A_h/\sqrt h$, $Y=B_h/\sqrt h$, and $U=B_{h/2}/\sqrt{h/2}$. Let $\varphi_c(x,y)$ be the density of a unit-marginal normal pair with correlation $c$, and let $\Phi$ be the standard normal distribution function. The two reduced endpoint densities are
$$
\begin{aligned}
p_+(x,y)&=\varphi_r(x,y)\Phi(y)
 +\varphi_0(x,y)\Phi\!\left(-\frac{rx+y}{\sqrt{1-r^2}}\right),\\
p_-(x,y)&=\varphi_r(x,y)\Phi(-y)
 +\varphi_0(x,y)\Phi\!\left(\frac{rx+y}{\sqrt{1-r^2}}\right).
\end{aligned}
$$

To derive them, first fix the second-half cross-covariance sign without imposing the branch test on $U$. Then $(X,Y,U)$ is jointly Gaussian, with $\operatorname{cov}(X,U)=r/\sqrt2$ and $\operatorname{cov}(Y,U)=1/\sqrt2$ regardless of the sign. If the second-half sign is positive, the endpoint correlation is $r$ and the conditional law of $U$ given $(X,Y)$ has mean $Y/\sqrt2$ and variance $1/2$. If the sign is negative, the endpoint correlation is zero and the conditional mean and variance are $(rX+Y)/\sqrt2$ and $(1-r^2)/2$. Keep only the branch with the sign of $U$ specified by the policy. Multiplying each endpoint density by the corresponding conditional branch probability, then summing the two branches, gives the formulas. They give an exact two-dimensional integral for the reduced TV, independent of $h$, with no conditional simulation of the unreported midpoint.

There is a strict information loss relative to keeping Bob's midpoint. The full-Bob-path TV from Section 33 is already attained by recording only $(X,Y,U)$, because the conditional densities of $X$ depend on Bob's path just through these two Bob values. In the two policies the difference of conditional means is $2r\,\operatorname{sign}(U)(Y-U/\sqrt2)$, and their midpoint is $rU/\sqrt2$. Their common variance is $1-r^2$. Thus for any fixed finite $x,y$ the sign of the difference of conditional densities $p_+(x\mid y,u)-p_-(x\mid y,u)$ is the sign of
$$
\operatorname{sign}(u)\,(y-u/\sqrt2)\,(x-ru/\sqrt2),
$$
away from its zeros. For $r>0$ the signs are opposite in the positive and negative tails of $u$. Since the common conditional law of $U$ given $Y=y$ has a positive Gaussian density, integrating out $U$ gives strict cancellation. The endpoint TV is therefore strictly smaller than the midpoint-retaining TV. It remains positive by the mixed moment in Section 32.

For comparison, the midpoint-retaining TV itself is explicit. With $G\sim N(0,1)$, the conditional Gaussian comparison averages $2\Phi(k|G|)-1$, where $k=r/\sqrt{2(1-r^2)}$, since $Y-U/\sqrt2$ is a variance-$1/2$ Gaussian. The expectation is $(2/\pi)\arctan k$: it is the probability that an independent standard normal has absolute value at most $k|G|$, given by the angular fraction of a planar isotropic Gaussian. This supplies both an integral for the endpoints-only distance and a strictly larger closed-form comparison at the resolution used for feedback.

## 35. Local record limits with infinite-dimensional shared systems

The [working statement](../../selector-problem/selector-statement-v3.md) explicitly treats no-signaling as A4 and event locality as the separate A6, with branch-local action, history independence, and control triviality as distinct cuts. Its Claim 2 already states the finite-event independence result. The local factorization used in Section 23 is an operational sufficient premise for the continuum record law, not a new derivation of A6. A continuum criterion can dispense with fixed finite shared dimensions at the level of terminal record probabilities, provided shared states cannot escape to higher modes and the local records remain tight.

Use fixed separable Hilbert spaces at both sites. For each grid and each of a countable family of local control schedules, suppose the site has a complete local record POVM, with the record embedded in a fixed continuous path space. This POVM can arise by composing that site's local interventions and then discarding its final memory. The two sites share one setting-independent normal state $\rho_n$ on the tensor product, and the joint record law is evaluated on the product of the local POVMs. Assume that the $\rho_n$ form a relatively compact set in trace norm, and that at each site the local path laws obtained from one fixed faithful normal input $\sigma$ are tight for every schedule.

For a local vector $v$ in the finite span of eigenvectors of $\sigma$, the measure $\langle v,E_n(\cdot)v\rangle$ is dominated by a finite multiple of $\operatorname{tr}(\sigma E_n(\cdot))$, since $|v\rangle\langle v|\le C_v\sigma$. Use polarization on finite spans and diagonal extraction across countably many coordinates and schedules. The limiting measures first define a positive form on that dense span for each event. For an event $A$ the form is bounded by the identity form, since the same inequality holds for the grid POVMs and passes to the weak limits of the scalar measures. Thus it extends to an effect $E(A)$ on the whole Hilbert space. The scalar measures are countably additive first on the finite span and then on the whole space by norm approximation, using the uniform bound on total mass. Normalization is preserved by the constant test function. The result is a complete local path POVM for each schedule, with weak-operator convergence of integrals against bounded continuous path tests.

On the same subsequence arrange $\rho_n\to\rho$ in trace norm. For bounded continuous product tests of the two records, replacing $\rho_n$ by $\rho$ costs at most the trace-norm difference times the supremum norms of the tests. Approximate $\rho$ in trace norm by its compression to the finite spans on both sides. There the joint expectations are finite sums of products of scalar weak-limit integrals. Removing the compression proves convergence to the joint law generated by $\rho$ and the two limiting local POVMs. The local path laws on the actual reduced preparations are tight as well: truncate those states in trace norm and use faithful-input domination on the finite spans. Therefore product test identities determine the entire joint weak limit. This produces a single normal shared state with local record POVMs for every covered schedule and yields the quantum Bell restriction on reported outcomes.

An energy condition gives one concrete version of the preparation premise. If $H\ge0$ has finite-rank spectral projections below each finite energy cutoff and $\sup_n\operatorname{tr}(\rho_n H)\le E$, then the population outside the projection at energy $L$ is at most $E/L$. The trace norm of the difference from the compressed state is at most $2\sqrt{E/L}$, by purifying the state and applying the projection. Finite-dimensional compactness followed by this uniform tail estimate gives trace-norm relative compactness. The criterion concerns terminal record POVMs. Without control of intermediate quantum outputs, it does not give a continuation instrument for a new intervention inserted midway, and it does not show that A0–A5 and R supply the factorization assumed at the outset.

## 36. Preserving intermediate quantum memory in infinite dimension

Fix a separable memory Hilbert space, a faithful density operator $\sigma$, and a countable family of dyadic intervals and control words. Suppose each fine grid supplies a common normal CP path instrument $\mathcal I_n$ for each interval and word, with trace-preserving total maps and exact composition under record concatenation at aligned cuts. Include any allowed intervention as an instrument in the control family, with a fixed convention at the endpoints so it is used once. For each fixed interval and word assume two bounds, uniform over refinement:

1. The scalar path measures $\operatorname{tr}\mathcal I_n(dw)(\sigma)$ are tight.
2. The unconditional outputs $\mathcal I_n(\text{all})(\sigma)$ are relatively compact in trace norm.

The second bound is on the working memory at the end of each tested interval, including the earlier interval of every required split. It holds, for example, under a uniform output energy bound for a Hamiltonian with finite-rank spectral cutoffs.

For a vector $v$ in the finite span of eigenvectors of $\sigma$, the positive trace-class measure $\mathcal I_n(dw)(|v\rangle\langle v|)$ is dominated, in operator order, by $C_v\mathcal I_n(dw)(\sigma)$ for a finite $C_v$. Thus its scalar trace measures are tight, and its total output has uniformly small population outside sufficiently large finite-rank projections. Extract weak limits of finitely compressed matrix coefficients, and diagonalize over the compression size, a countable family of polarization vectors in these finite spans, and all intervals and words. The coefficient limits define positive trace-class measures. To see why no trace is lost, the trace of each uncompressed limiting measure is the scalar weak limit: the difference between its trace and each finite projected trace is uniformly bounded on every Borel event by the projection tail of the total output. Countable additivity in trace norm follows for a positive operator measure from countable additivity of that scalar trace. The trace-preserving normalization follows by integrating the constant test. The extension to matrix elements of finite-support inputs uses polarization.

For each bounded continuous path test $f$, the convergence of $\mathcal I_n(f)(X)$ for a finite-support input $X$ is in trace norm. Indeed, for positive $X$ the integrated error from compressing all outputs is bounded by $2\|f\|_\infty\sqrt{\operatorname{tr}\mathcal I_n(\mathrm{all})(X)\,\operatorname{tr}[(I-P)\mathcal I_n(\mathrm{all})(X)]}$. This follows by the positive-operator projection estimate and Cauchy–Schwarz in the scalar trace measure. Polarization gives the same convergence for finite-support matrix elements. For all trace-class inputs extend by density and the uniform boundedness of the integrated maps in trace norm, which follows by decomposing the input and the test into positive parts and using trace preservation. Positivity at each finite matrix amplification follows by the same convergence on finite-support amplified inputs and positive test functions. The extension is therefore a normal completely positive instrument after passing from continuous tests to Borel events by regularity.

For a split interval, let $f,g$ be bounded continuous tests on its two path segments. If primes denote the later instrument, then $\mathcal I'_n(g)(\mathcal I_n(f)(X))$ converges in trace norm to $\mathcal I'(g)(\mathcal I(f)(X))$: first replace the varying intermediate input by its trace-norm limit and then apply convergence for this fixed input. These identities determine the weak limits of the corresponding measures on pairs of segment paths. For positive $X$ the first path marginal is tight, and the second is tight because its input is the first total output, converging in trace norm. Tightness for a fixed intermediate input follows by finite-support approximation and faithful-input domination. Thus the pair measures are tight, and product tests identify their limits, including output matrix coefficients. Continuous concatenation now preserves the original coarse-interval composition identity. This step is where intermediate trace-norm compactness prevents a disappearing mode from carrying finite probability into a later test.

This proves a common normal coherent instrument on continuous records for the covered dyadic controls. It retains the state needed for a subsequent covered intervention, rather than only a terminal POVM. A fixed unlisted CPTP intervention at a deterministic covered cut can also be inserted between already constructed interval kernels by its trace-norm continuity; this defines the concatenated prediction, without certifying agreement with an independently specified target for that intervention. The argument does not supply output compactness from A0–A5 and R, and real-time control extensions would need corresponding uniform time regularity. As a basic failure mode, a channel preparing the basis state $|n\rangle$ has a tight deterministic record while its outputs have no trace-norm convergent subsequence. A later test of that mode can detect the entire probability that escaped every fixed finite-rank compression.

## 37. A short-interval criterion for real intervention times

Use the infinite-dimensional dyadic family from Section 36. For a constant action, represent each interval record on the common space $C([0,T])$ by extending its increment path as zero before the interval and as its terminal value after the interval. For adjacent intervals the padded path of their concatenation is the sum of the padded paths. Suppose, uniformly over dyadic endpoints and the finite action menu, that the following hold:

- The padded path laws on the faithful input $\sigma$ are tight in the supremum-norm topology.
- The unconditional memory outputs on $\sigma$ form a trace-norm relatively compact family.
- For every fixed trace-class input $X$, the unconditional channels on intervals of length at most $\delta$ obey $\|(\Phi_{s,t}-{\rm id})(X)\|_1\to0$ uniformly as $\delta\to0$.

The third condition is strong continuity on each trace-class input. Since the channels are uniformly bounded, it is also uniform on every trace-norm compact set of inputs by a finite-net argument. It does not impose continuity in unrestricted diamond norm.

Compare an interval with a nested core interval obtained by moving its endpoints inward by at most $\delta$. For a fixed positive finite-support input, couple the larger record with the padded core record by taking the rebased restriction to the core. The two padded paths differ by at most twice the modulus of continuity of the larger path at $\delta$: the left fragment contributes an offset and the right fragment contributes only its own increment. Tightness gives a modulus tending to zero in probability uniformly over intervals, and the same holds for the finite-support input by faithful-input domination. Consequently changing a bounded Lipschitz output test from the larger record to the padded core record changes its trace-class integral by a quantity tending to zero. Positivity bounds that trace norm by the scalar expected test error.

With the test now depending only on the core record, composition gives the larger output as the core instrument after the unconditional short left channel and before the unconditional short right channel. The left channel can be replaced by the identity with vanishing error for the fixed input. For the right channel, the core's integrated output, for nonnegative tests bounded by one, lies between zero and the core's unconditional output. Domination by a fixed multiple of the compact family of unconditional outputs on $\sigma$ gives uniformly small finite-rank tails for all such tested outputs. The projection estimate of Section 36 makes this tested family relatively compact in trace norm. The right channel thus approaches the identity uniformly on it. Real and imaginary parts and linearity extend the argument to arbitrary bounded Lipschitz tests and finite-support inputs; density and the uniform instrument norm bound then cover every fixed trace-class input.

Intersect two nearby intervals to use the same core. When they are disjoint or the core reduces to a point and the endpoint pairs approach one another, the two intervals themselves are short. Their padded records converge to zero in probability by the same uniform modulus, and their unconditional output tends to the original input. This proves continuity up to the zero-length identity instrument. Uniform tightness and finite-rank tails now give, as in Section 36, existence of subsequential instrument limits at every real endpoint pair. The continuity estimates determine a unique limit independent of dyadic approximants. Composition passes by trace-norm convergence on product tests and tightness on pairs of paths. The padded sum map used for concatenation is continuous and needs no moving-coordinate convention.

This gives a common normal instrument for finite control words at arbitrary prescribed real times. For example, on an oscillator one can use a strongly continuous unitary group commuting with a faithful thermal state and emit an independent Brownian record. The outputs on the thermal input are then constant, the padded Brownian laws are uniformly tight by the Brownian path modulus, and strong unitary continuity gives the channel condition on trace-class inputs by finite-rank approximation. This checks the criterion for an unbounded generator without requiring uniform diamond-norm continuity. The result does not yet extend the record-dependent stopping theorem to unbounded memory: the latter needs a summable control of short-channel errors on the states reached along stopped histories.

## 38. Record-dependent stopping with unbounded memory

Take the infinite-dimensional path instrument of Section 37 for a fixed deterministic control schedule. Let $H\ge0$ have finite-rank spectral cutoffs, and choose an eigenbasis for the increasing union of these subspaces. Suppose the unconditional short-interval channels $\Phi_{s,t}$ satisfy both of the following:

1. For every positive finite-energy trace-class input $X$, the output energy obeys
$$
\operatorname{tr}[H\Phi_{s,t}(X)]\le
\operatorname{tr}(HX)+C(t-s)\operatorname{tr}X.
$$
2. For every matrix unit $O$ of this eigenbasis, there is a finite $K_O$, independent of the interval, such that
$$
\|\Phi_{s,t}^*(O)-O\|\le K_O(t-s).
$$

The first condition ensures tightness at a random cut; the second controls finite-energy tests without a uniform diamond bound on the channel. Both conditions can be assumed just on the dyadic intervals used below.

As in Section 18, round a canonical record stopping time $\tau$ up to $\tau_n$ on nested dyadic grids. For an initial finite-energy positive input, branch states at the cuts are positive subnormalized operators. Integrate their energies over the continuing branches. The rule decides whether to continue at the current cut, so summing the first inequality over those branches telescopes the expectation of the energy of the running-or-stopped state. The total energy of the stopped instrument is at most the initial energy plus $CT$ times the input trace, uniformly in $n$. The same argument applies with a finite reference using $H\otimes I$. Finite-rank compression of memory therefore leaves uniformly small trace tails. The stopped path and time marginals are also tight, since they are obtained by rounding on the same full-record law.

To compare two rounded stops, freeze a bounded continuous weight of the stopped record at the earlier stop. For the later stop, telescope its expectation paired with any fixed $O$ through the intervening fine cells, as in Section 18. The absolute difference is at most
$$
\|f\|_\infty K_O\,\operatorname{tr}(X)\,\mathbb E_X|\tau_n-\tau_m|.
$$
Here $\mathbb E_X$ is under the normalized record law of a nonzero positive input $X$. The same estimate holds for $O$ tensored with any reference matrix unit of norm one. Replacing the test weight by its value at the later stop adds a term tending to zero by path continuity and bounded convergence. Thus every finite memory matrix coefficient has a unique weak limit at the stop. The uniform energy tail promotes this convergence to trace-norm convergence of the integrated outputs against each fixed bounded continuous test, by finite-rank compression. Polarization and density extend the stopped measures from inputs with finite energy support to all trace-class inputs, and the finite-reference tests preserve complete positivity. Trace preservation follows on the dense positive inputs from the same tail bound, and then on all inputs by continuity. This constructs one normal stopped instrument for an arbitrary bounded record stopping time with access to the full prefix.

For the unbounded oscillator evolution with generator $H$ and an independent Brownian record, the first estimate holds with $C=0$. For $O=|j\rangle\langle k|$, the adjoint unitary evolution multiplies it by a phase with frequency $E_j-E_k$, so one may take $K_O=|E_j-E_k|$ in units with $\hbar=1$. The constants need not be uniform over $j,k$. The same example shows why strong channel continuity can coexist with failure of unrestricted diamond-norm smallness. Repeated interventions in unbounded memory would also require energy control across the restart maps and the resulting conditional histories.

## 39. Repeated restarts with an input energy constraint

Use the normal infinite-dimensional instruments of Sections 37–38, with a finite action menu and uniform short-time bounds as in Section 38. Specify the record-dependent switch policy and its restart maps as in Section 22. Finite truncations are obtained by composing the stopped kernels and the normal trace-preserving CP restart maps. The stopped kernels are Borel in the inherited history and start time: as in Section 22, each dyadic rounding gives Borel kernels, and their limits on a countable family of scalar path tests, finite-support inputs and finite output matrix elements determine the stopped kernel. The limiting construction of a finite truncation is defined by these successive continuum kernels; it need not agree with an approximation that recomputes later decisions on a different sampled prefix.

Let $F_N$ be the effect on the initial memory for reaching the $N$th switch by $T$. It satisfies $0\le F_N\le I$ and is independent of the truncation order once that order is at least $N$. In the two truncations of orders $N$ and $M\ge N$, the output instruments agree on the event that switch $N$ is never reached. On the remaining branches, both output positive measures have total trace $\operatorname{tr}(\rho F_N)$ for input memory marginal $\rho$, even in the presence of a retained reference. Therefore their trace-norm distance as record-and-memory outputs, including that reference, is at most $2\operatorname{tr}(\rho F_N)$.

Suppose that for one faithful normal state $\sigma$, $\operatorname{tr}(\sigma F_N)\to0$. Use the finite-rank spectral projection $P_L$ of the input energy $H$ onto energies at most $L$. A uniform input energy bound $\operatorname{tr}(\rho H)\le E$ gives $\|\rho-P_L\rho P_L\|_1\le2\sqrt{E/L}$. There is a finite $c_L$ with $P_L\le c_L\sigma$ if the projection is a spectral projection of a faithful $\sigma$ diagonal in the energy eigenbasis, which we may choose for this test. More generally one may use finite-rank projections from the eigenbasis of an arbitrary faithful $\sigma$, since their strong convergence to the identity gives uniformly small compression error on the trace-norm compact energy-bounded input set. For the energy-aligned choice the resulting explicit bound is
$$
\operatorname{tr}(\rho F_N)
\le c_L\operatorname{tr}(\sigma F_N)+2\sqrt{E/L}.
$$
Taking $N\to\infty$ first and then $L\to\infty$ proves convergence of the truncated instruments uniformly on each input energy ball, including arbitrary references. Finite-energy inputs are trace-norm dense in the normal states, so the limiting finite-output tests define one normal normalized CP instrument on all trace-class inputs. Nonaccumulation is tested here on a single faithful preparation, and the energy bound converts it into uniform operational convergence on bounded-energy inputs.

An additive energy estimate at restarts makes the resulting instrument retain a finite energy budget as well. For example, suppose each restart map $\mathcal R_a$ satisfies $\operatorname{tr}[H\mathcal R_a(X)]\le\operatorname{tr}(HX)+J\operatorname{tr}X$ on positive finite-energy inputs. If the expected number of switches in the truncations is at most $K_E$ for inputs of energy at most $E$, then the stopped energy estimates of Section 38, summed over the intervening durations and restarts, bound the expected final energy by $E+CT+JK_E$. Lower semicontinuity of the energy under trace-norm convergence preserves this bound in the limit. The truncation convergence and this output energy estimate are different conclusions. A policy with mass on infinitely many interventions in finite time still needs a separate continuation rule at the accumulation point.

## 40. Accumulating switches with summable quantum kicks

Start with finite-dimensional coherent memory and a deterministic increasing sequence of switch times $t_k\uparrow t_*<T$. Before $t_*$ allow any prescribed sequence of actions from the finite menu. At switch $k$, apply a trace-preserving CP memory map $\mathcal R_k$ and do not write an additional discontinuous signal into the continuous record. The restart maps may depend on $k$. Suppose the unconditional constant-action channels satisfy the short-time diamond bound of Section 18, and suppose the kicks obey
$$
\sum_{k\ge1}\|\mathcal R_k-{\rm id}\|_\diamond<\infty.
$$
Also suppose that the continuous records through $t_N$, padded by holding their value after $t_N$, form a tight family on $C([0,t_*])$ on the normalized Choi input. This path condition holds, for example, if the record has uniformly bounded drift and continuous martingale noise with uniformly bounded quadratic-variation density: the associated increment moment estimates give uniform tightness of the stopped, padded paths.

Let $J_N$ be the record-and-memory Choi measure immediately after switch $N$, with that padded record. For $M>N$, test both instruments using a bounded Lipschitz function $f$ of the padded prefix through $t_N$. Fixing this prefix makes the later unconditional memory channel a deterministic composition of the base evolutions and the subsequent kicks. By telescoping its difference from the identity and using channel contractivity, the trace-norm discrepancy against this test is at most
$$
\|f\|_\infty
\left[K(t_M-t_N)+
\sum_{N<j\le M}\|\mathcal R_j-{\rm id}\|_\diamond\right].
$$
Changing the test in the later instrument to depend on the padded prefix through $t_M$ introduces only the extra record motion over $[t_N,t_M]$. The difference is bounded by the modulus of continuity of the later padded path at $t_*-t_N$. Tightness makes this modulus tend to zero in probability uniformly over $M$, hence the error of a bounded Lipschitz test tends to zero in expectation. The Choi measures are tight and every subsequential weak limit has the same matrix integrals. They therefore define one normalized completely positive record-and-memory instrument at $t_*$. Composition with a prescribed continuation after $t_*$ gives an instrument on the whole horizon. The tightness argument only gives weak convergence of the path instrument, rather than TV convergence of the padded path laws.

Summability is sufficient, and energy control alone cannot replace it. For instance, take a qubit with identity evolution between the switches, zero record, and apply the Pauli $X$ channel at every switch. On input $|0\rangle$, even and odd prefix lengths leave orthogonal output states, so there is no accumulation-point instrument obtained by this truncation. A bounded, or even constant, memory energy does not prevent that failure. In the positive control, rotations $\mathcal R_k(\rho)=e^{-i\alpha_k H_0}\rho e^{i\alpha_k H_0}$ with bounded $H_0$ and $\sum_k|\alpha_k|<\infty$ meet the kick condition. This addresses deterministic accumulation with small kicks; it does not select a canonical continuation for arbitrary chatter or characterize all convergent products of instruments.

## 41. A fixed normal shared state cannot supply the full Brownian correlation

The full-waveform obstruction of Section 25 extends beyond finite shared dimensions. Suppose the two sites start from one normal state $\rho$ on a tensor product of separable Hilbert spaces, and their complete local outputs are generated by product local POVMs, including any private apparatus and local processing. There is no additional correlated resource arriving during the experiment. For the fixed-setting target $P$ with $0<|\rho_{\mathrm{corr}}|<1$, let $Q$ be the resulting joint path law.

Choose increasing finite-rank projections $P_L$ on Bob's shared subsystem converging strongly to the identity and compress only that input. The normalized compressed state $\rho_L$ tends to $\rho$ in trace norm. For example, a purification projected on Bob's factor and then normalized has squared overlap with the original purification equal to the retained probability, which tends to one. Applying the same local POVMs, with Bob's POVM restricted to the compressed space, gives a law $Q_L$ with
$$
\operatorname{TV}(Q,Q_L)\le\tfrac12\|\rho-\rho_L\|_1\longrightarrow0.
$$
By Section 25 the distance $\operatorname{TV}(P,Q_L)$ is one for every finite $L$, since its converse needed only Bob's dimension to be finite. The triangle inequality gives $\operatorname{TV}(P,Q)=1$. This argument uses normality of the initial shared state rather than a finite mean energy bound, and permits arbitrarily many local degrees of freedom and arbitrary private randomness. The same conclusion at finite shared dimensions is uniform over the choice of POVMs; hence finite-dimensional compressibility of one state's tail cannot be bypassed by making the POVMs depend on the reporting resolution.

There is also a quantitative restriction for a fixed finite number $m$ of oscillator modes at Bob's site. Use total excitation number as the energy operator. The subspace at excitation at most $L$ has dimension $\binom{\lfloor L\rfloor+m}{m}$. Suppose models for $n$ normalized windows have error at most a fixed $\varepsilon<1$ and Bob's expected excitation is at most $E_n$. Keep excitation at most $L_n$ proportional to $1+E_n$, with constant chosen so that the compression adds TV at most $(1-\varepsilon)/2$. This is possible by the Markov tail and the purification estimate above. Apply the finite-dimensional converse of Section 25 to the compressed model, whose TV is still bounded away from one, to obtain
$$
\liminf_{n\to\infty}\frac{\log(1+E_n)}{n}
\ge \frac{I_{\rho_{\mathrm{corr}}}}{m},
\qquad I_{\rho_{\mathrm{corr}}}=-\tfrac12\log(1-\rho_{\mathrm{corr}}^2).
$$
The binomial dimension grows only polynomially in $L_n$ for fixed $m$. This does not contradict the construction using one squeezed pair per reported window, which increases the number of prepared modes with $n$.

Thus the unrestricted shared Brownian streams in PR #11 cannot be folded into one fixed normal tensor-product preparation with private local dynamics and reproduce the full target law, even in the Bell-local range. An abstract shared classical stream or a continuously supplied correlated field is a different resource premise. The proof does not classify general shared operator algebras or field states outside the fixed normal tensor-product representation.

## 42. A locally normal field resource outside the fixed Fock preparation

For $0<r<1/\sqrt2$, the two-pair construction of Section 27 can be supplied on a continuum by a state that is normal on each finite collection of modes. Fix a real orthonormal basis $(e_k)$ of $L^2([0,T])$. In each mode $k$ prepare the same two independent squeezed pairs, with normalized position correlation $c=\sqrt2 r$. The finite collections have consistent tensor-product states, defining a state on the norm closure of the increasing algebra of bounded finite-mode observables: consistency defines a positive normalized functional on the union, and its norm-one bound extends it to the closure. No global density operator on the vacuum Fock tensor product is presumed.

Measure the commuting position quadratures, and write their normalized outcomes in mode $k$ as $(U_{1k},V_{1k},U_{2k},V_{2k})$. Each finite collection has the Gaussian law of the corresponding finite-mode state. The countable outcome distribution exists by consistency. For each real $f\in L^2([0,T])$, define $U_i(f)=\sum_k\langle f,e_k\rangle U_{ik}$ and likewise $V_i(f)$, with convergence in mean square. Each process is a centered Gaussian linear functional. Its same-stream covariance is $\langle f,g\rangle$, and the cross covariance between $U_i(f)$ and $V_i(g)$ is $c\langle f,g\rangle$. The streams indexed by distinct $i$ are independent. Taking $f=\mathbf 1_{[0,t]}$ gives a jointly continuous Brownian version. Disjoint time increments of the four streams are jointly independent because their cross covariances vanish for disjoint supports and the joint law is Gaussian.

Each site uses only its local streams. Alice selects $U_1$ or $U_2$. Bob selects $(V_1+V_2)/\sqrt2$ or $(V_1-V_2)/\sqrt2$. The resulting fixed-setting path laws reproduce the four covariance signs of PR #11, including the correlations of bridges within reporting cells. A controller can use the increment algebra locally available through its time $t$ and reveal no future increments. For cellwise adaptive controls, independent increments give the desired conditional laws. For already realized predictable controls the stochastic-integral construction of Section 28 applies with the local coefficient vectors just specified. This is a record realization from commuting quadratures, not a claim that arbitrary interventions on the field preserve the same dynamics.

There is a direct obstruction to extending the finite-mode states to one normal state in the ordinary vacuum Fock representation. In that representation the projection $Q_N$ onto states with vacuum in all modes indexed above $N$ increases strongly to the identity. Indeed, finite-particle vectors using finitely many basis modes lie in the union of its ranges and are dense. On Bob's side alone, any one of his squeezed streams has one-mode vacuum probability $1-\lambda<1$, where $\lambda=\tanh^2s$ is the geometric parameter of Section 26. Any hypothetical normal extension would satisfy $\operatorname{tr}(\rho Q_N)\le(1-\lambda)^K$ for every $K$, because $Q_N$ requires vacuum in particular in the next $K$ modes, whose joint marginal is the prescribed product. Thus it would give $\operatorname{tr}(\rho Q_N)=0$ for every $N$, contradicting normality and $Q_N\uparrow I$. The mean number in the first $N$ modes also grows linearly. This realizes the continuum correlations by changing the shared resource premise in Section 41 rather than by hiding them in one normal vacuum-Fock preparation. At $r=1/\sqrt2$ this squeezed-state construction would need infinite squeezing per mode; the README's abstract classical white-noise resource still realizes the boundary law.

## 43. Localized quantum interventions on the supplied field

The field state of Section 42 can be defined independently of its enumeration of wavepacket modes. Use the Weyl algebra on the real position and momentum test spaces of the four local streams. The symplectic form is the canonical one with the $L^2$ temporal inner product. The joint Gaussian covariance is the finite two-pair squeezed covariance tensored with the identity on temporal $L^2$. Its characteristic function defines a state: for a finite set of Weyl arguments, project the temporal functions onto finite basis spans. The corresponding positivity matrices are those of the normal finite-mode states and converge entrywise by continuity of the inner product and the covariance form. Positivity and normalization therefore pass to all finite lists of Weyl arguments. This is a quasifree construction in the established sense of the [CCR representation literature](https://ems.press/journals/prims/articles/2523).

The orthogonality of temporal subspaces gives more than the independence of the observed quadratures. For any real closed temporal subspace $F\subset L^2([0,T])$, include both canonical quadratures and all four streams on $F$ and on $F^\perp$. Weyl operators from the two sets commute by the symplectic form, and the state factorizes over them because the Gaussian covariance has no cross term between $F$ and $F^\perp$. For finite-dimensional $F$, its factor has the normal finite-mode density operator of Section 42 in any orthonormal basis of $F$. This permits arbitrary normal CP instruments on the chosen local wavepacket modes of that factor, leaving the complement's representation and state intact. Local instruments on the two sites act on different tensor factors of the finite-mode subsystem even when the subsystem's preparation is entangled.

A causal protocol is available with a finite sequence of declared time blocks. At the start of a block, each site may use its earlier classical transcript to select a normal CP instrument from a finite menu on predetermined local modes supported strictly within that block, optionally acting jointly with a retained local quantum ancilla. The selected finite-mode intervention is a block input operation on the supplied modes, before that block's quadrature read. It is not an operation on modes whose output has already been emitted. Use the finite span of all wavepackets in the block's menu at both sites as $F$. Factorization across distinct time blocks follows from their orthogonal temporal supports. Hence the unused future blocks retain the same state and do not depend on earlier local decisions. Within the current block the countable quadrature record is well defined after the intervention. Its part from $F^\perp$ is a continuous Gaussian path: it is obtained from the unmodified Brownian quadrature path by subtracting the finitely many wavepacket contributions. Its part on $F$ is a finite sum of quadrature outcomes multiplied by the continuous functions $t\mapsto\int_0^t f(u)\,du$. An arbitrary normal finite-mode state after the intervention still gives finite quadrature outcomes almost surely, so the sum has continuous paths without a moment bound on that output state.

Use the ordinary instrument composition on each finite-mode factor and retained ancillas; the independent complement records can be appended through their path measures. Reporting-grid changes are then restrictions of the same underlying block records. Later decisions based on passive copies of past classical records leave the unread law unchanged when the extra copy is discarded. This gives a shared-field continuum realization with noncommuting local operations on specified finite wavepacket sets. It does not permit an instantaneous operation on all modes in a time interval or arbitrary overlapping intervention supports, and it does not identify the block-input operation with an instantaneous local coupling at every point of the wavepacket.

## 44. An informative continuous coupling to a shared field

There is an exact local coupling that goes beyond applying a gate before a whole wavepacket block. Use a single pair of squeezed streams from Section 42, with a fixed position correlation $\rho\in(-1,1)$. Rescale the two positions canonically so their covariance in a normalized temporal mode is $C=\begin{pmatrix}1&\rho\\\rho&1\end{pmatrix}$. The pure squeezed state in these coordinates has real position wavefunction proportional to $\exp(-z^\top C^{-1}z/4)$. Let $X_A,X_B$ be bounded self-adjoint probes on finite-dimensional systems at the two sites. They commute because they act on different factors. Write $P_x$ for their joint spectral projections, with eigenvalue vector $x=(x_A,x_B)$.

On any interval $I$ of length $h$, couple each site to its own field momentum with a controlled translation of position by $\sqrt h\,X_i$ in the normalized mode $\mathbf1_I/\sqrt h$. The two unitaries act on different factors. This is the Weyl displacement with temporal coefficient $\mathbf1_I X_i$, and it factors exactly over any adjacent subdivision of $I$: the coefficient adds under subdivision and the momentum generators for disjoint temporal modes commute. The same system observables are held fixed on that interval. This yields a time-local family in the sense that the evolution through any cut uses only field modes supported up to that time, with no pre-operation on a mode spanning the cut.

Record the two positions through time, with increments normalized back to variance $hC$. Under the centered Brownian reference law $\nu_C$, the interval outcome map for its increment $y$ has the single Kraus density
$$
M_h(y)=\sum_x P_x\,
\exp\!\left(\tfrac12 x^\top C^{-1}y-\tfrac h4 x^\top C^{-1}x\right).
$$
Indeed, in an $x$ sector the controlled translation shifts the position density from mean zero to mean $hx$ with the same covariance $hC$. The real wavefunction multiplies by the square root of this likelihood ratio. Gaussian integration gives $\int M_h(y)^*M_h(y)\,\nu_C(dy)=I$. The sector projections then give $M_k(z)M_h(y)=M_{h+k}(y+z)$. Thus on $[0,t]$ the path instrument is
$$
\mathcal I_t(A)(\eta)=\int_A M_t(Y_t)\,\eta\,M_t(Y_t)^*\,\nu_C(dY)
$$
for any measurable record event $A$, including after tensoring with a reference. Conditional on a spectral sector the record has drift $x$, while off-diagonal memory blocks survive with the appropriate outcome-dependent weights. Averaging this instrument multiplies a block $P_x\eta P_{x'}$ by $\exp[-t(x-x')^\top C^{-1}(x-x')/8]$. In the control $\rho=0$ both the readout and the averaged dephasing reduce to products of the corresponding local Gaussian measurements.

The record includes actual information about a system observable; it is not merely a separate noise stream. Past increments are classical outcomes and can be copied without re-probing the system. If noncommuting local control instruments are inserted at finitely many prescribed times, compose the adjoining couplings with those instruments using the untouched future field factors. The formula with one constant $X_i$ applies on each interval between controls; it is not asserted for a continuously rotating noncommuting probe. This construction treats one fixed field correlation. It does not implement all four setting-dependent readout laws of PR #11 with this same pair while simultaneously using the displayed single-Kraus formula.

## 45. Continuously rotating local probes

Keep the fixed nonsingular covariance $C$ of Section 44. Let $X_A(t),X_B(t)$ be bounded norm-continuous deterministic self-adjoint probes on their respective finite-dimensional systems. At each time they commute with one another because of the spatial tensor factors, but a site's probe may fail to commute with its own earlier values. Write the two components as $X_j(t)$ and set
$$
G_i(t)=\frac12\sum_j(C^{-1})_{ij}X_j(t),
\qquad
D(t)=\sum_{i,k} C_{ik}G_i(t)G_k(t).
$$
On the common centered Brownian reference law with covariance $C$, solve the linear matrix Itô equation
$$
dM_t=\sum_i G_i(t)M_t\,dY_i(t)-\tfrac12D(t)M_t\,dt,\qquad M_0=I.
$$
For constant probes, the coefficients commute and the stochastic exponential is exactly the Kraus density of Section 44. For changing probes this equation specifies time ordering rather than commuting the probes at distinct times. Itô multiplication gives zero drift for $M_t^*M_t$, because the quadratic term is $M_t^*D(t)M_t\,dt$. Bounded coefficients yield finite second moments on a bounded horizon, and the mean of $M_t^*M_t$ is $I$ by the martingale identity, or by the step approximation below. Hence the path measure with quantum output $\int_A M_t\eta M_t^*\,d\nu_C$ is normalized and completely positive, including on reference extensions.

Approximate the probes by deterministic step functions on partitions with mesh tending to zero. Each approximate equation has an exact instrument on the full continuous Brownian path: use the local field couplings of Section 44 with constant probe on each cell and concatenate. These instruments share the same reference measure, including the paths between partition points. The step solution $M^{(n)}$ is their product of chronological Kraus densities. To compare it with $M$, subtract the two linear stochastic equations. The bounded coefficients and the Itô isometry give uniform second-moment bounds; the maximal $L^2$ inequality and Gronwall's inequality then bound $\mathbb E\sup_{t\le T}\|M_t^{(n)}-M_t\|_{\mathrm{HS}}^2$ by a constant times the squared uniform coefficient error. This tends to zero by norm continuity.

For a normalized input with any reference, the trace norm of the difference of the pathwise outputs is bounded by
$$
\|\eta\|_1\|M_t^{(n)}-M_t\|
\bigl(\|M_t^{(n)}\|+\|M_t\|\bigr).
$$
Integrating and using Cauchy–Schwarz gives convergence in record-and-output trace-norm variation, uniformly over inputs and reference extensions. Thus this limit controls the full waveform instrument, not only the sampled paths. The reason the exact-path singularity from Section 28 does not apply is that every approximation has the same reference covariance $C$; the probe changes the likelihood and conditional state. For example, one site may use $X_A(t)=\cos(\omega t)Z+\sin(\omega t)X$ on a qubit while the other keeps a fixed local probe. This supplies a controlled limit of local observable couplings with noncommutation across time. It does not construct a limiting field unitary tested by arbitrary output field observables, or address changing the field covariance with the probe setting.

## 46. Predictable local feedback with fixed detector covariance

In Section 45, replace each deterministic probe $X_i(t)$ by a bounded self-adjoint predictable functional $X_i(t,Y_i)$ of that site's own past record. Define the functionals first on the canonical centered Brownian reference path space with covariance $C$. The measurement law is constructed by the instrument and is absolutely continuous with respect to this reference, so versions that agree almost everywhere in time and reference probability give the same result. The two probe operators at a given time still commute on the spatial tensor product, regardless of how the records are correlated. The matrix equation of Section 45 has bounded predictable coefficients, and defines an adapted Kraus process $M$.

Approximate each probe by uniformly bounded self-adjoint elementary predictable processes using only its own record. Such processes are dense in the bounded predictable class in $L^2(dt\,d\nu_C)$: the local predictable sigma-algebra is generated by time intervals whose coefficient is measurable at the left endpoint, and finite linear combinations approximate its bounded functions. Taking conditional expectations of finite-dimensional matrix entries and projecting to the bounded self-adjoint operator ball allows a common bound to be enforced. Use a common schedule of partition points for the two sites. On each cell, given the realized prefix, the two conditional operations are exactly the local constant-probe instruments of Section 44. Independent future field increments and composition make every elementary approximation a causal local experiment, with no use of the remote observation to choose a probe.

The convergence estimate must account for random coefficient errors. Bounded coefficients give a uniform fourth-moment bound for $\sup_{t\le T}\|M_t\|_{\mathrm{HS}}$ and the analogous approximations, by the martingale maximal inequalities and Gronwall. Terms from subtracting the equations are bounded using
$$
\mathbb E\int_0^T\|(G_i^{(n)}-G_i)M_t\|_{\mathrm{HS}}^2dt
\ \le\
\left(\mathbb E\int_0^T\|G_i^{(n)}-G_i\|^4dt\right)^{1/2}
\left(\mathbb E\int_0^T\|M_t\|_{\mathrm{HS}}^4dt\right)^{1/2}.
$$
The first factor tends to zero because the coefficient errors are bounded and converge in $L^2$. The same holds for the drift coefficient $D$. The stochastic maximal estimate and Gronwall therefore give $\mathbb E\sup_{t\le T}\|M_t^{(n)}-M_t\|_{\mathrm{HS}}^2\to0$. The reference-path variation bound of Section 45 gives convergence of the full record-and-memory instruments, uniformly on reference-extended normalized inputs. Normalization holds by passage from the elementary approximations. Thus the feedback prescription defines one physical record law and conditional state through the CP path measure rather than presupposing a solution under the physical law.

There is also an immediate stopping version in this class. For a bounded canonical record stopping time $\tau$, evaluate the Kraus process at $\tau$ and retain the time and stopped record by pushforward. Normalization follows from optional sampling of $M_t^*M_t$, which is a true martingale on the bounded horizon by the fourth-moment estimate. The same uniform process bound proves convergence in record-and-memory variation for the elementary probe approximations when the same stopping functional is evaluated on the full record in each model. This does not assert variation convergence when the stop itself is rounded to a reporting grid or computed from fewer samples. The assumption of fixed detector covariance remains essential to using one common reference measure.

## 47. Informative readout at all four settings from one field state

Fix a Brownian correlation magnitude $0<r<1/\sqrt2$ and put $c=\sqrt2r$. Use the same two squeezed pairs per temporal mode as in Section 42. In the order Alice's two positions followed by Bob's two positions, the normalized four-channel covariance is
$$
\Gamma=\begin{pmatrix}I_2&cI_2\\cI_2&I_2\end{pmatrix}.
$$
For one setting pair let $R$ be the $2\times4$ matrix of selected unit directions: Alice chooses her coordinate $1$ or $2$, and Bob chooses the normalized sum or difference of his coordinates. The rows are orthonormal and confined to their respective sites. Couple the two system probes locally by displacing the four-channel position vector in direction $R^\top x$ in joint spectral sector $x$. Report the selected two channels and discard the orthogonal local channels. The retained covariance is $C=R\Gamma R^\top$, with unit variances and cross entry $\rho\in\{r,-r\}$. The retained increment in sector $x$ has mean $hx$ on a time interval of length $h$. Thus setting choices change both local probe readout and the cross covariance while using one setting-independent shared field state.

The four-channel instrument is the Gaussian square-root likelihood instrument of Section 44 with covariance $\Gamma$ and mean shift $hR^\top x$. In the reduced two-channel record, the conditional hidden Gaussian covariance is the same in every sector, but the conditional hidden means can depend on $x$. Integrating the product of the two hidden square-root likelihoods for a block $P_x\eta P_{x'}$ gives the hidden Gaussian affinity. The retained record density for this block, relative to the centered two-channel Brownian law with covariance $C$, is consequently
$$
\sqrt{\ell_x(y)\ell_{x'}(y)}\,
\exp\!\left[-\frac h8(x-x')^\top
   \bigl(R\Gamma^{-1}R^\top-C^{-1}\bigr)(x-x')\right],
\qquad
\ell_x(y)=\exp\!\left(x^\top C^{-1}y-\frac h2 x^\top C^{-1}x\right).
$$
For example, the matrix in the extra exponent is obtained by subtracting the retained contribution to the full Gaussian shift norm from the full contribution. This follows directly by completing the square in the hidden conditional Gaussian density, or from the block inverse formula for its covariance. In this construction,
$$
R\Gamma^{-1}R^\top-C^{-1}=\frac{r^2}{1-2r^2}\,C^{-1}.
$$
Thus the unreported field quadratures cause an explicit extra dephasing, even for fixed settings, compared with the dedicated pure two-channel meter of Section 44. Omitting that factor would match sector probabilities and give incorrect quantum coherences. At $r=0$ the factor is one and the model reduces to two independent local meters.

With probes and settings fixed between cuts, the likelihood and hidden-affinity factors both multiply under subdivision. Equivalently the full path instrument comes from local Weyl translations on successive temporal subspaces, followed by discarding the unreported channels. Finite scheduled interventions and setting choices based on earlier local records compose using the same unused future field. With both probes set to zero the model recovers the four Brownian path laws of PR #11. This construction does not assert uniform full-waveform variation when the reported covariance schedule itself is approximated; Section 28 shows why this can fail. The squeezed resource used here is also restricted to the open local range.

## 48. A fixed four-channel reference for changing readout settings

The two-channel reports of Section 47 have setting-dependent covariance, so different setting schedules need not share a useful two-channel reference measure. Keep the full four-channel Brownian path $Y$ with covariance $\Gamma$ as a reference instead. For each time $t$ let $R_t$ be a $2\times4$ matrix of selected unit directions, with one site-local row per site. Let $X(t)$ be the column of two bounded self-adjoint local probes and write $L(t)=R_t^\top X(t)$ for the four displacement operators. Allow $R_t$ and $X(t)$ to be bounded predictable functions of each site's available local history on this reference. Deterministic setting changes are included. If the rule is specified using only the selected report rather than the full local detector history, the predictable coefficients must be realized consistently with that report; the statement below does not assume existence for an arbitrary implicit feedback equation.

For the full record use the equation of Section 45, replacing $C$ by $\Gamma$ and the probe column by $L$. At every fixed time the components of $L$ commute, since each is a scalar multiple of its site's probe. Elementary local controls are exact Gaussian field instruments on each cell. Bounded local predictable approximations in $L^2(dt\,d\nu_\Gamma)$ give the same full raw path-and-memory convergence as Section 46. The proof applies to the displacement operators since products of the bounded approximating settings and probes converge in that norm. Thus the instrument with all channels measured has a single fixed reference even when the eventual reported cross covariance changes.

For elementary controls the two-channel report is the cellwise projection of the full increments, with all other data discarded after any allowed local decisions. In the limit the report is
$$
Z_t=\int_0^t R_u\,dY_u,\qquad
[Z]_t=\int_0^t R_u\Gamma R_u^\top\,du.
$$
By Itô isometry and the maximal inequality, approximating $R$ in $L^2$ gives uniform path convergence in probability of these projected records under the reference. Meanwhile the full Kraus densities converge in integrated trace norm uniformly over normalized inputs and references. For a bounded Lipschitz test of the report, add and subtract the expectation using the limiting Kraus density and the approximating report. The first difference is bounded by the full instrument error. The second tends to zero by Cauchy–Schwarz, the uniform fourth-moment bound on the Kraus process, and bounded convergence in probability for the test difference. This proves weak convergence of the reported path instrument against such tests, with trace-norm convergence of the tested output states. It does not require comparing the different two-channel laws against one another as if they had the same covariance. If the setting process is the same in all approximations, the projection is a common measurable map, so the stronger full-instrument variation bound contracts under reporting.

For deterministic settings with different cumulative cross covariations, the reported full waveform laws can still be mutually singular. Each quantum law is absolutely continuous with respect to its own pushed-forward reference law, and the reference quadratic-covariation events have probability one under the corresponding physical law as well. In particular, a switch-time displacement can preserve the strong four-channel instrument convergence and give the weak projected convergence just proved, while projected waveform TV stays one. This separates the resource used for the continuum construction from the operational topology of the setting-dependent reports.

## 49. The energy cost of approaching the covariance boundary

Consider one temporal mode, with four canonical oscillator pairs and units $[q_i,p_j]=i\delta_{ij}$. Require the reported setting table to be obtained from four commuting position quadratures, one per site and setting, with a common physical position variance $v>0$. Divide by $\sqrt v$ to give normalized outputs. Leave the within-site correlations and position–momentum cross covariances arbitrary, and suppose the cross-site correlations have the PR #11 form $(r,r,r,-r)$. This is the simultaneous quadrature-table architecture used in Sections 42 and 47, after a local orthogonal change of Bob's output coordinates. It is narrower than arbitrary local quantum instruments.

Write $c=\sqrt2r$ and $O=2^{-1/2}\begin{pmatrix}1&1\\1&-1\end{pmatrix}$. The physical position covariance is
$$
Q=v\begin{pmatrix}A&cO\\cO^\top&B\end{pmatrix},
\qquad \operatorname{tr}A=\operatorname{tr}B=2.
$$
Use the two orthogonal subspaces of vectors $(u,\pm O^\top u)/\sqrt2$. The traces of the restricted position covariances are $2v(1+c)$ and $2v(1-c)$. At $c=1$ the second subspace therefore has zero variance, by positivity. Every direction in it has a canonical conjugate momentum, so the uncertainty inequality rules out a normal preparation with finite second moments. More quantitatively, for $0<c<1$, the inequality between the diagonal entries of a positive matrix and its inverse in any orthonormal basis gives
$$
\operatorname{tr}Q^{-1}\ge \frac{2}{v(1+c)}+\frac{2}{v(1-c)}
=\frac{4}{v(1-c^2)}.
$$
Indeed, use a basis adapted to the two subspaces, apply $\langle u,Q^{-1}u\rangle\ge1/\langle u,Qu\rangle$ for unit $u$, and sum the reciprocal bounds within each pair. If the momentum covariance is $P$, then $\operatorname{tr}P\ge \tfrac14\operatorname{tr}Q^{-1}$: choose an orthonormal eigenbasis of $Q$, and apply the scalar canonical uncertainty inequality to each position and its rotated conjugate momentum. Nonzero first moments can only increase the excitation cost.

The total mean oscillator excitation of the four modes is therefore at least
$$
\frac{\operatorname{tr}Q+\operatorname{tr}P-4}{2}
\ \ge\ 2v+\frac{1}{2v(1-c^2)}-2.
$$
Minimizing over the common calibration $v$ gives $2/\sqrt{1-c^2}-2$. This is attained by the two independent squeezed pairs with $A=B=I$ and $c=\tanh(2s)$, whose total mean excitation is $4\sinh^2s$. Hence the four-mode resource cost is sharp in this architecture, regardless of Gaussianity of the proposed competing state. For the specific informative instrument of Section 47, the extra dephasing exponent also diverges as $r\uparrow1/\sqrt2$ for any fixed positive duration and distinct probe sectors: $C$ remains nonsingular, but the factor $r^2/(1-2r^2)$ diverges. The reduced record law stays well defined while those conditional coherences are lost in that limit.

This calculation does not give an energy lower bound for arbitrary quantum entanglement and arbitrary measurements, or preclude the classical white-noise realization at the endpoint. It isolates why the exact boundary cannot be reached by scaling up the same commuting quadrature-table meter at finite energy.

## 50. The limiting informative instrument at the covariance boundary

Fix the setting pair and probe sector projections of Section 47, and take $r\uparrow r_*:=1/\sqrt2$. Write $C_r$ for the retained covariance and $C_*$ for its nonsingular limit. Compare the instruments in whitened record coordinates $W=C_r^{-1/2}Y$, which have a common standard Brownian reference. The likelihood of sector $x$ over duration $t$ is then that of a constant drift $C_r^{-1/2}x$. The extra hidden-channel factor on an off-diagonal block is
$$
\exp\!\left[-\frac{t}{8}\frac{r^2}{1-2r^2}
(x-x')^\top C_r^{-1}(x-x')\right].
$$
For each fixed $t>0$, the factor tends to zero for distinct joint probe eigenvalues. The diagonal likelihoods converge in $L^1$ of the reference because finite-time Gaussian drift laws are continuous in their drifts in TV, with the same independent bridge. The off-diagonal square-root likelihood product has $L^1$ norm at most one by Cauchy–Schwarz. There are finitely many probe sectors, so these bounds prove convergence in record-and-memory trace-norm variation, uniformly over normalized inputs with a reference, after the stated whitening. In the untransformed path coordinates the covariation changes with $r$, so full waveform TV does not converge there.

In physical coordinates at the boundary, the limiting positive-duration instrument can be implemented with a different local resource. Make local projective measurements of the two probes at the start, keep their eigenvalues to drive local drifts, and add the setting-independent shared classical streams of the README at the boundary covariance. Discard the projective labels from the reported waveform. This gives the boundary record-and-memory law
$$
\mathcal I_{*,t}(A)(\eta)
=\sum_x \Pr_{C_*}\{W+(\cdot)x\in A\}\,P_x\eta P_x,
$$
where the noise in the probability has covariance rate $C_*$. Thus the positive-duration limit is an effectively instantaneous local dephasing followed by a noisy drift record. The sector label can be exposed by a separate local copy of the projective record. The finite waveform alone cannot identify that label exactly: each pair of finite drift likelihoods is strictly positive with respect to the same nonsingular reference law. If those labels are the theory's selections, an R1 claim must include access to that separate record.

The limiting family has a boundary layer at the initial time. Let $t_r\to0$ and $\Delta_r=1-2r^2$. Rescale the whitened time interval to length one, dividing the whitened path by $\sqrt{t_r}$. The drift then vanishes, so its record likelihood tends to one. If $t_r/\Delta_r\to\alpha\in[0,\infty)$, the memory map nevertheless multiplies the $x,x'$ block by
$$
\exp\!\left[-\frac{\alpha}{16}(x-x')^\top C_*^{-1}(x-x')\right].
$$
If $t_r/\Delta_r\to\infty$, distinct-sector blocks vanish instead. These limits follow directly from the same finite-block estimates. In particular, the limiting positive-duration family is discontinuous at zero as a memory instrument when distinct sectors are present. A time-regular continuum theory at the boundary must count the instantaneous projective operation explicitly or supply a different boundary construction.

## 51. A time-regular informative meter at the boundary

The instantaneous dephasing of Section 50 is a feature of the meter being taken to its squeezing limit. A different boundary instrument can keep the PR #11 quadratic covariation without that jump. Fix a setting pair and let $B$ be its boundary Brownian pair with covariance rate $C_*$ from the shared classical construction in the README. Independently, monitor each local probe by an ordinary local Gaussian meter. Under a common centered reference, let $U_A,U_B$ be the independent standard Brownian detector records of these meters. In sector $x$, the local detector mean is $gxt$ for a finite constant $g>0$. The joint Kraus density from the two independent meters is
$$
K_t(U)=\sum_x P_x\exp\!\left(\frac g2 x^\top U_t-\frac{g^2t}{4}|x|^2\right).
$$
At each site retain its own detector history to produce the public report
$$
Y_i(t)=B_i(t)+\kappa\int_0^t U_i(s)\,ds,\qquad \kappa>0 .
$$
The report map is local and causal. The full instrument is the product of the local detector operations and the independent shared classical noise, followed by that report map. It is CP and compatible with reporting refinements; continuation can retain the two local detector values for the drift update. The report diffusion covariation is exactly $[Y_i,Y_j]_t=(C_*)_{ij}t$ because the added integrals have finite variation. In sector $x$, the report mean is $\kappa gxt^2/2$, so distinct probe values can be distinguished statistically at every positive duration. The complete report law differs from Section 50's constant-drift law, since the integrated detector noise also contributes to its ordinary covariance.

The reduced report instrument retains nonzero coherence between distinct probe sectors at every finite time. To see this on the centered joint reference, condition on the whole report through $t$. Let $m(Y)=\mathbb E[U_t\mid Y]$ and $V_t=\operatorname{Cov}(U_t\mid Y)$. Joint Gaussianity makes $V_t$ deterministic and $0\le V_t\le tI$. The density multiplying $P_x\eta P_{x'}$ is the conditional expectation of the product of the two corresponding amplitudes in $K_t(U)$. Gaussian conditional integration gives a positive factor equal to the geometric mean of the two diagonal report likelihoods times
$$
\exp\!\left[-\frac{g^2}{8}(x-x')^\top V_t(x-x')\right].
$$
For instance, this follows by applying the conditional moment-generating function to the vector $g(x+x')/2$ for the off-diagonal block, and to $gx$ and $gx'$ for the two diagonal terms. The factor lies between $\exp[-g^2t|x-x'|^2/8]$ and one. The average memory channel, obtained by discarding the entire report, dephases by $\exp[-g^2t|x-x'|^2/8]$ and tends to the identity as $t\downarrow0$.

The boundary correlations here are carried by a supplied classical noise stream, and the probe information is carried by a finite-variation term sourced by independent local quantum measurements. Passive copying applies to the public report. The construction gives neither exact instantaneous sector readout from that report nor the boundary limit of the direct displacement meter. It shows that an informative, time-regular quantum instrument with the same boundary diffusion covariation is possible once the resource and readout architecture are changed.

## 52. Exact information and hidden dephasing in the time-regular boundary meter

In Section 51 set $V_t=\operatorname{Cov}(U_t\mid Y_{[0,t]})$ and $J_t=tI-V_t$. Orthogonally diagonalize the noise covariance $C_*$ and write its eigenvalues as $\lambda_+,\lambda_->0$. In those coordinates the two conditional estimation problems decouple. In one coordinate, write $\lambda$ for the noise variance rate and $dY_s=\kappa U_s\,ds+\sqrt{\lambda}\,dB_s$ with $U,B$ independent standard Brownian motions. The conditional mean of $U_t$ is the linear Gaussian projection $\int_0^t k_t(s)\,dY_s$. Orthogonality to every deterministic integral against $Y$ gives the equation
$$
\lambda k_t(s)+\kappa^2\int_0^t\min(s,u)k_t(u)\,du=\kappa s.
$$
Differentiating gives $k_t''=(\kappa^2/\lambda)k_t$ with $k_t(0)=0$ and $k_t'(t)=\kappa/\lambda$. The solution is $k_t(s)=\sinh(\kappa s/\sqrt\lambda)/[\sqrt\lambda\cosh(\kappa t/\sqrt\lambda)]$. This also verifies the integral equation, hence the estimator is the conditional mean by joint Gaussianity. At $s=t$ that equation gives the conditional error variance $\lambda k_t(t)/\kappa$. Accordingly the two eigenvalues of $V_t$ are
$$
v_\lambda(t)=\frac{\sqrt\lambda}{\kappa}\tanh\!\left(\frac{\kappa t}{\sqrt\lambda}\right), \qquad
\lambda\in\{\lambda_+,\lambda_-\}.
$$

Let $m_t(Y)=\mathbb E[U_t\mid Y]$. It is centered Gaussian with covariance $J_t$ under the reference. In a probe sector $x$ the likelihood of the full public report is
$$
\ell_x(Y)=\exp\!\left(gx^\top m_t(Y)-\frac{g^2}{2}x^\top J_t x\right).
$$
This follows by conditioning the original detector likelihood on the report and applying the conditional Gaussian moment formula. The likelihood ratios depend on the public path only through $m_t(Y)$, so for distinguishing any pair $x,x'$ there is no loss in keeping just this statistic. Its two laws have the same covariance $J_t$ and respective means $gJ_t x$ and $gJ_t x'$. The exact TV distance of the report laws is therefore
$$
2\Phi\!\left(\frac g2\sqrt{(x-x')^\top J_t(x-x')}\right)-1.
$$
In particular it is strictly below one at every finite time.

The two matrices $J_t$ and $V_t$ split the total detector effect. The affinity of the two public record laws is $\exp[-g^2(x-x')^\top J_t(x-x')/8]$. The additional coherence factor from the unreported detector variables is $\exp[-g^2(x-x')^\top V_t(x-x')/8]$. Their product gives the unconditional dephasing factor from Section 51. At small $t$, $t-v_\lambda(t)=\kappa^2t^3/(3\lambda)+O(t^5)$, so the first distinguishability in the public record is of order $t^{3/2}$ in TV, while unconditional dephasing starts at order $t$. At large $t$, $v_\lambda(t)$ tends to $\sqrt\lambda/\kappa$, leaving a bounded hidden exponent and a growing public information exponent. This gives an explicit calibration for the alternative boundary meter, without treating its public record as an exact sector label.

## 53. A finite statistic for the public online quantum filter

For the constant commuting probes of Sections 51–52, the joint public report can be filtered online using the two-dimensional statistic $m_t=\mathbb E[U_t\mid Y_{[0,t]}]$ under the centered reference. The kernel in Section 52 satisfies $\partial_t k_t(s)=-(\kappa^2v_\lambda(t)/\lambda)k_t(s)$, and $k_t(t)=\kappa v_\lambda(t)/\lambda$. Differentiating the deterministic-kernel stochastic integral gives, in matrix coordinates,
$$
dm_t=\kappa V_t C_*^{-1}(dY_t-\kappa m_t\,dt).
$$
The parenthesized process is a reference martingale with covariance rate $C_*$. Indeed, subtracting the conditional drift makes its increments have conditional mean zero, and the finite-variation subtraction leaves the quadratic variation unchanged. Thus $m_t$ is a reference Gaussian martingale with bracket $J_t=tI-V_t$, and
$$
J'_t=\kappa^2V_t C_*^{-1}V_t .
$$
The same identity follows by differentiating the eigenvalue formula in Section 52. The statistic uses the joint report for joint state inference. The physical coupling and local report generation in Section 51 remain spatially local.

For input $\eta$, let $\sigma_t(Y)$ be the unnormalized quantum state on the public reference space, so that $\operatorname{tr}\sigma_t$ is the physical path likelihood. For a block $P_x\eta P_{x'}$, Sections 51–52 give its scalar multiplier as
$$
\exp\!\left[
\frac g2(x+x')^\top m_t
-\frac{g^2}{4}(x^\top J_t x+x'^\top J_t x')
-\frac{g^2}{8}(x-x')^\top V_t(x-x')
\right].
$$
Apply Itô's rule to these block multipliers and use $J'_t+V'_t=I$. With $X_i$ denoting the two commuting probe operators on the joint system, the resulting linear filter is
$$
d\sigma_t
=\frac g2\sum_i(X_i\sigma_t+\sigma_t X_i)\,dm_{i,t}
-\frac{g^2}{8}\sum_i[X_i,[X_i,\sigma_t]]\,dt .
$$
The same block calculation holds with a retained reference. In particular the public-record state is $\sigma_t/\operatorname{tr}\sigma_t$ on branches of positive likelihood, and needs only current $m_t$ and the deterministic time to be computed.

The quadratic-variation matrix $J'_t$ distinguishes publicly accessible measurement from hidden dephasing. It starts at zero and tends to the identity, while the total dephasing generator is constant from the start. Equivalently the joint public filter is a Gaussian measurement with time-dependent information rates given by $J'_t$, together with unobserved dephasing of rate matrix $I-J'_t=V'_t$. These matrices are positive, since each eigenvalue of $V'_t$ is a squared hyperbolic secant. This is an equivalent description of the filter for the two fixed probes. It does not show that the same two-dimensional statistic suffices after probe rotations or a general quantum intervention, which can change the form of the hidden detector state conditioned on the report.

## 54. What the filter must retain after a probe intervention

The current statistic $m_t=\mathbb E[U_t\mid Y_{[0,t]}]$ in Section 53 is particular to uninterrupted monitoring of fixed probes. For a deterministic time $s<t$, denote the smoothed value of the earlier detector state by $m_{s|t}=\mathbb E[U_s\mid Y_{[0,t]}]$. It generally cannot be recovered from $m_t$. In a scalar coordinate of the whitened estimation problem of Section 52 with observation noise variance rate $\lambda$, the kernel of the projection of $U_s$ onto $Y_{[0,t]}$ obeys
$$
\lambda k_{s|t}(u)+\kappa^2\int_0^t\min(u,v)k_{s|t}(v)\,dv
=\kappa\min(s,u).
$$
The right side has a derivative jump at $s$. The integral term has a continuous derivative, so $k_{s|t}$ has a derivative jump of $-\kappa/\lambda$ there. By contrast the endpoint kernel $k_{t|t}$ is smooth on the interior. These kernels are not proportional in $L^2$, and the covariance of integration against $Y$ is positive definite on kernels because the observation has an independent Brownian term of variance rate $\lambda$. The corresponding centered Gaussian estimates are therefore not deterministically related. The two sites' covariance eigenchannels are independent under the reference, so retaining the two endpoint estimates still does not recover the earlier smoothed estimate on either original coordinate.

For an operational example, monitor a qubit in the $Z$ basis until $s$, starting from $I/2$, and let the other probe act trivially. At $s$ apply a local Hadamard and turn off its probe coupling, while leaving the detector's Brownian state and the public report equation running. The Hadamard does not commute with the earlier probe. The final quantum state is diagonal in the rotated basis, with two weights obtained by conditioning the earlier factors $\exp(\pm gU_i(s)-g^2s/2)$ on the report through $t$. Their likelihood ratio is $\exp(2g\,m_{s|t,i})$, since the conditional variance cancels between the signs. The final conditional state is thus a nonconstant function of the earlier smoothed estimate, and cannot be computed from the endpoint statistic of Section 53 alone. Later reports can refine what is known about the earlier quantum measurement even after the coupling is off.

For a fixed finite sequence of deterministic probe changes or finite-outcome quantum interventions, there is still an explicit finite sufficient collection for each reported branch. Expand the ordered product of constant-probe Gaussian Kraus operators and intervention maps along the sector labels on the left and right of the density matrix. Every scalar detector factor is an exponential of a linear functional of the detector increments between intervention times, multiplied by deterministic terms. Conditional expectation given the public report evaluates these factors by the Gaussian moment formula. Hence the smoothed means of the detector values at those endpoints, together with their deterministic conditional covariance matrix, suffice for the reduced output. Noncommuting sector projections stay in their original order; Gaussian integration acts only on scalar coefficients. This gives a growing collection of statistics as the intervention schedule grows, and the single-cut example shows why collapsing it to just the original current detector estimate can fail. It does not establish a minimal state representation for general continuous feedback.

## 55. An online filter retaining the hidden detector state

For the architecture of Section 51, allow bounded local probes $X_i(t,Y_i)$ predictable from their own public histories, with no commutation required between probes at different times. Retain the unreported detector variable $u\in\mathbb R^2$ by using a positive operator-valued measure $\pi_t(du)$ as the unnormalized public conditional state. This state can carry correlations between the unreported detector and the quantum memory. Its integral is the unnormalized quantum state seen by the public observer.

One reference construction takes independent standard detector Brownian motion $U$ and public Brownian motion $Y$ of covariance rate $C_*$, then uses the scalar density
$$
L_t=\exp\!\left(\int_0^t\kappa U_s^\top C_*^{-1}dY_s
-\frac12\int_0^t\kappa^2U_s^\top C_*^{-1}U_s\,ds\right).
$$
Conditional on $U$, this translates the public Brownian path by the prescribed detector integral. Use the local Kraus equation of Section 46 driven by $U$ with unit covariance and probe operators $gX_i$, chosen from the public prefix $Y_i$. Write $S_t=K_t\eta K_t^*$ for its quantum output. Weighting the independent reference by $L_t$ restores exactly the public reporting rule of Section 51. Under that reweighted classical law, $U$ and $Y-\kappa\int U\,ds$ are independent Brownian motions; the bounded adapted Kraus equation then preserves expected trace. Thus the operator-valued conditional expectation
$$
\pi_t(f)=\mathbb E_{\rm ref}[f(U_t)L_t S_t\mid Y_{[0,t]}]
$$
defines the reduced instrument for bounded tests $f$ of detector position. Its positivity, complete positivity in the input, and normalization after integration over the public report follow from this representation.

For smooth compactly supported scalar tests, apply Itô's rule before conditioning. The local detector generator is $\mathcal L_t(S)=-g^2\sum_i[X_i,[X_i,S]]/8$. The $U$ noise drives both the detector position and the quantum measurement, producing a mixed derivative term. Projection onto the public filtration gives the weak equation
$$
\begin{aligned}
d\pi_t(f)={}&\left[\tfrac12\pi_t(\Delta f)+\mathcal L_t(\pi_t(f))
+\tfrac g2\sum_i\{X_i,\pi_t(\partial_i f)\}\right]dt\\
&+\kappa\sum_{i,j}(C_*^{-1})_{ij}\,\pi_t(u_i f)\,dY_{j,t}.
\end{aligned}
$$
Here $\{A,B\}=AB+BA$. The detector martingale terms have zero public projection under the independent reference; the public stochastic integral projects to its conditional integrand. These projections can be obtained first for simple predictable integrands and then by localization. In particular, the density $L_t$ has a moment of order $1+\epsilon$ on every fixed bounded horizon for sufficiently small $\epsilon>0$: conditioning on $U$ reduces this to a sufficiently small exponential moment of $\int |U_s|^2ds$. The latter is bounded using a Gaussian maximal tail. The bounded Kraus coefficients have all finite moments on the independent reference. These bounds support the conditional integrals for the compactly supported tests above.

At a prescribed public intervention, apply its CP map to $\pi_t(du)$ at each detector value, retaining the selected instrument branch if there is one. The later evolution still has access to the same detector variable. Simply applying the CP map to $\pi_t(1)$ and discarding the detector correlations can give the wrong continuation, as the smoother in Section 54 demonstrates. For fixed commuting probes, integrating the Gaussian model recovers the closed expressions of Sections 52–53. This construction provides a continuum continuation state for general predictable local probes in this meter, while leaving open when the operator-valued measure admits a finite-dimensional exact parametrization.

## 56. The hidden detector state is distinguishable by future tests

The continuation state $\pi_s(du)$ in Section 55 is operationally identifiable from future experiments in the model. Fix a record prefix and normalize its conditional operator measure to trace one. Turn off both probes at time $s$, keep the public detector dynamics running, and do no intervening quantum operation until a final measurement. With $U_s=u$, a future report increment over length $\ell>0$ then has the form
$$
Y_{s+\ell}-Y_s=\kappa\ell u+N_\ell,\qquad
\operatorname{Cov}(N_\ell)=\Sigma_\ell=\ell C_*+\frac{\kappa^2\ell^3}{3}I.
$$
The noise is independent of the cut state: it consists of the new Brownian report noise and the integral of the new detector Brownian motion. The quantum state does not change while the probes are off. If $E$ is a final quantum effect, the characteristic function weighted by its success outcome is therefore
$$
\mathbb E\left[e^{ik^\top(Y_{s+\ell}-Y_s)}\mathbf1_E\right]
=e^{-k^\top\Sigma_\ell k/2}
\operatorname{tr}\!\left[E\int e^{i\kappa\ell k^\top u}\,\pi_s(du)\right].
$$
The Gaussian prefactor is nowhere zero. A tomographically complete family of final effects, which can be obtained by combinations of products of local effects on the two finite-dimensional probes, thus determines the operator Fourier transform of the conditional detector measure at every frequency. Fourier uniqueness for its finite scalar entries determines the entire $\pi_s$. Two distinct such measures with the same integral quantum state still have different continuations under this probe-off test. This is an identifiability statement from repeated trials at the level of conditional laws; dividing by the Gaussian factor amplifies errors, so it does not give stable pointwise reconstruction from a single record.

The same detector prevents a fixed finite-dimensional replacement even when no probe is ever switched on. For one reported coordinate, take the adjacent cut tests $X=Y_s$ and $Z=Y_{s+\ell}-Y_s$, with zero initial detector value. These are jointly Gaussian and have covariance $\kappa^2\ell s^2/2>0$ for $s,\ell>0$. This follows by integrating $\mathbb E[U_uU_v]=\min(u,v)$ across $u\in[0,s]$ and $v\in[s,s+\ell]$; the separate report Brownian increments contribute no cross term. After normalizing to unit variance their correlation is nonzero. The bounded Fourier Vandermonde test of Section 24 now applies across the temporal cut rather than across sites. The target has matrices of every finite rank, while any model with a $D$-dimensional total persistent memory and no external prefix feedback has cut rank at most $D^2$ by Section 1. Thus no such finite memory can reproduce the exact public law.

This distinguishes three statements about the detector: its position has only two real coordinates, its posterior operator measure matters to continuation, and its exact waveform can require unbounded Hilbert-space dimension for any memory simulation. The cut argument does not rule out finite lists of real statistical parameters for restricted Gaussian filters, and the identifiability argument does not by itself prove that the full family of reachable posterior measures needs infinitely many such parameters.

## 57. Reachable detector posteriors have unbounded continuous parameter dimension

The finite lists of real parameters that suffice for uninterrupted Gaussian monitoring do not give one fixed-size continuous statistic for all intervention schedules. The following family uses just one active qubit and a deterministic sequence of local reset times. On each of $n$ intervals, replace the qubit by the maximally mixed state in the probe eigenbasis, monitor $Z$ with the fixed local meter, and discard the qubit at the end of the interval. Leave the detector variable $U$ running through every reset. A final reset gives the same quantum marginal on all branches. The reset preparation can be represented by independent hidden signs $\epsilon_j\in\{\pm1\}$, each selecting a fixed probe eigenvalue on interval $j$; none of the signs is added to the public report.

Fix the final time $t$ and let $\Delta U_j$ denote the increments of the active detector coordinate. Under the centered joint reference for the detector and public path, conditioning on the public report makes $(U_t,\Delta U_1,\ldots,\Delta U_n)$ jointly Gaussian with a deterministic conditional covariance. A hidden sign word weights this law by
$$
\exp\!\left(g\sum_j\epsilon_j\Delta U_j-\frac{g^2t}{2}\right).
$$
Write $m(Y)=\mathbb E[U_t\mid Y]$, $\mu_j(Y)=\mathbb E[\Delta U_j\mid Y]$, and $v_j=\operatorname{Cov}(U_t,\Delta U_j\mid Y)$ for the active coordinate. The scalar posterior of $U_t$ is a mixture of Gaussians of the same variance, with component centers $m(Y)+g\sum_j\epsilon_j v_j$. Its normalized weights satisfy
$$
w_\epsilon(Y)\ \propto\
\exp\!\left(g\epsilon^\top\mu(Y)+\tfrac12g^2\epsilon^\top V_\Delta\epsilon\right),
$$
where $V_\Delta$ is the deterministic conditional covariance of the increment vector.

The cut times can be chosen so that all sign sums in the centers are distinct. In one covariance eigenchannel of Section 52 the residual covariance function is
$$
\operatorname{Cov}(U_t,U_s\mid Y_{[0,t]})
=\lambda k_t(s)/\kappa
=\frac{\sqrt\lambda}{\kappa}\,
\frac{\sinh(\kappa s/\sqrt\lambda)}{\cosh(\kappa t/\sqrt\lambda)}.
$$
The first equality follows from the linear projection equation for $U_t$. For the active physical coordinate, the covariance is a positive weighted sum of these increasing functions over the eigenchannels of $C_*$. It is therefore strictly increasing in $s$. Choose the partition so its covariance increments $v_j$ are proportional to $2^{j-1}$. This gives distinct sign sums by uniqueness of binary expansion of a fixed finite string.

The reference vector $\mu(Y)$ is nondegenerate Gaussian. Indeed it is obtained by taking successive differences of the smoothed endpoint estimates. A linear relation among the kernels of the latter would have zero derivative jumps at every internal cut. By Section 54 each internal cut has a nonzero jump only in its own kernel, so all internal coefficients must vanish, after which the smooth terminal kernel also has zero coefficient. The same argument in any noise eigenchannel having nonzero projection onto the active coordinate suffices. Thus $\mu$ has full support in $\mathbb R^n$.

The scalar posterior determines $\mu$. To see this, its Fourier transform, divided by the common Gaussian factor, determines the finite atomic measure of the component centers and their weights. The distinct deterministic offsets fix the assignment of centers to sign words by their order, since every center has the same additive shift $m(Y)$. Then ratios of weights between sign words differing only at coordinate $j$ recover $\mu_j$, after subtracting the known quadratic covariance term. By Section 56, this scalar posterior can itself be distinguished using future probe-off records. Thus even with the same final quantum marginal, the public histories have an $n$-parameter family of operatively distinct continuations.

This rules out a uniform bound on the number of coordinates of a **continuous exact statistic of the public history** for this class of policies. The estimates above are continuous linear functionals of the continuous path via integration by parts on their piecewise smooth kernels. Their linear map onto $\mathbb R^n$ has a continuous linear right inverse, by choosing finitely many paths whose images form a basis. Restrict a proposed continuous statistic to this family of paths, on which different estimate vectors give distinct posteriors by the explicit likelihood formula. An exact statistic must then be a continuous injection from $\mathbb R^n$ into its coordinate space, which is impossible below dimension $n$ by invariance of domain. This statement uses the continuous versions of the likelihood and statistic, required to represent their continuation laws throughout the path support. It does not rule out discontinuous encodings, approximate filters, or lower-dimensional filters for restricted control classes.

## 58. A finite approximation to the detector state at a cut

Fix a public prefix and a remaining horizon $\tau$. For the meter of Section 55, compare two continuations initialized at hidden positions $u$ and $v$, with the same quantum input, retained reference if any, and the same rule choosing future probes from the reported history. On a common independent reference use the same detector **increments** $W$ and public path $Y$. Starting at $u$ gives the classical likelihood $L_u$ of the public drift $\kappa(u+W_t)$; starting at $v$ gives $L_v$. For each common pair $(W,Y)$ the Kraus evolution is identical, because it uses the detector increments and the same public feedback functional. The Kraus output may therefore be factored out when comparing the two augmented laws retaining both paths.

More explicitly, the augmented scalar densities have the form $p_u=L_u q$ and $p_v=L_v q$, where $q$ is the trace of the common Kraus output, and the normalized quantum output given the two paths is the same in both models. Gaussian likelihood algebra gives
$$
\sqrt{L_uL_v}
=L_{(u+v)/2}
\exp\!\left[-\frac{\kappa^2\tau}{8}(u-v)^\top C_*^{-1}(u-v)\right].
$$
Integrating against $q$ leaves just the displayed exponential, since the midpoint model is normalized. This is the affinity of the augmented scalar laws. Their TV bounds half the record-and-memory trace-norm distance after forgetting the unreported detector path, with the same bound for reference extensions. In particular, using the affinity inequality gives
$$
\sqrt{1-\exp[-\kappa^2\tau (u-v)^\top C_*^{-1}(u-v)/4]}
\ \le\ \frac{\kappa\sqrt{\tau}}2\,\|C_*^{-1/2}(u-v)\|
$$
as a uniform upper bound, capped by one. This comparison uses the same continuation policy on a common report. It does not require Lipschitz dependence of the policy on that report.

Now replace the full detector operator measure $\pi(du)$ at the cut by a quantized measure: for each bin, add its positive operators and assign that sum to a single representative detector value. The triangle inequality for mixtures and the position comparison show that the continuation error is bounded by the trace-distribution average of the capped position error. This preserves all quantum correlations with the detector bins, including across an untouched reference.

For a moment bound $\int |u|^2\operatorname{tr}\pi(du)\le E$ and fixed remaining horizon, one can achieve error $O_E(\delta)$ with $O(\delta^{-2})$ classical bins in two dimensions. Use mesh proportional to $\delta$ inside the unit disk, and mesh proportional to $\delta\,2^{3j/2}$ on the annuli $2^j\le |u|<2^{j+1}$ through $j=\lceil\log_2(1/\delta)\rceil$. The number needed on such an annulus is $O(1+\delta^{-2}2^{-j})$. The trace mass there is at most $E2^{-2j}$, so its mesh contribution to expected error is bounded by a constant times $E\delta\,2^{-j/2}$. The detector mass beyond the last annulus is $O(E\delta^2)$ and can be assigned to an overflow bin because the error per branch is at most one. Summing gives the stated bound uniformly on the moment-bounded family. This is an approximation of the continuation **at one cut** followed by exact detector evolution. It does not give a continuously quantized simulator or a bound uniform over arbitrarily many repeated compressions.

## 59. Repeated randomized compression at reporting cuts

For the detector model of Section 55, start at zero and fix $n$ reporting cells on $[0,T]$. Under a common reference keep the detector driving increments $W$ and use independent fresh coins at cell boundaries. Construct a simulated detector $V$ by running the same increments within each cell and rounding each detector coordinate at its end to one of the two neighboring lattice points of spacing $d$. Choose the probabilities so that the conditional mean of the rounded value equals the value just before rounding. Report the drift $\kappa V_t$ instead of $\kappa W_t$. The same local probe policy is evaluated on the report, and its quantum dynamics depend on the detector increments $dW$, not on the artificial jumps of $V$.

The true and simulated instruments share the same raw reference $(W,Y,\text{coins})$ and identical pathwise quantum Kraus output for fixed raw arguments. Their scalar densities differ only in the Gaussian public-drift likelihood. Under the true joint law, $Y-\kappa\int W\,dt$ remains a Brownian motion of covariance $C_*$ even after the quantum likelihood is applied: the trace likelihood is a stochastic exponential driven by the detector Brownian increments and has zero cross variation with the independent report noise. Bounded probes give a bounded detector drift under the trace change of measure. These facts also hold with $V$ in place of $W$ for the simulator's law. The rounding coins are fresh under both tilted laws, since future conditional expected trace after a coin is the current trace and the coin does not itself change the quantum state.

Consequently the KL divergence of the augmented true scalar law from the unbounded-lattice simulator's law is
$$
\frac{\kappa^2}{2}\,\mathbb E_{\rm true}\int_0^T
   (W_t-V_t)^\top C_*^{-1}(W_t-V_t)\,dt .
$$
This follows by subtracting the two Gaussian log likelihoods and taking the expectation under the true law, where the public noise term is a mean-zero stochastic integral. Under the true law, each rounding increment is a martingale difference of magnitude at most $d$ in each coordinate. The detector error is constant inside a cell and is the sum of the preceding rounding increments. Thus $\mathbb E_{\rm true}|W_t-V_t|^2\le 2nd^2$. Pinsker's inequality bounds half the record-and-memory trace-norm error by $O(\kappa\sqrt{Tn}\,d)$, with a constant depending on $C_*$. To pass from the augmented scalar law to this error, attach the common normalized quantum output for each raw path and forget the unreported paths and coins. The same argument holds for reference-extended inputs.

For a finite lattice memory at cuts, stop storing $V$ after its rounded value first leaves a box of radius $R$, using an overflow state and any fixed local continuation thereafter. The finite and unbounded-lattice constructions agree until overflow. Under the unbounded-lattice instrument, $W$ is a Brownian motion with an added bounded drift under the trace-weighted law, and the cumulative rounding error is a martingale with increments bounded by $d$. The maximal second-moment inequalities and a union bound thus give overflow probability at most a constant times $(T+T^2+nd^2)/R^2$, with the constant depending on the probe bound. The two instruments agree on the no-overflow branches and lose at most that overflow probability in half trace-norm distance. For fixed $T$ and model parameters, taking $d$ proportional to $\varepsilon/\sqrt n$ and $R$ proportional to $\varepsilon^{-1/2}$ gives error $O(\varepsilon)$ with $O(n\varepsilon^{-3})$ possible two-coordinate lattice values at each reporting cut, plus overflow flags. This is a sufficient bound, not an optimal memory rate.

The classical approximation is finite at the indicated reporting cuts. Within each cell it still uses fresh continuous detector increments for the quantum instrument and public drift. It does not claim finite-dimensional persistent memory at every intermediate time, and it does not change the covariance of the public Brownian noise. The same fixed-covariance comparison is what allows control of the full report and not just endpoints.

## 60. A finite detector register between reporting cuts

For policies that choose bounded probes at cell starts and hold them fixed until the next cut, modify Section 59 by keeping the simulated drift constant within each cell. On $[t_j,t_{j+1})$ report
$$
dY_t=\kappa V_j\,dt+dB_t ,
$$
where $V_j$ is the finite stored lattice value. Leave the quantum state unchanged inside the cell. At $t_{j+1}$ apply the exact local Gaussian instrument for the constant probes over that cell, using a freshly prepared detector. Read its single Gaussian outcome increment $\Delta W_j$, update the quantum state and round $V_j+\Delta W_j$ to the lattice, then discard the fresh detector and the increment. The local Gaussian instrument is calibrated so its centered reference increment has variance equal to the cell duration. A classical overflow flag is handled as in Section 59. External feedback may use the reported history to choose the next probe; this model does not count that externally retained history as part of the detector register. The shared Brownian noise resource is still supplied independently.

This delayed quantum update gives the same pathwise quantum Kraus product at the cuts as applying the exact continuous detector on the same increments. This uses constant probes within a cell and the endpoint formula of Section 44 with independent local detectors. It permits a common-reference comparison of the full public waveform and the quantum output at the horizon, even though the two protocols' intermediate quantum states within a cell differ. For the exact detector the public drift is $\kappa W_t$; for the unbounded held-value lattice it is $\kappa V_j$ on that cell. Given the same raw Wiener increments, report and rounding coins, the final pathwise Kraus products of the two models are identical. Boundary choices of probes are evaluated on that common report.

The KL argument of Section 59 now bounds the full report error using the integral of $|W_t-V_j|^2$. Write $W_t-V_j=(W_{t_j}-V_j)+(W_t-W_{t_j})$. The first part is the cumulative centered rounding error, of mean square at most $2nd^2$ under the true instrument. The second part has mean square bounded by a constant times $h+h^2$, with $h$ the maximum cell duration, since the true detector is Brownian with a uniformly bounded drift under the trace-weighted law. Thus, for fixed horizon and probe bound, the half trace-norm error of report and final quantum state is
$$
O\!\left(\sqrt{h+nd^2}\right)
$$
before overflow. The overflow estimate of Section 59 remains valid because the same end-of-cell rounding recursion is used and the trace-weighted detector drift remains bounded in the simulator. With $n$ equal cells, $n$ of order $\varepsilon^{-2}$, $d$ proportional to $\varepsilon/\sqrt n$, and $R$ proportional to $\varepsilon^{-1/2}$, the full-report and final-output error is $O(\varepsilon)$ using $O(\varepsilon^{-5})$ possible detector lattice values. The comparison is uniform on reference-extended inputs and over policies respecting the uniform probe bound and the cell-start control rule.

Unlike Section 59, the stored detector value is finite throughout each cell and changes only at the cuts. The fresh Gaussian readout is used at the cut and need not persist afterward. The result remains a controlled approximation, and the exact finite-memory obstruction in Section 56 is unaffected. It does not approximate arbitrary interventions inserted inside an unsplit cell; their effect on the quantum instrument would require either splitting the cell or a separate timing estimate.

## 61. A timing bound for a quantum intervention delayed to a cut

Use the time-regular detector from Section 51 with fixed public noise covariance, bounded local probe couplings, and a finite-outcome quantum intervention. Let its intended time be a bounded public stopping time $s$, and let $s'$ be the next reporting cut, so $0\le s'-s\le h$. Suppose the delayed protocol applies the same intervention chosen from the public prefix through $s$. After $s'$ the two protocols use the same decision rule on the public report and intervention labels. Do not include the exact execution timestamp as an additional reported coordinate. Probes on the short interval may be chosen differently in the two protocols, provided both are uniformly bounded and predictable.

Work on the joint classical source space of the independent detector and report noises, before multiplication by the quantum Kraus likelihood. The public path is a fixed causal function of those noises and is independent of which protocol is used on this source space. Conditional on the raw prefix through $s$, let $M_{s,u}$ be the short-interval Kraus propagator from the identity for either protocol, allowing adapted probes. The bounded coefficients give uniform conditional estimates
$$
\mathbb E[\sup_{s\le u\le s'}\|M_{s,u}-I\|_{\mathrm{HS}}^2\mid\mathcal F_s]
=O(h),\qquad
\mathbb E[\sup_{s\le u\le s'}\|M_{s,u}\|_{\mathrm{HS}}^2\mid\mathcal F_s]=O(1).
$$
These follow by the stochastic maximal inequality and Gronwall on the interval, or by stopping the evolution at $s'$ and estimating it through $s+h$. Consequently substituting identity propagation for the monitored evolution on this window changes the joint raw-record and memory output by $O(\sqrt h)$ in integrated trace norm for any normalized input, including a reference. The bound uses the same Kraus-output inequality as Section 45. It also holds after summing over a finite-outcome intervention made at the start of the window, because each unnormalized branch contributes in proportion to its trace.

Compare each protocol with a common hybrid that keeps the same classical source record inside the window and leaves the quantum memory idle there except for the prescribed intervention. In this hybrid applying the intervention at $s$ or $s'$ gives the same joint record, outcome label and memory at $s'$. There is no intervening quantum propagation, and the classical source record is still retained in both hybrids. The triangle inequality therefore bounds the instrument discrepancy at $s'$ by $O(\sqrt h)$. Composing with the common subsequent causal rule, including its access to the same retained detector coordinate and record prefix, cannot increase the bound. This gives a full public waveform and final-state estimate for delaying one intervention within a reporting cell. Finite separated interventions can be compared one at a time, giving the sum of their delay bounds when the later decisions are compared using the same history rules.

This estimate concerns delay of a known intervention, not the separate problem of recognizing its trigger from sparse samples. It also does not apply to a delay that changes the reported diffusion covariance or to a report that exposes the exact execution timestamp. Either change can give singular classical record laws even with vanishing time displacement.

## 62. Finite-outcome updates and a sharper register bound

The simulator of Section 60 need not expose any continuous detector outcome, even temporarily at a cut. Given the stored lattice value $v$ at the start of a cell, let $p(v'\mid v+w)$ be the randomized rounding probability into a new value $v'$ given the underlying Gaussian increment $w$. Include one overflow outcome for all other values. If $M_h(w)$ is the local Gaussian Kraus density over that cell and $\nu_h$ its centered reference increment law, implement the finite instrument
$$
\mathcal J_{v\to v'}(\eta)
=\int p(v'\mid v+w)\,M_h(w)\eta M_h(w)^*\,\nu_h(dw).
$$
The maps are completely positive and sum to the original unconditional cell channel, since the rounding probabilities including overflow sum to one. The stored flag, cellwise constant report drift, and outgoing quantum state then have exactly the joint law of the simulator already analyzed. The two local updates can be implemented separately, since the probe meters and rounding coins are independent across sites conditional on the shared public history. The shared classical noise still supplies the correlation of the public report.

For each fixed cell policy input the system is finite dimensional and the instrument has finitely many outputs. A CP map on a $D$-dimensional system has a Kraus representation with at most $D^2$ operators. Taking the union of these Kraus lists, using one orthogonal ancilla flag per Kraus operator, gives a finite-dimensional dilation of the cell update; measuring which outcome subspace contains the flag gives $v'$. This assertion does not bound the hardware needed to select among a continuum of possible probe settings. It shows that for each specified local setting and stored flag, the detector update itself is a finite instrument.

The overflow estimate can also use exponential tails. Under the unbounded-lattice simulator's trace-weighted law decompose the raw detector as a Brownian motion and a drift bounded on $[0,T]$, as in Section 59. The two coordinate running maxima have Gaussian tail bounds after subtracting the deterministic drift bound. The cumulative rounding error in each coordinate is a martingale, with increments bounded by $d$ and at most $n$ increments. The exponential supermartingale for bounded mean-zero increments and the maximal inequality give a tail of the form $2\exp[-a^2/(2nd^2)]$ for its absolute maximum above $a$. A union bound therefore allows a box radius of order
$$
T+\sqrt{T\log(1/\varepsilon)}+d\sqrt{n\log(1/\varepsilon)}
$$
with overflow probability $O(\varepsilon)$, at fixed probe bound and parameters. Use $h$ of order $\varepsilon^2$, $n$ of order $\varepsilon^{-2}$ and $d$ of order $\varepsilon/\sqrt n$ as in Section 60. The number of two-coordinate values is then $O(\varepsilon^{-4}\log(1/\varepsilon))$, improving the moment-only estimate there. The error still controls the full public report and final quantum output, including references, for cell-start feedback. This is a memory upper bound for the approximate detector register, apart from the externally prescribed policy history and the shared noise stream.

## 63. A drift-only diffusion cannot be an exact finite-time label reader

The R1 clause in the [selector statement](../../selector-problem/selector-statement-v3.md) calls for a reader whose outcome identifies the selection at its stipulated granularity. Suppose two distinct selection labels produce reports with the same nonsingular fixed diffusion covariance $C$ and predictable drifts $b_0(t,Y)$ and $b_1(t,Y)$. The drifts may depend on the earlier report and the same predetermined feedback policy. Assume they are uniformly bounded after multiplication by $C^{-1/2}$. This is a conditional comparison for a specified detector model, not an assumption that every possible selector record has this form.

On centered $C$-Brownian reference, put $Z_j$ equal to the exponential likelihood for drift $b_j$ and $Z_{\rm mid}$ equal to that for $(b_0+b_1)/2$. Boundedness gives normalized positive likelihoods. Directly subtracting their stochastic-exponential exponents gives
$$
\sqrt{Z_0Z_1}
=Z_{\rm mid}
 \exp\!\left[-\frac18\int_0^T
 \|C^{-1/2}(b_0-b_1)(t,Y)\|^2\,dt\right].
$$
Thus if the squared drift separation above is bounded by $K^2$ pointwise, the affinity of the two entire report laws is at least $\exp[-K^2T/8]$. In particular,
$$
\operatorname{TV}(P_0,P_1)\le\sqrt{1-e^{-K^2T/4}}<1 .
$$
For equal label priors, every decision procedure using only the report has error at least $(1-\sqrt{1-e^{-K^2T/4}})/2$. The bound includes arbitrary passive copies of the report and use of prior samples in the decision, since those are postprocessings of the same path.

Mutual absolute continuity also excludes an almost surely finite exact stopping reader even when there is no deterministic cap on its running time. If a decision at a stopping time $\tau$ were error-free, the event that it declares label zero by any integer time $n$ would have probability zero under label one. This event is measurable through $n$, so by finite-time equivalence it would also have probability zero under label zero. Taking the union over $n$ contradicts finite stopping and exact recovery under label zero. A longer but almost surely finite adaptive readout cannot remove the need for an independent exact mark in this detector class.

The premise is about the label entering only through bounded drift in a report with shared nonsingular covariance. If the theory counts the emitted path itself as the selection record, copying that path addresses a different R1 granularity. A separately accessible projective mark can also satisfy exact label readability. Finally, PR #11 shows what changes when the covariance differs: joint paths can distinguish exact cross covariation, even while each local marginal is unchanged. That does not give either site a local reader of the joint label. Thus passive readability of the emitted current and exact readability of a hidden selection need separate premises in a continuum selector.

## 64. When an extra exact mark can preserve a diffusive instrument

A separate classical mark can change more than the marginal record law. Consider a finite-dimensional path instrument whose density has one Kraus operator $M(w)$ for almost every waveform $w$, as in Sections 44–46. Suppose a proposed finite-valued mark refines it by completely positive maps $\mathcal J_\ell(dw)$ and that discarding the mark recovers the original path-and-memory instrument, on all inputs including references. Work with normalized Choi measures. The original density is a nonnegative weight times a rank-one projector for almost every $w$. Positivity and the sum condition force each mark density to be proportional to that same projector. Thus some probabilities $p_\ell(w)$ satisfy
$$
\mathcal J_\ell(dw)=p_\ell(w)\,\mathcal I(dw),\qquad
\sum_\ell p_\ell(w)=1.
$$
The added mark can be generated by a classical rule from the waveform with independent extra randomness. Conditional on the waveform it conveys no additional information about the input or the outgoing quantum state. This conclusion depends on preservation of the complete instrument. Preservation of only the waveform law, or only the averaged channel, does not give the rank-one sum condition.

There is a stability estimate when recording the mark and then discarding it approximately preserves the original instrument. Dominate the finitely many positive Choi measures and the target by one scalar measure. Write $wP$ for the target density, with $P$ rank one on its support, choosing a measurable rank-one projector arbitrarily where $w=0$. Write $B_\ell$ for each mark density and $B=\sum_\ell B_\ell$. Assume $\int\|B-wP\|_1\le\delta$. With $b_\ell=\operatorname{tr}(PB_\ell)$ and $c_\ell=\operatorname{tr}((I-P)B_\ell)$, one has $\int\sum_\ell c_\ell\le\delta$ and $\int\sum_\ell b_\ell\le1$. Positivity bounds the trace norm of the cross block between $P$ and its complement by $\sqrt{b_\ell c_\ell}$, by factoring $B_\ell$ through its positive square root. It follows that
$$
\int\sum_\ell\|B_\ell-b_\ell P\|_1
\le 2\sqrt{\delta}+\delta .
$$
Take $p_\ell=b_\ell/\sum_k b_k$ where the denominator is positive, and any probabilities elsewhere. Because $\int|\sum_\ell b_\ell-w|\le\delta$, the marked Choi densities are within $2\sqrt{\delta}+2\delta$ in total trace-norm variation of the stochastic refinement $p_\ell wP$. Thus a Markov rule from the waveform approximates the proposed marking whenever the underlying rank-one instrument is nearly preserved. For finite input dimension $D$, the comparison extends to all inputs with references with an additional factor of at most $D$, by the normalized Choi compression estimate in Section 22.

For the noisier instruments of Sections 47 and 51, the reported path density need not have rank one, and the unreported meter can carry genuine additional conditional information. The rank-one result explains why the proposed extra R1 mark in Section 63 cannot be assumed compatible with an already specified pure path instrument. It must either be part of the original selection record, or belong to a different, genuinely refined instrument with a separately verified disturbance condition.

## 65. Best sector discrimination by a compatible terminal mark

For the mixed Gaussian instrument of Section 47, fix two distinct probe sectors and a terminal duration $t$. Write $\ell_0(w),\ell_1(w)$ for their waveform densities relative to the common centered reference, and $z(w)$ for the scalar multiplier of the off-diagonal block. In this model
$$
|z(w)|=\sqrt{\ell_0(w)\ell_1(w)}\,
\exp[-t(x_0-x_1)^\top(R\Gamma^{-1}R^\top-C^{-1})(x_0-x_1)/8].
$$
A terminal mark that preserves the complete public instrument is a CP refinement, as in Section 64. Restricted to two chosen input eigenvectors, every refinement splits the positive matrix
$$
G(w)=
\begin{pmatrix}\ell_0(w)&z(w)\\ \overline{z(w)}&\ell_1(w)\end{pmatrix}
$$
into positive matrices that sum to $G(w)$. This representation follows from the Choi densities: the input–output supports lie in the span of the two sector-preserving matrix elements, and positivity forces the refined maps into the same support.

Equivalently let $e_0(w),e_1(w)$ be two vectors of squared norms $\ell_0,\ell_1$ with Gram matrix $G$. The positive splittings are precisely the Gram matrices after inserting POVM effects between the vectors. For one direction this follows by taking the positive effects' square roots. For the converse, conjugate each split matrix by $G^{-1/2}$ on its support to obtain positive effects summing to the identity there. In the full Gaussian model the vectors may be taken to be the unreported conditional meter amplitudes, and an effect optimized for these two vectors extends to the entire meter by defining it arbitrarily on their orthogonal complement. A terminal measurement may depend measurably on the waveform already obtained.

For equal sector priors, the optimum discrimination at each $w$ is the binary positive-part test between the two unnormalized pure states $|e_i(w)\rangle\langle e_i(w)|$. Their difference has trace norm $\sqrt{(\ell_0+\ell_1)^2-4|z|^2}$, as is seen by diagonalizing on their span. Thus the smallest possible misclassification probability among compatible terminal marks is
$$
P_{\rm err}^{\rm opt}
=\frac12-\frac14\int
\sqrt{(\ell_0(w)+\ell_1(w))^2-4|z(w)|^2}\,\nu(dw).
$$
For a rank-one instrument, $|z|^2=\ell_0\ell_1$, so the improvement over the waveform alone is zero. Exact zero error would instead require $z(w)=0$ wherever both sectors have positive likelihood. In the finite-time mixed Gaussian instrument the two likelihoods are positive and its extra dephasing factor is nonzero, so even the optimized compatible mark cannot read the sector perfectly. One also obtains the simple bound $P_{\rm err}^{\rm opt}\ge \tfrac14(\int |z|\,d\nu)^2$ by using $\sqrt{a^2-b}\le a-b/(2a)$ and then Cauchy–Schwarz with $a=\ell_0+\ell_1$.

This is an optimization over terminal refinements of a fixed public instrument. The optimum may require a joint measurement of unreported channels and access to the full terminal waveform. It is therefore also a bound on any more constrained local, adapted reader, without a claim that the optimum can be attained by such a reader. The positive error isolates the role of residual coherence in the R1 question.

## 66. Two causal hidden records for the same public quantum instrument

The mixed instrument of Section 47 has distinct refinements that are compatible with all reporting subdivisions. Fix a setting pair and probe sectors on one interval, and put $D_{\rm hid}=R\Gamma^{-1}R^\top-C^{-1}\ge0$. Keep the public Gaussian Kraus likelihood factors $\sqrt{\ell_x(y)}$. The missing factor on the block $x,x'$ is $\exp[-t(x-x')^\top D_{\rm hid}(x-x')/8]$. It can be obtained in either of two ways.

In an **informative refinement**, retain an extra standard Brownian path whose drift in sector $x$ is $D_{\rm hid}^{1/2}x$. Use the square root of its Gaussian likelihood as an extra real Kraus amplitude. Integrating the hidden path gives the Gaussian affinity above. This is also the form of the unreported detector channels of Section 47 after subtracting their Gaussian regression on the visible record and choosing whitened coordinates for the remaining channels. If $D_{\rm hid}^{1/2}(x-x')\ne0$, observing the extra path improves sector discrimination. The waveform drifts are still equivalent at finite time, so this is not a perfect sector mark.

In a **phase refinement**, draw an independent Brownian path $H$ of covariance rate $D_{\rm hid}$ and multiply the sector amplitude by $\exp(ix^\top H_t/2)$. This is a unitary phase conditioned on a classical record. The expectation of its relative phase on a block is the same missing factor. The phase record on a fixed interval carries no sector information, since the diagonal probabilities do not depend on it. It instead identifies the coherent phase correction that has been applied. Each site can apply its own phase using its component of the shared classical noise because the generator is a sum of commuting local terms.

Both refinements factor under subdivision: for the first, additive increments multiply the Gaussian likelihoods, and for the second they add the phase. Each extra record may be frozen and copied in its own realization. When the extra record is discarded, the public instruments agree as completely positive maps, not just as laws on each prepared sector. Consequently they also give the same public predictions for finite sequences of quantum interventions or probe choices controlled only by the public history, by composing the common interval instruments. If the additional record is exposed or used in the control policy, the two refined instruments can be distinguished, already by testing its correlation with the input sector on one interval.

This gives a concrete reason why reconstructing one public continuum instrument does not reconstruct the selection record at a finer hidden granularity. Admissible hidden readouts and which hidden variables are counted as selections must be specified separately. In particular a passive copy of a mark is a claim within a specified refinement, rather than an operational identification of that refinement from public records alone.

## 67. Continuous tradeoff between hidden information and correctable phase

The two refinements of Section 66 belong to a continuous family. Fix a constant-probe interval and define $F_x=D_{\rm hid}^{1/2}x$. Use an independent standard Brownian path $Z$ as the hidden reference. For angle $\theta\in[0,\pi/2]$ multiply the public sector amplitude by the solution of
$$
dK_{\theta,x}=\tfrac12 e^{i\theta}K_{\theta,x} F_x^\top dZ
-\tfrac18|F_x|^2 K_{\theta,x}\,dt,\qquad K_{\theta,x}(0)=1.
$$
The explicit solution is
$$
K_{\theta,x}(t)=\exp\!\left[
\tfrac12e^{i\theta}F_x^\top Z_t
-\tfrac t8(1+e^{2i\theta})|F_x|^2
\right].
$$
This defines a pure refinement with multiplicative amplitudes on adjacent increments. Its squared amplitude is the Brownian likelihood for hidden drift $\cos\theta F_x$. Its cross average satisfies
$$
\mathbb E[K_{\theta,x}\overline{K_{\theta,x'}}]
=\exp[-t|F_x-F_{x'}|^2/8]
$$
for every angle, either by the Gaussian moment formula or by Itô multiplication. Thus every choice gives the same public instrument when the hidden record is discarded. The informative and pure-phase cases are $\theta=0$ and $\theta=\pi/2$.

If the hidden path is made available for a final sector-diagonal phase correction, apply the inverse phases of the amplitudes in the displayed solution. This is a specified controlled intervention using the hidden record, not part of the passive marginal experiment. After correction and averaging over the hidden path, the factor left on the block $x,x'$ is the affinity of the two hidden drift laws:
$$
\exp[-t\cos^2\theta\,|F_x-F_{x'}|^2/8].
$$
At the pure-phase endpoint all of this hidden dephasing is correctable, whereas at the informative endpoint the remaining hidden factor is unchanged by a phase correction. The ordinary public measurement disturbance is still present. This construction proves the correction statement with access to the full hidden record; it makes no claim that distributed parties with only restricted access can compute the same correction.

For discrimination between fixed sectors from the public and hidden records jointly, the two noises are independent in each sector and the drift differences combine. Their exact TV is
$$
2\Phi\!\left(
\tfrac{\sqrt t}{2}
\sqrt{(x-x')^\top C^{-1}(x-x')
+\cos^2\theta\,|F_x-F_{x'}|^2}
\right)-1.
$$
This gives a continuously tunable family of hidden refinements, with the same public instrument and different record-assisted continuations. It also shows that the extra dephasing inferred from the public instrument cannot determine how much hidden sector information was created, even when the record has a causal construction compatible with every reporting refinement.

## 68. The sharp two-sector tradeoff at a fixed public waveform

Condition on a public waveform with positive likelihood in each of two sectors. Divide the two-sector Choi matrix of Section 65 by the respective square roots of those likelihoods on the two sides. The normalized matrix has diagonal entries one and off-diagonal entry $z$ with modulus $c\in[0,1]$. A compatible terminal mark splits it into positive matrices
$$
G_\ell=\begin{pmatrix}p_{0\ell}&z_\ell\\\overline{z_\ell}&p_{1\ell}\end{pmatrix},
\qquad
\sum_\ell p_{0\ell}=\sum_\ell p_{1\ell}=1,\qquad
\sum_\ell z_\ell=z .
$$
Use equal conditional priors to quantify just the mark's extra sector information, and set $d=\tfrac12\sum_\ell|p_{0\ell}-p_{1\ell}|$. Let $v=\sum_\ell|z_\ell|$ be the normalized coherence recoverable by correcting the separate phase in each mark branch and then averaging. This correction is allowed to depend on the mark. The classical fidelity of the mark probabilities bounds $v$ because positivity gives $|z_\ell|\le\sqrt{p_{0\ell}p_{1\ell}}$. Applying Cauchy–Schwarz to the product $|\sqrt{p_{0\ell}}-\sqrt{p_{1\ell}}|(\sqrt{p_{0\ell}}+\sqrt{p_{1\ell}})$ yields the exact necessary region
$$
c\le v,\qquad d^2+v^2\le1 .
$$
The lower inequality is the triangle inequality applied to the uncorrected coherence. The upper is a conditional refinement version of the established [visibility and which-way information inequality](https://doi.org/10.1103/PhysRevLett.77.2154).

Every point in that region is attained at the level of the two-sector instrument by a two-valued mark. Choose symmetric mark probabilities $p_{0,\pm}=(1\pm d)/2$ and $p_{1,\pm}=(1\mp d)/2$. Choose the two coherence terms to have modulus $v/2$, phases symmetric about the phase of $z$, and sum $z$, which is possible because $c\le v$. Their respective positivity bounds are $\sqrt{1-d^2}/2$, exactly the required upper inequality. Multiplying back by the sector likelihood factors gives a CP split of the original two-sector matrix. Such a split is implementable by a terminal measurement on the conditional meter vectors as in Section 65, with an arbitrary effect extension off that span. The construction can use a measurable waveform-dependent choice of the probabilities and phases. It does not guarantee a geographically local or early-time implementation.

Thus at fixed public waveform the maximum possible hidden distinguishability is $\sqrt{1-c^2}$, and maximal distinguishability leaves no room to recover coherence above $c$. At the other extreme, a mark with zero sector information can permit recovery all the way to $v=1$. This is the sharp constraint imposed by preserving the public instrument, separate from any restrictions imposed by a particular hidden Gaussian refinement or an adapted local reader.

## 69. A spatial access gap for the unreported field

The terminal bound of Section 68 allows a measurement on all unreported channels. In the explicit squeezed-field realization of Section 47, access to just one site's hidden meter can be strictly weaker, even after supplying that site with the full public waveform and granting arbitrary measurements on its own hidden modes.

Take Alice's first coordinate and Bob's normalized sum as the reported settings. The hidden coordinates are Alice's second coordinate and Bob's normalized difference. Use the same temporal increment normalization as in Section 47. With $J=\begin{pmatrix}0&1\\1&0\end{pmatrix}$, the public covariance rate is $C=I+rJ$, the hidden covariance rate is $I-rJ$, and the cross block from the public to the hidden coordinates is $H=rJ$. For a fixed probe sector $x$, the displacement acts on the public directions only. Conditional on the public increment $y$ over duration $t$, the hidden meter is a pure Gaussian state with real position wavefunction, covariance $tS$ and position mean $HC^{-1}(y-tx)$, where
$$
S=I-rJ-HC^{-1}H^\top=(1-2r^2)C^{-1}.
$$
This follows by conditioning the real Gaussian wavefunction of the full pure meter. Conditioning on the whole public path gives the same sector dependence only in the constant temporal mode: in modes orthogonal to the interval indicator there is no probe displacement. Those other conditional modes agree between sectors and factor from the constant mode.

For two sectors differing by $\Delta x=x_0-x_1$, the hidden conditional position means differ by $\delta=-tHC^{-1}\Delta x$. Choose, for example, $\Delta x=(a,ra)$ with $a\ne0$, so $C^{-1}\Delta x=(a,0)$ and $\delta=(0,-tra)$. At the same public waveform the two hidden quantum states then differ by a position translation on Bob's hidden mode only. Their reductions on Alice's hidden field are identical, so no measurement on her hidden field can add sector information at that waveform. A joint terminal measurement does distinguish the states, since their pure-state overlap is strictly below one. This example concerns **additional** information at a common public waveform; it does not say that the public waveform was uninformative or that the original sectors have the same Alice marginal.

Even when both parties measure the hidden positions and pool the results, the attained conditional distinguishability is
$$
2\Phi\!\left(\tfrac12\sqrt{\delta^\top(tS)^{-1}\delta}\right)-1 .
$$
The quantum Gram overlap $c$ equals the classical affinity of these two Gaussian position laws, since their wavefunctions are real square roots of the densities. The position TV is strictly smaller than $\sqrt{1-c^2}$ for $\delta\ne0$: equality in the Cauchy–Schwarz affinity bound would require the absolute normalized density contrast to be constant almost everywhere, whereas the Gaussian likelihood ratio varies continuously with a nonconstant linear statistic. Thus two simple spatially restricted readout classes fail to attain the unrestricted terminal benchmark. This does not rule out more general distributed quantum measurements with communication, and does not characterize the maximum for simultaneous local measurements with no communication.

## 70. One-way readout attains the joint benchmark in the spatial example

Use the two sectors of Section 69 for which the hidden displacement is entirely on Bob's side. Fix the public waveform and subtract known common offsets. Let Alice's hidden position be $a$; it has the same Gaussian density in both sectors. Conditional on her homodyne outcome, Bob's hidden state has real Gaussian wavefunction of position variance $t(S_{BB}-S_{BA}^2/S_{AA})$, and its mean is the sector's Bob displacement plus $(S_{BA}/S_{AA})a$. Alice sends $a$ to Bob. He subtracts the common displacement and performs the binary minimum-error quantum measurement on the two remaining pure states, using the priors conditioned on the public record.

The overlap of Bob's conditional states is independent of $a$. Its exponent uses the inverse conditional position variance, equal to $(S^{-1})_{BB}/t$ by the block inverse formula. Since the original joint displacement had no Alice component, this is also the full two-mode overlap exponent. Alice's outcome changes neither the conditional priors nor the overlap. The protocol thus attains the joint terminal optimum in this example. It is an explicit Gaussian receiver within the general phenomenon of [optimal local discrimination of two pure states with communication](https://arxiv.org/abs/quant-ph/0102073). The transmitted real value can be approximated with finitely many messages: quantize on a bounded interval and use an overflow message. The residual displacement on the bounded interval tends uniformly to zero with the bin width, hence so does the conditional pure-state trace distance, and the overflow cost is bounded by its Gaussian probability.

There is a strict nonattainment result for a particular no-message architecture. Suppose Alice measures that same hidden position, but Bob must use a fixed **countable-outcome** POVM independent of the hidden outcome $a$. Their outcomes may be pooled afterward. For fixed public waveform and nonzero sector priors, Bob's conditional Helstrom positive and negative eigenvectors are translates, by $(S_{BA}/S_{AA})a$, of two fixed nonzero linear combinations of equal-width Gaussian wavefunctions with distinct centers. The translation slope is nonzero for $r>0$. For either eigenvector, its full family of translates spans a dense subspace: its Fourier transform is a nonvanishing Gaussian times a nonzero sum of two phases with at most a discrete zero set. For any nonzero positive operator $E$, the expectation of $E$ on these translates is a real-analytic function of the translation. It cannot vanish identically, by density of the translates and positivity. Hence it is positive for almost every $a$. In particular a nonzero effect in Bob's POVM has positive probability on both Helstrom eigenvectors at almost every $a$.

Attaining the trace-norm discrimination bound would require the measurement outcomes arising from those two eigenvectors to be separated by the final decision rule. A shared positive-probability outcome prevents equality, even if the decision can depend on $a$ after pooling. Integrating the strict loss over Alice's Gaussian outcomes proves strict nonattainment for this fixed-POVM architecture. This does not bound the supremum over all such schemes away from the optimum, address continuous-outcome POVMs, or rule out a different Alice measurement attaining the benchmark without a message.

## 71. No-message limitations with a continuous-outcome receiver

In the example of Section 69, write the hidden displacement as $(0,\delta_B)$ and its position covariance as $tS$. A bound for **Bob alone** follows by changing the purification of one of his two reduced states. Add an arbitrary Alice translation to the globally displaced state; this does not change its Bob marginal. The two resulting pure states have overlap
$$
\exp\!\left[-\tfrac18(a,\delta_B)^\top(tS)^{-1}(a,\delta_B)\right].
$$
Choosing $a=S_{AB}\delta_B/S_{BB}$ minimizes the quadratic form and gives overlap $\exp[-\delta_B^2/(8tS_{BB})]$. Trace distance contracts under discarding Alice, so the distinguishability of Bob's reduced states at equal conditional priors is at most
$$
\sqrt{1-\exp[-\delta_B^2/(4tS_{BB})]}.
$$
This is strictly below the joint optimum of Section 70 when $S_{AB}\ne0$, since the latter uses $S_{BB}-S_{AB}^2/S_{AA}$ in place of $S_{BB}$. The bound applies to every POVM on Bob's hidden meter, with no restriction on its number of outcomes. It is not an upper bound when Alice's outcome can be pooled with Bob's afterward.

For the latter architecture, the nonattainment proof of Section 70 can be extended to a fixed standard-Borel-outcome POVM on Bob. As there, Alice measures hidden position, Bob's POVM is independent of her result, and the results may be pooled for the final decision. Use a separable Naimark dilation of Bob's POVM and a direct-integral representation of its spectral measure over a finite dominating scalar measure $\mu$. Thus a vector $\psi$ has dilated representative $V\psi(y)$, and its outcome density is $\|V\psi(y)\|^2$. Bob's two conditional Helstrom eigenvectors $\psi_\pm(a)$ are translations of fixed Gaussian linear combinations, with translation parameter proportional to Alice's outcome $a$ and nonzero proportionality constant.

The translated Gaussian vectors are real analytic in norm and admit analytic extensions locally in the complex translation variable. Their dilated representatives consequently have versions analytic in $a$ for $\mu$-almost every $y$. For this step, expand around countably many real centers covering the line by intervals of convergence. On each smaller interval the series of coefficient norms times the corresponding radius powers is summable in $L^2(\mu)$, by the norm bounds on the analytic expansion and the dilation isometry. It is then summable almost everywhere there. Countably many overlaps give consistent versions by agreement at a dense countable set followed by continuity. If the analytic function for either sign were identically zero on a set of outcomes of positive $\mu$ measure, the POVM effect for that set would annihilate all translates of that eigenvector. Those translates span a dense subspace by the Fourier argument of Section 70, so the effect would be zero, contradicting the choice of a dominating measure that vanishes exactly on POVM-null sets. A nonzero analytic vector function can have zeros only on a Lebesgue-null set on the real line. Fubini therefore shows that for almost every Alice outcome, the two Helstrom eigenvectors have positive Bob densities on the same outcomes up to $\mu$-null sets.

Equality in the conditional trace-distance bound requires disjoint outcome laws for these orthogonal Helstrom eigenvectors. Thus the no-message architecture with Alice's position measurement and Bob's fixed POVM cannot attain the joint optimum, even with continuous outcomes and arbitrary pooling afterward. The argument is strict nonattainment for each POVM. It gives no positive uniform gap to the supremum over all such POVMs and says nothing about changing Alice's measurement away from position.

## 72. A positive gap for the position-first, no-message receiver

Fix the conditioned two-sector experiment of Sections 70–71, with two nonzero priors and a nonzero dependence of Bob's conditional displacement on Alice's position outcome $a$. For each $a$, the joint benchmark is the same binary minimum-error probability, since Bob's two conditional states differ from the same reference pair by a common translation. Alice's outcome has a Gaussian density that is positive on the real line. Bob must make one fixed POVM, with arbitrary standard Borel outcomes, without knowing $a$. His outcome and $a$ may be pooled afterward. In this architecture the supremum of the discrimination success is strictly below the one-message optimum.

Suppose instead there is a sequence of receivers with average deficits tending to zero. Pass to a subsequence with summable average deficits. Nonnegativity implies that the conditional deficits tend to zero for almost every $a$. Choose distinct values $a_1,a_2,\ldots$ in that full-measure set with an accumulation point in a bounded interval. For each receiver, map its Bob outcome to the binary decision string it would make at the chosen values of $a_k$. This is just a postprocessing of one POVM, giving a POVM on the compact space $\{0,1\}^{\mathbb N}$. Randomized decisions are unnecessary for this optimization and can be replaced by their deterministic minimum-error decision rules.

Extract a subsequence for which the effects of every cylinder set converge in the weak operator topology. This is possible by the countability of the cylinders and separability of the meter Hilbert space. The limiting cylinder effects are positive, normalized and finitely consistent. For any vector their scalar integrals define a positive bounded functional first on locally constant continuous functions, then by uniform density on all continuous functions on the binary sequence space. Scalar measure representation and polarization give a POVM. For every $k$, the limiting decision effect on the $k$th bit attains the conditional optimum at $a_k$, since the associated conditional states are fixed trace-class operators and the effects converge weakly with a uniform bound.

This limiting POVM is impossible. Use the analytic representatives of Bob's translated Helstrom eigenvectors from Section 71. For almost every POVM outcome, neither analytic vector function is identically zero. At each $a_k$, exact conditional minimum-error discrimination requires that at least one of the two such vectors vanish at that outcome. The exceptional outcome sets may be joined over countably many $k$. At any outcome outside their union, one of the two signs must vanish at infinitely many $a_k$. Those zeros have a finite accumulation point, so analyticity forces that sign's vector function to be identically zero, a contradiction. Thus an approximating sequence cannot exist.

The proof gives a positive gap for each fixed choice of nonzero parameters and conditional priors, not a numerical lower bound on that gap. It also does not exclude other choices of Alice's local measurement or protocols that send Bob a message before his measurement. It upgrades strict nonattainment to a separation of the achievable success probabilities in the position-first architecture.

## 73. Sharp message precision for the position-first receiver

Fix the conditioned Gaussian experiment of Section 70, with nonzero hidden displacement, nonzero conditional translation slope and two positive sector priors. Consider a one-way protocol in which Alice measures position and sends one of $M$ messages. Bob makes the final binary decision with a quantum effect chosen from that message. In this protocol Bob does not later obtain Alice's full outcome for additional postprocessing. The optimal average success deficit from the unrestricted joint measurement is $\Theta(M^{-2})$, for fixed experiment parameters.

For the upper bound, Bob can use the ideal Helstrom receiver at a representative value $\hat a$ of Alice's outcome. The success at the true value $a$ is a smooth function of the translation error $a-\hat a$. Its first derivative at zero vanishes because zero is optimal. Its second derivative is uniformly bounded: it is the pairing of a bounded effect with the second translation derivative of the difference of the two weighted Gaussian density operators, which is bounded in trace norm. The Gaussian vectors lie in the domain of the square of the translation generator. Thus the loss is bounded by a constant times $(a-\hat a)^2$, or by one if that bound is large. For a Gaussian $a$, use intervals of width at most $d\,2^j$ on the annuli $j\le |a-\mathbb E a|<j+1$, ending at a radius of order $\sqrt{\log(1/d)}$ and assigning a separate overflow message. There are $O(d^{-1})$ cells since $\sum_j2^{-j}<\infty$. The weighted squared error in those cells is $O(d^2)$ since the Gaussian probabilities have finite $\sum_j 4^j\Pr(j\le|a-\mathbb E a|<j+1)$. Choose the overflow radius so its probability is $O(d^2)$. This proves the upper bound.

For the lower bound, write $\psi_\pm(a)$ for the two orthogonal Helstrom eigenvectors, translated with $a$ as in Section 70. There is a constant $b>0$ and a sufficiently short fixed interval $I$ such that for $a,a'\in I$,
$$
|\langle\psi_+(a),\psi_-(a')\rangle|\ge b|a-a'|.
$$
Indeed, this overlap vanishes when $a=a'$, and its first derivative in the translation difference is nonzero. In the real span of the two equal-width Gaussian wavefunctions, the form $\langle f,\partial_q g\rangle$ is alternating. Its value on the two distinct displaced Gaussians is nonzero, by differentiating their Gaussian overlap with respect to displacement. Therefore it is also nonzero on the orthonormal real Helstrom eigenbasis. The nonzero conditional slope transfers that derivative to $a-a'$.

If a fixed binary effect $E$ has success deficit at most $\eta$ at $a$, then both its failure probability on $\psi_+(a)$ and its acceptance probability on $\psi_-(a)$ are $O(\eta)$: the Helstrom difference has one strictly positive and one strictly negative eigenvalue, independent of $a$. If the same effect has that small deficit at $a'$ too, split the inner product through $E$ and $I-E$ and apply Cauchy–Schwarz. It follows that $|\langle\psi_+(a),\psi_-(a')\rangle|=O(\sqrt\eta)$. Thus each effect's $\eta$-good set inside $I$ has diameter at most a constant times $\sqrt\eta$. The union of the good sets of $M$ effects covers length at most a constant times $M\sqrt\eta$. Choose $\eta$ a sufficiently small fixed multiple of $M^{-2}$. At least half the length of $I$ remains uncovered, and the Gaussian density on $I$ is bounded below. Those outcomes incur deficit greater than $\eta$ for every message, proving the average lower bound. Randomizing the message cannot beat the best of the available effects pointwise.

Equivalently, for this conditional receiver the number of bits needed to make the success deficit at most $\varepsilon$ is $\tfrac12\log_2(1/\varepsilon)+O(1)$. This is a bound for the stated one-way architecture with Alice's position measurement and Bob's final decision from her message and his meter. It does not cover a different Alice measurement or a decoder that later pools her unquantized outcome with Bob's measurement results.

## 74. A hybrid continuum selector with explicitly readable local marks

Combine the shared-field diffusive instrument of Sections 44–46 with a locally marked jump instrument. Fix a correlation strictly inside the local range and a fixed nonsingular detector covariance. Keep the local systems finite dimensional and the probe couplings bounded and determined by local past reports and marks. Give each site an independent proper-time Poisson clock with bounded constant rate, chosen independently of both the shared field and the external control policies. At an event the site applies a finite-outcome local quantum instrument selected from its past and writes the outcome and its local timestamp into a classical register. Specify these marked jumps as the theory's discrete selection events. The continuously monitored waveform remains an additional record, and carries no claim of exact identification of an unrecorded probe eigenvalue.

On a bounded horizon, condition first on the clock realizations. There are finitely many events almost surely. Between consecutive events compose the local Gaussian path instruments; at each event compose the prescribed local CP outcome map. The probes can depend on their site's earlier waveform and marks, including within jump-free intervals. A proof can extract elementary predictable approximations on each site using only its available records and its own clock. The chronological union of both sites' clocks is used in checking composition, not supplied to either site as a control. Conditional on the clocks, there are finitely many discrete mark branches. On any fixed branch, freeze its prefix marks to specify the predictable probe rules used on that branch. The bounds of Section 46 yield integrated trace-norm convergence of the continuous segments on the full Brownian reference. Inserting a fixed outcome map is trace-nonincreasing, and an outcome map selected by the observed prefix can be applied as the same conditional operation in both models when comparing their common record coordinates. A finite chronological hybrid across the segments and mark branches gives convergence of the conditional path-and-memory instruments. Keeping the same exact clock times at every approximation, then integrating the conditional instruments, gives convergence with the exact timestamps retained. To justify the unconditional limit one can truncate the Poisson event count, apply bounded convergence there and bound the discarded branches by their clock probability. Rounding the reported timestamps would give a different variation problem.

This class has a direct R1/R2 reader at the specified jump granularity. R1 holds for the labeled jump events because each mark is written at birth with its timestamp. For R2, the read operation copies the already written classical value, does not write into the quantum system or unread detector, and the existing future control policy can be held fixed while the extra copy is ignored. This does not assert that feedback newly applied using the copy has no effect. A0-style freedom is realized by choosing the clock and field law independently of the externally prescribed strategy trees. CP continuation allows retained references and the admitted local interventions. The shared field and initial state are supplied independently of settings; each joint elementary experiment uses local instruments on separate site factors. Thus the no-messaging record statistics, including adaptive local marks, have the same marginal independence in the limit. This gives one explicit combination of continuous trajectories, adapted quantum operations and exact readable selections. It does not derive A6 from A0–A5 and R, or close the continuum problem for general infinite-dimensional collapse dynamics or for a different assignment of what counts as a selection.

## 75. State-dependent jump intensity with exact readable timestamps

The external clocks of Section 74 can be replaced at the level of the **reported events** by state-dependent intensities. Keep finite local systems and bounded deterministic diffusive probes with fixed covariance as in Section 45. At site $i$ choose finitely many bounded local jump operators $L_{ia}$, and put $R_i=\sum_a L_{ia}^*L_{ia}$. Use a private candidate Poisson clock of rate $\Lambda_i>\|R_i\|$ at that site. At each candidate time use an instrument with accepted Kraus operators $L_{ia}/\sqrt{\Lambda_i}$ and rejected operator $K_{i,\Lambda}=(I-R_i/\Lambda_i)^{1/2}$. The instrument is normalized. Report only accepted events, writing their mark $a$ and exact local time into a frozen register. Conditional on the actual state, the probability of accepting mark $a$ at a candidate is $\operatorname{tr}(L_{ia}^*L_{ia}\rho)/\Lambda_i$. Hence the accepted conditional intensity given the observed past is obtained from the corresponding conditioned state, even though the candidate clocks themselves are exogenous.

After summing unreported rejections, the deterministic contribution of candidates to the no-accepted-event propagator is
$$
B_{i,\Lambda}(\rho)=\Lambda_i(K_{i,\Lambda}\rho K_{i,\Lambda}^*-\rho).
$$
In the marked event density the accepted map is exactly $\rho\mapsto L_{ia}\rho L_{ia}^*$, independently of $\Lambda_i$. The factor $\Lambda_i$ from the candidate clock cancels its acceptance denominator. The operator square-root expansion gives $B_{i,\Lambda}=-\{R_i,\,\cdot\,\}/2+O(\|R_i\|^2/\Lambda_i)$ in diamond norm as $\Lambda_i\to\infty$ with the jump operators fixed. Thus the limiting no-event map combines the diffusive evolution with the standard non-trace-preserving loss term; accepted maps restore the lost mass.

One can verify the limit in variation on the full diffusive paths, the exact accepted timestamps and the quantum output. On a no-accepted interval use the linear reference evolution for the diffusive instrument, adding $B_{i,\Lambda}$ to its drift. This evolution follows by conditioning on the independent candidates and summing the rejected outcome maps, including the candidate waiting probability. The limiting drift replaces their sum by $-\sum_i\{R_i,\,\cdot\,\}/2$. Both no-event propagators are CP and trace-nonincreasing after integration over the diffusive record. For the limiting drift this can also be seen by interleaving the CP filter $\rho\mapsto e^{-\delta\sum_i R_i/2}\rho e^{-\delta\sum_i R_i/2}$ with the diffusive instrument on short subdivisions and taking the linear stochastic limit. The variation-of-constants identity for the two linear evolutions inserts the bounded drift difference once between the two no-event propagators and integrates over its insertion time. In path instrument norm the propagators are contractions, including reference systems. Therefore the difference of the no-event instruments on an interval of length $h$ is bounded by $h\,O(\sum_i\|R_i\|^2/\Lambda_i)$, with the path segments concatenated at the insertion.

For $k$ accepted events, integrate the product of these propagators and the accepted maps over the ordered exact event times. The difference telescopes over the no-event intervals, whose lengths sum to $T$. If $J=\sum_{i,a}\|L_{ia}\|^2$, the sum over the accepted marks and the time simplex bounds the resulting error by $T\,O(\sum_i\|R_i\|^2/\Lambda_i)(JT)^k/k!$. Summing over $k$ yields convergence on the full reported instrument without identifying or rounding two different timestamps. Normalization of the limit follows from that convergence. For zero diffusive probes this reduces to the usual marked jump expansion of the bounded Lindblad evolution.

In the limiting model the reported jump times need not be independent of the quantum state. The candidate constructions are local operations on a shared setting-independent field and local auxiliary clocks, and their no-signaling marginals and passive mark copying pass to the reported limit. If the accepted marks are the stipulated selections, they are read exactly at that granularity. Rejected candidates are auxiliary steps of the construction and are not asserted to be selections of the limiting model. This result uses bounded local jump operators and deterministic bounded diffusive probes. Arbitrary state-dependent external feedback and unbounded jump rates need further bounds.

## 76. State-dependent readable jumps under local predictable feedback

The state-dependent jump construction extends to bounded local predictable feedback on the common record. Each site's probe and jump operators $X_i(t), L_{ia}(t)$ can be specified as bounded predictable functionals of its own waveform and accepted marks, with a fixed finite menu of possible mark labels. Dependence on unreported rejections is excluded. Use the fixed detector covariance $C$ as in Section 46 and uniform candidate rates $\Lambda_i>\sup\|R_i\|$, where $R_i=\sum_a L_{ia}^*L_{ia}$. Then the candidate constructions of Section 75 converge for these same feedback rules on the complete reported path, accepted timestamps and quantum output, uniformly on normalized inputs with references.

A convenient comparison uses one classical reference law consisting of the Brownian report and independent Poisson processes $N_{ia}$ of fixed rates $\lambda_{ia}>0$, one per accepted label. These are reference coordinates, not the physical jump events' intensities. With past coordinates held fixed, the two models evaluate their local policies on exactly the same waveform and mark history. Set $\lambda_{\rm tot}=\sum_{i,a}\lambda_{ia}$ and write $\mathcal J_{ia,t}(S)=L_{ia}(t)S L_{ia}(t)^*$. With $G_j(t),D(t)$ as in Sections 45–46, let
$$
\mathcal A_t(S)=\sum_{j,k}C_{jk}G_j(t)S G_k(t)-\tfrac12\{D(t),S\}
$$
be the drift of the diffusive reference density. The candidate model's unnormalized memory density $S_t$ on the common reference obeys
$$
\begin{aligned}
dS_t={}&\left[\mathcal A_t(S_t)+\sum_i B_{i,\Lambda,t}(S_t)
                  +\lambda_{\rm tot}S_t\right]dt\\
 &+\sum_j\{G_j(t),S_t\}\,dY_j(t)
 +\sum_{i,a}\left[\mathcal J_{ia,t}(S_{t-})/\lambda_{ia}-S_{t-}\right]\,dN_{ia}(t).
\end{aligned}
$$
Here the stochastic coefficients at jumps use the strictly preceding record. To check this reference formula, between accepted events sum the independent, unreported rejected candidates, giving the drift $B_{i,\Lambda,t}$ as in Section 75. This conditioning can be done on the common public coordinates because the policy sees none of the rejections. At an accepted time the reference density inserts $\mathcal J_{ia,t}/\lambda_{ia}$, and the waiting density of the reference Poisson coordinates is removed by the scalar $+\lambda_{\rm tot}$ term. Equivalently the formula follows by conditioning on the ordered accepted event times and labels. For non-elementary predictable probes use the bounded predictable approximation of Section 46 for the diffusive part and the same conditional candidate construction for the jumps.

In the limit replace each $B_{i,\Lambda,t}$ by $-\{R_i(t),\,\cdot\,\}/2$. All coefficients of these finite-dimensional linear stochastic equations are uniformly bounded, and the only differing coefficient has uniform error $O(\sum_i \sup\|R_i\|^2/\Lambda_i)$. This remains true when the policies are discontinuous functions of the previous record, since no comparison is made between their values on different records. Convert the Poisson integrals to compensated martingales plus their drifts. The Brownian and compensated-Poisson isometries and Gronwall give an $L^2$ bound on the difference of the terminal densities proportional to the squared coefficient error. One can apply the estimates to the finite-dimensional superoperators, for example on a system matrix-unit basis, so integration of the resulting trace-norm bound also controls all reference extensions, at fixed system dimension. The density of the reported path and quantum output thus converges in variation relative to this shared reference. Positivity, complete positivity and normalization of the limit follow from the candidate instruments.

The limiting accepted conditional intensity is $\operatorname{tr}\mathcal J_{ia,t}(\rho_{t-})$ with $\rho_{t-}$ the normalized conditional state, rather than an external event rate. Each site only uses prescribed local information for choosing its operators, even when the theoretical intensity is evaluated using a joint conditional state. The accepted mark and exact timestamp are available to copy at birth; no reader of rejected candidates is required. This covers the bounded predictable feedback qualification in Section 75. It does not give an extension to unbounded jump operators, changing reference covariance, or feedback that uses the unreported candidate history.

## 77. An unbounded readable jump model with controlled excitation tails

Consider one oscillator at each site, with number operator $N_i$, and optionally a fixed finite internal system there. Use the fixed detector covariance of Section 76. Allow bounded local predictable diffusive probes commuting with each local number operator, and local accepted jump operators of the form
$$
L_{i,-}(t)=\alpha_i(t)a_i,\qquad L_{i,+}(t)=\beta_i(t)a_i^\dagger ,
$$
where the scalar coefficients are bounded predictable functions of local reported histories. The ladder operators act trivially on the internal systems. Thus the rates can grow linearly with excitation, and a constant candidate envelope is unavailable on the full Hilbert space. The construction below uses finite cutoff instruments instead of postulating a global reference density with uniformly bounded coefficients.

Let each oscillator be truncated at excitation $L$, with the raising operator set to zero at the upper edge. Apply Section 76 at each cutoff, including the exact accepted marks and timestamps. If $N=N_A+N_B$ and $K_T$ is the accepted count, the finite cutoff instruments have bounds uniform in $L$:
$$
\mathbb E N_t\le C_T(\mathbb E N_0+1),
\qquad
\mathbb E K_T\le C'_T(\mathbb E N_0+1).
$$
For the first inequality, the diffusive probes commute with $N$ and make no contribution to its averaged drift. Downward jumps decrease it, while the total upward rate is bounded by a constant times $N+1$, also for adapted coefficients and at the cutoff edge. Taking expectations and applying Gronwall gives the bound. The accepted count has compensator equal to the integral of the total conditional rate, also bounded by a constant times $N+1$, which gives the second inequality. Both estimates depend only on the initial memory marginal and hold with a retained quantum reference.

To compare two cutoffs, first take an input supported on total excitation at most $M$. Each accepted jump changes the support by at most one excitation, while the no-accepted and diffusive maps preserve each number-sector support. On transcripts with at most $k$ accepted jumps, the state therefore remains supported below $M+k$. For both cutoffs strictly above $M+k$, all operators on these branches coincide pointwise, including the no-accepted loss terms. The feedback rules coincide on the same transcript, so the two full path instruments agree on that event, exactly in its timestamp coordinates. Their trace-norm difference on the remaining branches is at most the sum of their probabilities of more than $k$ jumps, bounded by $2C'_T(\mathbb E N_0+1)/k$.

For general inputs of mean excitation at most $E$, first project and normalize to total excitation at most $M$. The trace-norm cost including an untouched reference is at most $2\sqrt{E/M}$, and the normalized projected energy is at most $E/(1-E/M)$ for $M>E$. Taking $M$ and $k$ proportional to the smaller cutoff (with $M+k$ strictly below it) gives uniform Cauchy convergence on every input energy ball. Finite-energy inputs are dense, so the limit extends by contractivity to a normal normalized CP path instrument on the oscillator systems. In particular the expected accepted count stays finite for finite-energy inputs by lower semicontinuity, and accepted marks and exact times retain their passive reader. Locality of the finite cutoff constructions passes to the resulting path law.

This supplies a class of unbounded rates that meets the continuum readability and localization conditions, including bounded local feedback in the scalar rates and number-preserving probes. The support argument relies on each jump shifting excitation by a bounded amount and on the no-event dynamics preserving cutoffs. It does not establish convergence for arbitrary unbounded operators, or for continuous probes that transfer amplitude across arbitrarily high excitation sectors between jumps.

## 78. Adding an excitation-changing Hamiltonian to the unbounded jump model

In Section 77, retain number-preserving diffusive probes but add local bounded self-adjoint Hamiltonians $H_i(t)$ that need not preserve excitation. Assume their number-basis matrices have a fixed bandwidth $b$: a matrix element between number sectors separated by more than $b$ is zero. They may depend predictably on their local reported histories, with a uniform operator norm bound. This includes bounded drives built from number shifts, rather than requiring the between-jump dynamics to preserve each cutoff. Use the same feedback functionals in every finite cutoff and compress the Hamiltonians there.

At a finite cutoff, expand the full path instrument in chronological insertions of the bounded generator $-i[H_A+H_B,\,\cdot\,]$, with the unperturbed instruments of Section 77 between insertions. The formula follows from variation of constants on the common Brownian and accepted-mark reference: the Hamiltonian is a bounded drift perturbation, specified at each insertion by the realized prefix. Equivalently, the intervening record kernels can be conditioned on that prefix. For $\|H_A+H_B\|\le M_H$, the trace-norm variation of the term with $m$ insertions, including references, is bounded by $(2M_HT)^m/m!$ on a normalized input. This uses contractivity of each intervening path instrument and the uniform trace-norm bound on the inserted commutator. The expansion tail is therefore uniformly small beyond any sufficiently large $m$, independently of excitation cutoff.

Fix an insertion order $m$. The signed term can be expanded into a finite combination of positive path measures using
$$
-i[H,\rho]=\tfrac12\left[(I-iH)\rho(I+iH)-(I+iH)\rho(I-iH)\right].
$$
After dividing by a common norm bound, each of the two maps on the right is a trace-nonincreasing CP insertion that increases number support by at most $b$. It also increases the energy moment by at most a fixed factor. Indeed $(N+1)^{1/2}(I\pm iH)(N+1)^{-1/2}$ is uniformly bounded: decompose the banded operator by its finitely many number shifts and bound the ratio of the square-root weights on each shift. This argument and the norm bounds are uniform for the compressed Hamiltonians and their history dependence. Applied to the positive terms with $m$ insertions, the energy and accepted-count estimates of Section 77 then give a tail of order $C_{T,m}(E+1)/k$ for more than $k$ accepted jumps, uniformly over insertion times, cutoffs and normalized inputs of energy at most $E$.

For initial support at total excitation at most $M$, all branches of the term with $m$ insertions and at most $k$ accepted jumps stay below $M+mb+k$. The corresponding contributions of any two higher cutoffs agree, both on the full waveform and in the exact accepted timestamp coordinates. First truncate the Hamiltonian expansion at a fixed order, then take the jump-count tail small for those finitely many orders, and finally choose the excitation cutoffs large enough for branch equality. Energy projection of the initial state, as in Section 77, extends the resulting Cauchy convergence uniformly to each mean-energy ball, including reference-entangled inputs. The limit is normalized and CP because it is a variation limit of the cutoff instruments; the signed series is only an estimate for that limit. The accepted marks remain exact and copyable.

This argument permits excitation mixing between jumps through a bounded finite-band Hamiltonian. It does not cover an unbounded driving Hamiltonian or a diffusive probe with unbounded excitation-transfer terms. Those require control of stochastic, rather than bounded drift, insertions or a different cutoff estimate.

## 79. Linear unbounded oscillator drives with readable jump records

Extend Section 78 to the local Hamiltonian drive
$$
H_i(t)=f_i(t)a_i^\dagger+\overline{f_i(t)}a_i ,
$$
with bounded complex predictable coefficient $f_i$ chosen from the site's observed past. Keep the raising and lowering jumps of Section 77 and its bounded number-preserving diffusive probes. Compress the drives and jumps at finite oscillator cutoffs. The drive is unbounded as the cutoff increases, so the uniform bounded-Hamiltonian expansion of Section 78 cannot be used directly.

Let $N=N_A+N_B$ and start with a finite second moment of $N+1$. All finite-cutoff models obey a common bound
$$
\sup_{t\le T}\mathbb E\operatorname{tr}[(N+1)^2\rho_t]
\le C_T\operatorname{tr}[(N+1)^2\rho_0].
$$
For the drive contribution, the coefficients of the commutator of $(N+1)^2$ with a one-level shift are of size at most a constant times $(n+1)^{3/2}$, from the difference of neighboring squares times the ladder coefficient. Cauchy–Schwarz on adjacent number amplitudes bounds its quadratic form in absolute value by a constant times the second number moment. Upward jumps contribute at most a constant times $(n+1)^2$ because their intensity is linear and the change in the squared excitation is linear. Downward jumps contribute nonpositively, and the number-preserving probes do not change the moment in expectation. The estimates are uniform in the cutoff and predictable coefficients. Gronwall gives the stated bound.

For a high cutoff $L$ compare its full instrument with the same cutoff model using only the low-level drive $P_M H P_M$, with $P_M$ the projection onto total excitation at most $M<L$. One may instead apply the corresponding local cutoff to each site's drive to retain an explicitly local comparison; the following estimate is unchanged after summing the two local tails. Write $\Delta H$ for the difference of the high and low compressed drives. Its nonzero matrix elements only connect adjacent levels near or above the lower cutoff. Accordingly
$$
\Delta H^2\ \le\ C(N+1)\mathbf1_{\{N\ge M\}}
$$
as a quadratic form, up to an immaterial one-level shift of the indicator convention. The estimate follows by bounding the squared norm of each one-level shift separately. For a positive state $\rho$ with an untouched reference,
$$
\|[\Delta H,\rho]\|_1
\le 2\sqrt{\operatorname{tr}(\rho)\,\operatorname{tr}(\rho\,\Delta H^2)} .
$$
Insert this commutator once in the path-instrument comparison by variation of constants. Before the insertion use the true high-drive instrument; afterward use the low-drive continuation on the same public prefix, which is contractive. Integrating over the prefix and applying Cauchy–Schwarz and the uniform second-moment bound gives an output variation error of order
$$
C_T\sqrt{\operatorname{tr}[(N+1)^2\rho_0]/M}.
$$
The comparison retains full waveforms and exact accepted timestamps, since the drift insertion adds no reported event.

For each fixed $M$, the low-level drive is bounded and finite-band, so Section 78 gives its cutoff limit. The uniform error above then proves a Cauchy limit for the full linear drive on inputs with bounded second moment, including reference extensions. For a class with only a common first-moment bound, project the initial state to a fixed finite number range, use the trace-norm compression estimate of Section 77, and then let that initial range grow. This gives uniform convergence on each first-moment energy ball without assuming a uniform second moment there. The limiting instrument retains the exact accepted marks and their passive reader. This extends the readable oscillator class to coherent linear driving, but keeps the diffusive probes number preserving.

## 80. Linear excitation-changing diffusive probes

In the oscillator model of Sections 77–79, allow an actual unbounded diffusive probe $X_i(t)=u_i(t)a_i^\dagger+\overline{u_i(t)}a_i$ at each site, with uniformly bounded predictable scalar coefficients. Keep the fixed positive definite report covariance, the linear Hamiltonian drives and the raising and lowering jumps from those sections. At each finite excitation cutoff use the bounded feedback instrument of Section 76 with the compressed operators.

The second number moment remains uniformly bounded for these cutoff instruments on a finite horizon, for inputs of bounded second moment. In addition to the estimates in Section 79, the adjoint diffusive generator contributes double commutators of $(N+1)^2$ with the whitened self-adjoint probe coefficients $G_j$. Each $G_j$ is a bounded linear combination of the compressed one-level ladder shifts with coefficients of size $O(\sqrt{n+1})$ on the number basis. A first commutator has coefficients $O((n+1)^{3/2})$ and the second has coefficients $O((n+1)^2)$ on at most two-level shifts. Pairing adjacent sectors by Cauchy–Schwarz bounds the resulting form by a constant times $(N+1)^2$, uniformly including the cutoff edge. This gives the same Gronwall estimate.

A pathwise comparison avoids a uniform stochastic generator bound at high excitation. On the common whitened Brownian and positive-rate Poisson reference of Section 76, use pure unnormalized trajectory amplitudes $\psi_t,\phi_t$ for two models at the same high cutoff, starting from the same normalized pure input with reference. All accepted jumps have one Kraus operator and are the same in the two models. In the second model restrict both the drives and diffusive probes to a lower local number range $M$, setting them to zero outside their compressed block. Denote its Hamiltonian and whitened probe coefficients by $H',G'_j$, and the first model's by $H,G_j$. Including the usual reference waiting term and physical no-event loss in the amplitudes, the expected cross inner product has drift given by the sandwich between $\phi_t$ and $\psi_t$ of
$$
-i(H-H')+\sum_j\left(G'_jG_j-\tfrac12(G'_j)^2-\tfrac12G_j^2\right).
$$
The identical accepted jumps cancel the common no-event loss in this calculation, after taking the Poisson compensator. The reference waiting terms likewise cancel. All coefficients are evaluated on the same past record.

The quadratic bracket can be written as $\tfrac12G'_j(G_j-G'_j)-\tfrac12(G_j-G'_j)G_j$. A cutoff difference $\Delta G_j=G_j-G'_j$ obeys $(\Delta G_j)^2\le C(N+1)\mathbf1_{\{N\ge M-O(1)\}}$ as a form, by the one-level shift bound; the same holds for $\Delta H$. The norms of the untruncated coefficients applied to either amplitude have bounded expected squares by the first number moment. The squares for the difference coefficients have expectation $O(M^{-1})$ by the uniform second moment. These are expectations with the unnormalized amplitudes on the common reference, hence exactly the physical output moment estimates for the respective models. Cauchy–Schwarz bounds the integrated drift of the expected overlap by $O(M^{-1/2})$. Each amplitude has expected squared norm one, so $\mathbb E\|\psi_T-\phi_T\|^2=O(M^{-1/2})$. Applying Cauchy–Schwarz once more to the difference of their output density operators gives $O(M^{-1/4})$ in integrated trace norm at fixed second-moment bound. Purification and partial trace extend the result to mixed inputs and arbitrary retained references.

For fixed $M$ both drives and probes of the comparison model act inside the chosen low local blocks and vanish outside. Starting with finite number support, only accepted jumps can move a branch arbitrarily high. As in Section 77, the path instruments therefore agree across sufficiently high cutoffs on bounded-jump-count branches, with the complement uniformly controlled by the energy and count estimates. First take this fixed-$M$ limit, then let $M$ grow using the overlap estimate. Finally approximate any input of bounded mean number by a common initial finite range, as in Section 79. This produces a normal cutoff limit uniform on mean-energy balls, with full waveforms, exact accepted times, marks and quantum outputs. The argument uses ladder shifts, fixed report covariance, and the same bounded predictable policy on a common record. It does not cover arbitrary unbounded diffusive couplings or non-normal field preparations beyond the specified shared source.

## 81. Quantitative cutoff rates for the oscillator record instrument

The overlap comparison of Section 80 can compare a cutoff at $L$ directly with any larger cutoff $L'$. Embed the two finite spaces in the latter and extend the smaller model's coefficients by zero on its unused levels. Use the same initial state supported in the smaller space and the same Brownian and marked Poisson reference. The common-policy control coefficients remain identical functions of the public history. In addition to the drive and diffusion terms in the expected amplitude overlap, each jump now contributes the operator
$$
L_a'^*L_a-\tfrac12 L_a'^*L_a'-\tfrac12 L_a^*L_a
=\tfrac12 L_a'^*(L_a-L_a')-\tfrac12(L_a-L_a')^*L_a .
$$
This is obtained by taking the compensator of the reference jump product and including the two no-event loss terms. Here $L_a$ denotes a jump operator, as distinct from the cutoff $L$. All differences are one-level shifts supported at or above the smaller cutoff edge, up to one adjacent level. Hence the squares of the difference norms are bounded by forms of the type $C(N+1)\mathbf1_{\{N\ge L-1\}}$ on the relevant side. Undifferenced operators have squares bounded by $C(N+1)$.

On a normalized input with bounded second number moment $S_2=\operatorname{tr}[(N+1)^2\rho]$, the uniform moment estimates of Section 80 give expected squared difference norms $O(S_2/L)$ and bounded expected squares of undifferenced norms. Cauchy–Schwarz in the overlap drift gives an $O(\sqrt{S_2/L})$ loss at fixed first-moment energy bound. As in Section 80, taking the amplitude distance and then the trace-norm output comparison bounds the full path-instrument error by $O((S_2/L)^{1/4})$ at that energy bound. This is uniform over larger cutoffs and reference-extended inputs.

For a mean-energy ball of fixed finite radius $E$, first project the input to total excitation at most $M\ll L$. This costs $O_E(M^{-1/2})$ and produces a normalized state with second moment $O_E(M+1)$. The resulting error bound to the infinite-cutoff limit is
$$
O_E\!\left(M^{-1/2}+\bigl((M+1)/L\bigr)^{1/4}\right).
$$
Choosing $M$ of order $L^{1/3}$ gives the explicit sufficient rate $O_E(L^{-1/6})$. The constants can depend on horizon, probe and feedback bounds, and covariance.

For inputs with an exponential number moment one also obtains exponential convergence in $L$. To see the uniform moment control, use the time-dependent weight $e^{\theta(t)N}$, with $\theta(t)=\theta_0 e^{-Kt}$ and $\theta_0>0$ fixed. The ladder terms of the cutoff generators have form upper bound $C\theta(t)(N+1)e^{\theta(t)N}$ for $0<\theta(t)\le\theta_0$. For jumps this follows by the adjacent weight ratio $e^{\pm\theta}$ and linear rates. For the linear Hamiltonian commutator and the diffusive double commutators, neighboring weights differ by $O(\theta)e^{\theta n}$ up to bounded shift factors. Each term shifts at most two levels and has remaining coefficient at most order $n+1$; weighted Cauchy–Schwarz across those levels gives the stated form bound, also at the truncated edge. The derivative of the weight is $-K\theta(t)N e^{\theta(t)N}$. Taking $K$ large enough cancels the term linear in $N$, leaving a scalar Gronwall bound on the expected weight uniform over cutoffs. The tail expectation of $(N+1)\mathbf1_{\{N\ge L-1\}}$ therefore decays exponentially at every time through $T$. Substitution into the same overlap comparison, with initial compression if needed, gives exponential full-instrument convergence for inputs with a uniformly bounded exponential moment. These are upper error bounds; no optimality claim is made for either rate.

## 82. Unitary convergence does not force Bell-jump path convergence

[PR #16](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/16) identifies a separate step between convergence of repeated-interaction unitaries and convergence of their configuration processes. A two-state example shows that even uniform convergence of the propagators cannot supply that step on its own. It uses the [minimal Bell rates](https://arxiv.org/abs/quant-ph/0303056), whose directed flux is the positive part of the signed quantum current.

Take $\hbar=1$, initial vector $(1,1)/\sqrt2$, and $H_h(t)=\omega(-1)^{\lfloor t/h\rfloor}\sigma_y$ for $\omega>0$. The signed rotation angle from zero is $\theta_h(t)=\omega\int_0^t(-1)^{\lfloor u/h\rfloor}du$, with $0\le\theta_h(t)\le\omega h$. All propagators converge uniformly to the identity since this Hamiltonian commutes with itself at distinct times and the angle on every interval is $O(h)$. The two Born populations are $(1\mp\sin(2\theta_h))/2$ and converge uniformly to $1/2$. The signed current into state one is
$$
J_h(t)=\omega(-1)^{\lfloor t/h\rfloor}\cos(2\theta_h(t)).
$$
The minimal jump rate $0\to1$ is $[J_h]_+/p_0$, and the reverse rate is $[-J_h]_+/p_1$. Their magnitudes on their respective active half-periods are $2\omega+O(h)$, uniformly on bounded horizons. For the zero Hamiltonian supplied by the limiting propagator, both minimal rates vanish.

In the oscillating models the conditional probability of no jump through $T$, for either initial configuration, tends to $e^{-\omega T}$ by integrating its active exit rate. Therefore the probability of any jump stays positive and differs from the limiting Hamiltonian's process, even though the populations and propagators converge. In fact on a pair of consecutive half-periods the transition matrix is $I+2h Q+O(h^2)$, with $Q$ the symmetric generator of rate $\omega$, by multiplying the two one-direction transition matrices. Thus finite-dimensional distributions converge to the symmetric jump process, not to the static process. Uniformly bounded intensities give tightness of the finite-state paths by controlling the probability of a jump in a short interval after a stopping time. Even convergence to the symmetric process is not in exact-timestamp TV: a first jump occurring in a prohibited half-period has probability zero in the oscillatory model, while its probability under the symmetric limit tends to $(1-e^{-\omega T})/2$ over these tests. The oscillatory signed current cancels over a full period, but its directed positive flux does not.

There is a simple sufficient condition in the finite-configuration case. Suppose the occupations converge uniformly, all occupied configurations have a common positive probability floor, and the directed signed currents converge in $L^1(dt)$ to those of the target process. Taking positive parts is Lipschitz, and division by the bounded-below occupations gives $L^1$ convergence of every minimal rate. Couple processes with common marked Poisson candidates, thinning by their respective rates; an integrable shared intensity envelope can be used for each directed pair. Before the first mismatch they occupy the same configuration. The probability of a mismatched acceptance is at most the sum over pairs of the integrated rate differences. Together with convergence of the initial configurations this gives full path TV convergence with exact jump times. This is a sufficient current condition, not a claim that it follows from the Attal–Pautrat unitary limit or holds for continuum configuration spaces with nodes. The counterexample identifies positive current control as an extra step in that bridge.

## 83. Bell-current convergence without a uniform occupation floor

The sufficient condition in Section 82 can be sharpened to allow nodes. Work on a fixed finite or countable configuration space. Assume the approximants and target are already defined as nonexplosive equivariant jump processes with the usual Poisson-clock construction. For a directed pair $i\to j$, write $a_n(t)=[J_{n,ji}(t)]_+$, $a(t)=[J_{ji}(t)]_+$ and $p_n(t),p(t)$ for the occupation probabilities at the source $i$. Thus the minimal rates are $q_n=a_n/p_n$, $q=a/p$ when their denominators are positive. Set the rate to zero at zero occupation and assume the outgoing flux there vanishes, as it does for the configuration currents considered here. Suppose
$$
\sum_{i,j}\int_0^T |a_n-a|\,dt\ \longrightarrow 0,\qquad
\sum_{i,j}\int_0^T a\,dt<\infty,
$$
and that the approximating occupations converge to the target occupations in measure in time for each state. Also assume convergence in TV of the initial configuration laws.

Couple the processes by common Poisson marks with intensity $dt\,dz$ for each directed pair, accepting marks below the rate at the occupied source. Stop the comparison at the first differing acceptance. The probability that the two processes still agree at a time and occupy $i$ is bounded by $\min(p_n,p)$. The compensator bound for first mismatch therefore uses $\min(p_n,p)|q_n-q|$, rather than the bare rate difference that may diverge near a node. Pointwise,
$$
\min(p_n,p)|q_n-q|
\le |a_n-a|+a\,\min\{1,|p_n-p|/p\},
$$
with the last term zero when $p=0$. For positive occupations this follows by multiplying the rate difference by the smaller occupation, then adding and subtracting $a$ times the same occupation ratio. When either occupation vanishes the coupled-left term is zero. The integral of the second term tends to zero: on $\{p>0\}$ its ratio tends to zero in measure and is bounded by one, and the target flux is integrable. In the countable case summability of the target flux permits truncating the pair sum before taking the limit. Hence the probability that the paths ever differ tends to zero, which proves exact-timestamp path TV convergence. This argument only uses well-defined nonexplosive processes; it does not prove their existence at nodes.

There is a converse when the total jump counts are uniformly integrable. The finite measure of expected marked jump counts on time and directed-pair space has density $a_n$ with respect to time times counting measure. Test such a measure by any bounded measurable function of a jump time and directed pair and sum the test over a sample path. Truncating the sum to paths with at most $K$ jumps gives a bounded path functional, so its expectation difference goes to zero uniformly over tests of absolute value at most one if the path laws converge in TV. The omitted tails vanish uniformly as $K\to\infty$ by uniform integrability of counts, including the target. Therefore the flux measures converge in total variation, which is exactly the summed $L^1$ condition on their densities. Occupations converge as well by taking path marginals. Thus under the stated existence and count conditions, directed flux convergence is both a sufficient and a necessary operational criterion for exact-timestamp path convergence. It avoids division by small Born weights in the convergence estimate, while still requiring control of the fluxes themselves.

## 84. Constructing the countable Bell process through occupation zeros

The existence premise in Section 83 can itself be checked from an integrable flux on a countable configuration space. The argument below is a flux-level formulation of the minimal-process comparison and node-avoidance mechanism in [Georgii and Tumulka's global existence proof](https://arxiv.org/abs/math/0312294). Suppose the probabilities $p_i(t)$ are absolutely continuous, sum to one at every time, and satisfy the balance equation
$$
\dot p_i(t)=\sum_j a_{ji}(t)-\sum_j a_{ij}(t),
$$
where $a_{ij}\ge0$ is the directed flux from $i$ to $j$. Assume zero outgoing flux on $\{p_i=0\}$ and $\sum_{i,j}\int_0^T a_{ij}(t)\,dt<\infty$. Incoming flux into a node is also zero almost everywhere there, since $\dot p_i=0$ almost everywhere on the zero set of a nonnegative absolutely continuous function and the balance equation holds there. The intended rates are $q_{ij}=a_{ij}/p_i$ when $p_i>0$, and zero otherwise.

Write $q_i=\sum_j q_{ij}$ for the total exit rate. Within a component of $\{p_i>0\}$ the rate is locally integrable. If that component ends at a node at time $b$, then for $u<v<b$ in the component the inequality $\dot p_i\ge-q_i p_i$ gives
$$
\int_u^v q_i(t)\,dt\ge\log\frac{p_i(u)}{p_i(v)}.
$$
As $v\uparrow b$, the right side diverges. Thus survival in that state until its next node has probability zero. The same balance equation, integrated with the survival factor $D_i(u,t)=\exp(-\int_u^t q_i)$, gives
$$
p_i(t)=p_i(0)D_i(0,t)+\int_0^t D_i(u,t)\sum_j a_{ji}(u)\,du.
$$
To see this across zeros, integrate first within the positive component containing $t$ and then let the left endpoint approach its beginning. If the component starts at a node, its boundary term vanishes because the occupation tends to zero. Earlier incoming terms have zero survival across an intervening node. If $p_i(t)=0$, all nonzero contributions likewise have zero survival. Integrating from time zero handles the component that contains a positive initial occupation.

Construct the minimal jump process by successive waiting times with these hazards, allowing provisionally for killing at a node or explosion. Its mass with no jumps is the first term on the right. Its occupation after at most $k$ jumps is obtained by iterating the incoming survival term with the lower-order occupation times $q_{ji}$ in place of $a_{ji}$. Positivity and the displayed equation bound each of these partial occupations by $p_i(t)$. Taking their increasing limit gives the occupation of the provisional process, still bounded by $p_i(t)$. Its expected number of jumps before any killing or explosion is bounded by
$$
\int_0^T\sum_i p_i(t)q_i(t)\,dt
=\sum_{i,j}\int_0^T a_{ij}(t)\,dt.
$$
Thus there is no explosion with positive probability. A transition into a node has probability zero because its incoming flux is zero there almost everywhere, and waiting into a node has already been excluded by the diverging hazard. The process consequently has mass one, and the comparison with the normalized $p_i$ forces equality of its marginal occupations. The successive holding-time construction fixes its law for the given rates and initial distribution.

This gives an explicit existence check to pair with Section 83 on a common countable configuration space. In the Bell application the balance equation and fluxes must still come from the Hamiltonian and configuration projections. The argument does not derive integrability of those fluxes in a field limit or turn unitarily convergent repeated-interaction models into flux-convergent ones.

## 85. Exact Bell timestamps in a one-excitation repeated interaction

The within-cell current is visible in a standard fresh-ancilla model, even without an oscillating Hamiltonian sign. This calculation addresses the kind of bridge raised in PR #16 alongside [Attal and Pautrat's unitary repeated-interaction limit](https://arxiv.org/abs/math-ph/0311002). Start with one excitation in a two-level system and a chain of vacuum two-level ancillas. On each cell of length $h$ use a number-conserving rotation that couples only the system excitation and the current ancilla's excitation. With the natural configuration projection onto the location of the excitation, at elapsed time $u$ in a cell the two amplitudes on its live edge are proportional to $(\cos\theta(u),\sin\theta(u))$. Earlier ancillas no longer interact. If $\theta$ is nondecreasing from zero to a value below $\pi/2$, the signed current is nonnegative toward the fresh ancilla, and the minimal Bell exit rate from the system is
$$
q_h(u)=2\dot\theta(u)\tan\theta(u).
$$
Once the excitation jumps to that ancilla it cannot move again in the minimal process: the reverse current is zero and later couplings act only on the system and new ancillas. Conditional on entering a cell with the excitation still in the system, its survival probability up to age $u$ is $\cos^2\theta(u)$.

For the constant exchange Hamiltonian $\theta(u)=\sqrt{\gamma/h}\,u$, take $h$ small enough that the angle stays below $\pi/2$. For $t=jh+u$ the first-jump density is
$$
f_h(t)=\bigl(\cos^2\sqrt{\gamma h}\bigr)^j
       \sqrt{\gamma/h}\,\sin(2\sqrt{\gamma/h}\,u).
$$
The survival functions converge uniformly on bounded horizons to $e^{-\gamma t}$, and the system's cell-end channels have the corresponding amplitude-damping limit. But the density inside a cell satisfies
$$
f_h(t)=\gamma e^{-\gamma t}\frac{2u}{h}+O(h)
$$
uniformly on bounded horizons. The profile $2u/h$ has mean one, giving the exponential weak limit, while its absolute difference from one has cell average $1/2$. Integrating over the cells and including the no-jump atom gives the exact asymptotic distance
$$
\lim_{h\downarrow0}\operatorname{TV}\bigl(
\text{observed jump time through }T,\,
\text{rate-}\gamma\text{ exponential jump through }T
\bigr)=\frac14(1-e^{-\gamma T}).
$$
Here a sample with no jump through $T$ is a separate outcome. If instead the readout records only the ancilla index, hence the cell of emission, the laws do converge in TV: the integrated first-jump probabilities agree with the exponential cell masses up to a vanishing total error. The physical first-jump timestamp and the recorded exit-cell index are different resolutions of the selection record.

A pulse profile can remove the timing discrepancy. Take
$$
\theta(u)=\arccos(e^{-\gamma u/2})
$$
in each cell. The endpoint system channel now equals the amplitude-damping channel at duration $h$, and the Bell survival within the cell is exactly $e^{-\gamma u}$. The reported first-jump law is then exactly the exponential law through every horizon, for any mesh size. The coupling $\dot\theta(u)$ has an integrable $u^{-1/2}$ onset singularity, so this is not the constant Hamiltonian scaling above. The example supplies a concrete within-interaction current condition for exact-timestamp convergence in one model. It does not establish configuration-process convergence for general bosonic baths or general repeated-interaction dilations.

## 86. Repeated marked transitions from pulse-shaped collisions

The emission example in Section 85 extends to a finite network of repeatedly jumping configurations. Let $i$ be a system basis state, let $q_{ia}$ be finitely many nonnegative marked rates, and let $f(i,a)$ be the destination under mark $a$. Put $\lambda_i=\sum_a q_{ia}$ and assume $\lambda_i\le\Lambda$. Use fresh ancillas with a vacuum flag and separate labels $(i,a)$ for source and mark. In a cell of duration $h$, use a direct sum of rotations. For each $i$ with $\lambda_i>0$, rotate $|i,0\rangle$ toward the vector
$$
|v_i\rangle=\sum_a\sqrt{q_{ia}/\lambda_i}\,|f(i,a),(i,a)\rangle
$$
through angle $\theta_i(u)=\arccos(e^{-\lambda_i u/2})$ at cell age $u$. For $\lambda_i=0$, use the identity. The blocks are orthogonal because their exited flags contain the source label. Each label is frozen after its interaction cell.

In the configuration basis of system and flags, within a given previous flag history the current on the edge from $|i,0\rangle$ to $|f(i,a),(i,a)\rangle$ is the common positive rotation current multiplied by $q_{ia}/\lambda_i$. There is no Hamiltonian edge between distinct exited configurations. Dividing this directed current by the vacuum-source occupation gives the minimal marked rate $q_{ia}$ while the configuration is still in the vacuum branch. This uses the same hazard identity as Section 85. Once any transition occurs, all reverse minimal rates vanish and that configuration stays put until the next fresh ancilla. Thus while eligible the Bell process implements the intended rates exactly; the only restriction is a dead time for the remainder of a cell after its first event.

Couple to the intended continuous-time marked Markov chain using common candidate times at rate $\Lambda$ and common mark choices. Before any discrepancy the processes use the same rate at an eligible configuration. They can diverge only if the target accepts a second event in a single cell. The probability of two or more candidate times in one cell is at most $(\Lambda h)^2/2$. Summing over the cells gives an $O(T\Lambda^2h)$ upper bound on TV of the complete marked configuration paths with exact event times. This compares the system configuration and the marked event record, not the full ancillary configuration in Hilbert spaces of increasing size. The same coupling includes marked self-transitions if those are counted as events through the change of the ancilla label.

The cell-end vacuum operator is $K_0=e^{-hR/2}$ with $R=\sum_i\lambda_i|i\rangle\langle i|$. The accepted Kraus operator for $(i,a)$ is $\sqrt{(q_{ia}/\lambda_i)(1-e^{-\lambda_i h})}\,|f(i,a)\rangle\langle i|$ when $\lambda_i>0$. These endpoint maps approach the Lindblad generator for the rank-one jumps $\sqrt{q_{ia}}|f(i,a)\rangle\langle i|$. The path comparison above uses the explicit within-cell current rather than inferring timestamps from that generator limit. The ancillary labels can be read and copied after their cell. The exact mathematical Bell jump instant is finer than those labels and is not automatically a readable physical mark. Overlapping decay branches without source flags, coherent transitions between the vacuum sources, and field configuration limits with an infinite mark space remain outside this construction.

## 87. Coherent collision marks and the cost of revealing a finer time

In the collision model of Section 86, the source label can be erased from the ancillary flag without changing the Bell configuration rates if each mark's destination map is injective on its active sources. Concretely, for fixed $a$, require that $f(i,a)$ differ for distinct $i$ with $q_{ia}>0$. Replace $|f(i,a),(i,a)\rangle$ by $|f(i,a),a\rangle$. The rotation blocks remain orthogonal, because destinations with the same mark are distinct and destinations with different marks have orthogonal ancilla flags. Each active edge still has the same current, with no competing source amplitude at its destination. The exact-timestamp Bell path comparison of Section 86 therefore still holds.

The cell-end quantum instrument now has **one coherent Kraus operator per accepted mark**,
$$
K_a(h)=\sum_{i:q_{ia}>0}\sqrt{q_{ia}\,A_i(h)}\,|f(i,a)\rangle\langle i|,
\qquad A_i(h)=\int_0^h e^{-\lambda_i u}\,du.
$$
Unlike using separate source flags, this preserves coherences between sources that produce the same mark. Its limiting jump operator is the coherent weighted partial permutation $L_a=\sum_i\sqrt{q_{ia}}|f(i,a)\rangle\langle i|$, since $K_a(h)/\sqrt h\to L_a$. Injectivity gives $\sum_a L_a^*L_a=\sum_i\lambda_i|i\rangle\langle i|$, so the no-mark maps and total channel have the expected Lindblad first-order expansion. For example, a mark of constant rate that flips a qubit can be produced by a single coherent ancilla mark; reading it need not reveal the earlier basis state.

For a given accepted mark $a$, the Bell timestamp within a cell, conditioned on source $i$, has density $e^{-\lambda_i u}/A_i(h)$ on $[0,h]$. If two active sources have different total rates $\lambda_i$, those densities differ. But the instrument for the single mark $a$ has rank-one Choi matrix. By Section 64, any CP time refinement that preserves it when time is discarded must give a conditional time law independent of the input source. Consequently the Bell timestamp cannot be added as an exact passive reader of this coherent mark instrument when the two source rates differ. If the rates are equal on the mark's active sources, one can append a common random timestamp with the conditional Bell time **law**. Matching that law alone does not establish a reader of the actual hidden trajectory time.

There is a compatible time-resolved replacement if one accepts a small change to the cell-end instrument. Use the density of Kraus operators $F_a(u)=L_a e^{-uR/2}$ for $0\le u\le h$, with no further propagation after the first click in that cell and with the same no-click operator. This is a normalized instrument and reproduces the Bell time law on each source. Discarding time multiplies the marked cross term between sources $i,i'$ by the affinity of the two truncated exponential time densities, relative to its coefficient under $K_a(h)$. That affinity is strictly below one for unequal rates. But the two normalized square-root densities, in the rescaled coordinate $u/h$, differ in $L^2$ by $O(h|\lambda_i-\lambda_{i'}|)$ at fixed bounded rates. Thus the affinity deficit is $O(h^2)$, and the corresponding mark-map change is $O(h^3)$ because the mark coefficient is already $O(h)$. This supplies a controlled approximation of the coarse instrument while making the finer time an explicit output. It distinguishes exact convergence of a hidden Bell time law from exact physical readability of the same time at finite mesh.

## 88. Interfering sources create Bell excursions absent from readable collision marks

Injectivity of the destination map in Section 87 is a genuine restriction. Consider system configurations $0,1,d$, with $d$ a stable sink. In each fresh ancilla cell, rotate only the bright vector $|b\rangle=(|0\rangle+|1\rangle)/\sqrt2$ with vacuum flag into $|d,a\rangle$, where $a$ is one shared emission mark. Leave the dark vector and the sink vacuum state fixed. Use the pulse $\theta(u)=\arccos(e^{-\gamma u/2})$ from Section 85. At cell boundaries this is exactly the amplitude-damping channel from the bright state to the sink with jump operator $\sqrt\gamma|d\rangle\langle b|$. The configuration basis for the Bell calculation is still $0,1,d$ times the ancilla flag basis, not the bright and dark basis.

Start in $(2|0\rangle-|1\rangle)/\sqrt5$, and abbreviate the initial bright amplitude by $b_0=1/\sqrt{10}$. Along the component with all previous ancillas in vacuum, the source-one amplitude at absolute time $t=jh+u$ is
$$
\psi_1(t)=\frac{e^{-\gamma t/2}-3}{2\sqrt5}.
$$
The amplitude in the current emitted mode is $b_0e^{-\gamma jh/2}\sin\theta(u)$. The source-zero amplitude is positive and the source-one amplitude is negative everywhere. Thus there is positive current from source zero into the emitted mode and positive current from that mode **back to source one**. Using $\dot\theta(u)\sin\theta(u)=\gamma e^{-\gamma u/2}/2$, the latter directed current is
$$
a_{\mathrm{return}}(t)=-\gamma e^{-\gamma t/2}\frac{b_0}{\sqrt2}\psi_1(t)
=\frac{\gamma}{20}\left(3e^{-\gamma t/2}-e^{-\gamma t}\right).
$$
It is independent of the mesh. It is a probability flux, not the rate conditioned on being in the sparsely occupied emitted mode.

Every minimal Bell path has at most one such return. Once it reaches source one with all ancillas in vacuum, it has no outgoing current, and once a cell ends with an emitted flag the system is in the stable sink. Equivariance and the minimal flux rule give the probability of a return through $T$ as
$$
\frac{6(1-e^{-\gamma T/2})-(1-e^{-\gamma T})}{20}>0.
$$
Each return completes an excursion into and out of the emitted configuration within one cell, of duration at most $h$. The ancilla at the end of that cell is vacuum on this history, so no emitted flag is left for a passive reader. By contrast the cell-end emission probability through time $T$ is $b_0^2(1-e^{-\gamma T})$ when $T$ is a readout boundary, exactly the probability of a bright-state decay in the usual marked amplitude-damping instrument.

Thus the frozen cell record gives the expected readable emission law while a positive probability of additional microscopic jumps survives every refinement. If the comparison path law records emitted-mode entrances and returns, its TV distance from a law with only accepted decays and no returns is bounded below by the displayed probability. The difference arises from opposite signs of the contributions of the two source amplitudes to one destination; taking the positive part before summing keeps a return flux that is absent from the net bright-state current. Coarse emission convergence and even exact cell-end quantum channels therefore do not establish R1 for those finer Bell events. This example leaves open what extra accessible record or altered configuration basis would be justified in a particular physical selector.

## 89. A well-defined cell-boundary process despite non-tight Bell paths

The interfering-source example of Section 88 has two different path limits depending on the observable and the timing convention. Sample the system configuration at cell boundaries, using the same basis $0,1,d$. Once a sample is in $1$ or in the stable sink $d$, it remains there. On a boundary $t$, the probability of being still in configuration zero is exactly
$$
p_0(t)=\frac{(3+e^{-\gamma t/2})^2}{20}.
$$
The flux of completed returns into one is $a_{\rm return}(t)$ from Section 88, and its integrated value over a cell is the probability of a cell-boundary transition $0\to1$ in that cell, without conditioning on staying at zero. The net committed emission probability over a cell is the integral of $a_{\rm emit}(t)=\gamma e^{-\gamma t}/10$. These are the only two departures from zero at the boundary, and $-p'_0=a_{\rm return}+a_{\rm emit}$.

Consequently the sampled system configurations agree exactly with the corresponding samples of a time-inhomogeneous three-state chain, initialized with probabilities $(4/5,1/5,0)$ and rates
$$
q_{01}(t)=a_{\rm return}(t)/p_0(t),\qquad
q_{0d}(t)=a_{\rm emit}(t)/p_0(t),
$$
with one and $d$ absorbing. The chain's integrated cause-specific probabilities agree cell by cell, since each path has at most one departure from zero in the sampled experiment. Holding the sampled values constant between cells gives weak convergence to that chain in the usual Skorokhod $J_1$ topology: couple the samples using the chain itself, so any genuine single jump is only delayed to the next cell endpoint. The coarse $0\to1$ transition represents a failed emission in the hidden path. It is not part of the frozen ancilla emission record.

The unsampled Bell path of the system configuration is not even tight in that topology as the mesh shrinks. On a return it makes successive transitions $0\to d\to1$ within one cell. Each visit to $d$ lasts positive time almost surely, and that duration is at most $h$. The return probability over any fixed interior time interval is the positive integral of $a_{\rm return}$ over that interval, independent of mesh. On that event there are three distinct consecutive values in a time window tending to zero. For a finite state space with the discrete metric, the $J_1$ tightness oscillation criterion fails: a partition with minimum spacing larger than this window cannot isolate both jumps, so one partition interval still contains a full state change. The lower bound on the probability of such a window stays positive as the mesh tends to zero. Even ignoring the exact timestamps and asking only for weak $J_1$ path convergence therefore gives a different answer for full Bell trajectories than for the cell-boundary observations.

If the only reported mark is the frozen emitted ancilla, the returns are not observed and the reported emission law still converges as in Section 88. The three statements concern the unconditional Bell paths, the hidden system configuration sampled at boundaries, and the actual ancillary emission record. Observing the system's basis by inserting quantum measurements at each cut would be a different intervention and is not used in this comparison.

## 90. An inside-cell ancilla read changes the continuum decay law

The ancilla flag in Sections 85 and 88 is frozen only after its interaction cell. Suppose a reader instead measures that flag sharply at relative age $\alpha h$ in every cell, with $0<\alpha<1$, copies the outcome, and leaves the prescribed interaction running through the cell end. Compare the final emitted ancilla record when the extra copy is ignored. The physical measurement dephases the active vacuum and emitted components before the second part of the rotation, even when the copied outcome is never used.

For an initially occupied bright state in a cell, write $\theta_1=\theta(\alpha h)$ and $\theta_2=\theta(h)-\theta(\alpha h)$ with the pulse of Section 85. Without the inside-cell read the end-emission probability is $\sin^2(\theta_1+\theta_2)=1-e^{-\gamma h}$. With the read it is
$$
p_{\rm read}(h)
=\sin^2\theta_1\cos^2\theta_2+\cos^2\theta_1\sin^2\theta_2
=\gamma h[\alpha+(1-\sqrt\alpha)^2]+O(h^2).
$$
The original interference between the two amplitudes is gone. Thus repeated reads change the limiting bright-state decay rate from $\gamma$ to $\gamma[\alpha+(1-\sqrt\alpha)^2]$, strictly smaller at every fixed interior $\alpha$. For example, a midpoint read gives rate $(2-\sqrt2)\gamma$. To see the repeated-cell result directly, the bright population surviving a cell is multiplied by $1-p_{\rm read}(h)$ and the stable sink never returns. The dark sector makes no contribution to the bright population or the decay probability. Starting with the superposition of Section 88 simply multiplies the eventual decay probability by its initial bright population. This gives a positive difference in the probability of at least one final recorded emission on any fixed positive horizon.

Sparse inside-cell checks have the opposite limitation. For one checked cell the coarse quantum instrument, with the extra result discarded, differs in diamond norm by $O(h)$ from the unmeasured-cell instrument. In the no-emission branch the amplitude change is of order $\sin\theta_1\sin\theta_2=O(h)$ and the extra Kraus term is also that small in amplitude. In the emission branches the CP maps themselves are of order $h$. The dark and already stable sectors are untouched. Contractive composition then bounds the total coarse instrument disturbance on $m_h$ checked cells by $O(m_hh)$. Meanwhile the probability of a nonvacuum inside-cell check is at most $\sin^2\theta_1=O(h)$ on any input state at a fresh cell, so the probability of any such positive check also vanishes if $m_hh\to0$. This bound concerns the inserted sharp checks and their observed outcomes. It does not identify their sample paths with the original unmeasured Bell paths.

Thus checking every cell can reveal more transient ancilla occupation but changes the continuum experiment, while a vanishing-density set of checks is asymptotically passive and almost never sees an occupation. This is a concrete R2 obstruction for this natural read operation inside the interaction. It does not exclude a different nondemolition monitor with another coupling or a different record granularity.

## 91. Weak inside-cell readers still obey an information–disturbance bound

Replace the sharp flag read in Section 90 by a weaker controlled interaction with a fresh meter. In cell $j$, at a fixed relative age $0<\alpha<1$, leave the two ancilla flag values in place and correlate them with unit meter vectors $e_{0j},e_{1j}$. Denote their overlap, in the convention for the corresponding vacuum–emitted coherence, by $c_j$. The meter states and the local meter POVM may depend on the cell but are prescribed in advance. The rest of the exchange pulse is unchanged, and no feedback is applied from the extra readouts. Purifying a mixed fresh meter allows the same argument with pure vectors, even if some purifying degrees of freedom are inaccessible to the reader.

Write $\theta_1=\theta(\alpha h)$ and $\theta_2=\theta(h)-\theta(\alpha h)$. On bright input, the probability of a frozen emission in cell $j$ is
$$
p_j=\sin^2\theta_1\cos^2\theta_2+\cos^2\theta_1\sin^2\theta_2
 +2\operatorname{Re}c_j\,\sin\theta_1\cos\theta_1\sin\theta_2\cos\theta_2.
$$
With no reader it is $p_*=1-e^{-\gamma h}$. Their difference is $b_h(1-\operatorname{Re}c_j)$, with $b_h/h\to2\gamma\sqrt\alpha(1-\sqrt\alpha)>0$. Hence on an initially bright state the probability of no frozen emission through $n$ whole cells is $\prod_j(1-p_j)$, instead of $(1-p_*)^n$. At a fixed positive horizon $T=nh$, expanding the product of the ratios with nonnegative increments gives
$$
\Pr_{\rm read}(\text{no emission})-\Pr_{\rm original}(\text{no emission})
\ \ge\ e^{-\gamma T}\frac{b_h}{1-p_*}
       \sum_j(1-\operatorname{Re}c_j).
$$
This bright-state control shows that asymptotic preservation of the published emission law forces $\sum_j h(1-\operatorname{Re}c_j)\to0$.

Let $Q_{0j},Q_{1j}$ be the outcome laws of the added meter conditioned on its two possible flags. Their TV distance $d_j$ is at most $\sqrt{1-|c_j|^2}\le\sqrt{2(1-\operatorname{Re}c_j)}$, by pure-state trace distance and contractivity under the meter measurement. Conditional on any previous added readouts, the current cell launches a fresh vacuum ancilla. Its emitted occupation at the inside-cell read is at most $\sin^2\theta_1=O(h)$, regardless of the conditioned system state. Tracing the flag gives a mixture of $Q_{0j}$ and $Q_{1j}$ with that occupation as the second weight. Thus the conditional law of the added readout differs from its vacuum baseline by at most $O(h)d_j$. By chaining these conditional comparisons, the law of the entire side transcript is within $O(\sum_j h d_j)$ of the product of vacuum baselines. Cauchy–Schwarz and the preceding bright-state test bound this by a constant times the square root of the emission-law disturbance, at fixed $T$ and $\alpha$.

Accordingly, within this class of weak flag meters, weakening or varying the read strength cannot retain a detectable side transcript while removing the disturbance on the bright-state control. Background meter outcomes may still occur; the bound is on the information in their marginal transcript relative to the vacuum baseline. It is not a bound on information obtainable by later pooling with every other quantum output, and it does not rule out redesigned couplings, feedback compensation, or a different choice of what is read.

## 92. No compatible CP reader can reveal the hidden returns of the original collision

The obstruction for the particular inside-cell readers in Sections 90–91 can be made independent of the reader design, provided preservation means preservation of the **complete** cell-end instrument. Fix the interfering-source collision model of Section 88 through a reporting boundary $T>0$, and retain its ordinary frozen emission record and final system state. The no-emission branch is a one-Kraus map. Its operator is the identity on the dark state and stable sink, and multiplies the bright state by $e^{-\gamma T/2}$. More generally each full sequence of cell-end marks has one Kraus product. Hence Section 64 applies to any extra CP mark that preserves the original instrument upon discarding that mark, including a hypothetical extra mark reporting whether a Bell return occurred.

Compare two initial preparations. The dark state has zero Bell current, no emitted record and no return. For the preparation $(2|0\rangle-|1\rangle)/\sqrt5$ of Section 88, the probability of no emitted mark is
$$
q=\frac{9+e^{-\gamma T}}{10},
$$
and the probability of a Bell return accompanied by that no-emission record is
$$
b=\frac{6(1-e^{-\gamma T/2})-(1-e^{-\gamma T})}{20}>0.
$$
A return always ends at source one, which has no outgoing minimal current in this experiment, so all returns are included in the no-emission branch. These are statements about the unmodified Bell process.

If a compatible CP reader declares “return” with probability $p$ conditional on the no-emission record, rank-one refinement forces that $p$ to be the same for both preparations. Its joint probabilities for “return and no emission” are then $p$ and $qp$. The target probabilities are zero and $b$. For every $p\in[0,1]$, the larger of the two absolute probability errors is at least $b/(1+q)$, attained by balancing $p$ against $b-qp$. Thus no exactly compatible reader reproduces the two statistics, even one allowed arbitrary terminal quantum operations, joint access to the apparatus, and external randomness. This does not require restricting the reader to weak or sharp mid-cell flag monitors.

The obstruction is also stable. If the reader after its extra outcome is discarded differs by at most $\delta$ in normalized Choi trace-norm variation from the original cell-end instrument, Section 64 compares its marked predictions with a stochastic refinement of the original to error at most $2D(\sqrt{\delta}+\delta)$ on any normalized input, where $D$ is the fixed input quantum dimension. If the joint-probability error relative to the two unmodified Bell histories is at most $\varepsilon$, it follows that
$$
\varepsilon+2D(\sqrt{\delta}+\delta)\ \ge\ \frac b{1+q}.
$$
The constants $b,q$ depend on $T$ and $\gamma$, not on the mesh. In particular, making both the read error and the coarse instrument disturbance vanish is impossible even along finer meshes. This is a failure of exact R1/R2 compatibility for the **original hidden return assignment** and the specified quantum instrument. A redesigned dilation can supply different exact marks, and preserving only final emission probabilities would be a weaker requirement than the CP-instrument preservation used here.

## 93. When coarse configuration labels preserve minimal Bell dynamics

Group fine configurations into a partition of coarse blocks. For distinct blocks $B,C$, let
$$
A_{B C}(t)=\sum_{i\in B,\ j\in C}[J_{ji}(t)]_+
$$
be the directed probability flux of the projected fine process. Assume the relevant fluxes are integrable. Applying Bell's minimal-rate rule **after** grouping instead uses the block current $\sum_{i\in B,j\in C}J_{ji}=A_{BC}-A_{CB}$, so its directed flux is $[A_{BC}-A_{CB}]_+$. The excess in each direction of the projected process over the block-minimal one is precisely $\min(A_{BC},A_{CB})$. This follows directly from antisymmetry of the fine current and is positive whenever there is simultaneous opposing cross-block current. In particular, equality of occupation probabilities or signed block current does not establish equality of the two path laws: the expected number of directed block crossings is already different.

Absence of cancellation is necessary but does not by itself make the projected configuration Markov. The conditional coarse intensity from a block $B$ into $C$ is
$$
\mathbb E\!\left[\left.\sum_{j\in C}q_{ij}(t)\ \right|\ 
\text{past coarse path},\ i_t\in B\right],
$$
where $i=i_{t-}$ is the actual fine state. Its value can depend on the observed entrance history even at a fixed time and in the same block. A sufficient extra condition is strong lumpability: for every pair of blocks the sum of outgoing rates into the target block is constant across the possible source states within the source block, at each time. Then the projected path is a Markov chain with these sums as rates. If there is also no opposing cross-block flux, these rates equal the minimal block rates on positive-occupation blocks, since averaging the common sum against the fine occupations gives $A_{BC}$.

The two conditions are independent. For a no-cancellation example, use four fine states $a,b,c,d$ with only the jumps $c\to a$, $a\to d$, and $b\to d$ of rates $1,2,3$, respectively, and a full-support initial law. Group $\{a,b\}$ into one block and leave the other states separate. Seeing entrance to the grouped block from $c$ reveals that the fine state is $a$ and fixes the outgoing hazard at two. Seeing that the path started in the grouped block and has not left leaves positive conditional weight on $b$, so the hazard is strictly greater than two. Both histories occur at the same positive times, and all inter-block currents are one-directional. This example can be realized by finite-dimensional Bell dynamics with a time-dependent Hamiltonian: let $p_i(t)$ be the Markov populations, set $\psi_i(t)=\sqrt{p_i(t)}$, and use the off-diagonal entries
$$
H_{ji}(t)=\frac{iJ_{ji}(t)}{2\sqrt{p_i(t)p_j(t)}}
$$
for the antisymmetric signed flows $J_{ji}$ of the chain, with zero diagonal. The Hamiltonian is Hermitian, drives the real vector $\psi$ by the balance equation, and has exactly the stated minimal rates. The full-support populations remain positive on any bounded horizon.

These are conditions on projection of an existing configuration process. They do not assert that reading a coarse quantum pointer performs that mathematical projection without changing the experiment. For the continuum selector, a proposed change of record granularity must account for both retained probability flux and retained predictive history before the coarse record can be identified with a minimal jump law.

## 94. An exact criterion and error bound for coarse Bell path laws

Use the partition and directed fluxes $A_{BC}$ of Section 93. Write $p_B(t)$ for the common coarse occupation and $r_{iC}(t)=\sum_{j\in C}q_{ij}(t)$ for a fine state's total rate into the other block. Distinguish the projected path law $P$ from the block-minimal law $Q$, assumed to exist and be equivariant as in Section 84. Assume both paths are nonexplosive with integrable coarse flux. Set the two time-dependent rate averages on $\{p_B>0\}$ to
$$
\bar r_{BC}=\frac{A_{BC}}{p_B},\qquad
q^*_{BC}=\frac{[A_{BC}-A_{CB}]_+}{p_B}.
$$
Set them to zero at zero occupation. Let $\lambda_{BC}(t,\mathcal H_{t-})$ be the predictable conditional intensity of the projected path given its own coarse history, while it is in $B$. This is the conditional average of $r_{iC}$ given that history, rather than merely its average given the present block.

There is a path-TV bound that separates the two errors:
$$
\operatorname{TV}(P,Q)
\le\sum_{B\ne C}\int_0^T
\left[
\min(A_{BC},A_{CB})
+\mathbb E_P\!\left(\mathbf1_{\{B_{t-}=B\}}|\lambda_{BC}(t,\mathcal H_{t-})-\bar r_{BC}(t)|\right)
\right]dt .
$$
To prove it, start both paths in the same initial block and use shared Poisson marks for each directed pair. The projected path can be realized on its own history filtration with the indicated conditional intensities; the comparison needs the usual well-defined conditional holding-time construction for these rates. Before the first mismatch the two histories agree. The mismatch hazard is therefore bounded by the expected absolute difference of their rates along the projected history. Insert $\bar r_{BC}$ in that difference. The contribution from $\bar r_{BC}-q^*_{BC}$ is the canceled flux, since multiplying by the occupation gives $A_{BC}-[A_{BC}-A_{CB}]_+$. Conditional Jensen also bounds the history term by the directly testable microscopic heterogeneity $\sum_{i\in B}p_i|r_{iC}-\bar r_{BC}|$. Taking counts of both directed pairs in the displayed bound reflects that cancellation removes traffic in both directions.

For equality of the two path laws, cancellation must vanish almost everywhere because the expected directed jump-count measures then agree. In addition $\lambda_{BC}=\bar r_{BC}$ must hold on occupied blocks almost everywhere in the projected path law, by uniqueness of the predictable jump compensator of the common law. These conditions are sufficient by the bound. This is a weaker requirement than equality of all the microscopic outgoing rates: only the average given each actually observed history has to be the same as the current-block average.

There is a quantitative converse for the canceled-flux term when crossing counts have bounded second moments. For one ordered pair let $F=\int_0^T\min(A_{BC},A_{CB})\,dt$ and suppose the expected square of the number of $B\to C$ crossings is at most $K$ under each law. In a maximal path coupling these counts agree whenever the paths agree. Cauchy–Schwarz therefore gives $F\le2\sqrt{K\operatorname{TV}(P,Q)}$. Thus a positive canceled flux bounded away from zero prevents coarse path convergence when those count moments stay bounded, even if the occupation laws match exactly. These comparisons concern pure projection of an existing configuration process without additional quantum probes of the fine state.

## 95. Fast internal mixing gives a Markov limit for exact coarse times

A concrete limit removes the history term of Section 94 without requiring exact equality of microscopic outgoing rates. On a finite fine state space use generators $Q^\varepsilon=\varepsilon^{-1}A+B$, with $A$ block diagonal and each within-block generator $A_B$ irreducible. Here the matrix $B$ is a bounded slow generator. Let $\pi_B$ be the invariant row distribution of $A_B$. The familiar averaged coarse generator has off-diagonal entry
$$
\bar q_{BC}=\sum_{i\in B}\pi_B(i)\sum_{j\in C}B_{ij}
$$
for distinct blocks. This is the setting of [singularly perturbed Markov aggregation](https://www.sciencedirect.com/science/article/pii/S0047259X99918559). In this finite irreducible-block case the following conditional estimate gives $O(\varepsilon)$ total variation convergence of the entire coarse path on a fixed horizon, including exact coarse jump times.

At entry into block $B$, start from whatever fine distribution $\alpha_0$ is implied by the earlier coarse history. At elapsed time $u$ before the next exit, the conditional fine distribution is the normalized surviving row vector $\alpha_u\propto\alpha_0 e^{u(A_B/\varepsilon+B_{BB})}$. Its derivative is
$$
\dot\alpha_u=\varepsilon^{-1}\alpha_u A_B+
\alpha_u B_{BB}-(\alpha_u B_{BB}\mathbf1)\alpha_u .
$$
The second and third terms together have zero mass and uniformly bounded $\ell^1$ norm, since $B$ is fixed. The finite irreducible semigroup contracts zero-mass rows exponentially, with a constant prefactor. Variation of constants then gives
$$
\|\alpha_u-\pi_B\|_1\le C e^{-\kappa u/\varepsilon}+C'\varepsilon
$$
uniformly over entry distributions, histories and blocks. Multiplying by the bounded slow exit rates gives the same bound, up to a constant, for the conditional rate discrepancy from $\bar q_{BC}$.

Each visited block contributes at most $\varepsilon/\kappa$ to the time integral of the decaying entry term. The expected number of block changes is bounded by a constant times $T$ independently of $\varepsilon$, because only the slow generator makes them. Thus the expected integrated discrepancy is $O(\varepsilon)$ at fixed $T$, even with arbitrary initial distribution inside the starting block. The common candidate coupling of Section 94 compares the projected history and the averaged chain up to their first disagreement and proves the claimed TV bound. The two laws use the same initial block distribution. This estimate works on exact continuous times, rather than just on a sampling grid.

For a Bell example, the fast irreducible motion can be a directed cycle within each block, with the slow cross-block edges also chosen so that no fine edge has opposing directions. Starting from full-support probabilities, the time-dependent Hamiltonian construction of Section 93 realizes these finite generators by minimal Bell currents for each fixed $\varepsilon$. If each pair of blocks has at most one slow direction, the averaged coarse chain has no opposing coarse flux and agrees with the minimal process for its resulting block current. If both slow directions persist, averaging removes the history dependence but not the distinction between total crossing traffic and its signed net current. The finite coarse limit also leaves open what a physical reader measures: the fine paths can contain increasing amounts of internal motion even while the projected jump record converges.

## 96. Exact-time Bell convergence for an unbounded oscillator cutoff

A concrete Hamiltonian criterion for the current limit is available for the number basis of one oscillator. Take
$$
H(t)=\omega(t)N+f(t)a^\dagger+\overline{f(t)}a
$$
with bounded deterministic coefficients and real $\omega$. Let the cutoff model replace the ladder coupling by its compression to levels at most $L$, with the normalized projected initial state. The diagonal term can be removed by its time-dependent phase without changing occupations; the remaining coefficients are still bounded multiples of the two one-level shifts. The following estimates apply in that interaction picture, and the currents are invariant under that diagonal basis phase applied to state and Hamiltonian together.

For inputs with bounded second number moment, the estimate in Section 79 specialized to unitary dynamics gives a common second-moment bound for all cutoffs. Compare cutoff $L$ to a larger one using the unitary variation-of-constants identity and the common support embedding. The squared norm of the difference Hamiltonian applied to the larger solution is bounded by $C\langle (N+1)\mathbf1_{\{N\ge L-1\}}\rangle=O(L^{-1})$. The initial projection error tends to zero at least as fast under the same moment bound. Therefore the wavefunctions are Cauchy in uniform Hilbert norm with rate $O(L^{-1/2})$. The argument uses the cutoff-edge bound on the state, rather than operator-norm convergence of the Hamiltonians.

There is a corresponding direct estimate on the signed currents
$$
J_{ji}=2\operatorname{Im}\big(\overline{\psi_j}H_{ji}\psi_i\big).
$$
They vanish off the neighboring edges in the number basis. On edges common to two cutoffs, expand the product difference into a wavefunction difference at one endpoint times the other amplitude. The adjacency coefficients are bounded by $C\sqrt{i+1}$ up to the one-level shift. Cauchy–Schwarz over the neighboring indices bounds the sum of those edge errors by
$$
C\big(\|(N+1)^{1/2}\psi\|+\|(N+1)^{1/2}\psi'\|\big)\|\psi-\psi'\|.
$$
The omitted edges satisfy the same estimate with an endpoint amplitude restricted to levels at least $L-1$ and contribute $O(L^{-1/2})$ under a first-moment bound. Thus the summed time-integrated current error is $O(L^{-1/2})$. The limiting occupations satisfy the balance equation by taking limits in its integrated finite-cutoff form. The finite integrated flux then gives a nonexplosive equivariant limit process by Section 84.

The occupation term of the coupling in Section 83 also has a quantitative estimate at nodes. If $x=|\psi_i|$, $y=|\psi_i'|$, the elementary bound
$$
x\,\min\{1,|y^2-x^2|/x^2\}\le3|x-y|
$$
holds with zero left side at $x=0$, by splitting into $y\le2x$ and $y>2x$. Since the outgoing flux is bounded by $2|H_{ji}||\psi_i||\psi_j|$, the coupled occupation term is bounded after summing neighboring edges by the same weighted Cauchy–Schwarz estimate above. The initial configuration mismatch is also controlled by the wavefunction norm. Consequently, for a bounded second moment the **exact-timestamp Bell path TV error** is $O(L^{-1/2})$, even though there is no uniform occupation floor on the infinite ladder.

One can relax the input bound to a fixed mean number $E$. For that estimate compare an input to its projection onto an intermediate range $M$ using the same current and occupation inequalities at a fixed Hamiltonian cutoff: the path error is $O_E(M^{-1/2})$ by unitary preservation of the wavefunction distance and the uniform first-moment drive bound. The projected input has second moment $O_E(M+1)$; in the unitary cutoff estimate its Hamiltonian tail gives an error $O_E(\sqrt{(M+1)/L})$. Choosing $M$ of order $\sqrt L$ gives $O_E(L^{-1/4})$ on the mean-energy ball. These rates concern the Bell configuration path of the oscillator Hamiltonian, not a claim that its number jumps have an R1 reader in the underlying quantum experiment. They supply a controlled instance of the current convergence required by PR #16 without deriving it for general field interactions.

## 97. A universal Bell-path reader would distinguish preparations of the same density matrix

The exact-time cutoff convergence in Section 96 concerns an underlying configuration law. A stronger obstruction to reading such laws arises already for a qubit if the same quantum reader must work across preparations and has no access to their ensemble labels. Take the fixed Hamiltonian $\omega\sigma_y$, with $\omega>0$, in the configuration basis $0,1$, and choose $0<\omega T<\pi/4$. Compare two equally weighted preparation ensembles: $\{|0\rangle,|1\rangle\}$ and $\{|+\rangle,|-\rangle\}$ with $|\pm\rangle=(|0\rangle\pm|1\rangle)/\sqrt2$. Discard the preparation label before the readout. Both preparations supply $I/2$ to the same fixed apparatus.

For each of these four pure preparations, the minimal Bell current keeps a constant sign on the chosen time interval. Every path therefore makes at most one jump, and its probability equals the absolute change of the occupation of configuration one. For $|0\rangle,|1\rangle$ the two occupation changes have magnitude $\sin^2(\omega T)$. For $|+\rangle,|-\rangle$ they have magnitude $\tfrac12\sin(2\omega T)$. Hence the two ensemble Bell laws assign distinct probabilities to the event “at least one jump through $T$.” In contrast, any prescribed quantum experiment reporting that event through a POVM or a CP instrument has an affine event probability in the input density matrix, even if the experiment changes the state. It gives the same probability on both ensembles. The worst-case TV error over those ensembles is therefore at least
$$
\frac12\left(\tfrac12\sin(2\omega T)-\sin^2(\omega T)\right)>0.
$$
The bound is on the readout law itself, independently of the disturbance of the outgoing state.

This test uses the prescription in which the actual pure preparation generates its own minimal Bell path before the preparation label is forgotten. It does not assert that an ontology must regard those two physical preparations as identical. It says that a single standard quantum reader with access only to the common density operator and the same apparatus cannot reveal those preparation-dependent paths. A different physical input that carries the preparation label, a different prescription for the configuration process on mixed inputs, or a different selection granularity changes the claim being tested. In particular one cannot infer the R1 reader needed for Claim 1 merely from the existence of a current-derived process for each pure input.

There is a separate preservation obstruction even without ensemble mixing. A fixed unitary channel has rank-one Choi matrix on a finite-dimensional input space. If a reader leaves that channel unchanged after its result is discarded, every CP outcome map must be a scalar multiple of it, as in Section 64. It therefore cannot report an event whose probability differs among pure inputs. This applies also to a fixed finite span of oscillator inputs in Section 96, using the associated finite-dimensional input and isometric output range. Thus convergence of actual configuration paths, existence of a preparation-independent reader, and non-disturbance of that reader are distinct tests.

## 98. Remote steering gives a quantitative locality test for a proposed Bell reader

The two ensembles of Section 97 can be produced on Bob's qubit by Alice choosing a $Z$ or $X$ measurement on her half of a maximally entangled pair and withholding the outcome. Bob's density operator is $I/2$ for either choice. Suppose a proposed extension assigns Bob, branch by branch, the minimal Bell path of the pure state selected by that remote measurement, and claims that Bob alone can read the occurrence of a jump. If the model applies this conditional preparation rule to the spacelike experiment, it predicts a local readout probability difference
$$
\Delta(T)=\tfrac12\sin(2\omega T)-\sin^2(\omega T).
$$
For $\omega T=\pi/8$ this is $(\sqrt2-1)/2>0$. Each recorded output probability must instead be independent of Alice's setting under A4. Any A4-compatible reader must differ from at least one of the two claimed jump probabilities by at least $\Delta(T)/2$. The inference is conditional on identifying the steered branch with Bob's operative pure-state path, and on local access to the jump. It is an instance of the general ensemble test for [no-signaling quantum dynamics](https://doi.org/10.1103/PhysRevLett.87.170405), applied here to the record rather than to the average system evolution.

The short-time obstruction holds for any nonzero off-diagonal link in a finite configuration basis under a fixed Hamiltonian $H$. In units $\hbar=1$, choose $i\ne j$ with $H_{ji}\ne0$ and compare two ensembles of the same equally mixed state on $\operatorname{span}\{|i\rangle,|j\rangle\}$. One is the number-basis pair. The other is $(|i\rangle\pm e^{i\phi}|j\rangle)/\sqrt2$, with phase chosen so the initial directed signed current $J_{ji}$ is $+|H_{ji}|$ for one sign and $-|H_{ji}|$ for the other. The signed currents cancel in the mixture. Their positive parts do not: each coherent preparation has an initial total directed flux $|H_{ji}|$ across the pair. All edges incident on initially empty configurations have current $O(t)$, hence probability $O(T^2)$ of carrying a jump in a short window. For the basis preparations every edge has initial current zero and the total probability of any jump is $O(T^2)$. For the coherent pair the direction between the two occupied configurations stays constant for sufficiently small $T$. Apart from the $O(T^2)$ probability of an edge involving another configuration, there can be at most one jump between them, giving jump probability $|H_{ji}|T+O(T^2)$ on the ensemble. These estimates use integrated fluxes, so they do not assume that rates stay bounded on the initially empty states.

Thus the non-affinity arises already in the positive-current rule for a single active link. More generally the positive part of an affine signed current is affine on a convex set of preparations only if the current does not take both positive and negative values there. This last condition concerns the current, and even when it holds it does not on its own settle affine dependence of full multi-time path laws.

The steering test does not derive an inconsistency of hidden Bell trajectories by themselves. A theory may assign the path using a global conditional state different from the steered pure-state prescription above, or deny local access to that path and only expose a separate CP record. The result identifies which proposed combination of branch autonomy, local R1 readout and A4 can be falsified using the same otherwise ordinary local Hamiltonian.

## 99. The optimal uniform error for a binary qubit Bell reader

The preparation witness of Sections 97–98 can be optimized for the question “did at least one Bell jump occur by $T$?” Keep $H=\omega\sigma_y$ and the configuration basis $0,1$. Let $\theta=\omega T$ and let $b_T(\psi)$ be the minimal Bell probability of at least one jump for a pure input. A fixed ordinary quantum reader with binary output supplies a probability $\langle\psi|E|\psi\rangle$ for some effect $0\le E\le I$, whether or not the reader disturbs the outgoing state.

For $0\le\theta\le\pi/2$, the expected jump count is the integrated absolute two-state current. With $r_\perp$ the length of the input Bloch vector's projection onto the $x,z$ plane, it is an integral of $\frac12r_\perp|\cos v|$ over a phase interval of length $2\theta$. For intervals of length at most $\pi$, this integral is largest when centered at a peak of $|\cos v|$: the superlevel sets on one period are centered arcs, so their intersections with an interval are largest for that placement. It is consequently at most $r_\perp\sin\theta\le\sin\theta$. The probability of any jump is at most that count expectation. This upper bound is attained for a pair of orthogonal pure states whose occupations of configuration one are
$$
p_1^\pm(t)=\tfrac12[1\pm\sin(2\omega t-\theta)].
$$
Both occupations are monotone through the interval, so their minimal processes can each make at most one jump, of probability $\sin\theta$. For $\theta\ge\pi/2$, the computational-basis pair instead gives probability one for both inputs: the unitary reaches the opposite basis state by time $\pi/(2\omega)$, so a jump must already have occurred. At every horizon the two $\sigma_y$ eigenstates give zero jumps because their populations are constant.

Write $b_{\max}=\sin(\min\{\theta,\pi/2\})$. The pair with jump probability $b_{\max}$ and the pair with jump probability zero are both orthogonal ensembles of $I/2$. The mean of $\langle E\rangle$ on either pair is the same. If the uniform error on pure inputs is at most $\varepsilon$, these two ensemble means must lie within $\varepsilon$ of both zero and $b_{\max}$. Therefore $\varepsilon\ge b_{\max}/2$. Conversely the effect $E=(b_{\max}/2)I$, implemented by a state-independent coin, has error at most $b_{\max}/2$ since all true event probabilities lie between zero and $b_{\max}$. The exact minimax error for the binary readout law is thus
$$
\inf_{0\le E\le I}\sup_{\|\psi\|=1}
\big|\langle\psi|E|\psi\rangle-b_T(\psi)\big|
=\tfrac12\sin(\min\{\omega T,\pi/2\}).
$$
The coin can preserve the original unitary channel, so imposing nondisturbance cannot improve this minimax value. The error compares binary probability laws, not a coupling with the true hidden event in a single run. It bounds the error of any stronger full-path reader by marginalization. As in Section 98, the use of actual pure preparation branches is an assumption about how the hidden path is assigned, not an assertion that every mixed-state Bell prescription has these statistics.

## 100. Exact conclusive marks with an explicit inconclusive record

The inability to read the sector on every run does not rule out a compatible reader that sometimes reports “inconclusive.” At a fixed public waveform, normalize the two-sector matrix as in Section 68, with coherence modulus $c=|z|$. For an error-free mark that declares sector zero, sector one, or inconclusive, the wrong-sector diagonal entry of either conclusive CP outcome must vanish. Positivity then forces its cross term to vanish as well. All of $z$ must therefore remain in the inconclusive outcome. If $q_0,q_1$ are the two conditional probabilities of that outcome, the necessary and sufficient condition is
$$
0\le q_0,q_1\le1,\qquad q_0q_1\ge c^2.
$$
Sufficiency follows by assigning the full coherence $z$ to the positive inconclusive matrix with that diagonal and assigning the two remaining diagonal weights to their respective declarations. This is the conditional-instrument form of [Jaeger and Shimony's unambiguous binary discrimination](https://www.sciencedirect.com/science/article/pii/037596019400919G).

For equal conditional priors the minimum inconclusive probability is $c$. For priors $\pi_0,\pi_1>0$, the objective is $\pi_0q_0+\pi_1q_1$. If $c\le\sqrt{\min(\pi_0,\pi_1)/\max(\pi_0,\pi_1)}$, its minimum is $2c\sqrt{\pi_0\pi_1}$ by the arithmetic–geometric mean inequality. Otherwise the least likely sector must have inconclusive probability one, the more likely sector has probability $c^2$, and the minimum is $\min(\pi_0,\pi_1)+c^2\max(\pi_0,\pi_1)$. For the Gaussian public record the conditional priors depend on the waveform via its sector likelihoods. Integrating this optimum over that public record yields the best terminal zero-error declaration probability, keeping every inconclusive run in the instrument.

There is also a causal two-sector positive control. In Section 66 the hidden factor on the cross block is $e^{-\gamma t}$ with $\gamma=(x_0-x_1)^\top D_{\rm hid}(x_0-x_1)/8$. Replace that hidden factor by a monitored jump instrument with operators $\sqrt\gamma P_0,\sqrt\gamma P_1$ on the two-sector space. The total jump rate is $\gamma$ because the projectors sum to the identity. Before the first jump the hidden channel acts by a scalar no-click amplitude $e^{-\gamma t/2}I$; at the first jump the recorded mark gives the sector exactly and the state is projected. Discarding these marks gives the same hidden dephasing as before, since the cross block remains only on no-click branches. This composes with the unchanged public Gaussian instrument over every subdivision at fixed probes. The positive-probability no-click outcome is retained at finite times. In the equal-prior comparison using hidden information alone, the conclusive probability $1-e^{-\gamma t}$ agrees with the terminal optimum.

This supplies exact, passively copyable labels **when an actual conclusive event occurs** in the new jump refinement. It does not reveal the sector on every run, does not identify the occurrence time of an event in a previously chosen hidden diffusion, and does not justify ignoring no-click branches when checking A4 or R2. A selector that counts these conclusive jumps as its selections has changed the hidden record assignment, while preserving the original public instrument.

## 101. When the Gaussian meter can declare every sector at a positive rate

Fix the public probe on an interval and let $P_1,\ldots,P_n$ be its orthogonal sector projectors, with $n\ge2$. Write $F_i=D_{\rm hid}^{1/2}x_i$ as in Section 67. After factoring out the known public amplitudes, the remaining map multiplies the block $P_i\rho P_j$ by
$$
C_{ij}(t)=e^{-tG_{ij}},\qquad G_{ij}=\tfrac18|F_i-F_j|^2.
$$
A conclusive declaration of $i$ must be error-free on every sector. Let $r_i\ge0$ be the first-declaration intensity at the start of a fresh interval with sector $i$ prepared. That means the probability of declaring $i$ through time $t$ is $t r_i+o(t)$. **These intensities are achievable, preserving every public CP map, exactly when**
$$
\sum_i r_i|v_i|^2\ \le\ \tfrac14\left|\sum_i v_i F_i\right|^2
\qquad\text{for every }v\text{ with }\sum_i v_i=0.
$$
The norm is the ordinary complex Euclidean norm if the coefficients $v_i$ are complex. The construction below has constant first-declaration hazard $r_i$ in sector $i$.

### Necessity from short public intervals

For each public waveform, divide out its nonzero diagonal amplitudes by congruence as in Section 68. Every proposed conclusive outcome is a positive part of the resulting diagonal-Kraus Choi matrix. Its diagonal vanishes on every wrong sector, so its entire row and column there must vanish. With $s_i(t,y)$ the conclusive success probability in sector $i$ conditional on public waveform $y$, positivity of the remaining outcome requires
$$
C(t)-\operatorname{diag}(s_1(t,y),\ldots,s_n(t,y))\succeq0.
$$
The condition also suffices at a fixed horizon by taking the diagonal conclusive maps and the positive remainder as instrument outcomes. This is the Gram-matrix form of [unambiguous pure-state discrimination](https://arxiv.org/abs/quant-ph/9807022).

The short-time argument allows $s_i$ to depend on the public waveform. Each two-sector principal minor bounds $s_i(t,y)\le1-e^{-2tG_{ij}}\le 2tG_{ij}$ for any $j\ne i$. In the fixed-probe model, the public laws of two prepared sectors are Brownian drifts with finite drift difference and equal covariance. Their TV distance is $O(\sqrt t)$ by the Gaussian likelihood formula in Section 67. Thus averaging the positive matrix under a single reference sector law, instead of averaging each $s_i$ under its own sector law, changes each averaged $s_i$ by at most $O(t^{3/2})$. Test the averaged matrix on a zero-sum $v$. Using $C(t)=\mathbf1\mathbf1^\top-tG+O(t^2)$ and $-v^*Gv=\tfrac14|\sum_i v_iF_i|^2$ gives the claimed inequality. In particular, collecting an earlier hidden record during the interval and using it by time $t$ is subject to the same first-order bound.

### Construction with exact timestamps

Define $G'_{ii}=0$ and $G'_{ij}=G_{ij}-(r_i+r_j)/2$ for $i\ne j$. On the zero-sum subspace, $-v^*G'v=-v^*Gv-\sum_i r_i|v_i|^2$. Let $Q=I-\mathbf1\mathbf1^\top/n$ be the orthogonal projection onto that subspace. The rate inequality makes $-QG'Q$ positive semidefinite, so take real vectors $B_i$ with that Gram matrix. Then $|B_i-B_j|^2=(e_i-e_j)^\top(-QG'Q)(e_i-e_j)=2G'_{ij}$. With a standard Brownian motion $W$ independent of the public noise, the sector phases $e^{i B_i^\top W_t}$ therefore supply the factor $e^{-tG'_{ij}}$ on each block after averaging over $W$.

Use these phases together with monitored jump operators $\sqrt{r_i}P_i$. Before any click, their no-click amplitudes are $e^{-t r_i/2}$ in sector $i$. A click marked $i$ projects onto $P_i$. On a cross block, only the no-click history contributes and its averaged factor is $e^{-tG'_{ij}}e^{-t(r_i+r_j)/2}=e^{-tG_{ij}}$. On a diagonal block the probabilities of no click and a first click sum to one. In sector $i$ the first-click time has density $r_i e^{-r_i s}$, and its mark can be copied when emitted. The increments of the phases and the monitoring define the refinement under all subdivisions, and the diagonal public Gaussian operations compose with it. This is a joint quantum instrument for the sectors. It permits public-history interventions by composing the common marginal maps with the joint projections $P_i$ available as operations.

### Consequences for a selector

- A positive rate for **every** sector exists exactly when the $F_i$ are affinely independent. The largest common rate is $\tfrac14\min_{\sum_i v_i=0,\ \|v\|=1}|\sum_i v_iF_i|^2$. Two sectors recover the rate $|F_1-F_2|^2/8$ of Section 100.
- For a single target $i$, set every other rate to zero. Minimizing the right side with $v_i=1$ gives the largest $r_i$ as $\tfrac14\operatorname{dist}(F_i,\operatorname{aff}\{F_j:j\ne i\})^2$. A sector that participates with nonzero coefficient in any affine dependence has zero first-declaration intensity even when it is the only target.
- Four product sectors with additive hidden responses form a parallelogram $F_{ab}=F_{00}+a u+b w$ for $a,b\in\{0,1\}$. The vector $(1,-1,-1,1)$ lies in the zero-sum kernel and has a nonzero component on every sector. Hence every exact full-pair success probability is $O(t^2)$ near a fresh interval, uniformly in the public waveform. This bound follows directly by testing the finite-time positive remainder on that vector. Pairwise separation of the four signals gives no positive initial rate for a full-pair mark.

Distinct $F_i$ still give a strictly positive Gram matrix $C(t)$ at each fixed $t>0$. Indeed $v^*C(t)v$ is the expectation of the squared modulus of a sum of plane waves at frequencies $F_i/2$ against a nondegenerate Gaussian. If it vanishes, the sum vanishes everywhere by continuity and full Gaussian support. Restrict to a line on which the frequencies are distinct and take the first $n$ Taylor coefficients to obtain an invertible Vandermonde system. Thus a terminal joint declaration of any sector has positive probability, for example with common success weight $\lambda_{\min}(C(t))$.

The orthogonal product case $u^\top w=0$, with $u,w\ne0$, gives a causal check of the quadratic behavior. Put $g_A=|u|^2/8$ and $g_B=|w|^2/8$. The hidden Gram matrix is a tensor product of two binary matrices with coherence factors $e^{-t g_A}$ and $e^{-t g_B}$. Its smallest eigenvalue, hence its largest common terminal success weight, is $(1-e^{-t g_A})(1-e^{-t g_B})$. Run the two binary instruments of Section 100 on the respective sites with independent clocks. A partial mark is emitted at the first local click, and the two frozen marks suffice to form a complete pair when both are available for comparison. The complete-pair success probability through $t$ equals that eigenvalue, with leading term $g_Ag_B t^2$. This example preserves the public instrument and needs two local clicks to obtain one full declaration. The condition of affine independence is specific to an immediate positive rate for every full-sector mark in this finite Gaussian model.

## 102. Exact local declaration rates for an additive product meter

Take $m\ge2$ sites with two fixed probe sectors per site. Index the joint sectors by $x\in\{0,1\}^m$ and write $F_x=F_0+\sum_{i=1}^m x_i u_i$, where $u_i$ is the change of hidden response from flipping the probe sector at site $i$. The normalized hidden Gram matrix is the one in Section 101, with $G_{xy}=|F_x-F_y|^2/8$. A declaration $(i,a)$ certifies only $x_i=a$, and must be error-free for every joint sector. Count at most the first declaration at each site. This allows a pair of sites to finish at different times and each emitted label to be frozen immediately.

Put $M_{ij}=u_i^\top u_j$. The **attainable initial declaration rates**, with each site's rate depending on its own sector $a$ and with every public CP map preserved, are exactly the $r_{i,a}\ge0$ satisfying
$$
N=M-4\operatorname{diag}\big(r_{1,0}+r_{1,1},\ldots,r_{m,0}+r_{m,1}\big)\succeq0.
$$
In fact, the necessity proof allows an arbitrary joint CP refinement of the public instrument. When its first-order rates exist, even such a refinement has a rate for $(i,a)$ independent of the other sectors. Sufficiency uses only local probe projections, local click records and shared classical phase noise for the hidden part, in addition to the public Gaussian instrument.

### Why even a joint reader has this rate bound

Write $C(t)_{xy}=e^{-tG_{xy}}$ and work at a fixed public waveform after normalizing its nonzero likelihood amplitudes. An error-free outcome with a given declared label has its positive coefficient matrix supported on the face $\{x:x_i=a\}$. With two different sites declared it is supported on the intersection of the two faces. Given any one $x$ in that intersection, test its matrix on the vector supported on the four sectors obtained by toggling those two coordinates of $x$, with coefficients $(1,-1,-1,1)$ starting at $x$. The intersection contains only $x$ among those sectors, so this test equals the outcome's diagonal entry at $x$. The four-sector vector has zero sum and $\sum_y v_y F_y=0$. Its expectation against $C(t)$ is $O(t^2)$ by Taylor expansion. Positivity of each outcome and of its complement bounds the entry by that same $O(t^2)$, uniformly in the public waveform. Summing the finitely many declared pairs gives an $O(t^2)$ probability of two or more sites declaring through $t$.

Now group all histories in which **exactly one** site declares through $t$ by their sole label $(i,a)$, and denote their positive matrices by $A_{i,a}(t,y)$. Their sum is bounded by $C(t)$. Comparing a diagonal on the declared face with an opposite-sector diagonal in the complementary matrix gives the same principal-minor estimate as in Section 101. Every entry of $A_{i,a}$ is $O(t)$ uniformly in the public waveform, using positivity for the off-diagonals. Average these matrices under a single prepared sector's public law. The $O(\sqrt t)$ TV between public drift laws makes the error of using this average in place of the actual sector average $O(t^{3/2})$ in each entry to which the probability comparison applies. The averaged matrices divided by $t$ are bounded and any sequence of times tending to zero has a subsequence along which they converge to positive matrices $K_{i,a}$.

Take any vector $v$ with $\sum_x v_x=0$ and $\sum_x x_j v_x=0$ for all $j$. Additivity gives $v^*C(t)v=O(t^2)$, so every limit $K_{i,a}$ annihilates $v$. On the face $x_i=a$, the restrictions of such vectors include every zero-sum vector on the face: extend it to the opposite face by putting the negative of its coefficient at the corresponding sector. Thus $K_{i,a}$ must be $r_{i,a}\mathbf1_{i,a}\mathbf1_{i,a}^{\top}$, where $\mathbf1_{i,a}$ is the indicator of the face. Its diagonal is constant on that face, proving the claimed independence at first order. Dropping histories with two or more declaring sites changes the probabilities only at order $t^2$.

For any $v$ with $\sum_x v_x=0$, set $p_i=\sum_x x_i v_x$. The face sums of $v$ are $p_i$ and $-p_i$. Apply the inequality $\sum_{i,a}A_{i,a}\preceq C(t)$ to $v$, divide by $t$ and pass to the selected limit. Section 101 gives
$$
\sum_i (r_{i,0}+r_{i,1})|p_i|^2\le \tfrac14\,p^* M p.
$$
Every vector $p$ is reachable by placing $p_i$ at sector $e_i$ and $-\sum_i p_i$ at the all-zero sector. This gives exactly the claimed positive matrix bound.

### A local realization attaining the bound

Choose real vectors $\widetilde u_i$ with Gram matrix $N$. Give site $i$ its local projectors $P_{i,a}$ and monitor the jump operators $\sqrt{r_{i,a}}P_{i,a}$. In each joint sector the sites can use independent jump noises. On the block $x,y$, discarding site $i$'s jump record contributes the factor $\exp[-t(r_{i,0}+r_{i,1})(x_i-y_i)^2/2]$. A shared standard Brownian motion $W$, independent of those noises and of the public meter, supplies the remaining dephasing by applying to sector $x_i$ the local phase $\exp(i x_i\widetilde u_i^\top W_t/2)$. The expectation of the product relative phase is $\exp[-t(x-y)^\top N(x-y)/8]$. These are the usual Gaussian random-unitary dephasing factors for commuting diagonal probes. [Primary reference on correlated dephasing](https://www.nature.com/articles/s41534-024-00842-9).

The discarded marks and phases together leave exactly $e^{-tG_{xy}}$. Each site records its own declared value at an exponential first-click time of rate $r_{i,a}$ in prepared sector $a$, with no click if that rate is zero, and the same construction applies on every subdivision. With fixed settings in Section 47, the public amplitude can be implemented by the pure squeezed stream of Section 44, followed on each interval by these commuting operations. This gives a spatially local implementation of the refined fixed-setting instrument with shared resources. It is a new realization of the fixed-setting public instrument. Availability of this readout in the original unreported channels or with one apparatus for every setting schedule would require a further construction.

### What the correlation changes

For a single targeted site $i$, the largest rate common to its two outcomes is
$$
\tfrac18\operatorname{dist}\!\left(u_i,\operatorname{span}\{u_j:j\ne i\}\right)^2 .
$$
This follows by setting all other rates to zero and minimizing the quadratic bound at $p_i=1$. Positive rates for all sites and outcomes exist exactly when the response increments $u_i$ are linearly independent. This uses the $m$ local response increments, whereas Section 101 tests affine independence of all $2^m$ full-sector response vectors.

For two sites with nonzero responses, put $\kappa=u_1^\top u_2/(|u_1||u_2|)$. Let $g_i=|u_i|^2/8$ be the single binary rate when the other response is orthogonal. If site $i$ uses a rate $a_i g_i$ common to its two labels, the exact region is
$$
0\le a_i\le1,\qquad (1-a_1)(1-a_2)\ge\kappa^2.
$$
The best equal fraction at the two sites is $1-|\kappa|$. When $|\kappa|=1$ and both responses are nonzero, neither site has a positive initial rate for an exact label, even though the individual changes of the hidden waveform are nonzero. At $\kappa=0$ the clocks of Section 101 are recovered. With two positive rates, the displayed construction declares both sectors through $t$ with probability $(1-e^{-t a_1 g_1})(1-e^{-t a_2 g_2})$ in every prepared joint sector. Each label can be used locally at its own click, and the full pair is available when the records can be compared.

## 103. What the original hidden field can disclose without changing the detector

Section 102 replaces the hidden part of the public instrument with local click channels and shared phases. Here keep the original four-channel squeezed detector of Section 47, with the fixed reported directions and $0<r<1/\sqrt2$ from Section 69. Only the emitted detector modes can be read. The system probes and their couplings stay fixed. A declaration must be error-free with both possible probe values allowed.

### One receiving site with no hidden message

At a fixed finite horizon $t>0$, condition on the entire public waveform at both sites. In the normalized increment coordinates of Section 69 the two constant temporal hidden modes are in a pure real Gaussian state with mean $m=HC^{-1}(y-tx)$ and position covariance $tS$, with $C=I+rJ$, $H=rJ$, and $S=(1-2r^2)C^{-1}$. The other temporal modes factor and have the same state for every sector at this public waveform. The reduced state of either constant hidden mode is **faithful**, meaning its density operator has zero kernel.

To see this for Bob, trace Alice's mode in its position representation. This is a mixture over her position $a$ of pure Gaussian wavefunctions of a common width and means
$$
m_B+(S_{BA}/S_{AA})(a-m_A)=m_B-r(a-m_A).
$$
The mixing density has full support and the translation slope is nonzero. Translates of one such wavefunction span a dense subspace: its Fourier transform is a nonvanishing Gaussian. An effect of zero probability under the mixture has to annihilate almost every translate by positivity, hence all translates by continuity, and is zero. The argument for Alice exchanges the sites. Adding the common auxiliary modes preserves this conclusion for probabilities, since any effect on the signal mode and the common state induces a positive effect on the signal mode alone.

The public path laws have positive likelihood under every sector at finite time. Therefore for any decision event obtained from the public path and just one site's hidden field, probability zero in one sector implies probability zero in every sector. This includes arbitrary local POVMs and read-only causal measurements on the outgoing modes. A declaration at a finite stopping time would give a conclusive event by some deterministic integer time with positive probability, so the same result excludes it. In this detector the restriction to one site's hidden field alone eliminates every positive-probability exact declaration, including declarations of that site's own probe value.

### A real homodyne message certifies a local probe value at the other site

Let Alice homodyne her constant temporal hidden mode and send the single real number $y_A-a$ to Bob. From the same conditional normal formula, and using $m_B+r m_A=r(y_A-tx_A)$, Bob's conditional wavefunctions are pure with position variance $t(1-2r^2)$ and mean
$$
r(y_A-a-tx_A).
$$
After removing the known offset, they depend on Alice's probe value alone for both values of Bob's probe. For Alice's two values separated by $\Delta x_A$, their overlap is $e^{-\gamma_A t}$ with
$$
\gamma_A=\frac{r^2(\Delta x_A)^2}{8(1-2r^2)}.
$$
A symmetric unambiguous binary measurement has success probability $1-e^{-\gamma_A t}$ on either value and otherwise reports inconclusive. For example, on the span of the two wavefunctions, use the effects proportional to projectors onto the two opposite-state orthogonal vectors, with common weight $1/(1+e^{-\gamma_A t})$. This conditional optical receiver is an example of unambiguous discrimination by local operations with communication. [Ji, Cao and Ying](https://arxiv.org/abs/quant-ph/0407120).

Discarding the additional readout leaves every public CP map unchanged, since the protocol measures only hidden outgoing field modes. Its first-order probability $\gamma_A t$ attains the single-target slope of Section 102 for the original hidden matrix. Indeed the Schur complement of the other site's response in $D_{\rm hid}=\frac{r^2}{1-2r^2}C^{-1}$ is $\frac{r^2}{1-2r^2}$ before multiplying by the squared probe gap. Disjoint fixed-probe reporting intervals give another exact check. The first successful interval has the probabilities of an exponential clock of rate $\gamma_A$ rounded up to the reporting cuts, since the conditional failure in each fresh interval is $e^{-\gamma_A h}$ in either sector. The announced mark is at Bob after receiving the message and measuring. The bin law alone gives no disclosure time within the measured interval and no immediate read at Alice.

### Countable messages in this homodyne receiver lose exactness

Allow the sender to encode $a$ in any countable set of messages, possibly using the full public waveform and independent randomization. Give the receiver the full public waveform as side information. For any message with positive probability at a fixed public waveform, the posterior of $a$ has a density supported on a set of positive Lebesgue measure in each sector. Bob now sees a mixture of translated pure Gaussians. Although its support in $a$ can be small, the mixture is faithful. An effect having zero probability would annihilate the Gaussian translates almost everywhere on that support. The translated Gaussian vector is real analytic in $a$ in Hilbert norm, so vanishing on a set of positive measure implies vanishing for every $a$. The translation span is dense as before.

Even if Alice's exact $a$ is revealed for the final classical decision after Bob has measured, it cannot recover a conclusive event. For each public waveform and each message, Bob uses a POVM independent of $a$ within the message. Apply the analytic outcome-density argument of Section 71 to each of the two sector families of translated Gaussians. Both have positive Bob outcome densities almost everywhere in the same dominating measure for almost every $a$. The slope is $-r\ne0$ and each family's translates span the signal space. The countable union of the exceptional sets over messages is still null. Thus the pooled distributions of $a$, the message and the receiver's outcome have the same null events in both sectors. This is an exactness obstruction for the stated position-first architecture, beyond the minimum-error precision bound of Section 73. It leaves other forms of distributed quantum measurements open.

Together these results identify an access assumption for this realization of the continuum selector. The public instrument admits a local click implementation as in Section 102. Reading a conclusive label from the original unused channels requires additional physical access. In the receiver above, an exact analog value available before the measurement suffices and every countable encoding gives zero probability of an error-free declaration.

## 104. A one-bit conclusive receiver for the original squeezed field

The countable-message obstruction in Section 103 applies to homodyne followed by classical encoding. Keep the same fixed-setting detector and four joint sectors, with two distinct probe values at each site. As in the receiver comparison there, make the full public record available to both receivers. A two-outcome quantum measurement on Alice's hidden mode, followed by **one additional hidden bit per reporting interval**, gives an error-free declaration of Alice's probe at Bob with a positive first-order success rate. Bob may measure before receiving the bit once the public record is available.

### Conditional states and the declaration effects

Use one interval of length $h$, keeping the fixed probe values throughout. Subtract the common public-dependent displacement in each hidden mode, divide the increment position by $\sqrt h$, and apply fixed local squeezes to put the centered Gaussian in the two-mode squeezed form
$$
|\Psi_\lambda\rangle=\sqrt{1-\lambda^2}\sum_{n\ge0}\lambda^n |n,n\rangle,
\qquad 0<|\lambda|<1.
$$
For example, its position correlation is $2\lambda/(1+\lambda^2)=-r$ with the signs of Section 69. The position covariance of the two-mode squeezed vacuum is brought to the conditional covariance by a common position rescaling, so the expansion also follows directly from Mehler's formula. In sector $x=(x_A,x_B)$ the state is displaced by real oscillator displacements $d_i=\sqrt h\,\ell_i(x)$, where the real linear map $x\mapsto(\ell_A(x),\ell_B(x))$ is invertible. Indeed the sector-dependent physical displacement is $-hHC^{-1}x$, and $H=rJ$ is invertible. The remaining rescalings are local and nonsingular. Projecting one mode onto a photon number in this type of pure Gaussian pair is a standard way to condition the other mode. [Korolev et al.](https://arxiv.org/abs/2312.14643).

Alice reports whether her number projection is $|1\rangle\langle1|$. Write $D(d)=\exp[d(a^\dagger-a)]$ and $T_\lambda=\sqrt{1-\lambda^2}\sum_n\lambda^n|n\rangle\langle n|$ in the real oscillator basis. On Alice's yes outcome the unnormalized Bob state is
$$
\chi_x(h)=D(d_B)T_\lambda D(-d_A)|1\rangle.
$$
Let $Q_b(h)$ project onto the span of the two $\chi_x(h)$ with Alice's probe label $b\in\{0,1\}$, allowing both Bob values. Bob's effects for labels $0,1$ are $E_0=(I-Q_1)/2$ and $E_1=(I-Q_0)/2$. They sum to at most $I$. A Bob label is accepted only on Alice's yes bit and otherwise the result is inconclusive. Each accepted label is exactly error-free for either Bob value because its effect annihilates the full opposite-label span. The effects depend on the known probe values and $h$. The common public displacements have already been removed locally, so Bob does not need Alice's bit to choose his POVM.

### Strictly positive rate and the continuum limit

In Hilbert norm the small-$h$ expansion is
$$
\chi_x(h)=\sqrt{1-\lambda^2}
\left[\lambda |1\rangle+\sqrt h\left(
\ell_A(x)(|0\rangle-\sqrt2\lambda^2|2\rangle)
+\ell_B(x)\lambda(-|0\rangle+\sqrt2|2\rangle)
\right)\right]+O(h).
$$
It follows by differentiating the oscillator displacements on $|1\rangle$. The two vectors multiplying the displacements are independent: their determinant in the $|0\rangle,|2\rangle$ plane is $\sqrt2\lambda(1-\lambda^2)$. Invertibility of $x\mapsto(\ell_A,\ell_B)$ makes the coefficient of $\sqrt h$ an expression $x_A V_A+x_B V_B$, with independent $V_A,V_B$ in that plane. The factor $\sqrt{1-\lambda^2}$ is included in these vectors.

For either value of Alice's probe, the corresponding span projection converges in norm to $Q_*$, the projection onto $\operatorname{span}\{|1\rangle,V_B\}$, with error $O(\sqrt h)$. To see this, use one conditional vector and the difference of the two vectors divided by $\sqrt h$ as a basis. Their limits are a nonzero multiple of $|1\rangle$ and the nonzero Bob probe gap times $V_B$. Subtract the opposite-Alice vector with the same Bob value before applying $I-Q_{\rm wrong}(h)$. It follows, uniformly over the four prepared sectors, that the probability of a correct declaration in the interval is
$$
\alpha h+O(h^{3/2}),\qquad
\alpha=\tfrac12(\Delta x_A)^2\|(I-Q_*)V_A\|^2>0.
$$
The unnormalized vector formula includes the probability of Alice's yes bit. The two labels have the same leading rate, independent of the Bob value.

This also controls the quantum maps. The normalized hidden coefficient matrix of conclusive label $b$ is $\langle\chi_y(h),E_b\chi_x(h)\rangle$ on the $x,y$ block. It vanishes off the corresponding face and is $\alpha h+O(h^{3/2})$ on every entry within that face, by the same projected-vector estimate. Subtract these two matrices from the original Gaussian matrix $C(h)$ to get the no-declaration coefficient matrix. The public Gaussian amplitudes are exactly the same in every window after summing the extra outcomes because only unreported modes have been measured.

Repeat the protocol on disjoint field windows with mesh tending to zero, tracking the first accepted label. The finite-sector coefficient matrices multiply entrywise across windows. The product error from the $O(h^{3/2})$ remainders is $O(T\sqrt h)$ for a uniform mesh on $[0,T]$. For each block the sums over possible first-declaration windows are Riemann sums against the limiting time densities. This yields the limiting jump maps $\rho\mapsto\alpha P_{A,b}\rho P_{A,b}$ per unit time, with the remaining no-click generator obtained by subtraction from the hidden Gaussian generator. The public likelihood amplitudes multiply exactly and do not change this convergence. Thus the marked instruments converge when tested against continuous functions of the declared time, including jointly with the public waveform. In each prepared sector the first declaration has an exponential limiting time of rate $\alpha$ and the correct label. Each finite-window disclosure occurs only after the relevant public compensation and the hidden bit are available. This is a continuum limit of reporting instruments, with one bit per window and classical access to the public offsets. A fixed positive communication delay would have to be included explicitly in the physical announcement time.

This receiver keeps the original Gaussian system–field coupling. Its photon-number yes branch conditions Bob on a pure state, whereas a countable encoding made after homodyne gives the faithful mixtures of Section 103. The access issue therefore depends on the permitted hidden-field operation as well as on the available message size.

## 105. The sharp declaration rate is accessible with countable hidden messages

In the fixed-setting experiment of Sections 103–104, keep the original squeezed field, both binary probes and the full public record as receiver side information. Target Alice's label, with either Bob sector allowed, and require the same initial success rate on both Alice values. The sharp rate $\gamma_A$ of Section 103 is attained by a countable-outcome local projective measurement and one message naming its outcome. Finite outcome messages can approach $\gamma_A$ arbitrarily closely. Ordinary photon counting gives a strictly smaller sharp rate.

### The conditional derivatives control the rate

Use the real oscillator basis of Section 104. Write $q=\lambda^2$, $T=T_\lambda$, $G=a^\dagger-a$ and $r=-2\lambda/(1+q)$. The same position rescaling on the two sites gives
$$
\ell_A(x)=k(r x_A-x_B),\qquad \ell_B(x)=k(-x_A+r x_B)
$$
for some $k>0$, from the two rows of $-HC^{-1}$. Let Alice project onto a real orthonormal basis $\{\phi_j\}$. For outcome $j$, the unnormalized Bob state is $D(d_B)TD(-d_A)\phi_j$. Its expansion at $h=0$ has constant term $\chi=T\phi_j$ and coefficient $x_A A_j+x_B B_j$ at order $\sqrt h$, where
$$
A_j=-k(rTG+GT)\phi_j,\qquad
B_j=k(TG+rGT)\phi_j .
$$
The displacement derivative can be taken in the joint two-mode state before projecting Alice's mode. In particular $TG$ and $GT$ extend to Hilbert–Schmidt operators by the geometric number weights of $T$.

For each announced outcome, use the effects of Section 104, each one half the projection off the two opposite-label vectors. When $\chi$ and $B_j$ are independent, the joint probability of this Alice outcome and a conclusive label in a prepared sector is
$$
h\,\tfrac12(\Delta x_A)^2
  \big\|(I-P_{\operatorname{span}\{\chi,B_j\}})A_j\big\|^2+o(h).
$$
The limiting span is obtained by replacing one of the opposite-label vectors by their divided difference. The projected residual tends to the same vector up to sign for both Alice labels and both Bob values. For any other error-free Bob POVM in the same branch, the sum of the two label success slopes is bounded by twice the displayed slope. Both effects annihilate their opposite-label spans, their sum is bounded by $I$, and the two limiting projected residuals agree up to sign. This bound also applies to effects that vary with $h$ or with the public record since they are uniformly bounded. Averaging the two success probabilities under a common public reference sector changes them by $o(h)$, by the uniform $O(h)$ per-sector probability bound and the $O(\sqrt h)$ TV comparison in Section 101.

The formula can be summed over a countable basis. On any set of Alice outcomes, the success probability is bounded by the sum of squared differences from the opposite Alice value with the same Bob value. This follows because the conclusive effect annihilates the opposite vector. The vector of all conditional-state differences divided by $\sqrt h$ converges in the direct-sum Hilbert norm to the corresponding joint-state derivative. Thus the contribution to the slope from outside an increasing finite set tends to zero. The same estimate controls the off-diagonal map coefficients by Cauchy–Schwarz. The window instruments therefore have the jump limit of Section 104 with the sum of the branch rates.

### A basis that attains the instrument's rate bound

The residual after removing the globally optimal Bob response is
$$
R_j=A_j+rB_j=-k(1-r^2)GT\phi_j .
$$
Its summed squared norm gives the Schur-complement rate $\tfrac12(\Delta x_A)^2\sum_j\|R_j\|^2=\gamma_A$. Indeed the Gram matrix of the two derivatives on the joint pure state is $D_{\rm hid}/4$ by expanding its Gaussian overlaps to first order in $h$. The projection coefficient for subtracting the Bob derivative from the Alice derivative is $(D_{\rm hid})_{AB}/(D_{\rm hid})_{BB}=-r$. Since $\chi$ and $R_j$ are real and $G$ is skew adjoint, $\langle\chi,R_j\rangle=0$. It remains to arrange $\langle B_j,R_j\rangle=0$ in each measurement branch.

Let $K$ be the self-adjoint part of $(TG+rGT)^*GT$ on the real oscillator space. It is trace class as a product of Hilbert–Schmidt operators. The Hilbert–Schmidt inner product of $TG$ and $GT$ is $2\lambda/(1-q)$, while the squared Hilbert–Schmidt norm of $GT$ is $(1+q)/(1-q)$. Hence
$$
\operatorname{tr}K=\frac{2\lambda+r(1+q)}{1-q}=0.
$$
A real trace-class self-adjoint operator of trace zero has an orthonormal basis with zero diagonal. Take a maximal orthonormal family of zero-expectation vectors. Its orthogonal complement has a trace-zero compression. If the complement is nonzero and the compression is zero there, any unit vector there extends the family. Otherwise the compression has a positive and a negative expectation, whose normalized interpolation gives a zero-expectation vector and extends the family. Thus the family is complete. In this basis $\langle\phi_j,K\phi_j\rangle=0$ is precisely $\langle B_j,R_j\rangle=0$. [Fan and Fong on zero-diagonal operators](https://doi.org/10.2307/2160279).

The limiting span is well defined for every outcome in this basis. Indeed $T$ is injective, and on $\chi=T\phi_j$ the vector $B_j$ is a nonzero constant times $(a+q a^\dagger)\chi$. If $B_j$ were proportional to $\chi$, the Bargmann representative of $\chi$ would be proportional to $\exp(cz-q z^2/2)$ for some $c$, by solving the first-order differential equation. Undoing $T$ would require the representative of $\phi_j$ to be proportional to $\exp(cz/\lambda-z^2/2)$. The squared Bargmann norm of this function diverges: its Gaussian-weighted squared modulus has no quadratic decay along the imaginary coordinate. Thus $\chi$ and $B_j$ are independent.

Each branch now has $(I-P_{\operatorname{span}\{\chi,B_j\}})A_j=R_j$. Sending the countable basis outcome and using the indicated Bob effects attains $\gamma_A$ exactly as an initial rate. Section 102 bounds every common single-site rate by this value. To use a fixed finite alphabet per window, retain finitely many basis outcomes and group the rest into one inconclusive message. The retained rates are nonnegative partial sums tending to $\gamma_A$. Each protocol preserves the public CP instrument upon discarding the extra readout. These rates use the availability of the public compensation and the indicated measurement outcome at each reporting cut.

### The fraction attainable by photon counting

For comparison, take $\phi_n=|n\rangle$. The branch $n=0$ gives zero initial rate because $A_0$ and $B_0$ are collinear and $B_0\ne0$. For $n\ge1$, the derivatives lie in the $|n-1\rangle,|n+1\rangle$ plane, orthogonal to $\chi$. The squared projected length of $A_n$ off $B_n$ is their squared determinant divided by $\|B_n\|^2$. The two oscillator terms are
$$
(TG)|n\rangle=\sqrt{1-q}\big(\sqrt{n+1}\lambda^{n+1}|n+1\rangle-\sqrt n\,\lambda^{n-1}|n-1\rangle\big),
\quad
(GT)|n\rangle=\sqrt{1-q}\lambda^n\big(\sqrt{n+1}|n+1\rangle-\sqrt n\,|n-1\rangle\big),
$$
with absent terms omitted at $n=0$. Substituting gives the best common initial declaration rate with the full photon number as the message,
$$
\alpha_{\rm number}
=\gamma_A (1-q)^2(1+q)\sum_{n=1}^{\infty}
\frac{n(n+1)q^n}{n+(n+1)q^2}.
$$
The sum-of-label-effects bound proves optimality and the branchwise half projections attain it. Photon counting loses at least the entire $n=0$ contribution to the globally optimal squared residual, since the branchwise projections can only decrease that residual. This contribution is a fraction $(1-q)^2/(1+q)$ of the global squared norm. The fraction in the displayed formula is strictly below one and equals $2q+O(q^2)=r^2/2+O(r^4)$ at weak correlation. Changing the local measurement basis removes the rate loss.

## 106. A sparse-message bound for exact declarations from the original field

Keep the fixed-setting squeezed detector of Sections 103–105. On a fresh reporting window of length $h$, allow an arbitrary finite-round local receiver on the outgoing hidden modes. It may communicate in either direction and have the full public waveform as side information. Condition on it and on any shared classical randomness. The default transcript is the fixed transcript in which neither party sends a nondefault message. A mark may be declared by Bob even on that transcript. Any additional receiver state is allowed if it is common to the sectors and appended independently of the signal pair.

Fix a prepared sector $x$ and a sector $z$ on which the proposed declaration is wrong. Let $\epsilon_z(h)$ be the probability under $z$ of any nondefault message in the window. The receiver is required to give the declaration with probability zero under $z$. Then in sector $x$ its probability of giving that exact declaration obeys
$$
p_x(h)\ \le\ C h f\!\left(\min\{1,\epsilon_z(h)+C\sqrt{h\epsilon_z(h)}\}\right)+C h^2,
\qquad
f(p)=p(1+\log(1/p)),\quad f(0)=0.
$$
The constant depends on the fixed detector and the two sector values. In particular $\epsilon_z(h)\to0$ forces $p_x(h)=o(h)$. The message may carry an arbitrary classical measurement result when it is used.

### The silent transcript gives local effect bounds

Fix the public waveform $y$. In the compensated oscillator coordinates, undo the displacements for sector $z$. Its hidden state is now the two-mode squeezed state $|\Psi_\lambda\rangle$ of Section 104, with any other temporal modes and auxiliaries appended in a state common to the sectors. Denote the resulting joint vector by $\Psi$, using a purification of the auxiliary state if needed. The other sector has vector $\Psi+\delta_h$ where
$$
\delta_h=\sqrt h\,L\Psi+O(h),\qquad
L=\ell_A(x-z)G_A+\ell_B(x-z)G_B .
$$
Here $G_i=a_i^\dagger-a_i$ acts on the indicated signal mode. The norm error is uniform in $y$ because the common public displacement has been removed and the squeezed signal vector has finite second derivatives under displacement.

Along the fixed silent transcript the local decisions can be carried out separately, with each party seeing a prescribed incoming transcript. Summing over the parties' local private results gives a product effect $D_A\otimes D_B$ for silence. The conclusive effect on that transcript is $D_A\otimes E_B$ with $0\le E_B\le D_B$, since Bob may also condition on his private results. This is the product of local maps on a fixed no-message branch of a local measurement protocol. [Chitambar et al. on local instruments and classical communication](https://arxiv.org/abs/1210.4583).

Put $a(y)=1-\langle\Psi,D_A\otimes D_B\,\Psi\rangle$, the conditional probability of a nondefault message in sector $z$. Each of the two local non-silence effects $I-D_A$ and $I-D_B$ has expectation at most $a(y)$. The conclusive effect on the active transcripts is bounded by $I-D_A\otimes D_B$, which in turn is bounded by $(I-D_A)\otimes I+I\otimes(I-D_B)$. On the silent transcript the wrong-sector expectation of $D_A\otimes E_B$ is zero. Therefore the expectation of $I\otimes E_B$ is the expectation of $(I-D_A)\otimes E_B$ and is also at most $a(y)$.

Let $F$ be the total conclusive effect for the declaration. Error-free readout implies $F\Psi=0$ by positivity. Its probability in sector $x$ is $\langle\delta_h,F\delta_h\rangle$, bounded by the sum of the quadratic forms of $\delta_h$ against the three local effects just described. These bounds hold for almost every public waveform because its likelihood is positive in both sectors.

### Small local effects also suppress the displacement derivative

The signal marginal on either side is $\rho=(1-q)\sum_{n\ge0}q^n|n\rangle\langle n|$, with $q=\lambda^2\in(0,1)$. For any single-side effect $A$, let $p=\operatorname{tr}(A\rho)$ after averaging over the common auxiliary marginal. The reduced positive operator of $L\Psi$ on that side is bounded by a constant times $(N+1)\rho$ on the signal mode, with the auxiliary marginal tensored in. To check this on the signal, represent the two coefficients of $L\Psi_\lambda$ by $GT$ and $TG$ as in Section 105. Bounding the square of their linear combination by a constant times the sum of the two squares, and splitting each into raising and lowering terms, gives weighted number diagonals. For example $a^\dagger T(a^\dagger T)^*$ has diagonal $n q^{-1}\rho_{nn}$ and $aT(aT)^*$ has diagonal $(n+1)q\,\rho_{nn}$. For the products with $T$ on the left the diagonals are $n\rho_{nn}$ and $(n+1)\rho_{nn}$.

At any integer cutoff $n_0\ge0$, the diagonal entries of $A$ are between zero and one, so
$$
\operatorname{tr}(A(N+1)\rho)\le(n_0+1)p+\frac{q^{n_0+1}}{1-q}.
$$
Take $n_0=\lfloor\log(1/p)/\log(1/q)\rfloor$ for $p>0$. This gives an upper bound of constant times $f(p)$, with zero at $p=0$. Applying the resulting derivative bound to each of the three effects above and using the $O(h)$ norm remainder in $\delta_h$ gives the conditional success bound $C h f(a(y))+C h^2$.

### Passing to the public law and a communication budget

Let $\nu_x,\nu_z$ be the public waveform laws. In the fixed setting they are equal-covariance Brownian drifts. The likelihood ratio $U=d\nu_x/d\nu_z$ has $\|U-1\|_{L^2(\nu_z)}=O(\sqrt h)$ by the Gaussian exponential moment. Since $0\le a(y)\le1$, Cauchy–Schwarz gives
$$
\mathbb E_{\nu_x}a\le \mathbb E_{\nu_z}a+C\sqrt{h\,\mathbb E_{\nu_z}a}.
$$
The same argument allows independent shared randomness. Now $\mathbb E_{\nu_z}a=\epsilon_z(h)$, and concavity and monotonicity of $f$ give the claimed bound on $p_x(h)$.

As a consequence, consider the fresh-window architecture of Section 104 on $n=T/h$ windows through a fixed horizon $T$. Run each window's protocol on its own field modes and public record, with no earlier hidden data used in later windows. Set $\epsilon_j$ to its nondefault-message probability under the designated wrong sector. If $\sum_j\epsilon_j$ is bounded uniformly in $h$, then the shifted-law transfer terms have bounded sum as well, by $\sum_j\sqrt{h\epsilon_j}\le\sqrt{T\sum_j\epsilon_j}$. Jensen's inequality and the union bound give $O(h\log(1/h))$ probability of any exact declaration through $T$. More generally if the expected number of nondefault windows is $o(n)$ under the wrong sector, the probability of any exact declaration still tends to zero. A positive limiting probability in this architecture needs a nonvanishing density of windows with hidden communication.

This identifies a communication resource in the continuum readout from the original field. The positive-rate receivers of Sections 103–105 use an exchange or a hidden message on a nonvanishing fraction of the fine windows. The bound concerns readout from those fresh outgoing windows, including arbitrary local processing within each one. A receiver that retains quantum field data across windows belongs to a different protocol class.

## 107. The sparse-message bound is sharp, and storing the field changes the deadline result

Use the fixed-setting detector and full public side information of Sections 103–106. A rare photon-count message attains the small-window order in Section 106. Storing one temporal mode at each site permits a bounded-message declaration at a fixed later deadline. The bound on the initial rate still applies to a receiver with memory when the field is fresh at time zero.

### A rare photon-count message attains the window bound

In a window of length $h$, Alice sends a nondefault bit only when her compensated hidden mode has photon number
$$
n=n(h)=\left\lceil\frac{\log(1/h)}{\log(1/q)}\right\rceil,\qquad q=\lambda^2 .
$$
Time is in the fixed units of the detector. Bob uses the opposite-label null-space effects of Section 104 for this value of $n$. He accepts a label only on the nondefault bit. The effects annihilate both wrong-Alice vectors exactly for every $h$, including both Bob values.

To estimate success uniformly as $n$ grows, divide the unnormalized conditional vector $D(b)T_\lambda D(-a)|n\rangle$ by $\sqrt{1-q}\lambda^n$, with $a=\sqrt h\,\ell_A(x)$ and $b=\sqrt h\,\ell_B(x)$. Normal ordering gives the divided vector as
$$
v_{x,n}(h)
= e^{-(a^2+b^2)/2+ab\lambda}\,
  e^{(b-\lambda a)c^\dagger}e^{(a/\lambda-b)c}|n\rangle ,
$$
where $c$ is the lowering operator on Bob's oscillator. For example, moving the number weight through a creation operator contributes $\lambda$, and moving it through a lowering operator contributes $\lambda^{-1}$. The scalar $ab\lambda$ comes from commuting the two middle displacement factors. [Cahill and Glauber on normal ordering](https://doi.org/10.1103/PhysRev.177.1857).

For a linear combination $M=u c^\dagger+v c$ with $|u|+|v|=O(\sqrt h)$, successive applications on $|n\rangle$ give
$$
\|M^j|n\rangle\|\le (|u|+|v|)^j\sqrt{(n+j)!/n!}.
$$
Since $(n+j)!/n!\le(n+1)^j j!$, the series terms of order two and higher are $O(h(n+1))$ in norm whenever $h(n+1)$ is sufficiently small. Combining the two exponentials above introduces just a scalar of the form $1+O(h)$. Consequently
$$
v_{x,n}(h)=|n\rangle+\sqrt h\,\big(x_A A_n+x_B B_n\big)+O(h(n+1)),
$$
with uniform constants over the four sectors. Here $A_n,B_n$ are the divided-vector derivatives. The derivative coordinates in the two directions $|n-1\rangle,|n+1\rangle$ are obtained by the invertible map
$$
(\ell_A,\ell_B)\longmapsto(\ell_A/\lambda-\ell_B,\ \ell_B-\lambda\ell_A),
$$
then multiplying the coordinates by $\sqrt n$ and $\sqrt{n+1}$. Invertibility uses $0<|\lambda|<1$. For $n\ge1$, both $\|B_n\|/\sqrt{n+1}$ and $\operatorname{dist}(A_n,\operatorname{span}\{B_n\})/\sqrt{n+1}$ have positive lower bounds independent of $n$. They also have finite uniform upper bounds.

For each opposite-label span, use one divided vector and the difference of the two divided vectors divided by $\sqrt{h(n+1)}$ as its two basis vectors. The resulting projection differs from the projection onto $\operatorname{span}\{|n\rangle,B_n\}$ by $O(\sqrt{h(n+1)})$ in norm. Indeed the two leading basis vectors are orthogonal with lengths bounded away from zero, while the uniform errors after the division are $O(\sqrt{h(n+1)})$. Subtract the wrong-Alice vector with the matching Bob value before projecting a correct-Alice vector off the opposite-label span. The surviving squared norm is $\Theta(h(n+1))$, uniformly over the four sectors as $h(n+1)\to0$. Restoring the probability factor $(1-q)q^n$ now gives
$$
p_{\rm send}(h)=\Theta(q^n),\qquad
p_{\rm declare}(h)=\Theta\big(h(n+1)q^n\big).
$$
Our choice of $n$ gives $qh\le q^n\le h$. Thus $p_{\rm send}(h)=\Theta(h)$ and $p_{\rm declare}(h)=\Theta(h^2\log(1/h))$. This attains the order of the bound of Section 106 at a per-window communication probability of order $h$. Repeating independently in fresh windows with either sector prepared gives a bounded expected number of nondefault messages on a fixed horizon and total declaration probability $\Theta(h\log(1/h))$. The full public CP instrument is preserved by summing the hidden readout outcomes.

### One stored mode per site changes the fixed-deadline result

On a constant-probe interval ending at a prescribed time $T$, the sector dependence of the compensated hidden field lies in the normalized constant temporal mode at each site, as in Section 69. It is possible to retain this mode over many reporting windows with one oscillator of local quantum storage per site. For example, after elapsed time $s$, combine the current register with the normalized constant mode of the next interval of length $h$ by a local two-mode rotation. Retain the output annihilator
$$
\frac{\sqrt{s}\,b_{\rm stored}+\sqrt h\,b_{\rm new}}{\sqrt{s+h}} .
$$
It is exactly the normalized constant mode of the enlarged interval. The complementary mode is orthogonal. Induction shows that for any subdivision the final retained mode is the same normalized mode of $[0,T]$. Given the public waveform, orthogonal modes factor from this one and are sector independent. Their removal leaves the conditional signal state intact. This uses the temporal-mode description of quantum input and output fields. [Kiilerich and Mølmer](https://arxiv.org/abs/2003.04573).

At $T$ the receivers can compensate the stored modes using the public endpoints and run Section 104 with its fixed photon number one test. For any sufficiently small fixed $T>0$ this gives a strictly positive probability of an error-free mark with at most one additional transmitted bit. This probability depends on the fixed accumulation time and survives arbitrary refinement of the earlier reporting. One could instead use a sector-independent random deadline with support in such a range. A mark is available only upon readout of the accumulated modes after the necessary classical data are received.

The short-time bound of Section 106 nevertheless applies to the entire prefix $[0,t]$ for a receiver starting with sector-independent memory and acting only on the outgoing field. Any causal protocol through $t$ gives a local receiver on the field emitted by $t$, including its private stored modes. The whole prefix again has only one sector-dependent temporal mode per site. The effect of the fixed silent transcript still factors into local effects, since there are no incoming hidden messages along it. Thus the same estimate bounds the probability of a declaration by $t$ in terms of the probability of any nondefault transmission by $t$ in a wrong sector. This applies to finite-round prefix receivers and to causal receivers specified by local instruments with that silent-transcript factorization. If the first transmission is strictly after time zero almost surely, this communication probability tends to zero, and the initial declaration rate is zero even with quantum storage. If the probability of transmission by $t$ is $O(t)$, the prefix declaration probability is $O(t^2\log(1/t))$. The rare-count construction attains this order for a family of fixed deadlines tending to zero. Section 108 gives a single running receiver that attains the order at all short times.

## 108. One running receiver attains the sparse-message order at every short horizon

The upper bound of Sections 106–107 gives $O(t^2\log(1/t))$ probability of an exact declaration by time $t$ when the probability of any hidden transmission by $t$ is $O(t)$. The fixed-deadline family of Section 107 reaches this order when a separate receiver is chosen for each horizon. There is also a **single** causal receiver that reaches it for all short horizons at once, with one stored field mode per site and at most one additional transmitted bit per run. The fixed probes and full public side information are as in Section 107.

### Choose and store until one deadline

Use the time units of the detector, fix a sufficiently small $u_0<1$, and write $L(u)=\log(1/u)$ and $L_0=L(u_0)$. Draw a sector-independent shared deadline $\tau$ once at time zero. Its distribution on $(0,u_0]$ is
$$
\Pr(\tau\le u)=\frac{L_0}{L(u)},\qquad
w(u)=\frac{L_0}{u\,L(u)^2}.
$$
This is an ordinary probability density, with no atom at zero. For example, the two sites can set $\tau=\exp(-L_0/U)$ from a pre-shared uniform variable $U$. Retain the constant temporal mode of $[0,\tau]$ at each site as in Section 107. Make the single readout at the selected deadline, with the public endpoints through that deadline. No earlier hidden message is sent.

At deadline $u$, put $m(u)=\sigma uL(u)^2$ for a fixed $\sigma>0$ and take $u_0$ small enough that $0<m(u)<q$ throughout the range. Alice tests photon number
$$
n(u)=\left\lfloor\frac{\log(1/m(u))}{|\log q|}\right\rfloor .
$$
The geometric weight satisfies $q^{n(u)+1}<m(u)\le q^{n(u)}$, up to equality at a boundary. On this photon-number outcome, send the nondefault bit with independent probability $\eta(u)=m(u)/q^{n(u)}$. Otherwise remain silent. Bob uses the opposite-label null-space effects for this $n(u)$ and accepts only if the bit arrives. The extra random acceptance fixes the leading message probability despite the integer-valued photon threshold. The effects give an exact label in every conclusive branch. The public amplitudes remain those of the original detector when the hidden outcomes are discarded.

### Message probability and declaration law

Uniformly over the four prepared sectors, the divided count vector in Section 107 has squared norm $1+O(u(n(u)+1))$. Therefore the probability of transmitting at the selected deadline, conditional on $\tau=u$, is
$$
(1-q)m(u)(1+o(1)).
$$
Write $\alpha_n$ for the $n$th contribution to the initial declaration rate in Section 105 when that number alone is accepted. The uniform estimates of Section 107 give the declaration probability conditional on $\tau=u$ as
$$
\eta(u)\,u\,\alpha_{n(u)}(1+o(1)),\qquad
\lim_{n\to\infty}\frac{\alpha_n}{n q^n}
=C_*=\gamma_A\,\frac{(1-q)^2(1+q)}{1+q^2}.
$$
For the relative error in the first formula, the leading projected vector has norm of order $\sqrt{u(n+1)}$ after division by the geometric weight, while the error is $O(u(n+1))$. The ratio tends to zero for $n=n(u)$. The limit in the second formula is obtained directly from the summand in Section 105. Finally $n(u)/L(u)\to1/|\log q|$.

Averaging over the one deadline, the probability of any hidden transmission by $t$ in every prepared sector satisfies
$$
\epsilon(t)\sim L_0(1-q)\sigma t.
$$
For either correct Alice label in its prepared sector, the probability of declaring it by $t$ satisfies
$$
p_{\rm declare}(t)
\sim\frac{L_0\sigma C_*}{|\log q|}\int_0^t u L(u)\,du
\sim\frac{L_0\sigma C_*}{2|\log q|}\,t^2\log(1/t).
$$
The averaged declaration-time law is absolutely continuous on $(0,u_0]$, with an additional no-declaration outcome. The same receiver is used for every horizon. Each run makes at most one attempt and sends at most one nondefault bit, and the initial probability of a hidden transmission has a finite linear slope. The rate of exact declarations at the fresh start is zero, with the sharp next order from Section 106.

### Instrument and timing

For each sampled deadline, the receiver acts only on modes that have already left the detector. At cut times earlier than the deadline, the declaration record is empty. At and after the deadline the conditional maps are the terminal maps of Section 107 followed by the fixed public evolution on later modes. They define a causally consistent family at all horizons, and integrating over the independent schedule preserves complete positivity. Summing the declaration labels and the inconclusive outcome recovers the full public path instrument. This is an independent classical choice of when to apply a local instrument with communication. [Chitambar et al.](https://arxiv.org/abs/1210.4583).

The formulas take the reporting deadline to include the availability of the public endpoint data and the hidden bit. With a fixed delivery delay the physical declaration time is shifted and there are no Bob declarations before that delay. The matching asymptotic is for the unconditional law over the shared deadline. Conditional on its sampled value there is one scheduled attempt, with no continuous attempt clock within that run.

## 109. A positive-rate receiver using only local public records

The receivers of Sections 103–108 use the full public waveform for compensation. In the original fixed-setting detector of Section 69, a positive rate of exact declarations is also possible with each site seeing **only its own public waveform**. The sites share their fixed receiver design. Alice sends one bit per reporting window to say whether both of her local projections succeeded. Bob declares Alice's binary probe value from that bit and his two hidden modes.

### Two local projections cancel the missing public endpoint

Split a reporting window of length $h$ into two equal subintervals of length $s=h/2$. For each, rescale the constant temporal modes and the public increments by $1/\sqrt s$. Write the normalized public endpoints as $z=(z_A,z_B)$. Conditional on $z$ and sector $x$, the two hidden modes are in the real pure Gaussian of Section 69 with mean $m=HC^{-1}(z-\sqrt s\,x)$ and position covariance $S=s_0(I-rJ)$, where $s_0=(1-2r^2)/(1-r^2)$. The other conditional temporal modes factor and are not measured here.

In subinterval $i$ Alice tests the rank-one projection onto a real Gaussian wavefunction with position variance $\omega_i>0$ and center
$$
c_i(z_A)=\frac{1-r^2\eta_i}{\eta_i(1-r^2)}\,z_A,
\qquad
\eta_i=\frac{s_0}{s_0+\omega_i}.
$$
Take $\omega_1\ne\omega_2$. Integrating the product of the two real Gaussian wavefunctions gives Bob, on Alice's yes result, a pure Gaussian of position variance
$$
v_i=S_{BB}-\frac{S_{BA}^2}{S_{AA}+\omega_i}=s_0(1-r^2\eta_i)
$$
and mean $m_B-r\eta_i(c_i-m_A)$. These formulas follow by completing the square in Alice's coordinate in the wavefunction amplitude. [Giedke and Cirac on Gaussian operations](https://arxiv.org/abs/quant-ph/0204085).

Define
$$
a_i=\frac{r(1-r^2\eta_i)}{1-r^2},\qquad b_i=\frac{r^2(1-\eta_i)}{1-r^2}.
$$
Expanding $m_B-r\eta_i(c_i-m_A)$ cancels its $z_A$ term exactly. The conditional mean is $-b_i z_B+\sqrt s(-a_i x_A+b_i x_B)$. Bob can therefore remove the known offset using only $z_B$. When both Alice tests succeed, his normalized two-mode wavefunction $\psi_x(h)$ after these offsets has the two position means $\sqrt s(-a_i x_A+b_i x_B)$. It is independent of both public endpoints. The Alice yes amplitudes remain in the joint outcome probability.

The two response columns $(-a_1,-a_2)^\top$ and $(b_1,b_2)^\top$ are independent. In fact $b_i/a_i=r(1-\eta_i)/(1-r^2\eta_i)$ is strictly decreasing in $\eta_i$. This gives two independently varying quantum displacements on Bob's side using two projections with different widths.

### Exact declarations and their initial rate

Bob projects off the two possible wrong-Alice vectors exactly as in Section 104. For Alice label $d$, his effect is one half the complement of the projection onto the two $\psi_x(h)$ with Alice label $1-d$. The sum of the two effects is bounded by $I$. Accept a Bob label only when Alice's joint yes bit arrives. This is error-free for every public waveform and either Bob probe value.

In Hilbert norm $\psi_x(h)=\psi_*+\sqrt h(x_A W_A+x_B W_B)+O(h)$, where $\psi_*$ is the centered product of the two real Gaussians. The vectors $W_A,W_B$ are orthogonal to $\psi_*$ and independent. They are obtained from the two response columns by the independent displacement derivatives of the two modes and the factor $1/\sqrt2$. The same divided-difference argument as in Section 104 shows that the limiting wrong-label span is $\operatorname{span}\{\psi_*,W_B\}$. Thus the conclusive probability conditional on the joint yes bit and a prepared sector is
$$
h\beta+O(h^{3/2}),\qquad
\beta=\tfrac12(\Delta x_A)^2
   \big\|(I-P_{\operatorname{span}\{\psi_*,W_B\}})W_A\big\|^2>0 .
$$
Let $g_0(z^{(1)},z^{(2)})$ be the probability of Alice's joint yes result with zero sector displacement in both subintervals. The Gaussian overlap is positive at every public pair, so its mean $\bar g$ under the centered Gaussian public reference is positive. In a prepared sector, normalized public endpoints converge to that same reference as $h\to0$ and the conditional joint yes probability converges to $g_0$. The functions are bounded by one. Taking expectations gives a strictly positive initial declaration rate $\alpha=\beta\bar g$, common to all four sectors.

### The public instrument and the limit with repeated windows

Only outgoing hidden modes are measured. Discarding the extra readout therefore leaves the public CP maps unchanged, including the off-diagonal sector blocks. To see the marked limit on those blocks, let $c_x(h,z)$ be the real positive joint yes amplitude at the two public endpoints $z$. Each factor is the square root of a constant times a Gaussian in the difference of the test center and the local mean. The square roots have bounded derivatives in those differences. In particular $c_x(h,z)=\sqrt{g_0(z)}+O(\sqrt h)$ uniformly in $z$ and the finite set of sectors.

Within the face of a conclusive label, Bob's effect gives $\langle\psi_{x'}(h),E_d(h)\psi_x(h)\rangle=h\beta+O(h^{3/2})$ by the same projected-vector estimate. Outside that face it gives zero. Hence the full normalized hidden coefficient of label $d$ is $h\beta g_0(z)+O(h^{3/2})$ on its face and zero off it. Subtract the two label matrices from $C(h)$ of Section 101 to obtain the no-declaration coefficients for the window. These coefficients multiply across successive windows, along with the unchanged public amplitudes.

On a uniform mesh under the centered public reference, the $g_0(z_j)$ of the windows are independent with the same mean $\bar g$. The partial sums $h\sum_{j\le t/h}(g_0(z_j)-\bar g)$ converge uniformly on a bounded time interval to zero in $L^2$ by the maximal inequality for martingale sums, since their final variance is $O(h)$. The window coefficient remainders have total absolute bound $O(\sqrt h)$. Taking products for no declaration and summing over the first declaration window now gives the fixed-probe continuum jump instrument with rate $\alpha$ and mark maps $\rho\mapsto\alpha P_{A,d}\rho P_{A,d}$ per unit time. In the sums, continuous functions of the announcement time converge by the uniform convergence of the cumulative Riemann sums. For each block the public likelihood factor on the full horizon is integrable and the normalized coefficient products are bounded. This gives joint convergence with the public path as well. In each prepared sector the limiting first accepted mark has an exponential time of rate $\alpha$ and the correct Alice value.

This construction uses two hidden temporal modes per site in each reporting window and one classical bit at the cut. The fixed setting pair is known in advance. At a positive communication delay the physical announcement at Bob includes that delay. The result removes access to the other site's public waveform for this fixed-setting readout while retaining the original system–field coupling.

## 110. One receiver for all four settings without exchanging setting labels

Keep the single four-channel squeezed resource of Section 47. Each site knows its own setting and has access to its own public path. Alice and Bob share a receiver design, with no setting announcement. Four subintervals per reporting window and one Alice-to-Bob flag suffice for a positive rate of exact declarations of Alice's binary probe label for **each of the four actual setting pairs**. The flag states whether her projections succeeded. It may be statistically informative about her setting.

### The four conditional geometries

Use settings $a,b\in\{0,1\}$. At each site choose its hidden direction by rotating the corresponding public unit vector by $+\pi/2$. Put $\delta=\angle B_b-\angle A_a$ and
$$
\rho=\sqrt2r\cos\delta,\qquad \sigma=\sqrt2r\sin\delta.
$$
Then $\rho,\sigma\in\{r,-r\}$, and $\sigma/\rho=(-1)^{a+b}$. In the order Alice and Bob for both pairs of channels, the public covariance is $C=I+\rho J$, the hidden covariance before conditioning is also $C$, and the hidden-to-public covariance is
$$
H=\sigma\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
$$
Here the orientation of Bob's hidden mode differs by a sign from the example in Section 69 for the first setting pair. Consequently the conditional hidden covariance is $S=C-HC^{-1}H^\top=s_0 C$ with $s_0=(1-2r^2)/(1-r^2)$.

For a subinterval of length $s$ rescale the endpoints and the hidden modes as in Section 109. Write $e=z-\sqrt s\,x$. The hidden means conditioned on the public endpoints are
$$
m_A=\frac{\sigma(e_B-\rho e_A)}{1-r^2},\qquad
m_B=-\frac{\sigma(e_A-\rho e_B)}{1-r^2}.
$$
Alice projects onto a real Gaussian wavefunction of variance $\omega>0$ and center
$$
c(z_A)=\frac{\sigma}{\rho}\frac{1-r^2\eta}{\eta(1-r^2)}z_A,\qquad
\eta=\frac{s_0}{s_0+\omega}.
$$
For the correct pair of signs, the conditional mean $m_B+\rho\eta(c-m_A)$ on Bob's side has no contribution from $z_A$. Completing the square as in Section 109 gives its variance $v=s_0(1-r^2\eta)$ and its mean
$$
\frac{\sigma\rho(1-\eta)}{1-r^2}z_B
+\sqrt s\left[\frac{\sigma(1-r^2\eta)}{1-r^2}x_A
             -\frac{\sigma\rho(1-\eta)}{1-r^2}x_B\right].
$$

### The flag and decoder

Divide a length-$h$ window into four equal subintervals, two assigned to each guessed Bob setting $k\in\{0,1\}$. Use two distinct positive projection widths in each assigned pair. Throughout the window the real settings $a,b$ are held fixed. In the pair assigned to $k$, Alice uses her actual $a$ and the guessed $k$ in the center formula. She sends one flag for success of all four projections. Bob retains the two modes assigned to his actual $b$. Conditional on the full public record and both sector values, the Gaussian modes in the four subintervals factor. Therefore on the success flag the two kept Bob modes are exactly the product states given by the two displayed mean formulas for $(a,b)$. The other tests contribute only positive scalar amplitudes on the kept modes. This conditional calculation does not supply Bob with Alice's public observations.

Given his two kept endpoint values $z_B$, Bob can compute these normalized pure states for both possible Alice settings, both labels at Alice, and both values of his probe. For each Alice setting he uses the known binary probe spectrum and interprets label $0$ or $1$ in that spectrum. For a proposed label $d$ let $Q_{1-d}$ project onto the span of all four candidate states with the opposite label, over Alice's two settings and Bob's two probe values. Bob's two effects are $(I-Q_{1-d})/2$. Accept the result only on the success flag. Each accepted label is error-free for every public waveform in every actual setting pair. The decoder uses his own setting and own endpoints together with the flag.

### Why the rate remains positive with the extra wrong alternatives

Fix Bob's setting and his two kept endpoint values. At $h=0$ the two possible Alice settings give Gaussian bases $\psi_0,\psi_1$ of the same shape. Their centers are opposite vectors because $\sigma\rho=r^2(-1)^{a+b}$. They are distinct except when both kept endpoint values vanish, a public null event. In the expansion about each $\psi_a$, let $W_{A,a}$ and $W_{B,a}$ denote the order-$\sqrt h$ derivatives with respect to the two probe values. For each $a$ these derivatives are independent and orthogonal to $\psi_a$. Indeed the two mean response rows have different ratios since the widths are distinct, and the displacement derivatives of the two modes are independent.

For either opposite label, in each Alice-setting pair retain one candidate and replace the other with its divided difference in the Bob value. At $h=0$ the resulting four-vector frame spans
$$
\mathcal V=\operatorname{span}\{\psi_0,W_{B,0},\psi_1,W_{B,1}\}.
$$
The frame is independent and neither $W_{A,a}$ belongs to $\mathcal V$. To verify this, the vectors at either center are polynomials of degree at most one times the corresponding Gaussian. The quotient of the Gaussians at the distinct centers is a nonconstant exponential of a linear form. An affine polynomial times that exponential can equal an affine polynomial everywhere only if both vanish, by restricting to lines in the exponential direction. Thus the two spaces of such vectors at the two centers have zero intersection. Within each center the two probe derivatives are independent.

Subtract from the true-label vector the wrong-label vector for the same Alice setting and the same Bob value. The surviving projected norm gives a conditional declaration probability, given Alice's flag and the public waveform, with leading coefficient
$$
\beta_{ab}(z_B)=\tfrac12(\Delta x_{A,a})^2
            \|(I-P_{\mathcal V})W_{A,a}\|^2>0
$$
for almost every $z_B$. The coefficient is the same for both prepared Alice labels and both Bob probe values at fixed settings. The subtraction also bounds the probability by $O(h)$ uniformly in $z_B$, even near coincident centers: the difference compares translations of the same Gaussian with a displacement difference of order $\sqrt h$, independent of its center.

Write $g_{ab}(z)>0$ for the limiting probability of Alice's flag at centered normalized public endpoints $z$ with zero probe displacement. It is the product of four positive Gaussian overlaps. Rescaling to the centered Gaussian public reference and using the uniform probability bound gives the common rate $\alpha_{ab}=\mathbb E[\beta_{ab}(z_B)g_{ab}(z)]>0$ in each pair. This rate applies to the original detector and uses no setting-dependent preparation at the source.

The public path instrument is unchanged after discarding the hidden outcomes, since the measurements act on the outgoing unreported field. On each accepted face the normalized hidden coefficient matrix divided by $h$ tends pointwise almost surely to the common coefficient $\beta_{ab}(z_B)g_{ab}(z)$. The matching-wrong-vector bound and Cauchy–Schwarz give a uniform bound on all entries after division by $h$. Thus this convergence also holds in $L^1$ under the public reference. On repeated windows with fixed settings the cumulative centered terms converge uniformly in probability to zero by the maximal inequality used in Section 109. Summing the $L^1$ remainders over the windows gives $o(1)$ on bounded horizons. Products for no declaration and Riemann sums for the first declaration window therefore give the continuum jump instrument of Section 109 at rate $\alpha_{ab}$, jointly with the public waveform.

The same rules can be used after a common reporting cut at which the parties choose fresh settings locally. At each finite mesh, these choices can depend on their own earlier public records. The exact window instrument and its public marginal then compose with the existing local setting procedure. The convergence statement applies on fixed-setting intervals and to finite concatenations on a prescribed schedule with settings held fixed between its cuts. Section 111 extends the convergence argument to predictable local setting feedback with a convergent selected-history approximation. As before the remote declaration is available only after the flag can arrive.

## 111. Predictable local setting feedback for the exact declaration instrument

Use the all-setting receiver of Section 110 on a finite-dimensional probe space. Each setting has a fixed bounded local binary probe and its spectral projectors. Probes for different settings at one site may fail to commute. The settings and any future switches use only the respective site's public waveform, so the subsequent public procedure is the same on branches with and without a declaration. We track the first accepted mark.

Work on the common centered four-channel Brownian reference $Y$ of Section 48, with covariance $\Gamma$. Assume elementary private local controllers are implemented at common window boundaries using their own selected histories, and their setting processes converge in $dt\,d\nu_\Gamma$ measure to a predictable setting process realized by the limiting selected-history rule. This is a condition on the feedback approximation. A delayed threshold example below verifies it directly. Section 112 verifies it for the immediate threshold rule. No convergence in variation between different projected waveform covariances is needed.

### A stochastic equation for the two parts of the instrument

Write $R_t$ for the selected rows, $C_t=R_t\Gamma R_t^\top$, and $dZ_t=R_t\,dY_t$. Let $X_i(t)$ be the local probe chosen at time $t$, $T_t=R_t\Gamma^{-1}R_t^\top-C_t^{-1}$, and
$$
G_{j,t}=\tfrac12\sum_i(C_t^{-1})_{ji}X_i(t),\qquad
D_t=\sum_{j,k}(C_t)_{jk}G_{j,t}G_{k,t}.
$$
The public drift and noise coefficients on a system operator $S$ are
$$
\begin{aligned}
\mathcal L_t(S)&=\sum_{j,k}(C_t)_{jk}G_{j,t}S G_{k,t}
       -\tfrac12\{D_t,S\}-\tfrac18\sum_{i,l}(T_t)_{il}[X_i(t),[X_l(t),S]],\\
\mathcal B_{j,t}(S)&=\{G_{j,t},S\}.
\end{aligned}
$$
The double commutator is the unreported Gaussian dephasing. On joint probe blocks it gives the factor of Section 47. For the actual pair $(a_t,b_t)$ write $\mathcal J_{d,t}(S)=\alpha_{a_t b_t}P_{A,d}(t)S P_{A,d}(t)$ for label $d$ as in Section 110.

Let $U_t$ be the unnormalized output density for the public path and no declaration through $t$. For continuous bounded functions $f_d$ of the first-declaration time, let $V_t$ be the unnormalized output with that declaration weighted by $f_d$. Then
$$
\begin{aligned}
dU_t&=\left(\mathcal L_t(U_t)-\sum_d\mathcal J_{d,t}(U_t)\right)dt
          +\sum_j\mathcal B_{j,t}(U_t)\,dZ_j(t),\\
dV_t&=\left(\mathcal L_t(V_t)+\sum_d f_d(t)\mathcal J_{d,t}(U_t)\right)dt
          +\sum_j\mathcal B_{j,t}(V_t)\,dZ_j(t).
\end{aligned}
$$
The initial densities are the input for $U$ and zero for $V$. Setting all $f_d$ to one gives the public density $U+V$ with drift $\mathcal L$ and the same noise coefficient. The equations use the reference-probability description of an unnormalized quantum filter. [Bouten, van Handel and James](https://arxiv.org/abs/math/0601741).

### Convergence of the actual window receivers

For one window of length $h$, let $\mathcal P_h$ be the total public density update and $\mathcal M_{h,d}$ its accepted-label refinement, under the four-channel Brownian reference with the fixed settings of that window. A common endpoint likelihood multiplies the hidden coefficient matrices of Section 110. The normalized hidden coefficients divided by $h$ are uniformly bounded and converge pointwise almost surely. They thus converge in conditional $L^2$, uniformly over the finite setting menu. The public Gaussian Kraus multiplier tends to the identity in every finite moment, uniformly on this menu. As a result the accepted update has the expansion
$$
\mathcal M_{h,d}=h\mathcal J_d+h\Xi_d+e_{h,d},
\qquad
\mathbb E[\Xi_d\mid\mathcal F_{\rm start}]=0,\qquad
\|e_{h,d}\|_{L^2\mid\mathcal F_{\rm start}}=h\,o(1).
$$
Here $\Xi_d$ is the bounded mean-zero part of the coefficient $\beta_{ab}(z_B)g_{ab}(z)$ times the projection map for that label. Operator norms for these estimates may be taken on the finite-dimensional space of system superoperators. Conditional on the past the current normalized increments have the centered Gaussian law for the selected pair. The bound therefore holds as well for locally chosen settings at the start of the window.

For constant selected probes the public update is the exact flow of $dS=\mathcal L(S)\,dt+\sum_j\mathcal B_j(S)\,dZ_j$ on the window. The public Gaussian multiplier and hidden dephasing commute in the joint sector representation on that window. Its Euler increment has conditional $L^2$ error $O(h)$ and conditional mean error $O(h^2)$, by one iteration of the Itô integral equation and the bounded coefficients. At grid cuts the exact no-declaration update is $\mathcal P_h-\sum_d\mathcal M_{h,d}$. The weighted declared part propagates by $\mathcal P_h$ and receives the influx $\sum_d f_d(t_{\rm end})\mathcal M_{h,d}$ applied to the no-declaration input.

These recursions are Euler updates of the displayed equations, plus the window errors. For a positive input and nonnegative bounded weights, both parts are bounded in positive order by a constant times the total public density. That density has uniformly bounded second moments from the exact window flow with bounded coefficients. This also gives bounds for signed weights by linear decomposition. The accumulated conditional-mean errors are $o(1)$ in $L^2$. The centered errors, including $h\Xi_d$ applied to the history-dependent input at the left endpoint, have total conditional second moment of order at most the mesh after expectation. The martingale maximal inequality and discrete Gronwall therefore give convergence at the grid cuts in $L^2$, uniformly in time, to the equations with the step controllers. In this estimate the coefficients of the comparison equations are evaluated on the same reference history as those of the discrete receiver. Errors from evaluating the continuous $f_d$ at the right endpoints vanish by uniform continuity.

For the passage from step controllers to the limiting controller, all coefficients, including the diffusion coefficients written against $dY$ via $R$, are bounded and converge in $dt\,d\nu_\Gamma$ measure. Itô isometry, the maximal inequality and Gronwall give $L^2$ stability of the two linear systems. For example the error terms containing coefficient differences applied to the limiting density tend to zero by boundedness and the finite second moment of that density. The public projections $Z$ converge uniformly in probability on the reference. Testing against a bounded continuous functional of the public path and the time test $f_d$ therefore gives convergence of the joint output “public path, first label and time, system state” on these tests, including the no-declaration branch. Trace-norm convergence of the tested maps and control of finite system matrix units extend the statement to arbitrary reference systems. Positivity and normalization follow from the exact instruments, as does recovery of the unmarked public procedure after discarding the first declaration.

### A local threshold rule that satisfies the approximation condition

For example, fix $\delta>0$ and let each site choose setting $1$ at $t$ when its own public coordinate at time $(t-\delta)_+$ exceeds its fixed threshold, and setting $0$ otherwise. The initial interval of length $\delta$ uses the deterministic start value. Solve for the two selected paths on successive intervals of length $\delta$ on the same four-channel reference. On each such interval the controls are already determined by the preceding histories, so the stochastic integrals define the next portions without an implicit feedback problem.

On the window mesh, use the same delayed rule at left endpoints. Inductively, if the mesh paths converge uniformly in probability on the preceding delay interval, the delayed coordinates evaluated at the mesh cut converge in probability at each interior time of the next interval. This uses continuity of the limiting paths and the fact that the delay crosses only into already controlled times, apart from a boundary strip of length at most the mesh. Each local selected coordinate is a scalar Brownian motion under the centered reference, since its unit local row gives quadratic variation $t$. Thus at positive delayed times the probability of equality to the threshold is zero. The binary settings converge in $dt\,d\nu_\Gamma$ measure by bounded convergence. The stochastic-integral maximal inequality then gives uniform path convergence for the next portion, closing the induction. Such a threshold rule can have infinitely many switches after a crossing, and the marked instrument still has the continuum limit above.

The construction uses only local public histories for the settings and the flag for the remote declaration. It keeps the fixed reporting-time convention of Section 110, including any flag delivery delay in the time of physical disclosure.

## 112. Immediate local threshold switching has a realized continuum limit

Section 111 gave a delayed threshold example. For the four-channel detector, delay is also dispensable at the level of the ideal setting rule. Let each site choose setting $1$ when its own current selected public coordinate is strictly above a fixed threshold and setting $0$ otherwise. On every deterministic reporting mesh, take this decision at the left endpoint and hold it for the window. Under the common four-channel reference these selected paths converge uniformly in probability, and the setting indicators converge in $dt\,d\nu_\Gamma$ measure. This verifies the approximation condition of Section 111 for the immediate rule. The construction concerns the setting decision from a site's own continuous public record. The time of remote flag delivery is a separate part of the reporting convention.

### Well-posedness on the same detector noise

At site $i$ let $W_i^0,W_i^1$ be the two candidate local projections of the centered four-channel $Y$. In this detector the two local directions are orthogonal and both have unit variance. The intended reference equation is
$$
dZ_i(t)=\mathbf1_{\{Z_i(t)>\theta_i\}}\,dW_i^1(t)
       +\mathbf1_{\{Z_i(t)\le\theta_i\}}\,dW_i^0(t).
$$
The indicator is predictable since it is a Borel function of a continuous adapted process. Set $M_i=(W_i^1+W_i^0)/2$ and $N_i=(W_i^1-W_i^0)/2$. With $\operatorname{sgn}(0)=-1$, the equation is $dZ_i=dM_i+\operatorname{sgn}(Z_i-\theta_i)dN_i$. The two local martingales are strongly orthogonal and both have quadratic variation $t/2$. Pathwise uniqueness follows from the perturbed Tanaka theorem, with $M_i$ the dominating additive martingale. Cross-site correlations do not alter these local bracket identities, so coordinatewise uniqueness gives uniqueness for the pair driven by the same $Y$. [Prokaj, Theorem 2](https://arxiv.org/abs/1104.0740).

More generally, for two unit-variance local choices with correlation $\kappa$, the same sum and difference have brackets $(1+\kappa)t/2$ and $(1-\kappa)t/2$, with cross bracket zero. The same uniqueness proof holds for $-1<\kappa<1$. At $\kappa=1$ the two choices coincide. This identifies the role of a nonzero additive component in the local threshold rule.

### Verifying the approximations

For a mesh with left endpoints $\pi_n(t)$, use the current value $Z_i^{(n)}(\pi_n(t))$ in its setting indicator. Between cuts keep the continuous stochastic integral against the selected row of $Y$. Every mesh coordinate $Z_i^{(n)}$ is a Brownian motion under the reference because its bracket is $t$ and its start is zero. Take the joint laws of any two subsequences of mesh paths together with $Y$. They are tight in continuous path space by tightness of the individual Brownian coordinates.

In a uniform-path representation of any joint subsequential limit, each limiting selected coordinate is also Brownian and spends zero Lebesgue time at the threshold. Hence each left-endpoint threshold indicator tends to its limiting threshold indicator for almost every time, almost surely in this representation. This follows from uniform convergence of the paths, continuity of the limit and vanishing mesh. The cross-covariation integrals of each mesh coordinate with $Y$ converge uniformly by dominated convergence: their integrands are just the corresponding row of the setting-dependent matrix $R\,\Gamma$.

To identify the limits, test the martingale identities for $Y$, each selected coordinate, its squared coordinate minus $t$, and its products with $Y$ minus those cross-covariation integrals. One can test jointly against bounded continuous functions of all earlier coordinates in the two meshes and $Y$. The original identities hold because both meshes use the same raw past. Uniform Brownian moment bounds allow passage to the limit in these tests. Thus in the joint limiting filtration $Y$ is still Brownian with covariance $\Gamma$, and each limiting selected coordinate has bracket $t$ and the required cross bracket with $Y$. Subtracting its stochastic integral in the proposed equation gives a continuous local martingale with zero bracket, so both subsequential limits solve the equation with the same $Y$.

Pathwise uniqueness makes every such joint limit diagonal in the selected paths. By the diagonal criterion of Gyöngy and Krylov the mesh paths converge in probability on the original reference. The limit is adapted there, since each mesh is adapted. The same occupation argument then gives convergence of the settings in $dt\,d\nu_\Gamma$ measure on that reference. Each limiting setting is a function of its own selected path as required. [Gyöngy and Krylov on strong approximation](https://arxiv.org/abs/2107.14384).

Consequently the exact-outcome receiver converges under this immediate feedback in the joint tests of Section 111, for the public waveform, first accepted label and time, and system output. Summing the extra declaration outcomes gives the original public procedure for the same feedback.

### Two limits of the statement

If the local choices are antipodal, the additive component disappears. Starting at the threshold, the equation becomes the ordinary Tanaka equation $dZ=\operatorname{sgn}(Z)\,dW$. In its own driving Brownian filtration it has no strong solution. Indeed a solution is Brownian, and Tanaka's formula gives $W_t=|Z_t|-L_t^0(Z)$, a functional of $|Z|$. Reflection sends $Z$ to $-Z$ and leaves this driving path unchanged, so the sign at a positive time is conditionally symmetric given the entire driving path. Strong measurability in $W$ would contradict that conditional law. The mesh rule in this antipodal example uses only $W$. An in-probability subsequential limit on the same reference would be measurable with respect to $W$ and would solve the equation by the bracket argument, so such convergence fails. [Prokaj on the unperturbed Tanaka equation](https://arxiv.org/abs/1104.0740).

Even with the original orthogonal detector, convergence on the common reference does not imply full-waveform variation convergence. Fix Bob at setting $1$, put Alice's threshold and start at zero, and let her use immediate threshold switching. The limiting cross covariation has derivative $+r$ when Alice is below threshold and $-r$ when she is above. Both signs occur on intervals arbitrarily close to the start almost surely because her reference coordinate is Brownian. In contrast, each mesh run has linear cross covariation on its deterministic first window. Linearity there is an event of the observed two public paths, using a measurable quadratic-covariation version, with probability one on that mesh and zero in the continuum. The event probabilities persist in the physical public laws by absolute continuity with respect to the corresponding projected reference laws. This gives full-waveform TV equal to one at every mesh, alongside the joint weak marked-instrument convergence proved here.

## 113. Immediate local feedback may use the first exact declaration

Use the all-setting receiver of Section 110 with immediate threshold controllers as in Section 112. Alice keeps the same public-only rule throughout. Bob initially uses his own public coordinate with threshold $\theta_\varnothing$. After his first accepted label $d$, he switches to threshold $\theta_d$ on that same coordinate, or to a fixed setting. No other party needs the accepted label. The controller holds its current setting over each reporting window, and the new rule begins at the next window after acceptance at the cut. The joint instrument of public paths, first declaration and final quantum state has a continuum limit against bounded continuous path and time tests. This feedback uses the time when Bob receives the declaration, with the reporting-time convention of Section 110.

### The public continuation following an inserted declaration

Fix a terminal time $T$. On the common centered four-channel reference, first run the policy in which the declaration has yet to arrive. Denote that public path by $Z^\varnothing$, and denote the no-declaration density of Section 111 by $U$. For a hypothetical first label $d$ at time $s$, write $Z^{s,d}$ for the public path when Bob switches to his new threshold at $s$, and $\Phi^{s,d}_{s,T}$ for the public CP density propagator from $s$ to $T$ on that path. Up to $s$ this path agrees with the one before disclosure, by pathwise uniqueness. In the finite mesh use the right endpoint $r_h(s)$ of the window containing $s$ and make the hypothetical switch at $r_h(s)$.

These continuation paths and propagators have measurable versions on the product of the raw reference space and the time parameter with Lebesgue measure. One way to construct them is to use a reference uniform time in $[0,T]$, independent of $Y$, as a parameter in the initial filtration. In the joint limit argument of Section 112, weak limits preserve the Brownian martingale identities with this parameter present. For the threshold condition, discard the single time $s$ and the times at which a limiting local Brownian coordinate equals the old or new threshold. They have zero Lebesgue measure. The same bracket calculation and pathwise uniqueness before and after the one switch give the diagonal limit. This can be applied to both meshes with the same parameter, so it gives convergence in probability on the product reference of $Z^{h,s,d}$ to $Z^{s,d}$ in the uniform path metric, and convergence in measure of the selected rows. Fixed post-declaration settings make this calculation simpler by removing the subsequent threshold test. These arguments use the perturbed Tanaka uniqueness result for the local drivers. [Prokaj](https://arxiv.org/abs/1104.0740).

The public propagators converge in $L^2(ds\,d\nu_\Gamma)$ by the linear stochastic stability estimate of Section 111. They can be computed as identity up to their starting time, with zero drift and diffusion there. Replacing $r_h(s)$ by $s$ then adds a set of coefficient differences of time measure at most the mesh. Their moments are bounded at any finite order on $[0,T]$, by boundedness of the public drift and diffusion coefficients on the fixed probe space.

### The mark kernel and its window approximation

The limiting accepted branch tested against a bounded continuous $f_d(s,Z)$ is
$$
\int_0^T\mathbb E_{\nu_\Gamma}\!\left[
 f_d(s,Z^{s,d})\,\Phi^{s,d}_{s,T}\!\left(\mathcal J^\varnothing_{d,s}(U_s)\right)
\right]ds .
$$
Here $\mathcal J^\varnothing_{d,s}$ uses the settings before disclosure, as in Section 111. The branch with no declaration is the original no-declaration output $U_T$ tested on $Z^\varnothing$. These formulas retain the path-dependent public update after the first mark.

In the finite instrument the contribution from the window starting at $t_k$ is the same expression with the mark placed at its right endpoint, the continuation propagator on the corresponding mesh policy, and the window accepted map $\mathcal M_{k,d}$ in place of $ds\,\mathcal J^\varnothing_{d,s}$. Its input is the mesh no-declaration density at $t_k$. The pre-declaration recursion is independent of the later choice of threshold, so Section 111 gives convergence of this density. The expansion of the accepted map has the form
$$
\mathcal M_{k,d}/h=\mathcal J^{h,\varnothing}_{d,t_k}+\Xi_{k,d}+e_{k,d},
$$
where $\mathcal J^{h,\varnothing}_{d,t_k}$ uses the pre-declaration mesh settings, $\Xi_{k,d}$ are bounded superoperators of conditional mean zero and $e_{k,d}\to0$ in conditional $L^2$ uniformly over the setting pairs. Under the product reference the pre-declaration jump map at the left endpoint converges to the one at the inserted time. Indeed the pre-declaration selected paths converge uniformly in probability and have zero occupation time at the thresholds. Together these give convergence of the terms with $\mathcal J^\varnothing$ in the displayed integral. The terms with $e_{k,d}$ tend to zero by Cauchy–Schwarz and the uniform moment bounds.

The continuation is a function of future public increments, so its weight in this sum need not be predictable at $t_k$. The centered-window term can still be removed as follows. Regard $\Xi_{k,d}$ as a bounded step field $\Xi^h_d(s,Y)$ on the mesh. For any deterministic time interval $I$, $\int_I\Xi^h_d(s,Y)ds$ tends to zero in $L^2(\nu_\Gamma)$, since the conditional means vanish and the sum of the squared window lengths is of order the mesh. The at most two partial windows have the same vanishing bound. Therefore the expected integral against any rectangle test $\mathbf1_I(s)g(Y)$ with bounded $g$ tends to zero. Such tests span a dense class in $L^1(ds\,d\nu_\Gamma)$, and the uniform bound on $\Xi^h_d$ transfers the result to any fixed integrable test. In the quantum expression the remaining weights, consisting of the path test, the no-declaration input, and the continuation map, converge in $L^1$ on the product reference by the convergence above and bounded higher moments of the public densities. Thus they can be replaced by the limiting weights before applying the rectangle argument. This proves the stated mark kernel while allowing correlation between the accepted flag and the public noise in its window.

The maps are completely positive by the window construction and convergence on system matrix units. They normalize together with the no-declaration branch. Equivalently, the expected trace lost from $U$ is the integral of $\mathbb E\sum_d\operatorname{tr}(\mathcal J^\varnothing_{d,s}U_s)$, and the conditional expected trace of the public propagator after each insertion preserves that contribution. This trace identity uses the reference-probability filters with the actual chosen continuation in each branch. [Bouten, van Handel and James](https://arxiv.org/abs/math/0601741).

For a direct control, keep Alice at setting $1$ and start Bob at setting $0$. On first accepted label $1$, Bob changes to setting $1$. If the input is in Alice's label-$1$ sector, this change occurs with positive probability on any positive horizon. The conditional cross covariation of the two public reports then changes slope from $+r$ to $-r$ at the disclosed transition. Thus the public marginal includes the downstream effect of using the mark as feedback, even when the mark is subsequently omitted from the reported output.

## 114. The full declaration sequence can drive local feedback

Keep the all-setting receiver of Section 110. Run it on every reporting window and retain every accepted label. Alice uses her own public threshold rule or a fixed setting. Bob may choose his threshold or fixed setting using the finite word of labels he has already accepted, with the setting within each window based on his own public history at its left endpoint. The pure threshold choice uses his current coordinate against the threshold prescribed by that word, as in Section 112. A label becomes usable at the next window after disclosure. There is a continuum instrument for the full public path, the complete ordered declaration record and the final quantum output. It has a finite number of declarations on bounded horizons almost surely.

### Limiting kernels for each ordered history

Fix an ordered label word $\boldsymbol d=(d_1,\ldots,d_m)$ and put $0=s_0<s_1<\cdots<s_m<s_{m+1}=T$. As in Section 113, insert the specified labels at these hypothetical times on the common four-channel reference. This determines a selected path $Z^{\boldsymbol s,\boldsymbol d}$ and the new Bob rule after each insertion. On the interval from $s_j$ to $s_{j+1}$ let $\mathcal K^{(j)}_{s_j,s_{j+1}}$ be the propagator of the no-declaration equation of Section 111 for that history. Let $\mathcal J^{(j-1)}_{d_j,s_j}$ be the jump map at $s_j$ using the policy before that insertion. It uses the pre-insertion threshold and the public coordinate at that time. A threshold equality has probability zero at a positive inserted time, conditional on the inserted times.

For input $\rho$, the tested branch for exactly this word, with test $f(\boldsymbol s,Z^{\boldsymbol s,\boldsymbol d})$, has the limiting value
$$
\int_{0<s_1<\cdots<s_m<T}
\mathbb E_{\nu_\Gamma}\!\left[
f(\boldsymbol s,Z^{\boldsymbol s,\boldsymbol d})\,
\mathcal K^{(m)}_{s_m,T}
\mathcal J^{(m-1)}_{d_m,s_m}
\mathcal K^{(m-1)}_{s_{m-1},s_m}
\cdots
\mathcal J^{(0)}_{d_1,s_1}
\mathcal K^{(0)}_{0,s_1}(\rho)
\right]d\boldsymbol s .
$$
The final interval is also a no-declaration propagator because this branch records exactly $m$ declarations by $T$. The empty word uses $\mathcal K^{(0)}_{0,T}$ and its own selected path. These kernels use a public reference probability for a measured quantum trajectory. [Bouten, van Handel and James](https://arxiv.org/abs/math/0601741).

For a fixed word and deterministic insertion times these are private local controllers on successive intervals, with the same raw $Y$ on all of them. For joint measurability and convergence, take the ordered times as independent reference parameters in the initial filtration, distributed with Lebesgue density on the simplex. The argument of Section 113 applies with finitely many switch times. Away from the insertions and local threshold equalities, the mesh settings converge under the subsequential uniform-path representation. Pathwise uniqueness on each interval in succession gives the diagonal limit. Thus the mesh paths converge in probability on this product reference and the selected rows converge in measure. Conditional on the parameters, each local coordinate is still Brownian under the centered reference. This justifies discarding threshold equality at the inserted times as well as the zero occupation sets between them. The propagators of windows without declarations converge by Section 111 and linear stochastic stability on these same product references. Their norms have uniformly bounded moments of every finite order on $[0,T]$. One can see this for positive inputs by bounding the no-declaration map by the total public map in positive order and applying the bounded-coefficient moment estimate. A system matrix-unit expansion gives the operator bounds.

### Averaging the accepted maps even with later feedback

For distinct insertion windows, the integrated finite-mesh expression uses the accepted map divided by its window length in each of the $m$ slots of the kernel. The integration over time vectors mapping to those windows restores the product of their lengths. Time vectors with two entries in one window have volume $O_m(h)$. They have vanishing contribution to the limiting fixed-word formula by the moment bounds. The expansion in each slot is the sum of the mean jump map, a bounded centered-window map $\Xi_j^h$, and a remainder tending to zero in conditional $L^p$ for every finite $p$. This strengthens the $L^2$ estimate of Section 111 for this finite setting menu: the divided normalized coefficients are uniformly bounded, their pointwise errors converge almost surely for each pair, and the public Gaussian multipliers have uniformly bounded moments. Hence in products with finitely many slots all the remainder terms vanish by Hölder's inequality.

Expand the terms containing centered-window factors and choose the **latest** such factor, in slot $j$. All the intervening propagators, mean jump maps and the path test in this term can first be replaced by their limits in the expected integral. They converge in probability on the product reference and are uniformly integrable at any finite order. The earlier centered factors are bounded functions of $\boldsymbol s_{<j}$ and $Y$, so they are constant in the integration variable $s_j$. The latest factor, considered as a field in $s_j$ after freezing the other parameters, is a sequence of conditionally centered raw-reference window increments. Its policy is the one after the earlier insertions and before the $j$th insertion. The field may be set to zero in windows at or before the previously occupied window. Hence for every deterministic interval $I$ the integral $\int_I\Xi_j^h\,ds_j$ has $L^2$ norm $O(\sqrt h)$ on the raw reference, uniformly in the frozen parameters.

For a rectangle test $\mathbf1_I(s_j)g(\boldsymbol s_{-j},Y)$ with bounded $g$, integrate this latest centered factor first. The earlier centered factors can be taken outside that integration. Boundedness and the $L^2$ estimate imply that the expected integral tends to zero. The ordered-time indicator can be included in the limiting test as an integrable factor. Rectangle density in the product $L^1$ space and uniform boundedness of the centered fields give the result for any such fixed limiting weight, including the path-dependent ones in the kernel. This removes every term with a centered map even though the later feedback uses public raw increments correlated with that map. Only the product of the mean jump maps remains.

### Controlling the full number of declarations

There is a uniform constant $\Lambda$ such that the conditional physical probability of an accepted mark in a length-$h$ window is at most $\Lambda h$, for any incoming state or earlier record. To check this use the matching-wrong-vector norm estimate of Section 110. The diagonal conditional success probabilities in each prepared sector are bounded by $\Lambda h$ relative to that sector's public likelihood. For a general positive input the trace uses only the diagonal sector occupations. It follows pointwise in the window public record that the trace of the accepted outcome, summed over labels, is at most $\Lambda h$ times the public output trace. Integration gives the conditional bound. The constant is uniform over the finite setting menu even under feedback using the full mark history.

Iterating the conditional bound over specified distinct windows and summing over their choices yields
$$
\Pr(N_h(T)\ge m)\le \frac{(\Lambda T)^m}{m!}.
$$
For two marks within a time distance $\delta$, the same argument bounds the probability by $O(\Lambda^2 T(\delta+h))$, and the probability of a mark in any fixed deterministic time band of length $\delta$ is at most $\Lambda(\delta+2h)$. Thus the limiting record is simple, has no fixed-time atom, and is nonexplosive. Fixed-word convergence, these tail estimates and the continuous-path tests give joint convergence of the instrument for the public path and the entire finite marked history, with trace-norm convergence of the tested system outputs. Complete positivity, normalization and consistency through deterministic cuts follow from the window instruments, the uniform tails and the absence of marks at those cuts.

The conditional intensity on the joint record history is $\operatorname{tr}\mathcal J_{d,t}(\widehat\rho_{t-})$ for label $d$, with $\widehat\rho_{t-}$ the normalized conditional system state. The chronological kernel inserts that jump map at the candidate time and uses the no-declaration evolution on both adjacent intervals. Equivalently, tracing the no-declaration equation gives its compensating loss of expected mass, with each loss term assigned to its label by the kernel. The total intensity is $\alpha_{a_t b_t}$ since the two Alice projectors sum to the identity. This gives a readable point process driven by the fixed detector with the feedback actions included in each branch. Its public marginal includes Bob's later response to each received label.

## 115. Fixed delivery delay gives a causal marked feedback instrument

Use the receiver of Sections 110–114 with a deterministic one-way flag delay $\delta>0$. The two sites start with no flags in flight and use synchronized reporting cuts. Alice submits her one-bit flag at the end of each measurement window. Bob can perform his local hidden-field measurement at that cut using only his local public record and setting, and store its tentative result until the flag arrives. The local effects act on separate outgoing fields. Thus the joint accepted map on the system is the same map as before, and a conclusive label becomes available at Bob only when the associated flag has arrived. Bob's later threshold or fixed setting uses the word of labels **delivered** to him.

Call the end of the measurement window the acquisition time $s$. It indexes the probe label from that window. Write $s+\delta$ for the delivery time, at which the exact label can be copied and used. With a uniform mesh, Bob begins the feedback update at the first grid cut at or after delivery. The limiting instrument below uses the actual delivery times. The delay is a parameter of the classical link, independent of the sector and settings.

### The delayed history and the terminal boundary

For hypothetical acquired labels $d_1,\ldots,d_m$ at increasing times $s_1,\ldots,s_m$, define the selected public path from the same raw four-channel reference as in Section 114. Switch Bob's threshold only at $s_j+\delta$, in order. Consequently a jump map at $s_j$ uses the settings determined by the word already delivered at $s_j$. Earlier acquired labels can still be pending. In the kernel this delay changes the feedback path and its propagators while keeping each quantum jump map at its acquisition time. This is the chronological composition of local instruments with a delayed classical connection. [Chiribella, D'Ariano and Perinotti](https://arxiv.org/abs/0904.4483).

To obtain a record of exactly $m$ **delivered** labels by terminal time $T$, put $S=(T-\delta)_+$. In the fixed-word formula of Section 114, integrate the acquisition times over $0<s_1<\cdots<s_m<S$. Report the times $s_j+\delta$ in the test function. Up to $S$, use a no-declaration propagator between acquired jumps and after the last acquired jump. From $S$ to $T$, use the **total public propagator** on the same hypothetical delayed path. Indeed any label acquired after $S$ is pending at $T$, so the outcomes in those windows are summed. Any delivery between $S$ and $T$ from an earlier acquisition is still used by the feedback inside that public propagation. When $T\le\delta$, this formula has an empty delivered record and total public evolution up to $T$. The boundary $s_j=S$ has zero probability in the limit. A terminal no-declaration propagator all the way to $T$ would incorrectly exclude runs carrying pending flags.

### Continuum convergence with delayed switching

For any fixed word use independent time parameters on its acquisition simplex, as in Sections 113–114. In a mesh branch, place each acquired mark at its window end and switch at the grid cut following its delivery. The acquired times move by at most the mesh and the switch times by at most twice the mesh. The predictable threshold coefficients are identified by the bracket argument of Section 112 on each segment between the **delivery** parameters. The finite number of shifted boundaries has zero time measure and the local Brownian threshold equalities have zero occupation time. Pathwise uniqueness before and after each prescribed delivery gives convergence of the selected paths and settings on the product reference.

The mesh no-declaration propagators through $S$, and the public propagator from $S$ to $T$, converge by the stochastic stability estimate of Section 111. For a non-grid $S$, end the first portion at the last acquisition cut at or before $S$. The misplaced time length is at most the mesh. Accepted maps at the acquisition cuts have the same centered-window expansion as in Section 114. For the averaging argument, the current acquisition window's controller knows only deliveries of earlier hypothetical acquisitions. It is predictable under the raw reference with the exogenous time parameters. Earlier centered factors are still independent of the latest centered factor's time parameter, since that acquisition cannot affect an earlier setting. Thus the rectangle argument of Section 114 applies with the delayed continuation, with no independence assumption between a window's flag and its public increments. Taking the full word sum is justified by the same factorial bound, with delivered counts bounded by the acquired counts through $S$.

This proves convergence of the joint public path, ordered **delivery** record and terminal quantum output on the continuous tests of Section 114. The delivered record is simple on bounded horizons. Marks are exact for their acquisition windows, even when Bob has changed his own probe setting before the next flag arrives. Summing a pending label at a cut and subsequently revealing it are ordinary marginalization and disclosure of a retained classical result. The finite-mesh construction and the limits on deterministic cuts give compatible delayed instruments.

### Local access before arrival

Consider changing Alice's private setting rule at a deterministic time $u$, with the same earlier protocol and no extra side channel. Bob's reduced output through any $v<u+\delta$ is invariant under that change. At a finite mesh the only messages that can reach Bob by $v$ were generated before $u$. All later Alice operations whose results remain local are trace preserving when summed over their local outcomes. Partial trace then leaves Bob's system, his public record, and his already delivered messages unchanged. Bob's own local feedback can use only those unchanged inputs. This argument allows shared entanglement in the original field and initial system. It is the usual reduced-channel no-signaling calculation for local operations without an available communication link. [Beckman et al.](https://arxiv.org/abs/quant-ph/0102043). The limit preserves the equality on public-path, delivered-record and output tests. Bob's record in this statement consists of the data actually available to him, without conditioning on Alice's pending or later local outcomes.

As a check, prepare Alice in her label-$1$ sector, keep her setting at $1$, start Bob at $0$, and let him switch to $1$ upon the first delivered label $1$. Until the first acquisition the total rate is the fixed $\alpha=\alpha_{10}$. The first delivery thus has probability $1-e^{-\alpha(t-\delta)_+}$ of occurring by $t$. The path's public cross-covariation slope stays $+r$ before that delivery and becomes $-r$ after. Its mean cross covariation through $t$ is
$$
r\left[t-2\left((t-\delta)_+-\frac{1-e^{-\alpha(t-\delta)_+}}{\alpha}\right)\right].
$$
In particular the change in the public covariance and the locally usable evidence both start at delivery. Bob can keep just classical tentative outcomes while waiting for the flags in a finite-mesh implementation. Refining the mesh in this result retains the ideal per-window classical communication and storage model.

## 116. Flag errors, erasures and the continuum declaration law

The delayed receiver of Section 115 assumes that the logical flag is delivered correctly. A false positive on that flag can turn Bob's tentative local outcome into a wrong declaration. This section identifies the reliability needed per window, and the limiting instrument at the critical false-positive scale.

### A fixed fully supported noisy code gives no exact terminal label

Consider a fixed-probe terminal readout on the original field, with local access to the outgoing modes and one-way classical communication. Give Bob even the full public waveform as side information. At a fixed waveform, Alice's encoding into a finite input transcript $m$ has effects $A_m$ summing to $I$. Let the noisy channel deliver $z$ with probabilities $Q(z\mid m)>0$ for every input transcript. This assumes the transcript includes every available signaling variable, including a timed or silent slot if there is one.

For a delivered transcript $z$, a Bob decision effect $E_z$ is evaluated against the joint effect $\sum_m Q(z\mid m) A_m\otimes E_z$. This is bounded below by $\min_m Q(z\mid m)\,I\otimes E_z$. Bob's reduced hidden state is faithful on the signal mode conditional on the public waveform in each sector, by Section 103. Auxiliary modes carry the same state across sectors. Thus if the decision has zero probability in one sector, $E_z$ has zero probability on the shared support for every sector. This holds for every delivered transcript, and the public waveform laws have the same null sets in every sector. Hence the decision has zero probability in all sectors. This includes the finite terminal measurement of any finitely many uses of a binary symmetric channel with crossover probability in $(0,1/2)$. The obstruction is the full support of the received transcript combined with the local quantum state's support. [Shannon on zero-error communication](https://doi.org/10.1109/TIT.1956.1056798).

A flag channel with a genuine erasure and zero false-positive probability instead preserves exact declarations on every received success. A reduced number of successes is then the price of the erasure.

### Critical error scale for the reporting receiver

In one window of length $h$, let $\mathcal M^+_{h,d}$ be the good map for Alice's physical success flag and Bob's tentative label $d$. Let $\mathcal B_{h,d}$ be the map for the same tentative Bob label with Alice's outcome discarded. They are calculated on the same selected public path. Assume the decoded flag has success probability $q_h$ when the physical flag is $1$ and false-positive probability $\epsilon_h$ when it is $0$, with independent channel noise conditional on the flag. Its accepted map is exactly
$$
\mathcal M^{\rm dec}_{h,d}
=q_h\mathcal M^+_{h,d}+\epsilon_h(\mathcal B_{h,d}-\mathcal M^+_{h,d}).
$$
The second term is positive and gives the false acceptance. Summing all recorded and unrecorded outcomes still gives the total public update for that window.

For the all-setting receiver of Section 110, the two Bob effects at almost every fixed normalized public endpoint vector $z$ tend to the same half projection $(I-P_{\mathcal V})/2$, with $\mathcal V$ as in that section. With Alice's flag discarded, the normalized hidden states in every system sector tend to the same zero-displacement Gaussian state at those public endpoints. Consequently $\mathcal B_{h,d}$ tends to $b_{ab}(z)$ times the identity superoperator, for each tentative label. The scalar is the zero-displacement probability of that limiting half projection under Bob's local reduced state. It is strictly positive almost surely: the complement of the finite-dimensional space $\mathcal V$ is nonzero, and the local reduced state on the kept pair of modes is faithful. It is bounded by one. This limit also holds in every finite moment under the centered public reference after including the public likelihood multiplier, by its uniform Gaussian moment bounds. Set $\bar b_{ab}=\mathbb E[b_{ab}(z)]>0$ under the centered reference for the setting pair.

If $q_h\to q$ and $\epsilon_h/h\to\kappa<\infty$, the limiting mean jump map for decoded label $d$ is therefore
$$
\mathcal J^{\rm dec}_{d,t}(S)
=q\,\alpha_{a_t b_t}P_{A,d}(t)S P_{A,d}(t)+\kappa\,\bar b_{a_t b_t}\,S .
$$
The first term is the exact label with a possibly thinned rate. The second is a state-independent false count for each label, with identity quantum update in that branch. The unannounced type of count gives their sum as the actual mark map. The centered normalized one-window coefficients have the same bounded conditional-moment and convergence properties as in Section 114. With the new jump maps, the proportional-to-$h$ trace bound, chronological composition and averaging in Sections 114–115 give the corresponding limit, including choices made after a decoded label and any fixed delivery delay of that label. In this case actually used false counts can influence later settings through the same feedback rule.

### Necessity for this receiver, and coding the flag

For necessity of the scale, fix a setting pair and a prepared binary probe sector throughout independent fresh windows. For a wrong tentative label $d$, the clean accepted map has zero probability. The wrong decoded declaration thus has probability $\epsilon_h b_h$ in the window, with $b_h\to\bar b_{ab}>0$ by the preceding limit. For a fixed horizon $T$ with delivery delay $\delta$, the probability of any wrong delivered declaration is
$$
1-(1-\epsilon_h b_h)^{\lfloor(T-\delta)_+/h\rfloor}.
$$
On a horizon with $T>\delta$ this tends to zero exactly when $\epsilon_h=o(h)$. At $\epsilon_h/h\to\kappa>0$ the limit is $1-e^{-\kappa\bar b_{ab}(T-\delta)}$, and for a diverging ratio it tends to one.

For sufficiency under feedback, compare with the finite-mesh receiver which thins true flags by the same $q_h$ and has zero false-positive probability. Until the first false flag the two procedures can use identical local operations and noise. More formally the two instruments have the same CP contribution from the event in which a shared independent false-positive coin never fires. The remaining trace mass is bounded by the number of windows times $\epsilon_h$. Thus their difference in integrated trace norm, also with a reference on the input, is at most $2\lceil T/h\rceil\epsilon_h$. This comparison is valid even when a single false flag would change all subsequent settings. When $\epsilon_h=o(h)$ the noisy and correctly thinned procedures have the same continuum limit. Perfectly flagged erasures with $q>0$ preserve a positive exact rate.

As one coding mechanism, repeat the flag over $m$ independent uses of a binary symmetric channel with crossover $p<1/2$ and take majority. Both errors are at most $\exp[-2m(1/2-p)^2]$, so a sufficiently large multiple of $\log(1/h)$ makes them $o(h)$. [Hoeffding's inequality](https://doi.org/10.1080/01621459.1963.10500830). Conversely for any $m$-use classical binary code on that channel, the probability of any received word under flag $0$ is at least $(p/(1-p))^m$ times its probability under flag $1$. This holds for random encodings as well, by comparing any two codewords before averaging. The decoded success test inherits that inequality. If $q_h$ stays bounded away from zero, $\epsilon_h=o(h)$ therefore requires $m$ at least of logarithmic order. This coding result assumes the additional channel uses fit within the modeled delivery latency. Every finite noisy code still has full support. Exactness here is a property of the limit as the per-window error vanishes.

## 117. Unheralded loss changes which sector labels can be exact

Use the fixed-setting detector of Section 69 and give the receiver the full public waveform. After the fields leave the probes, attenuate the hidden modes independently by beam splitters with vacuum environments that the receiver cannot access. Assume the losses are constant over temporal modes, in the locally rescaled oscillator coordinates of Section 104. Measuring the two surviving hidden fields jointly is allowed. The loss and any subsequent measurements, when discarded, leave the public CP instrument unchanged. The question here is what readout can still be added to that instrument.

After removing the common public displacement, the two signal modes were in a two-mode squeezed vacuum $|\Psi_\lambda\rangle$, displaced in sector $x$ by real amplitudes $\sqrt t\,\ell_A(x),\sqrt t\,\ell_B(x)$ on a prefix of length $t$. The temporal modes orthogonal to the constant mode carry no sector displacement. Uniform loss respects that decomposition. [Caruso et al. on Gaussian channel dilations](https://arxiv.org/abs/1009.1108).

### Loss on both arms eliminates exact declarations

Let the two power transmissivities satisfy $0<\eta_A,\eta_B<1$. In units with vacuum position and momentum variance $1/2$, write $V$ for the zero-displacement signal covariance, $\Omega$ for the two-mode symplectic matrix and $K=\operatorname{diag}(\sqrt{\eta_A}I_2,\sqrt{\eta_B}I_2)$. The output uncertainty matrix is
$$
V_{\rm out}+i\Omega/2
=K(V+i\Omega/2)K^\top+(I-K^2)(I+i\Omega)/2.
$$
Both summands are positive. A vector in the kernel of the second selects a linear combination of the two local annihilation operators, since both vacuum noise contributions have positive coefficients. If it were also in the kernel of the first, the corresponding attenuated linear combination of $a$ and $b$ would annihilate $|\Psi_\lambda\rangle$. This cannot happen for a nonzero combination: $\langle a^\dagger b\rangle=0$ and each occupation is $\lambda^2/(1-\lambda^2)>0$. Thus the output uncertainty matrix is strictly positive. By Williamson decomposition both symplectic eigenvalues exceed $1/2$, so the output is unitarily equivalent to two nonvacuum thermal states and has zero kernel. Every displaced sector state has this same support. [Gaussian thermal decomposition in Holevo's optical-channel treatment](https://link.springer.com/article/10.1007/s41745-022-00321-0).

At a fixed public waveform an effect of zero probability in one sector therefore has zero probability in every sector. Additional common auxiliary modes do not alter the support argument. Since the public laws of the sectors are mutually absolutely continuous at finite time, no joint receiver on the surviving fields can give an exact declaration with positive probability at a finite cut. A declaration at a finite stopping time would also be a positive-probability declaration by some deterministic finite cut. This excludes it for an outgoing-field receiver with memory. The loss environments and any direct access to the system are outside this readout.

There is also a rate bound for approximate declarations. For a true sector $x$ and a wrong sector $z$, the joint classical-public and lossy-hidden states have relative entropy $K_{xz}t$ for a finite constant $K_{xz}$ at fixed losses. The public Gaussian drift divergence is $t(x-z)^\top C^{-1}(x-z)/2$. For the hidden part their covariances are identical. After a common public-dependent displacement and Williamson transform, each pair differs only by displacements $\sqrt t\,\Delta\alpha_i$ of the same thermal modes. A thermal density with weights $(1-\xi_i)\xi_i^n$, $0<\xi_i<1$, has logarithm affine in number. Its relative entropy from a displaced copy to the centered state is $(-\log\xi_i)t|\Delta\alpha_i|^2$. This follows by unitary invariance of entropy and the displacement change of the mean number. Adding the public and hidden contributions gives the claimed $K_{xz}t$.

Let $p_t$ be a declaration's probability in $x$ and $q_t$ its probability in $z$. Relative entropy contracts under the binary decision. The binary divergence is at least $p_t\log(p_t/q_t)-p_t$. Consequently
$$
q_t\ \ge\ p_t\exp[-1-K_{xz}t/p_t].
$$
In particular $p_t\ge c\,t$ forces $q_t\ge c\,e^{-1-K_{xz}/c}t$. Fixed unheralded loss on both arms excludes a positive rate of correct declarations together with an asymptotically vanishing wrong rate, even if the measurement is redesigned for each prefix.

### One vacuum-loss arm leaves a pure collective mode

For a contrasting geometry, take Alice's arm perfect and Bob's transmissivity $0<\eta<1$. Denote his surviving annihilator by $b'=\sqrt\eta\,b+\sqrt{1-\eta}\,e$ with $e$ the vacuum environment. The squeezed-state relation $b|\Psi_\lambda\rangle=\lambda a^\dagger|\Psi_\lambda\rangle$ shows that the zero-displacement post-loss state is annihilated by
$$
c=\frac{b'-\sqrt\eta\,\lambda a^\dagger}{\sqrt{1-\eta\lambda^2}}.
$$
Together with $d=(a-\sqrt\eta\,\lambda b'^\dagger)/\sqrt{1-\eta\lambda^2}$ this is a pair of commuting canonical modes. The $c$ mode is in vacuum, so it factors from $d$. Directly from the squeezed covariance, $d$ is centered thermal with occupation $(1-\eta)\lambda^2/(1-\lambda^2)>0$. After the sector displacement the state in these modes is a coherent state $|\sqrt t\,u_x\rangle$ on $c$ tensored with a displaced faithful thermal state on $d$, where
$$
u_x=\frac{\sqrt\eta}{\sqrt{1-\eta\lambda^2}}\big(\ell_B(x)-\lambda\ell_A(x)\big).
$$
This is a joint Gaussian decoding of the two surviving modes. A separate local receiver does not automatically have that decoding available.

Here is the sharp order of exact conclusive success in this geometry. For a target sector $x$ and a set of wrong sectors, let $u_1,\ldots,u_k$ be their distinct coherent displacements. If $u_x$ equals any of them then error-free success on $x$ is impossible. Otherwise every conclusive effect must annihilate the span of their coherent vectors tensored with the entire thermal-mode Hilbert space, because the wrong thermal factors are faithful. The projection off that span tensored with identity attains the maximum success for the single target. For real displacements its probability is
$$
\big\|(I-P_{\rm wrong})|\sqrt t\,u_x\rangle\big\|^2
=\frac{t^k}{k!}\prod_{j=1}^k (u_x-u_j)^2\,[1+O(t)] .
$$
To compute it, divide the coherent Gram determinant including the target by the Gram determinant of the wrong vectors. For $n$ distinct real $u_i$, the entries of that Gram matrix are $e^{-tu_i^2/2}e^{-tu_j^2/2}\sum_{l\ge0}t^l u_i^l u_j^l/l!$. Cauchy–Binet shows that its first nonzero determinant term has powers $0,\ldots,n-1$, and equals $t^{n(n-1)/2}$ times the squared Vandermonde determinant divided by $\prod_{l=0}^{n-1}l!$. Taking the ratio gives the formula. Coherent states with distinct real means are therefore linearly independent at every positive time, consistent with the pure-state unambiguous discrimination criterion. [Chefles](https://arxiv.org/abs/quant-ph/9807022).

For the equal-gap binary probes of Section 105 the decoded response is proportional to $x_A+\lambda x_B$, with four distinct values. A full joint-sector label has three wrong values and maximum probability of order $t^3$. A declaration of Alice's label has two wrong values and probability of order $t^2$. Two half-weight complement effects attain the latter order simultaneously for both labels. If Bob's probe value is fixed and known, there is just one wrong value and the linear order survives. Thus a nonzero vacuum loss on one arm can retain finite-time exact labels, while removing the immediate positive declaration rate for the two-binary-probe task. With both arms attenuated the pure sector-dependent mode is lost and the support obstruction of the first part applies.

## 118. A local one-bit receiver attains the one-arm loss order

Keep the all-setting source of Section 47 and the oriented hidden modes of Section 110. Alice's hidden arm is perfect and Bob's has fixed vacuum transmissivity $0<\tau<1$ as in Section 117. The loss acts in the common oscillator normalization described below. Alice's and Bob's settings are fixed through a reporting window, known only locally. For equal nonzero binary probe gaps, a receiver using local public records and one bit from Alice attains an exact Alice-label probability of order $h^2$ in all four setting pairs. It uses local modes only, whereas the earlier upper bound allowed a joint measurement.

### Projecting onto a coherent state before the flag

Use the notation $\rho,\sigma,s_0$ from Section 110. The conditional hidden Gaussian is a real two-mode squeezed state up to common local position rescaling and local displacements. Its squeezing parameter has the sign of $\rho$, with square $q$ fixed by $r=2\sqrt q/(1+q)$. Choose Alice's projection variance and its corresponding regression parameter to be
$$
\omega_0=s_0\frac{1-q}{1+q},\qquad
\eta_0=\frac{s_0}{s_0+\omega_0}=\frac{1+q}{2}.
$$
Rescale position by $1/\sqrt{2\omega_0}$ so that $\omega_0$ becomes the canonical vacuum variance $1/2$. In this normalization Alice's test is projection onto a real coherent state. Use the endpoint-dependent center of Section 110 with parameter $\eta_0$ and the chosen hypothesis for Bob's setting. On the matched hypothesis, Bob's conditioned position variance before loss is
$$
s_0(1-r^2\eta_0)=\omega_0 .
$$
His state is pure and real, so it too is coherent in the canonical normalization. Vacuum attenuation preserves that purity and multiplies its coherent amplitude by $\sqrt\tau$. The local projection and Bob's attenuation commute because they act on different sites. This is the Gaussian conditioning of Section 110 specialized to a coherent output. [Giedke and Cirac](https://arxiv.org/abs/quant-ph/0204085).

Use two subintervals of length $s=h/2$, one for each hypothesized Bob setting. Alice projects in each using her own setting and the corresponding hypothesis, and sends a single success flag only if both projections succeed. Bob keeps the attenuated hidden mode from the subinterval for his actual setting. Conditional on the full public record and on both projections succeeding, its state depends only on his kept normalized public endpoint $z_B$ and the actual sector. The projection in the other subinterval contributes only a scalar amplitude. More precisely, for the actual pair $(a,b)$ Bob receives the coherent state with real amplitude
$$
\mu_{ab}(z_B)+\sqrt h\,v_{ab,x},
$$
where
$$
\begin{aligned}
\mu_{ab}(z_B)&=
 \frac{\sqrt\tau\,\sigma\rho(1-\eta_0)}{2\sqrt{\omega_0}(1-r^2)}\,z_B,\\
v_{ab,x}&=
 \frac{\sqrt\tau}{2\sqrt{2\omega_0}(1-r^2)}
 \big[\sigma(1-r^2\eta_0)x_A-\sigma\rho(1-\eta_0)x_B\big].
\end{aligned}
$$
The missing Alice public endpoint cancels by the center choice in Section 110. Bob can therefore construct all candidate wavefunctions using his own endpoint and setting. There are two possible baseline centers, one for each Alice setting, and they are opposite and distinct whenever $z_B\ne0$. For either fixed $a$, the ratio of the absolute probe response coefficients is
$$
\frac{|\partial_{x_B}v_{ab,x}|}{|\partial_{x_A}v_{ab,x}|}
=\frac{r(1-\eta_0)}{1-r^2\eta_0}=\sqrt q<1.
$$
For equal nonzero gaps the four shifts $v_{ab,x}$ are therefore distinct at each setting pair. The construction also works for unequal gaps with the same noncollision property.

### Rejection of the opposite label at second order

For a proposed Alice label $e$ let $Q_{1-e}(h,z_B)$ be the projection onto the four candidate wrong-label wavefunctions, one for each pair of an Alice setting and a Bob probe value. Bob uses $(I-Q_{1-e})/2$ as the tentative effect for label $e$, and accepts only under the success flag. The two effects sum to at most identity. The wrong-label states are annihilated exactly at all window lengths.

To see the small-window order, write $\psi(\mu)$ for the real coherent wavefunction as a function of its amplitude. At fixed $z_B\ne0$ the opposite-label span tends to
$$
\mathcal V=\operatorname{span}\{\psi(\mu_{0b}),\psi'(\mu_{0b}),
                               \psi(\mu_{1b}),\psi'(\mu_{1b})\}.
$$
As in Section 110, replace one vector at each center by the divided difference of its two nearby wrong-label states. The two limiting pairs are independent because they are affine polynomials times Gaussians at distinct centers. Moreover $\psi''(\mu_{ab})$ does not belong to $\mathcal V$. It has a nonzero quadratic term at its own center, and a polynomial times the Gaussian at the other center cannot cancel that term identically.

For the actual Alice setting $a$, let $v$ be the true shift and $v_1,v_2$ the wrong-label shifts with the two Bob probe values. Subtract from $\psi(\mu+\sqrt h\,v)$ the affine interpolation of the two wrong states at $v_1,v_2$. The constant and linear terms cancel, giving
$$
\tfrac h2(v-v_1)(v-v_2)\psi''(\mu)+O(h^{3/2})
$$
in Hilbert norm. Projecting off the wrong-label span gives conditional success with leading probability
$$
\frac{h^2}{8}(v-v_1)^2(v-v_2)^2
  \big\|(I-P_{\mathcal V})\psi''(\mu)\big\|^2 .
$$
This coefficient is positive for almost every kept public endpoint. The detailed bound extends uniformly near coincident baseline centers: the interpolation remainder before projection is $O(h)$ in norm, independently of the common center by translation of the real coherent wavefunctions. Thus the conditional success probability is bounded by $O(h^2)$ for every public record.

The Alice success probability conditional on both subintervals' public endpoints is a product of positive Gaussian overlaps. At normalized centered endpoints it has a positive limit as $h$ decreases. Integrating the conditional success with this factor and the public likelihood gives a positive finite coefficient of $h^2$ in each prepared sector. All local measurements and the vacuum loss act on the outgoing hidden modes, so summing their outcomes keeps the original public CP instrument. The two sites use their own settings and their own public records, with the bit as their only additional communication.

### Comparison with the joint upper bound

For each fixed setting pair, the collective pure signal mode of Section 117 has the same displacement direction as this heralded coherent mode, multiplied by $1/\sqrt{1-\tau q}$. Indeed a coherent projection on the first mode of the displaced squeezed pair leaves the second with displacement $d_B-\lambda d_A$ up to the known displacement from Alice's test. After attenuation it is multiplied by $\sqrt\tau$. The collective-mode formula divides this response by $\sqrt{1-\tau q}$. The joint upper bound therefore has two distinct wrong shifts for the binary label and is of order $h^2$ as well. The local receiver attains that order without the collective quantum operation.

These are exact declarations at a nonzero accumulation time. If independent fresh windows with length $h$ are read this way through a fixed horizon, the probability of any declaration is $O(h)$ by summing the per-window bounds. The construction gives a local realization of the one-arm terminal capability, including the loss of a positive initial declaration rate in the two-binary-probe task.

## 119. The sharp vanishing-loss condition for a positive declaration rate

Keep the fixed-setting detector and binary probes of Sections 117–118, with nonzero gaps at both sites and both of Bob's values allowed. A fresh window has length $h$ and the two hidden arms have vacuum losses $\epsilon_A(h)=1-\eta_A(h)$ and $\epsilon_B(h)=1-\eta_B(h)$ in the standard oscillator normalization. The public readout is intact. Loss environments are unavailable to the receiver.

Consider a receiver for one Alice label with probability at least $c h$ for some prepared sector bearing that label, and probability $o(h)$ on **both** prepared sectors bearing the other label. A necessary condition, even if the receiver sees the full public waveform and measures the surviving fields jointly, is
$$
\max\{\epsilon_A(h),\epsilon_B(h)\}=o(h).
$$
This condition also suffices to recover the positive-rate local receiver of Sections 109–110 and its controlled continuum instrument in the ideal limit. Exact correctness here concerns the limiting mark law. The finite-window loss can still give false outcomes.

### An order-$h$ loss fills the one-excitation space needed for the label

It suffices for the obstruction to analyze one lossy arm with loss $\gamma h$, $\gamma>0$ fixed, and the other arm perfect. Indeed, if along a subsequence either actual loss is at least $\gamma h$, the actual two-arm output is obtainable from this comparison output by further pure attenuation. Any receiver on the actual output could be used after this additional channel on the comparison output. The product law for vacuum attenuators multiplies their transmissivities. [Caruso and Giovannetti on bosonic Gaussian channels](https://arxiv.org/abs/quant-ph/0603257).

Apply the collective-mode transformation of Section 117, exchanging the two arms when appropriate. For a fixed public record remove the known common displacement. In modes $c,d$ a prepared sector $x$ has a pure coherent state in $c$ and a displaced thermal state in $d$, with displacement amplitudes $\sqrt h\,u_x(h),\sqrt h\,v_x(h)$ in the two modes. The coefficients are uniformly bounded as $h$ tends to zero. The mean occupation of the centered thermal factor in $d$ is $\gamma h\,q/(1-q)$ with $q=\lambda^2>0$. Thus its vacuum weight is $1+O(h)$, its one-photon weight is $\gamma h\,q/(1-q)+O(h^2)$, and its remaining weight is $O(h^2)$. Let $w_{x,n}$ be the displaced vector obtained from the two-mode number vector $|0,n\rangle$ in this mixture. Then, uniformly over the finite sectors,
$$
w_{x,0}=|0,0\rangle+\sqrt h\big(u_x(h)|1,0\rangle+v_x(h)|0,1\rangle\big)+O(h),\qquad
w_{x,1}=|0,1\rangle+O(\sqrt h).
$$
These are ordinary coherent displacement derivatives in Hilbert norm.

Let $z_0,z_1$ be the two wrong-Alice sectors, with different Bob values, and let the declaration effect at the given public waveform be $E$. The two possible pure-mode shifts $u_{z_0}(h),u_{z_1}(h)$ have a difference bounded away from zero. For Bob-arm loss the shift is proportional to $x_A+\lambda x_B$ as in Section 117, and for Alice-arm loss the analogous shift is proportional to $x_B+\lambda x_A$. Both have a nonzero Bob response. Let $p_x(y),q_0(y),q_1(y)$ be the three conditional declaration probabilities at full public waveform $y$.

The wrong probabilities bound $\|E^{1/2}w_{z_i,0}\|$ by $C\sqrt{q_i(y)}$. The one-photon thermal weight in the $z_0$ state also bounds $\|E^{1/2}w_{z_0,1}\|$ by $C\sqrt{q_0(y)/h}$. Thus
$$
\sqrt h\,\|E^{1/2}|0,1\rangle\|\le C(\sqrt{q_0(y)}+h).
$$
Subtract the two wrong vacuum vectors, apply $E^{1/2}$, and use their separated $u$ coefficients to get
$$
\sqrt h\,\|E^{1/2}|1,0\rangle\|\le C(\sqrt{q_0(y)}+\sqrt{q_1(y)}+h).
$$
Comparing the target vacuum vector to $w_{z_0,0}$ now bounds its tested norm by the same right-hand side. The target one-photon contribution is bounded using the first estimate, and its higher-photon weight is $O(h^2)$. In all,
$$
p_x(y)\le C(q_0(y)+q_1(y)+h^2).
$$
This holds for every effect, with a constant independent of the public waveform. It expresses the support obstruction at the first nontrivial order: the wrong-sector thermal state penalizes one excitation direction, and the variation between the two wrong Bob values penalizes the other.

To average this inequality under the target's public law, use the equal-covariance Gaussian drift likelihood of each wrong sector. Its likelihood ratio for the target differs from one by $O(\sqrt h)$ in $L^2$ under the wrong law. For $0\le q_i(y)\le1$, Cauchy–Schwarz bounds the change in its expectation by $C\sqrt{h\,\mathbb E_{z_i}q_i(y)}$. Thus $\mathbb E_{z_i}q_i(y)=o(h)$ for both wrong sectors implies $\mathbb E_x p_x(y)=o(h)$. Applying the one-arm comparison on any subsequence with loss at least $\gamma h$ proves the necessity. A known Bob probe value removes the two-wrong-sector step, which is consistent with the linear-order exception of Section 117.

### Loss smaller than the window preserves the limiting instrument

For sufficiency apply the same readout used at zero loss, with the given attenuators immediately before measurement of the relevant hidden modes. The pure-loss channel of transmissivity $e^{-s}$ is the contraction semigroup on trace class with generator
$$
\mathcal D_a(A)=a A a^\dagger-\tfrac12\{a^\dagger a,A\}.
$$
For rank-one $A=|\psi\rangle\langle\phi|$ built from unit vectors in the domain of the number operator, the trace norm of $\mathcal D_a(A)$ is bounded by
$$
\|a\psi\|\|a\phi\|+\tfrac12(\|a^\dagger a\psi\|+\|a^\dagger a\phi\|).
$$
Integrating the generator and using trace-norm contractivity gives the linear-in-loss bound. These rank-one estimates can first be obtained with number-truncated vectors and passed to the limit in the graph norm of $a^\dagger a$. [De Palma, Trevisan and Giovannetti on the attenuator semigroup](https://arxiv.org/abs/1610.09967).

In each subinterval of the local receiver the conditional signal vectors are fixed-covariance squeezed Gaussians displaced by an affine function of the normalized public endpoints and the bounded $\sqrt h$ sector shifts. The number-operator bound is therefore $C(1+|z_{\rm pub}|^2)$ on any cross-sector rank-one operator, where $z_{\rm pub}$ denotes the finitely many normalized public endpoints used by the receiver. The readout uses only those finitely many temporal modes. Telescoping the attenuators on them, the trace change on each hidden cross block is at most $C(\epsilon_A+\epsilon_B)(1+|z_{\rm pub}|^2)$ for sufficiently small losses. Measuring the modes contracts this error in the joint marked output norm. The public likelihood factors on a block are geometric means of two Gaussian drift densities. Their integrals against this polynomial bound are uniformly finite. Summing over the finite system blocks thus bounds the one-window public-and-mark instrument error, with arbitrary input references, by $C(\epsilon_A+\epsilon_B)$.

For a bounded horizon, telescope these one-window instrument comparisons through the same controlled receiver on the same classical histories. Later setting decisions, storage and delayed delivery are physical conditional operations and contract the accumulated error. The bound is $C\lceil T/h\rceil(\epsilon_A+\epsilon_B)$, uniformly over the fixed finite setting menu. It tends to zero under the stated small-loss condition. In particular the local all-setting readout and its feedback limits of Sections 111–115 are recovered, with the same positive limiting rates and exact labels. The estimate allows actual loss, and possible false labels, at each finite mesh.

## 120. The declaration rate region at critical optical loss

Use the fixed-setting, finite-window detector of Section 119 with $\epsilon_A(h)/h\to\gamma_A$ and $\epsilon_B(h)/h\to\gamma_B$, both finite and nonnegative. A joint receiver may use the full public waveform and the surviving hidden fields. The noise environments are unavailable. We consider a finite set of reported labels $j$, each with probability of order at most $h$ in every prepared sector. In this regime the entire rate region is determined by a three-dimensional positive matrix for each label.

### The vacuum and one-photon rate matrices

Remove the common public displacement and undo the original two-mode squeeze on the received modes. At zero loss the corresponding normalized hidden vector for sector $x$ has the expansion $|\Omega\rangle+\sqrt h\,v_x+O(h)$ in Hilbert norm. Here $\Omega$ is the vacuum and $v_x$ lies in the one-photon space $W=\operatorname{span}\{|1,0\rangle,|0,1\rangle\}$. The dependence of $v_x$ on the two probe values is linear, up to any common recentering of those values. Put $q=\lambda^2$ and
$$
B=\frac{q}{1-q}\big(
  \gamma_B|1,0\rangle\langle1,0|+\gamma_A|0,1\rangle\langle0,1|
\big).
$$
Then the attainable finite initial declaration rates are precisely
$$
r_{j,x}=(1,v_x)^*K_j(1,v_x)+\operatorname{tr}(C_j B),
\qquad
K_j=\begin{pmatrix}a_j&b_j^*\\ b_j&C_j\end{pmatrix}\succeq0,
\qquad
\sum_j C_j\preceq I_W .
$$
Here $(1,v_x)$ is a vector in $\mathbb C\oplus W$. Rates can depend on all sectors, including sectors for which a reported label is wrong.

To see the loss term, expand the attenuators to first order in $h$ on the conditional cross-sector operators. Section 119 gives the trace-class generator $\mathcal D_a$. Since the input displaced squeezed vectors converge to $|\Psi_\lambda\rangle$ in the number-operator graph norm, the loss generator in this expansion may be evaluated on $|\Psi_\lambda\rangle\langle\Psi_\lambda|$. Its jump terms become $B$ after undoing the squeeze: $a_A|\Psi_\lambda\rangle$ and $a_B|\Psi_\lambda\rangle$ become $\lambda/\sqrt{1-q}$ times the opposite-arm one-photon vectors. The anticommutator terms have the vacuum on at least one side. [De Palma, Trevisan and Giovannetti on the attenuator semigroup](https://arxiv.org/abs/1610.09967).

For necessity, let $E_{j,h}(y)$ be a label effect at public waveform $y$, in the compensated and unsqueezed coordinates. Sector-independent auxiliary modes can be averaged into the effect. With respect to the centered public reference, $\mathbb E\langle\Omega,E_{j,h}\Omega\rangle=O(h)$. In fact each sector's probability is $O(h)$ under its physical public law, and it remains $O(h)$ under the common reference by the Gaussian likelihood-ratio estimate of Section 119. The trace-norm loss error in compensated coordinates is $O(h)$, so the same is true for the tested pure sector vector. Comparing that vector to $\Omega$ changes its tested norm by at most $O(\sqrt h)$. This proves the stated vacuum bound after squaring and integrating.

Compress $E_{j,h}(y)$ to $\mathbb C\Omega\oplus W$. Divide its vacuum diagonal by $h$ and its vacuum to one-photon entries by $\sqrt h$, leaving the one-photon block unchanged. Call the resulting positive matrix $K_{j,h}(y)$. Its mean is bounded by the vacuum bound, the bounds on the one-photon effects, and positivity. The mean one-photon blocks sum to at most $I_W$. Along a subsequence of mesh sizes the mean matrices converge to matrices $K_j$ with the displayed constraints.

The real pure vectors can be replaced by $\Omega+\sqrt h\,v_x$ in the probability to order $o(h)$ after integration. The remainder in the vector is $O(h)$ and the tested vectors have squared norm of order $h$. Likewise the anticommutator's expectation is $o(h)$ after multiplying by $h$, because a factor of $E_{j,h}^{1/2}\Omega$ has mean squared norm $O(h)$. The jump background contributes exactly the term with the one-photon block $C_j$ at first order. Finally, exchanging the centered public law for a sector law changes an order-$h$ test probability by $o(h)$. For a fixed $p>2$ the difference of the likelihood ratio from one is $O(\sqrt h)$ in $L^p$, while the probability is in $[0,1]$ with integral $O(h)$. Hölder gives an error $O(h^{3/2-1/p})$. Thus the physical initial rates are given by the mean matrices above. This argument applies to all limits of the finite rate vectors.

For sufficiency, set $D_h=\operatorname{diag}(\sqrt h,I_W)$ and use the finite-rank effects $D_h K_j D_h$ on the vacuum and one-photon subspace. Their sum is bounded by $(1+O(\sqrt h))I$. Scaling all effects by the same factor $1+O(\sqrt h)$ in the denominator makes a valid POVM with a residual inconclusive effect and leaves the initial rates unchanged. These effects are fixed after public compensation, so the normalized cross-block coefficient of a mark, divided by $h$, also converges at every waveform to
$$
(1,v_{x'})^*K_j(1,v_x)+\operatorname{tr}(C_jB).
$$
The constant background therefore contributes a state-preserving jump map, whereas the first term can change coherences. Summing label and inconclusive outcomes preserves the original public CP map. This construction gives a joint receiver for the stated region.

### The sharp averaged false-to-correct ratio

Relabel the two values at each site as $a,b\in\{-1,+1\}$ and remove the common mean displacement, so $v_{ab}=a u+b v$. The independent vectors $u,v\in W$ include the two probe half-gaps. For one declaration of Alice's plus label, average the rates equally over Bob's two values for each Alice value. Set
$$
R=uu^*+vv^*+B,\qquad \chi=u^*R^{-1}u .
$$
The matrix $R$ is positive definite. Write $K=\begin{pmatrix}a_0&d^*\\ d&C\end{pmatrix}$. The averaged rates are $M_\pm=a_0+\operatorname{tr}(CR)\pm2\operatorname{Re}(d^*u)$. Positivity of $K$ gives $|d^*u|\le\sqrt{a_0\,u^*Cu}$. Consequently
$$
\frac{M_+-M_-}{M_++M_-}
\ \le\ \sqrt{\frac{u^*Cu}{\operatorname{tr}(CR)}}\ \le\ \sqrt\chi .
$$
The first bound optimizes over $a_0$ for fixed $C$, with equality at $a_0=\operatorname{tr}(CR)$. The second is the Rayleigh quotient for the rank-one numerator $uu^*$ and is attained by choosing $C$ as the unit projection in direction $R^{-1}u$. For that $C$ choose $d=\sqrt{a_0/(u^*Cu)}\,Cu$. This saturates positivity and the two inequalities. Thus the minimum ratio of the averaged false rate to averaged correct rate, over declaration effects with positive correct rate, is
$$
\frac{1-\sqrt\chi}{1+\sqrt\chi}.
$$
This is a detection versus false-alarm calculation on the limiting measurement space. [Quantum operating characteristics](https://arxiv.org/abs/2012.08081).

When $B=0$, the two response vectors are independent and $\chi=1$, giving an exact declaration. For the detector of Section 69 the Bob response $v$ has nonzero components along both one-photon axes. In the coordinates of Section 105 its components are proportional, up to common oscillator scaling, to $-(1+r\lambda)$ and $r+\lambda$. Therefore $vv^*+B$ is positive definite when either $\gamma_A$ or $\gamma_B$ is positive, and then $\chi<1$. This gives a sharp positive averaged false-to-correct ratio at critical loss, supplementing the qualitative obstruction of Section 119. The formula concerns an equal average over the two Bob values, while the preceding positive-matrix region also specifies the four separate sector rates.

## 121. Worst-case declaration error when Bob's value is unknown

Section 120 optimized the ratio after averaging equally over Bob's two probe values. A reader that must work for either value instead has to compare the largest false rate to the smallest correct rate. This section gives the exact worst-case optimum at critical optical loss and the condition under which it is optimal to use a measurement that removes the Bob response entirely.

Use the one-photon responses $u,v$ and the noise matrix $B$ of Section 120. With Alice's proposed label plus, define
$$
M_{ab}=(1,au+bv)(1,au+bv)^*
            +\begin{pmatrix}0&0\\0&B\end{pmatrix},
\qquad a,b\in\{-1,+1\}.
$$
A positive matrix $K$ gives label rates $r_{ab}=\operatorname{tr}(KM_{ab})$. The optimal ratio is
$$
\omega_*=\inf_{K\succeq0,\ \min_b r_{+,b}>0}
       \frac{\max_b r_{-,b}}{\min_b r_{+,b}} .
$$
The contraction constraint on the one-photon block of $K$ from Section 120 may be dropped for this ratio, since any such $K$ can be rescaled to obey it while retaining a positive minimum correct rate. An externally prescribed absolute rate would use the contraction constraint directly. This is a worst-case discrimination objective on the limiting measurement space. [D'Ariano, Sacchi and Kahn on minimax discrimination](https://arxiv.org/abs/quant-ph/0504048).

### Exact dual and a rank-one optimal receiver

The scale-free primal problem minimizes $\omega$ subject to $K\succeq0$, $r_{+,b}\ge1$ and $r_{-,b}\le\omega$ for both $b$. Its dual has an especially simple form. If $M_+(p)$ and $M_-(q)$ denote mixtures of the two matrices for each Alice value, with Bob means $p,q\in[-1,1]$, then
$$
\omega_*=\max_{p,q\in[-1,1]}\ \max\{\omega\in[0,1]: M_-(q)-\omega M_+(p)\succeq0\}.
$$
In fact, the multipliers on the two false constraints sum to one, and the multipliers on the correct constraints sum to the dual objective $\omega$. Normalizing each pair gives the two indicated mixtures. The primal is strictly feasible by taking a sufficiently large multiple of identity and a still larger slack. Thus the semidefinite dual has the same value. At nonzero critical loss, the sum of the two wrong matrices is positive definite for the detector: the two wrong vectors span their common vacuum-containing vector and the Bob response, and the noise has a one-photon direction outside that span. Bounded primal objective then bounds $\operatorname{tr}K$, so the primal optimum is also attained.

To evaluate the dual, use coordinates in the basis $(u,v)$ of the one-photon space. Write the noise matrix in these coordinates as
$$
N=[u\ v]^{-1} B [u\ v]^{-*}
=\begin{pmatrix}n_A&n_{AB}\\n_{AB}&n_B\end{pmatrix}.
$$
All data are real here and the transformation is a congruence on the two response matrices. For $0<\omega<1$ the vacuum entry of the dual slack is $L=1-\omega$. Its Schur complement has entries
$$
S_{11}=L n_A-\frac{4\omega}{L},\quad
S_{22}=L(1+n_B)-\frac{(q-\omega p)^2}{L},\quad
S_{12}=L n_{AB}+\frac{2\omega}{L}(q-p).
$$
Thus the dual reduces to positivity of this real $2\times2$ matrix. The value $\omega=1$ is infeasible since its vanishing vacuum entry leaves a nonzero vacuum to response block in the $u$ direction.

Consider the receiver in these coordinates with rank-one vector $(\sqrt{1+n_A},1,0)$. It disregards the Bob response and attains the ratio
$$
\omega_0=\frac{\sqrt{1+n_A}-1}{\sqrt{1+n_A}+1}.
$$
This gives an upper bound on $\omega_*$. It is exactly the value where $S_{11}$ vanishes. If $\omega_*<\omega_0$, any optimal dual slack has $S_{11}>0$ and therefore rank at least two on the three-dimensional space. Complementary slackness puts the range of an optimal $K$ inside its null space, so the optimal $K$ has rank one. If $\omega_*=\omega_0$, the displayed Bob-insensitive vector is already optimal and rank one. At zero loss the same vector with $n_A=0$ gives perfect rejection. In all cases the rank-one matrix gives a physical small-window effect by the construction of Section 120.

### When the receiver that cancels Bob's response attains the optimum

For any fixed $\omega\in(0,\omega_0]$ let $d=|q-p|$. Choose its sign opposite to $n_{AB}$ to minimize the squared off-diagonal entry. For fixed $d\in[0,2]$, the feasible minimum of $|q-\omega p|$ is $(d-L)_+$, found by varying $p,q$ in their unit intervals with their difference fixed. Therefore the dual test is the existence of a $d\in[0,2]$ satisfying
$$
\begin{aligned}
S_{11}&=L n_A-4\omega/L\ \ge0,\\
L^2(1+n_B)&\ge(d-L)_+^2,\\
S_{11}\left[L(1+n_B)-\frac{(d-L)_+^2}{L}\right]
 &\ge\left[L|n_{AB}|-\frac{2\omega}{L}d\right]^2.
\end{aligned}
$$
The last condition minimizes a convex piecewise quadratic in one variable on the interval given by the second. This gives an explicit small optimization for the exact worst-case value. At $\omega=\omega_0$, for $n_A>0$, the last inequality requires $d=2|n_{AB}|/n_A$. Hence the measurement that cancels Bob's response is optimal exactly when
$$
\frac{2|n_{AB}|}{n_A}
\le \min\!\left\{2,\ (1-\omega_0)(1+\sqrt{1+n_B})\right\}.
$$
Otherwise a receiver that uses some Bob response improves on that measurement, while still guaranteeing its ratio at both Bob values.

### The averaged optimum is strictly lower at this loss scale

For any receiver the worst-case ratio is at least its equally averaged ratio. With positive loss the averaged optimal ratio of Section 120 is positive. Equality with the worst-case ratio would therefore require that both its false rates agree with one another and both its correct rates agree with one another, as well as attaining the averaged optimum. The latter forces the one-photon block of $K$ to be proportional to the projection in direction $R^{-1}u$, where $R=uu^*+vv^*+B$. But constancy in both pairs of rates requires $\operatorname{Re}(u^*Cv)=0$ for that block $C$, by subtracting the two within-pair rate differences. For the equal-gap detector write $u=-k(\lambda,1)$ and $v=-k(1,\lambda)$ with a common positive $k$ and diagonal $B$. Direct inversion gives
$$
u^*R^{-1}v=\frac{k^2\lambda\,\operatorname{tr}B}{\det R},
$$
which is nonzero for every positive critical optical loss in either arm. Thus the averaged optimal block cannot meet the two within-pair equalities. Attainment of the robust optimum makes the gap strict.

For example, at $r=0.48$ take $\lambda=-r/(1+\sqrt{1-r^2})$, $u=(r+\lambda,-1-r\lambda)$ and $v=(-1-r\lambda,r+\lambda)$. With loss coefficients $(\gamma_A,\gamma_B)=(0.4,0)$ the averaged value is about $0.01016716$ and the robust value is $0.01019427$, attained by the measurement that cancels Bob's response. For $(0,0.6)$ the averaged value is about $0.00095861$, the robust value is $0.00097325$, and the upper bound from canceling Bob's response is $0.00101834$. The two examples differ in whether the exact worst-case receiver benefits from retaining some sensitivity to Bob's value.

## 122. Local number readout attains the optimal error ratio at positive throughput

Sections 120–121 find the optimal averaged and worst-case false-to-correct ratios at critical optical loss with a joint hidden-field receiver. Both optima admit a rank-one matrix in the vacuum and one-photon rate problem. For the same fixed setting pair, either ratio is attainable at a positive declaration rate by local measurements and **one additional bit** per window. This receiver uses the full public compensation of Section 104 at both sites. The absolute rates are rescaled by the probability and overlap costs of the local readout.

### A local product effect realizes any rank-one rate direction

Let $S$ be the two-mode squeeze with $S|0,0\rangle=|\Psi_\lambda\rangle$. Use the original undisplaced hidden-field coordinates after removing the common public offset, with the appropriate attenuation of that offset on each received arm. Put $q=\lambda^2>0$ and abbreviate
$$
\Omega=|\Psi_\lambda\rangle,\qquad
e_A=S|1,0\rangle,\qquad e_B=S|0,1\rangle.
$$
The two physical one-photon tangent vectors may be written $e_A=\sqrt{1-q}\,a^\dagger\Omega$ and $e_B=\sqrt{1-q}\,b^\dagger\Omega$. This follows from the two-mode squeezing identities or directly from the geometric Schmidt coefficients. Projecting Alice's mode onto number $n$ gives the following three Bob vectors:
$$
\begin{aligned}
\langle n|\Omega\rangle&=c_n|n\rangle,\qquad c_n=\sqrt{1-q}\,\lambda^n,\\
\langle n|e_A\rangle&=a_n|n-1\rangle,\qquad a_n=(1-q)\sqrt n\,\lambda^{n-1},\\
\langle n|e_B\rangle&=b_n|n+1\rangle,\qquad b_n=(1-q)\sqrt{n+1}\,\lambda^n .
\end{aligned}
$$
The absent term in the second line at $n=0$ is zero. Conditioning one mode of a two-mode Gaussian pair by photon number is a standard quantum measurement operation. [Korolev et al.](https://arxiv.org/abs/2312.14643).

Take a rank-one direction $\zeta=(z_0,w_A,w_B)$ for the rate matrix of Section 120 and normalize $\|w\|=1$, where $w=(w_A,w_B)$. A common positive scaling of the rate matrix leaves its error ratio unchanged. Use $n=1$ for Alice's success bit. For a particular $n\ge1$, define
$$
\kappa_n(w)=\left(\frac{|w_A|^2}{|a_n|^2}+\frac{|w_B|^2}{|b_n|^2}\right)^{-1}.
$$
Bob's tentative event is projection onto the normalized version of
$$
g_{n,h}=\sqrt{\kappa_n}\left(
      \frac{w_A}{a_n}|n-1\rangle
      +\sqrt h\,\frac{z_0}{c_n}|n\rangle
      +\frac{w_B}{b_n}|n+1\rangle\right).
$$
The leading vector has unit norm. For the joint product vector $|n\rangle_A\otimes g_{n,h}$, its three coordinates along $\Omega,e_A,e_B$, with the first divided by $\sqrt h$, tend to $\sqrt{\kappa_n}\,(z_0,w_A,w_B)$. Hence the rescaled compression of the product effect to the rate space tends to $\kappa_n\zeta\zeta^*$. Bob accepts only when Alice's flag reports her number-$1$ outcome. His measurement choice is fixed before her bit arrives.

At critical loss, the displacement term and the one-photon background of Section 120 therefore appear with exactly the same scale $\kappa_1$ on **every** sector. The same holds for the off-diagonal coefficients of each marked CP map, using the normalized cross-block formula there. Thus when $\zeta$ is chosen as a rank-one optimum from Section 120 or 121, the local receiver attains that optimal ratio with finite positive correct rates. The joint POVM bound already applies to this local receiver, which proves equality of the attainable ratio for this objective. Bob can offer two tentative labels by using two such positive effects with weights summing to at most one, accepting either only with the same Alice flag. Both label-specific ratios then remain unchanged. This construction leaves the public instrument fixed when the additional outcomes are discarded.

### Throughput along the same rank-one direction with full photon number

Allow Alice to transmit the full count $n$, and use the corresponding Bob projection above. If $w_A=0$, the $n=0$ branch is also available with $\kappa_0=|b_0|^2$. If $w_A\ne0$, omit it. Any finite set of these branches gives the limiting rate matrix
$$
\left(\sum_{n\ {\rm used}}\kappa_n(w)\right)\zeta\zeta^* .
$$
Unbounded-count messaging is unnecessary for approaching the sum: use a finite set of counts with all other outcomes reported inconclusive. Each count gives positive throughput for $n\ge1$ and neither changes the optimal ratio nor requires a collective measurement.

The sum over all counts is the maximal scale of this particular rank-one matrix within the architecture that measures Alice's photon number and lets Bob choose an effect for each count. To see the branch bound, compress Bob's effect at a fixed $n$ along $|n-1\rangle,|n+1\rangle$. Its contribution to the one-photon block is at most $\operatorname{diag}(|a_n|^2,|b_n|^2)$ since an effect is bounded by identity. If the total limiting rate matrix is rank one in direction $\zeta$, positivity makes each branch's limiting matrix proportional to $\zeta\zeta^*$. Its scalar is then bounded by $\kappa_n(w)$ by the one-photon block inequality. For the omitted $n=0$ branch that inequality forces the scalar to vanish when $w_A\ne0$. To justify summing the upper bounds, the tail one-photon blocks are dominated by the two geometrically decaying sequences $|a_n|^2,|b_n|^2$, independent of the effects. The mean vacuum entry is bounded by the finite-rate hypothesis of Section 120. Cauchy–Schwarz forces any residual tail matrix with vanishing one-photon block to be supported on the vacuum entry alone. Such a residual cannot contribute to a nonzero rank-one direction with $w\ne0$.

For $\|w\|=1$ the sum of the scales is at most one, because
$$
\kappa_n(w)\le |w_A|^2|a_n|^2+|w_B|^2|b_n|^2,\qquad
\sum_n|a_n|^2=\sum_n|b_n|^2=1 .
$$
It equals one for either coordinate direction and is strictly smaller for directions with both components nonzero. For a mixed direction, already the omitted $n=0$ term has positive weight in the upper bound. Thus photon counting can realize the optimal ratio while leaving a quantitative penalty in the rate scale. This scale result concerns photon-number conditioning and the specified rank-one direction. Section 123 bounds the rate of any binary local measurement for a mixed real direction.

## 123. A one-bit receiver has a strict rate penalty for mixed signal directions

Section 122 attains the optimal error ratio with a local bit and gives its rate for photon counting. There is also a limitation for **arbitrary** binary local measurements in that architecture. Fix the displaced two-mode signal pair with full public compensation, and let $w=(a,b)$ be a real unit one-photon direction with $ab\ne0$. If the limiting one-photon block of a declaration is $\kappa\,ww^*$, the coefficient $\kappa$ for a one-way one-bit receiver is bounded strictly below the joint value one. Bob may accept on either bit value. The statement allows additional fixed normal shared auxiliary states with no sector dependence. The gap need not be uniform over sequences of auxiliary states that vary with the reporting mesh.

### Full strength would require perfect separation of three vectors

Use the physical vectors $\Omega,e_A,e_B$ of Section 122 and write $e_w=a e_A+b e_B$ and $e_\perp=-b e_A+a e_B$. An Alice two-outcome measurement followed by Bob's decision gives a label effect of the form
$$
E=A_0\otimes B_0+A_1\otimes B_1,\qquad A_0+A_1=I,\quad 0\preceq A_j,B_j\preceq I .
$$
The operators may act on the local signal and the local auxiliary system. For an additional fixed shared state we may give a purification to Alice. The three vectors of interest then have that same shared pure factor. Local supports can be compressed to the Schmidt supports of that factor.

A full-strength rank-one declaration would tend to accepting $e_w$ with certainty while rejecting $\Omega$ and $e_\perp$. To rule this out, represent the three bipartite vectors by their Hilbert–Schmidt coefficient operators from the conjugate Alice space to the Bob space. Write these as $T,L_w,L_\perp$, respectively. For the signal alone the number basis gives the identification with the ordinary complex-conjugate copy of Alice's space. A shared auxiliary state in its Schmidt bases tensors each operator with its auxiliary Schmidt operator. This is the operator version of the conditional-state orthogonality condition in one-way local discrimination. [Nathanson](https://arxiv.org/abs/1310.4220).

Let $P_j$ be the support of $A_j^\top$ in the conjugate Alice space. Full acceptance of $e_w$ implies $\operatorname{ran}(L_wP_j)\subseteq\ker(I-B_j)$. Zero acceptance of $\Omega$ and $e_\perp$ requires $\operatorname{ran}(TP_j)$ and $\operatorname{ran}(L_\perp P_j)$ to lie in $\ker B_j$. This follows by taking the squared norms of the corresponding product effects applied to the three states, separately for both bit values. In particular $P_j L_\perp^* L_w P_j=0$.

Even if the support projections of the two effects overlap, one can take the orthogonal decomposition $Q_1=P_1$ and $Q_0=I-P_1\preceq P_0$. The two vanishing compressions still hold for these smaller supports. For the self-adjoint part
$$
K=\tfrac12(L_\perp^*L_w+L_w^*L_\perp)
$$
this would give $Q_0KQ_0=Q_1KQ_1=0$, hence $(Q_0-Q_1)K(Q_0-Q_1)=-K$. In particular the trace of $K^3$ would have to vanish.

### The squeezed-state coefficient operators violate that condition

For the signal modes alone let $U_A,U_B$ be the maps for $e_A,e_B$. Their actions from Section 122 are
$$
U_A|n\rangle=(1-q)\sqrt n\,\lambda^{n-1}|n-1\rangle,\qquad
U_B|n\rangle=(1-q)\sqrt{n+1}\,\lambda^n|n+1\rangle ,
$$
where $q=\lambda^2$ and the first term at $n=0$ is zero. Set $D=U_B^*U_B-U_A^*U_A$ and $O=U_A^*U_B+U_B^*U_A$. Then
$$
K=ab\,D+\tfrac12(a^2-b^2)O .
$$
Here $D$ is diagonal with entries $(1-q)^2[(n+1)q^n-nq^{n-1}]$, while $O$ changes the number by two. The two diagonal operators in $D$ have equal trace. In the detector $0<q<(\sqrt2-1)^2<1/2$, so the first diagonal of $D$ is positive and all the other entries are strictly negative. Their absolute values sum to the first entry. Therefore $\operatorname{tr}D^3>0$.

The trace of $DO^2$ can be computed from the squared matrix element $(1-q)^4(n+1)(n+2)q^{2n+1}$ between $n$ and $n+2$. Each such element contributes its square times $D_{nn}+D_{n+2,n+2}$. The resulting geometric sums give
$$
\operatorname{tr}(DO^2)
=\frac{2q(1-q)^9(1+q)}{(1-q^3)^4}>0 .
$$
Terms with one $O$ have zero trace, and $\operatorname{tr}O^3=0$ since three such number steps cannot return to the starting number. Thus
$$
\operatorname{tr}K^3
=(ab)^3\operatorname{tr}D^3+
3ab\left(\tfrac12(a^2-b^2)\right)^2\operatorname{tr}(DO^2)\ne0
$$
when $ab\ne0$. A fixed normal shared auxiliary factor replaces $K$ by $K\otimes \tau_A$ on the Schmidt supports, with $\tau_A$ its reduced density. It multiplies the cubic trace by $\operatorname{tr}\tau_A^3>0$. Hence the obstruction also holds there.

### From perfect separation to a strict limiting gap

For a fixed auxiliary resource, the tuple of three effects $(A_1,B_0,B_1)$ ranges over a weak-operator compact set on separable Hilbert spaces. Expectations of its product effects in fixed vectors are continuous there: approximate each vector by finite sums of product vectors and use the uniform operator-norm bound for the remainder. The maximum acceptance on $e_w$ among effects rejecting $\Omega,e_\perp$ is therefore attained. The obstruction above makes this maximum $\kappa_{\rm bit}(w)<1$. Compactness also shows that the maximum under $\langle\Omega,E\Omega\rangle+\langle e_\perp,E e_\perp\rangle\le\varepsilon$ tends to this value as $\varepsilon\downarrow0$.

At critical loss, the rate reduction of Section 120 gives mean vacuum probability $O(h)$ for an order-$h$ label. A limiting one-photon block $\kappa ww^*$ also gives vanishing mean acceptance of $e_\perp$. For effects depending on the public waveform, the probability under the reference of violating the preceding $\varepsilon$ condition therefore goes to zero for each fixed $\varepsilon>0$. Applying the compact bound to the remaining waveforms and then letting $\varepsilon$ decrease gives $\kappa\le\kappa_{\rm bit}(w)<1$. Independent shared classical randomization obeys the same estimate after conditioning on its value. The positive-rate one-bit construction of Section 122 is thus consistent with a strict rate penalty for every mixed real direction in this model. The bound does not address increasing auxiliary entanglement with the mesh or more than two Alice messages. Section 124 treats the coordinate directions and gives a three-message construction for them.

## 124. Three messages suffice at full rate for either coordinate direction

Keep the fixed-state resource model of Section 123, with the public compensation available to both receivers. The strict one-bit penalty extends to the two coordinate directions and to complex directions. For either coordinate direction, three possible Alice messages are sufficient to realize the full rank-one mark matrix, including an arbitrary finite vacuum coefficient. These statements concern the scale of the first-order instrument, not which loss rates make its labels correct.

### A two-message obstruction on the coordinate axes

The perfect-separation requirement of Section 123 would give an orthogonal pair $Q_0,Q_1$ on the conjugate Alice space with both diagonal blocks zero for the two operators
$$
V=T^*L_w,\qquad F=L_\perp^*L_w .
$$
The first uses rejection of the squeezed vacuum and the second uses rejection of the orthogonal tangent direction. Therefore the self-adjoint unitary $J=Q_0-Q_1$ would satisfy $JVJ=-V$ and $JFJ=-F$. It follows that
$$
\operatorname{tr}(F^*V^2)=0
$$
by conjugating the product by $J$.

For $w=e_A$, use $L_w=U_A$ and $L_\perp=U_B$ from Section 123. The operator $V=T^*U_A$ lowers the number by one with weight $(1-q)^{3/2}\sqrt n\,\lambda^{2n-2}$ for $n\ge1$. The operator $F=U_B^*U_A$ lowers by two with weight $(1-q)^2\sqrt{n(n-1)}\,\lambda^{2n-3}$. Thus $F^*V^2$ is diagonal and
$$
\operatorname{tr}(F^*V^2)=
(1-q)^5\sum_{n\ge2}n(n-1)\lambda^{6n-9}
=\frac{2(1-q)^5\lambda^3}{(1-\lambda^6)^3}\ne0.
$$
For $w=e_B$ the analogous operators raise number by one and two. In that case the diagonal terms are $(1-q)^5(n+1)(n+2)\lambda^{6n+5}$, giving $2(1-q)^5\lambda^5/(1-\lambda^6)^3\ne0$. A fixed normal shared auxiliary factor replaces each of $V,F$ by its tensor product with the auxiliary reduced density on the conjugate Alice space. This multiplies the trace by the strictly positive trace of the cube of that density. Thus fixed auxiliary entanglement leaves the obstruction.

For a complex direction, opposite local phase rotations preserve $\Omega$ and give opposite phases on $e_A,e_B$, since their local number differences are $+1$ and $-1$. These rotations and a common vector phase turn the direction into a real one, with the orthogonal direction transformed along with it. The mixed real directions are covered by Section 123 and the two remaining axes by the trace calculation above. The compactness and averaging argument of Section 123 then gives a strict gap from full strength for all one-photon directions with only two Alice messages and fixed normal resources. The use of exact conditional-state orthogonality is in the one-way discrimination setting. [Nathanson](https://arxiv.org/abs/1310.4220).

### A full-strength measurement with three messages

Let the desired physical tangent be $e=e_A$ or $e_B$, and put $\Delta=-1$ or $+1$, respectively, for the corresponding difference of Bob's number from Alice's. In the notation of Section 122,
$$
\Omega=\sum_{n\ge0} c_n|n,n\rangle,\qquad
e=\sum_{n:\,n+\Delta\ge0} d_n|n,n+\Delta\rangle ,
$$
where $d_n=a_n$ for $e_A$ and $d_n=b_n$ for $e_B$. The other tangent is supported at the opposite number difference.

Alice measures her number modulo three and communicates its residue $m\in\{0,1,2\}$. Bob can identify the desired tangent by testing his number residue $m+\Delta$. The vacuum and the orthogonal tangent have residues $m$ and $m-\Delta$, both different from it. This gives unit acceptance on the desired tangent and zero acceptance on the two other vectors.

To realize a general rank-one matrix with coordinates $\zeta=(z_0,e)$ in the vacuum and one-photon rate space, tilt the accepting projection on Bob's side. For a received residue $m$ define the orthonormal vectors
$$
g_{n,h}=
\frac{|n+\Delta\rangle+\sqrt h\, z_0(d_n/c_n)|n\rangle}
{\sqrt{1+h|z_0d_n/c_n|^2}},
\qquad n\equiv m\pmod 3,\quad n+\Delta\ge0 .
$$
The number pairs are disjoint within each residue. Bob uses projection onto the closed span of these vectors. At $h=0$ this is the residue test with any unpaired vector omitted. The orthogonal tangent remains rejected, since its residue differs from both residues used in each two-level vector.

For the acceptance map, identify each retained $g_{n,h}$ with $|n+\Delta\rangle$. Applied to the desired tangent it converges in norm to the identity on that vector. Applied to $\Omega$, its output divided by $\sqrt h$ converges to $\overline{z_0}\,e$. In fact the $n$th coefficient in the rescaled vacuum output is $\overline{z_0}d_n/\sqrt{1+h|z_0d_n/c_n|^2}$. The bound by $|z_0d_n|$ gives convergence by summability even though $d_n/c_n$ grows with number. Thus the rescaled compression of the label effect on the vacuum and one-photon space converges to $\zeta\zeta^*$. It has the unit one-photon block of the optimal joint scale and the required vacuum and cross entries.

The compensated critical-loss expansion of Section 120 now gives the same complete first-order mark map as the full-strength joint receiver for this direction, including the optical-loss term. The construction uses three classical outcomes from Alice, her local number residue measurement and Bob's conditional local projection. Forgetting the added outcomes preserves the original public instrument. Together with the obstruction, three is the minimum number of messages for either coordinate direction with fixed normal resources. The construction specifies full strength for one label effect. Simultaneous full-strength effects for different directions would also have to obey the joint POVM constraint.

## 125. Unused field modes can supply the resources for the full joint rate

Fix a known setting pair, hold the probes constant on a reporting window, and supply the full public waveform as receiver side information as in Section 122. Critical vacuum loss of order at most the window length is allowed on both hidden arms. Access to a growing but finite number of the other temporal modes of that same window, and a single Alice-to-Bob message of $O(\log\log(1/h))$ bits, suffices to recover **every joint first-order mark map of Section 120**. This uses the auxiliary entanglement of the detector field. It recovers the joint benchmark at the specified signal loss, including the loss contribution if that benchmark has false declarations.

### Restricting the joint measurement to a finite Alice subspace

Let $P_N$ restrict Alice's compensated physical signal mode to photon numbers $0,\ldots,N$, with $d=N+1$. It acts trivially on Bob. Apply it to the vectors $\Omega,e_A,e_B$ of Section 122. Their truncated versions are still orthogonal because their number differences are $0,+1,-1$. Let their squared norms be $p_0,p_A,p_B$. In the number basis of that section,
$$
p_0=1-q^{N+1},\quad
p_A=1-q^N[(N+1)-Nq],\quad
p_B=1-q^{N+1}[(N+2)-(N+1)q] .
$$
Write $J_N$ for the map from the vacuum and one-photon rate space whose columns are the three truncated vectors divided by their respective squared norms. Its adjoint sends the three original vectors to the three coordinate vectors, and $\|J_N\|^2=(\min_i p_i)^{-1}$.

For the desired finite family $K_j$ of Section 120 use the physical effects
$$
E_{j,N,h}=c_{N,h}J_N D_h K_j D_h J_N^*,\qquad
D_h=\operatorname{diag}(\sqrt h,I_W),\qquad
c_{N,h}=\frac{\min_i p_i}{1+C\sqrt h}.
$$
For a sufficiently large fixed $C$, their sum is bounded by identity because the one-photon blocks of the $K_j$ sum to at most identity. The residual outcome is inconclusive. These effects are supported inside the Alice cutoff, and their rescaled compressions to the **original** three vectors are exactly $c_{N,h}K_j$. Thus there is no vacuum misclassification from truncation. As $N\to\infty$ and $h\to0$, the coefficient $c_{N,h}$ tends to one. The first-order expansion of Section 120 applies uniformly to this sequence of effects: their norms are bounded and their vacuum probabilities are $O(h)$. It recovers the specified joint mark maps, including the critical optical background.

If Alice could move this $d$-dimensional cutoff register to Bob, he could perform the effects above locally. A maximally entangled pair of dimension $d$ and the $d^2$-outcome teleportation measurement implement this transfer, including when the register is entangled with Bob's original signal and the system. Alice's only quantum operation on the signal before that transfer is the projection onto her cutoff. One classical message can encode its failure or the teleportation outcome. [Bennett et al.](https://doi.org/10.1103/PhysRevLett.70.1895).

### Supplying the entangled register from the same field

In a fixed-probe window the sector-dependent displacement is in the constant temporal mode. Conditional on the full public waveform, orthonormal temporal modes perpendicular to it give independent additional pairs of squeezed hidden modes with the same covariance and common, removable displacements. Choose $L$ such pairs. The compensation on each arm uses its known public shift, multiplied by that arm's transmission amplitude if applied after loss. The resulting auxiliary pairs are independent of the signal and the sector conditional on the public waveform. They have the same centered preparation and loss law for every waveform.

In the absence of loss, measuring the total photon number on each side gives identical outcomes $n$. Conditional on that value the pair of local $L$-mode registers is maximally entangled in dimension
$$
D_L(n)=\binom{n+L-1}{L-1}.
$$
Indeed each vector of occupations with sum $n$ has the same amplitude proportional to $\lambda^n$. This is the established total-number concentration of two-mode squeezed states. [Duan et al.](https://arxiv.org/abs/quant-ph/9912017). The sites agree in advance on an ordering of the occupation vectors and divide them into blocks of size $d$. Their local block tests have correlated outcomes on the maximally entangled state. If both use the corresponding full block, local relabeling supplies a maximally entangled pair in dimension $d$. Only the final incomplete block is unusable, with weight below $d/D_L(n)$. For $n\ge1$ the original dimension is at least $L$. The grouping uses local total and block outcomes, with no need to transmit a block address on the no-loss branch.

When the auxiliary arms also suffer uniform pure loss, compare their **received** totals. Alice appends hers, capped at a finite $M$, to the teleportation outcome. Bob uses the transferred register only when that total equals his own, both sides had full blocks, and Alice's signal cutoff succeeded. In particular a loss on only one arm cannot pass the total-number comparison. On the branch where no auxiliary photon was lost, the vacuum-environment Kraus operator in each input total-number sector attenuates all vectors by the same scalar. Thus every accepted full block there is still an exact maximally entangled register. Alice may perform her local teleportation measurement before the comparison is made at Bob.

The total input number $n$ has mean of order $L$ and second moment of order $L^2$, for fixed $q$. Conditional on $n$, total lost numbers on the two arms are independent binomials with parameters $n,\epsilon_A$ and $n,\epsilon_B$. Equivalently the total-count loss effects on each fixed-number space are scalars, so this statement also holds for the coherent superposition within that space. Hence the probability of losing at least one photon on **both** arms is bounded by $\epsilon_A\epsilon_B\,\mathbb E[n^2]=O(h^2 L^2)$. This bounds every incorrect auxiliary acceptance due to equal nonzero losses. It also bounds the trace of any marked contribution from that branch uniformly on signal inputs, because the auxiliary state is independent of the signal after public compensation.

The probability of a successful no-loss resource is at least
$$
1-(1-q)^L-d/L-O(L/M)-O(hL).
$$
The subtractions bound the zero-total event, the incomplete block, the total exceeding the cap, and any loss, respectively. This lower bound tends to one with $d/L\to0$, $L/M\to0$ and $hL\to0$.

### The induced continuum instrument and resources

For example take $d=\lceil\log(1/h)\rceil+1$, $L=d^2$, $M=L^2$ at small $h$, in the fixed time units of the detector. Then $N=d-1$ tends to infinity, the probability of a good auxiliary register tends to one, and the whole marked error due to incorrect auxiliary acceptance is $O(h^2L^2)=o(h)$ per window. On good branches the teleportation is exact on the cutoff signal, so the mark maps are those of $E_{j,N,h}$ with the sector-independent good-resource probability as a multiplier. The auxiliary failure probability need only tend to zero, since the intended marked maps already have size $O(h)$ per window. Incorrect acceptance requires the stronger $o(h)$ bound proved above. Both facts are needed for the limiting rates.

One classical message with at most $(M+1)d^2+1$ values can send the capped total and the correction index, or failure. Its bit length is $O(\log\log(1/h))$, in addition to the shared public compensation data. The number of orthogonal mode pairs used per window is $O(\log^2(1/h))$. At fixed resolution these are finite operations on outgoing fields. They use ideal access to increasingly many temporal modes, reliable communication of the correction, and the one-way delivery convention. Bob can use the mark only after receiving that message.

The complete readout, including resource failures, preserves the public instrument after its extra outcomes are discarded. On bounded horizons the first-order accepted maps and their complementary no-declaration maps converge to the joint benchmark. One can use the same finite-sector comparison as in Sections 110 and 114: the good-resource multiplier tends to one uniformly for the fixed setting pair, the normalized cutoff effects have the prescribed rate matrices, and the incorrect-resource map contributes $o(h)$ in integrated trace norm per window. The growing auxiliary system is essential to the resource accounting in this construction. Sections 123–124 give a different limit on protocols with a fixed normal auxiliary state and only two Alice messages.
