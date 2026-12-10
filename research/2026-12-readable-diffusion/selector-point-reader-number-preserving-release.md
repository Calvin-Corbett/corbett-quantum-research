# A particle-number-preserving point reader with finite-width release

A point-density count can leave a normal state on the original $n$-particle sector if the feedback releases the detected particle into a fixed-width orbital. I give a number-preserving unitary on the matter field that does this, including when the target orbital is already occupied. Conversely, a first-click feedback operation that keeps a particle inside a shrinking neighborhood of the click leaves a branch with no normal limit. Keeping that particle localized with high probability requires energy of order at least the inverse square of the radius.

This addresses the [point-density obstruction](selector-coulomb-density-point-limit.md) and the [particle-removal construction](selector-point-density-count-and-removal.md) for [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). The feedback below preserves the total matter number throughout. The exact position is the location of the count. The matter after feedback has a specified finite spatial width. For quantum counting and feedback see [Bouten and van Handel](https://arxiv.org/abs/math-ph/0511021). The normalized number shift used below is the usual bare addition operator, discussed by [Oi, Potoček and Jeffers](https://eprints.gla.ac.uk/100172/1/100172.pdf).

## 1. The local number-preserving unitary

Use the same Coulomb Hamiltonian $H_n$ on the symmetric $n$-particle space on the unit three-torus. Let $H_n+c_n\ge I$ control the kinetic form. The real probe $g_\epsilon$ is supported within $\epsilon$ of zero, with $S_\epsilon=\|g_\epsilon\|_2^2\to s\in(0,\infty)$. In the notation of the count construction, $L_\epsilon(u)$ multiplies a wavefunction by $\sum_i g_\epsilon(u-x_i)$. The output is measured in the time-position photon-counting basis. At a count at $u$ the matter update begins with $L_\epsilon(u)$.

Write $\varphi_{\epsilon,u}(x)=g_\epsilon(u-x)/\sqrt{S_\epsilon}$. Fix a normalized smooth packet $\chi_u(x)=\chi(x-u)$ supported in a ball of fixed radius $R$ about $u$. For $\epsilon<R$, let $b_{\epsilon,u}$ be the normalized projection of $\chi_u$ perpendicular to $\varphi_{\epsilon,u}$. Uniformly in $u$, Cauchy–Schwarz on the support of the narrow mode gives $|\langle\varphi_{\epsilon,u},\chi_u\rangle|\le C\epsilon^{3/2}$ and hence $\|b_{\epsilon,u}-\chi_u\|\le C\epsilon^{3/2}$ for small $\epsilon$.

Factor the matter Fock space into these two orthogonal modes and the rest. Define $F_{\epsilon,u}$ on the first two factors by the swaps
$$
|1,k\rangle\ \longleftrightarrow\ |0,k+1\rangle,\qquad k=0,1,\ldots,
\tag{1}
$$
and by identity on all other occupation vectors. The pairs in (1) are disjoint and have equal total occupation, so this is a unitary preserving particle number. Both modes lie in the ball of radius $R$. The feedback acts trivially on the exterior field and is chosen from the past count location. This is a controlled occupation transfer, which is different from a linear exchange of the two orbitals. For example, an ordinary exchange sends $|1,k\rangle$ to $|k,1\rangle$.

For a normalized orbital $b$ put $N_b=a^\dagger(b)a(b)$ and $J_b=a^\dagger(b)(N_b+1)^{-1/2}$. It is an isometry from the $(n-1)$-particle to the $n$-particle space. On a vector $\eta$ with zero population in $\varphi_{\epsilon,u}$, (1) gives exactly
$$
F_{\epsilon,u}a^\dagger(\varphi_{\epsilon,u})\eta
=J_{b_{\epsilon,u}}\eta .
\tag{2}
$$
Thus the finite-resolution feedback is unitary on the original matter system. There is no intermediate reservoir or extra particle source in this construction.

## 2. Identification of the point jump and the full process

For a finite-energy input $\psi$, possibly with a reference, use $a(u)\psi=\sqrt n\,\psi(u,\cdot)$ as an integrated annihilation density. The narrow multiplication and the localized creation after point evaluation satisfy
$$
\left(\int du\,\|L_\epsilon(u)\psi-\sqrt{S_\epsilon}\,a^\dagger(\varphi_{\epsilon,u})a(u)\psi\|^2\right)^{1/2}
\le C_n\sqrt{S_\epsilon}\,\epsilon\,\|\nabla_X\psi\|.
\tag{3}
$$
Indeed, in the term for coordinate $i$ the difference is $g_\epsilon(u-x_i)[\psi(X)-\psi(u,X_{\hat i})]$. Integrate in $x_i,u$ with $x_i-u=z$, use the $H^1$ translation bound at $|z|\le\epsilon$, and sum the terms.

Let $P_{0,u}$ project the $(n-1)$-particle vector onto zero population in $\varphi_{\epsilon,u}$. Since that orbital is supported inside the ball of radius $\epsilon$, the probability removed by $P_{0,u}$ is bounded by the probability that another particle lies in that ball. Integrated on $a(u)\psi$, this is at most $C_n\epsilon^2\|(H_n+c_n)^{1/2}\psi\|^2$ by the relative-coordinate Hardy bound. On a fixed particle sector, $J_b$ is Lipschitz in the normalized orbital in operator norm. In fact $N_b$ is Lipschitz there and $(N_b+1)^{-1/2}$ is a polynomial in $N_b$ on its finite integer spectrum. Apply (2) to the zero-population component and combine these facts with (3) to obtain
$$
\left(\int du\,\|F_{\epsilon,u}L_\epsilon(u)\psi
-\sqrt{s}\,J_{\chi_u}a(u)\psi\|^2\right)^{1/2}
\le C\left[\epsilon\|(H_n+c_n)^{1/2}\psi\|+|S_\epsilon-s|\|\psi\|\right].
\tag{4}
$$
The estimate holds after adjoining a reference. It does not assume an empty target orbital in the state of the spectators.

The limiting jump on the same $n$-particle sector is therefore
$$
\mathcal L(u)=\sqrt{s}\,J_{\chi_u}a(u),\qquad
\int\mathcal L(u)^\dagger\mathcal L(u)\,du=nsI .
\tag{5}
$$
This is an integrated jump instrument. Between counts the no-click operator is $e^{-nst/2}e^{-itH_n}$. In the finite apparatus the no-click operator is unchanged from the density-count problem, since feedback occurs only after a count. Its comparison in [equation (2) of the removal note](selector-point-density-count-and-removal.md#1-the-first-count-of-the-density-monitor) is uniform through the horizon. Combine that comparison with (4), integrate count time and position, and convert vector error to trace norm using Cauchy–Schwarz. The first-count instrument including the state after feedback has joint trace-norm error $O(\epsilon\sqrt{E}+|S_\epsilon-s|)$ on a normalized input of form energy $E$. The statement includes the no-count outcome.

The result iterates even though there is no fixed bound on the total number of clicks. The ideal waiting law has rate $ns$ after every click, so the count is Poisson. The finite-resolution conditional intensity is bounded by $n^2 S_\epsilon$, so its process is nonexplosive on fixed horizons. For the iteration, $J_{\chi_u}$ maps the $(n-1)$-particle form domain boundedly into the $n$-particle form domain, uniformly in $u$. One way to see this is to expand $(N_{\chi_u}+1)^{-1/2}$ in the finite sets of occupied projector factors $|\chi_u\rangle\langle\chi_u|$ and their complements in tensor coordinates. Each term preserves $H^1$ with a bound depending on $\|\chi\|_{H^1}$ and $n$. Creation by $\chi_u$ then symmetrizes a tensor product with that same form-domain vector. Applying Fubini to $a(u)$ as in the removal note shows
$$
\int \|(H_n+c_n)^{1/2}\mathcal L(u)\psi\|^2\,du
\le C_{n,s,\chi}\|(H_n+c_n)^{1/2}\psi\|^2.
$$
No-click evolution preserves energy up to its survival weight. After $k$ completed ideal events the total unnormalized form energy integrated over prefixes before $T$ is bounded by $E(C T)^k/k!$, using the ordered time simplex. The total prefix probability is at most one. Telescope the first-count comparison with the ideal process before each replacement and the finite process afterward. Later channels contract the classical-quantum trace norm. For a subnormalized prefix of trace $p$ and energy $e$ the error uses $\epsilon\sqrt{pe}+|S_\epsilon-s|p$. Summing over all $k$ is finite by the simplex estimate. Finite truncations in count number converge to the full instruments by nonexplosion. This proves the same order of convergence at fixed horizon for the complete time-position record and final matter state. It does not require bounded form-energy growth for the sharp finite-resolution control. At fixed sector, density of finite-energy inputs and contraction give convergence on each fixed normal input with reference.

## 3. Retaining a particle at the point prevents a normal limit

Now consider a first-count operation that preserves occupation in a ball $B_{r_\epsilon}(u)$ with $r_\epsilon\ge\epsilon$ and $r_\epsilon\to0$. This includes any unitary confined to that ball and conserving local particle number. Write $Q_{r,u}$ for the projection onto the event that at least one particle is in $B_r(u)$. Immediately after the density count the conditional vector is in the range of $Q_{r_\epsilon,u}$. The feedback retains this support. More generally the following argument allows a conditional probability $1-o(1)$ of this event, with the error going to zero in the first-count average.

For every fixed vector $\psi$, $\sup_u\|Q_{r,u}\psi\|\to0$. Indeed the squared norm is bounded by the integral of its one-body position density over a ball of volume tending to zero, uniformly by absolute continuity of that integral. By finite-rank approximation, for any compact $B$,
$$
\sup_u\|Q_{r,u}B Q_{r,u}\|\longrightarrow0.
$$
This statement also holds uniformly for $B$ taken from the norm-compact set $e^{i(T-t)H_n} B e^{-i(T-t)H_n}$ with $t\in[0,T]$. The unitary orbit of a compact operator is continuous in operator norm. Consequently, if one stops monitoring after the first click and evolves freely to $T$, the click branch converges to zero on compact tests. Its total weight tends to $1-e^{-nsT}>0$, so this branch has no normal limit. A small leakage outside $Q_{r_\epsilon,u}$ changes compact-test expectations by a vanishing amount by the projection inequality. The conclusion already applies at the time of the first report.

There is a separate energy cost at that time. The localized Hardy inequality, now for one particle relative to the reported center, gives the uniform form inequality
$$
Q_{r,u}\le C_n r^2(H_n+c_n).
\tag{6}
$$
It follows by bounding the probability of at least one particle in the ball by the sum of the individual probabilities and applying the localized one-coordinate Hardy estimate with arbitrary center. Thus putting conditional probability $p$ inside this event costs mean form energy at least $p/(C_n r^2)$. The exponent is attainable already for a single packet $\chi_{r,u}(x)=r^{-3/2}\chi((x-u)/r)$: its kinetic energy is $\|\nabla\chi\|_2^2/(2m_0r^2)$. In the construction of §§1–2 the finite-width packet contains at least one quantum after each jump. Its radius is held fixed as the detector is sharpened, which allows a normal state while the record where the count occurred remains a point.

## 4. Checks

I checked (1) as a permutation on each two-orbital occupation sector through total occupation 12. It is an involution in every sector and agrees with the normalized shift in (2), including occupied target modes. Bare creation alone would multiply the norm by $\sqrt{k+1}$.

In a one-dimensional periodic wavefunction control with two particles and a box probe, I evaluated the left side of (3) directly by quadrature. Dividing it by $\epsilon$ at $\epsilon=1/16,1/32,1/64,1/128$ gave $1.12976,1.12559,1.12502,1.12345$. For a fixed cubic cosine packet and normalized shrinking box modes, the overlaps at those radii were $0.43759,0.16950,0.06130,0.02180$, consistent with the $\epsilon^{3/2}$ power in three dimensions. For a cosine packet supported on the cube of half-width $r$ and unit mass the kinetic energy is $3\pi^2/(8r^2)$, a direct check of the scaling in (6).
