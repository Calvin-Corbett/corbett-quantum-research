# A scalar point reader with an adaptive occupancy check

An overlapping many-particle input does not have to supply a clear aperture in advance. After a density count, a local occupancy measurement can choose an aperture containing only the detected particle. A scalar pulse then releases that particle into a finite-width packet inside the chosen aperture. The procedure preserves particle number and converges in joint trace norm for the time, location and radius record and the final Coulomb-interacting state. The radius can be arbitrarily small. A localized Hardy estimate bounds its average energy cost.

This extends the [scalar release](selector-point-reader-scalar-release.md) for [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11) to arbitrary overlapping inputs on a fixed particle sector. The additional resource is an occupancy measurement, with a recorded outcome used for feedback. The release Hamiltonian is a scalar potential. The occupancy measurement is a separate local instrument. For the general measurement-feedback framework see [Bouten and van Handel](https://arxiv.org/abs/math-ph/0511021).

## 1. A local test that certifies space around the clicked particle

Use the same Coulomb Hamiltonian $H_n$ on the unit three-torus, and choose $H_n+c_n\ge I$ to control the kinetic form. Let $g_\epsilon$ be the rescaling of a fixed smooth compactly supported density-probe shape, supported within $\epsilon$ about $u$, with squared strength $S_\epsilon\to s>0$. Fix dyadic radii $r_j=2^{-j}r_0$, with $r_0$ small enough for a single torus chart. Take real smooth radial cutoffs $h_{j,u}(x)$ equal to one in $B_{r_j}(u)$ and zero outside $B_{2r_j}(u)$, with first derivatives bounded by $C/r_j$.

On the full matter sector put
$$
q_{j,u}(X)=1-\prod_{i<k}\bigl(1-h_{j,u}(x_i)h_{j,u}(x_k)\bigr).
$$
The two Kraus multipliers for level $j$ are $A_{j,u}=\cos(\pi q_{j,u}/2)$ and $B_{j,u}=\sin(\pi q_{j,u}/2)$. They are symmetric, preserve particle number, and have $A_{j,u}^2+B_{j,u}^2=I$. Operationally they can be realized by a two-level probe rotation depending on the local occupation test, followed by reading that probe. Test levels in order of decreasing radius until outcome $A$ occurs. After a finite terminal level $J$, flag failure if they all give $B$. The Kraus operator for acceptance at $j$ is $A_{j,u}\prod_{\ell<j}B_{\ell,u}$. Its squared multiplier and the terminal failure multiplier telescope to one.

On a density-count term supported in $|x_i-u|\le\epsilon<r_J$, the clicked coordinate has $h_{\ell,u}(x_i)=1$ at all tested levels. The other coordinates then see the same spectator multiplier for every choice of $i$. On those coordinates $q_j$ becomes
$$
1-\prod_{a}(1-h_{j,u}(x_a))
  \prod_{a<b}(1-h_{j,u}(x_a)h_{j,u}(x_b)).
$$
Here $a,b$ run over spectators. Denote the corresponding acceptance weight by $M_{j,u}=A^{\rm spec}_{j,u}\prod_{\ell<j}B^{\rm spec}_{\ell,u}$. Acceptance at $j$ certifies that all spectators are outside $B_{r_j}(u)$. For $j\ge1$, rejection at $j-1$ additionally implies that some spectator is within $B_{2r_{j-1}}(u)$. In the point limit one of the levels accepts with certainty except on the null coincidence set. For $n=1$ the first level accepts automatically.

## 2. The selected radius and the energy cost

Let $d_{\min}$ be the closest spectator distance to $u$. The support of $M_{j,u}$ for $j\ge1$ lies in $r_j\le d_{\min}\le 4r_j$. These dyadic bands have bounded overlap. Derivatives of a level test vanish whenever some spectator is inside its inner ball or all spectators are outside its outer ball. Thus at any configuration only a bounded number of levels contribute nonzero derivatives. This gives the pointwise bounds
$$
\sum_j r_j^{-2}|M_{j,u}|^2+\sum_j |\nabla M_{j,u}|^2
\le C_n(1+d_{\min}^{-2}) .
\tag{1}
$$
The term at $j=0$ is controlled by the fixed radius. The constants here include $r_0$ and the profile of the smooth cutoff. The inequality uses the sine and cosine Kraus operators directly, so square roots of sharp occupancy probabilities are unnecessary.

For a spectator vector $\eta$, apply localized Hardy in each coordinate with center $u$. Since $d_{\min}^{-2}$ is bounded by the sum of the individual inverse squared distances, (1) gives
$$
\sum_j\left(\|\nabla(M_{j,u}\eta)\|^2+
           r_j^{-2}\|M_{j,u}\eta\|^2\right)
\le C_n\|\eta\|_{H^1}^2 .
\tag{2}
$$
This is uniform in $u$. The probability weight that has still rejected after level $J$ is bounded by $\|\mathbf 1_{\{d_{\min}\le2r_J\}}\eta\|^2\le C_n r_J^2\|\eta\|_{H^1}^2$. Thus the possibility of choosing a very small radius is included in the bound. Holding only a bound on accepted radius rather than on the full state keeps the occupancy check local.

Choose a normalized smooth packet $\chi_{j,u}$ supported inside $B_{r_j/4}(u)$ by scaling one fixed shape. Its kinetic form norm squared is $O(1+r_j^{-2})$. The limiting jump instrument at reported count location $u$ and selected level $j$ has amplitude
$$
\mathcal J_j(u)=\sqrt{s}\,a^\dagger(\chi_{j,u})M_{j,u}a(u).
\tag{3}
$$
The creation here is an isometry on the accepted spectator support, since no spectator occupies this packet. Summing over $j$ and integrating over $u$ yields $\sum_j\int\mathcal J_j(u)^\dagger\mathcal J_j(u)\,du=nsI$ on sector $n$. The sector is unchanged. Fubini for the annihilation density and (2) give
$$
\sum_j\int \|(H_n+c_n)^{1/2}\mathcal J_j(u)\psi\|^2du
\le C_{n,s}\|(H_n+c_n)^{1/2}\psi\|^2 .
\tag{4}
$$
Indeed the output gradient is bounded by the spectator-gradient term and the one-packet gradient term in (2). The Coulomb forms are controlled by the kinetic form. Equations (3) and (4) also hold with a reference. They give a normal instrument with finite averaged energy at the jump. The occupancy outcome and the count position are separate classical records.

## 3. Finite probes and scalar release on accepted branches

At finite $\epsilon$, perform the above test after the first photon count, then suspend probing while applying the scalar pulse. Keep all levels with $r_j\ge r_*\asymp\epsilon^\beta$, where $0<\beta<\min(1,\gamma,(1+\gamma)/2)$ and the pulse duration is $d_\epsilon=\epsilon^{1+\gamma}$. Start the one-particle lens of the [scalar release](selector-point-reader-scalar-release.md) immediately after the tests. At accepted level $j$ expand the narrow mode into $\chi_{j,u}$, with the scalar potential supported inside $B_{r_j/2}(u)$. The finite terminal failure record can stop the apparatus with any normalized continuation.

For the approximation at the count, the finite Kraus factors multiply the individual $g_\epsilon(u-x_i)$ terms by the corresponding spectator factors. The translation estimate for the clicked coordinate therefore gives, for each finite-energy input,
$$
\left(\sum_{j\le J}\int du\,
\left\|G_{j,u} L_\epsilon(u)\psi-
 \sqrt{S_\epsilon}\,a^\dagger(\varphi_{\epsilon,u})M_{j,u}a(u)\psi\right\|^2\right)^{1/2}
\le C\epsilon\|\psi\|_{H^1},
$$
where $G_j$ denotes the full symmetric acceptance multiplier. The bound follows by applying Cauchy–Schwarz over the counted coordinate and $\sum_j |M_j|^2\le1$ before the spatial integration. Including the finite failure multiplier uses the same estimate. The integrated failure probability of the ideal comparison is $O(r_*^2 E)$, with $E$ the input form energy. The no-click propagator is unchanged until the first count and is handled by the [no-click comparison](selector-point-density-count-and-removal.md#1-the-first-count-of-the-density-monitor).

Two uniform estimates control the pulse.

- For the lens construction with final width proportional to $r_j$, the internal free time is $O(d_\epsilon/(\epsilon r_j))$. This is at most $O(\epsilon^{\gamma-\beta})$ on retained levels. The scaled spatial cutoff and chart comparison of the scalar construction still apply. Derivatives of the chart cutoff now cost $r_j^{-1}$ and $r_j^{-2}$, but the integrated prefactors are bounded by a polynomial in inverse $\epsilon$. Smooth compact support of the probe gives arbitrarily high powers of the small internal time on the cutoff tails. Choosing a fixed sufficiently high power gives uniform one-packet norm error $O(\epsilon^{\gamma-\beta})$ over the retained levels.
- For a spectator vector supported outside $B_{r_j}$, mollify in its coordinates at scale $\sqrt{d_\epsilon}$ before freezing the spectator during the pulse. The support remains outside $B_{3r_j/4}$ for small $\epsilon$ by the lower radius cutoff. Mollification costs at most $C\sqrt{d_\epsilon}\|\eta\|_{H^1}$ in norm and gives $\|H_{n-1}\eta_{\rm moll}\|\le C d_\epsilon^{-1/2}\|\eta\|_{H^1}$. The scalar pulse is zero on this spectator support. The relative-coordinate Hardy bound on the carrier-spectator terms costs at most $C d_\epsilon\|\eta\|_{H^1}$, uniformly in the narrow carrier. Applying Duhamel to the symmetrized product of the expanding carrier and the mollified spectator gives total spectator error $O(\sqrt{d_\epsilon}\|\eta\|_{H^1})$. It proves the estimate for form-domain spectators without requiring a graph-norm bound after the guard.

Summing with (2) and converting norm errors to trace errors gives, through a fixed horizon, a first-count instrument error bounded by
$$
C\bigl[(\epsilon+\sqrt{d_\epsilon})\sqrt E+
        \epsilon^{\gamma-\beta}+\epsilon^{2\beta}E+
        |S_\epsilon-s|\bigr].
\tag{5}
$$
The error includes the finite failure record. The estimate also holds with an input reference and with a shorter time remaining after the previous event. Choosing $\beta=\min(\gamma/3,1/2)$ gives power $\min(1,2\gamma/3)$ for fixed energy and $S_\epsilon=s$. The local occupancy tests are ideal operations before the finite scalar pulse. A finite response time for the tests themselves has not been assumed in (5).

## 4. Complete records and the physical premise

The ideal no-count map is Coulomb propagation times the survival scalar, with total count rate $ns$. Equations (3)–(4) give a normal complete trajectory by repeated conditioning on time, position and level. The finite-resolution count intensity is bounded by $n^2 S_\epsilon$ and the guard has finitely many tests, so its protocol is nonexplosive. For repeated-record convergence apply (5) after ideal prefixes and use contraction under later finite experiments. By (4), the total integrated prefix energy after $k$ events is at most $E(CT)^k/k!$. Summing (5) over prefixes is therefore finite, with constants depending on the fixed horizon and sector. The dead-time comparison with the continuously monitoring ideal process costs an additional $O(d_\epsilon)$ since the count rate is bounded. Thus the same convergence order applies to the full record and final conditional state, with the final partial pulse handled by its vanishing probability. Density then extends instrument convergence to any fixed normal input on the sector.

The selected radius is a directly copyable part of the record. Its tail obeys the $r_J^2$ bound at finite incoming energy, so the mean number of dyadic tests is finite. The scalar dynamics during release is possible here because the guard makes an exclusion measurement before it acts. This operation changes the spectator state by its announced occupancy multiplier and is part of the physical coupling. A scalar potential alone with no occupancy information is outside this construction.

## 5. Checks

For a smooth polynomial radial cutoff I evaluated the spectator multipliers and their derivatives on 12,000 three-spectator configurations spanning fourteen dyadic levels. Acceptances plus terminal failure normalized to within $2.3\times10^{-16}$. The maximum accepted amplitude when a spectator was inside the certified radius was below $7\times10^{-17}$. Multiplying the inverse-radius squared sum and gradient squared sum by $d_{\min}^2$ gave maxima $8.313$ and $23.291$ in that control.

For one uniform spectator on the unit torus, direct radial integration gave terminal-failure probabilities $0.00312272,\ 0.00039034,\ 0.00004879,\ 0.00000610$ at cutoff radii $0.06,\ 0.03,\ 0.015,\ 0.0075$. This smooth-state control has a cubic tail. Hardy's inequality gives the uniform quadratic tail used in the proof for general finite-energy inputs.
