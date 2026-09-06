# Joint-state collapse audit

Date: 5 September 2026. Status: a checked mathematical toy model, not a discovery or a solution of the quantum measurement problem.

## Plain explanation

We tried a new rule: random events move weight between the two quantum alternatives until one disappears. This acts on the particle and its detector together. Within this rule, one outcome really remains, and the starting odds become the final outcome frequencies.

The revealing result is what happens before the process finishes. Two ways of preparing particles that give identical ordinary quantum statistics now give different statistics. After exactly one event, a particular follow-up test says “yes” 70% of the time for preparation A and 50% for preparation B. These are calculated predictions, not laboratory observations.

We also removed the need to catch exactly one event. If events occur randomly at rate nu, waiting one average event interval predicts about 71.0% versus 61.0%. The difference remains even though we do not observe the events.

The missing physics is substantial: what causes an event, why it follows this rule, what sets its speed, and what picks the two alternatives? We have stipulated those ingredients or left them unspecified. A mathematical rule that produces one outcome is easier to construct than a credible account of why nature does so. Existing collapse theories already pursue this general approach.

## Defined model and assumptions

Let Psi be a normalized pure joint state, including detector and any quantum spectators. Fix orthogonal complementary projectors P0 and P1. Define

\[
p=\|P_1\Psi\|^2,\quad d=\min(p,1-p),\quad p'=p+\xi d,
\]

where every event uses a fresh independent fair sign xi in {-1,+1}. For interior p, set

