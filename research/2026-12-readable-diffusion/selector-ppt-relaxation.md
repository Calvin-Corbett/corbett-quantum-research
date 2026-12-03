# The exact positive-partial-transpose cost at a balanced cut

The [distributed feedback calculation](selector-distributed-feedback-cost.md) leaves an entanglement gap at a cut where the transported excitation has equal weight in the two regions. For finite-dimensional pure resources and unrestricted local operations and classical communication (LOCC), the known interval is $h_2(1/4)$ to one ebit. Here the lower endpoint is attained exactly by the larger class of operations whose Choi matrices have positive partial transpose across the labs. This establishes the limit of that relaxation at the balanced cut. The equality conditions also show that no exact LOCC protocol attains that endpoint.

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

## A local protocol cannot attain the relaxed endpoint

At the balanced cut, the resource with squared Schmidt coefficients $(3/4,1/4)$ cannot implement the exact instrument by LOCC. Equality in the entanglement bound forces each first local operation to be proportional to an isometry on the whole local input support. The same argument applies after every transcript. This excludes exact attainment by a protocol with any finite number of rounds, or by one with a countable sequence of rounds whose output mark is a measurable function of its transcript.

Write $\lambda=3/4$, $s=1/4$, $|\eta\rangle=\sqrt\lambda\,|00\rangle+\sqrt s\,|11\rangle$, and $\pi=|00\rangle$ on the resource. Let $P_j(x)$ be the probability of a transcript prefix $j$ with full input $x$, and $P_{j,m}(x)$ the probability of that prefix and eventual mark $m$.

### Equality fixes the prefix statistics

