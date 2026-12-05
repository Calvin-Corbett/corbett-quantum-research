# Private clock records and the full outgoing count train

A private clock that resolves individual outgoing time tags makes a subsequent time-bin copy approximately passive, even for a receiver that coherently recombines the outgoing field. For the bounded chiral feedback source, the trace-distance cost is at most $C_T\min(1,\sigma/\Delta)$ for a private tag of width $\sigma$ and time bins of width $\Delta$. A single private pointer measuring the sum of two arrival times can leave a trace-distance cost of $1/2$ at every pointer width.

This addresses the continuum question from [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). The [previous delay calculation](selector-temporal-range-of-outgoing-readers.md) gives the single-particle disturbance bound and a matching witness. Here the outgoing field contains a whole count train, and the terminal receiver can hold the emitter, feedback registers and an input reference.

## 1. The condition on the private system

At the terminal time, let $S$ contain everything the future receiver can access and let $E$ be the inaccessible complement in a purification $|\Psi\rangle_{SE}$. Write $\rho=\operatorname{tr}_E|\Psi\rangle\langle\Psi|$. For a finite or countable resolution of identity by count projections $P_b$ on $S$, an ideal copy of the bin vector $b$, followed by ignoring the copy, applies the pinching $\mathcal D(\rho)=\sum_bP_b\rho P_b$. Define the disturbance $D=\frac12\|\rho-\mathcal D(\rho)\|_1$. This is the maximum difference in the probability of any future two-outcome test on $S$.

The subnormalized private states are $\omega_b=\operatorname{tr}_S[(P_b\otimes I)|\Psi\rangle\langle\Psi|(P_b\otimes I)]$. Let $p_*$ be the optimum probability of identifying $b$ by a measurement on $E$. Then, with root fidelity $F$,
$$
 p_*=\sup_{\tau=\mathcal D(\tau)}F(\rho,\tau)^2,\qquad
 1-p_*\le 2D-D^2,\qquad D\le 2\sqrt{1-p_*}.                 \tag{1}
$$
Thus a family of prepared states admits asymptotically passive count copies under complete access to $S$ exactly when its inaccessible system can distinguish the count vectors with error tending to zero. The interpretation depends on the physical split between accessible and inaccessible systems. For number-preserving receivers, apply the statement after resolving total number and retain that number in both descriptions.

