# One private decoder for a continuum count instrument

Uniform passivity of a count copy, including when the input has an untouched quantum reference, requires a single measurement of the private apparatus that decodes the count vector uniformly over the allowed inputs. This strengthens the [prepared-state condition](selector-many-count-private-clock-records.md) for the continuum question from [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). A one-photon family in two time bins separates this requirement from passivity tested on the optical output alone. Its unreferenced disturbance is $1/(2d)$, but an entangled input has disturbance $1/2$ at every mode dimension $d$.

## 1. A uniform decoder on the specified private apparatus

Let $V:A\to S\otimes E$ be the actual preparation isometry for a fixed apparatus, with $S$ the party available for terminal tests and $E$ the inaccessible complement. Write $\mathcal N(X)=\operatorname{tr}_E VXV^\dagger$. A count vector is a finite or countable family of orthogonal projections $P_b$ summing to one on $S$. An ideal copy with the copy ignored applies $\mathcal D(X)=\sum_bP_bXP_b$. Let $\mathcal A$ be a convex set of allowed input density operators. For $\rho\in\mathcal A$, choose a purification $\psi_\rho$ with an untouched reference. Define
$$
 D_\rho=\tfrac12\|[(\mathcal N-\mathcal D\mathcal N)\otimes{\rm id}]
                 (|\psi_\rho\rangle\langle\psi_\rho|)\|_1,
 \qquad \delta=\sup_{\rho\in\mathcal A}D_\rho.
$$
For unrestricted inputs $\delta$ is half the diamond norm. More generally the definition works with a convex input energy bound. Including purifications also covers arbitrary mixed reference extensions by contractivity.

The subnormalized private states conditional on a count are
$$
 \omega_b(\rho)=\operatorname{tr}_S[(P_b\otimes I)V\rho V^\dagger(P_b\otimes I)] .
$$
For a private POVM $M=(M_b)$ write $p(M,\rho)=\sum_b\operatorname{tr}M_b\omega_b(\rho)$. Denote the best worst-input success by $p_{\rm unif}=\max_M\inf_{\rho\in\mathcal A}p(M,\rho)$. Then
$$
 p_{\rm unif}=\inf_{\rho\in\mathcal A}\sup_M p(M,\rho),
 \qquad
 1-p_{\rm unif}\le 2\delta-\delta^2,
 \qquad
 \delta\le \sqrt{1-p_{\rm unif}}+1-p_{\rm unif}.             \tag{1}
$$
In particular, for a sequence of continuum detectors, uniform asymptotic passivity and the existence of a sequence of single private decoders with worst-input error tending to zero are equivalent.

For the minimax step, allow sub-POVMs $\sum_bM_b\le I$ first. They form a convex compact set in the product ultraweak topology, since each effect is in a compact operator interval and every finite partial-sum constraint is closed. For each fixed $\rho$, the count tail of $p(M,\rho)$ is bounded by $\sum_{b\ {\rm in\ tail}}\operatorname{tr}\omega_b(\rho)$ uniformly in $M$. Thus $p$ is continuous in the POVM variable, including for countably many outcomes. For fixed $M$, it is a continuous affine function of $\rho$ in trace norm because it is the probability of one bounded effect on the input. Sion's theorem interchanges max and inf. The optimum exists by upper semicontinuity of an infimum of continuous functions on the compact set. Complete a sub-POVM by adding its unused effect to one outcome. This can only increase success and gives the asserted POVM optimum. [Sion](https://msp.org/pjm/1958/8-1/pjm-v8-n1-p14-p.pdf).

For each $\psi_\rho$, the prepared-state fidelity identity gives $\sup_M p(M,\rho)\ge (1-D_\rho)^2$. The environment in that identity is exactly $E$, since the input purifier is retained with the accessible output. Taking the worst input and using minimax proves the first error bound.

