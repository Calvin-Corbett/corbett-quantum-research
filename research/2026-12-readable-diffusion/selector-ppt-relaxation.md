# The exact positive-partial-transpose cost at a balanced cut

The [distributed feedback calculation](selector-distributed-feedback-cost.md) leaves an entanglement gap at a cut where the transported excitation has equal weight in the two regions. For finite-dimensional pure resources and unrestricted local operations and classical communication (LOCC), the bounds here can be combined with the [interactive reader](selector-interactive-reader.md), which uses $h_2(1/3)$ ebits. Here the lower endpoint is attained exactly by the larger class of operations whose Choi matrices have positive partial transpose across the labs. This establishes the limit of that relaxation at the balanced cut. The equality conditions also show that separable operations and LOCC have a positive cost gap above that endpoint, uniformly in the number of rounds.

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

Thus the relaxed minimum at the balanced cut is exactly $h_2(1/4)\simeq0.811278$ ebits. The explicit channel certificate establishes feasibility in the PPT class. The explicit LOCC construction leaves a remaining gap between $h_2(1/3)$ and the lower bounds below. This distinction applies to a fixed cut of the continuously transported mode, with the same mark and conditional bath requirements used in the split-dependent calculation.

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

A fixed-round compactness argument alone leaves open whether increasing the round count can approach the endpoint. The following separability argument rules this out. The explicit two-way construction gives an upper bound of $h_2(1/3)$ at the balanced cut.

## A uniform gap for separable operations and arbitrary LOCC rounds

At the balanced cut, even a separable instrument cannot implement the exact reader with $(3/4,1/4)$ as the resource Schmidt spectrum. The obstruction uses trace preservation on two orthogonal inputs outside the logical code. Together with compactness, it gives a positive entanglement gap above $h_2(1/4)$ independently of the number of communication rounds and the pure resource's finite Schmidt rank.

A separable instrument has a product Kraus refinement across the two labs on the bath and resource together. The output bath can be taken to have local dimension two. If needed, first compose the output with a local channel that leaves those subspaces intact and replaces leakage by local vacuum. This preserves exactness on the code and separability. We analyze a hypothetical such instrument at $\lambda=3/4$, $s=1/4$. Use $r=0,1$ as shorthand for the matched resource product states $|rr\rangle$, and write $u_r=|u,rr\rangle$, $v_r=|v,rr\rangle$ and $d_r=|11,rr\rangle$.

### Consequences of equality for the product Kraus operators

For each fine mark-one product operator $K$, set
$$
c_K=\|Kv_0\|,\qquad d_K=\|Kd_0\|,\qquad X_K=Ku_0,\quad Y_K=Ku_1.
$$
The product-resource comparison used above applies to separable instruments as well. If $n_K$ is the product of the two singular values of the coefficient matrix of $X_K$, then $n_K\le c_K d_K/2$, by the determinant and column norm bound. The maximally entangled target gives $|\langle u|X_K\rangle|^2\le\|X_K\|^2/2+n_K$. The overlap sum is at least $\lambda$ and the total weights satisfy $\sum c_K^2\le s$, $\sum d_K^2\le1$ and $\sum\|X_K\|^2\le1$. Equality from $3/4\le 1/2+\sqrt{s}/2=3/4$ gives
$$
\sum c_K^2=\tfrac14,\quad \sum d_K^2=1,\quad
\sum\|X_K\|^2=1,\quad d_K=2c_K
$$
with all sums over fine mark-one operators. The final equality is branchwise by the equality condition for Cauchy–Schwarz. Both inequalities on each branch also saturate.

Let $P=|u\rangle\langle u|$ on the output. Exactness on $u\eta$ implies $(I-P)Y_K=-\sqrt3(I-P)X_K$. The overlap sum on $u_0$ equals $3/4$ because the upper and lower bounds coincide. The effect for a correct one mark and a bath projection onto $u$ has eigenvalue one on $u\eta$. Since $u_0=\sqrt\lambda\,u\eta+\sqrt s\,u\eta_\perp$, where $\eta_\perp=\sqrt s\,|00\rangle-\sqrt\lambda\,|11\rangle$, equality implies that the effect kills $u\eta_\perp$. Positivity of each Kraus contribution then gives $P Y_K=P X_K/\sqrt3$. Thus
$$
Y_K=\left(\frac{4}{\sqrt3}P-\sqrt3 I\right)X_K .
$$

