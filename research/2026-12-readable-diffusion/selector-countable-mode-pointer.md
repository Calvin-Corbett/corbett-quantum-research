# A regular selector pointer for a countable-mode bath

The [two-level oscillator construction](selector-configuration-record.md) verifies both pointer readout and the current flow. Here the same number measurement has an exact guided implementation when a single excitation is coherently spread over countably many modes. Their frequencies may be distinct and unbounded. A node estimate uniform in the number of modes lets the **configuration trajectories**, as well as the quantum states, converge under mode truncation.

## The field and the record

Work in the Gaussian configuration representation of bosonic Fock space. The real mode coordinates $q_j$ have independent standard Gaussian reference law $\mu$. The vacuum is the function $1$, and the one-excitation basis functions are $q_j$. Let $\mathcal K$ be the system–reference Hilbert space. Take amplitudes $a_0,a_j\in\mathcal K$ with
$$
\|a_0\|^2+\sum_{j\ge1}\|a_j\|^2=1,\qquad
\omega_j\ge\omega_*>0,\qquad
\sum_{j\ge1}(1+\omega_j)\|a_j\|<\infty . \tag{1}
$$
Here $a_0$ is the vacuum amplitude. Choose summable weights $0<r_j\le1$ such that $\sum_j(1+\omega_j)^2\|a_j\|^2/r_j<\infty$. Such weights exist under (1), by taking them proportional to $(1+\omega_j)\|a_j\|+2^{-j}$ and rescaling. Then $\mu$ lives on the Hilbert space $E=\ell^2(r_j)$, and the series
$$
B_t(q)=\sum_{j\ge1}b_j(t)q_j,\qquad b_j(t)=e^{-i\omega_jt}a_j
$$
and its time derivative converge as continuous linear maps on $E$, locally uniformly in time.

Take a smooth, nonnegative, normalized, unimodal pointer bump $g$ supported on $[-L,L]$, positive on its interior. With $p_y=-i\partial_y$, couple the field to the pointer by
$$
H(t)=d\Gamma(\omega)+\eta(t) Np_y,\qquad
A_t=\int_0^t\eta(u)\,du ,
$$
where $\eta\ge0$ is smooth and compactly supported, and $N$ is total number. The operators in the coupling commute strongly, so on the vacuum and one-excitation sector the exact wavefunction is
$$
\Psi_t(q,y)=a_0g(y)+B_t(q)g(y-A_t).
$$
The omitted vacuum energy has no effect. At a read time after $A_t>2L$, the two pointer supports are disjoint. They report vacuum versus one excitation. The readout is the corresponding projective number instrument on this subspace, with the free phases of the individual modes retained inside the one-excitation branch. This holds for arbitrary coefficients in (1), including entanglement with the reference.

## The currents

Write $g_0=g(y)$, $g_1=g(y-A_t)$ and $\rho=\|\Psi_t\|^2$, the density relative to $dm=d\mu(q)\,dy$. On a finite collection of modes, $N_j=-\partial_j^2+q_j\partial_j$, so $N=\sum_jN_j$ and $d\Gamma(\omega)=\sum_j\omega_jN_j$. The continuity equation takes the form $\partial_t\rho+\operatorname{div}_\mu J_q+\partial_yJ_y=0$, with weighted divergence $\operatorname{div}_\mu J_q=\sum_j(\partial_j-q_j)J_j$. Direct substitution gives
$$
\begin{aligned}
J_y &= \eta\,\operatorname{Re}\langle\Psi,N\Psi\rangle,\\
J_j^{\rm free}&=2\omega_j\,\operatorname{Im}\langle\Psi,\partial_j\Psi\rangle,\\
J_j^{\rm mix}&=-\eta\,\operatorname{Re}\langle a_0,b_j(t)\rangle\,
                   (g_0g_1'-g_0'g_1),\qquad J_j=J_j^{\rm free}+J_j^{\rm mix}.