\[
\Psi'=\sqrt{\frac{1-p'}{1-p}}P_0\Psi+
\sqrt{\frac{p'}p}P_1\Psi.
\]

Endpoints are unchanged. A coefficient reaching zero deletes that branch. This is a nonlinear stochastic replacement for ordinary evolution during a stipulated reduction stage. The analysis assumes no Hamiltonian evolution during that stage; commuting evolution can be included without changing the weight argument. Arbitrary driving or changing projectors is not covered.

The projectors, fair increments, and objective interpretation of the resulting single state are postulates. Optionally, an independent Poisson clock of rate nu supplies event times. No rate, physical field, microscopic trigger, conservation mechanism, or dark-matter connection has been derived. The old retained telegraph memory has been replaced with independent increments; its physical reset problem has not been solved.

## Exact results

Orthogonality makes the new norm (1-p')+p'=1. Multiplication by real nonnegative factors preserves the conditional state within each surviving branch and its phase relative to the other branch. This works for entangled joint states and branches with many dimensions.

Because E[xi | past]=0, E[p' | past]=p. Thus p is a bounded martingale. At every interior step, at least one sign produces an endpoint. If T is the first endpoint step,

\[
\Pr(T>n)\leq 2^{-n},\qquad E[T]\leq2.
\]

Absorption therefore occurs almost surely in a finite number of steps. Bounded convergence gives E[p_T]=p_initial. Since p_T is either 0 or 1,

\[
\Pr(\hbox{branch 1 remains})=p_\mathrm{initial}.
\]

For independent Poisson events, the mean physical duration is at most 2/nu. This is not a deterministic deadline. For non-dyadic initial weights the mean step count is exactly 2; for p=1/2 it is 1, and for p=1/4 it is 1.5.

Fresh independent repetitions have these endpoint frequencies without the previous telegraph model's carryover bias. The independence is assumed. The fair rule was deliberately designed to preserve squared-amplitude weights: reproducing Born frequencies here is not an independent derivation of Born's rule from microphysics.

## Preparation dependence: exact counterexample

For a qubit, use P1=|1><1| and the standard final +X test, |+>=(|0>+|1>)/sqrt(2). Consider actual classical randomized preparations of pure states:

* A: with equal probabilities prepare sqrt(0.9)|0>+sqrt(0.1)|1>, or sqrt(0.1)|0>+sqrt(0.9)|1>.
* B: prepare |+> with probability 0.8, or |->=(|0>-|1>)/sqrt(2) with probability 0.2.

Both have the same initial density matrix,

\[
\rho_A=\rho_B=\begin{pmatrix}0.5&0.3\\0.3&0.5\end{pmatrix}.
\]

Apply the stipulated law to each actually prepared pure state, average the two event signs, and then average the preparations. After one event,

\[
\rho'_A=\begin{pmatrix}0.5&0.2\\0.2&0.5\end{pmatrix},\qquad
\rho'_B=\begin{pmatrix}0.5&0\\0&0.5\end{pmatrix}.
\]

Consequently P_A(+X)=0.7 and P_B(+X)=0.5. Both input probabilities were 0.8; both completed Z outcome distributions are 50/50. Getting completed Z statistics right does not fix the intermediate interference statistics.

In general the average jump multiplies a pure state's off-diagonal block by

\[
c(p)=\frac{\sqrt{(p+d)(1-p-d)}+\sqrt{(p-d)(1-p+d)}}{2\sqrt{p(1-p)}}.
\]

For p<=1/2, c(p)=sqrt((1-2p)/(2(1-p))); use symmetry for p>=1/2. Thus c(0.1)=c(0.9)=2/3, whereas c(0.5)=0. There is no single affine density-matrix map agreeing with this pure-state average for every input.

### Without observing the event count

The 70/50 contrast requires exactly one event, controlled or suitably heralded. An ordinary timed experiment instead includes every possible event count. Let tau=nu*t. For preparation B, X_B(tau)=0.6 exp(-tau), because the first event removes its coherence.

For A, the surviving weight starts at p0=1/10 and follows p_(n+1)=2p_n for p_n<1/2, or 2p_n-1 for p_n>1/2. Its survival probability after n events is 2^(-n). Thus

\[
X_A(\tau)=e^{-\tau}\sum_{n=0}^{\infty}\frac{\tau^n}{n!}\,2^{1-n}\sqrt{p_n(1-p_n)},
\quad P_A(+X)=\frac{1+X_A}{2}.
\]

The code uses exact rational weights for this orbit and sums through n=80. The omitted Poisson probability bounds the X error, and is below 6e-67 for all displayed times.

| tau = rate times duration | A: probability of +X | B: probability of +X | Difference |
| --- | ---: | ---: | ---: |
| 0.1 | 0.790110 | 0.771451 | 0.018659 |
| 0.5 | 0.752580 | 0.681959 | 0.070621 |
| 1 | 0.710045 | 0.610364 | 0.099681 |
| 2 | 0.640226 | 0.540601 | 0.099625 |
| 5 | 0.535269 | 0.502021 | 0.033248 |

The initial difference grows as 0.2*nu*t + O((nu*t)^2). At very long times it vanishes because both preparations finish with the same Z mixture.

### What this establishes, and what it assumes

This is a conditional operational prediction. It assumes the preparations are actual pure states on individual runs (with definite classical preparation labels), the same specified collapse stage acts on both, and the final +X readout uses the ordinary trace rule. It does not establish that any physical apparatus realizes the stage.

The full-state rule does not justify replacing an arbitrary entangled global preparation with any decomposition of its reduced density matrix. A coherent purification must be evolved as a full state. Actual classical uncertainty over pure states and entanglement are different inputs to this candidate. A general preparation ontology and treatment of all preparation devices remain unfinished.

If one also retains the usual remote-steering and readout rules, dependence on a remotely chosen ensemble creates a signaling issue. This is a consequence of that combination of assumptions, not an assumption-free prohibition of replacement physics. A changed spacetime or readout law would require a new calculation. We have neither completed such a law nor established experimental exclusion here.

## Joint-state reversal check

An ideal unitary amplifier copies a system basis value into detector records, creating

\[
\sqrt{1-p}|0,0\ldots0\rangle+e^{i\phi}\sqrt p|1,1\ldots1\rangle.
\]

Without the new law, reversing the amplifier restores the initial state with fidelity 1. After the new law has completed, reversing the same gates produces an ensemble whose fidelity to that initial state is (1-p)^2+p^2. This is 0.5 for p=0.5 and 0.68 for p=0.2. The surviving individual branch cannot be reversed back into the original superposition by undoing the amplifier alone. This calculation assumes control over the ideal amplifier and the stated final readout; loss of experimental control over a real environment is not itself evidence for objective collapse.

## Literature and novelty check

Dowker and Herbauts, [Simulating Causal Wave Function Collapse Models (2004)](https://arxiv.org/html/quant-ph/0401075v2), already study discrete collapse and discuss quantum gambler's ruin in Section 4. Their fixed multiplicative jump factors with hypothetical fair field probabilities permit recurrence; their actual model uses state-dependent outcome probabilities. Our additive bounded-weight rule is different, so their recurrence observation does not overturn the finite-absorption proof above. This does not establish priority for the present rule.

The broader program of adding stochastic nonlinear state dynamics is established collapse-model research; see [Spontaneous Collapse Models (2025)](https://arxiv.org/html/2508.18822v1). Neither collapse by random steps nor preserving outcome weights is claimed as new here.

Simon, Buzek and Gisin, [The no-signaling condition and quantum dynamics (2001)](https://arxiv.org/abs/quant-ph/0102125), explicitly state the Hilbert-state, usual-probability and no-superluminal-communication assumptions underlying their constraint on dynamics. The general connection between nonlinear evolution, ensemble dependence and signaling is prior work. The concrete counterexample and timed predictions above are our calculations for this stipulated rule, not a claim to have discovered that general connection. No cited work was shown to be wrong, and no exhaustive priority search was completed.

## Verification and research decision

Reproduce with `python3 check_joint_state.py` using NumPy and SciPy. Companion `joint_state_checks.json` records the results and seed.

* 120 random complex joint states in dimensions 4, 8 and 16: normalization, expected branch weights, branch directions and averaged diagonal blocks checked; maximum error below 1.2e-14.
* 600,000 scalar weight trajectories across six preparations: all absorbed; endpoint frequencies within 1.27 binomial standard deviations of their exact values. These simulations check implementation, not physical truth. The finite-absorption proof does not rely on numerical endpoint thresholds.
* Exact ensemble counterexample evaluated directly from state-vector updates; input equality, output positivity and normalization checked.
* Poisson-time predictions evaluated by rational surviving orbits and a controlled series tail.
* Nine ideal joint-state reversal cases using 2, 3 and 5 qubits, with multiple weights and phases, checked to 1e-12.

Keep this as a benchmark illustrating what an explicit replacement law buys and what it must explain. It does not yet merit a claim of new physics. The next substantive development must specify a physically motivated trigger, preferred projectors and rate, then calculate its finite-duration interference prediction and compare with relevant experiments. Merely inventing another probability process would leave the central physical gap untouched.