To prove the identity, dilate any private measurement to an orthogonal register with outcome basis $|b\rangle$. Project the dilated $|\Psi\rangle$ onto the matching subspace $\sum_b P_b\otimes |b\rangle\langle b|$ with the identity on other systems. The squared norm of the projection is that measurement's success probability. The normalized matched vector purifies a block-diagonal state and has overlap equal to the square root of the success probability. Conversely, purify any block-diagonal $\tau$ with mutually orthogonal private flags for its blocks. By Uhlmann's theorem, choose a purification of $\rho$ on the same extended private space with overlap arbitrarily close to $F(\rho,\tau)$. The flagged purification of $\tau$ is entirely in the matching subspace, so a flag measurement on the purification of $\rho$ succeeds with probability at least the squared overlap. Pull that measurement back to $E$ by the purifying isometry. The two arguments give the equality. For the first inequality take $\tau=\mathcal D(\rho)$ and use $F(\rho,\tau)\ge 1-D$. For the second use the triangle inequality, contractivity under $\mathcal D$, and the upper trace-distance bound in terms of fidelity. The discrimination approach in the rank-one case is established in [Xiong and Wu](https://arxiv.org/abs/1801.06031). See also [Spehner and Orszag](https://arxiv.org/abs/1304.3334) for a related use of matched purifications and [Fuchs and van de Graaf](https://arxiv.org/abs/quant-ph/9712042) for the fidelity bounds.

Exact passivity corresponds to a perfect private record. If $D=0$, every cross-block matrix element of $\rho$ vanishes. These elements are inner products of the partial private vectors obtained by projecting $|\Psi\rangle$ against vectors in distinct $P_b S$. Their closed spans are the supports of $\omega_b$, which are therefore orthogonal. The square-root conversion in (1) can be necessary. In an equal two-branch superposition with pure private states of overlap $c$, one has $D=|c|/2$ and $1-p_*=(1-\sqrt{1-|c|^2})/2$.

The [uniform channel criterion](selector-uniform-private-count-decoder.md) extends this to one common private decoder across allowed inputs and their retained references.

## 2. A linear bound with a private tag for each arrival

Use the finite-width chiral reference with bounded emitter couplings, outgoing retarded coordinates in an interval $I$ of length $L$, a fixed finite channel alphabet and the lossless transfers from the [exit-pointer construction](selector-finite-resolution-exit-pointer.md). Retain the optical output, release slots and coherent feedback registers. Each guide translates its internal pointer by its known calibration offset before the pointer becomes private, so the physical stored coordinate is $q_i=r_i+Z_i$. Feedback and further writing can use $q_i$ as a control. The tag coordinates are conserved after writing and remain inaccessible to the terminal receiver. This physical calibration permits retaining coherent release slots in the receiver. The count being copied here is the time-bin occupation vector with channel summed out.

Use the unordered representation with measure $d^n\mathbf r/n!$, or equivalently the ordered Fock representation for the jointly symmetric wavefunction. The complete-history bound from [the chiral counting calculation](selector-chiral-sharp-feedback-rate.md), with the pointer factors from the exit-pointer construction, gives
$$
 \|\Psi_n(\mathbf r,\mathbf q,\mathbf j,\mathbf a)\|^2
 \le C_T B^{2n}\prod_i |w_{j_i}(r_i)|^2\,\nu_n(\mathbf q-\mathbf r).
                                                               \tag{2}
$$
Here $\mathbf j$ denotes the release slots and $\mathbf a$ the optical channel marks. The comparison is uniform in bounded measurable feedback because each fixed-report history has norm-one control isometries and each real insertion is uniformly bounded. The virtual pairs contribute an absolutely summable series bounded by an exponential in $L$. The coherent [stored-word controls](selector-stored-exit-clock-feedback.md) fit this argument when their operations act at fixed tag coordinates. Since $\sum_j|w_j(r)|^2=1$, summing the release slots costs no factor depending on the slot size. Absorb the finite channel factor into $B$. In the Gaussian construction $\nu_n$ is a product of centered Gaussian densities of variance $\sigma^2$. The estimate below permits any density in (2) with uniform marginal tails $\Pr(|Z_i|\ge d)\le K\exp(-c\,d^2/\sigma^2)$, independent of $i$ and $n$.

For a fixed $\mathbf q$, write $v_{\mathbf q}$ for the remaining, unnormalized $n$-particle vector. With identical particles this step can be done in the full labeled tensor product, separating the optical and private pointer factors. The physical jointly symmetric subspace embeds in that product. A number-preserving optical test that acts trivially on the private factors lifts to an exchange-symmetric test there. A trace-distance estimate on the larger optical space therefore bounds the physical tests without assigning distinguishable particle labels to the receiver. The count projection is itself permutation invariant.

Let $P(\mathbf q)$ project onto the optical count pattern obtained by binning all $q_i$. It obeys
$$
 \frac12\big\||v_{\mathbf q}\rangle\langle v_{\mathbf q}|
              -\mathcal D(|v_{\mathbf q}\rangle\langle v_{\mathbf q}|)\big\|_1
 \le 2\|v_{\mathbf q}\|\|(1-P(\mathbf q))v_{\mathbf q}\|.
                                                               \tag{3}
$$
Indeed $|P(\mathbf q)v_{\mathbf q}\rangle\langle P(\mathbf q)v_{\mathbf q}|$ is fixed by the pinching. Subtract it and apply contractivity and the outer-product norm bound. The private trace integrates (3) in $\mathbf q$.

Set
$$
 A_n(\mathbf q)=\int_{I^n}\nu_n(\mathbf q-\mathbf r)\,d^n\mathbf r,\qquad
 C_i(\mathbf q)=\int_{I^n}\mathbf 1_{\{b_\Delta(r_i)\ne b_\Delta(q_i)\}}
                        \nu_n(\mathbf q-\mathbf r)\,d^n\mathbf r .
$$
If the count patterns differ, at least one coordinate pair lies in different bins. Equation (2) bounds the two squared norms on the right of (3) by $C_T B^{2n}A_n/n!$ and $C_T B^{2n}\sum_i C_i/n!$, respectively. Write $I^+$ for $I$ extended by $L$ in each direction. On $(I^+)^n$, $A_n\le1$, and if $d(q_i)$ is the distance to the closest grid boundary, $C_i\le K\exp(-c\,d(q_i)^2/\sigma^2)$. For $0<\sigma\le\Delta\le L$, the integral of $\exp[-c\,d(y)^2/(2\sigma^2)]$ over $I^+$ is bounded by $C L\sigma/\Delta$. Each boundary contributes at most a constant times $\sigma$. Therefore
$$
 \int_{(I^+)^n}\sqrt{A_n\sum_i C_i}\,d^n\mathbf q
 \le C n(3L)^{n-1}L\,\sigma/\Delta .
$$
On the complement of $(I^+)^n$, bound the half trace norm directly by $\|v_{\mathbf q}\|^2$. There $\int A_n\,d^n\mathbf q\le L^n nK\exp(-cL^2/\sigma^2)$ by the union bound for the private tag errors. Multiplying these two estimates by their respective factors from (2)–(3) and summing the exponential series over $n$ gives
$$
 \frac12\|\rho_{\rm out}-\mathcal D(\rho_{\rm out})\|_1
 \le C_{T,L,B,K,c}\min(1,\sigma/\Delta) .                       \tag{4}
$$
Here the left-hand side is evaluated on the direct sum of total-number sectors, with the accessible emitter, reference and feedback registers included. The vacuum term vanishes, and the trivial bound by one covers $\sigma>\Delta$. In the bounded source with a fixed horizon that contains $I$, the constant can be chosen uniformly as the source narrows. The previous one-particle delay example gives a matching worst-case order. In a scalar source the one-particle sector has nonvanishing weight independent of $\sigma$ and can be selected by a number-preserving test.

The rate uses the localized error at each boundary before integrating the trace norm. It applies to a whole finite-time count train with no fixed particle-number cap. Correlations between tag errors are allowed under (2), even though the specified Hamiltonian pointer construction uses independent Gaussian tags. Equation (4) is a terminal optical comparison in the chiral reference with the stated private readout. Extending (4) to the physical dispersive guides requires control of their joint optical output in trace norm. The existing dispersive result controls the measured record and terminal emitter.

## 3. A perfectly resolved sum can leave a coherent count ambiguity

Take two separate outgoing channels, each carrying one particle. Let $f$ be a normalized smooth two-particle wavepacket supported in a small rectangle centered at $(\Delta/2,7\Delta/2)$. Let $Tf$ translate the first coordinate forward by $\Delta$ and the second backward by $\Delta$. In the two branches the occupied bin pairs are $(0,3)$ and $(1,2)$, respectively, with bins numbered from zero. Both branches carry the same distribution of the sum $r_1+r_2$.

Prepare $(f+Tf)/\sqrt2$ and couple one Gaussian pointer in succession to both coordinates, translating it by their sum. The translation operator is the product of the two position-controlled pointer translations. In each branch identify the same shape coordinates by undoing its optical shift. Because the shifts sum to zero, the joint wavefunction in this identification is the common shape–pointer vector tensored with the branch ket $|+\rangle$. Tracing out the pointer gives $\rho_f\otimes |+\rangle\langle+|$, where $\rho_f$ is the reduced shape state. A literal count copy makes the branch state $I/2$. The difference has half trace norm $1/2$ for every pointer width. A number-preserving receiver that reverses the time shifts conditionally on the branch and then measures in the interference basis attains it.

The record condition in (1) explains the failure. Each coarse count pattern prepares the same private pointer state, hence $p_*=1/2$. Resolving the sum arbitrarily finely leaves the relative-time degree of freedom available to distinguish the two instruments. This is the clock version of the coherent sectors that can survive a collective coupling. [Lidar, Chuang and Whaley](https://arxiv.org/abs/quant-ph/9807004).

## 4. Numerical checks

For branch centers $(0.125,0.875)$ and $(0.375,0.625)$, Gaussian quadrature of pointer overlaps and diagonalization of the reduced-state difference gave $D=0.5$ for the shared sum at each tested width. Separate tags gave $D=0.183940,0.104806,0.031088,0.000965$ at $\sigma=0.125,0.1,0.075,0.05$. Those values agree with $\frac12\exp[-0.25^2/(4\sigma^2)]$. This finite two-branch check uses the packet centers, while the equal-sum proof holds for the smooth wavepackets.

For one tag with latent coordinate in $[0,1]$ and 16 equal bins, quadrature of $\int\sqrt{A_1(q)C_1(q)}\,dq$ divided by $\sigma/\Delta$ gave $1.77489,1.77846,1.77846,1.77846$ at $\sigma/\Delta=1/8,1/16,1/32,1/64$. This checks the boundary integral used in the many-count proof. The theorem concerns the operational effect of reading a count vector from the prepared quantum state. A dynamical law selecting a single history is still open.