For the converse, use an optimal common POVM and dilate it to an orthogonal private flag. Split the resulting vector into its matched part, with accessible count and flag equal, and its unmatched part. Their squared norms are $p$ and $1-p$. After the private trace the matched part is block diagonal. The cross term has only off-block matrix elements, since the trace pairs a matched and an unmatched amplitude with the same flag. Its half trace norm is bounded by $\sqrt{p(1-p)}$. The unmatched density has trace $1-p$, so its contribution to the half trace norm of the pinching difference is at most $1-p$. This proves the second error bound in (1). The criterion uses the full specified complement $E$. A decoder on a smaller private fragment still gives the sufficient bound when its worst-input error is small.

In the exact case $p_{\rm unif}=1$, the support of every $\omega_b(\rho)$ over all allowed inputs lies in the 1-eigenspace of the same $M_b$. These eigenspaces are orthogonal for distinct outcomes. Thus the completed private record can be read by a single projective measurement on the joint supports. This is an operational condition on the preparation and future access. A dynamics that selects a realized history is a separate question.

A [causal comparison for repeated reads](selector-causal-count-reads-feedback.md) treats private decoders that must be available at each feedback deadline.

## 2. The closest channel with an exactly readable count

For the unrestricted input set there is also an exact channel-fidelity identity. With root fidelity $F$ and with $\mathcal B$ ranging over channels satisfying $\mathcal D\mathcal B=\mathcal B$, one has
$$
 p_{\rm unif}=\sup_{\mathcal B:\mathcal D\mathcal B=\mathcal B}
         \inf_\rho F\bigl((\mathcal N\otimes{\rm id})(\psi_\rho),
                         (\mathcal B\otimes{\rm id})(\psi_\rho)\bigr)^2 ,
                                                               \tag{2}
