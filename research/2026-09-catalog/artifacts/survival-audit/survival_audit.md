# Hostile audit of the single-state survival bound

Calvin Corbett's physics investigation — 5 September 2026  
Audit performed by ChatGPT on its earlier working proof. This is **not independent human review**.

## Plain-language verdict

**The mathematical bound survived this audit, but its case for substantial originality weakened.**

I found a short derivation of its central claim from standard matrix optimization. That supports correctness while reducing the reason to treat the argument as a substantial new mathematical discovery.

The exact physics formulation could still be a useful small application. I did not find a paper containing precisely our boxed entropy-to-survival formula, and I have not established publication priority. The search result is therefore neither “definitely new” nor “definitely already published.”

There is no result here explaining why one actual measurement outcome occurs. My recommendation is to retain this as a technical lemma with the shorter proof and references, and stop extending this branch unless an independent specialist identifies a specific useful contribution.

## Scope and sources actually inspected

The audited object is the bound in *record_survival_technical_note.md*, not the complete selector repository, the earlier arbitrary-von-Neumann-algebra result, or every claim in the later composition note.

Searches covered maximum output entropy, common pure-state approximation, minimax fidelity, convex sets of density matrices, largest-eigenvalue optimization, spectral derivatives, and the motivating approximate-survival problem. Public web search, arXiv full text, and an author-hosted paper were available. No dedicated research-paper MCP search capability was exposed in the installed tool registry checked for this task.

