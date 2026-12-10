# One-way and two-way feedback for an exact distributed reader

The [distributed meter result](selector-distributed-label-reader.md) uses separate bath couplings and delayed pooling of the meter outputs. This note allows classical messages to control operations on the bath itself. One-way control still requires one ebit of shared pure entanglement. An [explicit interactive reader](selector-interactive-reader.md) uses a pair with Schmidt weights $(2/3,1/3)$ at any cut, including a balanced split. If the first receiver can already read the mark before replying, the exact cost is the entanglement of the excitation itself. The distinction holds for the full marked instrument, including its action on states entangled with an external reference. With arbitrary early interaction, the read-and-restore cost is still optimal to leading order for a vanishing excitation tail.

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

## The exact cost when the receiver can read before replying

The same $h_2(q)$ threshold applies to any protocol with an initially one-way phase in which the first receiver can already determine the exact mark. The parties may then exchange any number of further messages and use arbitrary local quantum operations to restore the bath. The threshold also has a quantitative form. If the initial resource has largest squared Schmidt coefficient $\lambda>p$, the first receiver must still have a positive minimum discrimination error before replying, even if the complete interactive protocol eventually implements the exact instrument.

Call the initial sender Alice and let $\alpha$ be the excitation weight on her side and $\beta=1-\alpha$ the weight on Bob's side. Thus $\{\alpha,\beta\}=\{p,q\}$. Aggregate Alice's messages in the one-way phase into a transcript $j$. During this phase her operations have no input from Bob, so for the analysis Bob may defer all his local operations until he gets $j$. Alice may retain a local environment to purify each operation conditional on $j$. The bath and resource are initially pure, so after Alice's branch the full state on the labs for either codeword is pure when those local environments are included.

On input Alice occupation $i$, write $R_{i,j}$ for the unnormalized state on Bob's resource share after her branch. Write $\sigma$ for that share before Alice acts. Both ensembles satisfy $\sum_j R_{i,j}=\sigma$ by trace preservation. On the vacuum, Bob's conditional state is $V_j=|0\rangle\langle0|\otimes R_{0,j}$. On $u$, denote his unnormalized conditional state by $U_j$. Its two diagonal blocks in Bob's bath basis are $\alpha R_{1,j}$ at occupation zero and $\beta R_{0,j}$ at occupation one. The argument allows off-diagonal blocks and allows Alice to change her own bath occupation.

