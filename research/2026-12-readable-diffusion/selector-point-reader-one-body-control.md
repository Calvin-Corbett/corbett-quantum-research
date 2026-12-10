# One-body feedback for a continuum point reader

A number-preserving one-body control can recover a normal point-readout instrument if it also shifts the spectator orbitals. The stronger transfer that preserves all spectators and adds the detected particle to a possibly occupied target orbital is outside passive one-body control. I give a sharp fidelity bound for that stronger transfer, a local one-body construction for the normal limit, and a lower bound on its control action and number of mixed modes.

This tests the occupation-selective assumption in the [finite control pulse](selector-point-reader-finite-control-pulse.md) for [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). A passive one-body unitary $U$ acts as its second quantization $\Gamma_n(U)$ on the $n$-particle sector. This is the same transformation class as passive linear optics. See [Migdał et al.](https://doi.org/10.1103/PhysRevA.89.062329) and [Parellada et al.](https://arxiv.org/abs/2307.11478) for general restrictions on multiparticle transformations in this class.

## 1. The occupied-target obstruction

Take orthonormal orbitals $a,b$. The clicked narrow particle is in $a$, and $n-1$ spectators are in the desired receiving orbital $b$. The intended occupation-preserving release sends $|1_a,(n-1)_b\rangle$ to $|n_b\rangle$. For any one-body unitary, including one acting on arbitrarily many extra empty orbitals,
$$
\left|\langle n_b|\Gamma_n(U)|1_a,(n-1)_b\rangle\right|^2
=n\,x\,y^{n-1},\quad
x=|\langle b,Ua\rangle|^2,\quad y=|\langle b,Ub\rangle|^2.
$$
The identity follows by expanding the two transformed creation operators. Orthogonality gives $x+y\le1$. For $n\ge2$ the maximum is at $x=1/n,\ y=1-1/n$, and is
$$
\left(1-\frac1n\right)^{n-1}.
\tag{1}
$$
A two-mode rotation attains it. For two particles the best fidelity is $1/2$. If the same control is required to deliver an isolated narrow particle to $b$ with fidelity tending to one, then $x\to1$ and the occupied-target fidelity is at most $n(1-x)^{n-1}\to0$. This is a local jump-state test, and already applies with unrestricted spatial one-body control. Such inputs arise in the count model by preparing one initially smooth particle near the click and putting the other particles in the receiving packet outside the initial probe region.

The test concerns feedback whose net action is $\Gamma_n(U)$. A Coulomb interaction used for long enough to generate an occupation-dependent gate is a different control resource. The finite-pulse limit below keeps the Coulomb interaction present and compares its effect to a pulse of short duration.

## 2. Normal recovery by a local shift

Fix an aperture about the exact count location $u$. Let $\varphi_{\epsilon,u}$ be the normalized narrow click mode, with support of radius $\epsilon$ near $u$. Work initially at $u=0$ and translate the construction with the report. Choose a sequence of disjoint cubes $Q_j$ strictly inside the aperture and separated from the location $0$. Their radii $r_j$ decrease geometrically, with ratio bounded below and above away from zero and one. The cubes can accumulate at one interior point. In each cube put a normalized smooth orbital $b_j$ of zero mean, obtained by translating and rescaling one fixed shape. The target release packet is $\chi=b_0$.

Define a one-particle isometry $V$ by $Vb_j=b_{j+1}$ for every $j\ge0$ and identity on the perpendicular complement of their closed span. Its range is $\chi^\perp$. The disjoint support and zero mean give
$$
|\langle b_j,f\rangle|\le Cr_j\|\nabla f\|_{L^2(Q_j)},\qquad
\sum_j r_j^{-2}|\langle b_j,f\rangle|^2\le C\|\nabla f\|^2 .
\tag{2}
$$
These follow from the Poincaré inequality on a cube. Since $\|\nabla b_j\|\le C/r_j$, (2) shows that $V-I$ maps $H^1$ boundedly into $H^1$. In particular this isometry can move spectators without an unbounded form-energy cost.

For finite $\epsilon$, choose $K=K(\epsilon)$ with $r_K\asymp\epsilon$ and implement the finite cycle
$$
\varphi_{\epsilon,0}\mapsto b_0\mapsto b_1\mapsto\cdots\mapsto b_K
\mapsto\varphi_{\epsilon,0}
\tag{3}
$$
with identity on the complement. All these modes are orthogonal by their supports. Denote the unitary by $U_\epsilon$. The localized Hardy bound gives $|\langle\varphi_{\epsilon,0},f\rangle|\le C\epsilon\|f\|_{H^1}$, including when the narrow mode has nonzero mean. Equation (2) controls the tail beyond $K$. Thus
$$
\|(U_\epsilon-V)f\|\le C\epsilon\|f\|_{H^1},\qquad
\|U_\epsilon f\|_{H^1}+\|Vf\|_{H^1}\le C\|f\|_{H^1}.
\tag{4}
$$
In the last estimate the transfer of $b_K$ into the narrow mode has bounded form cost because its overlap on $f$ is $O(r_K\|\nabla f\|_{L^2(Q_K)})$. The bounds are translation-uniform. In three dimensions the localized Hardy bound at the click location is essential for the narrow coefficient estimate.

On the finite-energy clicked vector, use the [density jump comparison](selector-point-reader-number-preserving-release.md#2-identification-of-the-point-jump-and-the-full-process) with $a^\dagger(\varphi_{\epsilon,u})a(u)$, with $S_\epsilon\to s>0$. Since $\Gamma_n(U_\epsilon)a^\dagger(\varphi_\epsilon)=a^\dagger(\chi)\Gamma_{n-1}(U_\epsilon)$ between the relevant sectors, the limiting jump density is
$$
\mathcal J(u)=\sqrt{s}\,a^\dagger(\chi_u)\Gamma_{n-1}(V_u)a(u).
\tag{5}
$$
The creation factor is an isometry on the image of $\Gamma_{n-1}(V_u)$, where the receiving mode is empty. Thus $\int\mathcal J(u)^\dagger\mathcal J(u)du=nsI$ on sector $n$. The state is normal, the exact time-position record is available, and particle number is preserved. The remaining orbitals undergo $V_u$. This jump differs from the occupation-selective release on occupied-target spectators.

The first-count comparison holds in joint trace norm on a fixed finite-energy input with reference. Before the click the no-click operators are those of the original density monitor. Its estimate and (4) apply to the integrated spectator field $u\mapsto a(u)e^{-itH_n}\psi$, whose integrated form energy is bounded by a constant times the input energy by Fubini. The bound on $\Gamma(V)$ in that form norm follows from (4) on each coordinate, and adding the fixed orbital also preserves the form domain. It follows that the integrated output energy per ideal jump is at most a constant times the incoming energy. With the sector Coulomb evolution between jumps and rate $ns$, the ordered time simplex bounds the total energy of prefixes after $k$ jumps by $E(CT)^k/k!$. The telescoping argument for the [full point record](selector-point-reader-number-preserving-release.md#2-identification-of-the-point-jump-and-the-full-process) therefore applies with (5). The complete released instrument is a normal limit, not only its first count. Fixed input particle number and an exact reported location are used.

## 3. The number of mixed modes and the pulse action

The need for a growing set of mixed modes is intrinsic to a one-body recovery with a strong spectator limit. Suppose $U_\epsilon\varphi_\epsilon\to\chi$ while $U_\epsilon\to V$ strongly on fixed spectator orbitals. The strong limit of unitaries is an isometry and
$$
\langle \chi,Vf\rangle=\lim_\epsilon \langle\varphi_\epsilon,f\rangle=0 .
$$
Thus $V$ has a nonzero range defect. If the ranks of $U_\epsilon-I$ stayed bounded, then $V-I$ would have finite rank by strong convergence. For an isometry of this form the finite-dimensional range of $V-I$ is invariant and its restriction there is unitary. On its perpendicular complement the isometry is identity, as follows from norm preservation. That would make $V$ surjective. Hence the ranks cannot stay bounded under these assumptions.

There is also a sharp lower bound on the one-particle action for this class. The vectors $\chi,V\chi,V^2\chi,\ldots$ are orthonormal because $\chi$ lies in the range defect. Set $x_m=m^{-1/2}\sum_{j=0}^{m-1}(-1)^j V^j\chi$. Then $\operatorname{Re}\langle x_m,Vx_m\rangle=-(m-1)/m$. For a one-particle unitary path generated by $A_\epsilon(t)$, in the interaction picture of known drift, the curve of the unit vector $x_m$ has real-sphere length at most $\int\|A_\epsilon(t)\|dt$. It is at least $\arccos\operatorname{Re}\langle x_m,U_\epsilon x_m\rangle$. First send $\epsilon\to0$ and then $m\to\infty$. The limiting control action is at least $\pi$. A common phase change cannot avoid the bound: on a convergent phase subsequence the limit is still a proper isometry and the same argument applies to its orbit. The claim concerns convergence on fixed spectator orbitals and the action measured in one-particle operator norm.

For (3), a self-adjoint principal logarithm $A_\epsilon$ on the finite cycle subspace has $\|A_\epsilon\|\le\pi$ and is zero outside it. It therefore attains this asymptotic action. It can be applied for a finite duration while the kinetic and Coulomb terms continue. For the free reference pulse, transport the entire finite cycle subspace by the one-particle kinetic propagator and use the transported logarithm scaled by the pulse envelope of integral one. On that subspace the gradient operator norm is $O(\epsilon^{-1})$ by the disjoint supports and the smallest radius. The same smooth aperture cutoff as in the [two-mode finite pulse](selector-point-reader-finite-control-pulse.md) changes the transported subspace embedding by $O(d_\epsilon/\epsilon)$ over latency plus pulse duration $d_\epsilon=o(\epsilon)$. To localize the Hamiltonian, take the isometric polar factor of the cutoff embedding. Its Gram operator differs from identity by $O(d_\epsilon/\epsilon)$, so the localized generator retains the norm bound and differs by $O(d_\epsilon/\epsilon)$ in one-particle operator norm. On sector $n$ the generator comparison costs at most $n$ times as much.

For the Coulomb comparison, the free controlled path has $H^1$ norm at most a constant times the starting norm plus $C\epsilon^{-1}$ times the starting vector norm. Indeed the one-particle rotation acts off the complement of the finite subspace only, where the gradient bound is $O(\epsilon^{-1})$. On each tensor coordinate this yields the stated estimate. The approximate clicked input also has $H^1$ norm of order at most $\epsilon^{-1}$ plus its spectator form contribution. By the relative-coordinate Hardy bound, Duhamel costs $O(d_\epsilon/\epsilon)$ on the integrated finite-energy click branch. At the end of the pulse the state is close to the instantaneous output in (5), which has uniformly controlled form energy. Suspending the probes during this latency and pulse, and using the same dead-time comparison as in the earlier pulse result, gives convergence of the repeated record and final state. The control is an aperture-supported one-body Hamiltonian, which may mix nonlocal orbitals within that aperture. A requirement that it be a spatial multiplication potential is an additional restriction.

## 4. Checks

For (1) a direct probability search reproduced the maxima $0.5,0.444444,0.421875,0.392696$ at $n=2,3,4,8$. The action lower bound from the alternating $m$-vector test gave $2.41886,2.78617,2.96458,3.05318$ at $m=4,16,64,256$, approaching $\pi$.

I also checked (3) using disjoint three-dimensional product packets, odd in the first coordinate for the zero-mean modes, and a smooth spectator wavefunction. At terminal mode indices $K=2,4,6,8,10$ the finite-cycle versus shift $L^2$ errors were $4.13\times10^{-4},5.16\times10^{-5},6.45\times10^{-6},8.06\times10^{-7},1.01\times10^{-7}$. The gradient norms of the finite-cycle corrections to the spectator were $0.32736,0.15366,0.07653,0.03838,0.01947$. This checks the disjoint-support and comparable-smallest-radius mechanism in (4). The continuum result uses the form estimates and does not assume that every spectator converges at the faster numerical rate of this smooth input.
