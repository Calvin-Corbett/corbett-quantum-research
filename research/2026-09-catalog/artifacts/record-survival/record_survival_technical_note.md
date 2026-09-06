# Imperfect survival: a candidate quantitative extension

Calvin Corbett's measurement / forced mathematical structure investigation  
Working argument developed with ChatGPT, 5 September 2026

**Later audit update (5 September 2026):** The bound survived a targeted internal audit, but its central step reduces to a short application of standard spectral optimization (Lewis, 1996). Treat it as a modest technical application with unresolved priority. No independent review or progress on actual outcome selection is established. See [survival_audit.md](../survival-audit/survival_audit.md) for the shorter proof, sources, and stopping decision.

**Status:** A proof is supplied below, with analytic extremal examples and numerical checks. Independent review and literature priority have not been established. This is a restricted result about the survival of one pure state, not a solution of quantum measurement or of the full approximate-event-algebra problem.

## Why this branch belongs to the original investigation

Calvin's objective is to investigate whether a failure in the mathematical description of quantum measurement forces additional structure or changed assumptions. The earlier state–observable stability argument did not identify a preferred event algebra or actualize an outcome. This branch asks what an imperfect interaction permits to remain well defined, uniformly over its surroundings. That is a prerequisite for a reliable measurement description.

The target is the approximate version of Theorem B.1 in [Ormrod, van der Lugt, Yīng, and Korbicz, *Decoherence without the state*](https://arxiv.org/html/2605.07090v1), expressly raised in Appendix B and §9. Their exact condition is that the evolved rank-one system projector remains local to the output system. We quantify proximity to that condition. We do not prove that a family of such approximate objects forms a preferred commutative algebra.

## Setup and result

Let

\[
U:\mathcal H_S\otimes\mathcal H_F\longrightarrow
\mathcal H_T\otimes\mathcal H_G
\]

be unitary, with finite dimensions
\(\dim S=\dim T=m\ge2\), \(\dim F=\dim G=d\).
Fix a unit vector \(\psi\in S\), write \(P_\psi=|\psi\rangle\langle\psi|\), and define

\[
Wf=U(\psi\otimes f),\qquad
\Lambda(\sigma)=\operatorname{Tr}_G(W\sigma W^*),\qquad
Q=WW^*=U(P_\psi\otimes I_F)U^*.
\]

The maximization below includes **all density operators** on \(F\), not merely pure states:

\[
s_*:=\max_{\sigma\in\mathcal D(F)}S(\Lambda(\sigma)).
\]

Use natural logarithms and binary entropy
\(h(x)=-x\log x-(1-x)\log(1-x)\).
Its inverse \(h^{-1}\) is the increasing branch on \([0,1/2]\).
Define the survival error by

\[
r:=\min_{\|\phi\|=1}
\|Q-P_\phi\otimes I_G\|.
\]

**Candidate theorem.** If \(s_*<\log2\), then

\[
\boxed{r^2\le h^{-1}(s_*).}
\]

There is one \(\phi\), independent of the environment input, such that

\[
\langle\phi|\Lambda(\sigma)|\phi\rangle
\ge1-h^{-1}(s_*)\quad\text{for every }\sigma.
\]

The forward bound is independent of both dimensions and is attained by the family below. If \(r^2\le1/2\), a converse bound is

\[
s_*\le h(r^2)+r^2\log(m-1).
\]

Consequently, for a qubit output (\(m=2\)) and \(s_*<\log2\), the relation is exact:

\[
\boxed{r^2=h^{-1}(s_*).}
\]

The strict threshold matters. The SWAP example below has \(s_*=\log2\) and \(r=1\).

## Proof of the uniform bound

We first establish a lemma about a compact convex set \(\mathcal C\) of finite-dimensional density matrices. Suppose its maximum entropy is \(s<\log2\). Then there exists one rank-one projector \(P\) such that

\[
\operatorname{Tr}(P\rho)\ge1-h^{-1}(s)
\quad\text{for every }\rho\in\mathcal C.
\]

Choose an entropy maximizer \(\tau\in\mathcal C\). Its support contains the support of every member of \(\mathcal C\): otherwise mixing in a state with weight outside that support gives a positive \(-t\log t\) contribution that increases entropy for sufficiently small \(t\). Work on this common support.

If \(s=0\), convexity implies that \(\mathcal C\) is a singleton pure state, proving the claim. Otherwise let the largest eigenvalue of \(\tau\) be \(1-a\), with eigenprojector \(P\). Since \(S(\tau)\ge-\log\lambda_{\max}(\tau)\), we have \(0<a<1/2\). Grouping the other eigenvalues gives

\[
h(a)\le s,\qquad a\le\eta:=h^{-1}(s)<1/2.
\]

For any \(\rho\in\mathcal C\), the one-sided derivative of entropy on the segment from \(\tau\) to \(\rho\) is nonpositive. Thus

\[
-\operatorname{Tr}(\rho\log\tau)\le S(\tau)=s.
\]

Every other eigenvalue of \(\tau\) is at most \(a\). Setting \(q=\operatorname{Tr}((I-P)\rho)\) therefore gives

\[
(1-q)[-\log(1-a)]+q[-\log a]\le s,
\]

and hence

\[
q\le f_s(a):=
\frac{s+\log(1-a)}{\log((1-a)/a)}.
\]

On \(0<a\le\eta\),

\[
f_s'(a)=
\frac{s-h(a)}{a(1-a)[\log((1-a)/a)]^2}\ge0.
\]

It follows that \(q\le f_s(\eta)=\eta\), proving the lemma.

Apply it to the compact convex output set \(\mathcal C=\Lambda(\mathcal D(F))\). For the resulting \(\phi\), with \(R=P_\phi\otimes I_G\), the uniform inequality says

\[
W^*(I-R)W\le\eta I_F.
\]

Both \(Q\) and \(R\) are orthogonal projections of rank \(d\). Their principal-angle identity is

\[
\|Q-R\|^2=\|W^*(I-R)W\|.
\]

For example, this follows by expressing their ranges in principal-vector pairs; the corresponding block of \(Q-R\) has eigenvalues \(\pm\sin\theta_j\), while \(W^*(I-R)W\) has eigenvalues \(\sin^2\theta_j\). This proves the bound on \(r\).

For the converse, take a minimizing \(\phi\). Every output has weight at most \(r^2\) outside \(\phi\). Dephasing into the \(\phi\) direction and its orthogonal complement can only increase entropy, so an output with outside weight \(q\) has entropy at most \(h(q)+q\log(m-1)\). This is increasing for \(0\le q\le1/2\). The converse follows. Combining both inequalities gives the qubit equality.

## Operational consequences

With \(\eta=h^{-1}(s_*)\), the same \(\phi\) controls causal leakage:

\[
\sup_{\|N_G\|\le1}
\|[Q,I_T\otimes N_G]\|\le2\sqrt\eta.
\]

Indeed \(R\) commutes with each environment operator, so replace \(Q\) in the commutator by \(Q-R\).

The statement can also include an arbitrary reference entangled with \(F\). Set \(B=(\langle\phi|\otimes I_G)W\). Since \(B^*B\ge(1-\eta)I_F\) and input and output environment dimensions agree, its polar decomposition is \(B=V|B|\), with \(V:F\to G\) unitary. Let \(W_0=|\phi\rangle\otimes V\). Then

\[
W_0^*W=|B|\ge\sqrt{1-\eta}\,I_F.
\]

For any pure input including a reference, the two output vectors have overlap at least \(\sqrt{1-\eta}\). Their trace-norm distance is at most \(2\sqrt\eta\). Convexity gives the same bound for mixed inputs. Thus one common product isometry approximates the restricted interaction even with a reference. This does not show that the original interaction acts this way on other system inputs.

## Sharpness and the failure of an average witness

For \(m=2,d\ge2\), rotate only the two joint basis vectors \(|0,0\rangle\) and \(|1,1\rangle\) through angle \(\theta\), leaving their orthogonal complement unchanged. Restrict this unitary to initial system state \(|0\rangle\):

\[
W|0\rangle_F=\cos\theta|0,0\rangle+\sin\theta|1,1\rangle,
\qquad
W|j\rangle_F=|0,j\rangle\ (j\ge1).
\]

Put \(b=\sin^2\theta\). For \(0\le b<1/2\), every output has population \(b\sigma_{00}\le b\) in system state \(|1\rangle\), so its entropy is at most \(h(b)\). Input \(|0\rangle\langle0|_F\) attains that value: \(s_*=h(b)\).

Choosing \(\phi=|0\rangle\) gives \(r\le|\sin\theta|\). For any \(\phi\), evaluate the compression of \(Q\) on \(\phi\otimes|0\rangle_G\): its expectation is \(\cos^2\theta|\langle0|\phi\rangle|^2\le\cos^2\theta\). The equal-rank projection identity gives the reverse inequality. Therefore

\[
r^2=b=h^{-1}(s_*),
\]

so the theorem's forward bound is sharp.

Now consider only the maximally mixed environment witness
\(\bar\rho=\Lambda(I_F/d)\). If \(a_{\rm mix}=1-\lambda_{\max}(\bar\rho)\), choosing its top eigenvector and summing the principal-angle deficits gives

\[
r^2\le\min\{1,d\,a_{\rm mix}\}.
\]

When \(S(\bar\rho)<\log2\), this implies
\(r^2\le\min\{1,d\,h^{-1}(S(\bar\rho))\}\).
The factor \(d\) is necessary. In the rotation family,

\[
\bar\rho=\operatorname{diag}(1-b/d,b/d),\qquad r^2=b.
\]

At \(\theta=\pi/2\) and \(d\ge3\), the witness entropy is \(h(1/d)\to0\) although \(r=1\). One initial environment basis state changes the system to \(|1\rangle\); the other \(d-1\) states leave it at \(|0\rangle\). For \(d=10^6\), the witness entropy is about \(0.0000213743\) bits and its \(|1\rangle\) probability is one in a million, while the exceptional input changes the system completely. The million-dimensional value is evaluated analytically, not by constructing a million-dimensional matrix.

There is a second necessary distinction: testing only pure environment inputs also fails. For two-qubit SWAP, every pure environment input gives a pure system output, yet the maximally mixed environment gives entropy \(\log2\), and \(r=1\). Mixtures cannot be dropped from the hypothesis.

## What the result does not establish

- Survival of one supplied pure state does not identify the physical set of alternatives. The output \(\phi\) can differ from the input \(\psi\).
- Survival does not imply creation of a record. The identity interaction has zero survival error and conveys no system information into the environment.
- Separate approximations for several projectors have not been shown to fit one common orthogonal decomposition, one controlled interaction, or one consistent history set.
- No outcome-selection law, Born-rule derivation, collapse rate, relativistic model, or new class of numbers follows.
- The argument is finite-dimensional. It does not inherit the arbitrary-von-Neumann-algebra scope of the earlier state–observable result.
- The entropy maximization chooses a mathematical witness; it is not an additional physical state postulate or an actualization mechanism.

## Prior-art comparison and search limits

| Work checked | Boundary for this note |
|---|---|
| [Ormrod et al., 2026, Appendix B](https://arxiv.org/html/2605.07090v1) | Exact survival criterion and the explicitly proposed approximate extension. Our candidate supplies a sharp quantitative bound for a single rank-one projector. |
| [Kretschmann, Schlingemann, and Werner, 2006/2008](https://arxiv.org/abs/quant-ph/0605009) | Dimension-independent continuity of channel dilations and information–disturbance are established. Our polar-decomposition consequence is not a claim to have discovered these general ideas. |
| [Bény and Oreshkov, 2010](https://arxiv.org/abs/0907.5391) | General approximate error correction and worst-case recovery criteria already exist; no broad novelty claim in that area is made. |
| [Gour and Wilde, 2021](https://arxiv.org/abs/1808.06980) | Their channel entropy is a different quantity from the unrestricted maximum output von Neumann entropy used here. |
| [Strasberg et al., 2026](https://arxiv.org/abs/2601.19703) | Approximate histories and their distinguishable records are already under study. This note does not derive that program anew. |

Additional screening included the [2026 modified KSW result](https://arxiv.org/abs/2606.16418) and the [July 2026 approximate error-set paper](https://arxiv.org/abs/2607.22995), the latter at abstract level. Searches covered approximate potential accessibility, the predictability sieve, low maximum output entropy, proximity to pure replacement channels, and convex low-entropy sets. No matching statement of the boxed bound was found in this targeted pass. This is not a comprehensive citation search or proof of priority; the argument uses standard entropy optimization and projection geometry.

## Verification

Run `python3 record-survival/verify_record_survival.py` from the parent directory. NumPy and SciPy are required. The script fixes its random seed and writes `record_survival_results.json`.

All assertions passed for 16 extremal examples and 27 generic perturbed interactions, with system dimensions 2–4. The extremal examples also use environment dimensions up to 32. Checks include projection identities, the sharp entropy relation, causal commutators, reference-entangled inputs, the necessary dimension factor, the SWAP counterexample, and the identity counterexample.

The generic cases optimize over the full input Bloch ball, including mixed states. They also use the independent variational upper bound

\[
s_*\le\lambda_{\max}\bigl(\Lambda^*(-\log\tau)\bigr)
\]

for a full-support output \(\tau\), so an optimizer's returned value is not silently assumed to be the exact maximum. Three optimizations did not return a convergence success flag; the variational bound was used in all 27 cases. The largest numerical upper–lower entropy gap was \(8.743\times10^{-6}\) nats. The extremal relation's largest residual was \(7.22\times10^{-16}\). These are floating-point checks, not interval-certified proofs.

## Next question tied to measurement

Can several approximately surviving alternatives, together with a quantitatively specified ability to record their labels, be approximated by one common measurement structure while controlling errors across several times? A useful answer must state which assumptions give a common basis and which merely protect individual states. That question requires a fresh check against approximate broadcasting, error correction, and histories literature before any novelty claim. Even a positive result would leave the actual selection of one outcome to be explained.
