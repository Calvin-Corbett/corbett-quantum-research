# Early-record repair with an infinite quantum environment

A fixed quantum process can have an infinite terminal environment and still admit stable repair of its record release times. The useful restriction is a uniform bound on the probability that any allowed tester populates the high-mode part of that environment. A finite energy budget gives such a bound when the environment Hamiltonian has compact resolvent. A scalar energy bound on a spatially extended field can leave infinitely many accessible directions at low energy, and then supplies a weaker condition.

This extends the [fixed-process release repair](selector-fixed-process-release-repair.md) and the [approximate marked reconstruction](selector-approximate-record-reconstruction.md) for [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). The quantitative compression preserves the public quantum process. A separate compactness argument yields exact release-time repair along a limit, including for continuous path records. The relevant analogy is energy-constrained channel comparison, but here the tightness is on the *terminal private environment under a family of adaptive testers*. [Shirokov](https://arxiv.org/abs/1706.00361).

## 1. The high-mode bound for a marked tester

Fix a public process with a common separable terminal environment $E$. Let $\rho_{RE}^{\mathsf T}$ be its final state when a tester $\mathsf T$ interleaves operations on public ports. The register $R$ includes all retained public quantum systems, reference systems and recorded tester outcomes. The class of testers is fixed, and can include adaptive and coherent controls. A terminal environment POVM $M$ gives the marked record. All statements about its disturbance concern the joint record and public state under the same tester.

Let $P$ be a finite-rank projection on $E$, $Q=I-P$, and define
$$
\tau_P=\sup_{\mathsf T}\operatorname{tr}(Q\rho_E^{\mathsf T}).
$$
For a fixed probability law $\zeta$ on the label space, set
$$
M^P(D)=P M(D)P+\zeta(D)Q .
\tag{1}
$$
It is a normalized POVM. The second term reports an independent draw on the rejected high sector. Ignoring the label preserves the original public process exactly. The projection in (1) is an operation on the final measurement, not a truncation of the physical bath Hamiltonian.

The operational joint trace distance between $M$ and $M^P$ is at most
$$
\eta_P=2\sqrt{\tau_P}+2\tau_P .
\tag{2}
$$
To prove it, first separate $\rho^{\mathsf T}_{RE}$ into the two diagonal blocks for $P,Q$. The off-diagonal blocks have joint trace norm at most $2\sqrt{p(1-p)}$, with $p=\operatorname{tr}Q\rho_E^{\mathsf T}$, by factoring each block through the state's square root. A marked measurement contracts this trace norm. The low block is measured identically in the two experiments. Replacing the label measurement on the high block by $\zeta$ changes the joint output by at most $2p$ because the two positive outputs have trace $p$. This applies first to any finite partition of the label space and hence to the joint trace variation of the whole record measure. In particular, there is no normalization by a small postselected tester outcome.

Equation (1) has a finite effect representation on $PE\oplus\mathbb C$: the finite effect $X\oplus a$ represents $X+aQ$ in the physical environment. Pull back the spaces of exactly dated effects from the [fixed-process release repair](selector-fixed-process-release-repair.md) under this unital embedding. They remain nested, and contain the identity. A repair in those finite spaces therefore gives an exactly dated record for the same public process. If its positive correction mass is $\Delta_P$, the combined operational error is at most
$$
\eta_P+\frac{2\Delta_P}{1+\Delta_P}.
\tag{3}
$$
This is a quantitative route provided the finite response tests stay well conditioned on the retained modes. For example, let $r=\operatorname{rank}P+1$, choose $b_j$ genuine tester differences spanning the response constraints at cut $j$ on the finite effect space, and let $s_j$ be the smallest positive singular value in those test coordinates. Suppose the original signed mark differences for the selected tests have total variation norm at most $\varepsilon_j$. Each compressed signed difference has norm at most $\varepsilon_j+2\eta_P$. Its density with respect to the normalized trace of the finite POVM is bounded by $2r$, since a tester difference has operator norm at most two. Consequently the squared correction mass in the root-sum-square estimate of the preceding note is bounded by
$$
\Delta_P^2\ \le\ 
  \sum_j \frac{2 r b_j(\varepsilon_j+2\eta_P)}{s_j^2}.
\tag{4}
$$
Zero response spaces contribute nothing. This sufficient estimate keeps the cutoff tail, calibration and any amplification of weak tester responses distinct. Uniform energy control alone does not imply the bound in (4) goes to zero as a cutoff is raised.

## 2. Gap-free limits with a fixed public process

There is a qualitative result that avoids the finite response gaps. Suppose there are increasing finite-rank projections $P_L$ approaching identity strongly, with $\tau_{P_L}\to0$ uniformly over the allowed testers. Consider a sequence of terminal POVMs $M_n$ on this same public process, whose birth-time defects tend to zero against every fixed causal test. At each cut the test holds the earlier outcomes fixed, changes the deterministic continuation, and compares joint weights with the applicable record prefix. This is the [marked causal test](delayed-selector-dilation.md). It is imposed at every cut where an earlier label can be tested.

For a **fixed finite alphabet**, extract a subsequence along which the POVM effects converge on every finite compression. This follows by compactness in the finite blocks and diagonal extraction. The compatible block limits define bounded positive effects summing to identity on $E$. They therefore define a POVM $M_*$.

The convergence is uniform in joint operational trace distance over the allowed testers. At fixed $L$, use (1) with the same high-sector law for both measurements. The finite-block effects converge in operator norm. The sum of those operator norms bounds the complete terminal instrument difference at that cutoff, including arbitrary references. The two discarded tails cost at most $2\eta_{P_L}$. First take the subsequence limit and then raise $L$. The limit POVM satisfies every specified causal test because the corresponding probabilities converge. Hence arbitrarily small fixed-tester defects imply that the distance to a valid early-record measurement tends to zero. Formally, if the distance stayed bounded below along a subsequence, the argument applied to that subsequence would produce an exactly dated POVM arbitrarily close to it. This statement gives no rate, and the fixed alphabet and fixed public process are material.

For **continuous path records**, use $\Omega=C([0,T];\mathbb R^m)$ with the uniform metric and its prefix filtration. Assume also tightness of the scalar path laws $\nu_n(D)=\operatorname{tr}[\omega_E M_n(D)]$ for one faithful reference density $\omega_E$. If the accessible support is smaller than $E$, restrict to that support. A countable mixture of tester states whose supports span it gives a faithful reference. Tightness of the individual tested path laws in that mixture suffices for tightness of $\nu_n$, since a finite number of terms can carry arbitrarily nearly all the mixture weight.

For clarity, choose finite projections commuting with $\omega_E$ in this argument. This is possible without losing the uniform tester-tail property: for any original finite-rank $P$, a sequence of spectral projections $P_L'$ of a faithful density approaching identity has $\|(I-P_L')P\|\to0$. For each tester,
$$
\|(I-P_L')(\rho_E^{\mathsf T})^{1/2}\|_2
 \le \|(I-P_L')P\|+\sqrt{\tau_P}.
$$
Choose $P$ first and then $L$.

On each finite block, the scalar trace of the compressed POVM measure is dominated by a constant times $\nu_n$, using the positive least eigenvalue of $\omega_E$ on that block. Prokhorov extraction and polarization give weakly convergent compatible operator measures on the finite blocks. Their positive effects satisfy $0\le M_*(D)\le I$ and define a full POVM on $E$. Countable additivity passes first on the finite blocks and then to all vectors by density and the uniform bound on the partial sums of positive effects. [Prokhorov](https://doi.org/10.1137/1101016).

A convenient joint test of this limit is a bounded operator-valued function $F(z)$ on the retained public output, Lipschitz in the record path $z$ in operator norm. Impose $\|F\|_\infty\le1$ and Lipschitz constant at most one. At fixed cutoff, expand the tested weight in the environment matrix entries of the POVM. Each scalar coefficient function, obtained by tracing $F(z)$ against the corresponding block of a tester state, has uniformly bounded Lipschitz norm. The finitely many scalar entry measures converge in bounded-Lipschitz distance by polarization and weak convergence. Thus convergence is uniform over these joint tests and the allowed testers at fixed cutoff. Equation (2) then removes the cutoff. This establishes the gap-free limit in the record topology of bounded Lipschitz tests, rather than total variation on arbitrary exact timestamps.

Prefix restriction is continuous in the uniform path topology. Therefore convergence of the tested prefix functions gives exact dating on all specified cuts in the limiting POVM: bounded Lipschitz functions determine the prefix measures, including their joint weights with earlier tester outcomes. This yields positive compatible marked data on the same public process and hence an equivalent correctly dated process by the [delayed-record reconstruction](delayed-selector-dilation.md) when the system ports satisfy that result's hypotheses. Strongly continuous implementation additionally uses the [coherent timing test](strongly-continuous-selector-dilation.md). The uniform tester-tail premise is needed for **uniform** convergence over testers. Without it, even the binary effects $I-P_L$ can tend strongly to zero while their probabilities stay bounded below for suitably chosen testers.

## 3. When the energy premise follows from the dynamics

A sufficient physically checkable condition is a terminal environment Hamiltonian $G\ge0$ with compact resolvent and a uniform bound $\sup_{\mathsf T}\operatorname{tr}(G\rho_E^{\mathsf T})\le E_*$. Its spectral projection through energy $L$ has finite rank and $\tau_{P_L}\le E_*/L$. With (2) this gives an $O(L^{-1/2})$ operational compression bound. Energy-constrained norms for infinite-dimensional quantum channels use related compactness ideas. [Shirokov and Winter's energy-constrained setting, reviewed in Energy-Limited Quantum Dynamics](https://doi.org/10.1007/s00220-025-05282-w).

For a concrete source, take a confined bosonic environment with one-particle frequencies $\omega_j\ge\omega_*>0$ tending to infinity and $G=d\Gamma(\omega)$. Let the system–environment interaction be $L(t)\otimes a^\dagger(g)+L(t)^\dagger\otimes a(g)$, with $\sqrt\omega\,g$ square integrable and $\|L(t)\|\le B(t)$, also for any feedback-selected value of the coupling. System-only tester operations are arbitrary within the stated interface. For finite-mode approximations the energy derivative obeys
$$
\left|\frac{d}{dt}\langle G\rangle\right|
 \le 2 B(t)\|\sqrt\omega\, g\|\,\sqrt{\langle G\rangle}.
$$
The commutator with $d\Gamma(\omega)$ gives $a(\omega g)$ and its adjoint, and the estimate uses $\|a(\omega g)\psi\|\le\|\sqrt\omega\,g\|\|G^{1/2}\psi\|$. The standard second-quantization conventions are given in [Dereziński](https://doi.org/10.1007/3-540-32579-4_3). The same estimate holds on a reference extension. For a conditional mixture, apply Cauchy–Schwarz to the branch weights and energies to obtain the bound for the averaged energy. Each complete system-only intervention leaves that averaged environment energy unchanged at its cut. Consequently
$$
\sqrt{\langle G\rangle_T}
 \le \sqrt{\langle G\rangle_0}
     +\|\sqrt\omega\,g\|\int_0^T B(t)\,dt.
\tag{8}
$$
For the mode limit, in the free interaction picture the Dyson series on finite-particle inputs converges uniformly using the $\sqrt{n+1}$ bound on creation and annihilation from the $n$-particle sector. Truncating the coupling profile in its one-particle basis gives strong convergence term by term with the same summable majorant. The energy bound passes by lower semicontinuity, and finite-energy inputs follow by approximation with spectral cutoffs. The argument also permits a finite adaptive sequence of system interventions because the estimate is uniform on the conditional branches. Positive lower mode frequency and diverging frequencies give compact resolvent on Fock space: there are only finitely many modes and occupations below any finite energy. Thus (8) supplies the uniform terminal tail for this class of controlled detectors.

For a contrast, take $G$ as multiplication by frequency on $L^2([1,2])$. The functions $e^{2\pi i n\omega}$ are an orthonormal set of equal mean energy $3/2$. If the allowed testers can populate these states, every finite-rank projection misses some of them almost entirely. A terminal mark that distinguishes the even and odd modes has error approaching at least $1/2$ on one of these tester classes under any fixed finite compression with a scalar tail label. This is an energy-bounded example with no uniform finite-rank tail. The premise concerns the accessible environment states and not just the energy assigned to them.

## 4. Sharpness and independent checks

The square-root scale in (2) can be necessary even with fixed mean energy. Take environment levels $0,n$ and an untouched qubit reference in the vector $\sqrt{1-1/n}|0,0\rangle+n^{-1/2}|1,n\rangle$. Its mean environment energy is one. A binary environment POVM with effects $(I\pm X_{0n})/2$ reads the coherence between the levels. Any block-diagonal approximation excluding level $n$ from the low sector misses the reference's marked off-diagonal blocks. The joint trace-norm difference is at least $2\sqrt{(1/n)(1-1/n)}$ by testing their opposite signs in the two mark sectors. The bound is attained by retaining the diagonal entries and using a fair tail label. For $n=16,64,256,1024$ the distances are $0.484123,0.248039,0.124756,0.062469$.

As a separate energy check I propagated 18 coherently driven modes with $\omega_j=j^2$, $g_j=e^{-j/3}$ and a piecewise constant scalar drive of strengths $1,-0.6,0.75,-0.2$ on intervals ending at $0.20,0.58,0.80,1$. Direct integration of the mode displacements gave mean final energy $0.216406$ from vacuum, below the bound $2.701451$ from (8). Convolving the independent coherent occupation weights gave energy tails $0.022054,0.000461,0.0000183$ above levels $8,16,32$. This checks the physical tail mechanism separately from the abstract compactness argument.
