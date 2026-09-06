# Event structures and a candidate stability theorem

Calvin Corbett's mathematical-structure and quantum-measurement investigation  
5 September 2026

**Status: working proof for specialist review.** A complete argument is supplied below for bounded self-adjoint observables in arbitrary von Neumann algebras. Numerical checks passed. Neither independent mathematical review nor literature priority has been established. This is a contribution candidate within the original investigation, not a claimed solution of quantum measurement.

Calvin supplied the originating question, research direction, prior-art requirement, and correction of the project's scope. ChatGPT supplied this literature comparison, construction, proof, and numerical checks.

## 1. The objective that this work must serve

The original objective is to search across fields for patterns in which a required operation exposes an inadequacy of the existing mathematical description, potentially forcing a new kind of object or a change of assumptions. Calvin's phrase “hidden imaginary number class” refers to this broader investigation of mathematical objects and their rules. The quantum measurement problem is the chosen application: explain an actual observed outcome.

Prior-art checking filters proposed research; it does not replace that objective. The earlier monitoring-paper correction remains a side result. Any subsequent calculation must explain what it contributes to the original question.

The branch examined here asks whether *approximate compatibility between a state and a measurement observable* requires an enlargement of the mathematical framework to become exact. A positive stability theorem would remove that particular motivation for new objects, while leaving the origin of individual events to be explained.

## 2. Plain-language result

I found a published conjecture about replacing an almost compatible state and observable with nearby, exactly compatible ones. The construction below addresses its bounded self-adjoint case in general quantum observable algebras, including algebras without an internal density-matrix description.

It changes the state slightly and rounds the observable into finite-resolution alternatives. The new state is exactly compatible with those alternatives. It preserves the probability distribution of the **original** observable exactly; consequently the rounded alternatives retain their original probabilities too.

This does not choose one alternative. Compatibility is a mathematical property of a probability description. An event occurring on an individual run needs additional explanation. In particular, the stronger ETH event criterion involves the **center of the centralizer**, whereas this theorem establishes membership in the centralizer. Section 6 makes this distinction explicit.

## 3. Prior work checked before constructing the proof

