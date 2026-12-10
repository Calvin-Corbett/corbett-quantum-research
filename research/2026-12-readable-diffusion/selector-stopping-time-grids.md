# Real and record-triggered interventions from dense reporting grids

The [strong-continuity criterion](strongly-continuous-selector-dilation.md) starts with marked intervention data at every real time. Here the data need only be supplied on a dense set. A uniform bound on moving one operation fills in real intervention times and also controls the error of rounding a finite sequence of record-triggered interventions. The construction uses one record space and allows unbounded persistent memory.

## Filling in the real times

Let $D\subset[0,T]$ be dense and contain $0,T$. On its finite grids assume the positive, compatible and causally dated marked data of the [delayed-record reconstruction](delayed-selector-dilation.md). Assume the record event measures are countably additive on a common path space. The record filtration $\mathscr F_t$ is the specified available prefix. At a real time outside $D$ its events must be available at each later time in $D$, as for ordinary observations of a path. Retain the supplied filtration at the grid times.

Let $\mathcal H$ be the marked history Hilbert space for $D$, $P$ its record projection-valued measure, and $\mathcal H_q,\pi_q$ the past spaces and operation representations on $D$. Suppose a continuous nondecreasing modulus $\omega$ with $\omega(0)=0$ gives
$$
\|(\pi_r(a)-\pi_q(a))\xi\|
\le\omega(r-q)\|a\|\|\xi\|,\qquad
q\le r,\quad q,r\in D,\quad \xi\in\mathcal H_q,\quad a\in M_d. \tag{1}
$$
This compares the same intervention at two grid times using the marked Gram data. The model need not specify a separate interval channel on a prepared memory state.

For real $t<T$ put $E_t=\bigcap_{q\in D,\ q>t}\mathcal H_q$ and set $E_T=\mathcal H_T$. For $\xi\in E_t$, the limit $\rho_t(a)\xi=\lim_{q\in D,\ q\downarrow t}\pi_q(a)\xi$ exists by (1). It belongs to $E_t$, and the limits give a unital representation there by passing products and adjoints to the limit on these vectors. At $T$ use $\rho_T=\pi_T$. At old grid times the limit agrees with $\pi_t$ on $\mathcal H_t$. For $A\in\mathscr F_t$, its record projection preserves $E_t$ and commutes with $\rho_t$. Applying (1) before the two limits yields
$$
\|(\rho_t(a)-\rho_s(a))\xi\|
\le\omega(t-s)\|a\|\|\xi\|,\qquad \xi\in E_s,\ s\le t. \tag{2}
$$
The spaces $E_t$ are right-continuous as projections. To pass to a fixed system–memory space, use the extension from the strong-continuity note: whenever $E_t$ gains a jump subspace, assign its limiting representation there at all earlier times, and use the auxiliary system action on the remaining complement. Bound (2) gives the continuity on the earlier spaces needed in that argument. This gives full strongly continuous system representations, preserves commutation with the born record projections and hence gives strongly continuous unitary propagators by the swap construction. All chronological vectors stay in $E_t$ at their respective cuts, so (2) controls the part of the representation actually used by histories.

The new real-time joint data are unique among strongly continuous dilations of the same marked grid data with the specified record: move each real intervention to nearby grid times in its declared order. In any such dilation, the finite products of the Heisenberg operations converge strongly. The record projection of a fixed reported event is the same throughout, so every joint probability converges to the same limit. When several interventions share a cut, keep their declared order in the approximation.

## Stopping times and the timing error

