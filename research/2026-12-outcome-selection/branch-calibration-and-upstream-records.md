# What branch calibration and redundant records certify

A detector can be correct on every branch calibration with probability arbitrarily close to one, yet give an almost opposite answer on a coherent superposition. This can happen with a projective readout whose final result can be copied exactly. A bound below shows how evidence from separately formed records of the input branches suppresses the discrepancy. Arbitrarily many readers with the same individual record quality and perfect agreement can fail to give that suppression when their records share a single source of uncertainty.

## 1. From branch tests to a uniform readout bound

In the [two-setting spin detector](basis-programming-by-detector-state.md), the optimal calibration error on eigenstates was smaller than the worst error on arbitrary states. Here there is one fixed detector and $N$ orthogonal input branches $|i\rangle$. The detector is described by a positive operator-valued measure (POVM) $\{M_j\}_{j=1}^N$, with no postselection. Write
$$
 T_{ji}=\langle i|M_j|i\rangle,\qquad T_{ii}\ge1-\epsilon ,
$$
for its full branch calibration table and its uniform guarantee. The ideal measurement on a state $\rho$ would give $p_i=\rho_{ii}$. The classical prediction from the table is $q_j^{\rm tab}=\sum_iT_{ji}p_i$. It corresponds to a valid detector with effects $\operatorname{diag}(M_j)$, where $\operatorname{diag}$ removes off-diagonal entries in the input-branch basis. The two detectors agree on every calibration input by construction. Their effect on a coherent input is the question.

Allow a physical record interaction before this detector. It is an isometry on the stated branch space of the form
$$
 |i\rangle\ \longmapsto\ |i\rangle\otimes|E_i\rangle,\qquad
 G_{ij}=\langle E_i|E_j\rangle,\qquad
 \eta=\max_{i\ne j}|G_{ij}| .
$$
The later detector accesses only the branch system. The environment states and their records are outside that detector's control, and there is no operation that recombines them with the detector input. The effective detector effects are $G\circ M_j$, where $\circ$ is the entrywise product. The model with no earlier record has $\eta=1$. This form describes a basis-preserving record interaction and does not assume a pre-existing selected label.