Consider running the same protocol with the product resource $\pi$. Let $a$ be the probability of mark one on $v\pi$. Compress the output bath in each refined mark-one branch to the local two-mode code factors, and let $b$ be the summed compressed weight on input $|11\rangle\pi$. Also let $w$, $N$ and $G$ be the summed compressed weight, summed pure-state negativity, and overlap with $u$, respectively, on input $u\pi$ in these branches. The determinant and overlap bounds in the [product-resource comparison](selector-distributed-feedback-cost.md#sharp-small-tail-cost-with-arbitrary-early-interaction) give
$$
\lambda\le G\le \tfrac12w+N\le \tfrac12+\tfrac12\sqrt{ab}\le\tfrac34.
$$
The last step uses $a\le s$ and $b\le1$. All steps are equalities. Thus $a=s$, $b=1$, and Cauchy–Schwarz in the determinant bound forces the squared product-Kraus norms on $v\pi$ and $|11\rangle\pi$ in every fine mark-one branch to have ratio $s:1$. Compression leaves these weights unchanged because the sums before and after compression agree. In particular $|11\rangle\pi$ always gives mark one, and summing over the descendants of any prefix gives $P_{j,1}(v\pi)=sP_j(|11\rangle\pi)$.

On the vacuum, the one-mark effect kills $v\eta$. Its false-positive probability on $v\pi$ is exactly $s$. Therefore that effect is identity on the vacuum paired with $\eta_\perp=\sqrt s\,|00\rangle-\sqrt\lambda\,|11\rangle$. The zero-mark effect, and each positive prefix contribution to it, annihilates $v\eta_\perp$. Since $\pi=\sqrt\lambda\,\eta+\sqrt s\,\eta_\perp$, this gives $P_{j,0}(v\pi)=\lambda P_j(v\eta)$. Adding the two mark contributions gives the prefix identity
$$
P_j(v\pi)=\lambda P_j(v\eta)+sP_j(|11\rangle\pi).
$$

### Each first local effect is scalar

Use the two coherent input tests $|\psi_\pm\rangle=(|v\rangle\pm2|u\rangle)/\sqrt5$ with the supplied resource $\eta$. Each bath test has largest squared Schmidt coefficient $4/5$, with local leading vector
$$
|a_\pm\rangle=(\sqrt2\,|0\rangle\pm |1\rangle)/\sqrt3
$$
on both labs. The largest squared Schmidt coefficient across the labs including the resource is $3/5$. At the end of an exact run, after discarding the auxiliary systems locally, the average of that coefficient is $(1/5)\cdot1+(4/5)\cdot(1/2)=3/5$. The largest coefficient is nondecreasing on average under pure-state LOCC, equivalently Vidal's second Schmidt-tail monotone is nonincreasing. For a local measurement this follows directly by writing the opposite reduced state as the sum of its positive branch reductions and using convexity of the largest eigenvalue. See [Vidal](https://arxiv.org/abs/quant-ph/9902033) and [Jonathan and Plenio](https://arxiv.org/abs/quant-ph/9903054).

Suppose Alice acts first. Refine the local outcomes or retain a local environment so that each outcome has a pure state on the two labs. Let $E_j$ be the effect of one such outcome on Alice's occupation qubit and resource qubit. Equality forces Bob's pre-measurement leading vector for each of the two tests to remain a leading vector of his branch reduction. Indeed, its expectation in the sum is the sum of its branch expectations, each bounded above by the respective largest eigenvalue. The initial tests with $\eta$ have full Schmidt rank on the four-dimensional local spaces. The Schmidt-basis matrix elements of Bob's branch reduction therefore imply that $E_j$ has $|a_+,0\rangle$ and $|a_-,0\rangle$ as eigenvectors. Their overlap is $1/3$, so their eigenvalues agree. They span the local bath space with resource label zero. Consequently
$$
E_j=e_j I_2\oplus F_j
$$
in the Alice resource basis.

Both $P_j(v\pi)$ and $P_j(|11\rangle\pi)$ now equal $e_j$. The prefix identity gives $P_j(v\eta)=e_j$. The largest eigenvalue of Bob's unnormalized state after Alice's outcome is $(3/5)e_j$ for either coherent test. Its eventual average is $(1/5)P_j(v\eta)+(2/5)P_j(u\eta)$, since each terminal branch belongs to one mark and has no amplitude from the other codeword. Equality gives $P_j(u\eta)=e_j$. The local bath reductions of $v$ and $u$ are respectively $|0\rangle\langle0|$ and $I_2/2$, so the two probability equalities imply $(F_j)_{00}=e_j$ and $\operatorname{tr}F_j=2e_j$.

The conditional states from $v\eta$ and $u\eta$ must be orthogonal after outcome $j$, because the continuation reports different marks with certainty. Their overlap after Alice's map is proportional to $s(F_j)_{01}$, so the off-diagonal entries also vanish. Thus $F_j=e_j I_2$ and $E_j=e_j I_4$. Bob as first actor gives the same conclusion by the swap symmetry of the inputs. These linear constraints on the local effect were checked exactly, including the two leading Schmidt vectors and the complex off-diagonal condition.

Every nonzero first branch acts on the input support as a known local isometry times $\sqrt{e_j}$ and has input-independent probability. Absorb that isometry into the subsequent local operations. The continuation at that branch is again exact on the same two inputs and resource, so the argument repeats. All finite prefixes then have identical laws for $v\eta$ and $u\eta$, which precludes distinct certain marks even for an output determined by the full countable transcript.

### Consequence of a bound on communication rounds

The entropy lower bound is attained by a pure Schmidt spectrum only at $(3/4,1/4)$. Hence every exact LOCC implementation uses strictly more than $h_2(1/4)$ ebits. For any fixed round cap, there is also a positive gap above that number. To see this, suppose exact implementations with that cap had pure resource entropies tending to the endpoint. Their largest Schmidt coefficient would tend to $3/4$. The entropy conditioned on the rest of the Schmidt spectrum would tend to zero by the binary entropy decomposition, so the next coefficient would tend to $1/4$ and the remaining mass would vanish. In local Schmidt bases, replacing those resources by the embedded $(3/4,1/4)$ pair would then give a sequence of fixed-round approximate implementations with error tending to zero by trace-distance contraction. The marked maps on the fixed bath and rank-two input resource spaces would have an exact fixed-round limit by compactness, contradicting the scalar-effect argument. See [Chitambar, Leung, Mančinska, Ozols and Winter](https://arxiv.org/abs/1210.4583) for compactness at fixed round count.

This result leaves open whether the infimum over unbounded round counts can approach the relaxed endpoint. The one-ebit local construction remains an upper bound at the balanced cut.
