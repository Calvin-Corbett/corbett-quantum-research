# Strong continuity of a continuum selector dilation

The [delayed-record reconstruction](delayed-selector-dilation.md) gives exact quantum intervention statistics on a common Hilbert space. This note characterizes when those data admit a strongly continuous unitary propagator. The criterion uses the same marked intervention histories and retains their record filtration. It covers the square-root behavior excluded by the [bounded-Hamiltonian criterion](selector-hamiltonian-regularity.md).

## A condition on accumulated histories

Take the positive, compatible and causally dated marked data of the delayed-record reconstruction at all times in $[0,T]$, with system algebra $M_d$. Let $\mathcal H$ be the history space built from the marked kernels and $P$ its countably additive record measure. For each $t$, let $\mathcal H_t$ be the closed span of histories ending at or before $t$, with record events in $\mathscr F_t$. As before, the representation $\pi_t(a)$ on $\mathcal H_t$ left-multiplies the last Kraus operator at $t$ by $a$, inserting an identity slot if necessary. The subspaces increase with time.

For $s<T$ put
$$
E_s=\bigcap_{u>s}\mathcal H_u,\qquad E_T=\mathcal H_T .
$$
For each $s<T$, $a\in M_d$ and $\xi\in E_s$, require that $t\mapsto \pi_t(a)\xi$, initially defined for $s<t\le T$, have a norm-continuous extension to $[s,T]$. For $\xi\in\mathcal H_s$, require its value at $s$ to be $\pi_s(a)\xi$. The condition is formulated entirely in the history space. On finite sums of marked histories the relevant squared norms are differences of marked Gram forms with both operation times on the same grid.

This condition is necessary and sufficient for an exact dilation with a strongly continuous two-parameter unitary propagator on a fixed system–memory space, and an exact nondemolition record at the declared birth times. Exactness here concerns the supplied finite interventions, with their joint record events and reference systems.

Necessity follows by embedding the history space into the physical space of any such model. In its Heisenberg description the system action is $U_t^*(a\otimes I)U_t$ for a strongly continuous unitary family $U_t$, and it agrees with $\pi_t$ on each $\mathcal H_t$. For $\xi\in E_s$ and $t>s$ the resulting vectors lie in the embedded history space. Their strong limits also lie there, because the embedding is isometric with closed range. At $s$ the physical action agrees with the original action on $\mathcal H_s$.

A uniform estimate on earlier histories is a simpler sufficient test. Suppose a continuous nondecreasing modulus $\omega$ with $\omega(0)=0$ satisfies
$$
\|(\pi_t(a)-\pi_s(a))\xi\|
\le \omega(t-s)\,\|a\|\|\xi\|,\qquad s\le t,\quad \xi\in\mathcal H_s. \tag{1}
$$
For $\xi\in E_s$ the bound applies to any two times strictly after $s$. It makes the actions Cauchy as the times decrease to $s$, gives continuity at all later times, and identifies the boundary value for $\xi\in\mathcal H_s$. The bound can be proportional to $\sqrt{t-s}$, since the construction below never sums changes over the intervals of a refining grid.

## Extending the system action without jumps

Write $\pi_t^+(a)$ for the right limit on $E_t$ when $t<T$, and use $\pi_T$ at $T$. If $\xi\in E_t$, the limit is in $E_t$: for each $u>t$, the approximating vectors at sufficiently early cuts lie in the closed subspace $\mathcal H_u$. The limit defines a contractive unital representation. For example, in a product of two actions the intermediate vectors converge in norm to their right limits in $E_t$, and the approximating operators all have norm at most the norm of the system matrix. The adjoint identity passes to the limit in inner products. On $\mathcal H_t$ the representation is the original one. On $E_s$ with $s<t$ it is the continuous action of the criterion. In particular, $\pi_t^+(a)$ commutes on $E_t$ with $P(A)$ for $A\in\mathscr F_t$, by commutation at the later cuts and passage to the limit.

The projections onto $E_t$ are right-continuous in the strong operator topology, by their definition as decreasing intersections of closed subspaces. They can jump from the left. Put
$$
E_{t-}=\overline{\bigcup_{r<t}E_r},\qquad J_t=E_t\ominus E_{t-}
$$
with $E_{0-}=\{0\}$. These jump subspaces are mutually orthogonal. The representation $\pi_t^+$ preserves $E_{t-}$: for a vector already in $E_r$ at some $r<t$, take the limit of its actions at cuts increasing to $t$ from above $r$. Those vectors belong to $E_{t-}$, and the criterion puts the limiting vector there. The same holds for the adjoint, so $J_t$ reduces $\pi_t^+$.

Use one fixed auxiliary copy of $\mathbb C^d$. The following decomposition defines a unital representation $R_t$ on $\mathcal H\otimes\mathbb C^d$ at each time.

- On $E_t\otimes\mathbb C^d$ use $\pi_t^+(a)\otimes I$.
- On each as-yet-unreached jump subspace $J_r\otimes\mathbb C^d$, $r>t$, already use $\pi_r^+(a)|_{J_r}\otimes I$.
- On the orthogonal complement of those subspaces use $I\otimes a$.

For $A\in\mathscr F_t$, the projection $P(A)$ reduces $E_t$ and every later jump subspace. For $J_r$ with $r>t$, this follows because $P(A)$ reduces all $E_u$ for $u\ge t$, including both $E_r$ and $E_{r-}$. Its restriction commutes with the action on these subspaces. Thus $R_t$ commutes with $P(A)\otimes I$.

