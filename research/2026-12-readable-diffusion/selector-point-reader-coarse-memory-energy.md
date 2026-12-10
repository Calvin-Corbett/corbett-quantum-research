# Spatial readout resolution, controller memory, and release energy

A controller that receives a click time and a spatial bin of side $\delta$ has a larger recovery problem than a controller that receives the exact location. In the point-density experiment with probe width $\epsilon$, the state conditioned on the bin has of order $(\delta/\epsilon)^3$ appreciably occupied eigenmodes. On a fixed $n$-particle sector, a reversible controller with a $D$-dimensional memory can achieve, and must pay, a mean release energy of order
$$
1+\left(\frac{(\delta/\epsilon)^3}{D}\right)^{2/(3n)} .
$$
The lower bound allows arbitrary global feedback. The matching upper bound uses a unitary designed for a known input and allows global control. In particular, keeping the release energy bounded requires memory dimension of order at least the number of unresolved spatial cells.

This adds a resource bound to the [number-preserving point reader](selector-point-reader-number-preserving-release.md) for [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). The spectral steps use the standard variational principle of [Ky Fan](https://pmc.ncbi.nlm.nih.gov/articles/PMC1063464/) and the ordering of state eigenvalues against energy levels familiar from [Allahverdyan, Balian and Nieuwenhuizen](https://arxiv.org/abs/cond-mat/0401574). The calculation supplies the spectrum estimates for the coarse density click.

## 1. The conditional state of an unresolved count

Use the Coulomb Hamiltonian $H_n$ on the symmetric $n$-particle space on the unit three-torus, $n\ge1$. Put $\mathsf H=H_n+c_n\ge I$, with form equivalent to $I-\Delta_X$. The compact resolvent allows a translation eigenvector $\psi_0$ in a finite-energy eigenspace of $H_n$. It has unit norm, belongs to the $H^2$ domain, and transforms under simultaneous translation of the particles by a scalar phase. This fixed input suffices for a lower bound on a controller intended to work for general inputs.

Use a nonnegative smooth probe $g_\epsilon$ supported within $\epsilon$, obtained by the fixed-strength scaling $g_\epsilon(x)=\epsilon^{-3/2}g(x/\epsilon)$ with a fixed nonzero bump $g$. Let $S=\|g_\epsilon\|_2^2=\|g\|_2^2$. Then $\|g_\epsilon\|_1^2=O(S\epsilon^3)$ and $\|\nabla g_\epsilon\|_2^2=O(S\epsilon^{-2})$. The spatial count operator is $L_\epsilon(u;X)=\sum_i g_\epsilon(u-x_i)$. Up to the time $t$ of the first count the unnormalized state is $\psi_t=K_\epsilon(t)\psi_0$, where the generator of $K_\epsilon$ is $-iH_n-C_\epsilon/2$ and $C_\epsilon=\int L_\epsilon(u)^2du$. As in the earlier [first-count instrument](selector-point-density-count-and-removal.md), $0\le C_\epsilon\le n^2 S I$.

The controller receives the exact first-count time and a cube $B$ of side $\delta\ge\epsilon$ containing the location. The location within that cube is unrevealed. The normalized conditional matter state is
$$
\rho_B=\frac{1}{p_B}\int_B |X(u)\rangle\langle X(u)|\,du,\qquad
X(u)=L_\epsilon(u)\psi_t,\qquad
p_B=\int_B\|X(u)\|^2du .
\tag{1}
$$
Here $p_B$ is the count probability density in time. The controller can apply any unitary to the matter and a memory of dimension $D$, initially in a known pure state and uncorrelated with the matter. The memory can be ignored at the output. This is the only extra system available to take up unresolved information. A reset coupled to a larger unreported environment changes this resource model.

Since $K_\epsilon(t)$ commutes with simultaneous spatial translations, $\psi_t$ retains its translation character, and $\|X(u)\|$ is constant in $u$. Nonnegativity of the probe gives $C_\epsilon\ge nS I$. Thus $p_B\ge |B|nS\|\psi_t\|^2$, and $\|\psi_t\|^2\ge e^{-n^2ST}$ for $0\le t\le T$. There is a uniform $H^2$ bound on $\psi_t$. The contraction $K_\epsilon(t)$ preserves the domain of its generator $-iH_n-C_\epsilon/2$ and commutes with that generator there. As $C_\epsilon$ is uniformly bounded, $\|H_n\psi_t\|\le\|H_n\psi_0\|+n^2S\|\psi_0\|$. The Coulomb graph norm controls $H^2$. In particular, Fourier summation in any one coordinate gives a uniform $L^\infty_{x_i}L^2_{X_{\hat i}}$ bound on the wavefunction slices. The sum of $\langle k\rangle^{-4}$ on the three-dimensional one-particle lattice is finite.

For an arbitrary matter test vector $v$, the amplitude $\langle v,X(u)\rangle$ is a convolution of $g_\epsilon$ with the sum of the partial transition densities in the coordinates $x_i$. The $L^2$ norm of that sum is at most $C\|v\|$ by the slice bound and Cauchy–Schwarz. Young's inequality gives
$$
\int_B|\langle v,X(u)\rangle|^2du\le C S\epsilon^3\|v\|^2,\qquad
\|\rho_B\|\le C(\epsilon/\delta)^3 .
\tag{2}
$$
The constants may depend on the fixed input and horizon. The estimate applies to the actual finite-resolution no-click evolution, not just its point limit.

## 2. Energy and memory lower bound

Write $M=(\delta/\epsilon)^3$. Unitary feedback preserves the spectrum of $\rho_B$ tensored with the initial pure memory. For the spectral projector $P_\Lambda=\mathbf 1_{\{\mathsf H\le\Lambda\}}$ on matter, testing energy at most $\Lambda$ after feedback is a projector of rank $D\operatorname{rank}P_\Lambda$ on the joint space. The kinetic comparison and lattice mode counting give $\operatorname{rank}P_\Lambda\le C_n\Lambda^{3n/2}$ for $\Lambda\ge1$. Equation (2) implies, uniformly over such feedback,
$$
\Pr(\mathsf H\le\Lambda\mid t,B)\le C D\Lambda^{3n/2}/M.
\tag{3}
$$
If the matter mean energy is $E_{\rm out}$, at least half its weight is at energy at most $2 E_{\rm out}$ by Markov's inequality. Hence $E_{\rm out}\ge c[1+(M/D)^{2/(3n)}]$.

If $D/M\to0$, every fixed finite-rank matter test loses its weight, even when the feedback is chosen separately for each time and bin. This follows either by the rank argument directly or by approximation by low-energy spectral projectors. Since a first count has probability bounded away from zero on this input over every fixed positive horizon, the normalized first-count branch cannot yield a normal matter output in this regime. For bounded mean energy, the memory requirement is at least $3\log_2(\delta/\epsilon)-O(1)$ qubits. An apparatus that can use the fine location itself is outside the coarse controller model.

## 3. Matching energy upper bound

The needed upper bound on the conditional spectrum follows from regularity on the reported bin. Let $F:L^2(B)\to\mathcal H_n$ have vector kernel $u\mapsto X(u)$ and put $\Gamma=F^\dagger F/p_B$. The nonzero eigenvalues $\lambda_j$ of $\Gamma$ and $\rho_B=FF^\dagger/p_B$ coincide, in decreasing order. In the Neumann Laplacian form on the bin,
$$
\operatorname{tr}(\Gamma(-\Delta_B^{\rm N}))
=\frac{\int_B\|\nabla_u X(u)\|^2du}{p_B}
\le C\epsilon^{-2}.
\tag{4}
$$
The numerator divided by $|B|$ is constant under translation and is at most $n^2\|\nabla g_\epsilon\|_2^2\|\psi_t\|^2$ by integrating over the torus. The denominator has the lower bound in §1. Equation (4) uses only the weak spatial gradient and does not impose a boundary condition on the kernel.

Write $\mu_j$ for the Neumann eigenvalues on the cube, starting with zero and ordered increasingly. The trace in (4) is at least $\sum_j \lambda_j\mu_j$ by ordering the largest weights against the lowest energies. This follows from the rank-projector variational bound applied to the cumulative energy eigenspaces. The cube spectrum has $\mu_j\ge c\delta^{-2}(j-1)^{2/3}$. Consequently
$$
\sum_j\lambda_j j^{2/3}\le C M^{2/3}.
\tag{5}
$$
The von Neumann entropy also gives the same spatial scale. Equation (2) bounds it below by $\log M-O(1)$. Comparing $(\lambda_j)$ to the probability law proportional to $\exp[-(j/M)^{2/3}]$ and using (5) bounds it above by $\log M+O(1)$. These are single-count estimates.

To build a reversible controller, take the conditional state's eigenvectors in decreasing eigenvalue order and pair the $j$th with a joint matter-memory vector at matter energy of order at most $1+(j/D)^{2/(3n)}$. There are $D$ orthogonal memory labels at each energy. For the upper growth estimate on ordered matter energies, take the first $q$ one-body Fourier modes. Their symmetric $n$-particle span has dimension of order $q^n$ and form energy at most $C_n q^{2/3}$. The min-max principle gives the required growth. Choose the joint vector assignment with enough unused vectors to extend to a unitary. For $D\ge2$, using alternating matter levels leaves an infinite complement and only changes the constant. For $D=1$, map the positive eigenvectors to the lowest levels available while reserving odd levels as needed for the kernel. This uses at most the first $2j$ levels for the $j$th positive eigenvector. Such a unitary may depend on the bin and time and on the known input; eigenbases can be selected measurably by spectral projections and a fixed basis. It preserves matter particle number on the sector. Jensen's inequality and (5) give
$$
E_{\rm out}\le C\left[1+D^{-2/(3n)}\sum_j\lambda_j j^{2/(3n)}\right]
\le C\left[1+(M/D)^{2/(3n)}\right].
\tag{6}
$$

The matter ground-state probability attainable using memory dimension $D$ is exactly $\sum_{j\le D}\lambda_j$, for a chosen ground vector. The upper bound is the rank-$D$ principle and the construction pairs those $D$ eigenvectors with the ground vector and orthogonal memory states. Equations (2) and (5) bound this probability above by $CD/M$ and its deficit above by $C(M/D)^{2/3}$. The memory holds the degree of freedom that was absent from the reported bin.

For one particle the upper bound can also be achieved by an operation confined to a fixed release cube containing the bin and a neighborhood of it. The click state is supported in that cube. Assign its eigenstates to Dirichlet eigenmodes there and extend the feedback by identity outside. This multiplies the energy constants by the fixed release-scale factor. The many-particle upper bound in (6) makes no corresponding locality or bounded control-time claim. It also applies to a single count and budgets all memory available to that recovery. Reusing a memory over many counts is a separate resource question.

## 4. Checks

I diagonalized the translation Gram matrix for a spatial box bin of width $1/4$ on a 512-point periodic one-dimensional grid, using a normalized compact cosine-squared probe. Taking the tensor product in three dimensions gave the following controls.

| $\delta/\epsilon$ | Largest three-dimensional eigenvalue | Entropy in bits | Rank needed for 90% weight |
|---:|---:|---:|---:|
| 2 | 0.165608 | 4.61691 | 24 |
| 4 | 0.030794 | 7.18298 | 135 |
| 8 | 0.004393 | 9.96510 | 913 |
| 16 | 0.000571 | 12.85508 | 6704 |

The trace was one. Across these checks the entropy minus $3\log_2(\delta/\epsilon)$ decreased from $1.61691$ to $0.85508$ bits. The finite-grid controls test the coarse spatial mixture. The Coulomb and many-particle estimates in §§1–3 use the continuum Hamiltonian and its form domain.
