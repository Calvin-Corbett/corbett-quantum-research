# The exact positive-partial-transpose cost at a balanced cut

The [distributed feedback calculation](selector-distributed-feedback-cost.md) leaves an entanglement gap at a cut where the transported excitation has equal weight in the two regions. For finite-dimensional pure resources and unrestricted local operations and classical communication (LOCC), the known interval is $h_2(1/4)$ to one ebit. Here the lower endpoint is attained exactly by the larger class of operations whose Choi matrices have positive partial transpose across the labs. This establishes the limit of that relaxation at the balanced cut. The LOCC optimum remains open.

## The relaxed instrument

Use $v=|00\rangle$ and $u=(|01\rangle+|10\rangle)/\sqrt2$ on the bath. For an independent pure resource $\eta$, put $w_0=v\otimes\eta$ and $w_1=u\otimes\eta$. The target reports the codeword and returns the corresponding pure bath state. A fine Kraus operator for a mark kills the other codeword, so exactness on these two inputs implies the desired projective instrument on the code with arbitrary external references.

For the positive-partial-transpose (PPT) relaxation, the Choi matrix of each marked operation is positive and stays positive under transpose of Bob's input and output factors together. A product Kraus operator gives a product positive Choi contribution across the labs, so every LOCC instrument obeys these constraints. See [Rains's PPT semidefinite approach](https://arxiv.org/abs/quant-ph/0008047) and [Bandyopadhyay, Brassard, Kimmel and Wootters on entanglement costs of nonlocal measurements](https://arxiv.org/abs/0809.2264).

The zero-mark branch can always reset the bath locally to $v$. On mark one, twirl the output by product unitaries preserving $u$, using the isotropic twirl in the local basis where $u$ is $\Phi^+$. The twirl preserves the required output and the PPT conditions. The Choi matrices then have the form
$$
J_1=X\otimes P+Y\otimes (I-P)/3,\qquad
J_0=(I-X-Y)\otimes |v\rangle\langle v|,\qquad
P=|u\rangle\langle u|.
$$
Here the input factors precede the output factors. In the real Schmidt and bath bases, the code constraints are
$$
Xw_0=Yw_0=Yw_1=0,\qquad Xw_1=w_1 .
$$
Complete positivity and trace preservation hold if $X,Y\succeq0$ and $X+Y\preceq I$. Write $\Gamma$ for partial transpose of Bob's input. On the bath output, $P^\Gamma$ has eigenvalues $+1/2$ and $-1/2$. Thus the remaining PPT conditions are exactly
$$
(3X+Y)^\Gamma\succeq0,\qquad (Y-X)^\Gamma\succeq0,\qquad
I-(X+Y)^\Gamma\succeq0.
$$

## Lower bound for any pure resource

Let $\lambda$ be the largest squared Schmidt coefficient and $s=1-\lambda$. Use $|ab,00\rangle$ for bath occupations $a,b$ paired with the dominant product component of the resource. Since $X$ has eigenvalue one on $w_1$, it has expectation at least $\lambda$ on $|u,00\rangle$. The positivity of $(Y-X)^\Gamma$ gives $X_{ii}\le Y_{ii}$ for any computational basis index $i$. Together with $X+Y\preceq I$ this gives $X_{ii}\le1/2$. Therefore, writing $b=X_{01,00;\,10,00}$,
$$
\lambda \le \langle u,00|X|u,00\rangle \le \frac12+|b| .
$$
Let $i=|00,00\rangle$ and $j=|11,00\rangle$. The off-diagonal entries of $(3X+Y)^\Gamma$ and $(Y-X)^\Gamma$ at $(i,j)$ differ by $4b$, up to complex conjugation. For each of these positive matrices the off-diagonal magnitude is at most the geometric mean of the two corresponding diagonal entries. Adding the two estimates and applying Cauchy–Schwarz gives
$$
4|b|\le 2\sqrt{(X+Y)_{ii}(X+Y)_{jj}}\le 2\sqrt{s}.
$$
The second inequality follows because $X+Y$ vanishes on $w_0$, and $i$ has squared overlap $\lambda$ with $w_0$, while $(X+Y)_{jj}\le1$. Combining the bounds gives $1-s\le(1+\sqrt{s})/2$. Hence $s\ge1/4$, so any allowed pure resource has entropy at least $h_2(1/4)$.

## Exact certificate at the bound

Take $\eta=(\sqrt3\,|00\rangle+|11\rangle)/2$. In its matched Schmidt basis $(00,11)$, let $P_\eta$ project onto $(\sqrt3,1)/2$ and let $P_\perp=I_2-P_\eta$. Define
$$
\begin{gathered}
D=\begin{pmatrix}1/4&\sqrt3/10\\ \sqrt3/10&23/100\end{pmatrix},
\qquad
F=\begin{pmatrix}3/4&-\sqrt3/10\\ -\sqrt3/10&9/16\end{pmatrix},\\
M(a,b)=\begin{pmatrix}a&b\\b&a\end{pmatrix},\qquad
S(A,B)=\frac12\begin{pmatrix}A+B&A-B\\ A-B&A+B\end{pmatrix}.
\end{gathered}
$$
The input index is the integer represented by the four bits $(i_A,i_B,r_A,r_B)$ in that order, starting at zero. The following are the nonzero blocks or indices of $X,Y$. Entries outside the listed blocks are zero.

| Input indices | $X$ | $Y$ |
|---|---|---|
| $(0,3)$ | $0_{2\times2}$ | $P_\perp$ |
| $(1)$ and $(2)$ separately | $1/40$ | $51/100$ |
| $(4,7,8,11)$ | $S(P_\eta,D)$ | $S(P_\perp,F)$ |
| $(5,9)$ and $(6,10)$ separately | $M(3/20,-1/8)$ | $M(4/5,1/8)$ |
| $(12,15)$ | $\operatorname{diag}(0,1/4)$ | $\operatorname{diag}(1,59/100)$ |
| $(13)$ and $(14)$ separately | $3/50$ | $22/25$ |

The $S$ blocks diagonalize into the indicated two-dimensional matrices in the symmetric and antisymmetric bath basis. On $w_1$, $X$ is identity and $Y$ vanishes. Both vanish on $w_0$. The six positivity checks for $X$, $Y$, $I-X-Y$, and the three partial-transpose matrices were verified in exact arithmetic over $\mathbb Q(\sqrt3)$. For direct verification with zero-based integer indices, the input partial transpose reads the $(i,j)$ entry from $(i\mathbin{\mathrm{xor}}d,j\mathbin{\mathrm{xor}}d)$ with $d=(i\mathbin{\mathrm{xor}}j)\mathbin{\mathrm{and}}5$. After this transpose the matrices have blocks indexed by input bath difference $i_A-i_B$ and resource sum $r_A+r_B$, with block dimension at most four. In particular the $(0,12)$ blocks of the first two PPT inequalities are $\begin{pmatrix}1/4&1/2\\1/2&1\end{pmatrix}$ and $\begin{pmatrix}1/4&-1/2\\-1/2&1\end{pmatrix}$. Both have determinant zero, as required at the lower bound.

Thus the relaxed minimum at the balanced cut is exactly $h_2(1/4)\simeq0.811278$ ebits. The explicit channel certificate establishes feasibility in the PPT class. A physically local selector at that cut still needs an LOCC construction or a stronger obstruction to settle the remaining gap to one ebit. This distinction applies to a fixed cut of the continuously transported mode, with the same mark and conditional bath requirements used in the split-dependent calculation.