$$
where the arguments of the channels denote the purified density operators. The upper bound follows from the prepared-state fidelity identity by taking the infimum over inputs. For the reverse bound dilate an optimal common decoder to private flags and write the enlarged preparation isometry as $\widehat V$. Let $C=\Pi_{\rm match}\widehat V$ and $K=C^\dagger C$. The uniform success bound gives $K\ge p_{\rm unif} I$. When $p_{\rm unif}>0$, the polar correction $C K^{-1/2}$ is an isometry entirely inside the matched subspace. Its output channel is block diagonal. For each input purification its overlap with the original dilated output is $\operatorname{tr}\rho\sqrt K\ge\sqrt{p_{\rm unif}}$. This proves attainment in (2). The zero-success case follows from the upper bound. This argument uses the operator lower bound on the full input space. Equation (1) already covers convex energy constraints. Compare channel minimax fidelity and common dilations in [Belavkin, D'Ariano and Raginsky](https://arxiv.org/abs/quant-ph/0408159) and [Kretschmann, Schlingemann and Werner](https://arxiv.org/abs/quant-ph/0605009).

## 3. Two temporal bins can hide a reference-sensitive disturbance

For $d\ge2$, take $A=\mathbb C^d$, $S=B\otimes C$ with $B$ the two temporal bins and $C=\mathbb C^d$ a mode index in either bin. Let $E=E_1\otimes E_2$ be two private $d$-level registers. Write $\Phi_d$ for a normalized maximally entangled pair. Prepare
$$
 V|\psi\rangle=\frac1{\sqrt2}\left(
 |0\rangle_B|\Phi_d\rangle_{C E_1}|\psi\rangle_{E_2}
 +|1\rangle_B|\Phi_d\rangle_{C E_2}|\psi\rangle_{E_1}\right).
\tag{3}
$$
One realization starts with the first entangled pair and makes a private swap controlled by the bin. The preparation preserves the one-photon sector. The output can use $d$ orthogonal smooth wavepackets in each bin, each supported in its own subinterval of width proportional to $\Delta/d$. This gives a smooth continuum position realization for any fixed $d$ and bin width $\Delta$. The maximal envelope kinetic scale on these modes grows as $O(d^2/\Delta^2)$ for fixed dispersion coefficient.

The partial trace of (3) gives the channel
$$
 \mathcal N_d(X)=\frac1{2d}
 \begin{pmatrix}
       \operatorname{tr}(X) I & X^{\mathsf T}\\
       X^{\mathsf T} & \operatorname{tr}(X) I
 \end{pmatrix}.
                                                               \tag{4}
$$
This is the transpose-based separation from channel discrimination encoded as one channel with a literal bin pinching. In the bin interference basis its two branches use the symmetric and antisymmetric transpose-depolarizing maps. [Werner and Holevo](https://arxiv.org/abs/quant-ph/0203003), [Piani and Watrous](https://arxiv.org/abs/0901.2118).

For every unreferenced density $\rho$, the half trace norm of the removed off-diagonal blocks is $\|\rho^{\mathsf T}\|_1/(2d)=1/(2d)$. For a maximally entangled input with an untouched $d$-level reference, that off-diagonal block becomes $F_{CR}/(2d^2)$, where $F_{CR}$ is swap. Its trace norm is $1/2$. A terminal effect $(I+X_B\otimes F_{CR})/2$, with $X_B$ the bin swap, succeeds with probabilities $1$ before copying and $1/2$ after copying. It acts within the one-photon sector. This attains the largest possible disturbance for a two-block pinching, since that pinching is the average of identity and conjugation by the bin sign flip.

On the private side the two hypotheses are $I/d\otimes\rho/2$ and $\rho\otimes I/d\,/2$. For pure $\rho$ the best state-dependent success is $1-1/(2d)$ by diagonalizing their difference in a basis containing the input vector. At $\rho=I/d$ the two private states coincide, so the best common worst-input success is exactly $1/2$. The entangled test is precisely a purification of that worst input. Growing $d$ therefore separates tests on the output alone from reference-stable passivity even for an ordinary two-bin continuum count. The construction is a one-photon mode example.

## 4. When energy-limited tests on the output alone suffice

Let the input have a nonnegative Hamiltonian $H_A$ with finite-dimensional spectral subspaces below every finite cutoff. Put $d_L=\operatorname{rank}\mathbf1_{[0,L]}(H_A)$ and let $\epsilon_L$ be the worst unreferenced disturbance for input states supported in that subspace. Then for the input constraint $\operatorname{tr}H_A\rho\le E_0$,
$$
 \delta_{E_0}\le 2d_L\epsilon_L+2\sqrt{E_0/L}.                \tag{5}
$$
Project an input purification onto the low-energy subspace and normalize. Its trace distance from the original pure state is at most $\sqrt{E_0/L}$ by the spectral tail probability. In the subspace a Schmidt expansion reduces the reference test to matrix units. A diagonal matrix unit has output difference of trace norm at most $2\epsilon_L$. Each off-diagonal matrix unit is the half sum of two signed differences of density operators, so its trace norm is at most $4\epsilon_L$. Summing the Schmidt coefficients gives the factor $2d_L$ in half trace norm. The two channels move the original-to-projected difference by at most twice its input trace distance. Thus convergence checked on every fixed finite-energy subspace implies convergence with a retained reference at any fixed energy budget. The unrestricted mode-growth example uses the absence of such a uniform restriction.

## 5. Independent checks

I built the isometry (3) explicitly and took the optical and private partial traces for $d=2,4,8,12$. The unreferenced trace differences were $0.25,0.125,0.0625,0.041666667$, the referenced differences were all $0.5$, and the private optimal successes on a pure input were $0.75,0.875,0.9375,0.958333333$. The mixed input $I/d$ gave private success $0.5$ in each case.

As a separate check, I sampled a complex isometry from a two-level input to two count blocks and a three-level private system. I solved the common-POVM maximin and worst-input Helstrom minimization as independent semidefinite programs. Rechecking feasible operators by direct eigendecomposition bounded the common value numerically between $0.7922059881$ and $0.7922059891$. The least favorable density had eigenvalues near $0.027855$ and $0.972145$, so the check exercised mixed-state optimization.
