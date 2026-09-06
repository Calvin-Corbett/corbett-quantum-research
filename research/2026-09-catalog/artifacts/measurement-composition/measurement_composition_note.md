# From individual survival to a whole family of alternatives

Calvin Corbett's quantum measurement / forced mathematical structure investigation  
Working argument developed with ChatGPT, 5 September 2026

**Status:** A proof draft, explicit counterexample family, and numerical checks. No independent review or priority confirmation. The general danger of errors accumulating across many quantum alternatives is already known. The proposed contribution to examine is the particular entropy-to-controlled-unitary estimate and its dimension dependence below. This is an extension of this project's previous argument, not an established new result in the literature.

## Connection to the original question

Calvin's objective is to investigate whether explaining one actual measurement outcome requires additional mathematical structure or a changed physical assumption. The preceding note controlled survival of one pure system state, uniformly over every environment preparation. The next necessary question is whether applying that guarantee to every member of a proposed outcome basis controls their entire family.

The answer has two parts. Small errors for individual alternatives need not give a small error for the full family, uniformly in the number of alternatives. A bound on their aggregate error does give a controlled interaction in the supplied input basis. Neither statement produces records or selects an actual outcome. This step exposes a quantitative closure issue inside the existing mathematics; it does not force a new number system.

## Prior work checked before pursuing this extension

