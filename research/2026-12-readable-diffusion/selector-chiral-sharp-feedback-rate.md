# The sharp continuum rate for chiral counting and feedback

For the finite-width chiral source with exit-triggered quantum feedback, the exact timed counting instrument converges at a linear rate in the source width plus the detector's extra flight time. With $s$ prescribed control or intervention times, the worst-case rate is $\min\{1,(s+1)(\epsilon+d)\}$. The count-triggered switches carry no separate budget. A coherent version of the comparison has a square-root bound in vector norm.

This sharpens the [exit-feedback construction](selector-chiral-exit-count-feedback.md) for [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). The proof treats complete photon histories. The survival of time-consecutive contractions in a Markov limit is established in quantum Wong–Zakai theory. Here the coordinate supports quantify the exceptional weights in the exact count instrument, including noncommuting control changes driven by already released photons. [Gough, §5](https://arxiv.org/html/math-ph/0511046#S5), [Wiseman](https://journals.aps.org/pra/abstract/10.1103/PhysRevA.49.2133).

## 1. Statement and conventions

Use the vacuum, one-way, two-sided-detuning lead and the bounded finite-dimensional emitter of the [exit-feedback construction](selector-chiral-exit-count-feedback.md). Its real nonnegative source profile is $f_t(r)=\epsilon^{-1}g((t-r)/\epsilon)$ with $\int_0^1g=1$ and drive on $[0,T]$. There are $q$ count channels. Jump matrices and Hamiltonians are uniformly bounded and constant between updates. The detector reports the exact calibrated label $r$ at physical time $r+\delta$, where $\delta=\epsilon+d$ and $d\ge0$ is additional propagation past the source edge. Both the instrument at a count and the new coefficients may depend measurably on the exact time, channel and past outcomes. In addition to count-triggered updates, permit at most $s$ prescribed deterministic update times $\tau_j\in(0,T)$. The point comparison uses the same policies and prescribed times, applies count feedback at $r$, and has no-count drift $-iH_\gamma-\frac12\sum_a L_{a,\gamma}^\dagger L_{a,\gamma}$. After $T$ the finite source is off and any outstanding feedback gates are completed. Include the negative calibrated times of the finite output in the record, with the point output extended by zero there.

Let $\mathcal M_{\epsilon,d}$ and $\mathcal M_0$ send the input to the full count and feedback transcript and terminal emitter. For fixed $T>0$ and uniform coefficient bounds,
$$
 \|\mathcal M_{\epsilon,d}-\mathcal M_0\|_\diamond
 \le C_T\min\{1,(s+1)\delta\}.
\tag{1}
$$
The norm integrates the trace norm of the difference of the classical-quantum densities, maximized over normalized states with arbitrary input reference. In the coherent dilation described below, the terminal vector difference is bounded by $C_T\sqrt{\min\{1,(s+1)\delta\}}$. The count norm and the vector norm have different scalings because a record with a rare change of temporal order contributes its probability to (1) and its amplitude norm to the vector distance.

## 2. A count-resolved expansion on the full run

Use the ordered Fock representation, where the $n$-photon norm integrates over $r_1<\cdots<r_n$ with a sum over channel marks. Relative to the symmetric $n$-photon wavefunction, multiply by $\sqrt{n!}$ on the ordered simplex. Creation then sums over deletions of one coordinate and annihilation integrates over additions, with no particle-number prefactors. Represent the feedback gate by an isometry appending its discrete outcome and a purifying register, into common slots indexed by count order or prescribed gate index. Choices of subsequent operators are controlled by these outcomes and by already exited coordinates. For fixed real count labels, this gives amplitudes $\psi_\epsilon(\mathbf r,\mathbf a)$ in a common emitter/reference/register space. The actual output density is obtained by measuring the outcome slots and tracing unused registers in the rank-one density of this amplitude. The point amplitudes $\psi_0$ use the same isometries. The use of fixed labels in the Fock coordinates avoids treating the continuum of exact times as discrete orthogonal registers.

Expand the finite-width amplitude at a fixed ordered record of $n$ real photons. A term with $n+2p$ field insertions has one creation for each of the final photons and $p$ contractions. A contracted coordinate is created and then annihilated in the same channel within its source window. It cannot have been released to the detector and contributes no update, even if its lifetime overlaps the release of a different photon. Assign the $p$ contracted photons arbitrary labels $1,\ldots,p$ and integrate over their retarded coordinates $u_i$ and sum over their channels. For each real photon integrate its insertion time $v_j$. For each contracted one integrate its creation and annihilation times $v_i^-<v_i^+$. Sort all of those times and the feedback and prescribed updates to form the operator product. The weight, apart from the emitter operators with their signs, is the product of factors
$$
  f_{v_j}(r_j)dv_j,\qquad
  f_{v_i^-}(u_i)f_{v_i^+}(u_i)dv_i^-dv_i^+\,du_i .
\tag{2}
$$
All field insertion times are in $[0,T]$. Divide by $p!$ for the arbitrary labeling of identical integration slots for the contracted photons. To see the correspondence, iterate the configuration-space creation sums and annihilation integrals. Each annihilator chooses a previously created coordinate, and each final coordinate is assigned to one surviving creation. Sorting the assigned times gives the original time-ordered Dyson integral for that assignment. Distinct labels for the $p$ internal coordinates count each such history $p!$ times. No $n!$ factor occurs at fixed ordered real labels.

Take $B\ge1$ to bound each $L_a$. At fixed real and contracted labels the time integral of each real factor is at most $1$, and that of each contracted factor is at most $1/2$ by symmetry. With $D_\epsilon=[-\epsilon,T]$ and $\ell=T+\epsilon$, the norm of the fixed-record term summed over the contracted channel marks is at most
$$
 B^n\,\frac{A^p}{p!}\,\ell^p,\qquad A=qB^2/2 .
\tag{3}
$$
The feedback isometries and Hamiltonian segments have norm one. Thus the expansion is absolutely summable at almost every record, with bound $B^ne^{A\ell}$, and its recordwise bound is square integrable upon summing over $n$ and real channel labels. One can first expand with a fine release mesh, with operations diagonal in the exited coordinates and unchanged exact labels, as in the previous construction. The chronological products converge almost everywhere as the release mesh shrinks. A virtual coordinate cannot reach even its earliest release before its annihilation. Bound (3) gives domination both for the individual time integrals and for their sum in Fock norm.

The point amplitude has exactly the analogous expansion with real insertion and gate both at $r_j$, and with a contracted coordinate replaced by a drift insertion $-\frac12 L_{a,\gamma}^\dagger L_{a,\gamma}$ at $u_i$. This follows by expanding the no-count propagators in the ordered jump amplitude around their Hamiltonian part. Using unordered drift coordinates and dividing by $p!$ gives the same measure as (3). Put the point terms on $D_\epsilon$ by zero extension. In the scalar case with a constant jump $bI$ and no feedback, this normalization gives the expected coherent vacuum factor $\exp(-|b|^2\|\int_0^T f_tdt\|_2^2/2)$.

## 3. Overlap estimates

Assume $\delta$ is small at fixed $T$. Put
$$
 D_{\rm edge}=[-\epsilon,0)\cup[T-\delta,T]
          \cup\bigcup_{j=1}^s[\tau_j-\delta,\tau_j],
 \qquad |D_{\rm edge}|\le(s+2)\delta.
$$
Call a collection of labels separated when every real and contracted label avoids $D_{\rm edge}$ and every pair is more than $\delta$ apart. There the windows $[r,r+\delta]$ are disjoint and cross no prescribed updates. The finite source and the point model have the same ordered list of matrix factors and the same feedback and prescribed gates. In the point product consider each contracted drift as two consecutive factors at its label, with the integration weight $1/2$. Similarly put real creation before its gate at that same point label. The finite-width time integrals over each uncut real and contracted window have masses $1$ and $1/2$, respectively. All coefficients along the corresponding products agree because the sequence of released labels and outcome-controlled operations agrees. The only changes are the lengths of Hamiltonian segments between factors. Moving one endpoint by at most $\delta$ changes the sum of absolute duration differences by at most $2\delta$. The prescribed gate times are unchanged. A telescoping estimate gives an integrand error at most $C\delta(n+p)B^{n+2p}$ before the scalar time weights are integrated.

Now exclude bad records whose real labels alone hit $D_{\rm edge}$ or contain a pair within $\delta$. For a fixed remaining real record, the volume of bad contracted labels in $D_\epsilon^p$, for $p\ge1$, is bounded by
$$
 p\,\big[\,|D_{\rm edge}| + 2n\delta+(p-1)\delta\,\big]\,\ell^{p-1}.
\tag{4}
$$
This is the union bound over contracted labels hitting an edge strip, real–contracted overlaps and contracted–contracted overlaps. On this set bound each product by its norm instead of comparing orders. With (3), (4) and the estimate on separated labels, the amplitude bounds at each good real record are
$$
 \|\psi_\epsilon\|+\|\psi_0\|\le C_T B^n,
 \qquad
 \|\psi_\epsilon-\psi_0\|\le C_T B^n (s+n+1)\delta .
\tag{5}
$$
On bad real records the first bound still applies. The volume of the bad part of the real ordered simplex, for $n\ge1$, is at most
$$
 \frac{\big[n|D_{\rm edge}|+n(n-1)\delta\big]\ell^{n-1}}{n!}.
\tag{6}
$$
The factor $1/n!$ comes from symmetry before ordering. For the counting instrument use
$\||v\rangle\langle v|-|w\rangle\langle w|\|_1\le(\|v\|+\|w\|)\|v-w\|$ and contractivity of reading the output registers and forgetting unused ones. On good real records use (5) and integrate over the simplex of volume at most $\ell^n/n!$. On bad ones use the norm bound and (6). After summing the real channels and $n$, the resulting series are exponential series with polynomial factors in $n$. This gives $C_T(s+1)\delta$, uniformly in the reference and control policy. The norm difference between channels is at most two, proving (1). For the coherent comparison, integrate the squared amplitude error instead. The good part is $O_T((s+1)^2\delta^2)$ and the bad part is $O_T((s+1)\delta)$, giving the asserted vector bound using the trivial bound for large $(s+1)\delta$.

## 4. Sharpness and a noncommuting check

**No prescribed updates.** The [first-click shutoff test](selector-chiral-exit-count-feedback.md#4-the-photons-that-were-already-in-flight) has zero probability of a second point-model click. At finite width and distance it has probability $b^2(1-e^{-b^2T})(d+\epsilon c)+O_T(\delta^2)$, with $c=\int_0^1G(y)^2dy>0$ and $G$ the cumulative profile. This gives a lower bound linear in $\delta$ for (1) and of order $\sqrt\delta$ for the coherent comparison by projection onto records with two or more counts.

**Many prescribed updates.** Take $L=bI$ throughout and initialize a qubit in $|0\rangle$. Flip the qubit on the first click only. At each prescribed $\tau_j$ measure its bit, archive the result and reset to $|0\rangle$. This does not change the photon law. Use up to $s$ cuts such that the intervals $(\tau_j-\delta,\tau_j)$ are disjoint inside $[T/4,T/2]$, using order $\min\{s,T/\delta\}$ intervals when $\delta$ is sufficiently small. If the first label $r$ falls in one of them, the point trigger has already flipped the qubit at its associated cut, while the finite-width trigger is still in flight. The event that the first label belongs to such an interval and that cut reports bit zero has point probability zero. At finite width its probability is the first-click probability in those intervals. The interior coherent intensity is $b^2$ and the survival probability is bounded below by $e^{-b^2(T+\epsilon)}$. The resulting lower bound has order $\min\{1,s\delta\}$. For example, with $T=1$, $b=0.8$, $\delta=1/(8s)$, $\epsilon=\delta/2$ and cuts $1/4+2j\delta$, the exact first-click formula with polynomial profile $g(y)=30y^2(1-y)^2$ gives gap $0.06212,0.06256,0.06278,0.06289,0.06294$ for $s=4,8,16,32,64$. The sequence tends to $(e^{-0.16}-e^{-0.32})/2\simeq0.06300$. Together with the shutoff test this proves the worst-case order of (1).

**Noncommuting feedback at overlapping times.** Take jump matrices $\lambda\sigma_-$ in channel A and $\lambda Z$ in channel B, with an $X$ gate on an A click and initial $|1\rangle$. Consider the leading two-photon amplitude with an A label $r$ and a later B label $r+\epsilon u$, with both profiles fully inside the source horizon and $d=0$. The instantaneous point amplitude is $-\lambda^2|1\rangle$. The sign reverses precisely when the B creation falls between the A creation and the A feedback gate. The finite amplitude is $\lambda^2[2p(u)-1]|1\rangle$ to leading order, where $p(u)=\int_0^{1-u}g(y)G(u+y)dy$ for $0\le u\le1$ and is zero for $u\ge1$. Direct quadrature over both creation times agrees with the formula. The leading probability-density loss divided by $\lambda^4$ is $4p(u)(1-p(u))$. Integrating over ordered A-then-B labels in an interior interval of length $1/2$, the loss divided by $\lambda^4\epsilon$ is $0.31896,0.32674,0.33063,0.33258$ at widths $1/16,1/32,1/64,1/128$ for the same polynomial profile. It tends to $0.33453$. This calculation checks the finite-width ordering mechanism in the leading two-photon term.

The result concerns observed records of a one-way quantum source with the specified linear coupling and feedback. The control scale $\delta(s+1)$ quantifies when prescribed interventions and physical flight times can be combined into a single tested continuum limit. A [band-restricted detector construction](selector-positive-energy-exit-feedback.md) gives a positive-energy approximation with projected spatial couplings. An autonomous hidden selector and a strictly localized detector realization remain open.
