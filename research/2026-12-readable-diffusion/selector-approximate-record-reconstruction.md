# Reconstructing continuum selectors from approximate marked records

Approximate readout tests on refining grids can give an exact conditioned dilation in the limit. The useful errors are the errors of fixed physical testers, including their joint record labels. The path laws must also be tight. This makes it possible to pass to the limit without summing the errors over every slot of a refining grid.

At a fixed finite grid, violations of the positive marked causal hierarchy can be repaired in the normalized Bell-capture state, with a bound that adds square roots of the individual defects. A separate qubit example shows that this repair cannot in general keep the public channel exactly fixed. The public channel can approach a limiting channel smoothly while the distance to an earlier, exactly causal marking of each fixed channel remains bounded below.

This extends the [delayed selector reconstruction](delayed-selector-dilation.md) and its [Bell-pair calibration test](selector-marked-choi-test.md) for the continuum question in [PR #11](https://github.com/Calvin-Corbett/corbett-quantum-research/pull/11). The finite causal normalization is the quantum comb normalization with classical outputs attached at their birth cuts. [Chiribella, D'Ariano and Perinotti](https://arxiv.org/abs/0904.4483).

## 1. Repair of a finite causal hierarchy

Let $B_0$ be the initial system output and $Z_0$ the marks available there. At step $j$, the tester returns a port, the process accepts it, and the process returns port $B_j$ and releases new marks $Z_j$. Use $A_j$ for the reference half of a maximally entangled state fed into the incoming port in the capture. A normalized marked capture $R_j$ is a density operator on all wires and mark registers up to $j$, block diagonal in its classical marks. Put $\tau_{A_j}=I_{A_j}/\dim A_j$. Exact marked causality through this cut has the form
$$
\operatorname{tr}_{B_j Z_j}R_j= R_{j-1}\otimes\tau_{A_j}.
\tag{1}
$$
Tracing only the new output and its labels leaves the earlier labels present. In particular the future input reference is maximally mixed independently of the earlier marked history.

Suppose approximate captures are positive and normalized, and set
$$
\epsilon_j=\left\|\operatorname{tr}_{B_j Z_j}R_j-
                             R_{j-1}\otimes\tau_{A_j}\right\|_1 .
$$
There is an exact causal hierarchy $\widetilde R_j$ with $\widetilde R_0=R_0$ and
$$
P(\widetilde R_j,R_j)\le\sum_{i=1}^j\sqrt{\epsilon_i},
\qquad
\|\widetilde R_j-R_j\|_1\le 2\sum_{i=1}^j\sqrt{\epsilon_i}.
\tag{2}
$$
Here $P(\rho,\sigma)=\sqrt{1-\|\sqrt\rho\sqrt\sigma\|_1^2}$ is purified distance. To see this, given a density operator $R$ on two factors and a target first marginal $S$, extend a purification of $S$ using Uhlmann's overlap with a purification of $R$. Discarding the auxiliary purification factor gives an extension with marginal $S$ and purified distance $P(R_{\rm first},S)$ from $R$. Dephase the mark registers after the extension. This leaves a classical target marginal fixed and contracts the distance from an already classical $R$.

Apply this lifting to $R_j$ with target marginal $\widetilde R_{j-1}\otimes\tau_{A_j}$. The triangle inequality on the marginal and the fidelity–trace inequalities give
$$
P(\operatorname{tr}_{B_jZ_j}R_j,\,\widetilde R_{j-1}\otimes\tau_{A_j})
 \le\sqrt{\epsilon_j}+P(R_{j-1},\widetilde R_{j-1}).
$$
Using purified distance at each link avoids taking a square root of the error inherited from the previous link. [Uhlmann](https://www.physik.uni-leipzig.de/~uhlmann/PDF/Uh76a.pdf), [Fuchs and van de Graaf](https://arxiv.org/abs/quant-ph/9712042).

The hierarchy in (1) has a sequential implementation. At each link purify the prior capture and append a fresh Bell pair for $A_j$. The new target state has the same marginal on the old capture wires and $A_j$, so the next output can be implemented by an isometry on the private memory and the incoming Bell half. This is the usual causal comb realization. The new classical output can be copied on release, since later isometries need not act on that output register. Equation (2) bounds distance in the normalized capture. For a fixed $j$-slot physical tester the Bell contraction can multiply this trace bound by as much as $d^{2j}$ when $\dim A_i=d$. No uniform bound for arbitrarily long physical testers is asserted.

For a fixed earlier prefix the square-root order at a single link can be necessary. Take the earlier marginal to be $|0\rangle\langle0|$, tensor in an independent maximally mixed new input reference, and let the earlier system and new output in the supplied capture be in $\sqrt{1-\epsilon}|00\rangle+\sqrt{\epsilon}|11\rangle$. The marginal defect is $2\epsilon$. Any exact repair with that fixed earlier prefix has no support on the earlier state $|1\rangle$. The off-diagonal observable between $|00\rangle$ and $|11\rangle$ then gives joint trace-norm error at least $2\sqrt{\epsilon(1-\epsilon)}$.

## 2. Why preserving the public channel exactly is a stronger demand

For $0<\epsilon<1$, let $|\varphi_\epsilon\rangle=\epsilon|0\rangle+\sqrt{1-\epsilon^2}|1\rangle$ and consider the isometry
$$
V_\epsilon|0\rangle=|0\rangle|+\rangle,\qquad
V_\epsilon|1\rangle=|\varphi_\epsilon\rangle|-\rangle .
$$
The public channel is $\Lambda_\epsilon(\rho)=\rho_{00}|0\rangle\langle0|+\rho_{11}|\varphi_\epsilon\rangle\langle\varphi_\epsilon|$. The complementary channel in the $+,-$ basis sends the two diagonal entries to themselves and multiplies the off-diagonal entries by $\epsilon$. It is an invertible linear map of matrices for $\epsilon>0$.

A $Z$-basis environment read yields marked Kraus operators
$$
K_\pm=\bigl(|0\rangle\langle0|\ \pm\
                  |\varphi_\epsilon\rangle\langle1|\bigr)/\sqrt2 .
$$
The two label probabilities are $1/2\pm\epsilon\,\operatorname{Re}\rho_{01}$. Thus treating the label as born before the tester chooses the input creates a birth-time defect of at most $\epsilon$ in total variation between two input choices. The public channel is within diamond norm $2\epsilon$ of its limit $\Lambda_0$.

Every positive marked decomposition of this same public channel corresponds to an environment POVM, since $V_\epsilon$ is minimal. This follows from the [Radon–Nikodym theorem for completely positive maps](https://www.sciencedirect.com/science/article/pii/003448778690039X). In finite dimension it also follows by representing each positive branch Choi matrix on the support spanned by the two channel Kraus vectors. If a repaired label is born before the input choice, the dual of the complementary channel must send its POVM effect to $p_z I$ for a constant $p_z$. Invertibility and unitality of that dual force the effect itself to be $p_z I$. All exactly dated marked operations that keep $\Lambda_\epsilon$ fixed are therefore the product marks $p_z\Lambda_\epsilon$.

For input $|+\rangle$, the given two conditional output vectors are proportional to $|0\rangle+|\varphi_\epsilon\rangle$ and $|0\rangle-|\varphi_\epsilon\rangle$, which are orthogonal. Measuring this basis at the end gives joint output perfectly correlated with the mark, with respective weights $(1+\epsilon)/2$ and $(1-\epsilon)/2$. Its total-variation distance from every repaired product law is at least $(1-\epsilon)/2$. The gap remains finite as the birth defect goes to zero. At the limiting public channel $\Lambda_0$, the same marked decomposition is already exactly dated: it is the equal mixture of $I$ and $Z$ with the mixture label available before the input. The example explains why the repair in §1 is allowed to change the public process by a small amount, and why reconstruction of a limiting marked process is a separate statement.

## 3. A limit of approximate tests on a countable time set

Fix a dense countable set of times $D\subset[0,T]$ containing the endpoints and a continuous record path space $\Omega=C([0,T];\mathbb R^m)$. Other Polish record spaces can be used with continuous prefix observations. As the physical grids refine, place a fixed finite collection $G\subset D$ of intervention times at nearby available grid times, preserving their order for all sufficiently fine grids. Denote the resulting tested marked probabilities by $p_n^G(f,\mathsf T)$, where $f$ is a bounded Lipschitz function of the record path and $\mathsf T$ is a fixed finite tester, including any permitted finite reference memory and a terminal effect.

The following premises are local in the size of the tested grid. They are imposed for every fixed $G$ and fixed test, with no uniformity as the number of slots increases.

1. **Marked capture.** There is a positive, countably additive normalized matrix-valued capture measure $\Omega_{n,G}$ on $\Omega$. The difference between the tested joint weights $p_n^G(f,\mathsf T)$ and the Bell link of this measure to the same tester tends to zero. The link includes the success normalization of the Bell gadgets. In particular, a vanishing unscaled postselection error does not suffice.
2. **Identity consistency.** If $G\subset G'$ are fixed, inserting identities at the extra times gives tested marked weights differing by a quantity tending to zero.
3. **Causal dating.** Fix a cut $t\in G$. For every bounded Lipschitz function of the same path prefix through $t$, and any specified earlier tester outcomes, the joint weight changes by a quantity tending to zero when the trace-preserving continuation at and after $t$ is changed. Earlier outcomes are part of this joint test.
4. **Tightness.** On every fixed $G$ the trajectory laws for the tester which discards and sends a maximally mixed state at each slot, with terminal effect identity, are tight as measures on $\Omega$.

In item 1, replacing an original mark by a reported mark can be justified directly if the two paths are coupled in the same test and their truncated sup-norm distance tends to zero in mean. The difference of bounded Lipschitz path weights then tends to zero. Agreement of the two mark marginals, in the absence of a joint tester comparison, gives less information.

For the tester in item 4, the normalized Bell link is exactly the trace of the capture measure. With the convention of the [marked Choi test](selector-marked-choi-test.md), every depolarizing slot has effect $I/d^2$, and the factor $d^{2|G|}$ cancels these effects if $G$ indexes the intervention slots. By items 1 and 4, the trace measures of $\Omega_{n,G}$ are tight too. For example, on any subsequence the physical depolarizing-test laws have a weakly convergent subsequence. Agreement on all fixed bounded Lipschitz functions implies weak convergence to the same law of the capture traces along that subsequence. This yields relative compactness. [Prokhorov](https://doi.org/10.1137/1101016).

On each fixed finite $G$, the quadratic-form measures of the positive matrices are dominated by a constant times the trace measure. Use a finite polarization basis to extract weak limits of the matrix entries. These are countably additive measures on the path space, and positivity passes to the limit by testing nonnegative continuous functions against each quadratic form. A diagonal extraction over the countably many finite $G$ gives a single subsequence for all the marked instruments. The link formula passes to that subsequence for every fixed tester, also for the reference protocols in item 1. Identity consistency carries over by item 2. Item 3 passes to the limit because restriction of the continuous path to the fixed prefix is continuous in the sup norm. Agreement on bounded Lipschitz functions determines measures on the Polish prefix space, giving exact marked causality on its Borel events.

The limiting data now meet the hypotheses of the [exact delayed-record dilation](delayed-selector-dilation.md). There is one common Hilbert-space realization on $D$, with a countably additive commuting record that can be copied at the declared cuts. If the target weights have unique limits on the fixed tests, the whole sequence converges on those tests. Subsequence existence alone makes no uniqueness claim. Importantly, this argument does not repair a growing grid by summing its errors. It passes every fixed test to the same subsequence.

A regular time limit can also be obtained if the coherent timing test of the [dense-grid reconstruction](selector-stopping-time-grids.md) holds uniformly with a vanishing modulus. It is enough to verify that inequality up to errors tending to zero on each fixed finite linear combination of histories and bounded Lipschitz functions of the appropriate prefixes. Those matrix elements are finite combinations of the captured Gram forms and pass to the same limits. Bounded Lipschitz prefix functions are dense for the finite measures of each of the histories, so the inequality extends to record-event histories and then their closed spans. The existing strong-continuity construction supplies the real-time dilation. The timing premise concerns coherent tester histories, not just scalar continuity of reduced states.

## 4. Controls on the scope of approximation

* **Finite-dimensional path marginals can converge without a continuous limit.** Give an otherwise trivial quantum process the deterministic perfectly copyable path $\omega_n(t)=\min(nt,1)$ on $[0,1]$. Every finite collection of path values converges, and the marked capture, consistency and dating tests are exact at each $n$. The limiting values are zero at zero and one at every positive rational time. No continuous path has this law. The depolarizing-test paths are not tight in the sup norm.
* **A small capture discrepancy alone need not control long testers.** Compare two sequential $d$-level processes that return fixed outputs. One always reports a final mark zero. The other measures at each incoming port whether the input is $|1\rangle$, silently updates an all-success flag, and reports one only if all $k$ tests pass. In normalized Bell capture those inputs are independently maximally mixed. The marked capture trace difference is exactly $2d^{-k}$, from the flagged branch of weight $d^{-k}$. The physical tester sending $|1\rangle$ at every slot distinguishes the two marked laws with certainty. This control uses positive causal processes. It locates the problem in the normalization and scope of the tested errors, not in positivity.

## 5. Independent checks

I constructed two links with binary classical mark registers and independently perturbed positive normalized capture states. In a direct numerical implementation of the Uhlmann lifts, the final repaired trace changes for perturbation weights $0.04,0.01,0.0025$ were $0.0696215,0.0174234,0.0043570$. Both exact marginal equations held to within $2.1\times10^{-15}$ in trace norm. In the rank-deficient prefix example of §1, marginal defects $0.08,0.02,0.005$ gave joint repair distances $0.4,0.2,0.1$ for the projected pure-state repair, near the off-diagonal lower bound.

In the fixed-channel control of §2, at $\epsilon=0.1,0.025,0.00625,0.0015625$, the smallest marked distance on the specified tester over all product labels was $0.45,0.4875,0.496875,0.499219$. The corresponding public channel distances were $0.2,0.05,0.0125,0.003125$. For the normalized-capture control with $d=2$ and $k=2,4,8,16$, the trace differences were $0.5,0.125,0.0078125,0.0000305176$, with operational total-variation distance one on every grid.
