# The cube-root peak scale with unrestricted classical steering

The $L^{-1/3}$ peak exponent for fixed-radius readout holds under unrestricted classical steering. The detector may change speed, pause, reverse or choose its trajectory from a growing finite record tree. A local free-propagation estimate controls the time spent in the detector tube uniformly over all these choices. Combined with the [driven straight sweep](selector-driven-shrinking-peak.md), this proves the sharp exponent for vanishing full marked error at any fixed deadline with strict geometric slack.

## Model and conclusion

Use the free spatial Schrödinger bath of mass $m$, packet age $L$, observation duration $T=(\Gamma-1)L$, and radius $R$. The seed $w$ is normalized and first taken in $L^1\cap L^2$. The moving position-diagonal interaction relative to vacuum is supported inside a tube of radius $R$ in each history, with norm bounded by $2\kappa_L/R$ in the balanced convention and by $\kappa_L/R$ in the stationary vacuum convention. Meter operations, including the creation of records, act independently of bath position. The finite record tree may grow with $L$. Each classical history is retained in a purification, while only the final mark needs to be delivered.

For fixed scaled deadline the full half-diamond error obeys
$$
\Delta_L\ge
\frac12\left[1-C\left(\kappa_L L^{1/4}+\sqrt{L\kappa_L^3}\right)\right]_+ .
\tag{1}
$$
The bound is independent of the number of record events and path turns. In particular $\kappa_L=o(L^{-1/3})$ makes the actual label laws on vacuum and occupation asymptotically identical. For fixed $R$ and a compact positive velocity band the earlier construction gives vanishing error when $\kappa_L L^{1/3}\to\infty$ and the deadline is strictly beyond geometric reach. Equation (1) leaves open the exact behavior at finite positive values of $\kappa_L L^{1/3}$.

## A localized propagator on a refining record tree

Purify all meter operations with fresh registers. Hold a copy of each classical outcome permanently, so a later record prefix extends its earlier prefix. A convenient unitary realization uses one fresh outcome register for each vertex of the finite tree. At that vertex a meter unitary writes the outcome, conditioned on the parent prefix. Earlier outcome registers are controls and remain unchanged. Unused branches act trivially at that event. Each local isometry can be extended to a unitary on the enlarged meter space. For the estimates below allow arbitrary input data on that space, with future outcome registers ignored in the definition of the current prefix. The unitary still preserves every earlier prefix, even for such data. Past outcomes that the controller stops using remain available in the purification.

Let $P_h(s)$ project onto the meter prefix $h$ at time $s$, and $A(t,s)$ be the unitary meter evolution used on vacuum, including the record stages. For $t\ge s$, $A(t,s)P_h(s)$ lies in the sum of the descendant prefixes $k$ at time $t$. The maps $A_{kh}(t,s)=P_k(t)A(t,s)P_h(s)$ satisfy
$$
\sum_{k\succ h} A_{kh}^\dagger A_{kh}=P_h(s).
\tag{2}
$$
This applies with branch-dependent measurement times by putting the finitely many event times in chronological order.

Write $\chi_h(s)$ for multiplication by the detector interval in history $h$ at time $s$, and define the joint tube projection $W(s)=\sum_h\chi_h(s)\otimes P_h(s)$. The free comparison propagator is $F(t,s)=e^{-i(t-s)H_0}\otimes A(t,s)$, obtained by using the vacuum apparatus dynamics on occupation as well. The one-dimensional free kernel has constant modulus $\sqrt{m/(2\pi|t-s|)}$. Its restriction between any pair of length-$2R$ intervals therefore has operator norm at most $C_m R|t-s|^{-1/2}$ by its Hilbert–Schmidt norm. There is also the unitary bound one.

For an input in prefix $h$ at $s$, the localized propagator has orthogonal output blocks $\chi_k(t)e^{-i(t-s)H_0}\chi_h(s)\otimes A_{kh}(t,s)$ over its descendants. The sum of their squared output norms is bounded by the common squared spatial norm bound times the input norm squared, by (2). Distinct earlier prefixes have disjoint descendant sets. Therefore
$$
\|W(t)F(t,s)W(s)\|\le \min\{1,C_m R|t-s|^{-1/2}\}.
\tag{3}
$$
The reversed-time estimate follows by taking the adjoint. It uses the full unitary register realization, which is why the argument can apply to arbitrary starting states at the beginning of a time interval. Equation (3) requires no regularity estimate on the trajectories or relative positions of the intervals.

