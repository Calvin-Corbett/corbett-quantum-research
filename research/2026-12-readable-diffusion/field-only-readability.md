# When a field state cannot reveal its selection label

## 1. A test of R1 without an emitted record

A spontaneous selection proposal may specify a random label and a conditional field state, yet provide no separate register carrying the label. Suppose an observer can measure only a bounded-region von Neumann algebra $\mathcal M$ in a Hilbert-space representation, plus independently prepared ancillas. The question is whether any such measurement can recover the past selection exactly. This is a test of R1 before asking if the measurement qualifies as nondisturbing under R2.

Let the pre-selection state $\omega$ be faithful on $\mathcal M$. In a vacuum representation of a relativistic theory satisfying the Reeh–Schlieder hypotheses, vacuum cyclicity in an open spacelike complement makes the vacuum separating for $\mathcal M$, hence its restriction faithful. See [Fewster and Rejzner, Algebraic Quantum Field Theory, section 5.2](https://arxiv.org/abs/1904.04051). Let a possible realized label $j$ update the state by a nonzero $K_j$ in $\mathcal M$ with dense range, expressed in a common Heisenberg description. Its conditional state is $\omega_j(A)=\omega(K_j^\dagger A K_j)/\omega(K_j^\dagger K_j)$.

For every nonzero positive effect $E\in\mathcal M$, $K_j^\dagger E K_j$ is nonzero. Otherwise $E^{1/2}$ would vanish on the dense range of $K_j$ and therefore vanish everywhere. Faithfulness gives $\omega_j(E)>0$. Consequently each conditional state is faithful on the entire registered field algebra. A perfect binary reader for two possible labels would need an effect $E$ with expectation one under one conditional state and zero under the other. Faithfulness of the latter forces $E=0$, contradicting the first expectation. Any experiment using only the accessible algebra and independent auxiliaries induces a POVM there and obeys the same restriction. The argument also rules out a nonzero conclusive effect reserved for just one label.

Finite strings of bounded dense-range operators from the same algebra inherit the conclusion. A product has dense range because its adjoint is a product of injective operators. If a continuous-label or history law admits such conditional states almost everywhere, any positive-probability coarse class is a mixture of faithful states and is itself faithful. Exact recovery of the full history would recover every binary coarse class, which is impossible as soon as two disjoint classes each have positive probability. This does not assume a positive lower bound on how often all possible readers err over a family of different models.

## 2. A concrete Gaussian selection and a sharp control

Fix a nonconstant bounded self-adjoint observable $Q\in\mathcal M$. At a selection, take real-valued Kraus density

$$
K_x=(2\pi s^2)^{-1/4}\exp\!\left[-(Q-xI)^2/(4s^2)\right],\qquad s>0 .
$$

By the spectral theorem, $\int K_x^\dagger K_x\,dx=I$ in the weak operator sense. Each $K_x$ is boundedly invertible for fixed $x$ because $Q$ has compact spectrum and the Gaussian is strictly positive there. Both halves of any finite real threshold have positive probability under the label law. If the label is omitted from the record, no subsequent local field POVM can recover even which side of the threshold occurred, provided the collapse and measurement algebras satisfy the stated conditions. One may attach an independent finite-rate clock without changing this proof, conditional on the selection times, if the finite sequence's operators all belong to the same accessible Heisenberg algebra and the initial restriction is faithful. This is a bounded local Gaussian collapse example. It does not identify the localization or accessible algebra of a specific relativistic GRW theory. For the distinct role of the Gaussian collapse maps in one such theory see [Tumulka, A Relativistic GRW Flash Process With Interaction](https://arxiv.org/abs/2002.00482).

Replace the Gaussian operators by a nontrivial pair of orthogonal projections $P,I-P$ in the same algebra. Immediately after the jump, the two conditional states have disjoint support on this readout. Repeating the sharp read returns the original label with certainty and leaves the already selected state unchanged. This tests the dense-range assumption. Likewise, including a separate classical register with disjoint pointer sectors allows perfect discrimination of the joint states even when their field restrictions remain faithful, as in the [switched-meter example](weyl-record-instrument.md).

## 3. A quantitative limit for two nearby labels

For the bounded-observable Gaussian family of section 2, one can bound the error without assuming faithfulness or restricting the reader to a local algebra. Let $\Delta_Q=\sup\operatorname{spec}Q-\inf\operatorname{spec}Q$. Compare the conditional states from two labels $x,y$ for the same pre-selection state. Normalize a purification after the $x$ update and call it $\psi_x$. The $y$ purification is proportional to $A\psi_x$ for $A=(K_yK_x^{-1})\otimes I$. The ratio $A$ is positive. Its spectral endpoint ratio is $\kappa=\exp(|x-y|\Delta_Q/(2s^2))$.

For a positive operator with $mI\le A\le MI$, write $u=\langle A\rangle_{\psi_x}$ and $v=\langle A^2\rangle_{\psi_x}$. The spectral inequality $(A-mI)(MI-A)\ge0$ gives $v\le(m+M)u-mM$. Since $(m+M)u-mM\le (m+M)^2 u^2/(4mM)$, the overlap of the two purifications is at least $2\sqrt{mM}/(m+M)$. This is the standard operator-angle estimate for positive operators, applied here to the ratio of Gaussian filters. [Gustafson, The geometrical meaning of the Kantorovich–Wielandt inequalities](https://doi.org/10.1016/S0024-3795(99)00106-8).

The pure-state trace-distance formula and partial-trace contractivity give the following upper bound on trace distance between the normalized conditional outputs $\rho_x,\rho_y$. It also applies if the reader keeps the original system's reference and only the auxiliary purifying system is traced out:

$
D(\rho_x,\rho_y)\le \tanh\!\left(\frac{|x-y|\Delta_Q}{4s^2}\right).
$

With equal priors in a binary comparison, the minimum possible probability of error is therefore at least $\frac12[1-\tanh(|x-y|\Delta_Q/(4s^2))]$, by the Helstrom formula. The equal priors are part of this comparison. They are not an assumption about the actual frequencies of two bins under the continuous label law. A common downstream channel, including any label-independent measurement protocol, can only reduce distinguishability. [Barnett and Croke, On the conditions for discrimination between quantum states with minimum error](https://arxiv.org/abs/0810.1919).

The bound is sharp. Take a two-level $Q$ with eigenvalues $\pm\Delta_Q/2$, an equal superposition of its eigenvectors, and labels $x=-a$ and $y=a$. The two normalized conditional vectors have their positive amplitudes exchanged. Their trace distance equals $\tanh(a\Delta_Q/(2s^2))$, and the label densities at the two symmetric comparison points are equal. In the $\Delta_Q=0$ or $x=y$ control the output state carries no distinction. This result concerns a single realization of one Gaussian update. Repeated preparation and readout on independently generated trials is a different inference problem.

## 4. Finite-resolution recovery of the actual continuous label

The preceding binary test uses two prescribed conditional states. For the actual continuous label drawn from the Gaussian instrument, consider any reader that outputs an estimate $\hat x$ from the post-selection system. Count success when $|\hat x-x|\le\delta$, and include all trials. This is the tolerance-based criterion used in [Meyer et al., Quantum Metrology in the Finite-Sample Regime](https://doi.org/10.1103/qbn1-p6bq). The label distribution here is generated by the instrument and the input state rather than supplied as an independent prior.

Purify any pre-selection state, including any reference available to the reader, and relax the task by allowing access to the purification too. Write $u_x=(K_x\otimes I)\psi$ and $S_x=|u_x\rangle\langle u_x|$. The trace of $S_x$ is the label density. This argument extends to an unbounded self-adjoint $Q$ by spectral calculus because the Gaussian and its derivative with respect to $x$ are bounded functions of $Q$ for every finite $x$. The scalar Gaussian integrals and the spectral theorem give

$
\int_{\mathbb R}\|u_x\|^2\,dx=1,\qquad
\int_{\mathbb R}\|\partial_x u_x\|^2\,dx=\frac{1}{4s^2}.
$

The second equality follows from $\partial_x K_x=(Q-xI)K_x/(2s^2)$ and the variance $s^2$ of the corresponding squared Gaussian at each spectral value. The trace-class derivative satisfies $\|\partial_xS_x\|_1\le2\|u_x\|\|\partial_xu_x\|$. Cauchy–Schwarz bounds its integral by $1/s$. Also $S_x$ tends to zero at both tails by spectral dominated convergence, so $\int\partial_xS_x\,dx=0$.

Define the positive trace-class operator $G=\int (\partial_xS_x)_+\,dx$, where the subscript denotes positive part. Since the integrated derivative vanishes, $\operatorname{tr}G=\frac12\int\|\partial_xS_x\|_1dx\le1/(2s)$. Integrating from $-\infty$ to any $x$ shows $S_x\le G$. If $M(d\hat x)$ is any reader POVM, its outcome measure at each $x$, weighted by the probability density of that label, is bounded by $\operatorname{tr}[G M(d\hat x)]$. Integrating over $x$ within $\delta$ of each output gives

$
\Pr(|\hat x-x|\le\delta)\le\min\{1,\delta/s\}.
$

For a partition into bins of width at most $w$, the same argument bounds the chance of assigning the correct bin by $\min\{1,w/(2s)\}$. In particular, the probability of recovering the exact real label is zero, even with the extra quantum reference. The estimate assumes access only to the Gaussian post-selection output and label-independent downstream operations. A separate classical register carrying the label lies outside that assumption.

For a preparation in an eigenstate of $Q$ with eigenvalue $q$, the state carries no information about the actual draw. The best estimate is $q$ and the tolerance success probability is $\operatorname{erf}(\delta/(\sqrt2s))$. This scales linearly with $\delta/s$ near zero and gives a check on the order of the universal bound. The calculation concerns outcome resolution for one selection and makes no claim about inferring its timestamp.

## 5. Consequence for the continuum selector

Faithfulness and dense-range updates give a field-only obstruction to exact readability of an endogenous label. A proposal can avoid it by supplying an accessible record algebra with exclusive support sectors, demonstrating a nonfaithful local preparation or an update that creates distinct support sectors, or specifying access beyond the bounded field region and independently prepared auxiliaries. Which option holds is a premise about the physical reader. The proof neither requires nor supplies an emitted record, and does not prohibit approximate recovery from many observations. Whether realistic spontaneous-collapse models admit such support-changing or independent recording mechanisms remains open.
