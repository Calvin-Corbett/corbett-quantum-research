# Which early detector results can survive a later reversal test?

An early result can agree with a later record in one apparatus setting and fail to be a compatible recorded event across a larger set of settings. The distinction can be tested with three paths, a reversible marker, and a choice to keep or erase a coarse copy. This calculation addresses the finite realized-event test in the [December 11 research handoff](https://github.com/Calvin-Corbett/corbett-quantum-research/blob/423dc6e83c/HANDOFF_ASTRA_6_3.md). It derives a criterion for an early event that preserves preparation equivalence in its joint statistics with later readouts. A private outcome with no such joint statistics is outside the criterion.

## 1. Separate state, possible records, and the proposed early event

Send a qutrit through the isometry \(V|j\rangle=|j\rangle_S|j\rangle_M\), for \(j=0,1,2\). Use exactly this marker in every run. A later, independently chosen context can copy the path to a stable register, or coherently apply \(V^\dagger\) on its range and read a phase. An intermediate option copies only \(g(0)=g(1)=A\), \(g(2)=B\), keeps that memory, and erases the fine marker. The same fine marker can thus precede a path report, a coarse report with a compatible phase, or an interference report from a complete reversal. Here the word erasure refers to undoing the coherent marker. Merely losing a copy into the environment does not perform that inverse.

Write \(P_A=|0\rangle\langle0|+|1\rangle\langle1|\), \(P_B=|2\rangle\langle2|\). In the retained-coarse contexts, the observed operation for block \(g\) and analyzer result \(b\) has Kraus operator \(Q_bP_g\), with classical flags \(g,b\). The two analyzers on paths 0 and 1 can respectively measure the real or the imaginary relative phase. They are incompatible with each other and both compatible with the coarse record. The fine readout instead has Kraus operators \(|j\rangle\langle j|\), with identical repeated copies of \(j\) as its flags. A trial may use just one of these contexts. The coherent phase test that connects paths 1 and 2 requires a setting without a surviving coarse copy.

As a control on physical refinement, copying the coarse classical report twice produces flags \((g,g)\) with the same CP operation \(P_g\rho P_g\). Forgetting one flag recovers exactly the single-copy instrument. Likewise, appending a calibrated independent coin and then forgetting it leaves the same instrument. In contrast, resolving the fine path and forgetting distinctions inside \(A\) leaves the operation \(P_0\rho P_0+P_1\rho P_1\), which differs from \(P_A\rho P_A\) even though the total probabilities of the coarse report agree. Comparisons of context equivalence below use the physical instrument. The finite checker compares output operations on arbitrary input, including entangled references, through their Choi matrices. No measured input data are used in this pass.

## 2. An exact criterion for an early report across several settings

Let \(M_b^x\) denote the later effects pulled back to the input, including all readable flags and any further tests on available output registers in setting \(x\). Consider a proposed sharp early event \(a\) with projective probabilities \(\operatorname{Tr}(P_a\rho)\), calibrated by copying in the appropriate read context. Impose two conditions.

1. The marginal early record must agree with that calibration whichever later setting is chosen. In particular, changing the setting does not change its marginal law.
2. The joint probabilities of the early label and the later observed result are affine in the prepared density operator within each setting. Two preparation procedures giving the same density operator then give the same joint statistics.

Neither condition introduces joint values for the *different* future measurements. The second condition is necessary for an ordinary CP readout of these joint events, and can be imposed or dropped for a private ontological label. Affinity and nonnegativity give joint effects \(G_{ab}^x\ge0\) with \(\sum_bG_{ab}^x=P_a\) and \(\sum_aG_{ab}^x=M_b^x\). Each \(G_{ab}^x\le P_a\) is supported on \(P_a\). Therefore a joint record exists if and only if

\[
[P_a,M_b^x]=0\qquad\text{for every }a,b,x.
\]

For sufficiency, use \(G_{ab}^x=P_aM_b^xP_a\). One common early instrument is the block projection followed by the original marker and later operations. Its unread channel preserves all the specified later effects. The joint effects are unique given the two marginals, since multiplying by \(P_a\) isolates the supported contribution. This is the known sharp-observable compatibility theorem applied to the same proposed earlier event in multiple future contexts. The obstruction uses affine joint probabilities and does not need to postulate completely positive state changes for the hypothetical event. If the later testers include complete output tomography, preservation of their effects implies preservation of those output maps, also with a reference. With incomplete testers the criterion concerns only the specified predictions. [Sharp observable compatibility](https://arxiv.org/abs/0811.0783), [Quantum networks and instruments](https://arxiv.org/abs/0904.4483).

For path partitions the criterion has a practical form. Draw a link between paths \(j,k\) when any permitted later effect has a nonzero matrix element between them. An early partition may merge connected components but cannot split one. The connected components therefore give the finest exact path partition compatible with all the later tests. In the example, write/read and the two retained-coarse phase analyzers link only 0 and 1. A prior projection into \(A,B\) then leaves every advertised instrument unchanged, including the quantum output of the selected phase test. Inserting a projection to the fine paths changes the \(0,1\) positive phase probability from 1 to 1/2 for an equal real superposition. Add the independent possible choice to erase everything and test phase between 1 and 2, and the graph becomes connected. Only a trivial earlier partition is compatible. Three dimensions are the minimum for a nontrivial coarse partition that still contains an interference link inside one block.

The same calculation has a limited continuum extension without invoking a limiting jump process. On \(L^2(X)\), a proposed exact bin is a multiplication projection by \(1_B(x)\). If a tested effect has a square-integrable kernel \(K(x,y)\), its commutator has kernel \([1_B(x)-1_B(y)]K(x,y)\). Thus an effect with nonzero kernel almost everywhere forbids every bin with a non-null proper partition of its support. Even a local nonzero band \(|x-y|<r\) suffices on a connected interval if it holds almost everywhere. On each subinterval shorter than \(r\), a cross-pair of positive-measure sets would give a nonzero commutator, and overlapping subintervals force the same label throughout. This is a condition on the accessible test effects, not a continuum dynamics for actual events.

## 3. Measure the cost of dropping preparation equivalence at the hidden level

Restrict to the \(0,1\) block and label the fine-read and phase outcomes \(a,b\in\{-1,1\}\). Prepare the four states \(\rho_{s,t}=[I+(sZ+tX)/\sqrt2]/2\) for independent uniform signs \(s,t\). The two mixtures conditioned on even and odd \(st\) are both \(I/2\). Calibration requires that the proposed early label agree with the path readout in its copy context. The phase setting reads the \(X\) sign. Each observed readout succeeds at guessing its indicated sign with probability \(w=(1+1/\sqrt2)/2\). These are tested on distinct trials.

If a simultaneous early/later pair \((a,b)\) exists in the phase context, let \(\epsilon\) be the total variation distance between its distributions for the two equivalent mixtures. A pair which has parity opposite to \(st\) can get at most one sign correct. For the same parity it can get at most two correct. Any prediction of the preparation parity from the pair succeeds with probability at most \((1+\epsilon)/2\). Therefore the mean two-sign success obeys \(w\le 3/4+\epsilon/4\). Exact joint preparation equivalence would give \(w\le3/4\); the quantum marginals demand

\[
\epsilon\ge\sqrt2-1\simeq0.414214.
\]

The bound is attained by a classical hidden joint table. On each preparation make both signs correct with probability \(1/\sqrt2\), and just one correct with probability \((1-1/\sqrt2)/2\) for each position. The individual readout statistics are right and each is blind to the parity of an equivalent mixture. This table needs joint preparation dependence that is invisible when only one readout is available. With exact equivalence the finite linear program gives the classical limit 0.75. The construction is the two-bit parity-oblivious multiplexing bound used as an audit of a proposed early event. Its use here does not convert the hidden table into a physical detector model. [Preparation contextuality and parity-oblivious multiplexing](https://arxiv.org/abs/0805.1463), [Operational preparation equivalence](https://arxiv.org/abs/quant-ph/0406166).

For noisy calibrations, choose four tilted states with Bloch components \((s\alpha,t\beta)\) along \(Z,X\), where \(\alpha^2+\beta^2=1\). If the axes have respective contrast parameters \(v_z,v_x\), the same derivation gives \(\epsilon\ge \max(0,\alpha v_z+\beta v_x-1)\). Choosing the tilt along \((v_z,v_x)\) gives \(\max(0,\sqrt{v_z^2+v_x^2}-1)\). Equality of the physical preparation mixtures and calibrations of the two axes are needed to interpret this as a test.

## 4. The sharp noisy three-path bound

Let \(p(a|j)\) be the calibration of a proposed, possibly inaccurate early path label. With joint effects in a later binary context, let \(E_a=G_{a+}+G_{a-}\) and \(H_a=G_{a+}-G_{a-}\). Then \(-E_a\le H_a\le E_a\). Write \(H_a=E_a^{1/2}X_aE_a^{1/2}\) with a contraction on its support. Cauchy–Schwarz bounds the off-diagonal response of the later signed effect \(H=\sum_aH_a\):

\[
|H_{jk}|\le\sum_a\sqrt{p(a|j)p(a|k)}.
\]

In particular a phase test of unit visibility forces identical early label distributions on the two paths. Unit-visibility links therefore bound the best mean early path guess for uniform preparations by the number of graph components divided by dimension, also when the early label is noisy. Recording only the component attains it.

For three paths with equal pair visibility \(v\), symmetrize the calibration over path permutations, coarsening the label to its best guess among the three paths. Coarse-graining and averaging do not reduce the right side of the inequality, by Cauchy–Schwarz and its concavity in the two distributions. A symmetric calibration with correct fraction \(c\) has wrong probabilities \((1-c)/2\) each. The condition for all three pairs is \(v\le\sqrt{2c(1-c)}+(1-c)/2\). Solving for the largest \(c\) gives the sharp bound

\[
c\le \left[\frac{\sqrt{1+2v}+2\sqrt{1-v}}{3}\right]^2.
\]

A single common diagonal instrument with entries \(\sqrt{p(a|j)}\) attains this frontier simultaneously for all pairs. It supplies a physical CP control with the same population probabilities and the tested phase visibility in every setting. For equal 96% pair visibility the maximum earlier guess rate is 49.41%, conditional on the shared joint-event assumptions. This complements the familiar two-path visibility bound. The fraction here is a guess rate, distinct from a fraction of trials with complete projection. No lab data underlie the example. [Visibility and which-path information](https://doi.org/10.1103/PhysRevLett.77.2154).

## 5. What the obstruction leaves open

The retained-copy context, the full eraser and the ordinary quantum instrument provide experimental controls. Coarse events can be physically copied and read again where the compatible tests preserve them. In the tested qutrit contexts their earliest occurrence is indistinguishable whenever inserting the corresponding projection leaves the output maps identical. For a private label one may instead keep the unmodified quantum marker and draw a result only for the context that ultimately makes a record, or construct a context-dependent hidden table with the right accessible marginals. Those descriptions preserve the operational statistics and supply no experimentally distinguished rule of actualization.

Consistent histories also distinguishes possible histories that can and cannot share one probability family. The ETH approach proposes additional conditions and a stochastic event rule. Sorkin's coevents change the logic of history assertions, and local-friendliness tests impose separate spacelike assumptions about absolute observed events. This finite test assumes none of those additional event rules and derives no Bell or local-friendliness inequality. Its operational conclusion is precisely where a common early sharp label with preparation-equivalent joint statistics becomes impossible. It neither derives Born probabilities nor fills the continuum guidance and event-convergence gaps in the [working selector statement](../../selector-problem/selector-statement-v3.md). [Consistent families](https://arxiv.org/abs/quant-ph/9708028), [ETH event dynamics](https://doi.org/10.1007/s00220-021-04225-5), [Coevents](https://arxiv.org/abs/quant-ph/0703276), [Local friendliness](https://doi.org/10.1038/s41567-020-0990-x).

A direct lab test would use one qutrit marker, randomized late contexts, and the four tilted preparations with interleaved mixture equivalence checks. A no-copy inverse and a deliberately preserved coarse copy give the two controls. Marker erasure has been demonstrated in other interferometric contexts. The three-path joint-record test here remains proposed. [Interferometric erasure experiment](https://doi.org/10.1073/pnas.1213201110).

Run the [checker](realized_marker_context_check.py) with Python, NumPy and SciPy. It verifies the qutrit context and Choi comparisons, the hidden joint-table linear programs, and the common noisy detector on the sharp three-path frontier.
