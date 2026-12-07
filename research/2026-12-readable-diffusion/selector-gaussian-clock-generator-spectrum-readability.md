# What spectral continuity buys a hidden-kick reader

A fixed detector with a pure-point generator loses all information about the sign of a sufficiently broad Gaussian kick. An absolutely continuous generator law can recover the sign with error tending to zero. Nonatomic spectrum alone leaves both possibilities open: singular continuous examples give chance performance or different errors along different sequences of kick widths. In addition, finite inverse-width error for a fixed probe forces an absolutely continuous generator law with square-integrable density.

This extends the [energy-matched probe optimization](selector-gaussian-clock-energy-matched-sign-probe.md) and the continuum readability question in [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). It concerns a hidden label encoded by a controlled unitary on the clock, with arbitrary subsequent joint receivers. Spectral representations of covariant shift measurements and binary quantum discrimination are established. [Holevo](https://arxiv.org/abs/quant-ph/0307225), [Helstrom](https://ntrs.nasa.gov/api/citations/19690016211/downloads/19690016211.pdf).

## Signed outcome operator

Use the cyclic representation $\phi_z(p)=e^{-izp}$ on $L^2(\mu)$, where $\mu$ is the fixed input's generator law. The hidden label is $z\sim N(0,s^2)$. The trace-class signed operator and optimal error are
$$
 D_s=\mathbb E[\operatorname{sgn}(z)|\phi_z\rangle\langle\phi_z|],
 \qquad
 P_{\rm err}(s)=\frac{1-\|D_s\|_1}{2}.
 \tag{1}
$$
The kernel of $D_s$ relative to $\mu$ is $-i g(s(p-p'))$, with
$$
 g(x)=\sqrt{2/\pi}\int_0^\infty e^{-u^2/2}\sin(xu)\,du .
$$
This is an odd function. It obeys $g'(x)=\sqrt{2/\pi}-x g(x)$ by integration by parts, so $g(x)>0$ for $x>0$. The same integration by parts gives $|g(x)|=O(|x|^{-1})$ at infinity. Its positive maximum is unique: at a stationary point $g''=-g<0$, and $g$ increases from zero and later tends to zero. Write $x_*\simeq1.30692973$ for the maximizer and $g_*=g(x_*)\simeq0.61050303$.

## Fixed spectral types

For a fixed pure-point law the trace norm in (1) tends to zero. Indeed it does so after projecting onto finitely many atoms, since every off-diagonal kernel element vanishes at large $s$ and the diagonal is zero. Removing an atomic tail of weight $\delta$ changes the signed operator by at most $2\sqrt\delta$ in trace norm, by the rank-one difference bound before averaging.

An absolutely continuous law gives the opposite limit. Use a canonical momentum amplitude equal to the square root of its density. A conjugate position read has outcome $z+W$, with the law of $W$ fixed by the wavefunction and independent of $z$. The probability that its sign is wrong is at most $\Pr(|W|\ge|z|)$, which tends to zero by dominated convergence even when the position noise has no finite moment.

For a general law, let $p_{\rm at},p_{\rm ac},p_{\rm sc}$ be the weights of its pure-point, absolutely continuous, and singular continuous components. Write $P_{\rm sc}(s)$ for the sign error of the normalized singular continuous component if it is present. Then
$$
 P_{\rm err}(s)=\frac{p_{\rm at}}2+p_{\rm sc}P_{\rm sc}(s)+o(1).
 \tag{2}
$$
The cross blocks between mutually singular spectral components vanish in trace norm as $s$ grows. To see this, first approximate them by disjoint compact sets carrying all but arbitrarily small spectral weights. This projection costs at most a constant times the square root of the removed mass. Partition the compacts into finitely many ordered pieces so the spectra of each cross pair are separated by a positive gap. On a pair with generators $A$ and $B$ separated in that order by gap $\gamma>0$, the map $X\mapsto AX-XB$ has inverse on the trace class of norm at most $1/\gamma$. Use the Laplace integral of $e^{t(A-k)}X e^{-t(B-k)}$ with $k$ between the spectra. The cross block is the average of the conjugates $e^{-izA}X e^{izB}$ with signed weight $f_s(z)=\operatorname{sgn}(z)p_s(z)$, where $p_s$ is the centered normal density. Integrate by parts using that inverse. The result is bounded by $\|X\|_1\operatorname{Var}_{\rm tot}(f_s)/\gamma$, and the total variation of this signed weight is $4p_s(0)=O(s^{-1})$. Removing the compact approximation error proves the cross-block claim. The diagonal norms add and the preceding two limits give (2). The same argument bounds the performance of mixed-state detectors from below after granting a purifying reference. Equation (2) itself describes the pure cyclic orbit.

## A necessary density for inverse-width error

The comparison receiver given $|z|$ yields
$$
 sP_{\rm err}(s)
 \ \ge\ \frac1{\sqrt{2\pi}}\int_0^\infty e^{-z^2/(2s^2)}
       \big[1-\sqrt{1-|\widehat\mu(2z)|^2}\big]\,dz.
 \tag{3}
$$
The integral comes from the binary pure-state error for a known magnitude, using the squared overlap $|\widehat\mu(2z)|^2$. If $sP_{\rm err}(s)$ stays bounded along any sequence with $s\to\infty$, Fatou's lemma and $1-\sqrt{1-u}\ge u/2$ give $\widehat\mu\in L^2(\mathbb R)$. Plancherel then forces $\mu$ to have a density $\rho\in L^2(\mathbb R)$. One way to see this last step is to take the inverse transform in $L^2$ and identify the resulting distribution with $\mu$ against Schwartz tests. In that case,
$$
 \liminf_{s\to\infty} sP_{\rm err}(s)
         \ge \frac{\pi}{4\sqrt{2\pi}}\int_{\mathbb R}\rho(p)^2\,dp .
$$
In particular every singular law fails the inverse-width rate even on subsequences. A sufficient condition is that the canonical conjugate measurement of the amplitude $\sqrt\rho$ has finite mean absolute position: ordinary sign readout then has flat loss $\mathbb E|W|$, giving $P_{\rm err}(s)=O(s^{-1})$.

This resolves an existence question in the earlier compact optimization. Its minimizing generator law has finite flat coefficient by the Gaussian upper bound. Equation (3) therefore forces that law to have an $L^2$ density. Taking its square root as the momentum wavefunction realizes the minimizing orbit in the canonical clock itself. Together with the compactness argument for the receiver effects in that optimization, this gives an attaining probe and receiver for the flat-weight problem. The shape and value of that optimum are still undetermined.

## Two singular continuous controls

Let
$$
 p=\sum_{j\ge1}\ell_j X_j,\qquad \ell_j=2^{-j^3},
$$
with independent Bernoulli digits $X_j$ of probabilities $u_j$. Distinct prefixes determine disjoint spectral cylinders, as each first differing digit outweighs the entire subsequent tail. Each support is singular since the cover by $2^n$ cylinders of diameter at most $2\ell_{n+1}$ has total length tending to zero. It has no atoms when the largest prefix weight tends to zero, which holds for both digit laws below. Multiplication by $p$ on $L^2(\mu)$ is a bounded generator with normal pure state $1$.

Put $S_n=(\ell_n\ell_{n+1})^{-1/2}$. For $S_{n-1}\le s\le S_n$, replace each phase by its first $n$ digits. The trace-norm error is $O(s\ell_{n+1})$: bound the vector phase difference by $|z|$ times the omitted tail and average. Between blocks with different first $n-1$ digits, any two generator values differ by at least $\ell_{n-1}/2$. Since the sum of square roots of the prefix weights is at most $2^{n/2}$, the trace-norm error from removing those off-block entries is at most $O(2^n/(s\ell_{n-1}))$. Both errors tend uniformly to zero on the indicated interval, using the cubic exponent in $\ell_n$. The remaining matrix is a direct sum of two-level digit blocks with identical relative weights. It follows that
$$
 \|D_s\|_1=2\sqrt{u_n(1-u_n)}\,|g(s\ell_n)|+o(1)
 \quad (S_{n-1}\le s\le S_n).
 \tag{4}
$$

For $u_n=1/(n+1)$, the largest prefix probability is $1/(n+1)\to0$ and (4) gives $P_{\rm err}(s)\to1/2$. This detector has a nonatomic generator law yet asymptotically loses the sign.

For fair digits $u_n=1/2$, (4) gives $P_{\rm err}(x_*/\ell_n)\to(1-g_*)/2$ and $P_{\rm err}(S_n)\to1/2$. In fact these are the lower and upper limits, since $0\le|g|\le g_*$. Thus the error need not have a limit even for a fixed nonatomic generator with bounded variance.

Singular continuous probes can also approach perfect sign recovery along selected widths. Replace the binary digits by $d_n$ equally spaced values $j/(d_n-1)$ with the squared sine amplitudes below, and take $d_n\to\infty$. At width $s_n$, choose $s_n\ell_n/(d_n-1)=2\pi/(4\sqrt{2\log d_n})$. This realizes the finite grid receiver on the active digit. Measuring the earlier prefix and applying that receiver is allowed because the prefix sectors are orthogonal and the spectrum is additive. Later digits can be omitted in trace norm with error $O(s_n\ell_{n+1})$. At interscale widths $\bar s_n=1/\sqrt{\gamma_n\ell_{n+1}}$, where $\gamma_n$ is the minimum gap of the first $n$ prefixes, all those prefixes are effectively dephased and later digits are negligible. More explicitly, choose $\ell_{n+1}$ so small that $s_n\ell_{n+1}\to0$, $\bar s_n>s_n$, $\bar s_n<s_{n+1}$, and $N_n\sqrt{\ell_{n+1}/\gamma_n}\to0$, with $N_n=\prod_{j\le n}d_j$. The off-diagonal bound used above then applies with $N_n$ in place of $2^n$. One can also impose $N_n\ell_{n+1}\to0$ to keep the support singular. The maximal weights per digit tend to zero, so the law is nonatomic. This yields lower limit zero and upper limit $1/2$ without contradicting the necessary $L^2$ density for inverse-width error.

## What a fixed number of levels can achieve

If a detector can retune its spectrum as the kick width grows but has at most $d$ distinct generator levels in its cyclic probe state, it still has a positive uniform error floor $\delta_d$. To see this, write the weights $w_i$ and ordered dimensionless levels $\lambda_i=s p_i$. Optimize the trace norm of the matrix
$$
 -i\sqrt{w_iw_j}\,g(\lambda_i-\lambda_j)
$$
over all such weights and levels. Its maximum $A_d$ is attained even though the levels are unbounded. For a maximizing sequence, translate the lowest level to zero and take subsequences on which all weights and consecutive gaps converge, allowing infinite gaps. Finite gaps yield ordinary finite blocks. Blocks separated by diverging gaps decouple since $g$ tends to zero; their weighted sum cannot exceed the best smaller block, which can itself be embedded at size $d$ with zero extra weights. Induction on $d$ gives attainment. At every finite configuration the sign error is positive: the paired states for sufficiently small $|z|$ have nonzero overlap and nonzero prior weight. Thus $A_d<1$ and $\delta_d=(1-A_d)/2>0$. If only an upper bound on generator variance is imposed, the optimum $\delta_d$ can be realized at every sufficiently large $s$ by using the maximizing dimensionless gaps divided by $s$.

For two levels the trace norm is $2\sqrt{w(1-w)}|g(\lambda_1-\lambda_0)|$, so the exact floor is $(1-g_*)/2=0.19474848\ldots$. The optimal gap is $x_*/s$ and the weights are equal. A fixed gap, in contrast, always gives error tending to $1/2$.

Growing the number of levels permits low error. Use an equally spaced grid with period $L$, and amplitudes $a_j=\sqrt{2/(d+1)}\sin(\pi(j+1)/(d+1))$, $j=0,\ldots,d-1$. Measure the covariant phase modulo $L$ and take the sign of the centered outcome. Its wrapped error $W$ obeys $\mathbb E\cos(2\pi W/L)=\sum_j a_ja_{j+1}=\cos(\pi/(d+1))$. The quadratic bound on $1-\cos$ for angles in $[-\pi,\pi]$ gives $\mathbb E|W|\le\pi L/[4(d+1)]$. On $|z|\le L/4$, an error requires $|W|\ge|z|$. Hence the sign error is bounded by $\Pr(|z|>L/4)+2p_s(0)\mathbb E|W|$. Taking $L=4s\sqrt{2\log d}$ gives $\delta_d=O(\sqrt{\log d}/d)$.

## Independent checks

The scalar sweep gave $x_*=1.3069297277$ and $g_*=0.6105030316$. Direct diagonalization of the finite-prefix signed operator for fair digits gave trace norm $0.6105030316$ at the active widths for prefixes of lengths three through eight. At the corresponding between-scale widths, the prefix trace norms decreased from $2.153\times10^{-6}$ to $1.739\times10^{-33}$. For the biased law at the active widths the same calculation gave $0.52871113$ and $0.38372519$ at lengths three and eight, respectively, matching the contracting factor in (4). The analytic tail bounds justify passing from these finite prefixes to the fixed singular continuous probes.
