# A continuous field reader with an unbounded two-body Hamiltonian

A bosonic field with a bounded pair potential has an unbounded Hamiltonian on Fock space because the number of interacting pairs grows quadratically. For square-summable linear probe strengths, the monitored propagator and its readable homodyne instrument exist on the full space. The signed switched record converges with error $O(\sqrt h)$ on inputs with bounded third particle-number moment. In the opposite regime, a number-conserving pair interaction cannot restore a normal field output when the total probe strength diverges and the one-particle covariance stays bounded in the sense below.

This extends the [bounded-interaction result](selector-field-bounded-interaction.md) for [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). Weyl conjugation and number estimates are standard tools for Fock-space interactions. The calculation applies them to a full measured instrument and gives an input-uniform escape bound for the divergent detector limit. See [Rodnianski and Schlein](https://arxiv.org/abs/0711.3087) for Fock-space fluctuation dynamics and [Bouten, van Handel and James](https://arxiv.org/abs/math/0601741) for the vacuum homodyne instrument.

## 1. Removing the Hamiltonian cutoff

Let $N$ be the number operator on bosonic Fock space. On the $n$-particle sector let $H(t)=\sum_{i<j}v_{ij}(t)$ for a measurable family of self-adjoint bounded two-particle operators $v(t)$ with $\sup_{t\le T}\|v(t)\|\le v_*$. Each operator acts symmetrically on the pair and the sum on the sector is permutation invariant. This includes a bounded pair potential $v(x_i-x_j)$ on a finite-volume field. One can also work in the interaction picture of a number-preserving one-particle evolution, which keeps $v(t)$ bounded on the two-particle space. The Hamiltonian commutes with $N$ and $\|H(t)(N+1)^{-2}\|\le v_*/2$. At detector cutoff $J$, the probe couplings are $\Phi(f_j(t))$ for $j\le J$, with each $f_j$ square-integrable in time. Write $a_J(t)=\sum_{j\le J}\|f_j(t)\|^2$ and $A_J=\int_0^T a_J(t)\,dt$.

Let $H_R=\mathbf 1_{\{N\le R\}}H$ be the bounded Hamiltonian approximation. For every integer $p\ge1$, the evolution with this cutoff satisfies
$$
\mathbb E\langle (N+1)^p\rangle_t
\le e^{C_p\int_0^t a_J(u)\,du}\langle (N+1)^p\rangle_0 .
\tag{1}
$$
The expectation is unconditioned. It is the same whether calculated in the conjugate-input Wiener representation or by integrating the measured homodyne outcomes. To prove it, first use $F_D(N)=\min((N+1)^p,(D+1)^p)$ as the test. The Hamiltonian contribution vanishes. A linear probe changes particle number by one, so its dissipator on $F_D$ has only blocks between sectors differing by at most two. In a term with intermediate sector $k$, the multiplier is $F_D(k)-[F_D(m)+F_D(n)]/2$ in block $(m,n)$. For these neighboring indices its absolute value is at most $C_p F_D(n)/(n+1)$, uniformly in $D$. The two creation or annihilation factors have block norm at most $C\|f_j\|^2(n+2)$. Since neighboring $F_D$ values have uniformly bounded ratios, the finite band of blocks gives the form bound $|\langle\mathcal D^*_{\Phi(f_j)}F_D\rangle|\le C_p\|f_j\|^2\langle F_D\rangle$. Here $\mathcal D_L^*F=LFL-\{L^2,F\}/2$. The bounded test has bounded noise commutators, so this estimate can be integrated by applying the Weyl increment formula and then taking the time-partition limit. Gronwall and monotone convergence in $D$ give (1). It holds for switched probes and for interleaved Hamiltonian-only kicks, which preserve $N$ exactly.

For each finite $J$ the linear probe propagator is the Weyl path unitary of the [field construction](selector-field-mode-summability.md). With $H_R$ it is perturbed by the bounded pathwise Hamiltonian in the [Weyl interaction picture](selector-field-bounded-interaction.md). To remove $R$, compare $H_R$ and $H_{R'}$ on the same bath, with $R'>R$. Duhamel on joint vectors and (1) at $p=6$ give
$$
\|(U_{J,R'}(t)-U_{J,R}(t))(\psi\otimes\Omega)\|
\le \frac{C v_* T e^{C_6 A_J/2}}{R+1}\,\|(N+1)^3\psi\| .
\tag{2}
$$
The Hamiltonian difference acts above $R$, where $(N+1)^4\le (N+1)^6/(R+1)^2$. The bath is identified with its conjugate Wiener spectral space. Its vacuum vector is the constant function, so the same convergence follows on products with bounded scalar functions of the bath coordinate by multiplying the right side by their sup norm. Such products and the finite-particle system vectors span a dense set. The adjoints obey the same estimate on reversed time increments, with the order reversed and the sign of the Hamiltonian and increments changed. This follows first for finite time products of Weyl and Hamiltonian factors. Their vacuum Gaussian increments have the reversed law with reversed coefficient profiles. Thus the strong limit and its adjoint are unitary. The same cutoff argument works for each time, and the adapted propagators and their composition pass to the limit.

If $A=\lim_J A_J<\infty$, (2) is uniform in the probe cutoff. For fixed $R$ the bounded-Hamiltonian construction converges as $J\to\infty$, since the Hilbert-valued Weyl displacement and scalar phase converge. The two cutoff estimates give the full interacting propagator, with the same limit for any joint removal of $J$ and $R$. Homodyne measurement of the outgoing field gives a normal instrument and yields trace-norm convergence of its classical-quantum outputs for each fixed input with reference. The past record is stored in the emitted commuting quadratures. Its operational readout is available after emission.

## 2. The switching error with the pair interaction acting

For constant interaction-picture probe profiles let $a=\sum_j\|f_j\|^2$ and $c_{ij}=\operatorname{Im}\langle f_i,f_j\rangle$. Compare simultaneous monitoring with the [single-port signed schedule](selector-field-mode-summability.md#2-switching-time-has-a-different-bound) over $T/h$ complete cycles. The same deterministic $H(t)$ acts during each physical cell in both versions. The demodulated signed records are compared on the same labelled path space.

For the pair Hamiltonian the Weyl response has the weighted bound
$$
\|(W(z)^\dagger H(t) W(z)-H(t))\psi\|
\le C v_*\sum_{k=1}^4\|z\|^k\,\|(N+1)^{3/2}\psi\| .
\tag{3}
$$
For a proof, write $D_r$ for $r$ repeated annihilations placed in auxiliary one-particle slots, so $D_r^\dagger D_r=N(N-1)\cdots(N-r+1)$ and $H=D_2^\dagger(v\otimes I)D_2/2$. Conjugating by $W(z)$ shifts each annihilation by contraction with the coherent amplitude $-iz/\sqrt2$. In the difference in (3), at least one of the four factors is replaced by that scalar vector. Terms are bounded contractions with $v$, of the form $D_m^\dagger(C_{mn}\otimes I)D_n$ with $m+n\le3$. The contraction norm is bounded by $C v_*\|z\|^{4-m-n}$. On particle sectors the remaining factors have norm bounded by $C(N+1)^{(m+n)/2}$ and fixed sector shift $m-n$. This gives (3) on finite-particle vectors and on the weighted domain by closure.

In one cell use the no-probe Hamiltonian evolution as a common start-of-cell kick. Compare it with the actual Hamiltonian acting throughout the cell, as in the bounded case. In the conjugate Wiener representation, both arms have Gaussian displacement $G_u$ with $\mathbb E\|G_u\|^2=au$ for $0\le u\le h$. In the switched arm the slot weights keep the active squared strength at $a$. Gaussian moments give $\mathbb E\|G_u\|^{2k}\le C_k(au)^k$. Apply Duhamel to (3) on the kicked trajectory, whose number moments are preserved. This gives a local output-vector bound
$$
C v_* h\sum_{k=1}^4 (ah)^{k/2}\,\|(N+1)^{3/2}\psi\|.
$$
To justify using the unbounded difference in Duhamel, first use $H_R$ on the measured arm and keep the untruncated kick. On finite-particle input the additional error is bounded by the number tail of the displaced kicked state, which goes to zero by the Gaussian moment bounds. Then (2) and density in the weighted domain give the estimate above. The argument also includes a reference.

The two kicked versions have the same kicks and retain the scalar phase overlap for the linear probes. For the two replacements, telescope the local errors and use (1) at $p=3$ on the prefixes. For classical-quantum prefixes, average the square root of the conditional moment and bound it by the square root of the unconditioned moment. Thus for $0<h\le1$ with $T/h$ integral, on input $\rho$,
$$
d_{\rm op}(\rho)\le
\sqrt{\frac{Th}{2}\sum_{i<j}c_{ij}^2}
+C_{T,a,v_*}\sqrt h\,\sqrt{\operatorname{tr}\rho(N+1)^3}.
\tag{4}
$$
Here $d_{\rm op}(\rho)$ is half the trace norm of the joint record and system output difference on that input, and the moment is taken on the system. One can cap the bound by one. A fixed bound $E$ on mean particle number alone also gives uniform convergence. Project onto $N\le M$, normalize, and use gentle truncation for the discarded probability at most $E/(M+1)$. For the truncated state the third moment is bounded by $(M+1)^2(E+1)$ divided by the retained probability. Choosing $M+1$ of order $h^{-1/3}$ gives an $O_E(h^{1/6})$ bound. A physical free-energy ceiling implies a mean-number ceiling when the one-particle energy has a positive lower bound.

The third moment comes from the cubic part of the Weyl perturbation. For $H=n_1n_2$ and a real coherent shift $\epsilon$ on the first mode only, the Weyl response on $|m,m\rangle$ has norm $m\sqrt{\epsilon^2(2m+1)+\epsilon^4}$. At fixed small $\epsilon$ this is of order $|\epsilon|m^{3/2}$. This checks the weight in (3), while the rate in (4) is an upper bound on instrument distance.

## 3. Divergent strength under a bounded one-particle covariance

For simultaneous monitoring let $K_J(t)=\sum_{j\le J}|f_j(t)\rangle\langle f_j(t)|$ on the one-particle space. Assume a common bound $\|K_J(t)\|\le\beta(t)$ with $B=\int_0^T\beta(t)\,dt<\infty$. The total $A_J$ may still diverge. This is the case of many weak modes with divergent trace and bounded one-particle covariance. For every cutoff interaction constructed above, the unconditional output obeys the input-uniform estimate
$$
\operatorname{tr}\!\left(2^{-N}\rho^{(J)}_T\right)
\le \exp\!\left[-\frac{A_J}{4(2+B)}\right].
\tag{5}
$$

For $1/2\le r<1$ put $F_r=r^N$ and $\delta=(1-r)^2/r$. From $r^N a(f)r^{-N}=r^{-1}a(f)$ one obtains the exact identity
$$
\mathcal D_{\Phi(f)}^*F_r
=F_r^{1/2}\left[-\frac{1-r}{2}\|f\|^2
+\frac{\delta}{2}\left(\Phi(if)^2-\frac{\|f\|^2}{2}\right)\right]F_r^{1/2}.
$$
Use $\Phi(if)^2\le 2a^\dagger(f)a(f)+\|f\|^2$ as a form and $\sum_j a^\dagger(f_j)a(f_j)=d\Gamma(K_J)\le\beta N$. Since $\delta\le1-r$, the sum of the dissipators is bounded above by $F_r[\beta\delta N-a_J(1-r)/4]$. The Hamiltonian term vanishes for $F_r$, including all $H_R$.

Choose $1-r(t)=[2+\int_t^T\beta(u)\,du]^{-1}$, so $r'(t)=-\beta(t)(1-r(t))^2$ and $r(T)=1/2$. Define $b(t)=\exp[-\int_t^T a_J(u)(1-r(u))\,du/4]$. The time derivative of $b(t) r(t)^N$ cancels the two terms in the upper bound, so its expected value is nonincreasing along the dynamics. All tests at fixed $J$ are bounded and their noise commutators are bounded because $r(t)$ stays uniformly below one. The estimate passes through the Hamiltonian cutoff limit. Using $r(0)^N\le I$ and the positive lower bound on $1-r(t)$ gives (5).

If $A_J\to\infty$, the probability of $N\le m$ is at most $2^m$ times the right side of (5) and tends to zero for every fixed $m$. The same tests increase strongly to the identity as $m\to\infty$ on Fock space. Thus the cutoff outputs move to trace distance one from every fixed normal state, uniformly over their input states. In this class the summability criterion is unaffected by an unbounded number-conserving pair interaction. The lower bound on probing all those modes concerns the simultaneous instrument. The scheduled approximation in §2 uses finite total strength.

## 4. Checks

I constructed the finite Fock matrix of $\Phi(f)$ for one unit-norm probe and evaluated the dissipator on $r^N$ at $r=0.5,0.61,0.77,0.90$. Away from the artificial top boundary the entries matched the identity in §3 with maximum absolute error $6.6\times10^{-16}$. For the cross-Kerr Weyl shift with $\epsilon=0.015$, the norms divided by $\epsilon(2m+1)^{3/2}$ at $2m=8,64,512,4096$ were $0.44445,0.49231,0.49903,0.49988$, approaching $1/2$.

For an exact no-interaction control of (5), take both canonical probes with strength $j^{-1/2}$ on mode $j$, vacuum input and $T=1$. Then $\beta=2$ and the cutoff output is a product of thermal modes with mean occupations $1/j$. Its exact $\langle2^{-N}\rangle$ is $\prod_{j\le J}(1+1/(2j))^{-1}$. At $J=64,1024,16384,65536$ it was $0.11013,0.02768,0.00692,0.00346$, below the interaction-uniform upper bounds $0.55267,0.39116,0.27661,0.23260$.