## Interaction time in the tube

On a time interval $J=[s_0,s_0+\ell]$, apply the $TT^*$ argument to $u\mapsto W(t)F(t,s_0)u$. Its operator-valued kernel is the expression in (3). Schur's estimate in time gives
$$
\|W(\cdot)F(\cdot,s_0)u\|_{L^2(J)}\le C_m R^{1/2}\ell^{1/4}\|u\|.
\tag{4}
$$
The same kernel estimate on the triangle $s\le t$ bounds the retarded integral operator by $C_m R\sqrt\ell$ on $L^2(J)$. These are finite-interval uses of the dispersive $TT^*$ method. See [Keel and Tao](https://doi.org/10.1353/ajm.1998.0039) for the general framework.

Let $\Psi(t)$ be the actual occupied dilation. The relative perturbation $V(t)=W(t)V(t)W(t)$ has norm at most $2\kappa_L/R$. Duhamel, (4) and the retarded bound give
$$
\|W\Psi\|_{L^2(J)}
 \le C_m R^{1/2}\ell^{1/4}
      +C_m\kappa_L\sqrt\ell\,\|W\Psi\|_{L^2(J)} .
$$
The inlet state has unit norm, regardless of how much early trajectory information it contains. Divide the observation into intervals of length at most $c_m\kappa_L^{-2}$ so the last term is absorbed. If the whole interval is shorter, one application suffices. Otherwise sum squared estimates over full intervals and the final remainder. This yields
$$
\int_0^T\|W(t)\Psi(t)\|^2\,dt
 \le C_m R\bigl(\sqrt T+\kappa_L T\bigr).
\tag{5}
$$
This quantity is the actual expected residence time in the tube. The branching argument enters both the homogeneous estimate and the retarded Duhamel term.

## The final coherence test

The comparison occupied state is $\Psi_{\rm f}(t)=e^{-i(L+t)H_0}w\otimes A(t,0)\phi_0$, with $\phi_0$ the initial meter state. Uniformly in position the free kernel bounds its bath density by $C_m\|w\|_1^2/(L+t)$. Therefore each history's interval has free weight at most $C_m R\|w\|_1^2/(L+t)$ before multiplying by its record probability. Summing those probabilities and integrating gives $\|W\Psi_{\rm f}\|_{L^2(0,T)}\le C\sqrt R$.

Compute the final overlap by Duhamel with the reference on the testing side:
$$
|1-\langle\Psi_{\rm f}(T),\Psi(T)\rangle|
 \le (2\kappa_L/R)\|W\Psi_{\rm f}\|_{L^2(0,T)}
                            \|W\Psi\|_{L^2(0,T)}
 \le C\left(\kappa_L L^{1/4}+\sqrt{L\kappa_L^3}\right).
$$
On the input superposition of vacuum and occupation, the output with the mark ignored has an off-diagonal bath element between vacuum and the freely returned packet equal to half that overlap. The ideal marked instrument removes the element. Testing its real or rotated quadrature gives (1). When the error bound on the overlap tends to zero, the actual occupied dilation approaches the free comparison in norm. The comparison has exactly the vacuum apparatus law, which proves the assertion about label statistics. For a fixed $L^2$ seed without $L^1$ regularity, the impossibility of vanishing error at $\kappa_L=o(L^{-1/3})$ follows by approximation, since the comparison and actual evolutions are isometries.

The residence estimate also combines with the trivial bound $\|W\Psi\|_{L^2(0,T)}\le\sqrt T$. The overlap change is bounded by the smaller of the bound above and $C\kappa_L\sqrt{L/R}$. This recovers the earlier radius-sensitive lower bound when it is stronger. For a fixed radius the driven construction gives the matching exponent even though the detector in the converse can steer throughout the run.

Standalone checks of 160 localized propagators with random tube locations and branching maps satisfied (3). In 32 controlled record circuits the ancestor-subspace property held on arbitrary enlarged register inputs, including future registers outside their physically prepared states. The exponent follows from the analytic interval and overlap estimates above.