To check right continuity at $t$, on $E_t$ use the history criterion. On $E_t^\perp$, the component entering $E_u$ between $t$ and $u$ goes to zero in norm as $u\downarrow t$. Both representations have norm at most $\|a\|$ and preserve $E_u^\perp$, where they agree: later jump actions have already been assigned, and the rest uses the same auxiliary action. For left continuity, first use earlier reachable vectors, then density in $E_{t-}$. On $J_t$ the action agrees with its value at $t$ because it was assigned in advance. On $E_t^\perp$ it also agrees as the time increases to $t$. This proves strong continuity on the full amplified space even at jumps of the past subspaces.

A strongly continuous Schrödinger implementation follows explicitly. Add a second copy of $\mathbb C^d$ for the fixed system port, and write $e_{ij}$ for the matrix units of $M_d$. The swap
$$
S_t=\sum_{i,j}R_t(e_{ij})\otimes e_{ji}
$$
is a self-adjoint unitary and satisfies $S_t(I\otimes a)S_t=R_t(a)\otimes I$, as can be checked on matrix units. It is strongly continuous by its finite sum. Use $S_tS_s^*$ for the propagator, starting with the empty-history vector and the fixed auxiliary vectors in the frame given by $S_0$. Chronological histories stay in the original reachable subspaces with auxiliaries untouched in Heisenberg coordinates, so the exact joint kernels agree. The original countably additive record measure is retained. Every projection for an already born record event commutes with all later system actions, so inserting and forgetting such a read preserves the controlled experiment. Finite reference systems and feedback give the same statistics by polarization and branchwise composition, as in the delayed reconstruction.

## Controls

**Continuity through a sudden increase in reachable memory.** For system and memory qubits initialized in $|00\rangle$, take $U_t=\exp[-i\theta(t)Z_S\otimes Y_E]$, where $\theta=0$ up to an interior time $t_0$ and $0<\theta(t)<\pi/4$ immediately thereafter, continuously. Before and at $t_0$ every history vector has the memory in $|0\rangle_E$. At any nearby $s>t_0$, insert $X_S$ after a system preparation at or before $t_0$. In Heisenberg coordinates the $X_S$ insertion maps each $|z,0\rangle$ to $|1-z\rangle$ tensored with $\cos(2\theta(s))|0\rangle$ plus a nonzero signed multiple of $|1\rangle$. Combining with earlier histories spans both memory basis states for each system basis vector. Thus $E_{t_0}$ contains the full two-qubit space, and $E_{t_0-}$ contains only the earlier memory sector. The memory activation gives a jump of the past subspace in a strongly continuous process. Assigning the action on $J_{t_0}$ before it is first reachable accounts for this case.

**A square-root example with a readable Brownian record.** On $\mathbb C^2\otimes L^2(\Omega,\mathbb P)$ for a standard Brownian path $B$ and $\gamma>0$, take the multiplication unitaries $U_t=\exp[i\sqrt{\gamma/2}\,Z_S B_t]$. Path continuity and dominated convergence give strong continuity. Record projections are multiplication by path events, with events through $t$ available at $t$. They commute with the unitaries and the system port. For fixed controls ignoring the record, independent increments give the interval dephasing factor $e^{-\gamma(t-s)}$. Born record events can also be used in later controls.

All earlier history vectors through $s$ are measurable with respect to the Brownian history through $s$. In the $Z$ basis the action difference for a system matrix $a$ has only off-diagonal terms, each with a phase difference of conditional mean squared modulus $2(1-e^{-\gamma(t-s)})$. Independence of the increment gives
$$
\|(\pi_t(a)-\pi_s(a))\xi\|^2
\le 2(1-e^{-\gamma(t-s)})\|a\|^2\|\xi\|^2 .
$$
For $a=X_S$ this is equality. This yields the uniform square-root modulus in (1), and the same witness rules out an integrable Hamiltonian norm by summing the lower bound along a partition. Thus exact readability and strong continuity both survive in this model.

**Strong continuity without a uniform modulus.** Choose a positive integer $\Lambda$ with law $\Pr(\Lambda=k)=2^{-k}$, make it readable at time zero, and take $U_t=\exp(i\Lambda Z_S t)$ on the corresponding direct sum of qubit spaces. Dominated convergence on square-summable vectors gives strong continuity, and the label projections commute with every system test. For the normalized initial history vector $\xi_k$ on the event $\Lambda=k$,
$
\|(\pi_h(X_S)-\pi_0(X_S))\xi_k\|=2|\sin(kh)|.
$
At $h=\pi/(2k)$ this is two as $h\to0$. The criterion still holds pointwise. Any exact norm-continuous dilation would give a uniform bound on all the $\xi_k$, so these data admit strong continuity and exclude norm continuity. Here the multiplication Hamiltonian is self-adjoint on its natural square-integrability domain.

## Scope for Claim 1

The additional premise for strong continuity is continuity of the system action on the accumulated marked history spaces, with the endpoint agreement in the criterion. A two-time modulus is sufficient, including a diffusive one. The result applies to exact finite-intervention data on the supplied continuum. An explicit field Hamiltonian, a common domain for an unbounded generator, and existence of a Tilloy–Wiseman guidance flow require further information.

The underlying history-space method is from quantum stochastic process reconstruction. [Accardi, Frigerio and Lewis](https://doi.org/10.2977/PRIMS/1195184017) and [Belavkin](https://arxiv.org/abs/math/0512410) treat reconstruction of quantum correlation kernels and aspects of regularity. [Bouten, van Handel and James](https://arxiv.org/abs/math/0601741) give continuous output nondemolition models. The construction here uses the marked data at the declared selector birth times and explicitly extends past subspace actions on one fixed system port. No priority claim is made.