Let $\tau$ be a stopping time for the commuting record filtration, taking values in $[0,T]$. Choose nested finite grids $G_n\subset D$ containing $0,T$, with mesh $h_n\to0$. Let $\tau_n$ be the first grid time at or after $\tau$. At a simple grid-valued stop $\sigma$, define the available space by
$$
\mathcal E_\sigma=\{\xi: P(\sigma=q)\xi\in E_q\ \text{for every value }q\}.
$$
A record event at a grid cut preserves the corresponding $E_q$, so this is a closed orthogonal sum. Define $\mathcal E_\tau=\bigcap_n\mathcal E_{\tau_n}$. The spaces increase as a stop is moved later: when $\sigma\le\tau$ are simple, refine their joint values and use $E_q\subseteq E_r$ for $q\le r$ and measurability of the later stop event at $r$. Applying this on common grids gives the claim for general stops. The intersection is independent of the nested grids. In fact, for any simple stop $\sigma\ge\tau$ and $\xi$ in the intersection, projecting onto $\{\sigma=r\}$ gives a vector in $E_{\min(r+h_n,T)}$ by splitting across the values of $\tau_n$. Right continuity puts it in $E_r$. This proves membership for any other ceiling sequence.

Write $\widetilde\rho_q(a)$ for the full system action extending the one on $E_q$. At a simple stop the action on the common space is
$$
a[\sigma]=\sum_q P(\sigma=q)\widetilde\rho_q(a).
$$
Each summand acts within its projection block because the event is available at $q$. Hence this is a unital representation, with norm at most $\|a\|$, and it preserves $\mathcal E_\sigma$. For $m\ge n$, $\tau_n$ is a fixed function of $\tau_m$ on the nested grids. On each finer stop event $\{\tau_m=q\}$ both operators can be compared by (2), with the vector projected onto that event in $E_q$. The stop event is already available at the earlier of the two cuts. Orthogonality of the events gives
$$
\|(a[\tau_n]-a[\tau_m])\xi\|
\le \omega(h_n)\|a\|\|\xi\|,\qquad \xi\in\mathcal E_\tau. \tag{3}
$$
The limit defines a unital representation on $\mathcal E_\tau$. Each finite approximation on a sufficiently fine grid preserves the space for any coarser stop, so the limit preserves the intersection. It commutes with stopped record events $A$ for which $A\cap\{\tau\le t\}\in\mathscr F_t$ at every $t$. Indeed their restrictions to the simple stop blocks are available at those grid cuts. The limit and (3) are independent of the grids, using common refinements and the grid-independence of $\mathcal E_\tau$. In particular a later operation can start on the state left by an earlier stop without imposing a finite memory or a Markov restart law.

For a finite instrument at a stopped time, include all its Kraus outcomes in one isometry $V$ and then read or discard the outcome register. This covers arbitrary finite quantum reference systems as well. To see the uniform constant, expand $V=\sum_{j=1}^{d^2}W_j\otimes B_j$ in a basis of system Weyl unitaries orthonormal for normalized trace. Since $V^*V=I$, the normalized system partial trace gives $\sum_jB_j^*B_j=I$. In the stopped comparison each Weyl difference has norm at most $\omega(h_n)$ on the relevant earlier space. The row of these $d^2$ differences has norm at most $d\,\omega(h_n)$, while the coefficient column has norm one. Thus the isometry difference on the earlier vectors has norm at most $d\,\omega(h_n)$, independently of the reference dimension and number of Kraus operators. A stopped choice among finitely many instruments obeys the same bound by splitting the earlier vector according to the stopped choice events, which commute with its operation.

Now use any finite adaptive strategy with at most $N$ interventions, at nondecreasing stopping times on each earlier quantum-outcome branch. Its later controls can use earlier outcomes and the record available at their respective stopping times. Pad shorter branches by identities if needed. Each exact prefix vector is available at the next exact stop by the inclusion of stopped spaces. Round all stops to the same grid, keeping their order and evaluating the same decision rules on the intended prefixes of the emitted record in each experiment. The rounded operations are defined on the full space. Telescope by comparing each pair of stage isometries on the exact prefix and letting the rounded suffix act on the difference. The joint vector error is at most $dN\omega(h_n)$. After reading the outcome registers and the record, and taking the terminal system with its reference, the trace distance of the resulting classical–quantum objects is bounded by
$$
\min\{1,\ dN\omega(h_n)\}, \tag{4}
$$
where trace distance uses the factor $1/2$. The bound controls every measurable record event, including a test of the full waveform combined with a final quantum measurement. It is a timing bound with the same policy, evaluated on its intended record prefixes.

