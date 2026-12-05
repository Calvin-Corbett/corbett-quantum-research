# What makes delayed selector data completely positive?

The [continuum reconstruction from delayed records](delayed-selector-dilation.md) assumes positive marked Choi data on each finite grid. That premise can be verified operationally. Capture the process ports with Bell pairs, then compare the joint selection and intervention statistics with those from the original tester. The comparison must include the late selection label. An undisturbed reader or agreement of the public marginals alone leaves this comparison open.

## The finite-grid test

Consider $k$ intervention slots of system dimension $d$. At each slot $i$, store the incoming port $X_i$ and send the $Y_i$ half of a normalized Bell pair $\Phi_{Y_iR_i}$ back into the process. Keep $R_i$ and every stored $X_i$ shielded from the dynamics. Store the final system port as well and postpone any terminal test on these registers. Then read the original labels after release. In this one capture experiment let $\Omega(C)$ be the unnormalized state of the stored registers for record event $C$. This operator is positive by the Born interface for the complete captured system and reference. It is countably additive in $C$ if the joint record law is countably additive.

Use the convention $J(M)=\sum_{j,l}|j\rangle\langle l|_X\otimes M(|j\rangle\langle l|)_{R}$ for the unnormalized Choi matrix of an intervention outcome $M$. A quantum outcome operation is completely positive and trace-nonincreasing, so $\operatorname{tr}J(M)\le d$. The operator
$$
E_M=J(M)^{\mathsf T}/d
$$
is therefore a valid effect on the stored $(X,R)$, with transpose in the Bell basis convention. If that effect is applied at the slot, the unnormalized quantum state on the outgoing port and any untouched reference is the original operation applied to the incoming state, scaled by $d^{-2}$. For an input $A_{XL}$ including reference $L$, the identity reads
$$
\operatorname{tr}_{XR}\!\left[(E_M\otimes I_{YL})(A_{XL}\otimes\Phi_{YR})\right]
=d^{-2}(M\otimes{\rm id}_L)(A_{XL}).
$$
Grouping the tensor factors in the displayed order is implicit. Expanding the normalized Bell projector proves the identity on each input matrix element. This is a local algebraic identity, before any assumption about how the rest of the selector responds to the gadget.

Two operational equivalences suffice to use the test for the selector.

- **Equivalence at a slot.** Replacing an ordinary outcome operation by its successful Bell-pair gadget at that slot gives the same joint probabilities, including the late record, apart from the known independent factor $d^{-2}$. The equality concerns the whole exposed boundary, including the reference ports, and is tested with the other capture gadgets allowed in the continuation. It rules out an additional message from the local controller or apparatus reaching the selector merely because the two procedures implement the CP outcome differently.
- **Deferred tests on stored wires.** The successful effects on the shielded registers can be postponed until after the delayed reader, with the same joint probabilities for their outcomes, the record event and the final system test. The terminal system can likewise be stored across the delay. No subsequent control in the comparison is chosen by the postponed outcomes. For a finite adaptive strategy do the comparison for each fixed branch and then sum.

In ordinary quantum networks the second property follows by commuting operations on the stored wires past those acting on other factors. In a selector theory it is a claim about the dynamics in the presence of the shielded wires and the exact reader. A no-signalling test of the two marginals leaves open a change in their joint law. A0 and A5 still impose free choices and causal birth times. Neither replaces a test of these two equivalences.

## The marked Choi measure follows from the test

For terminal effect $F$ and fixed intervention outcomes $M_1,\ldots,M_k$, let $p(C,F;M_1,\ldots,M_k)$ be the original weight. The two equivalences give
$$
d^{-2k}p(C,F;M_1,\ldots,M_k)
=\operatorname{tr}\left[
  \left(\bigotimes_{i=1}^k E_{M_i}\otimes F\right)\Omega(C)
\right].
$$
Thus the original probabilities are represented, with this contraction convention, by the positive marked Choi measure $W(C)=d^k\Omega(C)$. In particular, multilinearity in the CP outcome maps and countable additivity in $C$ follow from the formula. They do not have to be assumed in order to obtain the positive matrix.

A coherent tester can carry a finite lab memory between slots. In the online gadget, apply its joint CP operation to the stored input and the current lab memory, and use a Bell success projection to teleport its output into the active port. The lab memory keeps its ordinary conditional state. After capture, the tester operations and their success tests can be run on the stored wires in their original internal order. Complete deferred-test equivalence must include this lab circuit when such controls are in scope. It gives the same success scaling and one positive matrix for the coherent testers as well as for product interventions.


