# A correction candidate for the monitoring-only entanglement calculation

4 September 2026 | Calvin Corbett's selector research

**Status:** a reproducible correction to a calculation as printed, using established measurement theory. The algebra and numerical checks below have been completed. Independent physicist review and literature priority remain unconfirmed.

The target is Section IV.B, Eqs. 11–13 of [Feng, Vedral and Marletto, Physical Review D 113, 104055 (2026)](https://journals.aps.org/prd/pdf/10.1103/83rl-nygv). The scope is two position qubits, their specified product-superposition input, no kinetic Hamiltonian, and the monitoring stage alone. The complete gravity-plus-feedback dynamics is a different calculation.

Calvin set the research objective and required prior-art checks. The assistant performed the source comparison, derivation, and computational verification. This note is an addition to the earlier literature audit.

## 1. Literature check before this continuation

The general distinction between entanglement of an averaged state and average entanglement of conditional trajectories is established. [Vogelsberger and Spehner (2010)](https://arxiv.org/html/1006.1317v3), especially the introduction and Section II, make the distinction explicit. [Guevara and Viviescas (2014)](https://arxiv.org/html/1404.1959v1), Sections II–III, develop analytical methods for conditional two-qubit entanglement. Our calculation uses those standard concepts; no new general monitoring theory is claimed.

The specific entangled-detector construction also predates the target paper: [Tilloy and Diósi (2016), Appendix A.3](https://arxiv.org/pdf/1509.08705), explicitly discuss entangled probes and correlated records. Their [2017 paper](https://arxiv.org/pdf/1706.01856) distinguishes the monitoring generator from the generator after feedback.

For the target paper, I inspected [v1](https://arxiv.org/html/2503.19774v1), [v2](https://arxiv.org/html/2503.19774v2), [v3](https://arxiv.org/html/2503.19774v3), and the published PDF. The earlier versions used a different entanglement expression. The published version retains the v3 equation being audited. The [arXiv record](https://arxiv.org/abs/2503.19774) lists v3 as the latest revision; v3 was submitted 16 April 2026 (arXiv submission history; the v3 manuscript is dated 17 April 2026). The journal publication is dated 26 May 2026. An earlier version of this note recorded a "24 August 2026" v3 header date; that date appears nowhere in the v3 record and is withdrawn (it matches the manuscript date of Wen arXiv:2509.19377v3, most likely a mix-up).

Targeted searches using the title, arXiv identifier, DOI, and combinations of “correction,” “erratum,” “negativity,” “conditional,” and “averaged” did not locate a specific published correction. No erratum was identified on the journal landing page. A separate Crossref metadata request was unsuccessful. This was a focused search, not an exhaustive examination of every citing document or unpublished exchange. **Absence of a located correction is not a priority claim.**

The reason to continue here is the demonstrable error in the stated calculation, not a claim that conditional entanglement is an unexplored phenomenon.

## 2. Correct results, with the quantities separated

Use the paper's two alternative positions per particle: $-a/2,+a/2$ for particle A and $d-a/2,d+a/2$ for particle B. Thus $d$ is the center distance, not the gap between the closest alternatives. Define

$$f(z)=\begin{cases}\operatorname{erf}(z/(2\sigma))/z,&z\ne0,\\1/(\sigma\sqrt\pi),&z=0,\end{cases}$$

$$A=f(0)-f(a),\qquad B=f(d-a)+f(d+a)-2f(d),\qquad g=Gm^2/\hbar.$$

Here $A$ and $B$ are scalar coefficients, distinct from the particle labels. Positive semidefiniteness of the smeared mass-density kernel implies $|B|\le2A$. Negativity uses the convention

$$\mathcal N(\rho)=\frac{\|\rho^{T_B}\|_1-1}{2},$$

so a Bell state has negativity $1/2$.

For the initial state $|++\rangle$, the corrected answers are:

| Quantity | Result under the stated monitoring model |
|---|---|
| Negativity after discarding the detector record | $\mathcal N(\bar\rho_t)=0$ for every $t\ge0$. |
| Mean negativity of states conditioned on the full efficient real-monitoring record | $\displaystyle\mathbb E_{\rm phys}[\mathcal N(\rho_t\mid\text{record})]=\frac12e^{-gAt}\left|\sinh\!\left(\frac{gBt}{2}\right)\right|$. |
| Upper bound for every such conditional record | $\displaystyle\mathcal N(\rho_t\mid\text{record})\le\frac12\tanh\!\left(\frac{g|B|t}{2}\right)$. |

In particular, the correct conditional mean starts as $g|B|t/4+O(t^2)$. In our shorthand, the target's Eq. 13 instead gives $gt(A+B/2)/4$. These are generally different. Keeping the record does not justify the printed expression.

## 3. Derivation of the replacement

### 3.1 Reduce the mass-density model to its two-qubit covariance

Let $Z_1=Z\otimes I$ and $Z_2=I\otimes Z$. Removing the identity parts of the mass-density observables gives the covariance matrix

$$C=\frac g8\begin{pmatrix}2A&-B\\-B&2A\end{pmatrix}\succeq0.$$

The printed monitoring-only generator becomes

$$\mathcal L(\rho)=-\frac12\sum_{j,k=1}^{2}C_{jk}[Z_j,[Z_k,\rho]].$$

This reduction can also be checked directly with the four occupied-site vectors. The verification compares the two representations, retaining the original mass-density overlap matrix and all numerical factors.

### 3.2 An exact efficient monitoring instrument

Let $\nu_t$ be the mean-zero Gaussian measure of a real vector $w=(w_1,w_2)$ with covariance $tC$. Relative to this reference measure, define

$$M_t(w)=\exp\left[\sum_j w_jZ_j-t\sum_{j,k}C_{jk}Z_jZ_k\right].$$

This is the real, informative nondemolition unraveling, not an arbitrary unraveling of the same average channel. For a joint $Z$ eigenvalue $z=(z_1,z_2)$, Gaussian integration gives

$$\int e^{2z\cdot w-2t z^TCz}\,d\nu_t(w)=1,$$

and therefore $\int M_t^\dagger M_t\,d\nu_t=I$. For a matrix unit $|z\rangle\langle z'|$, the averaged multiplier is

$$\int M_t(w)_{zz}M_t(w)_{z'z'}\,d\nu_t(w)
=e^{-t(z-z')^TC(z-z')/2}.$$

Thus this instrument gives exactly $e^{t\mathcal L}$. Commutativity also gives $M_t(w)M_s(v)=M_{t+s}(w+v)$, consistent with successive Gaussian increments and continuous nondemolition monitoring. Its normalized conditional evolution is the efficient real-monitoring stochastic equation.

The physical outcome law is **not** $\nu_t$ alone. For $|v(w)\rangle=M_t(w)|++\rangle$, it is

$$dP_{\rm phys}(w)=p(w)\,d\nu_t(w),\qquad p(w)=\langle v(w)|v(w)\rangle.$$

This Born weighting is essential to the mean below.

### 3.3 Calculate conditional negativity before averaging

Write $\alpha=C_{11}$, $\beta=C_{22}$, $c=C_{12}$. In the computational basis the unnormalized amplitudes are

$$v_{z_1z_2}(w)=\frac12
e^{w_1z_1+w_2z_2-t(\alpha+\beta)-2tc z_1z_2}.$$

For a pure two-qubit state, negativity equals the absolute determinant of its normalized $2\times2$ amplitude matrix. For the unnormalized amplitudes above,

$$|v_{++}v_{--}-v_{+-}v_{-+}|
=\frac12e^{-2t(\alpha+\beta)}|\sinh(4tc)|.$$

The dependence on $w$ cancels in this unnormalized determinant, although it does not cancel from the normalized conditional state. Consequently,

$$\begin{aligned}
\mathbb E_{\rm phys}[\mathcal N(\rho_w)]
&=\int p(w)\frac{|\det V(w)|}{p(w)}\,d\nu_t(w)\\
&=\frac12e^{-2t(\alpha+\beta)}|\sinh(4tc)|\\
&=\frac12e^{-gAt}|\sinh(gBt/2)|.
\end{aligned}$$

Equivalently, the answer is the manifestly bounded expression

$$\frac14\left[e^{-g(A-|B|/2)t}-e^{-g(A+|B|/2)t}\right].$$

The nonnegative rates follow from $|B|\le2A$.

The same calculation gives the record-dependent expression

$$\mathcal N(\rho_w)=
\frac{|\sinh(4tc)|}{e^{-4tc}\cosh[2(w_1+w_2)]+e^{4tc}\cosh[2(w_1-w_2)]}.$$

Using $\cosh x\ge1$ proves the upper bound in Section 2 for every record. The bound is a supremum over possible records; it is not a claim of positive probability for one exact value of a continuous record.

### 3.4 Discarding the record gives a different answer

The same averaged channel also equals an average of product unitaries:

$$e^{t\mathcal L}(\rho)=\int U_w\rho U_w^\dagger\,d\nu_t(w),
\qquad U_w=e^{-iw_1Z}\otimes e^{-iw_2Z}.$$

Every integrand maps a product state to a product state. The averaged output therefore remains separable, so $\mathcal N(\bar\rho_t)=0$ exactly. This alternative random-unitary instrument has different records and conditional states. It is used here to prove a property of the common average channel, not to replace the physical record law of the informative instrument.

The earlier audit also gives an independent first-order check. Projecting $\dot\rho_0^{T_B}$ onto the zero eigenspace of $\rho_0^{T_B}$ yields

$$\frac g8\begin{pmatrix}2A&B&0\\B&2A&0\\0&0&0\end{pmatrix}.$$

Its nonzero eigenvalues are $g(A\pm B/2)/4$, both nonnegative. The printed Eq. 13 is $t$ times the plus eigenvalue, whereas negativity counts negative eigenvalues.

## 4. A sharper counterexample and the separation limit

Take $a=\sigma=1$, $d=5$, $g=1$, and $t=0.1$ in consistent units. The results are:

| Evaluation | Negativity |
|---|---:|
| Printed Eq. 13 | 0.001287946793 |
| Correct mean over conditional histories | 0.000389702018 |
| Negativity of the averaged monitoring state | 0 |
| Upper bound for every conditional history | Less than 0.000392 |

The printed value exceeds even the upper bound for a conditional history. This is not merely a dispute about which of the two averages was intended. The discrepancy already occurs in the first-order coefficient, so higher-order corrections cannot repair it as $t\to0$.

For fixed $a,\sigma$ and large center distance,

$$B\sim\frac{2a^2}{d^3},$$

and therefore, at fixed $t$,

$$\mathbb E_{\rm phys}[\mathcal N(\rho_w)]
\sim\frac{ga^2t}{2d^3}e^{-gAt}\longrightarrow0.$$

The upper bound for every record also tends to zero. This removes the positive large-distance constant in the target formula. These are consequences of the fixed model and kernel, not a new proposed force law.

## 5. What remains valid about feedback

The complete DP model can produce an entangled averaged state; [Trillo and Navascués (2025)](https://arxiv.org/html/2411.02287v2) explicitly analyze that dynamics. It includes both the feedback-induced Hamiltonian and additional decoherence absent from the monitoring-only generator.

A local feedback unitary leaves the entanglement of each individual conditional state unchanged. It can nevertheless change the entanglement of the mixture, because its action depends on the record. For this fixed-position, $H=0$ model, the feedback is diagonal in the same position basis and commutes with the monitoring operators. It leaves the record probabilities unchanged; hence the mean conditional negativity above also supplies an upper bound on the negativity of the averaged feedback output by convexity.

As a control, for $a=1/8$, center distance $d=1/2$, $\sigma=g=t=1$, the exact complete DP average has negativity $0.00009575597763$. The mean conditional bound is $0.00032691212105$. Monitoring alone has averaged negativity zero. The controls thus distinguish the two generators and the two entanglement quantities.

This calculation preserves the possibility of entangled conditional monitoring histories. It corrects the assertion that the printed monitoring-only averaged equation generates entanglement. It does not settle every claim in the target paper or the quantum measurement problem.

## 6. Verification and remaining review task

`verify_correction.py` is standalone and requires Python 3, NumPy, and SciPy. Run:

```bash
python3 verify_correction.py
```

It produces `correction_results.json` and checks:

- the reduced covariance against the original mass-density overlap generator;
- Kraus completeness and record-law normalization;
- the conditional formula by Gaussian quadrature of directly calculated partial-transpose eigenvalues;
- the averaged state against the exact dephasing solution;
- the bound for individual records;
- an independent sample of 100,000 outcomes from the exact physical Born distribution, with reported standard error;
- controls with zero cross-correlation, reversed correlation, and a no-knowledge instrument;
- the complete DP entangling example and the large-separation asymptotic.

A deliberately incorrect average using the reference Gaussian weights instead of the physical weights gives 0.1324791592 in a control case, versus the correct 0.0917207149. The physical sampling agrees with the latter within its estimated error and rejects a factor-of-two alteration. These controls address errors that would otherwise be hidden by averaging formulas algebraically.

All checks passed. The analytical derivation supplies the result; finite numerical cases verify its implementation.

The concrete question for independent review is: **Does the printed Section IV.B calculation intend the averaged monitoring state, the full conditional trajectory, or the complete feedback process?** The first has zero negativity here; the second has the formula derived above; the third requires its additional terms. A defense of the printed expression must identify a different state or premise explicitly.

No matching correction was located in the focused literature search. That remains a search limitation, not evidence of exclusive authorship or priority. The current deliverable is a correction candidate ready for technical checking, with no publication or author contact performed.