Let $w_j=\operatorname{tr}U_j$ on input $u$. If the eventual protocol restores $u$ exactly, it must do so in every transcript of positive weight on this input. Each such conditional pure state of the two labs therefore admits a deterministic LOCC conversion to $u$ as the bath state, with auxiliary systems discarded. [Nielsen's theorem](https://arxiv.org/abs/quant-ph/9811053) implies
$
U_j\preceq p w_j I.
$
In particular each diagonal block obeys this upper bound on its own local resource space.

If Bob can determine the mark before replying, the supports of $V_j$ and $U_j$ are orthogonal for each $j$. Compressing $U_j$ to Bob occupation zero shows that $R_{0,j}$ and $R_{1,j}$ have orthogonal supports. The two capped blocks can therefore be added on that common resource space without exceeding the cap,
$
\beta R_{0,j}+\alpha R_{1,j}\preceq p w_j I.
$
Summing gives $\sigma\preceq pI$ because $\sum_j w_j=1$. The resource must have $\lambda\le p$. Conversely, such a pure resource can be converted to $u$ before the run. Alice sends her local occupation bit, Bob measures his occupation and determines the mark, and Bob sends that mark back so both labs can run the swap protocol above. The exact minimum is $h_2(q)$ ebits. For continuous transcripts the same argument uses operator densities and integration in place of sums.

To quantify the obstruction with a smaller resource, use root fidelity $F(X,Y)=\|\sqrt X\sqrt Y\|_1$ for positive operators, including unnormalized branch states. For positive $A,B\preceq b I$,
$
\|A+B\|_\infty\le b+\|\sqrt A\sqrt B\|_\infty.
$
Indeed, $A+B$ and the block matrix with diagonal $A,B$ and off-diagonal $\sqrt A\sqrt B$ and its adjoint have the same nonzero spectrum. Apply the inequality with $A=\beta R_{0,j}$, $B=\alpha R_{1,j}$ and $b=pw_j$. Since $F(V_j,U_j)=\sqrt\alpha F(R_{0,j},R_{1,j})$, summing the norm bounds gives
$
(\lambda-p)_+\le \sqrt\beta\, F(\Omega_v,\Omega_u),\qquad
\Omega_v=\bigoplus_j V_j,\quad \Omega_u=\bigoplus_j U_j.
$
Here $\Omega_v$ and $\Omega_u$ are Bob's normalized states including the transcript register. With equal prior probabilities on the codewords, the optimal pre-reply error $\epsilon_{\rm pre}$ is half of one minus their trace distance. The [fidelity and trace-distance inequality](https://arxiv.org/abs/quant-ph/9712042) gives
$
\epsilon_{\rm pre}\ \ge\
\frac{1-\sqrt{1-(\lambda-p)_+^2/\beta}}2 .
$
The same bound applies if Bob performed local operations during the phase, by data processing. Thus any exact protocol with $\lambda>p$ must allow a reverse message while the mark is still unresolved at the receiver. The [explicit early-reply protocol](selector-interactive-reader.md) improves the cost when $q>1/3$.

Standalone numerical checks covered 600 positive matrix pairs for the block norm inequality and 264 random receiver prefixes satisfying the deterministic-conversion bound, including 198 with $\lambda>p$. The fidelity compression identity agreed to within $1.2\times10^{-15}$. In the threshold construction the two receiver states had zero fidelity for all five split probabilities checked.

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
h_2\!\left(\frac{q}{4p}\right)\ \le\ E_{\min}^{\rm two\text{-}way}\ \le\ h_2(\min\{q,1/3\}).
$$
For the entropy lower bound, every allowed Schmidt spectrum is majorized by $(1-q/(4p),q/(4p),0,\dots)$. These bounds give the order $q\log_2(1/q)$ for small positive $q$. The next result determines the leading coefficient. The one-way threshold remains one ebit for every positive $q$. At $q=0$ the logical mark is a local occupation and requires no shared entanglement.

The two lower bounds on entropy also apply to the entanglement of formation of a mixed resource. In any pure decomposition of that resource, every component of positive weight must separately give the deterministic mark and pure bath output on both $v$ and $u$. These constraints already fix the marked instrument on their span, since the fine Kraus operators of each mark annihilate the other codeword. The respective pure-state lower bound therefore applies to every decomposition.

An exact pure catalyst returned in the same state on both marks cannot supply the missing resource by itself. Entropy of entanglement is additive on the bath and catalyst, since the conditional bath states are pure. If the catalyst were returned, monotonicity on average would require $h_2(1-x(z))\ge z h_2(q)$. At fixed $q>0$ and small $z$, the left side is of order $z^2\log(1/z)$ and the right side is linear in $z$.

## Sharp small-tail cost with arbitrary early interaction

The lower bound can be strengthened using the effect of replacing a pure resource by its largest Schmidt product component. This gives the leading coefficient of the entanglement cost even when classical messages can travel in both directions before either lab knows the mark.

Let $s=1-\lambda$ be the Schmidt tail of the auxiliary resource $|\eta\rangle$. Run the proposed exact protocol with its largest Schmidt product component $|\pi\rangle$ instead, so $|\langle\pi|\eta\rangle|^2=1-s$. The resulting marked instrument on the bath has product Kraus operators after refinement. Write $a$ for its probability of reporting one on vacuum and $\tau_1$ for its unnormalized bath output on input $u$ with mark one. Since the original protocol gives mark zero on $v$, its one-mark effect annihilates $|v\rangle|\eta\rangle$. The component of $|v\rangle|\pi\rangle$ orthogonal to that vector has squared norm $s$, so $a\le s$. On input $u$, the effect for mark one and the pure bath output $u$ has eigenvalue one on $|u\rangle|\eta\rangle$. Positivity then gives
$
\langle u|\tau_1|u\rangle\ge 1-s .
$
Both statements use the same protocol with two choices of the resource state.

For the product-resource run, compress the physical output to the two specified local modes. In a refined one-mark branch let $A_k\otimes B_k$ be its compressed product Kraus operator, and $y_k=(A_k\otimes B_k)|u\rangle$. If the two singular values of the coefficient matrix of $y_k$ are $d_{1,k}\ge d_{2,k}$, its unnormalized pure-state negativity is $n_k=d_{1,k}d_{2,k}$. This is the two-Schmidt-coefficient case of [Vidal and Werner's negativity](https://arxiv.org/abs/quant-ph/0102117). The determinant formula and the column norm bound from the [product reader analysis](selector-distributed-label-reader.md) give
$
\begin{aligned}
n_k&=\sqrt{pq}\,|\det A_k|\,|\det B_k|\\
   &\le \sqrt{pq}\,\|(A_k\otimes B_k)|00\rangle\|\,
                       \|(A_k\otimes B_k)|11\rangle\|.
\end{aligned}
$
Thus $N=\sum_k n_k\le\sqrt{pq\,a}\le\sqrt{pq\,s}$ by Cauchy–Schwarz. The squared norms on $|11\rangle$ sum to at most one by trace nonincrease. The input $|11\rangle$ is only used to bound the physical Kraus operators and can lie outside the required code. With $w_k=\|y_k\|^2$, the trace inequality for singular values gives
$
|\langle u|y_k\rangle|^2
 \le \big(\sqrt p\,d_{1,k}+\sqrt q\,d_{2,k}\big)^2
 \le p\,w_k+2\sqrt{pq}\,n_k.
$
Use $\sum_k w_k\le1$ to obtain
$
1-s\ \le\ p+2pq\sqrt{s},\qquad
s\ \ge\ \underline s(q):=\big(\sqrt{q+p^2q^2}-pq\big)^2 .
$
This improves $q/(4p)$ for every $0<q<1/2$ and agrees with it at the balanced split. For example, at $q=0.1$ the previous tail lower bound was $0.02778$ and this one is $0.05702$. A stronger implicit finite-$q$ bound follows by retaining the singular-value difference. Summing $d_{1,k}^2-d_{2,k}^2=\sqrt{w_k^2-4n_k^2}$ gives at most $\sqrt{w^2-4N^2}$ by concavity, with $w=\sum_k w_k\le1$. The resulting overlap bound is increasing in $N$ up to $N=\sqrt{pq}$ when $w=1$, so
$
1-s\ \le\ \frac12+\frac{p-q}{2}\sqrt{1-4pqs}+2pq\sqrt{s}.
$

For the asymptotic result, the explicit bound is enough. The Schmidt spectrum is majorized by $(1-\underline s(q),\underline s(q),0,\ldots)$, while read-and-restore uses $(p,q)$. As $q\downarrow0$,
$
\frac{\underline s(q)}q=1-2\sqrt q+O(q),\qquad
h_2(\underline s(q))\ \le\ E_{\min}^{\rm two\text{-}way}\ \le\ h_2(\min\{q,1/3\}),\qquad
\frac{E_{\min}^{\rm two\text{-}way}}{h_2(q)}\longrightarrow 1.
$
The early-reply construction improves the upper bound for $q>1/3$. The difference from the read-and-restore upper bound is at most of order $q^{3/2}\log(1/q)$ as the tail vanishes. The same entropy lower bound applies to entanglement of formation for a mixed resource by the pure-decomposition argument above.

In the [continuous-time spin-chain example](selector-transported-label-locality.md), the tail outside a radius-$R$ block obeys $q_R(t)\sim 2(|g|t)^{2(R+1)}/((R+1)!)^2$. Thus as $|g|t\downarrow0$ the optimal pure-resource entanglement across that cut is asymptotic to
$
\frac{4(R+1)}{((R+1)!)^2}(|g|t)^{2(R+1)}
\log_2\!\frac{1}{|g|t}.
$
This is a statement at each cut with delayed feedback available. It counts the resource for a single exact mark and conditional bath output.

A standalone check tested the determinant and overlap inequalities on 800 random product instruments. It also checked that the explicit tail bound matches the older bound at $q=1/2$ and approaches the read-and-restore value with the stated leading coefficient.

## Protocols that retain an orthogonal resource label

There is also an exact obstruction to a broad class of early-interaction protocols. Suppose that for every refined terminal product branch $K_\ell=A_\ell\otimes B_\ell$, at least one lab retains the auxiliary Schmidt labels in mutually orthogonal local output subspaces. The lab may depend on the transcript. More precisely, on that lab the images of the local inputs $|i,r\rangle$ for $i=0,1$ belong to orthogonal subspaces for distinct Schmidt labels $r$. This includes arbitrary rounds of diagonal local filters with feedforward in the occupation and Schmidt bases. Local environments can be retained when applying the criterion.

Write $\lambda_r$ for the resource weights. Orthogonality implies that in a branch whose report is one, $K_\ell|00,rr\rangle=0$ separately for each $r$, since the weighted sum on the supplied resource vanishes. Each product factor can only vanish by killing at least one local vacuum vector. Thus $K_\ell|u,rr\rangle$ is product or zero. For occupied input on the actual resource the pure branch output is
$
|\chi_\ell\rangle=\sum_r|\chi_{\ell,r}\rangle,\qquad
|\chi_{\ell,r}\rangle=\sqrt{\lambda_r} K_\ell|u,rr\rangle .
$
Trace out the lab with the orthogonal labels. The other lab's reduced state is a sum of rank-one operators with separate traces $\|\chi_{\ell,r}\|^2$. Its largest eigenvalue is at least any one of those traces. Exact output on the bath also factors out $u$ in that pure branch, so the same eigenvalue is at most $p\|\chi_\ell\|^2$. In a zero-mark branch the occupied input is annihilated, and orthogonality again makes every $|\chi_{\ell,r}\rangle$ zero separately. Completeness of the fine branches therefore yields
$
\lambda_r=\sum_{\ell:\,m=1}\|\chi_{\ell,r}\|^2
  \ \le\ p\sum_{\ell:\,m=1}\|\chi_\ell\|^2=p
$
for every $r$. The same construction that reads the local occupations and swaps in the resource attains this threshold. To improve on its cost, a protocol would need both early reverse communication and at least one fine terminal branch in which neither lab retains the Schmidt labels in orthogonal output subspaces.

## Timing in a continuum selector

The weights may vary continuously with the cut in the two-region walk. The entanglement statements apply to each specified cut and its code. The two-way construction needs both bath outputs to remain under local control until the exchanged bits arrive. With simultaneous local readout at distance $d$ and signalling speed at most $c$, its restoration can begin at the earliest after $d/c$. A selector requiring the marked bath at the cut must therefore specify whether a pre-shared meter and delayed pooling are available, or whether the physical model permits delayed, message-controlled restoration. The proof pertains to the two-mode instrument and its communication architecture. It does not assume such feedback is available in a general continuum or non-Markovian bath.

A standalone numerical check verified the two mark Choi matrices on the logical code for 44 splits, including the balanced split and $q=10^{-6}$, with maximum entry error below $4\times10^{-16}$. A grid check over the same splits agreed with the analytical optimizer of the lower bound.