If $c_K=0$, exactness on the vacuum kills both $Kv_0$ and $Kv_1$. Because $K$ is product, on each resource label it kills at least one local vacuum vector. The two occupied outputs $X_K,Y_K$ are then each product or zero. If $X_K$ were nonzero, its overlap with $u$ would have squared magnitude $\|X_K\|^2/2$ by the branch equality with $n_K=0$. In local bases adapted to that product vector, the rule for $Y_K$ above then gives two nonzero Schmidt coefficients, proportional to $-1/\sqrt3$ and $2/\sqrt3$ in a signed Schmidt expansion. This is incompatible with a product output. Hence $X_K=0$ whenever $c_K=0$.

### The required cross term violates trace preservation

Consider a remaining branch with $c_K>0$, and write $K=A\otimes B$. The equality in the column norm bound makes the two columns $A|i,0\rangle$ orthogonal, and likewise $B|i,0\rangle$. All four columns are nonzero. Use their normalized vectors as local output bases $e_i,f_i$, and write
$$
X_K=\frac{\alpha\,|e_1f_0\rangle+\beta\,|e_0f_1\rangle}{\sqrt2},
\qquad
Kv_0=c_K|e_0f_0\rangle,\qquad
Kd_0=d_K|e_1f_1\rangle .
$$
The coefficients $\alpha,\beta$ are positive products of column norms and satisfy $\alpha\beta=c_Kd_K=2c_K^2$. Saturation of the maximally entangled overlap inequality gives $u=(|e_1f_0\rangle+|e_0f_1\rangle)/\sqrt2$ up to a common phase. The rule for $Y_K$ then gives its corresponding amplitudes $(2\beta-\alpha)/\sqrt6$ and $(2\alpha-\beta)/\sqrt6$.

Since $K(v\eta)=0$, the resource-one vacuum columns in this branch have the form $A|0,1\rangle=r e_0$ and $B|0,1\rangle=t f_0$ with $rt=-\sqrt3 c_K$. Let $x_1$ and $y_1$ be the coefficients of $e_1$ and $f_1$ in $A|1,1\rangle$ and $B|1,1\rangle$, respectively. Comparing the two amplitudes of $Y_K$ gives $t x_1=(2\beta-\alpha)/\sqrt3$ and $r y_1=(2\alpha-\beta)/\sqrt3$. Therefore
$$
\langle Kd_0|Kd_1\rangle
=d_K x_1 y_1
=-\frac{2}{3\sqrt3}\left(5\alpha\beta-2(\alpha^2+\beta^2)\right) .
$$
The expression allows complex local Kraus operators. In particular the phases of $r$ and $t$ enter only through their product.

All zero-mark operators kill $d_0$ because the one-mark weight on that input is one. The one-mark operators with $c_K=0$ also kill $d_0$. For the other one-mark operators, $\sum\alpha\beta=2\sum c_K^2=1/2$ and $\sum(\alpha^2+\beta^2)=2\sum\|X_K\|^2=2$. Thus completeness gives two different values for the same cross term,
$$
0=\langle d_0|d_1\rangle
=\sum_{\rm all\ K}\langle Kd_0|Kd_1\rangle
=\frac{1}{\sqrt3}.
$$
The cross-term sum and the product-output obstruction were checked symbolically. A standalone numerical check tested the individual cross-term identity on 300 complex product operators with arbitrary local output basis phases and nonzero vacuum columns, with maximum residual below $3\times10^{-16}$.

### The endpoint also fails in the limit of many rounds

