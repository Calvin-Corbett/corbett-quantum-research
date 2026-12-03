# One-way and two-way feedback for an exact distributed reader

The [distributed meter result](selector-distributed-label-reader.md) uses separate bath couplings and delayed pooling of the meter outputs. This note allows classical messages to control operations on the bath itself. One-way control still requires one ebit of shared pure entanglement. With messages in both directions, an exact reader can use less than one ebit when the excitation has unequal weights. The distinction holds for the full marked instrument, including its action on states entangled with an external reference.

Fix a cut of the two-region [continuously transported mode](selector-transported-label-locality.md). Use logical bath states
$$
|v\rangle=|00\rangle,\qquad
|u\rangle=\sqrt p\,|10\rangle+\sqrt q\,|01\rangle,\qquad
p+q=1,\quad p\ge q>0 .
$$
The local one-excitation states include any known phases in the chosen mode bases. Write $P_0=|v\rangle\langle v|$ and $P_1=|u\rangle\langle u|$. On their span the target operations are $\rho\mapsto P_m\rho P_m$ with classical mark $m$. The shared resource arrives independently of the bath and reference. The operations use local quantum systems and classical messages, with no quantum communication. The statements about the exact shared resource refer to a finite-dimensional pure state.

## One-way communication requires one ebit

Suppose classical messages can go from Alice to Bob. The mark can be computed by Bob after all messages arrive. A report computed by a third party from both local transcripts is covered as well, since Alice can forward her transcript to Bob for that final calculation. With no messages returning to Alice, the protocol can be written as an Alice instrument with transcript $j$ followed by Bob's conditional operation, including his mark readout. Each party can use private local operations and ancillas. The same proof applies when the sending direction is reversed.

Let $\sigma$ be Bob's share of the pure resource. The nonselective output on Alice's bath is determined by her local operation. On vacuum it is $|0\rangle\langle0|$. On $u$ it is $p|1\rangle\langle1|+q|0\rangle\langle0|$. Linearity and $p>0$ force Alice's local channel with her share of the resource to leave the occupation-one input in $|1\rangle\langle1|$. Purity for both occupation inputs then forces every transcript branch, on the support of her resource share, to send occupation $i$ to the same output occupation $i$. This follows by expanding her share in eigenvectors of positive weight and using positivity of each contribution to the bath output.

For fixed input occupation $i$, let $R_{i,j}$ be Bob's unnormalized resource state after Alice's branch $j$, before Bob acts. For each $i$, the sum over $j$ equals $\sigma$ by trace preservation on Alice's side. On input $u$, the bath output in every branch $j$ of positive weight is proportional to $|u\rangle\langle u|$, because the total bath output is pure. Thus Alice's occupation probabilities in that branch have the ratio $p:q$. Bob's trace-preserving operation with the mark forgotten leaves Alice's branch marginal unchanged. Before it, those two unnormalized probabilities are $p\,\operatorname{tr}R_{1,j}$ and $q\,\operatorname{tr}R_{0,j}$. Consequently
$$
\operatorname{tr}R_{1,j}=\operatorname{tr}R_{0,j}=:s_j,\qquad
\sum_j s_j=1 .
$$
This equality also covers zero-weight branches.

For vacuum input, Bob receives local bath occupation zero with resource $R_{0,j}$ and must report zero. On input $u$, Bob's input marginal in the same branch is the positive sum of the components $p|0\rangle\langle0|\otimes R_{1,j}$ and $q|1\rangle\langle1|\otimes R_{0,j}$. He must report one on each component. His mark effect compressed to local bath occupation zero thus perfectly distinguishes $R_{0,j}$ and $R_{1,j}$. Their supports are orthogonal. Since both have trace $s_j$,
$$
R_{0,j}+R_{1,j}\preceq s_j I,\qquad
2\sigma=\sum_j (R_{0,j}+R_{1,j})\preceq I.
$$
For a continuous transcript the same inequalities hold for the positive operator densities with respect to the transcript probability measure, and summation becomes integration.

