# Readable records do not repair individual-basis calibration

Calvin Corbett's quantum measurement / missing mathematical structure investigation  
Working calculation developed with ChatGPT, 5 September 2026

**Status:** A checked application of established measurement-discrimination mathematics, with an explicit record-producing unitary and an exact entropy calculation. The reflection-based perfect-discrimination effect below is already covered by Puchała, Pawela, Krawiec and Kukulski (2018), Corollary 4. It is not our discovery. The combined formulation is a working research note, with no priority claim or independent review.

## Why this calculation belongs in the investigation

Calvin's question is whether explaining a single actual measurement result requires mathematical structure or physical assumptions that our current description lacks. Our earlier survival estimate addressed one prerequisite: an individual state can remain nearly pure regardless of the environment's preparation. The following composition example showed that individually small errors can accumulate across a proposed family of alternatives. However, that example did not produce readable records.

This note completes that particular test: the obstruction persists in a device that really does perform a repeatable projective measurement and can produce arbitrarily many perfectly agreeing records. It measures a definite orthonormal basis, but excellent calibration on each member of a nearby proposed basis does not identify its action correctly on all quantum inputs.

This establishes a limitation of a possible approximation criterion. It does not challenge the existence of a classical record algebra in this device, refute a published theorem, or explain why one outcome actually happens.

## Literature check and attribution