\end{aligned}
$$
In the last identity, the terms within a single occupation sector cancel in $\operatorname{Re}(\langle\Psi,\partial_j\partial_y\Psi\rangle-\langle\partial_j\Psi,\partial_y\Psi\rangle)$. The remaining mixed current is independent of $q$. These formulas define an $E$-valued field current for all modes under (1). The guidance uses $v=(J_q,J_y)/\rho$ on $\rho>0$. It is locally Lipschitz in $(q,y)$ there. Mode truncations converge locally uniformly to this velocity along compact segments of positive density.

## Uniform control near the nodes

The needed spacetime bound on finite horizons is
$$
\int_0^T\!\int
\left(\|(J_q,J_y)\|_{E\times\mathbb R}
    +|\partial_t\rho|+|D\log\rho[(J_q,J_y)]|\right)\,dm\,dt <\infty ,
\tag{2}
$$
using the logarithm on $\rho>0$. The same bounds below apply to every mode truncation. The field and pointer currents and $\partial_t\rho$ are integrable by the Gaussian second moments of $B_t,\dot B_t$ and the compact support of the translated pointer. For the log term, the $y$ current is controlled by $2|\eta|\,\|N\Psi\|\|\partial_y\Psi\|$. The free contribution of mode $j$ is bounded by $4\omega_j\|b_j\|^2 g_1^2$. These bounds sum and integrate under (1).

For the mixed current the issue is $\partial_j\log\rho$. On the overlap of the two bumps, condition on all coordinates besides $q_j=z$ and write $\Psi=u+zw$, with $w=g_1 b_j(t)$. In the real Hilbert space underlying $\mathcal K$,
$$
\rho=\|w\|^2\big((z+\ell)^2+\delta^2\big),\qquad
\delta=\|\operatorname{proj}_{(\mathbb R w)^\perp}u\|/\|w\|.
$$
If $b_j=0$ there is no mixed current. Otherwise, the standard Gaussian average over $z$ of $|\partial_j\log\rho|$ is bounded by $C(1+\log_+(1/\delta))$, uniformly in $\ell$, by splitting the integral at $|z+\ell|=1$.

To control $\delta$, project $u$ on the real unit vector along the part of $a_0$ perpendicular to $b_j(t)$. The resulting scalar, under the other Gaussian coordinates, has mean $m=g_0\|\operatorname{proj}_{(\mathbb R b_j(t))^\perp}a_0\|$ and some variance $\sigma^2$, including zero. Its absolute value is a lower bound on the numerator of $\delta$. For a real standard normal $G$ and $m\ne0$,
$$
\mathbb E\log_+\frac1{|m+\sigma G|}
   \le \log_+\frac1{|m|}+C,
$$
uniformly in $\sigma$. After factoring out $|m|$, the density of $1+cG$ on $[-1/2,1/2]$ is bounded by a universal constant for $c>0$ since $c^{-1}e^{-1/(8c^2)}$ is bounded. The logarithm is integrable on that interval, and is at most $\log 2$ outside it. The case $c=0$ is immediate.

When $\langle a_0,a_j\rangle\ne0$, the real perpendicular component of $a_0$ has norm at least $\|a_0\||\sin(\omega_jt-\arg\langle a_0,a_j\rangle)|$. If the inner product is zero, that mode's mixed current vanishes. Thus averaging over all coordinates costs at most a constant, a term $\log_+(1/g_0)$ and a term $\log_+(1/|\sin(\omega_jt-\arg\langle a_0,a_j\rangle)|)$. Isolated times with a zero sine can be discarded in the time integral. The time integrals of this periodic logarithm are bounded uniformly in $j$ by $C(T+\omega_*^{-1})$. In the pointer coordinate the factor $|g_0g_1'-g_0'g_1|$ has a uniform integrable product with $\log_+(1/g_0)$, since it is bounded by $\|g'\|_\infty g_0+\|g\|_\infty |g_0'|$ and the unimodal bump has $\int |g'|\log_+(1/g)<\infty$. Finally the mixed currents are weighted by $\|a_0\|\|a_j\|$, summable under (1). This proves (2) uniformly, with no assumption of orthogonal one-excitation amplitudes and no lower bound on the pointwise occupation density.

