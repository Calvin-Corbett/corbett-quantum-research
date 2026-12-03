# A continuum field reader with a bounded nonlinear interaction

Add a bounded nonlinear Hamiltonian to a bosonic field undergoing linear continuous measurement. The [spatial summability condition](selector-field-mode-summability.md) still determines whether a normal instrument exists on the original Fock space. If the probe strength has divergent total square sum, every finite-rank output test loses its weight, uniformly over input states, even with the Hamiltonian acting throughout the measurement. When the strength is summable and the Hamiltonian has a Lipschitz response to Weyl displacements, the signed switched readout still converges with $O(\sqrt h)$ error.

This addresses the interacting case of [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11) for bounded deterministic Hamiltonian perturbations of linear field monitoring. The field and homodyne representation is the usual one. The Gaussian channels obtained on discarding linear records are random displacement channels. See [Bouten, van Handel and James](https://arxiv.org/abs/math/0601741) and [Holevo and Werner](https://arxiv.org/abs/quant-ph/9912067).

## 1. Adding the interaction to a normal instrument

Use the notation $W(z)=e^{-i\Phi(z)}$ for system Weyl displacement over the complex one-particle space. Work in the interaction picture of any fixed, unitarily implemented quadratic dynamics. The deterministic linear probe coefficients are $f_j(t)$. Each $f_j$ is square-integrable on $[0,T]$, so every finite probe cutoff is defined on the entire horizon. Put
$$
A_{s,t}=\int_s^t\sum_j\|f_j(u)\|^2\,du.
$$
Let $H(t)$ be a strongly measurable bounded self-adjoint system operator at almost every $t$, with $\int_0^T\|H(t)\|\,dt<\infty$. The same $H(t)$ acts at every probe cutoff. It can be nonquadratic and couple distinct field modes.

If $A_{0,T}<\infty$, the linear vacuum field already gives an adapted propagator $U_0(t)$, represented on the conjugate input quadrature space by a scalar phase and $W(G_t)$, where $G_t=\sum_j\int_0^t f_j(u)\,dW^j_u$. For each such spectral sample put
$$
U_H(t)=U_0(t)V(t),\qquad
\frac{dV(t)}{dt}=-iW(G_t)^\dagger H(t)W(G_t)V(t),\qquad V(0)=I .
\tag{1}
$$
The signed field phase cancels from the conjugation. The coefficient is bounded with an integrable norm and gives a unitary time-ordered solution. Thus (1) defines an adapted full-space propagator. At probe cutoff $J$ the formula is identical with $G_t^{(J)}$ in place of $G_t$. The Hilbert-space Gaussian increments converge, hence the conjugated Hamiltonians converge strongly in probability for almost every time. The bound $2\|H(t)\|$ controls their difference in the Duhamel integral. For a fixed vector, that integral tests the difference on the limit path-dependent vector $V(t)\psi$. Approximating this vector by simple measurable vectors, followed by dominated convergence, gives strong convergence of the full joint cutoff propagators on each fixed system and vacuum-field input. The same proof includes an untouched reference. Homodyne measurement of the outgoing commuting quadrature constructs the normal record instrument and passes this convergence to its classical-quantum outputs.

A concrete interaction is $H(t)=\lambda(t)\cos(\Phi(g_1)+\Phi(g_2))$ for real $\lambda(t)$ and $g_1,g_2$ in different modes. It is a bounded function of the summed quadrature and couples the two modes. Weyl conjugation shifts its argument by a real scalar. Consequently
$$
\|W(z)^\dagger H(t)W(z)-H(t)\|\le |\lambda(t)|\,\|g_1+g_2\|\,\|z\|.
$$

## 2. What divergent spatial strength does to every input

Assume $A_{0,T}=\infty$ and that all finite spatial projections of the covariance are finite:
$$
\int_0^T\sum_j\|P_K f_j(t)\|^2\,dt<\infty
$$
for projections onto the first $K$ modes of a fixed complete spatial basis. Use $\mathcal E^{(J)*}_{s,t}$ for the adjoint of the Gaussian channel on $[s,t]$ without $H$, at probe cutoff $J$.

Two facts about compact field observables govern the interacting limit. First, on an interval of finite $A_{s,t}$, $\mathcal E^{(J)*}_{s,t}(B)$ converges in operator norm to a compact observable whenever $B$ is compact. Indeed, conjugation by a strongly continuous Weyl unitary is norm-continuous on compact $B$. The coupled Gaussian displacements converge and their norm-bounded conjugates can be averaged in operator norm.

Second, on an interval of infinite $A_{s,t}$,
$$
\lim_{J\to\infty}\|\mathcal E^{(J)*}_{s,t}(B)\|=0
\quad\text{for every compact }B .
\tag{2}
$$
For its proof, take the effect for vacuum in spatial modes $M+1,\ldots,K$ and identity on the rest of the field. Its pullback under the Gaussian channel is identity on the other modes tensored with the block mixture of displaced vacuum projectors. Write $C_{M,K}^{(J)}$ for the covariance of the real Gaussian block displacement coordinate $G_t^{(J)}-G_s^{(J)}$. The block mixture $\sigma_{M,K}^{(J)}$ has
$$
\|\sigma_{M,K}^{(J)}\|
\le\sqrt{\operatorname{tr}[(\sigma_{M,K}^{(J)})^2]}
=\det\nolimits_{\mathbb R}(I+2C_{M,K}^{(J)})^{-1/4}.
\tag{3}
$$
To see the determinant, use two independent block displacements. The squared coherent-state overlap is $e^{-\|G-G'\|^2/2}$. The difference has covariance $2C_{M,K}^{(J)}$. Thus (3) is a bound on the vacuum-test probability valid for every input, including inputs entangled across the block boundary. Let $Q_M$ be the projection onto vacuum in all modes above $M$. It is bounded above by each of those finite-block effects. For fixed $M$, take $J$ to infinity and then $K$ to infinity in (3). The covariance trace diverges, so $\|\mathcal E^{(J)*}_{s,t}(Q_M)\|\to0$. The projections $Q_M$ increase strongly to $I$. For positive compact $B$, compressing by $Q_M$ approximates $B$ in norm and $Q_M B Q_M\le\|B\|Q_M$. This proves (2), with linear decomposition extending it to all compact $B$.

Include the Hamiltonian through its bounded adjoint generator $\mathcal L_t(B)=i[H(t),B]$, which maps compact operators to compact operators. The perturbed unconditional adjoint at each cutoff has the ordered expansion with terms
$$
\int_{0<t_1<\cdots<t_m<T}
\mathcal E^{(J)*}_{0,t_1}\mathcal L_{t_1}
\mathcal E^{(J)*}_{t_1,t_2}\cdots\mathcal L_{t_m}
\mathcal E^{(J)*}_{t_m,T}(B)\,dt_1\cdots dt_m .
\tag{4}
$$
At finite cutoff it follows by iterating Duhamel in (1) and averaging independent fresh-field increments. The integrated operator norm of each term is at most $\|B\|(2\int_0^T\|H(t)\|\,dt)^m/m!$. For any fixed partition in (4), at least one segment has infinite $A_{s,t}$. Read the operators from the terminal test backward. After the last divergent segment in time, finite-action segments and the intervening Hamiltonian commutators give a norm-convergent sequence of compact operators. On the divergent segment, (2) and the contraction property send this sequence to zero in norm. The earlier segments are bounded and preserve that convergence to zero. Dominated convergence in each integral and the summable norm bound on the series show
$$
\lim_{J\to\infty}\|\mathcal T_{0,T}^{(J)*}(B)\|=0
\quad\text{for every compact }B ,
\tag{5}
$$
where $\mathcal T^{(J)}$ includes the interaction. The argument allows divergence anywhere in the time interval.

In particular, for any fixed normal state $\omega$ on the full field, choose a finite-rank projector $P$ with $\operatorname{tr}(\omega P)>1-\epsilon$. On all cutoff outputs the same test tends to zero uniformly by (5). Hence the half-trace-norm distance to $\omega$ tends to one uniformly over cutoff input states. This rules out a normal full-field output even with bounded nonlinear interactions and is stronger than testing just vacuum without interaction. A Hamiltonian cutoff that converges strongly almost everywhere to the same $H$, under a common integrable norm bound, also satisfies the proof, since on compact observables its commutators converge in operator norm. An unbounded nonlinear field Hamiltonian needs a separate domain and convergence analysis.

## 3. The timing bound while the interaction acts

For constant interaction-picture probe profiles, write $a=\sum_j\|f_j\|^2<\infty$ and $c_{ij}=\operatorname{Im}\langle f_i,f_j\rangle$. Use the [signed single-port schedule](selector-field-mode-summability.md#2-switching-time-has-a-different-bound) with cycle length $h$ and slot fractions $\|f_j\|^2/a$. Compare it with simultaneous monitoring under the same continuously acting Hamiltonian. Assume the Weyl modulation bound
$$
\|W(z)^\dagger H(t)W(z)-H(t)\|\le L\|z\|
\tag{6}
$$
with $L$ uniform on the time horizon. In each of the two experiments, insert a comparison instrument in which the same Hamiltonian evolution over a cell is applied at its start, followed by the corresponding linear probe-only cell.

On either arm the conjugate-input displacement starting at the cell boundary satisfies $\mathbb E\|G_u\|^2=au$ for $0\le u\le h$. For the switched arm this follows from scaling each slot to keep the squared one-particle strength equal to $a$. For the simultaneous arm it is the sum across the ports. Let $R(h)$ be the cell's no-probe Hamiltonian evolution. In the common conjugate-input representation use (1) and Duhamel to compare $U_0(h)V(h)$ with $U_0(h)R(h)$. The pointwise operator-norm error is at most $L\int_0^h\|G_u\|\,du$. For vacuum injection and arbitrary input with reference, the $L^2$ norm of that error is bounded by
$$
L\int_0^h\sqrt{au}\,du=\frac{2}{3}L\sqrt a\,h^{3/2}.
$$
The distance between the output vectors bounds their trace distance after record measurement and partial trace. The two start-of-cell comparison experiments have the same Hamiltonian kicks and therefore retain the scalar-overlap timing bound of the linear probe experiment. Telescoping the two replacements over $T/h$ cells gives
$$
d_{\mathrm{op}}\le
\min\left\{1,\sqrt{\frac{Th}{2}\sum_{i<j}c_{ij}^2}
+\frac{4}{3}LT\sqrt{ah}\right\}.
\tag{7}
$$
The bound holds for the complete signed record and final system, uniformly with an input reference. The proof also allows the same Hamiltonian schedule to be chosen at each cycle boundary from the completed records, with a common integrable norm budget and a common $L$. The estimates for the two replacements are uniform conditional on the past, and the common start-of-cell kicks preserve the overlap argument. The extra term in (7) accounts for allowing the nonlinear Hamiltonian to act during the measurements.

## 4. Checks of the two estimates

For a two-mode test take commuting momentum probes and $H=\lambda\cos(Q_1+Q_2)$. The interaction-picture Hamiltonians in (1) are multiplication by $\lambda\cos(\theta+S_u)$ with $\theta=Q_1+Q_2$ and a Brownian displacement $S_u$ of variance $au$. They commute at different $u$. The argument shift from replacing this interaction by the start-of-cell kick is bounded pointwise by $|\lambda|\,|\int_0^h(e^{iS_u}-1)\,du|$. The squared expectation of the integral is the double integral of $e^{-a|t-s|/2}-e^{-at/2}-e^{-as/2}+1$. Direct numerical quadrature agreed with the closed integral to within $2\times10^{-6}$ after normalizing by $ah^3$. For $a=1.7$ and $\lambda=0.8$, the root-mean-square phase bound divided by $h^{3/2}$ was $0.56599,0.58357,0.59276,0.59745,0.59983$ at $h=0.4,0.2,0.1,0.05,0.025$. It approaches $|\lambda|\sqrt{a/3}=0.60222$, below the Duhamel bound $0.69538$ for this example using the scalar argument.

I also integrated the two-copy coherent overlap directly for four block covariances, including a rank-one case. The values matched the determinant purity in (3) to within $5\times10^{-13}$. For the diagonal strengths $k^{-1/2},k^{-3/2}$ on an interval of length $0.4$, the upper bounds in (3) for vacuum beyond mode eight were $0.67121,0.38651,0.22203,0.16827$ at cutoffs $64,1024,16384,65536$. This checks an input-uniform estimate used inside the interacting proof.