| Source | What is already available | Consequence for this note |
|---|---|---|
| [Ormrod, van der Lugt, Yīng, Korbicz (2026)](https://arxiv.org/html/2605.07090v1), Appendix B and §9 | Exact survival conditions; explicitly proposed approximate causal/event-algebra extensions. | Motivation for this restricted quantitative bridge. Their full approximate problem is not solved here. |
| [Strasberg, Schindler, Wang, Winter (2026)](https://arxiv.org/html/2601.19703v1), §III | Approximate decoherence of many histories need not provide a reliable record for each; collective Gram-matrix properties matter. | The broad warning that individually small defects need not be collectively harmless is not new. Their histories/record problem has different hypotheses from the channel bound here. |
| [de la Salle (2022)](https://arxiv.org/html/2103.14126v2), Theorems 1.2 and 1.4 | Quantitative rounding of POVMs to projective measurements, and approximate commutation to exact commutation, using summed errors evaluated in a state. | We do not claim to invent measurement rounding. A state-weighted sum is not the maximum individual operator-norm error considered by our obstruction. |
| [Hofmann (2005)](https://arxiv.org/html/quant-ph/0409083v3) | Complementary classical tests bound quantum process fidelity. | Passing a basis-state calibration test is not, by itself, a new way to certify a full quantum process. |
| [Kretschmann, Schlingemann, Werner (2006/2008)](https://arxiv.org/abs/quant-ph/0605009) | Continuity connecting channel distinguishability and Stinespring dilations. | The general connection between channel and dilation errors is established. We do not claim a new general continuity theorem. |

The positive arguments use elementary block-operator estimates and polar decomposition. The final repair uses averaging over diagonal signs. These are standard mathematical tools. Targeted searches on approximate pointer bases, controlled-unitary stability, collective errors, and the predictability sieve did not identify the exact statement below, but that is not proof of novelty or an exhaustive citation audit.

## Setup

Let \(U:S\otimes F\to T\otimes G\) be unitary, with finite dimensions
\(\dim S=\dim T=m\), \(\dim F=\dim G=d\).
Fix an orthonormal **input** basis \((|i\rangle)_{i=1}^m\).
For each \(i\), set

\[
W_i f=U(|i\rangle\otimes f),\quad
\Lambda_i(\sigma)=\operatorname{Tr}_G(W_i\sigma W_i^*),\quad
s_i=\max_{\sigma\in\mathcal D(F)}S(\Lambda_i(\sigma)).
\]

The maximum includes all mixed environment states. Entropies use natural logarithms.
Assume \(s_i<\log2\), and let \(\eta_i=h^{-1}(s_i)\in[0,1/2)\), with \(h\) the binary entropy and the inverse taken on its increasing branch.

The previous working proof gives a unit vector \(\phi_i\in T\) satisfying

\[
W_i^*(I-P_{\phi_i}\otimes I_G)W_i\le\eta_i I_F.
\tag{1}
\]

The argument below also applies directly whenever (1) holds with any supplied bounds \(0\le\eta_i<1\), independently of how they were obtained. The \(\phi_i\) need not initially be orthogonal.

By a controlled unitary in the supplied input basis, we mean

\[
C=\sum_i |\chi_i\rangle\langle i|\otimes V_i,
\tag{2}
\]

where \((\chi_i)\) is an orthonormal output basis and each \(V_i:F\to G\) is unitary. Such an interaction preserves the entire input diagonal algebra as an output-system algebra. It need not create a readable record: all \(V_i\) could be equal.

## 1. A sufficient aggregate-error bound

Define

\[
\delta_i=\sqrt{2(1-\sqrt{1-\eta_i})},\qquad
t=\left(\sum_i\delta_i^2\right)^{1/2}.
\]

**Candidate proposition.** If \(t<1\), there exists a controlled unitary (2) with

\[
\boxed{\|U-C\|\le 2t
=2\sqrt{\sum_i2(1-\sqrt{1-\eta_i})}.}
\tag{3}
\]

For uniformly small \(\eta_i\), the right-hand side is asymptotic to
\(2\sqrt{\sum_i\eta_i}\). In particular, if every \(s_i\le s<\log2\), then

\[
\|U-C\|\le 2\sqrt{2m(1-\sqrt{1-h^{-1}(s)})},
\tag{4}
\]

provided the square root without the leading factor 2 is less than 1.

### Proof

Define \(B_i=(\langle\phi_i|\otimes I_G)W_i\). Equation (1) says
\(B_i^*B_i\ge(1-\eta_i)I\). Its polar decomposition is
\(B_i=V_i|B_i|\); equal environment dimensions and invertibility make \(V_i\) unitary.
Set \(W_i^0=\phi_i\otimes V_i\). Then

\[
(W_i^0)^*W_i=|B_i|,\quad
(W_i-W_i^0)^*(W_i-W_i^0)=2(I-|B_i|)\le\delta_i^2 I.
\]

Concatenate these blocks to form \(A=\sum_i W_i^0(\langle i|\otimes I_F)\).
For \(x=\sum_i|i\rangle\otimes x_i\),

\[
\|(U-A)x\|
\le\sum_i\delta_i\|x_i\|
\le t\|x\|.
\]

Thus \(\|U-A\|\le t\). Write

\[
\Phi|i\rangle=\phi_i,\qquad
A=(\Phi\otimes I_G)\left(\sum_iP_i\otimes V_i\right).
\]

The second factor is unitary. Since \(t<1\), all singular values of \(A\), and hence of \(\Phi\), lie in \([1-t,1+t]\). Let \(\Phi=R|\Phi|\) be its polar decomposition. Then \(R:S\to T\) is unitary and \(\|\Phi-R\|\le t\). Taking \(\chi_i=R|i\rangle\) defines (2), and
\(\|A-C\|=\|\Phi-R\|\le t\). The triangle inequality proves (3).

### Consequence for grouped alternatives

For any subset \(J\), let \(P_J=\sum_{i\in J}P_i\) and
\(R_J=\sum_{i\in J}P_{\chi_i}\). The **same** unitary \(C\) works for all subsets, giving

\[
\|U(P_J\otimes I)U^*-R_J\otimes I\|\le 2\|U-C\|\le4t.
\tag{5}
\]

The corresponding full unitary channels differ in diamond norm by at most
\(\min(2,4t)\). This is a direct elementary consequence of (3), not a new general dilation theorem.

## 2. Why the number of alternatives cannot be removed

Here the environment is only a qubit. For \(m\ge3\) and \(0<\theta\le\pi\), put

\[
|s\rangle=m^{-1/2}\sum_i|i\rangle,\quad
R_\theta=I+(e^{i\theta}-1)P_s,\quad
U_\theta=I\otimes|0\rangle\langle0|+
R_\theta\otimes|1\rangle\langle1|.
\tag{6}
\]

This is an environment-controlled phase rotation on one collective system direction. At \(\theta=\pi\), \(R_\pi\) is a Householder reflection.

### Each individual state is uniformly stable

For any environment density matrix \(\sigma\),

\[
\Lambda_i(\sigma)=\sigma_{00}P_i+\sigma_{11}R_\theta P_iR_\theta^*.
\]

Write

\[
z=1+\frac{e^{i\theta}-1}{m},\quad a=|z|,\quad
\eta=\frac{1-a}{2}.
\]

The two nonzero eigenvalues of a mixture of these pure states show that maximum entropy occurs at equal weights:

\[
s_i=h(\eta),\quad
a^2=1-\frac{4(m-1)}{m^2}\sin^2(\theta/2).
\tag{7}
\]

One optimal common target is

\[
|\phi_i\rangle=
\frac{|i\rangle+e^{-i\arg z}R_\theta|i\rangle}{\sqrt{2+2a}}.
\]

Both pure outputs overlap this target with squared magnitude \((1+a)/2=1-\eta\).
Conversely, for any target \(\phi\), the smaller of its two squared overlaps is no larger than their average, which is at most the largest eigenvalue \((1+a)/2\) of the equal mixture. Therefore the best common failure probability is exactly \(\eta\).
The evolved projector is block diagonal in the environment basis, so the same calculation gives

\[
\min_\phi\|U_\theta(P_i\otimes I)U_\theta^*-P_\phi\otimes I\|^2=\eta.
\tag{8}
\]

At \(\theta=\pi\), \(\eta=1/m\) and \(s_i=h(1/m)\to0\).
The targets then obey
\(\langle\phi_i|\phi_j\rangle=-1/(m-1)\) for \(i\ne j\), and all lie in \(s^\perp\). They are linearly dependent. That dependence is illustrative; by itself it does not rule out good approximation of each individual vector by an orthonormal basis.

### A grouping can retain a large causal dependence

Let \(J\) contain \(k\) labels and \(p=k/m\). With \(X\) the environment Pauli flip,

\[
\begin{aligned}
\|[U_\theta(P_J\otimes I)U_\theta^*,I\otimes X]\|
&=\|P_J-R_\theta P_JR_\theta^*\|\\
&=2|\sin(\theta/2)|\sqrt{p(1-p)}.
\end{aligned}
\tag{9}
\]

To verify the second equality, restrict to the plane spanned by the normalized uniform vectors on \(J\) and its complement. The rotation is the identity on the orthogonal complement of that plane. In the plane,
\(|s\rangle=\sqrt p\,|s_J\rangle+\sqrt{1-p}\,|s_{J^c}\rangle\), and the norm of the difference of the two rank-one projections is the magnitude of the off-diagonal transition amplitude.

For a singleton, (9) tends to zero with \(m\). For even \(m\), a half-size subset and \(\theta=\pi\) give exactly 1. Moreover \(R_\pi|s_J\rangle=-|s_{J^c}\rangle\): an initially coherent state supported entirely in one group moves entirely to the other when the environment switches from 0 to 1.

Every system-local operator \(B\otimes I\) commutes with \(I\otimes X\). Thus the evolved half-group projector is at least \(1/2\) in operator norm from **every** such local operator. This proves a failure of uniform survival under grouping, not merely a poor choice of output targets.

The \(Q_i=U_\theta(P_i\otimes I)U_\theta^*\) already commute exactly with one another. The obstruction is their collective proximity to an algebra **local to the output system**, not commutativity of the \(Q_i\) themselves.

### Distance from every controlled interaction in this input basis

For any \(C\) of form (2), take its diagonal environment blocks
\(A_0=\langle0|C|0\rangle\), \(A_1=\langle1|C|1\rangle\).
They have forms \(A_0=\Chi\operatorname{diag}(a_i)\),
\(A_1=\Chi\operatorname{diag}(b_i)\), so \(A_0^*A_1\) is diagonal.
If \(\|U_\theta-C\|=\varepsilon\), then

\[
\|A_0-I\|\le\varepsilon,\quad
\|A_1-R_\theta\|\le\varepsilon,\quad
\|R_\theta-A_0^*A_1\|\le2\varepsilon,
\]

where the last estimate uses \(\|A_0\|\le1\).

The distance of \(R_\theta\) from the complex diagonal matrices is
\(|e^{i\theta}-1|/2=|\sin(\theta/2)|\). Indeed, averaging any candidate diagonal over all permutations gives a scalar matrix without increasing the distance, since \(R_\theta\) is permutation invariant. The best scalar is the midpoint of its two eigenvalues \(1,e^{i\theta}\).
Consequently,

\[
\boxed{\inf_{C\ \mathrm{of\ form}\ (2)}\|U_\theta-C\|
\ge\frac{|\sin(\theta/2)|}{2}
=\frac{m}{2\sqrt{m-1}}\sqrt{\eta(1-\eta)}.}
\tag{10}
\]

The last equality follows from (7).
Together with (3), this shows the square-root-of-total-loss scaling cannot in general be improved in order; constants have not been optimized.
In particular, no bound tending to zero solely with \(\max_i s_i\), independent of \(m\), can hold for this global approximation.

**Basis qualification:** If one is free to replace the supplied input basis by a basis containing \(s\), then (6) is already exactly controlled. Equation (10) is not a lower bound against all controlled unitaries with arbitrary input bases. The issue is whether the proposed alternatives fit together, not whether some different family exists.

### A concrete scale

At \(m=1000,\theta=\pi\), each input basis state has an environment-independent target with at least 99.9% overlap probability. If checked against the original basis state instead, the worst-case survival probability is 99.6004%. Yet a uniform coherent combination over 500 labels can be sent wholly into the other 500 labels.

These 1000-dimensional numbers are analytic evaluations of (6)–(9), not a laboratory result or a 1000-dimensional numerical simulation. An ordinary classical mixture over those 500 labels does not exhibit that complete group transfer.

## 3. A stronger collective condition repairs the closure problem

For comparison, suppose input and output orthonormal bases have already been matched, with projections \(P_i,R_i\), and assume

\[
\sup_{J\subseteq\{1,\ldots,m\}}
\|U(P_J\otimes I)U^*-R_J\otimes I\|
\le\varepsilon<1/2.
\tag{11}
\]

Then a standard averaging/polar-decomposition argument gives a controlled \(C\) with

\[
\|U-C\|\le
2\varepsilon+1-\sqrt{1-4\varepsilon^2}.
\tag{12}
\]

This is included as a sufficient repair using familiar mathematics, not a separate priority claim.

To prove it, map the output basis back to the input basis, writing the resulting unitary as \(V\). Equation (11) is
\(\sup_J\|[V,P_J\otimes I]\|\le\varepsilon\).
Average \(V\) over diagonal sign unitaries \(D=2P_J-I\), obtaining the block-diagonal pinching
\(T=\sum_i(P_i\otimes I)V(P_i\otimes I)\).
Since \(\|[V,D]\|\le2\varepsilon\), \(t_0=\|V-T\|\le2\varepsilon\).

Writing \(E\) for this pinching map, its bimodule property gives
\[
T^*T=I-E((V-T)^*(V-T))\ge(1-t_0^2)I.
\]
Also \(T^*T\le I\). The polar unitary \(W\) of \(T\) is block diagonal, and
\(\|T-W\|\le1-\sqrt{1-t_0^2}\). Restore the output basis and apply the triangle inequality to obtain (12).

Condition (11) is stronger than checking the generators separately. This proof does not derive that condition, nor the matched output basis, from survival plus redundant records. That remains a gap toward the broader approximate causal-decoherence program.

## Numerical verification and limits

The accompanying script checks 36 matrix cases:

- 15 explicit-family cases: dimensions 3, 4, 8, 20, 40; three phase angles. Entropy identities, individual projection distances, grouped commutator norms, and complete group transfer where applicable.
- 12 generic perturbed controlled interactions, including environment dimensions 2 and 3. For these, the script computes exact matrix leakage eigenvalues for chosen targets and verifies the gluing construction. It does not optimize entropy or use samples as a universal entropy certificate.
- 9 collective-condition examples, enumerating every subset for system dimensions 3, 5, and 8 and checking the repair bound.

All checks passed at tolerance \(2\times10^{-10}\). The largest explicit-family identity residual was \(2.48\times10^{-14}\) or less. The universal lower bound (10) is supported by its analytic proof, not by pretending finite numerical comparisons exhaust the set of controlled unitaries. Numerical checks are not formal or independent proof verification.

## What is still missing for measurement

Survival of alternatives, readable records, and the occurrence of one outcome are distinct requirements. The interaction in (6) is a counterexample about survival; we have not claimed that it is a fully functioning measurement apparatus with redundant readable records.

A device with a specified ready state for its environment is also a weaker, preparation-dependent object than a unitary controlled uniformly over every environment input. Additional perfect-record assumptions can change the composition problem, so this example cannot simply be imported as a failure of a prepared measurement instrument.

Even exact controlled evolution with perfectly distinguishable records maps an input superposition into a superposition of corresponding system–record states. No step in this proof selects one of them. In the 2026 causal framework, the single-history version explicitly assumes single occurrence in §8; improving its approximate survival mathematics does not derive that assumption.

The next core question is therefore what noncircular physical principle, if any, supplies actual occurrence and remains consistent across interventions and successive records. A robust algebra of possibilities is only part of the input to that question.