| Primary source | What is already provided | Relevance to this investigation |
|---|---|---|
| [Belavkin, *Quantum Causality, Stochastics, Trajectories and Information* (2002)](https://arxiv.org/abs/quant-ph/0208087) | An algebraic distinction between quantum quantities and classical records, with nondemolition conditions and filtering. | Adding a classical record algebra is established work; it cannot be presented as our newly discovered class. |
| [Finster, Fröhlich, Oppio and Paganini, *Causal Fermion Systems and the ETH Approach to Quantum Theory*, v2 (2020)](https://arxiv.org/html/2004.11785v2) | State-dependent event algebras and an actualization axiom. Section 3.1 explicitly raises the state–observable stability problem for general von Neumann algebras. | Supplies an identified mathematical gap in an event-based approach. |
| [Del Vecchio, Fröhlich, Pizzo and Ranallo, *Two Results in the Quantum Theory of Measurements* (2023)](https://arxiv.org/html/2312.00599v1) | Section 2.1, Remark (3), states the general-algebra conjecture, equations (10)–(12). Theorem 4.1 treats density operators on a separable Hilbert space. | The proposed extension below uses the conjecture's functional norm and general normal states. |
| [Wilkes, *Evolving Realities for Quantum Measure Theory* (2018)](https://arxiv.org/abs/1809.10427) | Evolving coevents describe allowed realities; the construction explicitly leaves their individual enactment/choice without a supplied mechanism. | A different mathematical ontology also encounters the selection question. |
| [Fröhlich and Pizzo, *The Quantum Mechanics of Experiments*, v2 (2026)](https://arxiv.org/html/2603.25335v2) | A more recent account of the ETH approach, dissipation, and stochastic evolution. | Checked as a recent follow-up; it did not supply a resolution of the particular stability conjecture in the material examined. |

The 2023 work was [published online on 21 December 2023](https://link.springer.com/chapter/10.1007/978-3-031-44988-8_9), pp. 143–158. Its proved estimate has a density-operator spectral-tail term and an operator-norm commutator hypothesis. The conjecture instead uses the norm of a functional. In a full matrix algebra, this is a **trace-norm** commutator hypothesis. These hypotheses must not be conflated.

The 2023 conjecture says “operator” in its statement. The proof below covers **bounded self-adjoint operators**, the observable case explicitly motivating the 2020 problem. It does not establish the literally unrestricted non-self-adjoint version.

## 4. Statement of the candidate theorem

Let \(M\) be a von Neumann algebra, \(\omega\) a normal state on \(M\), and \(X=X^*\in M\), with \(\|X\|\leq1\). Use the predual norm

\[
\varepsilon_X:=\sup_{\|A\|\leq1}|\omega([A,X])|.
\]

Suppose \(\varepsilon_X\leq\varepsilon\), where \(0<\varepsilon<1\). There exist a normal state \(\omega'\) on the **same** algebra and a finite-spectrum self-adjoint contraction \(X'=f(X)\in M\) such that

\[
\boxed{\omega'([A,X'])=0\quad\text{for all }A\in M,}
\tag{1}
\]

\[
\boxed{\|X'-X\|\leq\tfrac12\varepsilon^{1/4},\qquad
\|\omega'-\omega\|\leq
\left(4+\frac{12\log2}{\pi}\right)\varepsilon^{1/4}
<7\varepsilon^{1/4}.}
\tag{2}
\]

Moreover, the construction has the exact preservation property

\[
\boxed{\omega'(g(X))=\omega(g(X))
\quad\text{for every bounded Borel function }g.}
\tag{3}
\]

Thus the entire original spectral probability measure is preserved. In particular, every coarse bin has exactly its original weight.

The norm on states in (2) is the norm as bounded functionals on \(M\). For \(M=B(\mathcal H)\), it becomes trace norm, and \(\varepsilon_X=\|[\rho,X]\|_1\). It is not the operator norm of \([\rho,X]\).

If \(\varepsilon_X=0\), one can either use any positive upper bound \(\varepsilon\) to obtain finite-resolution approximants, or keep \(\omega'=\omega\) and \(X'=X\). The latter need not have finite spectrum.

## 5. Constructive proof

### 5.1 Smooth using a positive, band-limited kernel

Define

\[
k(t)=\frac{3}{2\pi}\left(\frac{\sin t}{t}\right)^4,
\qquad k_b(t)=\frac b4\,k\!\left(\frac{bt}{4}\right),
\]

with the continuous value at zero. These functions are nonnegative. The elementary integrals

\[
\int_{\mathbb R}\left(\frac{\sin t}{t}\right)^4dt=\frac{2\pi}{3},
\qquad
\int_0^\infty\frac{\sin^4 t}{t^3}dt=\log2
\]

give

\[
\int k_b(t)dt=1,\qquad
\int |t|k_b(t)dt=\frac{c_0}{b},
\qquad c_0:=\frac{12\log2}{\pi}.
\tag{4}
\]

For the Fourier convention \(\widehat k_b(u)=\int k_b(t)e^{itu}dt\), one obtains

\[
\widehat k_b(u)=h(|u|/b),\qquad
h(v)=
\begin{cases}
1-6v^2+6v^3,&0\leq v\leq\tfrac12,\\
2(1-v)^3,&\tfrac12<v<1,\\
0,&v\geq1.
\end{cases}
\tag{5}
\]

For example, (5) follows by convolving four uniform densities on \([-1,1]\) and applying Fourier inversion. In particular the transform vanishes at and outside \([-b,b]\).

Let

\[
\alpha_t(A)=e^{itX}Ae^{-itX},\quad
T_b(A)=\int_{\mathbb R}k_b(t)\alpha_t(A)dt,\quad
\psi=\omega\circ T_b.
\]

Because \(X\) is bounded, \(t\mapsto\alpha_t\) is norm continuous. The integral defines a normal unital completely positive map; equivalently it is the adjoint of the corresponding norm integral on the predual. Hence \(\psi\) is a normal state.

For any \(A\), differentiating \(\omega(\alpha_t(A))\) and using the definition of \(\varepsilon_X\) gives

\[
\|\omega\circ\alpha_t-\omega\|\leq\varepsilon|t|.
\]

Integrating and using (4),

\[
\|\psi-\omega\|\leq c_0\varepsilon/b.
\tag{6}
\]

Both \(T_b\) and its eventual composition with spectral pinching fix every \(g(X)\).

### 5.2 Why the spectral cutoff works in general algebras

Write \(E\) for the spectral measure of \(X\). If intervals \(I,J\) are separated by at least \(b\), then

\[
T_b(E(I)AE(J))=0\qquad(A\in M).
\tag{7}
\]

For a finite-spectrum \(X\), each such block is multiplied by \(\widehat k_b(\lambda-\mu)=0\), proving (7).

For a general bounded \(X\), approximate it in operator norm by finite-valued Borel functions \(X_n\) of \(X\). Choose the approximating partitions to respect the finitely many interval boundaries under consideration and representatives inside their respective intervals. They retain the separation between the relevant spectral blocks. For each \(t\),

\[
\|\alpha_t^{X_n}(A)-\alpha_t^X(A)\|
\leq2|t|\|X_n-X\|\,\|A\|.
\]

Consequently their filtered maps differ in norm by at most

\[
2c_0\|X_n-X\|/b,
\]

which tends to zero. The finite-spectrum zero-block identity passes to the limit.

This argument uses spectral projections and unitaries **inside \(M\)**. It neither assumes a trace on \(M\), approximates \(M\) by matrix algebras, nor replaces its normal state with an internal density operator. This is the step supporting the general-algebra claim.

### 5.3 Find boundaries carrying little state weight

Choose parameters \(0<b<L\). For a shift \(s\in[0,L)\), partition the real line into cells

\[
B_{j,s}=[s+jL,s+(j+1)L),\qquad E_{j,s}=E(B_{j,s}).
\]

Inside each cell retain the core

\[
I_{j,s}=[s+jL+b/2,s+(j+1)L-b/2),\qquad P_{j,s}=E(I_{j,s}).
\]

Let \(P_s=\sum_jP_{j,s}\) and \(Q_s=1-P_s\). Only finitely many projections are nonzero because \(X\) is bounded. The cores are separated by gaps of width \(b\).

As \(s\) ranges uniformly over one period, every spectral point falls in a boundary strip for a fraction \(b/L\) of that period. Applying ordinary Fubini to the spectral probability measure \(\omega(E(\cdot))\),

\[
\frac1L\int_0^L\omega(Q_s)ds=\frac bL.
\]

There is therefore a shift \(s\) satisfying

\[
q:=\psi(Q_s)=\omega(Q_s)\leq b/L.
\tag{8}
\]

The equality uses the exact preservation of functions of \(X\). Fix such a shift and suppress \(s\) from the notation.

### 5.4 Pinch the full state; do not postselect

Define the full spectral pinching map

\[
\mathcal E(A)=\sum_j E_jAE_j,
\qquad \omega'=\psi\circ\mathcal E.
\]

This is normal, unital and completely positive. No outcomes or boundary states are discarded, and no state normalization is needed.

Consider only for the error estimate the subnormalized positive functional

\[
\psi_P(A)=\psi(PAP).
\]

Equation (7) kills cross terms between distinct cores, so

\[
\psi_P\circ\mathcal E=\psi_P.
\tag{9}
\]

For any state \(\psi\) and projection \(P\) with \(\psi(1-P)=q\), the gentle-compression estimate is

\[
\|\psi-\psi_P\|\leq2\sqrt q.
\tag{10}
\]

For completeness, represent \(\psi\) by a unit vector \(\xi\) in its GNS representation. The two functionals are restrictions of the vector functionals for \(\xi\) and \(P\xi\). The trace norm of their difference on the full operator algebra is
\(\sqrt{q(4-3q)}\leq2\sqrt q\); restriction cannot increase the norm. Thus (10) does not require a trace on \(M\).

Using (9), (10) and contractivity of \(\mathcal E\),

\[
\begin{aligned}
\|\psi-\omega'\|
&=\|(\psi-\psi_P)-(\psi-\psi_P)\circ\mathcal E\|\\
&\leq2\|\psi-\psi_P\|\\
&\leq4\sqrt q\leq4\sqrt{b/L}.
\end{aligned}
\tag{11}
\]

Combining (6) and (11) proves the two-parameter bound

\[
\boxed{\|\omega'-\omega\|\leq c_0\varepsilon/b+4\sqrt{b/L}.}
\tag{12}
\]

### 5.5 Round the observable

Let \(x_j\) be the midpoint of \(B_j\), clipped to \([-1,1]\) for cells intersecting the spectrum, and put

\[
X'=\sum_jx_jE_j.
\]

Then \(X'\in M\) is a finite-spectrum self-adjoint contraction and

\[
\|X'-X\|\leq L/2.
\]

Since \(E_jX'=x_jE_j\),

\[
\omega'([A,X'])=\psi\!\left(\sum_jE_j[A,X']E_j\right)=0.
\]

Every \(g(X)\) is fixed by both \(\mathcal E\) and \(T_b\), proving (3). Finally choose

\[
L=\varepsilon^{1/4},\qquad b=\varepsilon^{3/4}.
\]

Equation (12) becomes (2), completing the argument. The exponent and numerical constant are not claimed optimal.

### A probability-preservation corollary

For every original coarse bin \(B_j\),

\[
\omega'(E_j)=\omega(E_j).
\]

More generally, for a Lipschitz function \(f\) on \([-1,1]\),

\[
|\omega'(f(X'))-\omega(f(X))|
\leq\operatorname{Lip}(f)L/2.
\]

The rounded output distribution is exactly the pushforward of the original distribution under the rounding function. Its Wasserstein-1 distance from the original distribution is therefore at most \(L/2\). These statements concern the probability law already supplied by \(\omega\); they do not derive that law from an individual selection mechanism.

## 6. What this tells us about the hidden-structure search

For the norm and observable class stated above, approximate state–observable compatibility can be replaced by exact compatibility **within the existing algebra**. If the proof withstands review, an enlargement of the algebra is not forced by this particular stability issue.

That still leaves two distinct requirements:

1. **Identify the physically relevant alternatives.** The theorem starts with an observable \(X\); it does not choose a preferred measurement quantity from the full physical dynamics.
2. **Explain the occurrence of one outcome.** A compatible probability description can still assign nonzero probabilities to multiple alternatives.

Here is a direct check against overclaiming. Set \(M=M_2(\mathbb C)\), \(\rho=I/2\), and \(X=Z\). Then \([\rho,Z]=0\), but the two spectral outcomes have weights \(1/2,1/2\). The centralizer of this state is all of \(M_2(\mathbb C)\); its center consists only of scalar matrices. Thus \(Z\) belongs to the centralizer but not its center. Equations (1)–(3) do not establish the stronger ETH event criterion or its actualization law.

Also, the construction chooses a shift and scales for a specified pair \((\omega,X)\). Although the map for a fixed choice is completely positive, the state-dependent prescription is not automatically one physical channel valid for all preparations. It supplies no time law, no unique event rate, and no general reference-system or relativistic consistency theorem for a proposed collapse dynamics.

The larger investigation should therefore continue at the interface between **dynamics, the choice of event algebra, and individual actuality**. A proposed new mathematical object must specify what it contributes at that interface. Replacing approximate commutation with exact commutation is insufficient by itself. This conclusion is a constraint on the search, not a substitution of its objective.

## 7. Checks completed

Run:

```bash
python3 verify_event_stability.py
```

Requires NumPy and SciPy. The script writes `event_stability_results.json`.

The run passed 53 matrix cases, including dimensions 2–128, dense spectra, near-degenerate coherent states, and a direct-sum algebra. Thirteen cases had nonzero boundary-strip weight. The largest corrected commutator residual was approximately \(8.49\times10^{-16}\).

The checks verify:

- Fourier normalization, support and first-moment constants by independent quadrature with explicit tail envelopes;
- positivity and normalization of both constructed states;
- preservation of the original spectral probabilities;
- each separate norm estimate used in the proof;
- the corrected commutator in the original matrix basis.

| Deliberately invalid shortcut | What the control shows |
|---|---|
| Pinch at a fixed boundary even when eigenvalues nearly coincide | A commutator of trace norm \(10^{-10}\) can accompany a state change of trace norm 1. Boundary selection matters. |
| Use a sharp box as the frequency multiplier | A three-dimensional output acquires an eigenvalue about \(-0.1381\). A cutoff alone does not ensure positivity. |
| Smooth and round without the final pinching | A test retains a corrected commutator of trace norm 0.14375. |
| Replace the predual norm by matrix operator norm | A tensor-diluted example has operator norm 0.0078125 but trace norm 2. |
| Treat exact compatibility as a selected event | The maximally mixed qubit retains two outcomes and has a trivial center of its centralizer. |

These numerical checks support the finite implementations and the constants. **They do not prove the general-algebra result.** That claim rests on the argument in Section 5, especially the spectral-filter limit and normality of the maps.

## 8. Contribution and search ledger

| Item | Status |
|---|---|
| Calvin's cross-field search for forced mathematical structures | Prior user research; retained as the main objective. |
| Event algebras, coevents, nondemolition filtering, spectral pinching | Established ingredients; no novelty claim. |
| General normal-state stability question | Explicitly posed in the 2020 source and conjectured in the 2023 source. |
| Construction in Section 5, including exact spectral-law preservation | Current contribution candidate; full working argument and reproducible checks supplied. |
| Bounded self-adjoint case in arbitrary von Neumann algebras | Scope actually addressed by the proof. |
| Unrestricted non-self-adjoint conjecture; unbounded operators | Not established here. |
| New mathematical class or an actual-outcome mechanism | Not established here; original research remains active. |

Prior-art searches on 5 September 2026 included the exact 2023 title and arXiv identifier; the author names with “conjecture”; and combinations of “normal state,” “von Neumann algebra,” “almost commuting,” “centralizer,” “self-adjoint,” “trace norm,” “spectral smoothing,” and “commuting approximants.” The 2020 formulation, 2023 theorem/conjecture and publication metadata, and a 2026 ETH follow-up were inspected. Related state-weighted orthogonalization and almost-commuting-operator literature was screened.

No matching general-algebra resolution was located in these targeted searches. This is **not** a comprehensive citation-network search or a proof of priority. Before asserting a new theorem publicly, a specialist should check the proof and compare it with the operator-algebra perturbation literature. The centralizer-versus-center distinction and the self-adjoint restriction must remain visible in any summary.

## 9. Review targets and the next scientific question

A hostile mathematical check should attack: (a) the operator-norm passage from finite spectral step functions to the cutoff identity in (7); (b) normality and exact spectral-law preservation; (c) the GNS gentle-compression bound for general algebras; and (d) the scope match to the published conjecture. The ordinary operator-norm hypothesis of the 2023 density-matrix theorem must not be substituted for the functional-norm hypothesis used here.

The next physics question remains: **what principle or dynamics makes a particular event algebra physically distinguished and one of its alternatives actual?** The theorem above deals with the consistency of alternatives. It does not supply the act of selection, and it does not justify assuming an already realized record to explain that record.