The quantum measurement literature separates diagonal calibration errors from coherent errors and uses worst-case operational distance between POVMs. The histories literature studies accumulation of small interference terms under coarse graining. The problem here is to bound the coherent discrepancy using only the measured branch table and the overlaps left by an earlier record interaction, and to test that bound with two kinds of detector records. [Maciejewski, Zimborás and Oszmaniec, detector tomography](https://arxiv.org/abs/1907.08518). [Dowker and Halliwell, decoherence of histories](https://doi.org/10.1103/PhysRevD.46.1580). [McElwaine, approximate consistency](https://arxiv.org/abs/quant-ph/9506034).

For an event $S$ consisting of any subset of output labels, let $F_S=\sum_{j\in S}M_j$ and $t_i=\sum_{j\in S}T_{ji}$. Put
$$
 a_S=\sum_{i\in S}(1-t_i),\qquad
 b_S=\sum_{i\notin S}t_i,\qquad
 L_S^2=\sum_i t_i(1-t_i).
$$
Taking total variation on the whole output distribution, the exact uniform coherent discrepancy is
$$
 \Delta=\sup_\rho \operatorname{TV}(q_\rho,q_\rho^{\rm tab})
       =\max_{S}\|G\circ(F_S-\operatorname{diag}F_S)\|_\infty .
 \tag{1}
$$
The first maximization over $S$ is the event characterization of total variation. Interchanging the finite maximum over events with the supremum over states gives the operator norm of each Hermitian difference. The following bound uses quantities available on the calibration table:
$$
 \Delta\ \le\ \eta\max_S\min\!\left\{
     L_S,\ \sqrt{\min(a_S,b_S)}+\max(a_S,b_S)
                               \right\}. \tag{2}
$$
The diagonal table gives no coherent discrepancy when the records are orthogonal ($\eta=0$).

**Proof.** Write $F=F_S$. Its positivity and normalization give $F^2\le F$. Thus the squared Frobenius norm of its off-diagonal part is $\operatorname{tr}F^2-\sum_i t_i^2\le L_S^2$. The operation $G\circ$ multiplies each off-diagonal entry by a number of modulus at most $\eta$, and the operator norm is bounded by the Frobenius norm. This proves the first bound inside (2).

For the second bound, split the basis between $S$ and its complement and write the diagonal blocks of $F$ as $I-A$ and $B$, with off-diagonal block $C$. Here $A,B\ge0$ and their traces are $a_S,b_S$. Positivity of $F-F^2$ implies
$$
 CC^\dagger\le A-A^2,\qquad C^\dagger C\le B-B^2 .
$$
In particular $\|C\|_{\rm F}^2\le\min(a_S,b_S)$. After subtracting the full diagonal of $F$, the remaining entries within the two diagonal blocks have Frobenius norm at most $\operatorname{tr}A$ and $\operatorname{tr}B$. This uses $\|A\|_{\rm F}\le\operatorname{tr}A$ and the corresponding inequality for $B$. Multiply these bounds by $\eta$. In the full Hermitian matrix the norm of the off-block term equals the norm of its single rectangular block. Combining it with the norm of the block-diagonal part proves (2).

With only the uniform calibration guarantee and $N\ge2$, (2) gives
$$
 \Delta\le\min\!\left\{1,\ \eta\sqrt{N\epsilon},\
          \eta\big[\sqrt{\lfloor N/2\rfloor\epsilon}+(N-1)\epsilon\big]\right\}.
 \tag{3}
$$
The events $S=\varnothing$ and $S$ equal to the full set have zero discrepancy. For the other events $a_S\le |S|\epsilon$ and $b_S\le(N-|S|)\epsilon$. Also $L_S^2\le N\epsilon$. The table itself differs from the ideal law by at most $\epsilon$ in total variation, by convexity applied to its calibrated columns. Thus the error relative to the ideal branch measurement is at most $\epsilon+\Delta$, capped at one. Equation (3) is a guarantee for arbitrary coherent inputs in the tested branch space with no external reference measurement. It includes the number of branches because a per-branch error bound is local in the basis.

## 2. A projective detector with the same table as its classical version

Take $N=2m$. Divide the branches into equal groups $A,B$ and let $|u\rangle,|v\rangle$ be the normalized uniform vectors on the two groups. Rotate these two modes by an angle $\vartheta\in[0,\pi/2]$ while leaving their orthogonal complement fixed. In particular $U|u\rangle=\cos\vartheta|u\rangle+\sin\vartheta|v\rangle$ and $U|v\rangle=-\sin\vartheta|u\rangle+\cos\vartheta|v\rangle$. Then read in the original branch basis, with effects $M_j=U^\dagger|j\rangle\langle j|U$. In every basis test the correct output has probability
$$
 1-\epsilon=\left[1-\frac{1-\cos\vartheta}{m}\right]^2.
 \tag{4}
$$
The detector and the POVM obtained by discarding the off-diagonals of each $M_j$ have exactly the same full calibration table, even when the table includes all rare mislabels.

For the event that the output is in $A$, let $F=U^\dagger P_AU$. On $\operatorname{span}(u,v)$ its discrepancy from its diagonal is
$$
 F-\operatorname{diag}F=
 \begin{pmatrix}
   -\sin^2\vartheta(1-1/m) & -\sin\vartheta\cos\vartheta\\
   -\sin\vartheta\cos\vartheta & \sin^2\vartheta(1-1/m)
 \end{pmatrix}.
$$
On the complement there are only diagonal-block shifts of magnitude $\sin^2\vartheta/m$. For $m\ge2$, the event discrepancy in (1) with no earlier record is therefore
$$
 \Delta_A=\sin\vartheta\sqrt{\cos^2\vartheta+
                               \sin^2\vartheta(1-1/m)^2}. \tag{5}
$$
In the small-budget limit $\vartheta\downarrow0$, $\epsilon\sim\vartheta^2/m$ and $\Delta_A\sim\sqrt{m\epsilon}$. This matches the leading term in the uniform upper bound (3) for $N\epsilon\to0$. At $\vartheta=\pi/2$, the uniform coherent input $|u\rangle$ goes entirely into $B$, whereas its table predicts $A$ with probability $1-1/m$. For $N=1024$, basis calibration is $99.6098\%$ correct for every branch and the discrepancy on that one input and event is $99.8047$ percentage points. In particular an error of order $1/N$ in each basis calibration can still allow an order-one error on coherent inputs.

A direct interference test holds the branch populations fixed. Input $|\psi_\phi\rangle=(|u\rangle+e^{i\phi}|v\rangle)/\sqrt2$ has uniform populations in the full basis for every $\phi$. The table predicts probability $1/2$ for the event $A$. The detector instead gives $1/2-\sin\vartheta\cos\vartheta\cos\phi$. When all prior-record pair overlaps are equal to the same real $\eta$, the modulation is multiplied by $\eta$. This gives a phase-sweep test without needing to estimate every off-diagonal element individually. The final projective outcome of this detector can be copied to arbitrarily many readable registers. Copying that outcome preserves its probabilities.

## 3. What multiple earlier records buy

Suppose the earlier record states factor across $K$ fragments, $|E_i\rangle=\bigotimes_{k=1}^K|e_i^{(k)}\rangle$, and the fragments remain outside the later detector's control. The overlap for each pair of branches is the product of the fragment overlaps. This is the independent-copy condition. The prior literature uses independent environmental records to explain amplification and connects redundant records with history consistency. [Zwolak, Riedel and Zurek, amplification and Chernoff information](https://arxiv.org/abs/1312.5373). [Riedel, Zurek and Zwolak, redundant records of consistent histories](https://arxiv.org/abs/1312.0331). The [redundant moving-pointer calculation](redundant-moving-pointer-outcomes.md) instead tracked the distinguishability of first-hit records from a prescribed collapse mechanism.

One can bound the overlaps operationally. If the $k$th fragment has a reader that reports each tested branch with probability at least $1-\delta_k$, $\delta_k\le1/2$, then for $i\ne j$
$$
 |\langle e_i^{(k)}|e_j^{(k)}\rangle|
     \le 2\sqrt{\delta_k(1-\delta_k)}.
$$
Coarsen the fragment readout to whether it reports $i$. Its probabilities under the two preparations are at least $1-\delta_k$ and at most $\delta_k$. By splitting the inner product with the two effects and applying Cauchy–Schwarz, the overlap is bounded by the binary affinity. The maximum in these ranges is the displayed value. Thus the fragment readout quality and the stated physical factorization give $\eta\le\prod_k 2\sqrt{\delta_k(1-\delta_k)}$ in (2). No such multiplication follows merely from individually consistent or highly agreeing records.

**Equal individual tests, unequal suppression.** In each fragment choose an orthogonal erasure symbol $|0\rangle$ and the $N$ branch labels $|i\rangle$. Fix $0<g<1$. Compare the two earlier record couplings
$$
 |E_i^{\rm independent}\rangle=
      (\sqrt g|0\rangle+\sqrt{1-g}|i\rangle)^{\otimes K},\qquad
 |E_i^{\rm shared}\rangle=
      \sqrt g\,|0\rangle^{\otimes K}+\sqrt{1-g}\,|i\rangle^{\otimes K}.
$$
For a prepared branch $i$, every fragment under either coupling reports $i$ with probability $1-g$ and erasure with probability $g$ under the same coordinate readout. With shared erasure the readers agree exactly, yet the pair overlap for $i\ne j$ is $g$ for every $K\ge1$. In the independent case it is $g^K$. The reduced branch dynamics is accordingly $g^K\rho+(1-g^K)\operatorname{diag}\rho$ or $g\rho+(1-g)\operatorname{diag}\rho$. Conditioning on all erasures leaves the branch state fully coherent in both examples. The all-erasure probability under the shared coupling stays $g$ no matter how many observers see the exact same record.

These two couplings give an exact comparison for the same downstream detector and the phase sweep of §2. The independent records suppress the fringe by $g^K$. Copies of the shared-erasure record leave it at $g$ for any number of readers. Both can arise from fixed controlled isometries because the branch labels are orthogonal. The distinction is where the record is formed and whether new fragments carry independent evidence about the original branch. Orthogonal inaccessible upstream records remove the coherent readout discrepancy in this model. A model that supplies actual single outcomes still has to specify what makes a record actual.

## 4. Independent checks

Direct matrix exponentiation constructed the two-mode detector in dimensions $4,16,64,128$. Numerical diagonalization of the coarse effect reproduced (4) and (5) to absolute error below $3\times10^{-14}$. For $N=16,\vartheta=0.07$, the coarse discrepancy was $0.06990274$, about $0.998891$ times $\sqrt{m\epsilon}$. At $N=64,\vartheta=\pi/4$ the coarse discrepancy was $0.69614592$. With $g=0.4$, four independent earlier fragments lowered it to $0.01782134$. Four shared-erasure fragments left it at $0.27845837$.

Direct tensor products for three labelled branches and three fragments gave overlaps $0.064$ (independent) and $0.4$ (shared), with identical individual fragment readout probabilities. Independently, 25 mixed projective POVMs in dimensions 3 to 7 and normalized random three-fragment record Gram matrices were generated with seed 20261209. All 1,190 nontrivial output subsets passed (2), and the largest observed ratio of the exact spectral discrepancy to the bound was $0.624$ rounded up. These calculations check the proof and its example instances using synthetic states.

The [single-atom photon analysis](atomic-redundant-record.md) uses real separately readable labels and full parity measurements to test whether sequential copying already destroys the shared phase.