The largest squared Schmidt coefficient is therefore at most $1/2$. This implies at least one ebit of entropy and suffices to convert the resource deterministically to a Bell pair by [Nielsen's theorem](https://arxiv.org/abs/quant-ph/9811053), using Alice-to-Bob communication. After each local occupation controls a flip on that lab's meter half, Alice can send her meter bit to Bob to compute parity. The meter state is identical for the two excitation locations. The bath output therefore implements the target on the whole code. This proves the exact threshold for one-way communication, even with arbitrary local feedback at the receiver.

## Two-way feedback permits a smaller exact resource

Prepare a pair in state $u$ on fresh local modes. Each lab measures its own bath occupation and sends the bit to the other lab. On the even branch, the labs output vacuum and keep the resource pair. On the odd branch, both labs swap their bath mode with their half of the pair. Thus the conditional output on the odd branch is $u$.

For a pure input with an arbitrary reference, write its code components as $|v\rangle|r_0\rangle+|u\rangle|r_1\rangle$, with unnormalized reference vectors. The vacuum fine outcome gives $|v\rangle|r_0\rangle$. The occupied fine outcomes, after replacement, give $\sqrt p\,|u\rangle|r_1\rangle$ and $\sqrt q\,|u\rangle|r_1\rangle$. Summing their density operators gives the target marked output, and linearity covers mixed inputs. The internal location record is independent of the reference conditional on the logical mark. The statement of exactness concerns the given input code, where the relative wavepacket amplitudes are known.

This construction uses a resource with entropy $h_2(q)$ ebits, where $h_2$ is binary entropy in bits. For the protocol that first measures both bath occupations with the resource untouched and then restores the bath, $h_2(q)$ is the minimum pure resource entanglement. On every occupied fine outcome the bath has become a product state, and the exact output requires deterministic conversion of the shared resource to a pure state with Schmidt probabilities $(p,q)$. [Nielsen's theorem](https://arxiv.org/abs/quant-ph/9811053) gives the necessary and sufficient largest-coefficient threshold $\lambda_{\max}\le p$ for this protocol.

## Lower bound for arbitrary two-way feedback

Consider the input $|\psi_z\rangle=\sqrt{1-z}\,|v\rangle+\sqrt z\,|u\rangle$. Its largest squared Schmidt coefficient is
$$
x(z)=\frac{1+\sqrt{1-4pqz^2}}2 .
$$
Let $\lambda$ be the largest squared Schmidt coefficient of the supplied pure resource. The input on the two labs starts with largest coefficient $\lambda x(z)$. At the end, the probability of mark one is $z$ and the bath in each refinement of that branch has the pure state $u$. Equivalently, both parties can discard their extra local systems and keep just the bath and the mark. Vidal's monotone $E_2=1-\lambda_{\max}$ cannot increase on average in such a pure-output ensemble. [Vidal's pure-state monotones](https://arxiv.org/abs/quant-ph/9902033) and [Jonathan and Plenio's ensemble theorem](https://arxiv.org/abs/quant-ph/9903054) give
$$
1-\lambda x(z)\ \ge\ zq .
$$
The derivative condition for minimizing $(1-zq)/x(z)$ in the interior is $x(z)(2x(z)-1)=2pz(1-zq)$. Using $x(z)(1-x(z))=pqz^2$ reduces it to $x(z)=2pz$. This gives the unique interior minimum $z_*=2/(1+3p)$ and hence
$$
1-\lambda\ \ge\ \frac{q}{4p},\qquad
h_2\!\left(\frac{q}{4p}\right)\ \le\ E_{\min}^{\rm two\text{-}way}\ \le\ h_2(q).
$$
For the entropy lower bound, every allowed Schmidt spectrum is majorized by $(1-q/(4p),q/(4p),0,\dots)$. The bounds give the order $q\log_2(1/q)$ for small positive $q$. The optimal cost within the displayed interval remains open. The one-way threshold remains one ebit for every positive $q$. At $q=0$ the logical mark is a local occupation and requires no shared entanglement.

The two lower bounds on entropy also apply to the entanglement of formation of a mixed resource. In any pure decomposition of that resource, every component of positive weight must separately give the deterministic mark and pure bath output on both $v$ and $u$. These constraints already fix the marked instrument on their span, since the fine Kraus operators of each mark annihilate the other codeword. The respective pure-state lower bound therefore applies to every decomposition.

An exact pure catalyst returned in the same state on both marks cannot supply the missing resource by itself. Entropy of entanglement is additive on the bath and catalyst, since the conditional bath states are pure. If the catalyst were returned, monotonicity on average would require $h_2(1-x(z))\ge z h_2(q)$. At fixed $q>0$ and small $z$, the left side is of order $z^2\log(1/z)$ and the right side is linear in $z$.

## Timing in a continuum selector

The weights may vary continuously with the cut in the two-region walk. The entanglement statements apply to each specified cut and its code. The two-way construction needs both bath outputs to remain under local control until the exchanged bits arrive. With simultaneous local readout at distance $d$ and signalling speed at most $c$, its restoration can begin at the earliest after $d/c$. A selector requiring the marked bath at the cut must therefore specify whether a pre-shared meter and delayed pooling are available, or whether the physical model permits delayed, message-controlled restoration. The proof pertains to the two-mode instrument and its communication architecture. It does not assume such feedback is available in a general continuum or non-Markovian bath.

A standalone numerical check verified the two mark Choi matrices on the logical code for 44 splits, including the balanced split and $q=10^{-6}$, with maximum entry error below $4\times10^{-16}$. A grid check over the same splits agreed with the analytical optimizer of the lower bound.