| Source and inspected location | What it establishes for this audit |
|---|---|
| A. S. Lewis, [*Derivatives of Spectral Functions* (1996)](https://people.orie.cornell.edu/aslewis/publications/96-derivatives.pdf), Theorem 1.1, p. 577; [publication record](https://doi.org/10.1287/moor.21.3.576) | The derivative formula needed for the shorter proof. I read the scanned theorem directly. It applies to complex Hermitian matrices. This paper does not itself state our quantum-survival corollary. |
| Ormrod, van der Lugt, Yīng, Korbicz, [*Decoherence without the state* (2026)](https://arxiv.org/html/2605.07090v1), Theorem B.1 and the following discussion | The exact physical survival criterion and an explicitly proposed approximate extension. Our single-projector result addresses a restricted part of that question, not the full event-algebra problem. |
| Wu and Farnia, [*The Maximum von Neumann Entropy Principle: Theory and Applications in Machine Learning* (2026)](https://arxiv.org/html/2602.02117v1), §4 and Appendix A.4 | Related minimax and maximum-entropy machinery. This is contextual prior art, not an identified duplicate of our bound. |
| Kretschmann, Schlingemann, Werner, [*The Information-Disturbance Tradeoff and the Continuity of Stinespring's Representation*](https://arxiv.org/abs/quant-ph/0605009) | The general dilation-continuity connection already cited in the original note. The product-isometry consequence should not be advertised as a new general principle. |

Other search hits concerned minimum output entropy, channel entropy conditioned on an environment, tomography, or entanglement witnesses. Those are not interchangeable with unrestricted maximum output entropy. I did not count title or keyword similarity as proof of duplication.

## The original claim

For a finite-dimensional unitary \(U:S\otimes F\to T\otimes G\), assume equal system dimensions and equal environment dimensions. Fix a pure input \(\psi\), set \(Wf=U(\psi\otimes f)\), and let
\[
\mathcal C=\{\operatorname{Tr}_G(W\sigma W^*):\sigma\in\mathcal D(F)\},\qquad
s=\max_{\rho\in\mathcal C}S(\rho).
\]
This set is compact and convex. If \(s<\log2\), the proposed bound is
\[
r^2\le h^{-1}(s),\qquad
r=\min_{\phi}\|WW^*-P_\phi\otimes I_G\|,
\]
with natural logarithms and the increasing branch of the binary-entropy inverse.

## A shorter reduction to established mathematics

Define
\[
\mu=\min_{\rho\in\mathcal C}\lambda_{\max}(\rho).
\]
For any density matrix,
\(S(\rho)\ge-\log\lambda_{\max}(\rho)\).
Consequently \(s<\log2\) implies \(\mu>1/2\).

Choose a minimizer \(\rho_*\). Its largest eigenvalue \(\mu\) is simple: two eigenvalues greater than \(1/2\) cannot fit in trace one. Let \(P_*\) be its rank-one eigenprojector.

The standard simple-eigenvalue derivative, a special case of Lewis's Theorem 1.1, is
\[
D\lambda_{\max}(\rho_*)[H]=\operatorname{Tr}(P_*H).
\]
For every \(\rho\in\mathcal C\), convexity makes the line segment from \(\rho_*\) toward \(\rho\) feasible. Minimality gives
\[
0\le
\left.\frac{d}{dt}\lambda_{\max}((1-t)\rho_*+t\rho)\right|_{t=0^+}
=\operatorname{Tr}(P_*\rho)-\mu.
\]
Thus one pure projector has overlap at least \(\mu\) with every state in the set. Conversely every pure projector has overlap at most \(\mu\) with \(\rho_*\). Hence
\[
\boxed{\max_{\phi}\min_{\rho\in\mathcal C}
\langle\phi|\rho|\phi\rangle=\mu\quad\text{if }\mu>1/2.}
\]

For the channel image and equal environment dimensions, the equal-rank projection identity from the original note converts this into
\[
\boxed{r^2=1-\mu.}
\]
Finally, grouping the smaller eigenvalues of \(\rho_*\) gives
\[
s\ge S(\rho_*)\ge h(1-\mu),
\]
so \(r^2=1-\mu\le h^{-1}(s)\), exactly the original bound.

This derivation is our explicit application of standard mathematics. Its simplicity is evidence for downgrading the novelty expectation, not evidence that Lewis published this precise physics statement.

## Attacks on the original proof

| Potential failure | Audit finding |
|---|---|
| Exchanging “for every environment there exists a target” with “one target works for every environment” | This is a real danger, but the convexity/first-order argument supplies one common target. No invalid exchange is needed. |
| Entropy maximizer at a singular matrix | The original proof restricts to the joint support. Mixing in weight outside that support raises entropy at leading order. The shorter proof avoids differentiating entropy entirely. |
| Sign or monotonicity error in the original auxiliary function | Differentiating its quotient gives the stated numerator \(s-h(a)\) and a positive denominator. Its use on \(0<a\le h^{-1}(s)\) is valid. |
| A projection-distance identity hiding a dimension factor | Equal ranks justify the identity. It can fail for unequal ranks, as the negative control below shows. |
| Reference-entangled inputs | The polar factor gives a positive overlap operator bounded below uniformly; tensoring a reference retains the overlap bound. No sampled-input argument is necessary. |
| Sharpness example | The exceptional environment input attains the entropy bound; the reverse projection estimate is valid. A minor notation correction is to write \(\lvert\sin\theta\rvert\), unless restricting the angle range explicitly. |
| Claim that qubit output gives equality | Supported: the entropy upper bound and the forward inequality meet in dimension two. |
| Interpreting the witness as a selected physical outcome | Unsupported. The optimization only chooses a mathematical approximation. |

I found no fatal error within the theorem's stated hypotheses. This is not a formal proof certificate.

## Necessary assumptions and negative controls

1. **Convexity cannot be omitted.** The nonconvex set consisting of two orthogonal pure states has maximum entropy zero, but the best common pure-state overlap is only \(1/2\).
2. **All mixed environment inputs matter.** For SWAP, every pure environment produces a pure system output, yet the complete output set is all qubit states. No fixed pure target works well for all of them.
3. **The strict threshold matters.** For the full qubit state space, the minimum largest eigenvalue is \(1/2\), but the best pure worst-case overlap is zero. Each proposed pure target has an orthogonal state in the set.
4. **Equal ranks matter.** Let a two-dimensional environment be embedded into a three-dimensional output environment while the output system is exactly pure. The image projector has rank two; a pure-system projector tensored with the environment identity has rank three. Their norm distance is one despite zero output entropy. This can be completed to a unitary between input dimensions \(3\times2\) and output dimensions \(2\times3\).

These examples reject broader versions of the statement. They do not contradict the restricted theorem.

## Targeted numerical check

The new script checks the simpler matrix reduction directly:

- 12 convex hulls of complex density matrices, dimensions 2, 3, 5, and 8.
- Four analytic two-pure-state families approaching the \(1/2\) spectral threshold.
- The unequal-rank projector control, plus explicitly recorded analytic nonconvexity and threshold controls.

For each convex hull it computes a feasible mixture giving an upper bound on the true minimum largest eigenvalue. A pure witness gives a lower bound by its least overlap with any vertex. These bounds apply to the whole convex hull. The largest floating-point upper–lower gap was \(8.09\times10^{-8}\); all final optimizer runs reported success.

The first numerical attempt failed its convergence check and was rejected: its gap was about 0.0112. Returning the analytic gradient as a contiguous copied array resolved the numerical issue on the same deterministic inputs. No theorem tolerance was loosened to accept that run. The cause beyond that implementation change was not investigated.

These checks supplement, rather than repeat, the original 43 channel cases. Neither set of floating-point tests establishes originality or substitutes for independent review.

## Research value and stopping decision

**Keep:** the sharp restricted bound, its examples, and the shorter proof, as a modest technical result/application whose priority is unresolved.

**Do not claim:** a new mathematical framework, a hidden number class, a solution of the measurement problem, or a substantially new general entropy or dilation principle.

**Pause this branch:** further variations are not justified merely because they can generate more proofs. The next gate is independent assessment of whether the specific physical formulation contributes anything beyond this short standard reduction. No outreach or publication was performed.

## Subsequent research decision: continue testing the application

Calvin challenged the recommendation above: applying existing mathematics to an unresolved question is part of the research method he originally proposed. That is a valid distinction between novelty of a tool and novelty or usefulness of its application. The recommendation to pause is therefore superseded by a bounded continuation directed at the physical application. The correctness assessment and unresolved priority status are unchanged.

Rechecking Appendix B of Ormrod et al. confirms an actual correspondence: their Theorem B.1 concerns perfect survival for every environment preparation; the following discussion proposes a quantitative extension. Our all-environment entropy bound is a restricted quantitative answer in that direction. It does not require a stronger environment quantifier than that exact theorem.

However, the paper also discusses a predictability test using the maximally mixed environment. Small entropy for that one preparation is weaker than small entropy for every preparation. Our earlier dimension-dependent bound and exceptional-input example address this distinction; they do not justify silently replacing one hypothesis with the other.

The continuation gate is: does the application resolve a specifically identified part of the approximate physical problem under clearly matched assumptions, and has that application already been established? A familiar matrix theorem alone is neither a reason to abandon the application nor evidence that the application is important.

This remains separate from deriving one actual event. The original measurement objective is retained; identifying a stable mathematical alternative is not to be relabeled as actual occurrence. No new proof or numerical experiment is claimed in this decision update.
