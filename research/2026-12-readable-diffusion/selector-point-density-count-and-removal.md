# A point-density counting record with particle removal

At finite nonzero strength the number-preserving point-density monitor loses normal output weight equal to its first-count probability. An outcome-dependent local removal can turn that same probability into a normal record with a quantum state for the surviving particles. The limit is the standard position-resolved one-body loss instrument with jump density $\sqrt{s}\,a(u)$. The calculation derives it from a different finite-resolution apparatus, a density probe followed by local removal triggered by an output photon count.

This addresses the record that survives the [Coulomb point-density limit](selector-coulomb-density-point-limit.md) for [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). The limiting one-body loss law and the use of no-count and jump propagators are established. Here the result is convergence of the record together with the remaining interacting state under the specified local operation. See [Castin, Dalibard and Mølmer](https://arxiv.org/abs/0805.4002), [Bouten, van Handel and James](https://arxiv.org/abs/math/0601741), and the [local-loss model of Bouchoule, Doyon and Dubail](https://kclpure.kcl.ac.uk/ws/portalfiles/portal/153178234/The_effect_of_atom_losses_BOUCHOULE_Accepted17September2020Publishedonline2October2020_GOLD_VoR_CC_BY_.pdf).

## 1. The first count of the density monitor

Use the same unit three-torus and the number-preserving Coulomb Hamiltonian $H_m$ on each $m$-particle bosonic sector, with $U_m(t)=e^{-itH_m}$. Let real $g_\epsilon$ have support within radius $\epsilon$, with $S_\epsilon=\|g_\epsilon\|_2^2\to s\in(0,\infty)$. The density-probe couplings are the multiplication operators
$$
L_\epsilon(u;X)=\sum_{i=1}^m g_\epsilon(u-x_i),\qquad
C_\epsilon=\int L_\epsilon(u)^2\,du .
$$
Measure the outgoing field in the time-position counting basis instead of the homodyne quadrature. On a fixed sector the integrated squared coupling is bounded by $m^2 S_\epsilon I$. The first-count instrument therefore has a no-click propagator $K_\epsilon(t)$ with generator $-iH_m-C_\epsilon/2$. Its unnormalized first click at time $t$, position $u$, has state density
$$
L_\epsilon(u)K_\epsilon(t)\rho K_\epsilon(t)^\dagger L_\epsilon(u)\,dt\,du .
\tag{1}
$$
The reference is left untouched. These formulas follow by projecting the outgoing field onto vacuum before $t$ and a photon in the specified infinitesimal output mode at $t$. The outgoing count is a classical record. The sum of its first-click probabilities through $T$, plus the no-click probability, is one. This also follows by differentiating $\operatorname{tr}K_\epsilon(t)\rho K_\epsilon(t)^\dagger$.

Off the collision regions, $C_\epsilon(X)=m S_\epsilon$. More precisely, each cross term in $C_\epsilon-m S_\epsilon$ is bounded by $2S_\epsilon$ times the indicator of $|x_i-x_j|\le2\epsilon$. The localized relative-coordinate Hardy estimate used for the Coulomb domain gives
$$
\|\mathbf 1_{\{|x_i-x_j|\le2\epsilon\}}\psi\|
\le C_m\epsilon\|(H_m+c_m)^{1/2}\psi\|,
$$
where $H_m+c_m\ge I$. Duhamel against the no-click comparison operator $K_0(t)=e^{-mst/2}U_m(t)$ consequently gives
$$
\sup_{0\le t\le T}\|(K_\epsilon(t)-K_0(t))\psi\|
\le C_{m,T}\left(\epsilon\|(H_m+c_m)^{1/2}\psi\|
+|S_\epsilon-s|\|\psi\|\right).
\tag{2}
$$
Here and below the constants can depend on a fixed upper bound on $S_\epsilon$. The estimate extends to states with an untouched reference by applying it to a purification.

In particular the probability of any first click by $T$ tends to $1-e^{-msT}$, the same weight that disappears from compact tests in the number-preserving point limit. Keeping the post-click system in sector $m$ leaves the escape problem. The integrated jump map $\int du\,L_\epsilon(u)A L_\epsilon(u)$ has a kernel multiplier that tends to zero almost everywhere and is bounded by $m^2S_\epsilon$. It therefore sends each fixed Hilbert-Schmidt $A$ to zero in Hilbert-Schmidt norm. Equation (2) and compact-test approximation give zero compact-test weight on the branch with a first click, even if one stops monitoring there and propagates freely to $T$. The click probability itself remains positive.

## 2. The local operation that preserves the survivors

At a click at $u$, factor the matter Fock space into the ball $B_\epsilon(u)$ and its complement. If one particle occupies the ball, trace out the ball and keep the complement. If two or more occupy the ball, record an ambiguous event and stop. Zero occupancy has zero click probability because $L_\epsilon(u)$ vanishes there. This is a trace-preserving continuation when the ambiguous outcome is included. It is an explicit operation on matter after the count. The outgoing record can still be passively copied.

For a pure pre-click input $\psi$ in sector $m$ (possibly with reference), the successful state density at $u$ after deletion is
$$
m\int |g_\epsilon(u-x)|^2
P_{u,\epsilon}\,|\psi(x,\cdot)\rangle\langle\psi(x,\cdot)|\,P_{u,\epsilon}\,dx ,
\tag{3}
$$
where $P_{u,\epsilon}$ is the projection onto all remaining coordinates outside the ball, tensored with identity on the reference. The $\sqrt m$ in the amplitude comes from the standard symmetric Fock factorization on the subspace with one particle in the ball. The factor $L_\epsilon(u)$ acts there by $g_\epsilon(u-x)$, and tracing the ball integrates out $x$.

Let the normalized input have form energy $E=\operatorname{tr}\rho(H_m+c_m)$. Three estimates control (3) as maps into the spatial record and survivors.

1. The integrated ambiguous-click intensity is bounded by $C_m S_\epsilon\epsilon^2 E$. On that branch use $|L_\epsilon(u)|^2\le m\sum_i |g_\epsilon(u-x_i)|^2$. Each term is supported where one other particle lies within $2\epsilon$ of $x_i$. Integrating in $u$ and squaring the Hardy bound gives the estimate.
2. Removing $P_{u,\epsilon}$ from both sides of (3) costs at most $C_m S_\epsilon\epsilon\sqrt E$ in integrated trace norm. The part of the unprojected state outside this projection is supported on the same close-pair regions. Its integrated trace is $O(S_\epsilon\epsilon^2 E)$. The pure-vector projection inequality and Cauchy–Schwarz over $u,x$ give the stated bound. Purification and partial trace pass it to mixed states with reference.
3. The unprojected expression in (3) is a convolution of the operator-valued density $m|\psi(x,\cdot)\rangle\langle\psi(x,\cdot)|$ with $|g_\epsilon|^2$. In $L^1(du;\mathcal S_1)$, translation by $z$ of this density costs at most $2m\|\psi\|\|\psi(\cdot-z,\cdot)-\psi\|\le C_m|z|\sqrt E$. This uses the kinetic form bound and the trace norm of a difference of rank-one operators. Thus replacing the convolution by $S_\epsilon m|\psi(u,\cdot)\rangle\langle\psi(u,\cdot)|$ costs at most $C_m S_\epsilon\epsilon\sqrt E$. The estimate allows a purification and the untouched reference.

Combining (1)–(3) shows that the first-count instrument including its survivor state converges to the following normal instrument. The no-click operator is $K_0(t)$ and the jump density is
$$
s\,a(u)K_0(t)\rho K_0(t)^\dagger a^\dagger(u)\,dt\,du,\qquad
a(u)\psi=\sqrt m\,\psi(u,\cdot).
\tag{4}
$$
The latter expression is used as an integrated instrument on measurable sets of positions. On sector $m$ its spatial integral has total jump effect $msI$. The error, in the trace norm of the joint output and full first-click report through $T$, is bounded by
$$
C_{m,T,s}\left(\epsilon\sqrt E+\epsilon^2 E+|S_\epsilon-s|\right).
\tag{5}
$$
To apply (2) inside the count map, use its integrated effect $C_\epsilon\le m^2S_\epsilon I$, so a trace-norm input difference can grow by at most that constant under the integrated count and removal maps. The energy bound in steps 1–3 is then needed only on $K_0(t)\rho K_0(t)^\dagger$, where it follows from unitary energy conservation and the scalar survival factor. These estimates are uniform for any shorter horizon up to $T$.

## 3. Iteration gives the full record

After a successful click the Hamiltonian is $H_{m-1}$ on the survivors. Restart the monitor on the next fresh-field interval. At finite $\epsilon$ abort after an ambiguous outcome. The comparison instrument from (4) repeats point deletion and records every click time and position. From initial sector $n$ there can be at most $n$ successful deletions. The limiting total rate when $m$ particles remain is exactly $ms$, independent of the conditional state. Thus the waiting law in each remaining sector is exponential with rate $ms$. At a click its location density is the normalized one-particle density of the current conditional state. The number remaining at $T$ has the binomial law with parameters $n,e^{-sT}$. The survivor quantum state still contains its Coulomb interactions and its conditioning on earlier positions.

To extend (5) to complete records, the ideal surviving states retain finite integrated energy. For a state vector on the $m$-particle sector with a reference, Fubini and the Coulomb kinetic form estimates give
$$
\int du\,\|(H_{m-1}+c_{m-1})^{1/2}a(u)\psi\|^2
\le C_m\|(H_m+c_m)^{1/2}\psi\|^2.
$$
Between clicks the ideal propagator commutes with sector energy, and the count density carries the bounded factor $s$ and a survival factor at most one. Over a fixed horizon this bounds the integrated energy of the ideal prefixes through the finite sequence of deletions. Telescope the first-count comparisons with ideal instruments before the replacement and finite-resolution continuations afterward. For a prefix state of trace $p$ and energy $e$, the homogeneous form of (5) uses $\sqrt{pe}$, $e$, and $p$ in the respective terms. Integrating over prefixes and using Cauchy–Schwarz yields the same order as (5), with constants depending on initial $n$ and $T$. The later continuations contract the classical-quantum trace norm. This proof uses no kinetic bound on the finite-$\epsilon$ post-deletion states, whose sharp local projection may create high momentum.

The escaping weight in the number-preserving monitor thus becomes a readable loss record in the modified apparatus. Each photon count triggers a local change in particle number, which is the additional physical operation that makes the survivor limit normal. The theorem concerns finite initial particle sectors and finite input form energy for the rate. On a fixed sector, density and contractivity extend convergence to each fixed normal input with reference. The point instrument (4) itself is normal without an energy ceiling.

## 4. Checks

For a box-shaped footprint control on the unit three-torus I used the normalized symmetric two-body wavefunction proportional to $1+0.4\cos(2\pi(x_1-y_1))$, where $x_1,y_1$ are the first spatial components. At $s=0.65$ the exact integrated ambiguous-click intensities for footprint half-widths $1/8,1/16,1/32,1/64$ were $0.06624,0.00896,0.00114,0.000144$. The trace norms of the survivor density's box-convolution error, computed on the span of the common constant, sine and cosine modes, were $0.08759,0.02282,0.00576,0.00144$. These controls respectively probe the close-pair and spatial averaging terms at one click.

For $n=3$, $s=0.65$, and $T=1.3$, the pure-death law gives final probabilities $0.18562,0.41934,0.31577,0.07926$ for zero through three survivors. The last entry equals the no-click weight from the number-preserving point limit. The convergence argument retains the sector Coulomb Hamiltonians between all counts.
