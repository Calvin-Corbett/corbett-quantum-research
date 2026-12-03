# Coulomb dynamics and the point-density readout limit

Coulomb interactions can be kept in a continuum measurement of smeared particle density. At fixed smooth smearing the full homodyne record exists, and a single signed time-multiplexed detector approximates it with an energy-constrained $O(\sqrt h)$ timing bound. Removing the spatial smearing gives a different limit. At finite nonzero squared probe strength $s$, compact measurements see the subnormalized Coulomb state $e^{-nsT}U_T\rho U_T^\dagger$ on the $n$-particle sector. An ordinary density operator therefore fails to represent the limit even at finite total rate.

This advances the singular-interaction case of [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11) using a number-density monitor. The [earlier two-body result](selector-field-two-body-interaction.md) instead uses field quadratures that change particle number. Smeared density is standard in continuous localization and measurement models. The results here concern the switched instrument and trace-norm behavior as the smearing shrinks while the Coulomb dynamics continues. See [Ghirardi, Pearle and Rimini](https://doi.org/10.1103/PhysRevA.42.78) and [Tilloy and Diósi](https://arxiv.org/abs/1509.08705).

## 1. The Coulomb instrument at fixed smearing

Use $n\ge1$ identical particles of mass $m_0$ on the unit three-torus, with symmetric wavefunctions and
$$
H=-\frac{1}{2m_0}\Delta_X+\sum_{i<j}v(x_i-x_j),\qquad X=(x_1,\ldots,x_n).
$$
The real periodic pair potential is smooth off zero and has a Coulomb singularity there. Here $U_t=e^{-itH}$. The local Hardy inequality in a relative coordinate, followed by kinetic interpolation, makes the Coulomb multiplication infinitesimally operator bounded with respect to $-\Delta_X$ at fixed $n$. Thus $H$ is self-adjoint on $H^2$, with quadratic form domain $H^1$. A constant $c_n$ can be chosen so $H+c_n\ge I$ and its form controls the kinetic energy. This uses the standard Coulomb domain argument of [Kato](https://doi.org/10.1090/S0002-9947-1951-0041010-X) with the Hardy estimate localized to the torus.

For real smooth $g$ let the density coupling at position $u$ be the multiplication operator $L(u;X)=\sum_i g(u-x_i)$. Expand it in a real Fourier basis of the spatial detector field to obtain real multipliers $L_j$. In particular
$$
\sum_j L_j(X)^2=\int |L(u;X)|^2\,du\le n^2\|g\|_2^2,
\qquad
\sum_j\|L_j\|_\infty^2\le 2n^2\|g\|_2^2 .
$$
The last bound follows by using the uniform bound on each normalized sine and cosine and pairing them by frequency. Smooth $g$ also gives absolute summability of the mode sup norms weighted by up to two spatial derivatives.

In the interaction picture of $H$, the self-adjoint probe operators $\widetilde L_j(t)=e^{itH}L_j e^{-itH}$ are bounded and strongly continuous, with the square-sum bound above. The conjugate-input Wiener representation has the linear vector equation
$$
dV_t=-i\sum_j\widetilde L_j(t)V_t\,dW^j_t-\frac12\sum_j\widetilde L_j(t)^2 V_t\,dt .
$$
The drift series converges in operator norm. The square-sum estimate gives Picard construction and Gaussian time-product convergence on each vector by the Itô isometry. In a frozen time step the operators commute, so the step is the exact Gaussian multiplication unitary conjugated by the deterministic Hamiltonian. The same strong convergence for reversed products gives a joint unitary. This also proves convergence under truncation of the Fourier detector modes. Measuring the other, outgoing quadrature gives a normal full-path homodyne instrument in the standard vacuum representation. The reported data are countably many continuous mode records. The emitted commuting records are available for passive copying. The number-conserving construction can be taken sector by sector on Fock space. See [Bouten, van Handel and James](https://arxiv.org/abs/math/0601741).

## 2. Timing control with the singular potential present

Apply the [signed single-port schedule](selector-field-mode-summability.md#2-switching-time-has-a-different-bound) to the multipliers $L_j$ in slots inside a cycle of duration $h$. Choose positive slot fractions $\lambda_j$ proportional to the Fourier mode strengths squared, discarding zero modes, and use coupling $L_j/\sqrt{\lambda_j}$ with a sign reversal halfway through the slot. The signed coordinates on a common clock are the same as the labelled outputs of the simultaneous instrument. The effective conjugate Wiener time of each mode inside a physical cell is at most $h$ and equals $h$ at its end. Because the density multipliers commute, the two probe-only dilations in a completed cell agree exactly after demodulation.

Compare each continuously interacting cell with a cell that applies $U_h$ at its start and then the probe-only dilation. For either arm the probe-only propagator before the end is $e^{-iS_u(X)}$ with
$S_u(X)=\sum_j L_j(X)W^j_{\tau_j(u)}$, where $0\le\tau_j(u)\le h$ is the effective elapsed probe time on that arm. The Coulomb potential commutes with this multiplication. On the common $H^2$ domain,
$$
e^{iS}H e^{-iS}-H
=\frac{i}{m_0}\nabla_X S\cdot\nabla_X
+\frac{i}{2m_0}\Delta_X S
+\frac{1}{2m_0}|\nabla_X S|^2 .
\tag{1}
$$
Put $M_1=\sum_j\|\nabla_X L_j\|_\infty$ and $M_2=\sum_j\|\Delta_X L_j\|_\infty$. The root mean square of each of $\|\nabla_X S_u\|_\infty,\|\Delta_X S_u\|_\infty$ is bounded by $\sqrt h M_1,\sqrt h M_2$, respectively. The root mean square of $\|\nabla_X S_u\|_\infty^2$ is at most $C h M_1^2$, by Gaussian fourth moments and Minkowski's inequality.

For a rigorous comparison use time products of deterministic Hamiltonian kicks and probe phases, with the time mesh inside the cell tending to zero. After pulling the probe phases to the left, telescope the conjugated Hamiltonian kicks against the single deterministic $U_h$. On the kicked comparison vector the quadratic-form energy is preserved. The self-adjoint Duhamel bound on $H^2$ gives, by (1), a total root-mean-square output-vector error per cell at most
$$
C_n h\left[\sqrt h\left(M_1\|(H+c_n)^{1/2}\psi\|+M_2\|\psi\|\right)+h M_1^2\|\psi\|\right].
$$
The Gaussian time products converge as in §1, and density extends this estimate to form-domain inputs and their reference extensions. This argument leaves the singular potential in the evolution.

For telescoping the cells, the averaged energy is controlled directly. In each product step the mean kinetic increment under a probe phase equals the variance of its phase gradient divided by $2m_0$. The potential is unchanged and the deterministic kicks preserve $H$. At a cycle boundary the integrated gradient variance is exactly $h\sum_j|\nabla_X L_j(X)|^2=h n\|\nabla g\|_2^2$ by Parseval. The product bound passes to the continuous instruments by lower semicontinuity of $H+c_n$. Write
$$
E_T=\operatorname{tr}\rho(H+c_n)+\frac{Tn}{2m_0}\|\nabla g\|_2^2 .
$$
The two versions with the common kick and probe-only cell have identical records and final states. Telescoping their differences from the actual arms, averaging the square root of energy over earlier reports, and using trace-distance contraction under the record measurement gives
$$
d_{\rm op}(\rho)\le \min\!\left\{1,\ C_n T\left[\sqrt h\left(M_1\sqrt{E_T}+M_2\right)+h M_1^2\right]\right\}.
\tag{2}
$$
The distance is half the trace norm of the classical-quantum output difference, with an untouched reference allowed. The proof assumes completed cycles and the synchronized slot report.

## 3. Three regimes as the density probe becomes pointlike

Let $g_\epsilon$ have support of radius $\epsilon$ and squared strength $S_\epsilon=\|g_\epsilon\|_2^2$. We study the simultaneous monitor first. Its unconditional probe term on position kernels is multiplication by $-D_\epsilon(X,Y)$, where
$$
D_\epsilon(X,Y)=\frac12\int\left|\sum_{i=1}^n g_\epsilon(u-x_i)-\sum_{i=1}^n g_\epsilon(u-y_i)\right|^2du .
\tag{3}
$$
If all $2n$ positions are separated by more than $2\epsilon$, the translated supports are disjoint and $D_\epsilon=nS_\epsilon$. The excluded configuration coincidences are a null set. This uses the physical $(X,Y)$ kernel for symmetric wavefunctions.

**Vanishing strength.** If $S_\epsilon\to0$, the entire instrument approaches $U_T$ with an independent vacuum record, including the reference. The vacuum compression $K_\epsilon(T)$ of the joint unitary evolves with generator $-iH-C_\epsilon/2$, where $C_\epsilon(X)=\sum_jL_{\epsilon,j}(X)^2\le n^2 S_\epsilon$. Duhamel gives $\|K_\epsilon(T)-U_T\|\le T n^2 S_\epsilon/2$. Comparing the two normalized vectors before homodyne measurement bounds the output distance by $n\sqrt{T S_\epsilon}$.

**Finite nonzero strength.** Suppose $S_\epsilon\to s>0$. On Hilbert-Schmidt kernels the bounded multiplier $D_\epsilon$ tends strongly to $nsI$, by (3) and dominated convergence. The commutator with the Coulomb Hamiltonian generates a unitary group on Hilbert-Schmidt space. Duhamel and the contraction bound for its dissipative perturbation give strong Hilbert-Schmidt convergence of each fixed trace-class input's output to
$$
c\,U_T\rho U_T^\dagger,\qquad c=e^{-nsT}.
\tag{4}
$$
This convergence implies convergence against finite-rank tests and hence all compact tests, by the uniform trace bound. The limit has trace $c<1$. Therefore no normal instrument on the original state space realizes all those limits.

There is an exact trace-distance statement. Almost everywhere $C_\epsilon(X)\to ns$, since the $n$ points in $X$ are distinct and their translated supports eventually separate. The vacuum compression then satisfies $K_\epsilon(T)\to e^{-nsT/2}U_T$ strongly by Duhamel. Tracing out the bath decomposes the unconditional output into $K_\epsilon\rho K_\epsilon^\dagger$ and a positive remainder. The first part converges in trace norm to (4), while the remainder has trace tending to $1-c$. The triangle inequality bounds the half-trace-norm distance to $U_T\rho U_T^\dagger$ from above by $1-c+o(1)$. A finite-rank test capturing arbitrarily much of $U_T\rho U_T^\dagger$ gives the matching lower bound using (4). Thus that distance tends to $1-e^{-nsT}$ for every fixed input density operator on the sector.

**Divergent strength.** Suppose $S_\epsilon\to\infty$. Choose a smooth compact-operator kernel $B(X,Y)$ supported on configurations where all $2n$ positions are pairwise separated by a fixed positive distance. Such symmetric smooth kernels are dense among compact tests in operator norm, by Hilbert-Schmidt approximation away from the collision sets. The kernel of $i[H,B]$ is bounded as an operator because applying the differential operator to the smooth kernel keeps its support and keeps the Coulomb multiplier away from its singularity. For sufficiently small $\epsilon$, the adjoint dissipator on $B$ is exactly $-nS_\epsilon B$. The adjoint channel $\mathcal T^*_{\epsilon,t}$ is a contraction, and differentiating its action on this test gives
$$
\|\mathcal T^*_{\epsilon,T}B\|
\le e^{-nS_\epsilon T}\|B\|
+\frac{\|[H,B]\|}{nS_\epsilon}.
\tag{5}
$$
One may obtain (5) by integrating $\mathcal T^*_{\epsilon,T-u}i[H,B]$ with the kernel $e^{-nS_\epsilon u}$. It follows that every compact test is lost uniformly over inputs. The outputs move to trace distance one from each fixed normal state on the sector. A fixed-integral shrinking bump has $S_\epsilon$ of order $\epsilon^{-3}$ and lies in this regime.

The finite-strength regime can also be reached along a joint switching and spatial limit. For $g_\epsilon(x)=\epsilon^{-3/2}g(x/\epsilon)$ with fixed smooth compactly supported $g$, Fourier summation yields $M_1=O(\epsilon^{-5/2})$, $M_2=O(\epsilon^{-7/2})$, and $\|\nabla g_\epsilon\|_2=O(\epsilon^{-1})$. On inputs of bounded initial form energy, (2) therefore tends to zero when $h=o(\epsilon^7)$. This transfers the finite-strength trace defect to such single-port schedules. The rate is sufficient for this comparison.

## 4. Checks

I checked (1) on a plane wave with a two-frequency phase by a separate finite-difference evaluation of the conjugated kinetic operator. The root-mean-square error on circle grids of $64,256,1024,4096$ points was $0.08917,0.00560,0.000350,0.0000219$.

I evaluated (3) by direct integration of two translated bump sums in a one-dimensional control. With $n=2$ and $S_\epsilon=0.65$, damping approached the disjoint-support value $1.3$ as the radius shrank. It vanished when the two lists of positions differed only by a permutation. In a separate $n=1$ finite-grid control with zero Hamiltonian and disjoint translated probes, the state on the uniform input is $c\rho+(1-c)I/K$ for a grid of size $K$. For $s=0.65$ and $T=1.3$ its half-trace-norm distance to $\rho$ was $0.53479,0.56153,0.56821,0.56989$ at $K=16,64,256,1024$, tending to $1-e^{-sT}=0.57044$. The proofs above keep the interacting evolution throughout.
