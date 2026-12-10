# A distributed reader for a transported excitation

The [locality bound for a transported label](selector-transported-label-locality.md) diagnoses what a reader confined to one region loses. At a fixed cut, two regions can read the label jointly by comparing local meter outcomes. The classical report, the conditional bath state and the time at which the report is available have different resource requirements.

Take the logical states
$$
|v\rangle=|00\rangle,\qquad |u\rangle=\sqrt p\,|10\rangle+\sqrt q\,|01\rangle,
\qquad p,q>0,\quad p+q=1 .
$$
The local modes can be collective normalized inside and outside wavepackets. Phases can be included in their basis definitions. The target instrument reports zero on $v$ and one on $u$ and preserves each of these branches. It must agree on their entire logical span with arbitrary test references. On this span the occupied label is odd parity.

## A distributed exact bit and the cost of a classical-only reader

Local occupation measurements followed by an XOR of their outputs give the exact label. They also reveal the location of the particle. The resulting odd branch is $p|10\rangle\langle10|+q|01\rangle\langle01|$. Its trace distance from the ideal odd branch is $\sqrt{pq}$, using trace distance with the factor $1/2$.

In fact $\sqrt{pq}$ is optimal for an **exact report with a separable instrument**, including local operations and unlimited classical communication without shared entanglement. Refine the one-report branch into product Kraus operators $A_k\otimes B_k$. Zero false reports on the vacuum imply every such Kraus operator annihilates $|00\rangle$. Hence one of $A_k|0\rangle$ and $B_k|0\rangle$ vanishes, and acting on $u$ leaves at most one of its two product terms in that Kraus branch. The normalized output on $u$ is separable. The witness $W=(|\Phi^-\rangle\langle\Phi^-|)^{T_R}$ has norm $1/2$, has nonnegative expectation on separable states, and has expectation $-\sqrt{pq}$ on $u$. This gives the lower bound, attained by local occupation measurements. On any reference-extended logical input, the odd outcome carries only the input weight and reference state associated with $u$, so the same value is the worst-case full marked-output error.

Even if false labels are allowed, their best possible effect on the leading small-tail cost of a separable instrument is limited. Write $a$ for the false-positive probability on vacuum, and let $\Delta$ be the worst-case full marked trace distance. Then $\Delta\ge a$. For the one-report branch on $u$, compress the output to the two modes if necessary. Each product Kraus contribution has unnormalized negativity
$$
\sqrt{pq}\,|\det A_k|\,|\det B_k|
\le \sqrt{pq}\,\|(A_k\otimes B_k)|00\rangle\|\,
                       \|(A_k\otimes B_k)|11\rangle\| .
$$
The determinant bound is the product of the column norms. The compressed Kraus operators may have smaller norms than the full ones. Summing and using Cauchy–Schwarz gives a total negativity at most $\sqrt{pq}\sqrt a$, since the summed one-report weight on $|11\rangle$ is at most one. The witness $W$ in the one-mark block therefore gives $\Delta\ge\sqrt{pq}(1-\sqrt a)\ge\sqrt{pq}(1-\sqrt\Delta)$. Together with the exact-report construction this implies optimal error $\sqrt q+o(\sqrt q)$ as $q\downarrow0$ even allowing false reports. It improves the leading constant of the single-region reader while leaving a coherence loss.

## When separate couplings and meter pooling can be exact

Consider independent local couplings before any messages between the regions, with a finite-rank shared pure meter resource $|\eta\rangle$ prepared independently of the input. After the couplings the meters can be read and the classical results pooled. Bath operations depending on the remote result are outside this model. Local operations and corrections using only the local record can be included in each local coupling. Then an exact nondestructive instrument on the logical span is possible, with prior resource preparation allowed, exactly when the largest squared Schmidt coefficient of the resource is at most $1/2$.

For necessity, dilate each local coupling to an isometry. The nonselective bath map is no-signalling because the two couplings are local and use only the shared resource, and meter readout with its outcome forgotten leaves the bath marginal unchanged. Exactness fixes the vacuum and $u$ as bath states. On the left, the local channel fixes both $|0\rangle\langle0|$ and $p|1\rangle\langle1|+q|0\rangle\langle0|$. Since $p>0$, it fixes $|1\rangle\langle1|$ as well. The right side has the same property since $q>0$.

Each local output for an occupation eigeninput is therefore pure on the bath qubit. On the support of the resource this forces local isometries of the form $|i\rangle|\alpha\rangle\mapsto|i\rangle A_i|\alpha\rangle$, and similarly $B_j$ on the other side. To see the restriction on the support, expand the local resource density in a Schmidt basis. A mixture has a pure bath marginal only if the bath marginal of each term with positive weight is that same pure state. Write $\chi_{ij}=(A_i\otimes B_j)|\eta\rangle$ for the normalized meter and environment states. Preserving the odd branch coherence of $u$ requires $\chi_{10}=\chi_{01}$. Exact discrimination from vacuum requires $\langle\chi_{00}|\chi_{10}\rangle=0$.