## Implementing a fixed policy with finitely many samples

At the rounded times the policy above may use an entire available prefix. Suppose at each $q\in D$ the record prefix sigma-algebra is generated by a countable set of samples available by $q$. On a fixed finite execution grid, the rounded policy is a finite tree of decisions when the instrument menus and outcome sets are finite. Each decision is measurable at its grid clock time, including whether to intervene at that cut.

For a fixed initial experiment, a decision node $\nu$ has an unnormalized prefix vector $\xi_\nu$. Its record weight is $\mu_\nu(A)=\|P(A)\xi_\nu\|^2$. Any finite partition of its prefix into decision events can be approximated by a partition using finitely many available samples, with arbitrarily small mismatch weight $\epsilon_\nu$ under $\mu_\nu$. This follows by approximation in measure in the increasing sigma-algebras generated by finite samples. On that node's prefix vector, the two controlled isometries agree outside the mismatch event and the norm difference is at most $2\sqrt{\epsilon_\nu}$. Replacing decisions in sequence and using exact prefixes and the approximating suffix gives a total additional trace-distance error at most $2\sum_\nu\sqrt{\epsilon_\nu}$. Thus a fixed finite policy has finite-sample implementations approaching its continuum joint data. The approximation of decision events is specific to the policy and input experiment. The timing modulus alone supplies no rate for how many samples those events require.

## A Brownian control with a sharp timing scale

Take the Brownian dephasing model from the strong-continuity note, with $U_t=\exp(i\sqrt{\gamma/2}\,Z_S B_t)$, readable path $B$, and $\gamma>0$. Start in the positive $X$ eigenstate. Apply $X$ once, at either $s$ or $s+h$, and retain the full record through a common terminal time. Conditional on that record the two final states are pure, with inner-product modulus $|\cos(\sqrt{2\gamma}(B_{s+h}-B_s))|$. Their trace distance, integrated over the common record law, is exactly
$$
\mathbb E\big|\sin(\sqrt{2\gamma h}\,G)\big|
=2\sqrt{\gamma h/\pi}+o(\sqrt h),\qquad G\sim N(0,1).
$$
The terminal measurement may depend on the retained path to attain the joint distance. The final reduced system states are identical when the record is forgotten, since the dephasing channels on both sides of the pulse commute with the $X$ operation. The square-root exponent in (4) is therefore visible in the joint record test and is sharp over this class, already for one intervention.

There is also a simple timing control with a birth event. Reveal an independent fair bit at a real time $r$ and apply $X$ to an idle qubit initially in $|0\rangle$ iff the bit is one. Terminal $Z$ readout agrees with the bit with certainty. A single pulse decision made strictly before $r$ from the earlier record can agree with it only with probability $1/2$. Right rounding delays the pulse while keeping the decision available. This is why the construction rounds intervention times forward and uses the record history at the intended cut.

## Scope

The result needs compatible dense-grid data, a common countably additive record, and the uniform two-time history bound. It allows record-dependent and outcome-dependent timing for finitely many interventions, including in a process with unbounded memory. Accumulating controls and the existence of a specified interacting-field Hamiltonian or guidance law require separate arguments.

For general extension of quantum intervention data see [Milz et al.](https://doi.org/10.22331/q-2020-04-20-255). For stopping adapted processes in quantum stochastic calculus see [Belton](https://arxiv.org/abs/1311.4871) and [Belton and Sinha](https://arxiv.org/abs/1303.5545). Here the stops are driven by a commuting record and the estimate follows from the marked intervention data themselves. The [earlier interval-kernel construction](continuum-memory-rank.md#17-extending-the-coherent-instrument-to-real-intervention-times) uses explicit finite-memory interval maps and treats random restarts in that setting. The criterion here requires no finite persistent memory or interval reset map. No priority claim is made.