The product testers determine $W(C)$ uniquely when all finite-dimensional instrument outcomes and terminal effects are allowed. Positive Choi matrices of trace-nonincreasing outcomes span the Hermitian operation space, since any positive matrix can be scaled to satisfy the outcome constraint. Products of such spans and the terminal effects span the full space. Hence if one inserts identity slots, forgets record coordinates or refines a report, agreement of the original probabilities gives the same agreement of the reconstructed matrices. Summing over the labels gives the public normalization. Causality for the born labels still uses the joint prefix test in the delayed-record reconstruction: the label and earlier tester outcomes together must be independent of later controls. The Bell-pair test supplies positivity and the linear interface for that argument.

Conversely, a marked quantum comb on the stated complete ports, including the auxiliary extension, passes both tests. The fixed capture run generates its normalized Choi data and the postponed effects contract those data with the original CP operations. Thus the test characterizes representability by the positive marked data at the given slots, with normalization and birth-time causality supplied by their respective consistency tests.

There is a quantitative caveat for finite-grid audits. If the probability identity is verified to absolute error $\eta$ **before dividing by the success factor**, the resulting error for the original probability is bounded by $d^{2k}\eta$. This factor cannot be improved by rescaling the effects in this particular fixed probe for arbitrary interventions. A unitary outcome has a Choi eigenvalue $d$, and an effect that teleports it with success scale $s$ must have eigenvalue $sd^2\le1$. To use approximate evidence on finer grids, one needs accuracy on the postselected scale or a different verification method.

## Controls that distinguish the premises

**A readable record sensitive to a local implementation.** In one lab, the experimenter can choose two devices $c=0,1$ which both apply the identity to the named quantum port. Suppose the selector also receives the locally written implementation bit $c$ on a separate causal wire. At a later birth event it draws an independent fair label $r$, stores it in a classical register and applies $X^{r\oplus c}$ to the system. The stored label can be read at any later time without disturbing any multi-time statistics when the extra copy is ignored. This is an ordinary circuit on the enlarged boundary. Arbitrary entangled references are admitted, the selector's noise is independent of free choices, and no spacelike signalling is used. The nonselective operation on the system, including its action on references, is the same at either $c$.

But from input $|0\rangle$ a later $Z$ measurement returns $y=r\oplus c$. The joint distributions of $(r,y)$ for the two devices are disjoint, although the marginal of each bit is fair in either case. On the named system port alone one Choi measure for the identity slot would have to predict a common joint distribution. Its maximum total-variation error is at least $1/2$. Including $c$ as an input port restores an ordinary marked comb. This is a counterexample to inferring equivalence on the declared system port from the literal clauses about Born updates, completeness and passive readability. If A2 is interpreted to include complete port equivalence, it excludes the example by that interpretation.

**Product tests can miss a negative marked Choi matrix.** On a qubit consider the formal operations
$$
M_0(\rho)=\tfrac12\rho^{\mathsf T},\qquad
M_1(\rho)=\tfrac12 Y\rho Y .
$$
They are positive on unextended states and sum to the depolarizing channel $\rho\mapsto(\operatorname{tr}\rho)I/2$. Each branch has probability $1/2$ regardless of the state. But the first marked Choi matrix is half the swap, with antisymmetric eigenvalue $-1/2$. On a normalized Bell input followed by a singlet test, the formal joint weight for mark zero is $-1/4$. The public Bell output is $I/4$. This is an obstruction to an inert-reference extension of these proposed marked statistics, not a counterexample within that extension. It shows why positivity on ordinary input states and a valid unmarked channel cannot substitute for the coherent reference test.

## Consequence for the continuum argument

The same test works at each finite collection of real times. It can also be used on a dense set when the separate [time-extension criterion](selector-stopping-time-grids.md) is available. In either case, a late reader supplies the labels for the test only if it recovers those same labels in the capture and tester continuations. A standard complete quantum testing interface gives the positive marked data from actual readout without positing complete positivity a second time. Under the literal weaker interface there is an additional operational assumption: **equivalent complete-port interventions and deferred tests on isolated references preserve the joint label statistics**.

The Bell-pair capture is the standard process Choi construction. See [Pollock et al.](https://doi.org/10.1103/PhysRevA.97.012127) and [Chiribella, D'Ariano and Perinotti](https://doi.org/10.1103/PhysRevA.80.022339). [Ozawa's instrument theorem](https://doi.org/10.1063/1.526000) gives the underlying dilation framework for ordinary measurements. The comparison above uses these tools to state precisely which marked tester equivalence remains to be established for a proposed selector. No priority claim is made.
