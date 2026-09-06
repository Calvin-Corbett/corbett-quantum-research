# Selector research: prior literature and a concrete equation audit

4 September 2026 | Research note for Calvin Corbett

**Finding:** the recent single-outcome calculation is an application of established quantum measurement and filtering theory. There is also close prior work on entangled auxiliary detectors in collapse models. No new solution to quantum measurement, physical hidden messaging system, or literature priority has been established here.

The literature check led to a narrower, reproducible finding: the averaged monitoring equation printed in a 2026 gravity paper appears inconsistent with its claimed entanglement formula. The calculation below identifies the discrepancy precisely. It has not received independent human review, and whether this criticism has already been made remains unknown.

Calvin supplied the research objective and existing selector framework. The assistant located and compared the sources, developed the calculations below, and wrote and ran the verification code.

## 1. What has already been done

This audit focuses on the recent `measurement_step.md` derivation and the proposed shared-control direction. It is not an exhaustive originality assessment of every theorem in the repository.

| Recent idea or proposed direction | Primary literature and actual overlap | Status for this project |
|---|---|---|
| Repeated weak measurements approach one pointer outcome, with Born weights | [Bauer and Bernard (2011)](https://arxiv.org/abs/1106.4953) prove convergence for repeated nondemolition measurements under distinguishability assumptions. [Bauer, Benoist and Bernard (2012 preprint; 2013 publication)](https://arxiv.org/html/1206.6045v1) develop the continuous limit, likelihoods, convergence rates, and unresolved sectors. | Established program. These results assume the measurement statistics; they do not explain why one actual record exists. |
| One average master equation permits informative collapse and non-collapsing random phases | [Szigeti et al. (2014)](https://arxiv.org/abs/1401.4493) give the no-knowledge monitoring limit. [Gaona-Reyes, Altamura and Bassi (2025; revised preprint April 2026)](https://arxiv.org/html/2502.19268v3) explicitly study the homodyne family and the distinction between conditional quantities and ensemble observables. | The main contrast in our qubit example is already known. |
| Our deterministic accumulated-information criterion, including a schedule with finite total information | The Gaussian likelihood machinery in [Bauer, Benoist and Bernard](https://arxiv.org/html/1206.6045v1) supplies the relevant framework. Our time-dependent scalar criterion follows by deterministic time change of the likelihood ratio. | A worked corollary. I did not locate the exact schedule verbatim; that does not establish novelty. |
| Generalizing outcome convergence beyond the toy qubit | [Schmolke (2025 preprint)](https://arxiv.org/abs/2506.10873) studies the asymptotic states of finite-dimensional continuously monitored systems, including complete and incomplete localization. | There is already a broader research program. Our fixed-basis result should not be advertised as its general solution. |
| Classifying when different measurements give the same trajectories | [Brown, Macieszczak and Jack (2025)](https://arxiv.org/abs/2503.09261) characterize gauge freedoms for jump unravelings, including stronger requirements when records are retained. | A close comparison source, with a specific jump-measurement scope. |
| Collapse represented using additional quantum degrees of freedom | [Tilloy and Wiseman (2021)](https://arxiv.org/abs/2105.06115) construct Bohmian-like representations of the non-Markovian collapse models they consider. | This is prior art already recognized by the project. It does not automatically identify every conditioned dilation with their construction. |
| Collapse models with entangled auxiliary detectors | [Tilloy and Diósi (2016), Appendix A.3](https://arxiv.org/pdf/1509.08705), explicitly use initially entangled probes in the repeated-interaction picture. Their [2017 paper](https://arxiv.org/pdf/1706.01856), discussion surrounding Eqs. 6–9, connects the monitoring kernel to detector entanglement and the failure of an LOCC restriction. | Directly relevant prior art. The broad claim that nobody has constructed anything in this direction is unsupported. |

Some of this literature and much of the borrowed machinery were already acknowledged by the project. This check establishes specific overlaps with our latest extension; it does not mean every source was previously unknown to Calvin.

Gaona-Reyes et al.'s operational restriction must be stated carefully: one cannot extract arbitrary nonlinear functions of an unknown conditional state from the system's density matrix alone. Access to an identified measurement procedure and its record is additional information. The paper does not license the blanket statement that different record-resolved instruments are impossible to distinguish.

## 2. What changes in the project's open questions

[OPEN-ITEMS.md, item 7](https://github.com/Calvin-Corbett/corbett-quantum-research/blob/dc393a25f725a49fafa1327994c934ab77b09b57/OPEN-ITEMS.md) asserts an absence of previously constructed collapse models with quantum shared control. The 2016–2017 detector constructions make that an unsafe historical premise.

The precise remaining task is to translate those models into the project's definitions. Specify the realized system, the auxiliary resource, the accessible records, and which event-locality conditions are imposed. An entangled detector representation alone does not prove that a quantum resource is necessary in every alternative representation. Conversely, a classical-noise representation of an averaged channel need not reproduce its record-resolved instrument. Whether an auxiliary belongs inside or outside the declared realized state also changes how C′ applies.

These are Newtonian gravity models. Their existence does not establish the full relativistic or spacelike intervention conditions of the selector framework.

The foundational gap remains visible in [Working Statement v3, Section 4](https://github.com/Calvin-Corbett/corbett-quantum-research/blob/dc393a25f725a49fafa1327994c934ab77b09b57/selector-statement-v3.md): realized states are part of the initial definition, A2 supplies Born measurement rules, and R1–R2 assume readable records. A classification made under those premises cannot by itself derive the actuality of one outcome. A detector dilation is a mathematical representation, not observational evidence that such detectors physically exist.

## 3. Continuing the work: an apparent inconsistency in a 2026 paper

[Feng, Vedral and Marletto, Physical Review D 113, 104055 (26 May 2026)](https://journals.aps.org/prd/pdf/10.1103/83rl-nygv) argue that hidden monitoring can generate entanglement without gravitational feedback. Section IV.B, Eqs. 11–13, provides a proposed calculation. The same equations appear in [arXiv v3, revised 16 April 2026](https://arxiv.org/html/2503.19774v3).

**Our audit concerns the averaged, monitoring-only equation actually printed in Eq. 11, with H = 0.** It does not concern an individual state conditioned on a detector result, nor the complete monitoring-plus-feedback dynamics.

### 3.1 An exact obstruction for the printed averaged dynamics

Consider finitely many commuting Hermitian mass observables of the form

$$M_\alpha=A_\alpha\otimes I+I\otimes B_\alpha$$

and a real symmetric positive semidefinite matrix $C$. The averaged generator

$$\mathcal L(\rho)=-\frac12\sum_{\alpha,\beta}C_{\alpha\beta}[M_\alpha,[M_\beta,\rho]]$$

has a simple realization. Let $X_t$ be a mean-zero Gaussian vector with covariance $tC$, and set

$$U(X_t)=\exp\left(-i\sum_\alpha X_{t,\alpha}M_\alpha\right).$$

Commutativity and the Gaussian characteristic function give

$$e^{t\mathcal L}(\rho)=\mathbb E\left[U(X_t)\rho U(X_t)^\dagger\right].$$

Each unitary factorizes:

$$U(X_t)=U_A(X_t)\otimes U_B(X_t).$$

It follows exactly, for every time, that this channel preserves separability. For a product input, each term of the average is a product state; mixtures of such inputs remain separable. Correlations in the classical Gaussian vector do not change that argument.

This is the standard random-phase representation, applied here as an audit. In the paper's four-state position idealization, the smeared Coulomb overlap kernel is a positive semidefinite matrix. Its positivity follows from the positive Fourier kernel $4\pi e^{-\sigma^2|k|^2}/|k|^2$, or by viewing the overlaps as a Gram matrix of smeared densities. The printed monitoring generator therefore lies in the class above.

**Consequence: the monitoring-only averaged state cannot acquire entanglement from the specified product input.** This conclusion is analytical; the numerical examples below only check its implementation.

### 3.2 Locate the discrepancy in first-order perturbation theory

Use the paper's geometry: the first particle's positions are $-a/2,+a/2$ and the second's are $d-a/2,d+a/2$. Let

$$f(z)=\begin{cases}\operatorname{erf}(z/(2\sigma))/z,&z\ne0,\\1/(\sigma\sqrt\pi),&z=0,\end{cases}$$

and introduce our shorthand

$$A=f(0)-f(a),\qquad B=f(d-a)+f(d+a)-2f(d),\qquad g=Gm^2/\hbar.$$

Start with $\rho_0=|++\rangle\langle++|$. Transpose subsystem B and project $\dot\rho_0^{T_B}$ onto the zero eigenspace of $\rho_0^{T_B}$. In the ordered basis $|+-\rangle,|-+\rangle,|--\rangle$, direct evaluation of the printed generator gives

$$P\dot\rho_0^{T_B}P=\frac g8\begin{pmatrix}2A&B&0\\B&2A&0\\0&0&0\end{pmatrix}.$$

Its eigenvalues are

$$0,\qquad\frac g4(A+B/2),\qquad\frac g4(A-B/2).$$

The covariance of the two mass-density differences is the positive semidefinite matrix

$$\begin{pmatrix}2A&-B\\-B&2A\end{pmatrix},$$

so $|B|\le2A$. Every projected eigenvalue is nonnegative.

The quantity labeled as negativity in the paper's Eq. 13 is $\Delta t$ times the **plus** eigenvalue above. That eigenvalue is nonnegative; negativity instead sums the absolute values of **negative** eigenvalues of the partial transpose. Thus the stated identification does not follow from the preceding equation.

There is also a transparent limiting check. As $d\to\infty$, $B\to0$ and the channel becomes independent local dephasing. The proposed Eq. 13 remains positive when $a>0$, whereas local dephasing cannot entangle an initially separable pair.

### 3.3 Exact finite-time calculation and controls

Label the four possible spatial sites $A_-,A_+,B_-,B_+$. Set $F_{ij}=f(|x_i-x_j|)$ and let $o_z$ encode the two occupied sites for computational basis state $z$. In units $g=1$, the exact monitoring-only solution is

$$\rho_{zz'}(t)=\rho_{zz'}(0)\exp\left[-\frac t4(o_z-o_{z'})^TF(o_z-o_{z'})\right].$$

This integrates the printed generator, avoiding a nonpositive Taylor approximation. The code checks the coordinate formula against an independent evaluation of the double commutators.

| $a$ | Center distance $d$ | $\sigma$ | $t$ | Exact negativity | Printed Eq. 13 |
|---:|---:|---:|---:|---:|---:|
| 1 | 5 | 1 | 0.1 | 0 | 0.001287946793 |
| 1 | 1000 | 1 | 0.1 | 0 | 0.001092242668 |
| 0.125 | 0.5 | 1 | 1 | 0 | 0.000019864411 |

The five independent overlap coefficients in the projected matrix were checked with exact rational arithmetic. All numerical states were checked for trace and positivity. A Bell state gives negativity $1/2$, confirming that the partial-transpose calculation detects entanglement.

A more relevant control uses the complete DP dynamics in [Trillo and Navascués (2025), Eqs. 10–11](https://arxiv.org/html/2411.02287v2). Their example has branch separation $1/8$ and interparticle gap $3/8$, hence center distance $1/2$ in the coordinates above. Including its feedback-induced Hamiltonian and additional decoherence gives negativity $0.00009575597763$ at $t=1$ in the same units. Removing the Hamiltonian while retaining the doubled decoherence gives zero.

This control confirms the limitation: the monitoring-only argument does **not** rule out entanglement in the complete DP model.

A warning specific to this calculation: a first-order matrix $\rho_0+t\mathcal L(\rho_0)$ need not remain positive at finite $t$. Its small negative eigenvalues can be truncation artifacts. The verification records that behavior but does not count it as physical entanglement.

## 4. Why conditional and averaged states must stay distinct

An elementary example makes the distinction explicit. Define parity projectors

$$P_e=(I+Z\otimes Z)/2,\qquad P_o=(I-Z\otimes Z)/2.$$

The instrument $\{P_e,P_o\}$ takes $|++\rangle$ to an entangled Bell state conditional on either result. Each result has probability $1/2$. Ignoring the result gives

$$P_e\rho P_e+P_o\rho P_o=\frac12\left[\rho+(Z\otimes Z)\rho(Z\otimes Z)\right].$$

That average is implementable with a shared classical coin and local phase flips. It preserves separability. The conditional states have negativity $1/2$; their average for this input has negativity zero.

An implementation of the full instrument can use a pre-shared Bell pair of probes, local controlled-NOT couplings from each system qubit to its probe, and local probe measurements. The two probe bits jointly reveal the parity. No message needs to travel during the local operations; combining the records is a separate step. The shared entanglement is an explicit resource. This is a worked quantum-information example, with no novelty claim.

The implication for the selector project is concrete: **an averaged channel does not specify the resources required to reproduce its particular record-resolved instrument.** Once a record is used for feedback, replacing the instrument by another one with the same average need not preserve predictions. This explains why the monitoring-only representation cannot simply be substituted into the full gravity model.

It also explains what this audit does not prove. Entangled conditional states remain possible. The actual existence of a unique record is still assumed in the conditional description. Neither statement resolves the measurement problem.

## 5. Status and reproduction

- **Prior art established:** the basic convergence program, no-knowledge contrast, and entangled-detector representations predate this session.
- **Calculation established within the printed model:** the monitoring-only averaged channel preserves separability; Eq. 13 matches a nonnegative projected eigenvalue rather than a negativity.
- **Research lead:** reconcile Eqs. 11–13 with the intended conditional or unconditional claim. A response should supply the intended state, conditioning record, and generator so the comparison can be made on identical assumptions.
- **Not established:** originality of this criticism, a judgment on every claim in the 2026 paper, a universal classification of gravity models, or a solution to quantum measurement.

Targeted searches for the paper's title, arXiv identifier, DOI, conditional/averaged distinctions, and corrections did not locate an explicit correction of this equation. That search result is not proof that none exists.

The accompanying `verify_monitoring_audit.py` requires Python 3, NumPy, and SciPy. Run:

```bash
python3 verify_monitoring_audit.py
```

It writes `monitoring_audit_results.json`. All asserted exact coefficient identities, physical-state checks, and positive/negative controls passed. The analytical argument, not a parameter sweep, supports the general conclusion in Section 3.1.

The files are a review package. No repository changes, publication, or author correspondence were performed.