At a fixed resource $(3/4,1/4)$, the space of marked separable instruments on the two local four-dimensional inputs and two local qubit outputs is compact. Its marked Choi matrices belong to the closed separable cone across the labs and the trace-preservation constraint bounds their total trace. The induced code instruments form a compact image. The preceding contradiction therefore excludes convergence to the exact reader even in a sequence of approximate separable instruments. For finite-dimensional separability and its relation to LOCC, see [Paweł Horodecki](https://arxiv.org/abs/quant-ph/9703004) and [Chitambar, Leung, Mančinska, Ozols and Winter](https://arxiv.org/abs/1210.4583).

A sequence of exact implementations with pure resource entropies tending to $h_2(1/4)$ would have Schmidt weights tending to $(3/4,1/4,0,\ldots)$ by the entropy argument for fixed rounds above. In the local Schmidt bases, replacing each resource by the embedded rank-two endpoint would alter the resulting marked code instrument by a trace distance tending to zero, uniformly on reference-extended inputs. Absorb each local embedding into its instrument, so the replacement protocols are separable operations on fixed input dimensions. They would converge on the code to the exact reader at the endpoint, which is impossible.

There is therefore a $\delta>0$ such that a pure resource for any exact balanced reader by LOCC has entropy at least $h_2(1/4)+\delta$, irrespective of the round count. The argument establishes existence of the gap. The following certificate gives an explicit lower bound on the gap. The exact LOCC optimum remains open.

## A certified numerical lower bound

At the balanced cut the exact cost for any finite-dimensional pure resource exceeds $h_2(1/4)+0.00133$ ebits, or approximately $0.812608$ ebits. A rank-two pure resource must have a smaller squared Schmidt coefficient of at least $0.2601661409$, giving a cost of approximately $0.826997$ ebits or higher. Both bounds hold for separable instruments and hence for any number of LOCC rounds. The exact interactive construction gives a $0.918296$-ebit upper bound.

### Bounding a two-input test at the relaxed endpoint

Fix the test resource $\eta_*=(\sqrt3\,|00\rangle+|11\rangle)/2$. For either codeword $v$ or $u$ with equal prior probabilities, score a success when vacuum receives mark zero or when the occupied input receives mark one and its bath passes projection onto $u$. The projection is a test of the output, which can be evaluated globally. Let $S$ be the average pass probability. The [integer certificate](selector-balanced-dps-certificate.json) and [exact verifier](verify-balanced-selector-dps.py) prove
$$
S\le \frac{499932009}{500000000}=0.999864018.
$$

Here is the optimization and the certificate convention. With $w_0=v\otimes\eta_*$, $w_1=u\otimes\eta_*$ and $z=w_1\otimes u$, write $J$ for the one-mark Choi matrix and $E=\operatorname{tr}_{\rm out}J$. Then
$$
2S-1=\operatorname{tr}(CJ),\qquad
C=|z\rangle\langle z|-|w_0\rangle\langle w_0|\otimes I_{\rm out}.
$$
The two caps $E\preceq I$ and $E^\Gamma\preceq I$ follow from complete positivity and PPT of the other marked branch. A separable $J$ admits a positive extension $W$ on one copy of Alice's Choi system and two copies of Bob's, with $J=\operatorname{tr}_{B_2}W$. It can be chosen with support in Bob's symmetric subspace and with positive partial transposes on Alice and on Bob's first copy. For each rank-one product term in a separable decomposition, attach a second copy of its Bob vector. The sum gives all of these properties. This is a separability relaxation of the type introduced by [Doherty, Parrilo and Spedalieri](https://arxiv.org/abs/quant-ph/0308032).

Each lab's Choi coordinate contains three bits in the order bath input, resource input, bath output. The test is invariant under common phase rotations of the bath input occupations, opposite phase rotations of the resource input occupations, and common phase rotations of the bath output occupations. Twirling the extension with the same local phase on both copies of Bob gives blocks indexed by the resulting three charges. Single-site partial transpose reverses the charge signs for that site. Complex conjugation and averaging allow a real symmetric solution. These symmetries reduce the positivity checks without changing the bound.

The verifier uses the unnormalized symmetric basis on Bob's two copies. Write $W=L X L^\mathsf{T}$ with $X$ a direct sum of positive blocks in that basis. Its embedding $L$ has $L^\mathsf{T}L\succeq I$, since the symmetric vectors are either a single computational basis vector or a sum of two distinct ones. Then $\operatorname{tr}X\le\operatorname{tr}W=\operatorname{tr}J\le16$.

Let $\mathcal L_i(X)$ be each block of the two required extension partial transposes or the two capped input effects. For each block the certificate stores a positive dual multiplier $D_i$ by its upper triangle, scaled by $10^9$. Write $\widetilde C$ for the lift of $C$ to the block coordinates of $X$. The residual
$$
R=\widetilde C+\sum_{\rm PT}\mathcal L_i^\ast(D_i)
             -\sum_{\rm cap}\mathcal L_i^\ast(D_i)
$$
obeys $R\preceq\gamma I$, with verified $\gamma=3/8000000$. The cap multipliers have total trace $B=249930509/250000000$. Positivity of the multipliers gives $\operatorname{tr}(CJ)\le B+\operatorname{tr}(RX)\le B+16\gamma$, which gives the displayed score. The verifier checks the dual matrices and the shifted residual by fraction-free elimination, enclosing $\sqrt3$ in a rational interval. The proof uses the resulting integer certificate and requires no floating-point solver.

### Converting the score to resource bounds

Suppose an exact reader uses a pure resource with Schmidt probabilities $(\lambda,\lambda_2,\ldots)$ in decreasing order. Embed the test resource in the first two local Schmidt vectors and run the same instrument. Each of the two success effects has eigenvalue one on its corresponding exact input, so in the replacement experiment each success probability is at least the squared resource overlap
$$
F^2=\big(\sqrt{(3/4)\lambda}+\sqrt{(1/4)\lambda_2}\big)^2.
$$
The effective operation for the replacement is still separable. The integer certificate implies $1-F^2\ge\epsilon$ with $\epsilon=0.000135982$.

If the resource has rank two, put $\lambda=\cos^2\theta$, $\lambda_2=\sin^2\theta$. The PPT lower bound gives $\theta\ge\pi/6$. The overlap constraint implies
$$
\lambda_2\ \ge\ \sin^2\big(\pi/6+\arcsin\sqrt\epsilon\big)
=\frac14\big(\sqrt{1-\epsilon}+\sqrt{3\epsilon}\big)^2 .
$$

For arbitrary finite rank, let $r=1-\lambda-\lambda_2$ and suppose the entropy exceeds $h_2(1/4)$ by at most $\delta=0.00133$. The PPT bound and the entropy of the first-versus-rest decomposition imply $0.7<\lambda\le0.75$ and $\Delta=0.75-\lambda\le\delta$. In fact entropy is at least one bit if $\lambda\le1/2$, and binary entropy has slope of magnitude greater than one on $[0.7,0.75]$. The conditional spectrum on the tail has largest probability $\lambda_2/(1-\lambda)$. Its entropy gives $r\le\delta\ln2<\delta$, using $-\ln(1-x)\ge x$. Grouping the tail into its largest coefficient and the rest also gives
$$
\delta\ge r\log_2\frac{1-\lambda}{r}\ge r\log_2\frac{1}{4r}.
$$
For $r>0$, using $r<\delta$ first gives $r\le\delta/7$ and then $r\le\delta/10$. The bound also holds at $r=0$. As $\lambda_2\ge0.24$ and $|\lambda_2-0.25|=|\Delta-r|\le\delta$, the squared difference of the Schmidt amplitude vectors bounds the fidelity loss,
$$
1-F^2\le
 (\sqrt\lambda-\sqrt{3/4})^2+(\sqrt{\lambda_2}-1/2)^2+r
\le \left(\frac5{14}+\frac{25}{24}\right)\delta^2+\frac{\delta}{10}
<\epsilon.
$$
This contradicts the score certificate. The argument supplies a uniform entropy margin for the exact balanced-cut reader together with a separate lower bound for the rank-two resources used in the explicit constructions.
