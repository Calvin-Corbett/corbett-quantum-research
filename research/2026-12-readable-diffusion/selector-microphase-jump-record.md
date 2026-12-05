# Which continuum jump record does the reader see?

[PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11) asks what survives when selector records are observed in continuous time. Here the record is the initial configuration and the sequence of directed jumps of a finite configuration quantum selector. There are two physical inputs to the limit. The signed current controls changes of the Born probabilities. The positive and negative parts control actual traffic along each edge, and the time resolution of the reader determines whether the phase of this traffic remains visible.

The rapidly reversed two-level drive of [the earlier counterexample](continuum-memory-rank.md#82-unitary-convergence-does-not-force-bell-jump-path-convergence) makes these two inputs separate. On an interval of length $T$, its averaged record has jumps at rate $\omega$. Recording exact timestamps leaves a total-variation gap of $1-e^{-\omega T/2}$ from that averaged record. Reporting one bin per drive period makes the gap tend to zero. The averaged record itself stays a distance $1-e^{-\omega T}$ from the zero-Hamiltonian selector.

## 1. The record with drive phase

Let the states form a finite set and let $P_h$ be the jump law on $[0,T]$, with initial law $p_h$ and off-diagonal rates
$$
q^h_{ij}(t)=a_{ij}(t,\{t/h\})+e^h_{ij}(t).
$$
Here $h$ is the drive period, $\{u\}$ denotes fractional part, and the nonnegative $a_{ij}$ are bounded, periodic and measurable in the second variable, and uniformly Lipschitz in $t$. Assume $q^h$ is nonnegative, $\epsilon_h=\sum_{i\ne j}\|e^h_{ij}\|_{L^1(0,T)}\to0$, and $p_h\to p$ in total variation. Let $Q$ have initial law $p$ and rates $\bar a_{ij}(t)=\int_0^1a_{ij}(t,\theta)\,d\theta$.

Define a marked version $Q^a$ of $Q$. At a jump $i\to j$ at time $t$ it assigns a mark with density
$$
g_{ij}(t,\theta)=\frac{a_{ij}(t,\theta)}{\bar a_{ij}(t)}.
$$
Assign marks independently conditional on the path. Values where $\bar a_{ij}(t)=0$ are immaterial. Also define $Q^u$ by using independent uniform marks. In the records below keep the initial state, jump directions, and their order, even when two jumps fall in the same bin. Write $C_h$ for rounding each time down to its period index, and $B_h$ for encoding an exact time $t$ as $(\lfloor t/h\rfloor,\{t/h\})$. When applying $C_h$ to a marked path keep the marks. Then
$$
d_{\rm TV}(B_hP_h,C_hQ^a)=O(h+\epsilon_h+d_{\rm TV}(p_h,p)),
\qquad
d_{\rm TV}(B_hQ,C_hQ^u)=O(h).
$$
The constants depend on the rate bounds, slow-time Lipschitz bounds, horizon and state set. The result also holds for piecewise uniformly Lipschitz profiles with finitely many fixed break times.

Here is a cell proof. First remove $e^h$ by coupling common jumps while the two chains agree. The probability of disagreement is at most $\epsilon_h$. This bound also works for integrable errors that lack a uniform pointwise bound. For either remaining law the probability of two or more jumps in a period is $O(h^2)$, by domination by a Poisson process at the maximum exit rate. Starting at $i$, the exact density in $\theta$ for precisely one jump $i\to j$ in the cell starting at $s$ is $h a_{ij}(s,\theta)+O(h^2)$ in $L^1(d\theta)$. Survival before and after the jump changes this density by a relative $O(h)$, and replacing slow time by $s$ costs $O(h^2)$. For $Q^a$ the joint density in true time and mark is $a_{ij}(t,\theta)$ times the same type of survival factors, giving the same cell formula after integration in $t$. The no-jump probabilities agree to $O(h^2)$ by normalization. The comparison between $B_hQ$ and $C_hQ^u$ uses the constant-in-mark profile $\bar a_{ij}$. Couple the successive cell kernels while the records agree. Summing the errors over full cells costs $O(h)$, and the probability of an event in the final incomplete cell or a cell containing a break is $O(h)$.

The unrounded path distance consequently has the limit
$$
\lim_{h\to0}d_{\rm TV}(P_h,Q)
=\frac12\mathbb E_Q\!\left[
\int_{[0,1]^{N}}\left|\prod_{\ell=1}^{N}g_{i_\ell j_\ell}(t_\ell,\theta_\ell)-1\right|\,d^N\theta
\right].
\tag{1}
$$
Here $N$ is the number of jumps and the integrand is zero for $N=0$. The encoding $B_h$ is one-to-one. Rounding the true times of $Q^a$ and $Q^u$ can change their mutual TV by at most $O(h)$. To see this, reconstruct times using uniform draws inside each cell, sorted in jump order when there is more than one. For zero or one jump, the same cell estimate applies before and after reconstruction. For one jump the joint density of actual time and mark differs in $L^1$ by $O(h^2)$ from the density frozen at the left edge of the cell. Events with multiple jumps in any cell cost $O(h)$ in total. Thus both marked laws are recovered within $O(h)$ by the same statistical map. Equation (1) follows by conditioning the two marked laws on their common path law.

With full support of $p$, the right side of (1) vanishes exactly when $a_{ij}(t,\cdot)=\bar a_{ij}(t)$ almost everywhere for every edge. For necessity it suffices to consider paths with exactly one jump from $i$ to $j$. Their timestamp density is strictly positive wherever $\bar a_{ij}(t)>0$, since the probability to start at $i$ and the two survival factors are positive. Thus exact observation can detect even rate modulation that keeps the direction of each current fixed.

## 2. Time bins and a necessary and sufficient condition

Let the reported timestamps be bin indices in a deterministic partition of $[0,T]$, with maximum width $\delta_h\to0$. The bins can depend on $h$. Set
$$
R_h=\sum_{I}\sum_{i\ne j}
\left|\int_I\left[a_{ij}(t,\{t/h\})-\bar a_{ij}(t)\right]\,dt\right|.
$$
The distance between the two laws of the binned record is
$$
O\big(R_h+\delta_h+\epsilon_h+d_{\rm TV}(p_h,p)\big).
\tag{2}
$$
If $p$ has full support, convergence of the binned record in total variation is equivalent to $R_h\to0$.

For sufficiency, compare single-jump probabilities in a bin $I$, starting at a given state. By the survival estimate they equal the integrated edge rates to $O(|I|^2)$. The total error for bins with multiple jumps and for those survival approximations is $O(\sum_I|I|^2)=O(T\delta_h)$. Couple the bins as before.

For necessity, replace $P_h$ by the chain with $e^h=0$ using the coupling. These rates and the rates of $Q$ are now uniformly bounded. Convergence of the binned laws in total variation implies convergence of their arrays of expected bin-edge counts in $\ell^1$, since the sum of the counts is uniformly integrable by Poisson domination. The occupations of this chain converge uniformly to those of $Q$: use the period coupling without marks up to any $t\le T$, with error $O(h+d_{\rm TV}(p_h,p))$. An expected bin-edge count is the integral of the product of the source occupation and the edge rate. Replace the source occupation of $P_h$ by that of $Q$, then freeze the occupation of $Q$ at the left edge of each bin. The total error is $O(h+\delta_h+d_{\rm TV}(p_h,p))$ because the rates are bounded and the occupations of $Q$ are Lipschitz. The difference of the expected counts now gives each term of $R_h$ times the corresponding frozen occupation. All these occupations are uniformly bounded below by $\min_i p_i$ times the probability of no jump at the maximum exit rate up to $T$. This yields necessity.

For equal-width bins of width $b_h$ with $b_h\to0$ and $h/b_h\to0$, $R_h=O(h/b_h+h)$. Within any bin, split into complete cycles and at most two edge pieces. Freezing the slow time within each cycle makes the centered rate integral zero, and the summed freezing error is $O(h)$. Each edge piece costs $O(h)$. If the full bin width is an integer multiple of $h$, the cancellation works at any fixed alignment and only incomplete endpoint bins contribute an edge error. In particular, one-period bins suffice. Reporting a completed bin's jump list at its right endpoint is a causal version of this reader with latency at most $\delta_h$.

## 3. Quantum current, extra traffic, and a two-level drive

Use the minimal jump prescription of [Dürr, Goldstein, Tumulka and Zanghì](https://arxiv.org/abs/quant-ph/0303056). In a finite orthonormal configuration basis its signed source-to-destination current is $J_{ij}=(2/\hbar)\operatorname{Im}(\bar\psi_j H_{ji}\psi_i)$ and its rate is $[J_{ij}]_+/p_i$ with $p_i=|\psi_i|^2$. Assume occupations converge uniformly to strictly positive $p_i(t)$ and the currents have a bounded periodic profile $J_{ij}(t,\theta)=-J_{ji}(t,\theta)$ with summed $L^1$ error tending to zero. Take the profile to be uniformly Lipschitz in slow time. The limiting occupations are Lipschitz by the Born continuity equation, the bounded profile and the vanishing $L^1$ errors. Under a uniform lower bound for the limiting occupations the rates fit §1 with $a_{ij}=[J_{ij}]_+/p_i$.

Suppose the target quantum selector is minimal for the slow signed current $\bar J$ and limiting Born probabilities $p_i(t)$. An averaged coarse record contains an additional flux in each direction of an edge of size
$$
D_{ij}(t)=\overline{[J_{ij}]_+}(t)-[\bar J_{ij}(t)]_+
=\frac{\overline{|J_{ij}|}(t)-|\bar J_{ij}(t)|}{2}.
\tag{3}
$$
The same $D_{ij}$ is added to the reverse flux, so it drops out of the Born continuity equation. Dividing by the source occupation gives the extra jump rate. For period bins the limiting record is minimal for $\bar J$ exactly when $D_{ij}=0$ almost everywhere on every edge. This is the condition that the fast current has a single sign almost everywhere in phase at each such slow time. The binned limit has the averaged path law by §2, and rates of a finite jump path law with positive occupations are determined almost everywhere by expected directed counts and occupations. For exact timestamps, reproduction of the minimal slow selector further requires phase-independent rates by (1). These statements concern convergence of a proposed selector law at a specified resolution. Building a quantum detector that reads these jumps passively would require an instrument.

For a concrete drive set $\hbar=1$, use $\psi(0)=(|0\rangle+|1\rangle)/\sqrt2$, and take
$$
H_h(t)=\omega\,(-1)^{\lfloor 2t/h\rfloor}\sigma_y.
$$
All Hamiltonians commute and $U_h(t)=\exp(-i\omega h G(\{t/h\})\sigma_y)$, where $G(\theta)=\min(\theta,1-\theta)$ on $[0,1]$. Hence $U_h$ converges uniformly to the identity. The state components are $\cos(\pi/4+\omega hG)$ and $\sin(\pi/4+\omega hG)$. To leading order the rate $0\to1$ is $2\omega$ on the first half and zero on the second. The reverse rate is zero on the first and $2\omega$ on the second. The errors are uniformly $O(h)$ by the explicit tangent and cotangent expressions. The averaged slow rates are both $\omega$, even though $\bar J=0$.

In (1) the product of mark densities is $2^N$ if every jump is in its allowed half and zero otherwise. Under uniform independent marks the matching probability is $2^{-N}$, so the conditional TV is $1-2^{-N}$. The number of jumps under $Q$ is Poisson with mean $\omega T$, giving $1-e^{-\omega T/2}$. Half-period bins aligned with the drive resolve exactly the allowed-half test and attain the same limiting TV. Under $C_h$ the event of at least one jump still distinguishes the averaged record from the static zero-Hamiltonian selector, with probability tending to $1-e^{-\omega T}$.

For the alternating example with bin edges starting at zero and fixed ratio $b_h/h=c>0$, the criterion also determines the effect of a noninteger bin width. Apart from the final short bin, $R_h$ is $2\omega h$ times the sum of $|G(\{(k+1)c\})-G(\{kc\})|$. At an integer $c$ each term vanishes. At a noninteger rational $c$ the periodic orbit returns to phase zero and the first term from that phase is positive. For irrational $c$ the phases are equidistributed and the average is the integral of the same nonnegative continuous function of phase, positive since its value at zero is positive. Thus these fixed noninteger ratios retain a nonvanishing TV gap.

## 4. Numerical cross-check

For $\omega=0.8$ and $T=2$, I evaluated the exact support probability in the ideal alternating-rate model with an integer number of complete cycles. Under the averaged law, each half permits zero jumps, or one jump in its active direction. The two-state transfer matrix therefore multiplies by $e^{-\omega h/2}$ on the diagonal and has a single off-diagonal entry $(\omega h/2)e^{-\omega h/2}$ in the active direction. For the small periods in the table the likelihood ratio of the alternating law is at least one on that support. A path with $N\ge1$ allowed jumps has a factor $2^N$, and the survival ratio is bounded below by $e^{-\omega h(N+1)/2}$ by integrating the centered exit rate between jumps. For $N=0$ the ratio is one over complete periods. The half-period bin TV equals the exact timestamp TV for this ideal profile, because the support event is determined by those bin reports.

For the whole-period upper bound I summed the largest single-cycle count TV over cycles. With $\alpha=1-e^{-\omega h}$, the count distributions of the alternating law for starts $0$ and $1$ are $(1-\alpha,\alpha(1-\alpha),\alpha^2)$ and $(1-\alpha,\alpha,0)$ on counts $0,1,2$. Compare each with Poisson$(\omega h)$. The jump directions are fixed by the start and count.

| Drive periods in $[0,T]$ | Exact or half-period TV | Whole-period TV upper bound |
|---:|---:|---:|
| 10 | 0.550910040 | 0.115132048 |
| 40 | 0.550685991 | 0.031159331 |
| 160 | 0.550671971 | 0.007946866 |
| 640 | 0.550671094 | 0.001996670 |
| Limit | 0.550671036 | 0 |

At 1,600 periods the computed residues were $3.2$ at $c=1/2$, $0.64$ at $c=5/4$, approximately $0.54995$ at $c=\sqrt2$, and zero to floating-point precision at $c=1,2,8$. The analytic arguments give the limit and the bin criterion independently of these checks.