## Equivariance and convergence of the field paths

For a truncation to the first $n$ modes, keep all later configuration coordinates fixed and use the displayed finite-dimensional current on the active modes and pointer. The weighted continuity equation gives local equivariance up to exit from $\rho^{(n)}>0$. On a finite horizon (2) bounds the expected path length in $E\times\mathbb R$ and the expected total variation of $\log\rho^{(n)}$ before any exit, using the density of the surviving flow. A finite lifetime would then have a finite configuration limit with positive density, so the local ODE extends past it. This is the same current-integrability argument as for the oscillator. It yields global almost-sure flow with marginals $\rho_t^{(n)}m$. If the truncated amplitudes are not renormalized, these are equal finite-mass measures rather than probability measures.

For the infinite model, local well-posedness follows from (1) on the complete space $E\times\mathbb R$ where $\rho>0$. Starting at the same configuration, on any compact time segment of a surviving solution the finite-mode flows converge uniformly by local ODE stability. The Born densities $\rho_t^{(n)}$ converge to $\rho_t$ in $L^1(m)$, from the $L^2$ convergence of the wavefunctions. For any bounded nonnegative continuous test, integrate the pointwise trajectory convergence over starting configurations that survive to the test time. Fatou and the $L^1$ convergence of the initial densities bound the resulting surviving law by the limit of the equivariant truncated laws, namely $\rho_t m$. The bound extends to Borel tests.

Using this surviving-law bound, (2) gives finite expected path length and finite expected variation of log density also for the infinite-mode maximal flow. Completeness of the weighted Hilbert space provides a position limit at any finite putative exit. The limiting density is positive by continuity and the bound on log variation. Thus no such exit occurs almost surely. The surviving law now has total mass one, so the domination by $\rho_t m$ is equality. Stability on the resulting entire compact time interval gives uniform convergence of the truncated paths for almost every fixed initial configuration from the full Born law. Together with the $L^1$ convergence of the initial densities this gives weak convergence of the Born path laws in continuous paths on $E\times\mathbb R$.

The recovered pointer mark itself is exact. Once the switch is off, $J_y=0$ and the pointer coordinate is constant, even when the field continues to evolve. The mark is the terminal configuration event in one of the two disjoint packet supports. Its Born weights are $\|a_0\|^2$ and $\sum_j\|a_j\|^2$, with the correct conditional system–reference states. A cut between the supports has zero probability at the readout, so the same marked path law is obtained from mode truncations. For example, $\omega_j=j$ and nonzero $a_j$ proportional in norm to $j^{-3}$ satisfy the hypotheses and genuinely use infinitely many modes.

## Scope for Claim 1

This is an explicit continuous, probability-current realization of the original QND number record for this field–pointer Hamiltonian. It proves convergence of field-mode trajectories in the stated weighted configuration space. The proof uses the vacuum-plus-one-excitation structure and its weighted amplitude regularity. General interacting-field Hamiltonians and Bell paths from arbitrary repeated-interaction scalings require separate arguments.

The Gaussian representation of number as the Ornstein–Uhlenbeck generator is standard. See [Piech](https://msp.org/pjm/1975/61-1/pjm-v61-n1-p27-s.pdf) and the discussion of the Gaussian representation in [Tilloy and Wiseman](https://doi.org/10.22331/q-2021-11-29-594). For the finite-dimensional current-integrability argument see [Teufel and Tumulka](https://doi.org/10.1007/s00220-005-1302-0). The use of the uniform log bound and surviving-law domination above supplies the field-mode extension for this particular pointer. No priority claim is made.