| Primary source | Relevant established result | How it changes our assessment |
|---|---|---|
| [Puchała et al. (2018), §VI.2, Corollary 4](https://arxiv.org/html/1804.05856v2#S6.SS2), *Physical Review A* 98, 042103 | Classifies perfect discrimination between a reflection-basis measurement and the computational measurement, including when no entangled probe is necessary. | Our uniform reflection and balanced-subset probe fall within this result. Attribute the central discrimination effect to this paper. |
| [Hofmann (2005)](https://arxiv.org/html/quant-ph/0409083v3), *Physical Review Letters* 94, 160504 | Classical tests in complementary bases bound process fidelity; one basis can miss coherent errors. | The general inadequacy of single-basis calibration is already known. Process fidelity must not be confused with a dimension-independent bound on worst-case channel error. |
| [Le and Olaya-Castro (2019), Eq. (9)](https://arxiv.org/html/1803.08936v2), *Physical Review Letters* 122, 010403 | Spectrum broadcast structure describes distinguishable records in multiple environment fragments. Equations (13)–(14) discuss quantitative bounds involving collective state errors. | Use this established record structure. We do not claim that redundant records or quantitative broadcasting criteria are new. |
| [Feller et al. (2021) comment](https://arxiv.org/html/2101.09186v1) and [Le and Olaya-Castro's reply](https://arxiv.org/html/2101.10756v2) | The independence condition in the 2019 equivalence needs a genuinely multipartite formulation. | We verify a product conditional state explicitly, so do not rely on the insufficient pairwise condition. This published correction is not a new research target. |
| [Ormrod, van der Lugt, Yīng and Korbicz (2026), Appendix B and §9](https://arxiv.org/html/2605.07090v1) | Proposes extending exact causal survival/decoherence to approximate conditions and an approximately classical algebra. | Our example constrains one tempting approximation criterion. It does not solve their broader proposed extension. |

The direct 2018 match was found during the final targeted search, after deriving and checking the construction. It supersedes any suggestion that the discrimination effect itself might be new. The record construction and entropy evaluation are elementary additions; their combination has not been established as an unpublished result or a publishable contribution.

Searches covered reflection/mirror measurement discrimination, measurement certification, approximate pointer-basis stability, repeatability, and spectrum broadcasting. This was a targeted public literature check, not an exhaustive priority investigation.

## 1. An explicit repeatable measurement

Take even system dimension \(m\ge4\), with proposed basis \((|i\rangle)_{i=0}^{m-1}\). Define

\[
|s\rangle=\frac{1}{\sqrt m}\sum_i|i\rangle,\qquad
H=I-2|s\rangle\langle s|,\qquad
|\chi_j\rangle=H|j\rangle,\qquad R_j=|\chi_j\rangle\langle\chi_j|.
\]

Since \(H^*=H\) and \(H^2=I\), the \(\chi_j\) form an orthonormal basis. They are the device's **actual** pointer states. Labels remain fixed throughout the comparison.

Let the environment contain \(N\ge1\) fragments of dimension \(m\), and let \(X|a\rangle=|a+1\pmod m\rangle\). With \(F=G=(\mathbb C^m)^{\otimes N}\), set

\[
V_j=(X^j)^{\otimes N},\qquad
U_N=\sum_jR_j\otimes V_j.
\tag{1}
\]

The orthogonal projectors \(R_j\) sum to the identity, so (1) is unitary. For the prepared environment \(|0\rangle^{\otimes N}\),

\[
U_N\bigl(|\psi\rangle\otimes|0\rangle^{\otimes N}\bigr)
=\sum_j R_j|\psi\rangle\otimes|j\rangle^{\otimes N}
=\sum_j\langle\chi_j|\psi\rangle|\chi_j\rangle|j\rangle^{\otimes N}.
\tag{2}
\]

Each fragment carries the same readable label. Every record string with unequal labels has probability zero. Conditional on label \(j\), the system state is \(\chi_j\). Repeating the device with fresh ready fragments returns \(j\) with certainty, since \(R_kR_j=\delta_{kj}R_j\).

Thus the recorded instrument has Kraus operators \(R_j\): it is an ideal repeatable projective measurement in the \(\chi\) basis. Taking \(N\ge2\) gives redundant records, and there is no upper bound on \(N\) in the construction. The fragments are copies of the same record; their agreement is not a collection of independent calibration experiments.

For a pure input, tracing out at least one record fragment gives, on the system and any \(K\le N-1\) retained fragments,

\[
\rho_{S E_1\cdots E_K}
=\sum_j |\langle\chi_j|\psi\rangle|^2 R_j\otimes
\bigl(|j\rangle\langle j|\bigr)^{\otimes K}.
\tag{3}
\]

This has exact spectrum broadcast structure in the actual pointer basis. To retain two recorded copies in (3), use \(N\ge3\). The full pure state (2) is generally a coherent superposition, not itself a spectrum broadcast mixture. Reading a fragment need not preserve that full pure state.

The record claim uses the specified ready environment. We do not claim that arbitrary environment states supply useful records. The next entropy statement has the stronger, different quantifier: it holds for every environment state.

## 2. Excellent calibration for each proposed input

Because \(H_{ji}=\delta_{ji}-2/m\), preparing \(|i\rangle\) yields record probabilities

\[
\Pr(j|i)=
\begin{cases}
(1-2/m)^2,&j=i,\\
4/m^2,&j\ne i.
\end{cases}
\tag{4}
\]

Put

\[
q=\frac{4(m-1)}{m^2},\qquad p=1-q=(1-2/m)^2.
\]

For **every** proposed input \(i\), each record gives the expected label \(i\) with probability \(p\to1\). More records do not reduce the error \(q\): they reproduce the same selected label.

This is a record-label calibration probability. It is not the probability that the original system vector remains unchanged after discarding the records. That latter overlap is

\[
\langle i|\rho_S|i\rangle=p^2+\frac{q^2}{m-1}.
\tag{5}
\]

It also tends to one, but is a different quantity.

## 3. Exact maximum entropy over all environment preparations

For any joint mixed state \(\sigma\in\mathcal D(F)\), define

\[
\Lambda_i(\sigma)=\operatorname{Tr}_G U_N(P_i\otimes\sigma)U_N^*,
\qquad P_i=|i\rangle\langle i|.
\]

Writing \(c_j=\langle\chi_j|i\rangle\), direct expansion gives

\[
\Lambda_i(\sigma)
=\sum_{j,k}c_j\overline{c_k}\,
\operatorname{Tr}(V_j\sigma V_k^*)\,|\chi_j\rangle\langle\chi_k|.
\tag{6}
\]

All diagonal entries in the actual pointer basis are fixed:

\[
\langle\chi_j|\Lambda_i(\sigma)|\chi_j\rangle=|c_j|^2.
\tag{7}
\]

Dephasing in an orthonormal basis cannot decrease entropy: it is an average of unitary phase conjugations, so the assertion follows from entropy concavity. Applying it to (6) bounds the entropy by that of the probabilities (4). The ready environment makes all \(V_j|0\rangle^{\otimes N}\) orthogonal and attains the bound. Consequently, with natural logarithms,

\[
\boxed{\max_{\sigma\in\mathcal D(F)} S(\Lambda_i(\sigma))
=h(q)+q\log(m-1).}
\tag{8}
\]

This holds for every \(i\), every \(N\ge1\), and arbitrary correlations between environment fragments. The bound tends to zero as \(m\to\infty\), with leading behavior \(8\log(m)/m\).

There is also an exact common pure target: (7) gives

\[
\langle\chi_i|\Lambda_i(\sigma)|\chi_i\rangle=p
\quad\text{for every }\sigma.
\tag{9}
\]

For \(m\ge4\), the largest eigenvalue of the ready-environment output is \(p\). No other fixed pure target can have a larger worst-environment overlap, because this particular environment already provides an upper bound of \(p\). Hence the best uniform pure-target failure is exactly \(q\).

For the projection-distance definition used in the earlier survival note, let \(W_if=U_N(|i\rangle\otimes f)\) and \(Q_i=W_iW_i^*\). Equal environment dimensions give equal ranks for \(Q_i\) and \(P_\phi\otimes I\). The equal-rank projection identity then yields

\[
r_i^2:=\min_\phi\|Q_i-P_\phi\otimes I\|^2
=1-\max_\phi\min_\sigma\langle\phi|\Lambda_i(\sigma)|\phi\rangle
=q.
\tag{10}
\]

Equivalently, the optimal target satisfies the exact operator equality
\(W_i^*(I-R_i\otimes I)W_i=qI_F\).
The target is \(\chi_i\), and all these optimal targets are orthogonal. Thus nonorthogonality of the inferred targets is not needed for the obstruction.

## 4. Nevertheless, a coherent input distinguishes the measurements perfectly

Let \(A\) contain the first \(m/2\) labels, and write

\[
|s_A\rangle=\sqrt{\frac2m}\sum_{i\in A}|i\rangle,
\qquad H|s_A\rangle=-|s_{A^c}\rangle.
\tag{11}
\]

The proposed computational measurement on \(|s_A\rangle\) returns only labels in \(A\). The actual measurement returns only labels in \(A^c\), because its label probabilities are \(|\langle j|H|s_A\rangle|^2\). The two distributions have disjoint support.

For the classical readout channels

\[
\mathcal M_P(\rho)=\sum_j\operatorname{Tr}(P_j\rho)|j\rangle\langle j|,
\qquad
\mathcal M_R(\rho)=\sum_j\operatorname{Tr}(R_j\rho)|j\rangle\langle j|,
\]

this input attains trace-norm distance 2. Since 2 is also the universal upper bound for the difference of channels,

\[
\boxed{\|\mathcal M_R-\mathcal M_P\|_\diamond=2.}
\tag{12}
\]

We use the unhalved diamond-norm convention. An external entangled reference is unnecessary here. Reading one fragment suffices to attain (12); any number of other copies still agree.

This is the uniform-vector, even-dimensional instance of the already established reflection-measurement result cited above. The explicit calculation (11) makes the witness transparent for our application.

The collective observable also exposes the failure directly:

\[
\|P_i-R_i\|=\sqrt q\longrightarrow0,
\qquad
\left\|\sum_{i\in A}P_i-\sum_{i\in A}R_i\right\|=1.
\tag{13}
\]

The second equality follows because the two group projectors act as 1 and 0, respectively, on \(|s_A\rangle\). Being close on individual generators does not imply uniform closeness on all their sums as dimension grows.

For comparison, preparing the classical mixture \(\rho_A=(2/m)\sum_{i\in A}P_i\) gives actual probability only \(2/m\) of a label in \(A^c\). The complete group flip depends on coherence across the inputs.

## 5. A concrete scale

These values evaluate the exact formulas at \(m=1000\); they are not results of a 1000-dimensional simulation.

| Quantity | Value |
|---|---:|
| Correct label on every individual calibration input | 99.6004% |
| Best uniform pure-target failure, for every environment preparation | 0.3996% |
| Maximum output entropy on each such input | 0.0536552 nats = 0.0774080 bits |
| Record disagreement in the ready-environment experiment | 0% |
| Number of agreeing record fragments permitted | Any positive integer |
| Opposite-group probability for the coherent half-group input | 100% |
| Opposite-group probability for the corresponding classical mixture | 0.2% |
| Readout-channel diamond distance from the proposed measurement | 2, the maximum |

## 6. What is established, and what remains

The construction rules out a dimension-independent conclusion of uniform closeness to a **supplied, labelled measurement** based only on vanishing per-input entropy, vanishing individual calibration error, perfect repeatability, and arbitrarily many perfectly agreeing copies. For any fixed number of copies, increasing \(m\) sends both small errors to zero while (12) stays maximal. Allowing more copies does not help.

The actual \(R\)-algebra is exactly commutative. We have not shown that this interaction is far from every classical algebra or from every measurement. It is already an ideal measurement in its actual basis. We also have not shown that this abstract unitary arises under realistic locality, energy, or resource constraints.

The earlier composition note supplied a sufficient repair using a collective error bound over all grouped alternatives. This example explains why record redundancy alone cannot supply that repair. The remaining substantive question is whether a physically justified condition on an interaction provides such collective control, including its behavior across successive interactions. That must be compared with existing approximate-algebra and histories results before claiming new work.

None of (1)–(13) selects an actually occurring branch. Equation (2) explicitly retains their superposition. Probabilities and conditional states here use ordinary quantum measurement rules; they are not a derivation of those rules. This application informs which approximate event description is trustworthy, while leaving Calvin's central single-outcome question open.

## Verification

`check_readable_records.py` requires Python and NumPy and writes `readable_records_checks.json` beside itself. Run it with `python3 check_readable_records.py`.

The executed checks covered nine ready-environment cases: \((m,N)=(4,1),(8,1),(40,1),(80,1),(4,2),(8,2),(16,2),(4,3),(8,3)\). They checked isometry, representative calibration inputs, the entropy formula, repeatability, coherent and classical group probabilities, and record agreement.

Four full-unitary cases, \((4,1),(8,1),(4,2),(8,2)\), checked the exact leakage operator, the entropy-attaining ready state, and five random joint mixed environment states apiece. These samples supplement the all-state proof in (6)–(9); they do not substitute for it.

All checks passed at tolerance \(2\times10^{-10}\). The largest reported residual was \(2.331\times10^{-14}\). These are numerical consistency checks, not independent review or formal proof certification.