Equality of the odd meter states implies that $A_0,A_1$ have the same range on the resource support, by comparing their reduced density supports. The same holds for $B_0,B_1$. Thus $U=A_0^*A_1$ and $V=B_0^*B_1$ are unitaries on those supports, and
$$
(U\otimes I)|\eta\rangle=(I\otimes V)|\eta\rangle,\qquad
\operatorname{tr}(\rho_L U)=0 .
$$
The first equality implies that $U$ commutes with the left resource density $\rho_L$. If its largest eigenvalue $\lambda_{\max}$ exceeds $1/2$, that eigenvalue is simple and contributes a term of modulus $\lambda_{\max}$ to the trace. All remaining contributions have total modulus at most $1-\lambda_{\max}$, so the trace cannot vanish. This lower bound even allows a joint meter measurement after the local couplings, provided it acts on meters alone.

For sufficiency, a pure resource with $\lambda_{\max}\le1/2$ can be converted deterministically to a Bell pair before the run by [Nielsen's majorization theorem](https://arxiv.org/abs/quant-ph/9811053). At the cut, each lab applies a controlled flip from its local occupation to its half of that pair. The meter stays even for the vacuum and flips to the same odd Bell state for either excitation location. Measuring the two meter bits in their local bases and comparing their parity gives the exact mark, preserving the conditional bath state. One Bell pair and delayed pooling therefore suffice in this architecture. Prior local operations and classical communication cannot evade the threshold on an initial pure resource: each pure preparation branch with positive probability must pass the exactness tests, so it could be converted deterministically to a Bell pair. The combined preparation would then be a deterministic Bell conversion of the initial resource. The local flips admit smooth pulse implementations at a fixed cut, with the local occupation as control.

## Partial entanglement gives a sharp coherence bound

For a pure two-qubit meter with Schmidt weights $\lambda\ge1/2$ and $\mu=1-\lambda$, impose two conditions. The separate couplings preserve each local occupation eigenstate, and the report after pooling is exact. The first condition specifies the usual nondemolition occupation coupling for this approximate-state question. Exact reporting implies that $\chi_{00}$ is orthogonal to both $\chi_{10}$ and $\chi_{01}$, since the reduced meter state for $u$ is their mixture with positive weights $p,q$. The retained coherence in the odd branch is $\kappa=\langle\chi_{01}|\chi_{10}\rangle$. Ignoring finer meter outcomes after assigning the exact mark leaves this overlap unchanged.

The matrices $U=A_0^*A_1$ and $V=B_0^*B_1$ are now contractions rather than necessarily unitaries. In the Schmidt bases they have zero weighted trace, $\lambda U_{00}+\mu U_{11}=0$ and likewise for $V$. Cauchy–Schwarz on the expression $\kappa=\langle\eta|U\otimes V^*|\eta\rangle$ gives
$$
|\kappa|\le\sqrt{Q(U)Q(V)},\qquad
Q(U)=\sum_{i,j=0}^1\sqrt{\lambda_i\lambda_j}|U_{ij}|^2 .
$$
For $0<\mu\le1/2$, put $b=|U_{11}|$. Then $|U_{00}|=(\mu/\lambda)b$. The row and column containing $U_{11}$ each have squared norm at most one, so both off-diagonal squares are at most $1-b^2$. Consequently
$$
Q(U)\le 2\sqrt{\lambda\mu}
       +\left(\frac{\mu}{\lambda}-2\sqrt{\lambda\mu}\right)b^2
\le 2\sqrt{\lambda\mu}.
$$
The product-state endpoint follows directly from the zero diagonal matrix elements on the supported Schmidt coefficient. This bounds the retained coherence.

The controlled-flip circuit with meter $\sqrt\lambda|00\rangle+\sqrt\mu|11\rangle$ attains the bound. Its odd meter states have overlap $2\sqrt{\lambda\mu}$, and their computational-basis readouts both give odd parity. The exact worst-case marked-output trace distance in this class is therefore
$$
\sqrt{pq}\left(1-2\sqrt{\lambda\mu}\right).
$$
Indeed on $u$ the only error is the missing off-diagonal entry, and on a reference-extended logical input the odd-block difference is multiplied by its input weight in that branch. A maximally entangled meter eliminates the error. A product meter retains the exact parity report and loses the entire odd-branch coherence.

## When the bit is available

Before the local meter records can be combined, the observed label at either lab is limited by the distinguishability of its own input reductions. A fixed shared resource independent of the bath cannot increase their trace distance by local operations. For the left lab, that distance is $p$, so its minimum equal-prior error for the two input labels is $q/2$ until communication. The right lab has the corresponding bound $p/2$. The Bell-meter circuit emits two local bits whose parity is exact, while each individual bit in that circuit is fair. The label is available where those reports meet, in their common causal future.

The result is for a specified transported cut and a specified distributed coupling architecture. It gives an exact resource condition for separate couplings followed by meter-only pooling, and a sharp partially entangled tradeoff for occupation-preserving couplings with exact labels. Protocols that update the bath using remote feedback after pooling have a different resource question. Obtaining an exact local bit at its declared release time still requires access to the other region's report.

The parity circuit is an established nonlocal measurement technique. See [Jiang, Li and Li](https://doi.org/10.1364/oe.487883) for a nonlocal product measurement scheme using related controlled flips, and [Bandyopadhyay](https://doi.org/10.1103/PhysRevA.75.052313) for entanglement-preserving local discrimination. The results here apply these ideas to the transported vacuum–excitation code and the full marked instrument. No priority claim is made.
